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
            out.append([t, t + 1.0, ('CARTELA', c), None]); t += 1.0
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
       'escalera': 'px138498', 'portal': 'px138498', 'guantes': 'px216230', 'hisopo': 'px216230', 'cajas': 'px87146', 'máquina': 'px50826'}
_cache = {}
R3D = os.path.join(V, 'MATERIAL', '3d')       # planos 3D aprobados por Operaciones (hoja 3D v2): 03 regalos y 57 detalle de tubos
_r3dc = {}
def _r3d(rel):
    if rel not in _r3dc: _r3dc[rel] = Image.open(os.path.join(R3D, rel)).convert('RGB').resize((W, H), Image.LANCZOS)
    return _r3dc[rel]
def _recre(im):
    ImageDraw.Draw(im).text((W - 40, H - 34), 'RECREACIÓN', font=F(S.ELI, 26), fill=(226, 214, 190), anchor='rd'); return im
def _recorte(im, cx, cy, z):
    w, h = int(W / z), int(H / z); x0 = int(min(max(cx * W - w / 2, 0), W - w)); y0 = int(min(max(cy * H - h / 2, 0), H - h))
    return im.crop((x0, y0, x0 + w, y0 + h)).resize((W, H), Image.LANCZOS)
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

def _rotulo(im, txt, u=9.0):
    """Rótulo HP: tira de papel hueso con texto de máquina de escribir que se teclea (22 car/s) y subrayado lacre."""
    if not txt: return im
    im = im.convert('RGB'); d = ImageDraw.Draw(im); ft = F(S.ELI, 54)
    n = max(0, min(len(txt), int((u - 0.15) * 22))); vis = txt[:n]
    w = d.textlength(txt, font=ft); x, y = 96, H - 176
    if n == 0: return im
    d.rectangle([x - 26 + 6, y - 18 + 8, x + w + 26 + 6, y + 76 + 8], fill=(14, 10, 8))
    d.rectangle([x - 26, y - 18, x + w + 26, y + 76], fill=(236, 226, 204))
    d.text((x, y), vis, font=ft, fill=(38, 30, 26))
    if n == len(txt): d.line([(x, y + 66), (x + min(w, (u - n / 22) * 900), y + 66)], fill=(150, 28, 28), width=5)
    return im

def _lamina(txt, detalle, u, D, seed):
    _ES_LAMINA[0] = True
    def f(img, u, D, p):
        L, d = S.capa(); A._fondo(L)
        lines = S._partir(txt or '', F(S.GAR, 92), W - 400) if txt else []
        y = H / 2 - 60 * len(lines)
        for i, l in enumerate(lines):
            d.text((W / 2, y + i * 120), l, font=F(S.GAR, 92), fill=A.TINTA + (int(255 * S.cl(u / 0.6)),), anchor='mm')
        d.text((W - 60, H - 46), 'RECREACIÓN · ESQUEMA', font=F(S.ELI, 30), fill=A.TINTA + (235,), anchor='rd')
        return S.pegar(img, L, 1.0)
    return con_acabado(f, seed)(None, u, D, {})

ANIMS = [('árbol', 'arbol_y'), ('arbol_y', 'arbol_y'), ('línea paterna', 'arbol_y'), ('pantalla partida', 'partida'), ('no prueba', 'partida'), ('cadena', 'custodia'),
         ('reloj', 'reloj'), ('barras', 'barras'), ('autosómico', 'dos_pruebas'), ('padre y madre', 'dos_pruebas'), ('tres hilos', 'mezcla'), ('hilos de color', 'mezcla'),
         ('mezcla de perfiles', 'mezcla'), ('anim jersey', 'jersey'), ('círculo lacre en la zona', 'jersey'), ('hisopo', 'jersey')]

_U=[0.0]
_SIN_ROT = [False]
def _rotulo_(im, txt): return im if _SIN_ROT[0] else _rotulo(im, txt, _U[0])

