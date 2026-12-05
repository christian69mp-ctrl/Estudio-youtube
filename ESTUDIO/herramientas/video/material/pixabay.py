"""Descarga clips y fotos de Pixabay a la carpeta MATERIAL de un vídeo y los registra en catalogo.json.

Uso:
  python3 pixabay.py VIDEO_DIR video "prison corridor" carcel,pasillo [n=3]
  python3 pixabay.py VIDEO_DIR foto  "police car spain night" policia [n=3]
Requiere PIXABAY_API_KEY (variable de entorno). Licencia Pixabay: uso comercial sin atribución obligatoria
(se registra autor y URL igualmente).
"""
import os, sys, json, subprocess, urllib.request, urllib.parse, shutil

KEY = os.environ.get('PIXABAY_API_KEY')


def _get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'montaje/1.0'}), timeout=40))


def _cat(vid):
    c = os.path.join(vid, 'MATERIAL', 'catalogo.json')
    return c, (json.load(open(c)) if os.path.exists(c) else [])


def _guardar(c, cat):
    os.makedirs(os.path.dirname(c), exist_ok=True); json.dump(cat, open(c, 'w'), ensure_ascii=False, indent=1)


def videos(vid, q, temas, n=3, max_s=14):
    c, cat = _cat(vid); ya = {x['origen'] for x in cat}
    r = _get('https://pixabay.com/api/videos/?' + urllib.parse.urlencode({'key': KEY, 'q': q, 'per_page': 20, 'safesearch': 'true'}))
    hechos = 0
    for h in r.get('hits', []):
        if hechos >= n:
            break
        if h['pageURL'] in ya or h['duration'] < 4:
            continue
        v = h['videos'].get('large') or h['videos'].get('medium')
        if not v or not v.get('url') or v['width'] < 1280:
            continue
        cid = f"px{h['id']}"
        dest = os.path.join(vid, 'MATERIAL', 'clips', cid); os.makedirs(dest, exist_ok=True)
        tmp = os.path.join(dest, 'src.mp4')
        urllib.request.urlretrieve(v['url'], tmp)
        dur = min(h['duration'], max_s)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-t', str(dur), '-i', tmp, '-vf',
                        'fps=15,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080', '-q:v', '4',
                        os.path.join(dest, 'f_%04d.jpg')], check=True)
        os.remove(tmp); open(os.path.join(dest, 'fps.txt'), 'w').write('15')
        cat.append(dict(id=cid, tipo='clip', temas=temas, busqueda=q, origen=h['pageURL'], autor=h.get('user', ''),
                        fuente='Pixabay', dur=dur))
        hechos += 1; print('clip', cid, dur, 's', h['pageURL'])
    _guardar(c, cat); return hechos


def fotos(vid, q, temas, n=3):
    c, cat = _cat(vid); ya = {x['origen'] for x in cat}
    r = _get('https://pixabay.com/api/?' + urllib.parse.urlencode({'key': KEY, 'q': q, 'per_page': 30, 'image_type': 'photo',
                                                                    'orientation': 'horizontal', 'min_width': 1920, 'safesearch': 'true'}))
    hechos = 0
    for h in r.get('hits', []):
        if hechos >= n:
            break
        if h['pageURL'] in ya:
            continue
        fid = f"pf{h['id']}"
        dest = os.path.join(vid, 'MATERIAL', 'fotos'); os.makedirs(dest, exist_ok=True)
        urllib.request.urlretrieve(h['largeImageURL'], os.path.join(dest, fid + '.jpg'))
        cat.append(dict(id=fid, tipo='foto', temas=temas, busqueda=q, origen=h['pageURL'], autor=h.get('user', ''), fuente='Pixabay'))
        hechos += 1; print('foto', fid, h['pageURL'])
    _guardar(c, cat); return hechos


if __name__ == '__main__':
    if not KEY:
        sys.exit('Falta PIXABAY_API_KEY')
    vid, tipo, q, temas = sys.argv[1:5]; n = int(sys.argv[5]) if len(sys.argv) > 5 else 3
    (videos if tipo == 'video' else fotos)(vid, q, temas.split(','), n)
