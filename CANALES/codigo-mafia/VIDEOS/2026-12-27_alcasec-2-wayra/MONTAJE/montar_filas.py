"""Montaje por filas de Alcasec 2 (doc 4 → vídeo SIN VOZ). Uso:
  python3 montar_filas.py filas [i0 i1]   # renderiza los planos (caché en FILAS/)
  python3 montar_filas.py audio           # música por actos + efectos
  python3 montar_filas.py final           # concatena + LUT + grano + subtítulos ASS + audio
Imagen: banco Pixabay revisado (MATERIAL/), gráficos propios generados aquí. Sin caras, sin logos, sin maniquíes."""
import os, sys, json, math, random, re, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
from multiprocessing import Pool

AQUI = os.path.dirname(os.path.abspath(__file__)); VID = os.path.dirname(AQUI)
H = os.path.abspath(os.path.join(VID, '../../../../ESTUDIO/herramientas/video/montaje'))
sys.path.insert(0, H); sys.path.insert(0, os.path.join(H, '3d'))
W, HH, FPS = 1920, 1080, 30
FA = os.path.join(H, 'datos', 'fuentes', 'Anton-Regular.ttf')
FI = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
FIB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
LUT = os.path.join(H, 'datos', 'lut_codigo_mafia.cube')
LOGO = os.path.abspath(os.path.join(VID, '../../MARCA/logo_canal_original.png'))
YEL, RED, WHT = (255, 205, 0), (226, 38, 46), (255, 255, 255)
FIL = os.path.join(AQUI, 'FILAS'); os.makedirs(FIL, exist_ok=True)
SAL = os.path.join(AQUI, 'SALIDA'); os.makedirs(SAL, exist_ok=True)
R = json.load(open(os.path.join(VID, 'frases_tiempos.json')))
exec(open(os.path.join(VID, 'plan_visual.py')).read())   # V


def IDX(sub):
    for j, x in enumerate(R):
        if sub in x['voz']: return j
    return -1


_F = {}
def font(p, s):
    if (p, s) not in _F: _F[(p, s)] = ImageFont.truetype(p, s)
    return _F[(p, s)]

M = os.path.join(VID, 'MATERIAL'); C = lambda f: os.path.join(M, 'clips', f); P = lambda f: os.path.join(M, 'fotos', f)
POOL = {
 'CELDA': [P('CELDA_F_553836.jpg'), C('PASILLO_144319.mp4')],
 'MOVIL': [C('CELDA_202987.mp4'), C('MOVIL2_169445.mp4')],
 'ENFERMERIA': [C('PASILLO2_397781.mp4'), C('ENFERMERIA_142527.mp4'), C('ENFERMERIA_356489.mp4'), C('ENFERMERIA_142506.mp4')],
 'PASILLO': [C('PASILLO_20837.mp4'), C('PASILLO_144319.mp4'), C('PASILLO2_28237.mp4'), C('PASILLO2_126336.mp4'), C('PASILLO2_149450.mp4'), C('PASILLO2_212475.mp4')],
 'PRISION': [C('PRISION_EXT_218979.mp4'), C('PRISION_EXT_12411.mp4'), C('PASILLO_20837.mp4'), C('PRISION2_20466.mp4'), C('PRISION2_49346.mp4')],
 'BCN': [P('BCN_PUERTO_2197678.jpg'), P('BCN_PUERTO_8000071.jpg'), P('BCN_PUERTO_2251323.jpg'), P('BCN_PUERTO_3596502.jpg')],
 'PUERTO': [C('PUERTO_N_24255.mp4'), C('PUERTO_N_23759.mp4'), C('PUERTO_N_380829.mp4'), C('PUERTO_N_385123.mp4'), P('BCN_PUERTO_2197678.jpg'), C('GRUAS_AMANECER_360536.mp4'), C('PUERTO2_216314.mp4')],
 'BARCO': [C('BARCO_32052.mp4'), C('BARCO_23544.mp4')], 'CAMION': [C('CAMION_145455.mp4'), C('CAMION_98445.mp4')], 'LANCHA': [C('LANCHA_2946.mp4')],
 'GRUAS': [C('GRUAS_AMANECER_129250.mp4'), C('GRUAS_AMANECER_360823.mp4'), C('GRUAS_AMANECER_360536.mp4')],
 'BILLETES': [C('BILLETES_133501.mp4'), C('BILLETES_3816.mp4')], 'CRIPTO': [C('CRIPTO_34616.mp4')],
 'SILUETA': [C('SILUETA_289001.mp4'), C('SILUETA_289007.mp4'), C('SILUETA_31806.mp4'), C('SILUETA_44424.mp4')],
 'PANTALLA': [C('PANTALLA_27706.mp4'), C('PANTALLA_380334.mp4'), C('PANTALLA_391370.mp4'), C('PANTALLA_380332.mp4'), C('DATOS_2176.mp4'), C('DATOS_12716.mp4'), C('DATOS_5364.mp4')],
 'FOLIOS': [C('FOLIOS_143683.mp4'), C('CARTA_100344.mp4'), C('CARTA_8851.mp4')], 'GOTA': [C('GOTA_199596.mp4')], 'HABITACION': [C('HABITACION_181093.mp4'), C('HABITACION_377388.mp4')],
 'CAMARA': [C('CAMARA_320453.mp4')], 'MECHERO': [C('MECHERO_34413.mp4'), C('MECHERO_38618.mp4')], 'RELOJ': [C('RELOJ_26452.mp4'), C('RELOJ_113733.mp4')],
 'VAULT': [P('BANCO_F_4715104.jpg')], 'JUSTICIA': [C('JUSTICIA_198896.mp4')], 'ESCALERA': [C('ESCALERA_49421.mp4')],
 'DISCO': [C('DISCO_19179.mp4'), C('DISCO_73328.mp4')], 'PUERTA': [C('PUERTA_6714.mp4'), C('PUERTA_153991.mp4'), C('CELDA2_203363.mp4'), C('CELDA2_187666.mp4')], 'TIERRA': [C('TIERRA_8947.mp4'), C('TIERRA_26070.mp4'), C('TIERRA_4788.mp4')],
 'MADRID': [P('MADRID_SKY_2287775.jpg'), P('MADRID_SKY_1999645.jpg'), P('MADRID_F_2708993.jpg'), P('MADRID_SKY_6795304.jpg')],
}
REGLAS = [  # (palabras, tipo)
 (['pantalla final'], 'END'), (['logo original'], 'LOGO'), (['sat:', 'sat ', 'zoom desde el satélite', 'mapa de españa', 'mapa con'], 'MAPA'),
 (['nota:', 'nota ', 'cita en pantalla', 'cita '], 'NOTA'), (['corcho', 'ficha', 'tablero', 'recortes'], 'CORCHO'),
 (['tierra entera', 'earth'], 'TIERRA'), (['mano anónima con móvil', 'el móvil', 'móvil encendido', 'pantalla del móvil'], 'MOVIL'), (['celda'], 'CELDA'),
 (['enfermer', 'hospital', 'camilla'], 'ENFERMERIA'), (['pasillo'], 'PASILLO'), (['prision_ext', 'muro', 'garita', 'patio de prisión', 'alambre'], 'PRISION'),
 (['barcelona'], 'BCN'), (['barco'], 'BARCO'), (['camión'], 'CAMION'), (['lancha'], 'LANCHA'), (['grúas al amanecer'], 'GRUAS'),
 (['puerto', 'grúa', 'contenedor', 'terminal'], 'PUERTO'), (['billete', 'bolsa de', 'dinero'], 'BILLETES'), (['cripto', 'monedero', 'moneda digital'], 'CRIPTO'),
 (['silueta', 'manos tecleando', 'encapuchado'], 'SILUETA'), (['servidor', 'pantalla:', 'pantalla con', 'cursor', 'tabla', 'filas de datos', 'datos que pasan'], 'PANTALLA'),
 (['folio', 'papel'], 'FOLIOS'), (['gota'], 'GOTA'), (['habitación', 'portátil'], 'HABITACION'), (['cámara de vigilancia'], 'CAMARA'), (['mechero'], 'MECHERO'),
 (['reloj'], 'RELOJ'), (['cámara acorazada', 'banco_esp', 'disco duro + candado'], 'VAULT'), (['balanza', 'estatua', 'toga', 'estrado'], 'JUSTICIA'),
 (['escalera'], 'ESCALERA'), (['disco duro'], 'DISCO'), (['puerta que se abre', 'puerta que se cierra'], 'PUERTA'), (['audiencia', 'ministerio', 'madrid'], 'MADRID'),
]


