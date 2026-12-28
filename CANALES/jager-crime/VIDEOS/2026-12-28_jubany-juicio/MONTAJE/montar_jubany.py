"""Primer montaje de «Helena Jubany» sobre la PISTA GUÍA muda (AUDIO/guia/tiempos_guia.json; sin voz hasta el OK de Christian).
Une guion.py + plano.py + tiempos y resuelve cada plano por su tipo:
  BANCO → clip de Pixabay (pxNNNN / pfNNNN en la descripción) con empuje lento y gradación sepia provisional
  CC    → foto de MATERIAL/commons/ si existe; si no, PLACA «PENDIENTE COMMONS» (la consigue Operaciones)
  ANIM  → animación propia de anim_jubany.py si la descripción la nombra; si no, lámina de papel con el texto
  DOC/GRAF/REC → lámina de papel con el texto del plano (acabado_papel); REC del jersey → PLACA «PENDIENTE IMAGEN CHRISTIAN»
Texto en pantalla (≤5 palabras) como rótulo tecleado sobre la base. Cartelas de capítulo II-VI a 2 s.
Uso: python3 montar_jubany.py hoja   → MONTAJE/hoja_montaje_v1_[a|b].jpg (un fotograma cada 3 s)
     python3 montar_jubany.py video  → render completo (pendiente de voz real)"""
import os, sys, re, json, math, importlib.util
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
D0 = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(D0)
sys.path.insert(0, D0)
import anim_jubany as A
from acabado_papel import con_acabado, terminar
S = A.S; W, H = A.W, A.H; F = A.F