BROLL = ['px349087', 'px87146', 'px216230', 'px1335', 'px262189', 'px138498', 'px1334', 'px204243', 'px50826']   # solo planos neutros: nunca un lugar que se pueda confundir con el del caso
_ES_LAMINA = [False]
TEMAS = [(('adn', 'autopsia', 'benzodiacep', 'somnífer', 'dosis', 'muestra', 'laboratorio', 'informe', 'haplotipo', 'perfil', 'frotis', 'cromosoma', 'mezcla', 'prueba'), ['px216230', 'px87146', 'px262189', 'px216230']),
         (('nota', 'anónim', 'letra', 'escrib', 'pericial', 'caligr'), ['px1335', 'px50826', 'px349087']),
         (('disco', 'ordenador'), ['px19179', 'px73328']),
         (('juicio', 'jurado', 'juez', 'jueza', 'auto', 'fiscal', 'defensa', 'prisión', 'libertad', 'acusad', 'causa', 'archiv', 'testig', 'sentencia', 'investigad'), ['px204243', 'px349087', 'px87146', 'px138498']),
         (('calle', 'noche', 'junio', 'padre', 'hermano', 'familia'), ['px4371']),
         (('televis', 'crims', 'confin'), ['px42052'])]
def _broll(idx, u, D, tx, k, frase='', pool=None):
    t_ = ((tx or '') + ' ' + (frase or '')).lower()
    if pool: pass
    elif re.search(r's\.l\.|a\.e\.|x\.j\.|m\.c\.|acusad|investigad|jueza|juez|fiscal|defensa|prisión|libertad|testig|audiencia|juicio|sentencia', t_):
        pool = ['px204243', 'px349087', 'px87146', 'px138498']        # nunca una persona junto al laboratorio (no se lee «el ADN le señala»)
    else:
        pool = next((c for ks, c in TEMAS if any(w in t_ for w in ks)), BROLL)
    cid = pool[idx % len(pool)]; fr = _clip_frames(cid)
    base = Image.open(fr[min(len(fr) - 1, int(k * (len(fr) - 1)))]) if fr else _placa('FALTA CLIP', cid)
    return _rotulo(_sepia(_empuje(base, k)), tx, 9.0)
def _macro(im, seg):
    z = 1.22; w, h = int(W / z), int(H / z); xs = [0.35, 0.65, 0.5, 0.3][seg % 4]; ys = [0.4, 0.55, 0.35, 0.6][seg % 4]
    x0, y0 = int((W - w) * xs), int((H - h) * ys); return im.crop((x0, y0, x0 + w, y0 + h)).resize((W, H), Image.BILINEAR)