def _punch():
    out, last = set(), -99
    for j, x in enumerate(R):
        an, inte = V[j][2].lower(), V[j][5]
        if ('punch' in an or inte == 'punch-in') and x['t'] - last >= 20: out.add(j); last = x['t']
    return out


def tipo_de(im):
    s = im.lower()
    if s.startswith('graf'): return 'MAPA' if ('mapa' in s or 'ruta ecuador' in s) else 'GRAF'
    if s.startswith('nota/'): return 'NOTA'
    for ws, t in REGLAS:
        if any(w in s for w in ws): return t
    return 'GRAF'


PUNCH = None
LOGO_I = max(j for j, x in enumerate(R) if x['b'].startswith('0:02'))


def segmentos():
    seg = []
    for i, x in enumerate(R):
        a = x['t']; b = R[i + 1]['t'] if i + 1 < len(R) else x['t'] + x['d'] + 0.4
        if i == LOGO_I:
            b12 = x['t'] + x['d'] + 0.15; seg.append(dict(i=i, a=a, b=b12)); seg.append(dict(i='L', a=b12, b=b)); continue
        seg.append(dict(i=i, a=a, b=b))
    fin = seg[-1]['b']; seg.append(dict(i='E', a=fin, b=fin + 12.0)); seg.append(dict(i='C', a=fin + 12.0, b=fin + 16.5))
    return seg


# ------------------------------------------------------------------ fondos
def _aclara(fr):
    m = float(fr[::8, ::8].mean())
    if m >= 38: return fr
    g = min(2.2, 50 / max(m, 8))
    return np.clip(fr.astype(np.float32) * g, 0, 255).astype(np.uint8)