def _L(n, f):
    s = importlib.util.spec_from_file_location(n, f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
G = _L('g', os.path.join(V, 'GUION', 'guion.py')).G
P = _L('p', os.path.join(V, 'GUION', 'plano.py')).P
TG = json.load(open(os.path.join(V, 'AUDIO', 'guia', 'tiempos_guia.json')))

def linea():
    """Lista de planos [t0, t1, fila, frase] + cartelas, en tiempo absoluto."""
    out = []; t = 0.0; k = 0
    for clave, b in TG.items():
        if any(m['tipo'] == 'C' for m in b['marcas']):
            c = [m for m in b['marcas'] if m['tipo'] == 'C'][0]['valor']
            out.append([t, t + 2.0, ('CARTELA', c), None]); t += 2.0
        fr = b['frases']
        for i, f in enumerate(fr):
            ini = t + (f['ini'] if i else 0.0); fin = t + (fr[i + 1]['ini'] if i + 1 < len(fr) else b['dur'])
            out.append([ini, fin, P[k], f['txt']]); k += 1
        t += b['dur']
    assert k == len(P), (k, len(P))
    return out, t

CLIPS = os.path.join(V, 'MATERIAL', 'clips'); FOTOS = os.path.join(V, 'MATERIAL', 'fotos'); COMMONS = os.path.join(V, 'MATERIAL', 'commons')
DEF = {'archivo': 'px204243', 'laboratorio': 'px262189', 'pasillo': 'px138498', 'calle': 'px4371', 'patio': 'px123806', 'azotea': 'px50353',
       'disco': 'px19179', 'ordenador': 'px28320', 'confinamiento': 'px42052', 'calle vacía': 'px42052', 'mazo': 'px254922', 'biblioteca': 'px204243',
       'escalera': 'px123803', 'portal': 'px123803', 'guantes': 'px216230', 'hisopo': 'px216230', 'cajas': 'px87146', 'máquina': 'px50826'}
_cache = {}
def _clip_frames(cid):
    if cid not in _cache:
        d = os.path.join(CLIPS, cid); _cache[cid] = sorted(os.path.join(d, f) for f in os.listdir(d) if f.endswith('.jpg')) if os.path.isdir(d) else []
    return _cache[cid]

def _sepia(im):
    a = np.asarray(im.convert('RGB')).astype(np.float32); g = a.mean(-1, keepdims=True) / 255
    sep = np.array([24, 19, 16]) + (np.array([238, 222, 192]) - np.array([24, 19, 16])) * g ** 0.95
    return Image.fromarray(np.clip(sep * 0.8 + a * 0.2, 0, 255).astype(np.uint8))

def _empuje(im, k, z=0.08):
    im = im.convert('RGB').resize((W, H)); s = 1 + z * k; w, h = int(W / s), int(H / s)
    return im.crop(((W - w) // 2, (H - h) // 2, (W - w) // 2 + w, (H - h) // 2 + h)).resize((W, H), Image.BILINEAR)

def _placa(titulo, detalle):
    im = Image.new('RGB', (W, H), (30, 22, 20)); d = ImageDraw.Draw(im)
    d.rectangle([40, 40, W - 40, H - 40], outline=(150, 28, 28), width=6)
    d.text((W / 2, H / 2 - 60), titulo, font=F(S.GAR, 72), fill=(190, 38, 34), anchor='mm')
    d.multiline_text((W / 2, H / 2 + 60), detalle[:120], font=F(S.ELI, 34), fill=(230, 220, 197), anchor='mm', align='center')
    return im

def _rotulo(im, txt):
    if not txt: return im
    im = im.convert('RGB'); d = ImageDraw.Draw(im); ft = F(S.ELI, 52)
    w = d.textlength(txt, font=ft); x, y = 90, H - 170
    d.rectangle([x - 24, y - 16, x + w + 24, y + 74], fill=(20, 17, 16))
    d.text((x, y), txt, font=ft, fill=(240, 230, 210)); return im

def _lamina(txt, detalle, u, D, seed):
    def f(img, u, D, p):
        L, d = S.capa(); A._fondo(L)
        lines = S._partir(txt or '', F(S.GAR, 92), W - 400) if txt else []
        y = H / 2 - 60 * len(lines)
        for i, l in enumerate(lines):
            d.text((W / 2, y + i * 120), l, font=F(S.GAR, 92), fill=A.TINTA + (int(255 * S.cl(u / 0.6)),), anchor='mm')
        d.text((W - 60, H - 46), 'RECREACIÓN · ESQUEMA', font=F(S.ELI, 30), fill=A.TINTA + (235,), anchor='rd')
        return S.pegar(img, L, 1.0)
    return con_acabado(f, seed)(None, u, D, {})

ANIMS = [('árbol', 'arbol_y'), ('arbol_y', 'arbol_y'), ('pantalla partida', 'partida'), ('PRUEBA (hueso)', 'partida'), ('cadena', 'custodia'), ('reloj', 'reloj'),
         ('barras', 'barras'), ('AUTOSÓMICO', 'dos_pruebas'), ('tres hilos', 'mezcla'), ('anim jersey', 'jersey'), ('jersey (REC) con el círculo', 'jersey')]

def plano(fila, frase, u, D, idx):
    if fila[0] == 'CARTELA':
        def f(img, u, D, p):
            L, d = S.capa(); A._fondo(L)
            d.text((W / 2, H / 2), f'Expediente · {fila[1]}', font=F(S.GAR, 110), fill=A.TINTA + (255,), anchor='mm'); return S.pegar(img, L, 1.0)
        return con_acabado(f, idx)(None, u, D, {})
    tp, img, tx, an, so = fila; k = u / max(D, 0.1)
    if tp == 'REC' and 'jersey' in img.lower() and 'bolsa' in img.lower():
        return _rotulo(_placa('PENDIENTE · IMAGEN DE CHRISTIAN', 'Jersey en bolsa de pruebas (miniatura A) · ' + tx), tx)
    m = re.search(r'\b(p[xf]\d+)\b', img)
    if tp in ('BANCO',) or (m and tp == 'REC'):
        cid = m.group(1) if m else next((v for kk, v in DEF.items() if kk in img.lower()), 'px204243')
        if cid.startswith('pf'):
            fs = [os.path.join(FOTOS, f) for f in os.listdir(FOTOS) if f.startswith(cid)]
            base = Image.open(fs[0]) if fs else _placa('FALTA FOTO', cid)
        else:
            fr = _clip_frames(cid); base = Image.open(fr[min(len(fr) - 1, int(k * (len(fr) - 1)))]) if fr else _placa('FALTA CLIP', cid)
        return _rotulo(_sepia(_empuje(base, k)), tx)
    if tp == 'CC' or img.startswith('CC'):
        nombre = img.split('(')[0].replace('CC:', '').strip()
        fs = [f for f in os.listdir(COMMONS)] if os.path.isdir(COMMONS) else []
        hit = next((f for f in fs if any(w.lower() in f.lower() for w in nombre.split()[:2])), None)
        if hit: return _rotulo(_sepia(_empuje(Image.open(os.path.join(COMMONS, hit)), k)), tx)
        return _rotulo(_placa('PENDIENTE COMMONS', nombre), tx)
    if tp == 'MAPA':
        return _rotulo(_placa('MAPA OSM (por hacer)', img[:90]), tx)
    for clave, fn in ANIMS:
        if clave in img:
            return con_acabado(A.FUNCS[fn], idx)(None, min(u, D), max(D, 3.0), {})
    return _lamina(tx or (frase or '')[:40], img, u, D, idx)

def hoja(paso=3.0):
    tl, tot = linea(); tw, th = 384, 216; cols = 5
    ts = list(np.arange(0, tot, paso)); partes = [ts[:len(ts) // 2 + 1], ts[len(ts) // 2 + 1:]]
    for n, ts_ in enumerate(partes):
        rows = (len(ts_) + cols - 1) // cols; sh = Image.new('RGB', (tw * cols, (th + 22) * rows), (10, 9, 8)); d = ImageDraw.Draw(sh)
        for i, t in enumerate(ts_):
            j = max(i for i, s in enumerate(tl) if s[0] <= t) if False else next(ii for ii, s in enumerate(tl) if s[0] <= t < s[1] or ii == len(tl) - 1 and t >= s[0])
            t0, t1, fila, frase = tl[j]
            im = plano(fila, frase, t - t0, t1 - t0, j).resize((tw, th))
            x, y = (i % cols) * tw, (i // cols) * (th + 22); sh.paste(im, (x, y))
            tag = fila[0] if fila[0] != 'CARTELA' else 'CART'
            d.text((x + 4, y + th + 3), f'{int(t // 60)}:{int(t % 60):02d} · {tag}', fill=(230, 200, 190))
        out = os.path.join(D0, f'hoja_montaje_v1_{"ab"[n]}.jpg'); sh.save(out, quality=82); print(out, len(ts_))
    print('total', f'{int(tot // 60)}:{tot % 60:04.1f}', 'planos', len(tl))

if __name__ == '__main__':
    hoja() if (len(sys.argv) < 2 or sys.argv[1] == 'hoja') else print('render completo: pendiente de la voz real')