def plano(fila, frase, u, D, idx):
    _ES_LAMINA[0] = False
    im = plano0(fila, frase, u, D, idx)
    if fila[0] == 'CARTELA': return im
    tp, img, tx = fila[0], fila[1], fila[2]
    if (_ES_LAMINA[0] or tp == 'NEGRO') and u > 1.5:           # lámina de solo texto: ≤1,5 s, luego rótulo sobre imagen real
        return _broll(idx, u, D, tx or (frase or '')[:38].upper(), u / max(D, 0.1), frase)
    seg = int(u // 3.0)
    if D > 6.0 and seg >= 1 and seg % 2 == 1 and (re.search(r'sello «|CAPA propia', img)):
        return _broll(idx + seg, u, D, tx or (frase or '')[:38].upper(), u / max(D, 0.1), frase)
    if D > 6.0 and seg >= 1 and seg % 2 == 1 and tp == 'BANCO' and 'laboratorio' in img.lower() and 'CAPA propia' not in img:   # v7: tubos/laboratorio largos alternan con archivo o pasillo
        return _broll(idx + seg, u, D, tx or (frase or '')[:38].upper(), u / max(D, 0.1), frase, pool=['px204243', 'px138498', 'px349087'])
    if D > 3.2 and seg % 2 == 1:                                 # cambio visual cada ≤3 s: plano detalle (macro) de lo mismo, con el rótulo intacto
        _SIN_ROT[0] = True
        try: base = plano0(fila, frase, u, D, idx)
        finally: _SIN_ROT[0] = False
        es_foto = tp in ('BANCO', 'REC') and 'CAPA propia' not in img
        if not es_foto:
            z = 1.07; w, h = int(W / z), int(H / z); x0, y0 = (W - w) // 2, int((H - h) * 0.75)
            return base.crop((x0, y0, x0 + w, y0 + h)).resize((W, H), Image.BILINEAR) if fila[0] not in ('CARTELA',) else base
        return _rotulo(_macro(base, seg), tx, u) if tx else _macro(base, seg)
    return im

def plano0(fila, frase, u, D, idx):
    _U[0] = u
    if fila[0] == 'CARTELA':
        def f(img, u, D, p):
            L, d = S.capa(); A._fondo(L)
            d.text((W / 2, H / 2), f'Expediente · {fila[1]}', font=F(S.GAR, 110), fill=A.TINTA + (255,), anchor='mm'); return S.pegar(img, L, 1.0)
        return con_acabado(f, idx)(None, u, D, {})
    tp, img, tx, an, so = fila; k = u / max(D, 0.1)
    if tp == 'REC' and 'horchata' in img.lower() and 'brik' in img.lower():      # 3D #3: botella 1,5 s / brik 1,5 s / macro de la nota
        r = _r3d('03_regalos/plano_1920.png')
        base = _recorte(r, 0.31, 0.55, 1.45) if u < 1.5 else (_recorte(r, 0.71, 0.60, 1.45) if u < 3.0 else _recorte(r, 0.40, 0.84, 2.1 + 0.1 * k))
        return _recre(_rotulo_(_sepia(base), tx))
    if tp == 'REC' and 'jersey' in img.lower() and ('bolsa' in img.lower() or 'macro' in img.lower()):     # 3D #0 jersey v3 (aprobado por Operaciones)
        if 'FOTOGRAMA 1' in img:
            if u < 1.8: return _recre(_rotulo_(_r3d('00_jersey_bolsa/miniatura_1280.png').copy(), tx))      # = miniatura A (propuesta), sin sepia
            return _recre(_rotulo_(_sepia(_recorte(_r3d('00_jersey_bolsa/plano_1920.png'), 0.14, 0.70, 2.4 + 0.15 * k)), tx))   # macro de la etiqueta
        r = _r3d('00_jersey_bolsa/plano_1920.png')
        if 'macro' in img.lower(): base = _sepia(_recorte(r, 0.48, 0.55, 1.6 + 0.25 * k))
        else: base = _sepia(_empuje(r, k))
        if 'apaga' in img.lower():                                                    # parpadeo de fluorescente
            f_ = 0.25 if u > 0.6 and (int(u * 7) % 5 == 2 or 0.9 < u < 1.15) else 1.0   # el arranque de la fila siempre encendido
            base = Image.eval(base, lambda c: int(c * f_))
        return _recre(_rotulo_(base, tx))
    if 'pieza transferencia' in img: return _anim('transferencia', u, D, {}, idx)
    if 'pieza calendario' in img: return _rotulo_(_anim('calendario', u, D, {'desde': 0, 'hasta': 26, 'cabecera': 'AÑOS DE PRISIÓN', 'cifra': 'PETICIÓN DE LA FISCALÍA Y DE LA FAMILIA'}, idx), '')
    if 'pieza columnas' in img: return _anim('columnas', u, D, {}, idx)
    if 'pieza cita' in img: return _anim('cita', u, D, {'texto': '«participó activamente»', 'fuente': 'Auto de la jueza instructora · según EFE, 15/12/2026'}, idx)
    r = planb(tp, img, tx, frase, u, D, idx)
    if r is not None: return r
    m = re.search(r'\b(p[xf]\d+)\b', img)
    if tp in ('BANCO',) or (m and tp == 'REC'):
        cid = m.group(1) if m else next((v for kk, v in DEF.items() if kk in img.lower()), 'px204243')
        ALT = {'px262189': ['px216230', 'r3d_tubos', 'px87146', 'px262189'], 'px204243': ['px204243', 'px349087', 'px87146'], 'px123806': ['px123806', 'px123803']}
        if cid in ALT: cid = ALT[cid][idx % len(ALT[cid])]
        if cid == 'r3d_tubos':
            base = _r3d('57_laboratorio/detalle_1920.png')
        elif cid.startswith('pf'):
            fs = [os.path.join(FOTOS, f) for f in os.listdir(FOTOS) if f.startswith(cid)]
            base = Image.open(fs[0]) if fs else _placa('FALTA FOTO', cid)
        else:
            fr = _clip_frames(cid); base = Image.open(fr[min(len(fr) - 1, int(k * (len(fr) - 1)))]) if fr else _placa('FALTA CLIP', cid)
        base = _sepia(_empuje(base, k))
        if cid == 'r3d_tubos': base = _recre(base)
        if 'CAPA propia:' in img:
            capa = img.split('CAPA propia:')[-1]
            q = re.findall(r'«([^»]{6,})»', capa)
            if cid in ('px262189', 'px216230', 'px87146') and 'laboratorio' in img and _LAB.setdefault(idx, len(_LAB)) % 3 != 0:
                if q and re.search(r'cita|extracto', capa, re.I):
                    return _anim('cita', u, D, {'texto': '«' + q[0] + '»', 'fuente': 'Auto de la jueza · citado por la prensa (F07)'}, idx)
                fn = next((f for c_, f in ANIMS if c_ in capa.lower()), None)
                if fn: return con_acabado(A.FUNCS[fn], idx)(None, u + 0.8, max(D, 3.0), {})
                if 'haplotipo' in capa.lower(): return con_acabado(A.FUNCS['barras'], idx)(None, u + 1.4, max(D, 3.0), {'titulo': 'HAPLOTIPO Y'})
            ov = planb('DOC', capa, tx, frase, u, D, idx)
            if ov is None:
                fn = next((f for c_, f in ANIMS if c_ in capa.lower()), None)
                ov = con_acabado(A.FUNCS[fn], idx)(None, u, max(D, 3.0), {}) if fn else _lamina(tx or '', capa, u, D, idx)
            ov = ov.convert('RGB').resize((int(W * 0.62), int(H * 0.62)), Image.BILINEAR)
            sh = Image.new('L', (W, H), 0); x0, y0 = int(W * 0.34), int(H * 0.12)
            ImageDraw.Draw(sh).rectangle([x0 + 18, y0 + 24, x0 + ov.width + 18, y0 + ov.height + 24], fill=150); sh = sh.filter(ImageFilter.GaussianBlur(18))
            base = Image.composite(Image.new('RGB', (W, H), (8, 6, 5)), base, sh); base.paste(ov, (x0, y0))
            _ES_LAMINA[0] = False
            return base
        return _rotulo_(base, tx)
    if tp == 'CC' or img.startswith('CC'):
        nombre = img.split('(')[0].replace('CC:', '').strip()
        fs = [f for f in os.listdir(COMMONS)] if os.path.isdir(COMMONS) else []
        hit = next((f for f in fs if any(w.lower() in f.lower() for w in nombre.split()[:2])), None)
        if hit: return _rotulo_(_sepia(_empuje(Image.open(os.path.join(COMMONS, hit)), k)), tx)
        return _rotulo_(_placa('PENDIENTE COMMONS', nombre), tx)
    if tp == 'MAPA':
        return _rotulo_(_placa('MAPA OSM (por hacer)', img[:90]), tx)
    for clave, fn in ANIMS:
        if clave in img.lower():
            return _rotulo_(con_acabado(A.FUNCS[fn], idx)(None, min(u, D) + (1.0 if fn == 'arbol_y' else 0.3), max(D, 3.0) + 1.0, {}), tx if fn in ('jersey', 'mezcla', 'dos_pruebas', 'contador') else '')
    return _lamina(tx or (frase or '')[:40], img, u, D, idx)

_CC_N = {}
_FACH = {}
_LAB = {}
def _q(img):
    m = re.findall(r'«([^»]{4,})»', img); return m[0] if m else None
def _anim(fn, u, D, p, idx):
    off = {'ficha': 0.8, 'nota': 1.6, 'arbol_y': 1.0, 'sello': 0.8, 'mapa': 0.0, 'cita': 1.6, 'columnas': 1.0, 'calendario': 0.3}.get(fn, 0.3)
    return con_acabado(A.FUNCS[fn], idx)(None, u + off, max(D, 2.0) + off, p)
FICHAS = {'S.L.': ['ÚNICO ACUSADO', 'SIN SENTENCIA'], 'A.E.': ['NO ACUSADA', 'DESCARTADA POR ADN'], 'X.J.': ['NO ACUSADO', 'ARCHIVO PROVISIONAL'],
          'M.C.': ['FALLECIDA EN 2002', 'NUNCA JUZGADA'], 'MONTSERRAT': ['FALLECIDA EN 2002', 'NUNCA JUZGADA'], 'PERSONA ACUSADA': ['PERSONA ACUSADA', 'SIN SENTENCIA']}
def planb(tp, img, tx, frase, u, D, idx):
    low = img.lower(); cc_pend = (tp == 'CC' or img.startswith('CC')) and not os.listdir(COMMONS) if os.path.isdir(COMMONS) else (tp == 'CC' or img.startswith('CC'))
    capa = img.split('CAPA propia:')[-1] if 'CAPA propia:' in img else img
    cl_ = capa.lower()
    if any(k in cl_ for k in ('nota manuscrita', 'segunda nota', 'carta manuscrita', 'notas recreadas', 'nota del margen')):
        texto = _q(capa) or tx or ''
        sub = 'un feo' if 'un feo' in texto.lower() else None
        return _rotulo_(_anim('nota', u, D, {'texto': texto, 'subraya': sub}, idx), '' if texto.upper() == tx else tx)
    if re.search(r'\bficha\b', cl_) and ('ficha «' in cl_ or cl_.strip().startswith('ficha')):
        clave = next((k for k in FICHAS if k in capa.upper() or k in capa), None)
        if clave:
            nom = '—' if clave == 'PERSONA ACUSADA' else ('M.C.' if clave == 'MONTSERRAT' else clave)
            sel = re.search(r'sello «([^»]+)»', capa, re.I)
            return _anim('ficha', u, D, {'nombre': nom, 'lineas': FICHAS[clave], 'sello': sel.group(1).upper() if sel else None}, idx)
    if re.search(r'sello «', capa, re.I) and 'ficha' not in cl_:
        t = re.search(r'sello «([^»]+)»', capa, re.I).group(1).upper()
        return _anim('sello', u, D, {'texto': t[:22], 'tachado': 'tachad' in cl_}, idx)
    if 'contador' in cl_:
        return _anim('contador', u, D, {'desde': 2001, 'hasta': 2027 if '2027' in capa else 2026}, idx)
    if tp == 'MAPA':
        if 'madrid' in low: return _rotulo_(_anim('ruta', u, D, {'titulo': tx}, idx), '')
        return _anim('mapa', u, D, {'base': 'sabadell', 'zooms': [6, 8, 10, 12, 14], 'zs': [6.2, 12.5], 'pin': 'SABADELL', 'titulo': tx}, idx)
    if cc_pend:
        n = _CC_N.setdefault(idx, len(_CC_N))
        if any(k in low for k in ('jutjats', 'juzgados', 'edificio de los juzgados', 'fachada de juzgados')):
            if n % 3 == 0 and _FACH.setdefault(idx, len(_FACH)) < 4: return _rotulo_(_anim('fachada', u, D, {'titulo': 'JUZGADOS DE SABADELL', 'pisos': 4, 'cols': 11}, idx), tx)
            if n % 3 == 1: return _rotulo_(_anim('mapa', u, D, {'base': 'sabadell', 'zooms': [10, 12, 14], 'zs': [12.0, 14.3], 'pin': 'SABADELL'}, idx), tx)
            return _broll(idx, u, D, tx, u / max(D, 0.1), frase)
        if any(k in low for k in ('palau de justícia', 'audiencia', 'ciutat de la just')):
            return _rotulo_(_anim('fachada', u, D, {'titulo': 'AUDIENCIA DE BARCELONA', 'pisos': 3, 'cols': 9}, idx), tx) if (n % 2 == 0 and _FACH.setdefault(idx, len(_FACH)) < 4) else \
                   _rotulo_(_anim('mapa', u, D, {'base': 'barcelona', 'zooms': [10, 12, 14], 'zs': [10.5, 14.2], 'pin': 'BARCELONA'}, idx), tx)
        if 'wad-ras' in low:
            return _rotulo_(_anim('mapa', u, D, {'base': 'barcelona', 'zooms': [10, 12, 14], 'zs': [10.5, 13.5], 'pin': 'BARCELONA', 'titulo': 'PRISIÓN DE WAD-RAS · 2002'}, idx), '')
        if 'la mola' in low:
            return _rotulo_(_anim('mapa', u, D, {'base': 'sabadell', 'zooms': [8, 10, 12], 'zs': [9.0, 10.6], 'pin': None, 'titulo': 'SANT LLORENÇ DEL MUNT · SABADELL'}, idx), tx)
        if 'electro' in low:
            return None
        return _rotulo_(_anim('mapa', u, D, {'base': 'sabadell', 'zooms': [10, 12, 14], 'zs': [12.5, 14.6], 'pin': 'SABADELL'}, idx), tx)
    return None

def glifos():
    from fontTools.ttLib import TTFont
    cmap = TTFont(S.ELI).getBestCmap(); malos = []
    for r in P:
        for ch in set(r[2] or ''):
            if ch.strip() and ord(ch) not in cmap: malos.append((r[2], ch))
    return malos

def hoja(paso=3.0):
    m = glifos(); print('glifos sin dibujo en Special Elite:', m or 'ninguno')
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
        out = os.path.join(D0, f'hoja_montaje_v7_{"ab"[n]}.jpg'); sh.save(out, quality=82); print(out, len(ts_))
    print('total', f'{int(tot // 60)}:{tot % 60:04.1f}', 'planos', len(tl))

if __name__ == '__main__':
    hoja() if (len(sys.argv) < 2 or sys.argv[1] == 'hoja') else print('render completo: pendiente de la voz real')
