"""Descarga clips y fotos de Pixabay a la carpeta MATERIAL de un vídeo y los registra en catalogo.json.

Uso:
  python3 pixabay.py VIDEO_DIR video "prison corridor" carcel,pasillo [n=3]
  python3 pixabay.py VIDEO_DIR video id:276520 policia 1     (por id)
  python3 pixabay.py VIDEO_DIR restaurar                        (re-descarga lo que falte del catálogo)
  python3 pixabay.py VIDEO_DIR foto  "police car spain night" policia [n=3]
Requiere PIXABAY_API_KEY (variable de entorno). Licencia Pixabay: uso comercial sin atribución obligatoria
(se registra autor y URL igualmente).
"""
import os, sys, json, subprocess, urllib.request, urllib.parse, shutil

KEY = os.environ.get('PIXABAY_API_KEY')
# fuera: material sintético (no puede pasar por real sin rótulo), cromas y dibujos
VETO = ('ai generated', 'green screen', 'chroma', 'greenscreen', 'cartoon', 'animation', 'illustration', '3d', 'render')


def croma(ruta):
    """Fracción de píxeles de fondo croma (verde o azul puro) en una imagen."""
    import numpy as np
    from PIL import Image
    a = np.asarray(Image.open(ruta).convert('RGB').resize((96, 54))).astype(int)
    g = (a[..., 1] > 150) & (a[..., 0] < 120) & (a[..., 2] < 120) & (a[..., 1] - a[..., 0] > 80)
    b = (a[..., 2] > 150) & (a[..., 0] < 80) & (a[..., 1] < 120) & (a[..., 2] - a[..., 0] > 100)
    return max(g.mean(), b.mean())


def _vetado(h):
    tags = h.get('tags', '').lower()
    return any(v in tags for v in VETO)


def _get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'montaje/1.0'}), timeout=40))


def _bajar(url, dest):
    req = urllib.request.Request(url, headers={'User-Agent': 'montaje/1.0'})
    with urllib.request.urlopen(req, timeout=120) as r, open(dest, 'wb') as f:
        shutil.copyfileobj(r, f)


def _cat(vid):
    c = os.path.join(vid, 'MATERIAL', 'catalogo.json')
    return c, (json.load(open(c)) if os.path.exists(c) else [])


def _guardar(c, cat):
    os.makedirs(os.path.dirname(c), exist_ok=True); json.dump(cat, open(c, 'w'), ensure_ascii=False, indent=1)


def videos(vid, q, temas, n=3, max_s=14):
    c, cat = _cat(vid); ya = {x['origen'] for x in cat}
    r = _get('https://pixabay.com/api/videos/?' + urllib.parse.urlencode(dict({'key': KEY, 'per_page': 20, 'safesearch': 'true'}, **({'id': q[3:]} if q.startswith('id:') else {'q': q}))))
    hechos = 0
    for h in r.get('hits', []):
        if hechos >= n:
            break
        if h['pageURL'] in ya or h['duration'] < 4 or _vetado(h):
            continue
        v = h['videos'].get('large') or h['videos'].get('medium')
        if not v or not v.get('url') or v['width'] < 1280:
            continue
        cid = f"px{h['id']}"
        dest = os.path.join(vid, 'MATERIAL', 'clips', cid); os.makedirs(dest, exist_ok=True)
        tmp = os.path.join(dest, 'src.mp4')
        _bajar(v['url'], tmp)
        dur = min(h['duration'], max_s)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-t', str(dur), '-i', tmp, '-vf',
                        'fps=15,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080', '-q:v', '4',
                        os.path.join(dest, 'f_%04d.jpg')], check=True)
        os.remove(tmp); open(os.path.join(dest, 'fps.txt'), 'w').write('15')
        fs = sorted(f for f in os.listdir(dest) if f.endswith('.jpg'))
        if max(croma(os.path.join(dest, f)) for f in fs[::max(1, len(fs) // 6)]) > 0.6:   # croma sin etiquetar
            shutil.rmtree(dest); print('vetado por croma:', cid); continue
        cat.append(dict(id=cid, tipo='clip', temas=temas, busqueda=q, origen=h['pageURL'], autor=h.get('user', ''),
                        fuente='Pixabay', dur=dur, tags=h.get('tags', '')))
        hechos += 1; print('clip', cid, dur, 's', h['pageURL'])
    _guardar(c, cat); return hechos


def fotos(vid, q, temas, n=3):
    c, cat = _cat(vid); ya = {x['origen'] for x in cat}
    par = {'id': q[3:]} if q.startswith('id:') else {'q': q, 'image_type': 'photo', 'orientation': 'horizontal', 'min_width': 1920}
    r = _get('https://pixabay.com/api/?' + urllib.parse.urlencode(dict({'key': KEY, 'per_page': 30, 'safesearch': 'true'}, **par)))
    hechos = 0
    for h in r.get('hits', []):
        if hechos >= n:
            break
        if h['pageURL'] in ya or _vetado(h):
            continue
        fid = f"pf{h['id']}"
        dest = os.path.join(vid, 'MATERIAL', 'fotos'); os.makedirs(dest, exist_ok=True)
        _bajar(h['largeImageURL'], os.path.join(dest, fid + '.jpg'))
        if croma(os.path.join(dest, fid + '.jpg')) > 0.6:
            os.remove(os.path.join(dest, fid + '.jpg')); print('vetado por croma:', fid); continue
        cat.append(dict(id=fid, tipo='foto', temas=temas, busqueda=q, origen=h['pageURL'], autor=h.get('user', ''), fuente='Pixabay', tags=h.get('tags', '')))
        hechos += 1; print('foto', fid, h['pageURL'])
    _guardar(c, cat); return hechos


def restaurar(vid):
    """Vuelve a descargar todo lo de Pixabay que figura en catalogo.json y falta en disco (clips y fotos no van a git)."""
    c, cat = _cat(vid)
    for x in [x for x in cat if x.get('fuente') == 'Pixabay' and not x.get('vetado')]:
        hecho = (os.path.isdir(os.path.join(vid, 'MATERIAL', 'clips', x['id'])) if x['tipo'] == 'clip'
                 else os.path.exists(os.path.join(vid, 'MATERIAL', 'fotos', x['id'] + '.jpg')))
        if hecho:
            continue
        _guardar(c, [y for y in cat if y['id'] != x['id']])       # se vuelve a registrar al bajar
        (videos if x['tipo'] == 'clip' else fotos)(vid, 'id:' + x['id'][2:], x['temas'], 1)
        cat2 = json.load(open(c)); n = next(y for y in cat2 if y['id'] == x['id']); n.update({k: v for k, v in x.items() if k not in n})
        _guardar(c, cat2); cat = cat2


if __name__ == '__main__':
    if not KEY:
        sys.exit('Falta PIXABAY_API_KEY')
    if sys.argv[2] == 'restaurar':
        sys.exit(restaurar(sys.argv[1]))
    vid, tipo, q, temas = sys.argv[1:5]; n = int(sys.argv[5]) if len(sys.argv) > 5 else 3
    (videos if tipo == 'video' else fotos)(vid, q, temas.split(','), n)