def frames_fondo(src, n, seed, mov):
    """Devuelve generador de n frames RGB (np) del clip o foto con movimiento."""
    rng = random.Random(seed)
    if src.endswith('.jpg'):
        im = Image.open(src).convert('RGB'); im = ImageOps.fit(im, (int(W * 1.25), int(HH * 1.25)), Image.LANCZOS)
        dx, dy = rng.uniform(-1, 1), rng.uniform(-1, 1)
        for k in range(n):
            u = k / max(1, n - 1)
            z = 1.0 + (0.06 * u if mov != 'out' else 0.06 * (1 - u)) + (0.12 * (1 - ease(k / 5)) if mov == 'punch' else 0)
            w2, h2 = int(im.width / 1.25 / z), int(im.height / 1.25 / z)
            cx = im.width / 2 + dx * 60 * (u - .5); cy = im.height / 2 + dy * 40 * (u - .5)
            yield np.asarray(im.crop((int(cx - w2 / 2), int(cy - h2 / 2), int(cx + w2 / 2), int(cy + h2 / 2))).resize((W, HH), Image.BILINEAR))
        return
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout or 5)
    off = rng.uniform(0, max(0, dur - n / FPS - 0.2))
    v = 0.06 / max(1, n)
    zexp = {'push': f"1+{v:.6f}*on", 'out': f"1.07-{v:.6f}*on", 'punch': f"if(lt(on,4),1+0.04*on,1.16-{v:.6f}*(on-4))"}.get(mov, f"1+{v:.6f}*on")
    cmd = ['ffmpeg', '-v', 'error', '-ss', f'{off:.2f}', '-stream_loop', '-1', '-i', src, '-frames:v', str(n),
           '-vf', f"scale={W}:{HH}:force_original_aspect_ratio=increase,crop={W}:{HH},fps={FPS},zoompan=z='{zexp}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{HH}:fps={FPS}",
           '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    pr = subprocess.Popen(cmd, stdout=subprocess.PIPE); last = None
    for k in range(n):
        b = pr.stdout.read(W * HH * 3)
        if len(b) < W * HH * 3:
            b = last if last is not None else bytes(W * HH * 3)
        last = b; yield _aclara(np.frombuffer(b, np.uint8).reshape(HH, W, 3))
    pr.stdout.close(); pr.wait()


def fondo_oscuro(k, n, seed):
    rng = np.random.default_rng(seed); y, x = np.mgrid[0:HH:4, 0:W:4]
    g = np.exp(-(((x - W / 2) / (W * 0.7)) ** 2 + ((y - HH / 2) / (HH * 0.7)) ** 2))
    base = (np.stack([12 + 22 * g, 14 + 24 * g, 20 + 30 * g], -1)).astype(np.uint8)
    im = Image.fromarray(base).resize((W, HH), Image.BILINEAR)
    d = ImageDraw.Draw(im, 'RGBA'); off = (k * 0.6) % 80
    for gx in range(-80, W + 80, 80):
        d.line([(gx + off, 0), (gx + off, HH)], fill=(255, 255, 255, 10))
    for gy in range(0, HH, 80):
        d.line([(0, gy), (W, gy)], fill=(255, 255, 255, 8))
    return im


# ------------------------------------------------------------------ capas
def ease(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3


DUR_T = [0]


def texto_grande(img, txt, u, y=None, size=118, color=WHT, clave=None, anim=''):
    if not txt or txt == '—': return
    txt = txt.replace('→', '›').replace('↔', '·')
    d = ImageDraw.Draw(img, 'RGBA'); f = font(FA, size)
    lines = [txt] if d.textlength(txt, font=f) < W - 160 else _partir(txt, f, d)
    y0 = y if y is not None else 110
    a = ease(u / 0.27) * (1 - ease((u - (DUR_T[0] - 0.2)) / 0.2)) if DUR_T[0] else ease(u / 0.27); sc = 1.0
    y0 += 10 * (1 - ease(u / 0.27))
    for j, ln in enumerate(lines):
        if 'escribe' in anim:
            ln = ln[:max(1, int(len(ln) * min(1, u / 0.6)))]
        fs = font(FA, int(size * sc)); tw = d.textlength(ln, font=fs)
        x = (W - tw) / 2; yy = y0 + j * int(size * 1.05) - (sc - 1) * size / 2
        col = YEL if (clave and clave in ln) or color == YEL else color
        d.text((x, yy), ln, font=fs, fill=col + (int(255 * a),), stroke_width=7, stroke_fill=(0, 0, 0, int(230 * a)))
        if 'subray' in anim and j == len(lines) - 1:
            bw = tw * ease((u - 0.15) / 0.4); d.rectangle([x, yy + size * 1.02, x + bw, yy + size * 1.02 + 10], fill=YEL + (int(255 * a),))
        if 'tach' in anim:
            bw = tw * ease((u - 0.25) / 0.3); d.rectangle([x - 10, yy + size * 0.55, x - 10 + bw + 20, yy + size * 0.55 + 12], fill=RED + (240,))


def _partir(txt, f, d):
    ws = txt.split(); out = ['']
    for w in ws:
        if d.textlength((out[-1] + ' ' + w).strip(), font=f) > W - 200: out.append(w)
        else: out[-1] = (out[-1] + ' ' + w).strip()
    return out


def circulo(img, u, cx=W / 2, cy=HH * 0.56, r=230):
    d = ImageDraw.Draw(img, 'RGBA'); k = ease(u / 0.35)
    d.arc([cx - r, cy - r * 0.62, cx + r, cy + r * 0.62], start=-90, end=-90 + 360 * k, fill=RED + (235,), width=12)


def sello(img, txt, u):
    if u < 0.1: return
    L = Image.new('RGBA', (900, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([10, 10, 890, 250], radius=24, outline=RED + (255,), width=14)
    d.text((450, 130), txt, font=font(FA, 150), fill=RED + (255,), anchor='mm')
    sc = 1.6 - 0.6 * ease((u - 0.1) / 0.15); L = L.rotate(-8, expand=True, resample=Image.BICUBIC)
    L = L.resize((int(L.width * sc * 0.8), int(L.height * sc * 0.8)), Image.BILINEAR)
    img.alpha_composite(L, (int(W / 2 - L.width / 2), int(HH * 0.55 - L.height / 2)))


def vineta(img, fuerza=0.55):
    if not hasattr(vineta, 'm'):
        y, x = np.mgrid[0:HH, 0:W]; r = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - HH / 2) / (HH / 2)) ** 2)
        vineta.m = Image.fromarray(np.uint8(np.clip((r - 0.55) / 0.8, 0, 1) * 255))
    blk = Image.new('RGBA', (W, HH), (0, 0, 0, 0)); blk.putalpha(vineta.m.point(lambda v: int(v * fuerza)))
    img.alpha_composite(blk)


def recreacion(img):
    d = ImageDraw.Draw(img, 'RGBA'); d.text((W - 44, 40), 'RECREACIÓN', font=font(FI, 26), fill=(255, 255, 255, 150), anchor='ra')


def rotulo_fuente(img, txt):
    d = ImageDraw.Draw(img, 'RGBA'); f = font(FI, 30); tw = d.textlength(txt, font=f)
    d.rectangle([40, HH - 210, 40 + tw + 30, HH - 165], fill=(0, 0, 0, 170)); d.text((55, HH - 205), txt, font=f, fill=(230, 230, 230, 255))


# ------------------------------------------------------------------ gráficos
def siluetas(img, n, encendidas, u, col=RED):
    d = ImageDraw.Draw(img, 'RGBA'); cols = 14 if n > 14 else n; filas = math.ceil(n / cols)
    s = 70; x0 = W / 2 - cols * s / 2; y0 = HH * 0.5 - filas * s * 1.4 / 2
    for k in range(n):
        x = x0 + (k % cols) * s + s / 2; y = y0 + (k // cols) * s * 1.5
        on = k < encendidas * ease(u / 0.8) * 1.0 + 0.001
        c = col + (255,) if on else (90, 96, 110, 255)
        d.ellipse([x - 12, y - 34, x + 12, y - 10], fill=c); d.rounded_rectangle([x - 20, y - 6, x + 20, y + 40], radius=16, fill=c)


def mapa_png(bb, pins, ruta):
    if os.path.exists(ruta): return Image.open(ruta)
    import escenas3d as E3
    pol = E3._ne_poligonos(bb, 0.5); w, h = 2400, 1350
    y_, x_ = np.mgrid[0:h, 0:w]; sea = np.stack([10 + 8 * (y_ / h), 20 + 14 * (y_ / h), 34 + 20 * (y_ / h)], -1).astype(np.uint8)
    im = Image.fromarray(sea); d = ImageDraw.Draw(im, 'RGBA')
    for gx in range(0, w, 120): d.line([(gx, 0), (gx, h)], fill=(120, 160, 200, 18))
    for gy in range(0, h, 120): d.line([(0, gy), (w, gy)], fill=(120, 160, 200, 18))
    X = lambda lo: (lo - bb[0]) / (bb[1] - bb[0]) * w; Y = lambda la: (bb[3] - la) / (bb[3] - bb[2]) * h
    for pl in pol:
        pts = [(X(a), Y(b)) for a, b in pl]
        if len(pts) > 2: d.polygon(pts, fill=(58, 66, 78), outline=(170, 205, 235))
    g = im.filter(ImageFilter.GaussianBlur(6)); im = Image.blend(im, g, 0.25)
    im.save(ruta); return im


SITIOS = {'ESTREMERA': (-3.11, 40.06), 'MADRID': (-3.70, 40.42), 'CANTABRIA': (-3.80, 43.30), 'BARCELONA': (2.17, 41.36), 'ANDORRA': (1.52, 42.51),
          'VALENCIA': (-0.32, 39.45), 'ALGECIRAS': (-5.44, 36.13), 'BILBAO': (-3.03, 43.34), 'VIGO': (-8.73, 42.24)}


RUTA = [(-79.9, -2.2), (-76.8, 18.0), (2.17, 41.36)]


def ruta_frame(k, n):
    bb = (-90, 10, -8, 50); base = mapa_png(bb, [], os.path.join(FIL, 'mapa_atl.png')).convert('RGBA')
    X = lambda lo: (lo - bb[0]) / (bb[1] - bb[0]) * base.width; Y = lambda la: (bb[3] - la) / (bb[3] - bb[2]) * base.height
    u = k / max(1, n - 1); d = ImageDraw.Draw(base, 'RGBA'); pts = [(X(a), Y(b)) for a, b in RUTA]
    tot = ease(u / 0.8) * 2
    for j in range(2):
        f = max(0, min(1, tot - j))
        if f <= 0: continue
        (x0, y0), (x1, y1) = pts[j], pts[j + 1]; d.line([x0, y0, x0 + (x1 - x0) * f, y0 + (y1 - y0) * f], fill=RED + (255,), width=9)
    for j, (nom, (x, y)) in enumerate(zip(['ECUADOR', 'JAMAICA', 'BARCELONA'], pts)):
        if tot >= j - 0.05:
            d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=RED + (255,)); d.text((x + 24, y - 40), nom, font=font(FA, 70), fill=WHT + (255,), stroke_width=6, stroke_fill=(0, 0, 0, 220))
    z = 1.05 + 0.05 * u; cw, ch = base.width / z, base.height / z
    return base.crop((int((base.width - cw) / 2), int((base.height - ch) / 2), int((base.width + cw) / 2), int((base.height + ch) / 2))).resize((W, HH), Image.BILINEAR)


def mapa_frame(k, n, row, txt):
    if 'ruta' in (row or '').lower() and 'ecuador' in (row or '').lower(): return ruta_frame(k, n)
    bb = (-10.5, 4.8, 35.5, 44.3); base = mapa_png(bb, [], os.path.join(FIL, 'mapa_esp.png'))
    s = (row or '').upper() + ' ' + (txt or '').upper()
    pins = [p for p in SITIOS if p in s]
    if 'MADRID Y CANTABRIA' in s or 'MADRID Y EN CANTABRIA' in s: pins = ['MADRID', 'CANTABRIA']
    if not pins: pins = ['BARCELONA'] if 'PUERTO' in s or 'BARCELONA' in s else ['MADRID']
    if '¿?' in s or 'VARIOS PUERTOS' in s: pins = ['BARCELONA', 'VALENCIA', 'ALGECIRAS', 'BILBAO', 'VIGO']
    tgt = SITIOS[pins[0]]; u = k / max(1, n - 1)
    X = (tgt[0] - bb[0]) / (bb[1] - bb[0]) * base.width; Y = (bb[3] - tgt[1]) / (bb[3] - bb[2]) * base.height
    z = 1.0 + (1.3 if len(pins) == 1 else 0.4) * ease(u * 1.1)
    if 'zoom out' in (row or '').lower(): z = 3.2 - 2.2 * ease(u)
    cw, ch = base.width / z, base.height / z
    cx = base.width / 2 + (X - base.width / 2) * min(1, (z - 1) / 2.2 + 0.2); cy = base.height / 2 + (Y - base.height / 2) * min(1, (z - 1) / 2.2 + 0.2)
    cx = min(max(cx, cw / 2), base.width - cw / 2); cy = min(max(cy, ch / 2), base.height - ch / 2)
    im = base.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((W, HH), Image.BILINEAR).convert('RGBA')
    d = ImageDraw.Draw(im, 'RGBA')
    for j, p in enumerate(pins):
        lo, la = SITIOS[p]; px = ((lo - bb[0]) / (bb[1] - bb[0]) * base.width - (cx - cw / 2)) * W / cw; py = ((bb[3] - la) / (bb[3] - bb[2]) * base.height - (cy - ch / 2)) * HH / ch
        a = ease((u - 0.15 - j * 0.1) / 0.2)
        if a <= 0: continue
        pr = 18 + 30 * ((k / 12 + j) % 1)
        d.ellipse([px - pr, py - pr, px + pr, py + pr], outline=RED + (int(180 * (1 - (k / 12 + j) % 1)),), width=4)
        d.ellipse([px - 16, py - 16, px + 16, py + 16], fill=RED + (255,), outline=WHT + (255,), width=3)
        lab = '¿?' if len(pins) > 3 else p
        d.text((px + 26, py - 44), lab, font=font(FA, 84), fill=WHT + (int(255 * a),), stroke_width=7, stroke_fill=(0, 0, 0, 220))
    return im


BOARD = [('ALCASEC', 0, 'apodo'), ('ESTREMERA', IDX('módulos cinco y seis'), 'prisión'), ('PUNTO NEUTRO', IDX('Octubre de 2022'), 'oct. 2022'), ('HOLALUZ', IDX('Holaluz'), '37.000 clientes'),
         ('BORRASKA', IDX('Operación Borraska'), 'mayo 2025'), ('F. MARTÍNEZ', IDX('Francisco Martínez.'), 'ex n.º 2 de Interior'), ('WAYRA', IDX('Operación Wayra'), 'dic. 2026'), ('EL PUERTO', IDX('Según la policía, accedía'), 'según la policía'),
         ('PLÁTANOS', IDX('episodio que los investigadores'), 'Ecuador → Barcelona')]
BPOS = [(1200, 380), (560, 420), (1840, 420), (420, 900), (900, 980), (1500, 980), (1980, 900), (1200, 700), (2100, 620)]
FOCO0 = {'El hacker más famoso': 0, 'cómo los pillan': 1, 'tira del hilo': 1, 'lleva a una celda': 1, 'José Luis Huertas tiene': 0, 'detenciones empiezan': 3, 'Francisco Martínez.': 5,
         'En la misma causa': 4, 'No eran los únicos': 4, 'novena detención': 4, 'su madre y su novia': 6, 'Hasta aquí, droga': 6, 'episodio que los investigadores': 8,
         'cómo terminó el plan': 7, 'lo más sorprendente de todo': 7, 'imposible de pillar': 0, 'una madre detenida': 7, 'nueva investigación': 6}
FOCO = {IDX(k): v for k, v in FOCO0.items()}


def corcho_frame(k, n, row, txt, seed):
    rt = os.path.join(FIL, 'corcho.png')
    if not os.path.exists(rt):
        import escenas3d as E3; E3.corcho_png(rt, 2400, 1400)
    base = Image.open(rt).convert('RGBA'); d = ImageDraw.Draw(base, 'RGBA'); u = k / max(1, n - 1)
    vis = [j for j, b in enumerate(BOARD) if b[1] <= seed]; foco = FOCO.get(seed)
    for a_, b_ in ((0, 1), (0, 2), (2, 3), (0, 4), (4, 5), (1, 6), (6, 7), (0, 7)):
        if a_ in vis and b_ in vis:
            d.line([BPOS[a_][0], BPOS[a_][1] - 120, BPOS[b_][0], BPOS[b_][1] - 120], fill=RED + (200,), width=5)
    rng = random.Random(7)
    for j in vis:
        nom, _, sub = BOARD[j]; x, y = BPOS[j]; on = (foco == j) or foco is None
        card = Image.new('RGBA', (440, 270), (236, 230, 216, 255) if on else (170, 165, 155, 255)); cd = ImageDraw.Draw(card)
        cd.rectangle([0, 0, 440, 54], fill=(40, 40, 46, 255)); cd.text((18, 10), 'EXPEDIENTE', font=font(FIB, 28), fill=(230, 230, 230))
        cd.text((220, 140), nom, font=font(FA, 70 if len(nom) < 10 else 54), fill=(20, 20, 24), anchor='mm'); cd.text((220, 215), sub, font=font(FI, 30), fill=(70, 70, 76), anchor='mm')
        card = card.rotate(rng.uniform(-5, 5), expand=True, resample=Image.BICUBIC)
        sh = Image.new('RGBA', card.size, (0, 0, 0, 120)); base.alpha_composite(sh, (int(x - card.width / 2 + 12), int(y - card.height / 2 + 14)))
        base.alpha_composite(card, (int(x - card.width / 2), int(y - card.height / 2)))
        d.ellipse([x - 13, y - 140, x + 13, y - 114], fill=RED + (255,))
        if foco == j:
            r_ = 260; kk = ease(u / 0.4); d.arc([x - r_, y - r_ * 0.7, x + r_, y + r_ * 0.7], -90, -90 + 360 * kk, fill=RED + (240,), width=12)
    if foco is not None:
        fx, fy = BPOS[foco]; z = 1.25 + 0.25 * ease(u)
    else:
        fx, fy = 1200, 700; z = 1.0 + 0.1 * u
    cw, ch = 2400 / z, 1350 / z; cx = min(max(fx, cw / 2), 2400 - cw / 2); cy = min(max(fy, ch / 2), 1400 - ch / 2)
    return base.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((W, HH), Image.BILINEAR)


def corcho_frame_viejo(k, n, row, txt, seed):
    rt = os.path.join(FIL, 'corcho.png')
    if not os.path.exists(rt):
        import escenas3d as E3; E3.corcho_png(rt, 2400, 1400)
    base = Image.open(rt).convert('RGBA'); d = ImageDraw.Draw(base, 'RGBA'); rng = random.Random(seed)
    etiquetas = [e.strip() for e in re.split(r'[·→]', txt or '') if e.strip() and e.strip() != '—'] or ['EXPEDIENTE']
    pos = [(700, 560), (1500, 480), (1150, 960), (520, 1050), (1800, 1000)][:len(etiquetas)]
    u = k / max(1, n - 1)
    for j, (et, (x, y)) in enumerate(zip(etiquetas, pos)):
        a = ease((u - j * 0.15) / 0.2)
        if a <= 0: continue
        card = Image.new('RGBA', (520, 300), (236, 230, 216, 255)); cd = ImageDraw.Draw(card)
        cd.rectangle([0, 0, 520, 60], fill=(40, 40, 46, 255)); cd.text((20, 12), 'EXPEDIENTE', font=font(FIB, 30), fill=(230, 230, 230))
        f = font(FA, 64 if len(et) < 14 else 46); cd.text((260, 180), et, font=f, fill=(20, 20, 24), anchor='mm')
        card = card.rotate(rng.uniform(-6, 6), expand=True, resample=Image.BICUBIC)
        base.alpha_composite(card, (int(x - card.width / 2), int(y - card.height / 2)))
        d.ellipse([x - 14, y - 160, x + 14, y - 132], fill=RED + (255,))
    for j in range(1, len(pos)):
        if u > 0.2 + j * 0.15: d.line([pos[j - 1][0], pos[j - 1][1] - 146, pos[j][0], pos[j][1] - 146], fill=RED + (230,), width=6)
    z = 1.0 + 0.12 * u; cw, ch = 2400 / 1.25 / z, 1350 / 1.25 / z
    cx, cy = 1200 + 80 * math.sin(seed + u), 700
    return base.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((W, HH), Image.BILINEAR)


NOTA_TXT0 = {
 'Eso es lo que dice': ('SEGÚN LA POLICÍA NACIONAL', 'Un preso dirigía una organización desde su celda y, con un móvil, accedía a la intranet de un puerto español.', 'Fuente: nota de prensa del Ministerio del Interior (resumen)'),
 'Y acceso a la intranet': ('SEGÚN LA INVESTIGACIÓN', 'En el móvil: comunicaciones con personas de redes de narcotráfico y acceso a la intranet de un puerto.', 'Fuente: Infobae, 05/12/2026, con información de EFE'),
 'Martínez lo negó': ('SU VERSIÓN, SEGÚN LO PUBLICADO', 'Francisco Martínez: solo le ofreció apoyo y asesoramiento como abogado.', 'Fuente: Infobae/EFE, 04/12/2026'),
 'cuatro pasan a disposición': ('A DISPOSICIÓN JUDICIAL, COMO PRESUNTOS AUTORES', 'Organización criminal · contra la salud pública · blanqueo de capitales · daños informáticos · falsedad documental', 'Fuente: Infobae, 05/12/2026'),
 'hizo saltar todas las alarmas': ('OPERACIÓN WAYRA', 'Siete detenidos en Madrid y Cantabria… y una última frase.', 'Fuente: Infobae, 05/12/2026'),
 'Según la policía, accedía': ('SEGÚN LA POLICÍA', 'Accedía desde la cárcel a la intranet de un puerto español y ofrecía sus servicios a organizaciones de narcotráfico.', 'Fuente: Infobae, 05/12/2026 (resumen de la nota policial)'),

 'La nota oficial no lo dice': ('LO QUE DICE LA NOTA', 'Habla de «un puerto español». No dice cuál.', 'Fuente: nota de prensa del Ministerio del Interior'),
 'consideran real el acceso': ('SEGÚN EL INDEPENDIENTE', 'Un acceso real al sistema de gestión de contenedores. El plan se desarticuló «antes de que el sistema manipulado llegara a funcionar».', 'Fuente: El Independiente, 12/12/2026'),
}
NOTA_TXT = {IDX(k): v for k, v in NOTA_TXT0.items()}


def nota_frame(k, n, row, txt, voz, i=None):
    im = fondo_oscuro(k, n, 3).convert('RGBA'); u = k / max(1, n - 1)
    paper = Image.new('RGBA', (1280, 760), (244, 241, 233, 255)); d = ImageDraw.Draw(paper)
    cab, cita, fuente = NOTA_TXT.get(i, ('INFORMACIÓN PUBLICADA', voz, 'Fuente: ver descripción'))
    d.rectangle([0, 0, 1280, 90], fill=(28, 32, 40, 255)); d.text((40, 24), cab, font=font(FIB, 34), fill=(235, 235, 235))
    f = font('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 52); lines = []; cur = ''
    for w in cita.split():
        if d.textlength((cur + ' ' + w).strip(), font=f) > 1160: lines.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    lines.append(cur)
    for j, ln in enumerate(lines[:7]):
        y = 150 + j * 80; d.text((60, y), ln, font=f, fill=(25, 25, 30))
        hl = ease((u - 0.2 - j * 0.08) / 0.3)
        if hl > 0: d.rectangle([56, y + 58, 56 + d.textlength(ln, font=f) * hl, y + 70], fill=YEL + (255,))
    d.text((60, 700), fuente, font=font(FI, 28), fill=(90, 90, 96))
    sc = 0.92 + 0.08 * ease(u); p2 = paper.resize((int(1280 * sc), int(760 * sc)), Image.BILINEAR).rotate(-1.5, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(p2, (int(W / 2 - p2.width / 2), int(HH / 2 - p2.height / 2 + 40)))
    return im


CTX = ['PASILLO', 'PANTALLA', 'PUERTO', 'SILUETA', 'PRISION']


def graf_frame(k, n, row, txt, seed, fr=None):
    u = k / max(1, n - 1); low = (row or '').lower()
    if fr is not None:
        b = Image.fromarray(fr).resize((240, 135), Image.BILINEAR).filter(ImageFilter.GaussianBlur(4)).resize((W, HH), Image.BILINEAR)
        im = Image.blend(b, Image.new('RGB', (W, HH), (6, 8, 12)), 0.50).convert('RGBA'); vineta(im, 0.6)
    else:
        im = fondo_oscuro(k, n, seed).convert('RGBA')
    m = re.search(r'(\d+)', txt or '')
    mg = re.match(r'^(\d[\d.]*)\s*(%|\.ª)?\s*(.*)$', (txt or '').strip())
    if mg and 1900 <= int(mg.group(1).replace('.', '')) <= 2100 and not mg.group(2): mg = None
    if mg and 'silueta' not in low:
        val = int(mg.group(1).replace('.', '')); cur = int(val * ease(u / 0.7)) if val > 3 else val
        num = (f"{cur:,}".replace(',', '.') if val >= 10000 else str(cur)) + (mg.group(2) or ''); d = ImageDraw.Draw(im, 'RGBA')
        d.text((W / 2, HH / 2 - 60), num, font=font(FA, 330), fill=YEL + (255,), anchor='mm', stroke_width=10, stroke_fill=(0, 0, 0, 220))
        if mg.group(3): d.text((W / 2, HH / 2 + 170), mg.group(3), font=font(FA, 90), fill=WHT + (255,), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0, 220))
        im.info['num'] = True
    if 'silueta' in low and m:
        tot = 10 if '10 siluetas' in low else int(m.group(1)); on = 9 if '9 se encienden' in low else int(m.group(1))
        siluetas(im, tot, on, u)
    return im


# ------------------------------------------------------------------ render de un segmento
CAPS0 = [('Todo empieza con un número', 'CAPÍTULO 1', 'VEINTIOCHO'), ('Octubre de 2022', 'CAPÍTULO 2', 'EL CHAVAL QUE ENTRÓ EN TODO'),
         ('una oficina dentro de una celda', 'CAPÍTULO 3', 'LA OFICINA EN LA CELDA'), ('Gran parte de la cocaína', 'CAPÍTULO 4', 'EL PUERTO'), ('Porque aquí viene el dato', 'CAPÍTULO 5', 'POR QUÉ FALLÓ')]
CAPS = {IDX(a): (b, c) for a, b, c in CAPS0}


def tarjeta_capitulo(img, u, num, tit):
    if u > 2.0: return img
    a = ease(u / 0.25) * (1 - ease((u - 1.7) / 0.3))
    L = Image.new('RGBA', (W, HH), (0, 0, 0, int(150 * a))); d = ImageDraw.Draw(L)
    d.text((W / 2, HH / 2 - 70), num, font=font(FA, 64), fill=YEL + (int(255 * a),), anchor='mm')
    d.text((W / 2, HH / 2 + 20), tit, font=font(FA, 120), fill=WHT + (int(255 * a),), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0, int(200 * a)))
    tw = d.textlength(tit, font=font(FA, 120)); d.rectangle([W / 2 - tw / 2 * ease(u / 0.6), HH / 2 + 100, W / 2 + tw / 2 * ease(u / 0.6), HH / 2 + 108], fill=RED + (int(255 * a),))
    img.alpha_composite(L); return img


TX_OVR = {}
_ba = np.zeros((HH, W, 4), np.uint8); _ba[..., 3] = (np.clip(1 - np.arange(HH) / 230, 0, 1) ** 1.5 * 200).astype(np.uint8)[:, None]
BANDA = Image.fromarray(_ba, 'RGBA')


def usados():
    """Archivos de material que aparecen en el montaje."""
    us = set()
    for i, (T, s1, s2, sg1) in FUENTES.items():
        for x in (s1, s2):
            if x: us.add(os.path.basename(x))
    us.add('CELDA_F_553836.jpg'); us.add('SILUETA_201748.mp4')
    return us


def creditos():
    cat = []
    for f in ('catalogo.json', 'catalogo2.json', 'catalogo_fotos.json'):
        pth = os.path.join(M, f)
        if os.path.exists(pth): cat += json.load(open(pth))
    us = usados(); out = {}
    for x in cat:
        b = os.path.basename(x['file'])
        if b in us and b not in out: out[b] = x
    return out


def creditos_lineas():
    cr = creditos(); autores = sorted({x['autor'] for x in cr.values()}, key=str.lower)
    lin = ['Vídeo y fotografía de archivo: Pixabay · licencia de contenido de Pixabay', '']
    for k in range(0, len(autores), 4): lin.append('  ·  '.join(autores[k:k + 4]))
    lin += ['', 'Mapas: Natural Earth (dominio público)', 'Recreaciones con imagen de archivo. Ninguna imagen muestra a las personas del caso.']
    return lin


def escribir_creditos():
    cr = creditos(); p_ = os.path.join(VID, 'CREDITOS_IMAGEN.txt')
    with open(p_, 'w') as fh:
        fh.write('Créditos de imagen · Alcasec 2 (pegar en la descripción)\n\n')
        fh.write('Vídeo y fotografía de archivo de Pixabay (licencia de contenido de Pixabay: uso libre, atribución no obligatoria):\n')
        for b, x in sorted(cr.items()): fh.write(f"- {x['autor']} · {x['pagina']}\n")
        fh.write('\nMapas: Natural Earth (naturalearthdata.com), dominio público.\n')
    return p_


def render_seg(sg):
    i = sg['i']; n = max(1, round((sg['b'] - sg['a']) * FPS)); out = os.path.join(FIL, f'f_{i}.mp4')
    if os.path.exists(out) and not os.environ.get('REHACER'): return out
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    if i == 'C':
        lin = creditos_lineas(); f1, f2 = font(FIB, 34), font(FI, 24); alto = 60 + 34 * len(lin)
        for k in range(n):
            u = k / max(1, n - 1); img = Image.new('RGBA', (W, HH), (0, 0, 0, 255)); d = ImageDraw.Draw(img)
            y0 = HH * 0.75 - u * (alto - HH * 0.35)
            d.text((W / 2, y0), 'CRÉDITOS DE IMAGEN', font=f1, fill=(255, 210, 0, 255), anchor='mm')
            for j, t_ in enumerate(lin):
                yy = y0 + 60 + 34 * j
                if -40 < yy < HH + 40: d.text((W / 2, yy), t_, font=f2, fill=(200, 200, 200, 255), anchor='mm')
            enc.stdin.write(np.asarray(img.convert('RGB')).tobytes())
        enc.stdin.close(); enc.wait(); return out
    if i in ('L', 'E'):
        import motor as MO
        bg = Image.open(P('CELDA_F_553836.jpg')).convert('RGB'); bg = ImageOps.fit(bg, (W, HH)).filter(ImageFilter.GaussianBlur(3))
        bg = Image.blend(bg, Image.new('RGB', (W, HH), (0, 0, 0)), 0.45)
        for k in range(n):
            img = bg.copy().convert('RGBA'); u = k / FPS
            img = MO.logo(img, u, n / FPS, dict(ruta=LOGO)) if i == 'L' else MO.pantalla_final(img, u, n / FPS, {})
            enc.stdin.write(np.asarray(img.convert('RGB')).tobytes())
        enc.stdin.close(); enc.wait(); return out
    im_s, tx, an, tr, so, inte, ca = V[i]; voz = R[i]['voz']; tx = TX_OVR.get(i, tx); T = tipo_de(im_s); low = im_s.lower(); al = an.lower()
    mov = 'punch' if i in PUNCH else ('out' if 'zoom out' in al else 'push')
    DUR_T[0] = n / FPS
    fondo = None; T, s1, s2, sg1 = FUENTES[i]
    if s1: fondo = frames_fondo(s1, n, i if sg1 == 0 else i + 100, mov if sg1 == 0 else 'push')
    congel = None; t_cong = 0.45 * n if ('congel' in al or inte == 'congelado') else None
    corte = None; fondo2 = None
    if s2:
        corte = n // 2; fondo2 = frames_fondo(s2, n - corte, i + 500, 'out')
    clave = None
    for k in range(n):
        u = k / FPS
        if T == 'MAPA': img = mapa_frame(k, n, im_s, tx)
        elif T == 'CORCHO': img = corcho_frame(k, n, im_s, tx, i).convert('RGBA')
        elif T == 'NOTA': img = nota_frame(k, n, im_s, tx, voz, i)
        elif T == 'GRAF' and corte is not None and k >= corte:
            img = Image.fromarray(next(fondo2)).convert('RGBA'); vineta(img, 0.6)
        elif T == 'GRAF': img = graf_frame(k, n, im_s, tx, i, next(fondo) if fondo else None)
        else:
            fr = next(fondo2) if (corte is not None and k >= corte) else next(fondo)
            if t_cong is not None and k >= t_cong:
                if congel is None: congel = fr
                fr = congel
            img = Image.fromarray(fr).convert('RGBA')
            if T in ('PASILLO', 'PRISION', 'CELDA', 'ENFERMERIA', 'SILUETA', 'PUERTO'):
                vineta(img, 0.6)
        # capas
        if T == 'CORCHO' and tx and tx != '—':
            img.alpha_composite(BANDA)
        if T in ('CELDA', 'MOVIL') and i > 0: recreacion(img)
        if 'círculo rojo' in ca or 'círculo rojo' in al: circulo(img, u)
        if 'sello' in al and tx and tx != '—': sello(img, tx.split('·')[0].strip()[:14], u)
        elif tx and tx != '—' and T != 'NOTA' and not (T == 'MAPA' and 'ruta' in low) and not (T == 'GRAF' and img.info.get('num')):
            big = T == 'GRAF' and 'silueta' not in low and not (corte is not None and k >= corte)
            y = HH / 2 - 90 if big else (110 if T != 'MAPA' else 70)
            col = YEL if ('amarillo' in ca or 'rojo' in ca.lower() and False) else WHT
            if 'texto rojo' in ca: col = RED
            texto_grande(img, tx, u, y=y, size=150 if big else 112, color=col, anim=al + (' subray' if 'subrayado' in ca else ''))
        if inte == 'temblor' and u < 0.3:
            img = img.transform(img.size, Image.AFFINE, (1, 0, random.uniform(-8, 8), 0, 1, random.uniform(-6, 6)))
        if i in CAPS: img = tarjeta_capitulo(img, u, *CAPS[i])
        if k < 4 and (tr.startswith('fundido') or i in CAPS):
            img = Image.blend(Image.new('RGBA', (W, HH), (0, 0, 0, 255)), img, k / 4)
        enc.stdin.write(np.asarray(img.convert('RGB')).tobytes())
    enc.stdin.close(); enc.wait(); return out


def filas(rango=None):
    seg = segmentos()
    if rango: seg = [s for s in seg if isinstance(s['i'], str) or rango[0] <= s['i'] <= rango[1]]
    with Pool(4) as p:
        for o in p.imap_unordered(render_seg, seg): print(os.path.basename(o), flush=True)


# ------------------------------------------------------------------ subtítulos
def ass():
    seg = segmentos(); L = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1920", "PlayResY: 1080", "", "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        "Style: S,Anton,76,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,1,0,1,6,2,2,80,80,70,1", "", "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    ts = lambda t: f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"
    for i, x in enumerate(R):
        ws = x['voz'].split(); tx = (V[i][1] or '').upper(); grupos = []; g = []
        for w in ws:
            g.append(w)
            if len(g) >= 3 or w[-1:] in '.,:;?!…»': grupos.append(g); g = []
        if g: grupos.append(g)
        tot = sum(len(' '.join(gg)) for gg in grupos); t = x['t']
        for gg in grupos:
            dur = x['d'] * len(' '.join(gg)) / tot
            pal = []
            for w in gg:
                limpio = re.sub(r'[^\wÁÉÍÓÚÑÜáéíóúñü%]', '', w).upper()
                hl = (len(limpio) > 3 and limpio in tx) or any(c.isdigit() for c in w)
                pal.append('{\\c&H00CDFF&}' + w.upper() + '{\\c&HFFFFFF&}' if hl else w.upper())
            L.append(f"Dialogue: 0,{ts(t)},{ts(t + dur)},S,,0,0,0,,{' '.join(pal)}"); t += dur
    open(os.path.join(SAL, 'subs.ass'), 'w').write('\n'.join(L))


# ------------------------------------------------------------------ audio
MODOS = {IDX('Todo empieza con un número'): 'tension', IDX('Octubre de 2022'): 'relato', IDX('Mayo de 2025'): 'carcel', IDX('una oficina dentro'): 'tension_b', IDX('Según la policía, accedía'): 'revelacion',
         IDX('Gran parte de la cocaína'): 'gancho_suave', IDX('no solo vendía accesos'): 'tension_c', IDX('Antes de llegar al final'): 'suave', IDX('Porque aquí viene el dato'): 'revelacion_b', IDX('Las leyendas tienen'): 'final'}


def _seccion_ext(A, orig):
    def sec(m, n, t0):
        if m == 'tension_b':
            return A.dron(n, t0, 0.9) + A.pad(n, t0, 0.7, oct=-1) + A.pulsos(n, t0, 96, 0.9, oct=0) + A.ticks(n, t0, 96, 0.6, 4) + A.pizz(n, t0, 96, 0.5)
        if m == 'tension_c':
            return A.dron(n, t0) + A.piano(n, t0, 0.8) + A.latido(n, t0, 88, 0.7) + A.ostinato(n, t0, 88, 0.7, patron=(0, 3, 5, 3, 0, 7, 5, 3))
        if m == 'revelacion_b':
            y = A.dron(n, t0, 1.2) + A.metal(n, t0, 8.0, 1.0) + A.ostinato(n, t0, 100, 1.0, patron=(0, 0, 7, 5, 3, 5, 7, 10)) + A.latido(n, t0, 100, 0.8) + A.pad(n, t0, 1.1, oct=1)
            A.poner(y, 0, A.bombo(2.0, 62, 26, 0.9), 1.0); return y
        if m.endswith('_var'):
            return sec(m[:-4], n, t0) * 0.85 + A.ticks(n, t0, 90, 0.5, 2) + A.pizz(n, t0, 90, 0.35)
        return orig(m, n, t0)
    return sec


def _cortes():
    c = []
    for sg in segmentos():
        c.append(sg['a'])
        i = sg['i']
        if i in FUENTES and FUENTES[i][2]:
            n = max(1, round((sg['b'] - sg['a']) * FPS)); c.append(sg['a'] + (n // 2) / FPS)
    return sorted(c)


def _eventos():
    """(t_ancla, familia, ganancia, prioridad, en_corte, alinear_final)"""
    ev = []; mod_rev = {j for j, m in MODOS.items() if m.startswith('revelacion')}
    for i, x in enumerate(R):
        so = V[i][4].lower(); tr = V[i][3].lower(); al = V[i][2].lower(); t = x['t']; T = FUENTES.get(i, (tipo_de(V[i][0]),))[0]
        if i in CAPS: ev += [(t, 'braam', 0.8, 10, True, False), (t, 'succion', 0.5, 9, True, True)]
        if i in mod_rev: ev.append((t, 'impacto', 0.9, 9, True, False))
        if 'golpe' in so: ev.append((t, 'impacto', 0.8, 8, True, False))
        if 'riser' in so: ev.append((t, 'riser', 0.6, 7, True, True))
        if 'sello' in so or 'sello' in al: ev.append((t + 0.12, 'sello', 0.9, 7, True, False))
        if 'whoosh' in so or 'whip' in tr: ev.append((t - 0.25, 'whoosh', 0.6, 5, True, False))
        elif 'zoom' in tr: ev.append((t - 0.25, 'whoosh', 0.45, 2, True, False))
        if 'glitch' in so: ev.append((t, 'glitch', 0.7, 5, True, False))
        fo = len(ev)
        if 'clic' in so: ev.append((t + 0.05, 'clic', 0.8, 4, True, False))
        if 'teclas' in so: ev.append((t + 0.35, 'tecleo', 0.5, 4, False, False))
        if 'papel' in so: ev.append((t + 0.35, 'papel', 0.6, 5, False, False))
        if 'pulsos' in so or 'pop' in so: ev.append((t + 0.1, 'pop', 0.5, 3, True, False))
        if 'alarma' in so or 'sirena' in so: ev.append((t + 0.4, 'sirena', 0.25, 4, False, False))
        if 'viento' in so: ev.append((t + 0.4, 'viento', 0.4, 4, False, False))
        if len(ev) == fo:  # foley ligado a la imagen si la fila no pide otro
            fam = {'NOTA': 'papel' if i % 2 else 'obturador', 'BARCO': 'agua', 'LANCHA': 'agua', 'CAMION': 'motor', 'PANTALLA': 'bips', 'FOLIOS': 'papel', 'CAMARA': 'obturador', 'PRISION': 'viento'}.get(T)
            if fam: ev.append((t + 0.4, fam, 0.45, 3, False, False))
    ev.append((R[LOGO_I]['t'] + R[LOGO_I]['d'] + 0.15, 'impacto', 1.0, 10, True, False))
    return sorted(ev)


def audio():
    import audio as A, sfx_banco as SB
    A.seccion = _seccion_ext(A, A.seccion)
    seg = segmentos(); dur = seg[-1]['b']
    cues = [(0.0, 'gancho')] + [(R[i]['t'] - 0.2, m) for i, m in MODOS.items()]
    for i, x in enumerate(R):
        if 'silencio' in V[i][4]: cues.append((x['t'] - 0.7, 'silencio_corto')); cues.append((x['t'] + 0.05, _modo_en(i)))
    cues.append((seg[-1]['a'], 'silencio_corto'))
    # regla 5: un tema que dure más de 2 min lleva variación a mitad
    base = sorted([(0.0, 'gancho')] + [(R[i]['t'] - 0.2, m) for i, m in MODOS.items()] + [(seg[-1]['a'], None)])
    for (a, m), (b, _) in zip(base[:-1], base[1:]):
        if b - a > 120: cues.append(((a + b) / 2, m + '_var'))
    cues = sorted(cues)
    mus = A.componer_musica(dur, sorted(cues)) * 0.55
    N = int(dur * A.SR); fx = np.zeros((N, 2))
    cortes = np.array(_cortes()); ev = _eventos()
    def corte_de(t): k = int(np.argmin(np.abs(cortes - t))); return k if abs(cortes[k] - t) < 0.45 else None
    # regla 3: al menos el 50 % de los cortes en seco
    por_corte = {}
    for e in ev:
        if e[4]:
            k = corte_de(e[0]); por_corte.setdefault(k, []).append(e)
    lim = int(len(cortes) * 0.48); quitar = set()
    if len(por_corte) > lim:
        orden = sorted(por_corte, key=lambda k: max(e[3] for e in por_corte[k]))
        for k in orden[:len(por_corte) - lim]: quitar |= {id(e) for e in por_corte[k]}
    ev = [e for e in ev if id(e) not in quitar]
    pl = SB.Planificador(); log = []
    for t, fam, g, pr, enc, fin in ev:
        nom = pl.elige(fam, t)
        if not nom: continue
        snd = SB.sonido(nom); pos = t - len(snd) / A.SR if fin else t
        gj = g * 10 ** (((_h(nom + str(round(t))) % 7) - 3) / 20 * 0.5)
        A.poner(fx, max(0, pos), snd * 0.5, gj, pan=((_h(nom) % 5) - 2) * 0.08); log.append((max(0, pos), nom, fam, enc))
    mix = mus + fx; mix = mix / max(1e-6, np.abs(mix).max()) * 0.7
    A.guardar(os.path.join(SAL, 'mezcla.wav'), mix)
    auditoria(log, cortes, sorted(cues), SB); escribir_creditos()


def _h(x):
    import zlib; return zlib.crc32(x.encode())


def _mmss(t): return f"{int(t // 60)}:{t % 60:04.1f}"


def auditoria(log, cortes, cues, SB):
    from collections import defaultdict
    us = defaultdict(list)
    for t, n, f, enc in log: us[n].append(t)
    con = {int(np.argmin(np.abs(cortes - t))) for t, n, f, enc in log if enc and np.min(np.abs(cortes - t)) < 0.45}
    seco = 1 - len(con) / len(cortes); fams = {SB.familia_de(n) for n in us}
    mal = [n for n, ts in us.items() if len(ts) > SB.MAX_USOS or (len(ts) > 1 and min(np.diff(sorted(ts))) < SB.MIN_INTERVALO)]
    L = ['# Auditoría de SFX · Alcasec 2 (REGLA DE VARIEDAD SONORA)', '',
         f'- SFX distintos usados: **{len(us)}** (mínimo 40) · familias: **{len(fams)}** (mínimo 6): {", ".join(sorted(fams))}',
         f'- Eventos de SFX: {len(log)} · cortes: {len(cortes)} · cortes en seco: **{seco:.0%}** (mínimo 50 %)',
         f'- Archivos que incumplen la regla 2 (más de 3 usos o separación menor de 90 s): **{len(mal)}** {mal if mal else ""}', '',
         '| Archivo | Familia | Usos | Marcas de tiempo | Intervalo mínimo |', '|---|---|---|---|---|']
    for n in sorted(us, key=lambda z: (SB.familia_de(z), z)):
        ts = sorted(us[n]); mi = f"{min(np.diff(ts)):.0f} s" if len(ts) > 1 else '—'
        L.append(f"| SFX/{n}.wav | {SB.familia_de(n)} | {len(ts)} | {' · '.join(_mmss(t) for t in ts)} | {mi} |")
    L += ['', '## Música: un tema por capítulo', '', '| Inicio | Tema |', '|---|---|']
    prev = None
    for t, m in cues:
        if m == 'silencio_corto' or m == prev: continue
        L.append(f'| {_mmss(max(0, t))} | {m.replace("_var", " (variación)")} |'); prev = m
    L += ['', 'Los ticks de reloj del tema y los silencios antes de las revelaciones forman parte de la música, no del banco de SFX.']
    open(os.path.join(AQUI, 'AUDITORIA_SFX.md'), 'w').write('\n'.join(L) + '\n')
    print('SFX', len(us), 'familias', len(fams), 'seco', f'{seco:.0%}', 'incumplen', mal)


def _modo_en(i):
    m = 'gancho'
    for j in sorted(MODOS):
        if j <= i: m = MODOS[j]
    return m


def final():
    seg = segmentos(); lst = os.path.join(FIL, 'lista.txt')
    open(lst, 'w').write(''.join(f"file '{os.path.join(FIL, 'f_' + str(s['i']) + '.mp4')}'\n" for s in seg))
    ass()
    crudo = os.path.join(FIL, 'crudo.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', crudo], check=True)
    sal = os.path.join(SAL, 'alcasec2_SIN_VOZ.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', crudo, '-i', os.path.join(SAL, 'mezcla.wav'),
                    '-vf', f"lut3d={LUT},eq=gamma=1.06:saturation=0.95:contrast=1.04,vignette=PI/5,noise=alls=6:allf=t+u,crop=iw-16:ih-16:x='8+3*sin(t*1.3)':y='8+3*cos(t*1.1)',scale=1920:1080,ass={os.path.join(SAL, 'subs.ass')}",
                    '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:linear=false,alimiter=limit=0.80:level=false', '-ar', '48000', '-shortest', '-movflags', '+faststart', sal], check=True)
    print(sal)


PUNCH = _punch()

USO = {}
def _elige(pool, sal, evita=()):
    c = [x for x in pool if x not in evita] or pool
    return min(c, key=lambda x: (USO.get(x, 0), (pool.index(x) * 7 + sal) % len(pool)))


def _fuentes():
    out = {}
    for sg in segmentos():
        i = sg['i']
        if i in ('L', 'E', 'C'): continue
        n = max(1, round((sg['b'] - sg['a']) * FPS))
        im_s = V[i][0]; low = im_s.lower(); T = tipo_de(im_s); s1 = s2 = None; sg1 = 0
        if T in POOL:
            s1 = C('SILUETA_201748.mp4') if 'pantalla verde' in low else _elige(POOL[T], i)
        elif T not in ('GRAF', 'MAPA', 'CORCHO', 'NOTA'):
            T = 'CELDA'; s1 = _elige(POOL['CELDA'], i)
        elif T == 'GRAF':
            ctx = 'PRISION' if i in CAPS or any(w in low for w in ('carta', 'paquete', 'visita', 'cárcel', 'prisión')) else ('PUERTO' if any(w in low for w in ('puerto', 'contenedor')) else ('BILLETES' if any(w in low for w in ('euro', 'efectivo', 'dinero', 'cartera')) else CTX[i % len(CTX)]))
            s1 = _elige(POOL[ctx], i); sg1 = 1
        if s1: USO[s1] = USO.get(s1, 0) + 1
        if n > 4.6 * FPS and T not in ('MAPA', 'CORCHO', 'NOTA'):
            p2 = POOL[T] if (T in POOL and len(POOL[T]) > 1) else POOL[CTX[(i + 3) % len(CTX)]]
            s2 = _elige(p2, i + 1, evita=(s1,)); USO[s2] = USO.get(s2, 0) + 1
        out[i] = (T, s1, s2, sg1)
    return out


FUENTES = _fuentes()

if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'filas': filas((int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else None)
    elif c == 'audio': audio()
    elif c == 'final': final()
    elif c == 'tipos':
        from collections import Counter; print(Counter(tipo_de(V[i][0]) for i in V))
        for i in V: print(i, tipo_de(V[i][0]), '|', V[i][0][:70])
    elif c == 'usos':
        for k, v in sorted(USO.items(), key=lambda z: -z[1])[:25]: print(v, os.path.basename(k))
