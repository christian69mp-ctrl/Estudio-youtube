"""Montaje v10 de Alcasec 2 · CON VOZ. Sigue plano a plano la FASE 3 aprobada (FASE3_GUION_VISUAL.md) sobre los tiempos reales
de la locución (frases_tiempos.json, retimar_voz.py), con los gráficos aprobados de los bloques 1-4 (graficos_b1..b4) y las
piezas animadas del bloque 5 (tablero M1, ficha M3 v3, diagrama M2). Respeta MATERIAL/excluir_marcas.json.
Uso:
  python3 montar_v10.py filas [i0 i1]   # renderiza los planos (caché en FILAS10/)
  python3 montar_v10.py hoja            # hoja de contactos de control (un fotograma por plano)
  python3 montar_v10.py audio           # música por capítulo + SFX del plan de la fase 4 + voz con ducking
  python3 montar_v10.py final           # concatena + LUT + grano + subtítulos + audio a −14 LUFS (dos pasadas)
"""
import os, sys, json, math, re, subprocess, zlib, random
os.environ.setdefault('GRAF_S', '1')
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_v, '1')
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from multiprocessing import Pool

AQUI = os.path.dirname(os.path.abspath(__file__)); VID = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
import montar_filas as MF
import graficos_v2 as G, graficos_b1 as B1, graficos_b2 as B2, graficos_b3 as B3, graficos_b4 as B4, graficos_b5 as B5

W, HH, FPS = MF.W, MF.HH, MF.FPS
import functools
_fg = functools.lru_cache(maxsize=64)(G.fotograma)
G.fotograma = _fg
_ff0 = B2.fondo_foto
@functools.lru_cache(maxsize=32)
def _ff_cache(clip, pos=0.5, osc=0.30, tinte=(0.75, 0.9, 1.15)): return _ff0(clip, pos, osc, tuple(tinte))
def _ff(clip, pos=0.5, osc=0.30, tinte=(0.75, 0.9, 1.15)): return _ff_cache(clip, pos, osc, tuple(tinte)).copy()
for _m in (B2, B3, B4, B5): _m.fondo_foto = _ff
def _cache_np(nombre, mods):
    f0 = getattr(G, nombre) if hasattr(G, nombre) else getattr(mods[0], nombre)
    fc = functools.lru_cache(maxsize=40)(f0)
    def f(*a): return fc(*a)
    for _m in (G,) + tuple(mods):
        if hasattr(_m, nombre): setattr(_m, nombre, f)
for _n in ('ruido', 'luz_flexo', 'textura_corcho2'): _cache_np(_n, (B1, B2, B3, B4, B5))
_cache_np('hormigon', (B1, B3, B5))
_mesa0 = B2.mesa; _mesa_c = functools.lru_cache(maxsize=8)(_mesa0)
for _m in (B2, B3, B4): _m.mesa = lambda seed=41: _mesa_c(seed).copy()
_cb0 = B4.corcho_base; _cb_c = functools.lru_cache(maxsize=8)(_cb0)
B4.corcho_base = lambda cx=0.5, cy=0.45: _cb_c(cx, cy).copy()
R, V = MF.R, MF.V
FIL = os.path.join(AQUI, 'FILAS10'); os.makedirs(FIL, exist_ok=True)
SAL = os.path.join(AQUI, 'SALIDA'); os.makedirs(SAL, exist_ok=True)
M = os.path.join(VID, 'MATERIAL')
EXCL = json.load(open(os.path.join(M, 'excluir_marcas.json')))
SOLO = {'BARCO_23544.mp4': (0, 13)}           # tramo permitido (en el 16 se lee una naviera)
TX_OVR = {55: '¿POR QUÉ VALEN TANTO?', 62: 'DECENAS DE CARNÉS FALSOS', 86: 'PROVISIONAL NO ES CONDENA', 153: '¿POR QUÉ IMPORTA?'}


def tx_de(i):
    t = TX_OVR.get(i, V[i][1] if i in V else None)
    return None if (not t or t == '—') else t


def ruta(nombre):
    if nombre.endswith('.jpg'): return os.path.join(M, 'fotos', nombre)
    return os.path.join(M, 'clips', nombre + ('' if nombre.endswith('.mp4') else '.mp4'))


def _dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout or 5)


def _inicio(nombre, n, semilla, pos=None):
    """Elige el segundo de inicio evitando los tramos con marcas (excluir_marcas.json)."""
    b = os.path.basename(ruta(nombre)); assert EXCL.get(b) != 'todo', f'{b} está excluido por marcas'
    d = _dur(ruta(nombre)); L = n / FPS
    lo, hi = SOLO.get(b, (0, d))
    hi = min(hi, d) - L - 0.1
    if hi <= lo: return lo
    cand = [lo + (hi - lo) * (pos if pos is not None else (zlib.crc32(f'{nombre}{semilla}'.encode()) % 1000) / 1000)]
    cand += [lo + (hi - lo) * k / 20 for k in range(21)]
    malos = EXCL.get(b, []) if isinstance(EXCL.get(b), list) else []
    for s in cand:
        if all(s + L <= a - 0.2 or s >= z + 0.2 for a, z in malos): return s
    return lo


def clip_frames(nombre, n, semilla, mov='push', pos=None, reverso=False):
    p = ruta(nombre)
    if nombre.endswith('.jpg'):
        yield from MF.frames_fondo(p, n, semilla, mov); return
    s = _inicio(nombre, n, semilla, pos); v = 0.06 / max(1, n)
    zexp = {'push': f"1+{v:.6f}*on", 'out': f"1.07-{v:.6f}*on", 'punch': f"if(lt(on,4),1+0.04*on,1.16-{v:.6f}*(on-4))", 'quieto': '1'}.get(mov, f"1+{v:.6f}*on")
    vf = f"scale={W}:{HH}:force_original_aspect_ratio=increase,crop={W}:{HH},fps={FPS},zoompan=z='{zexp}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{HH}:fps={FPS}"
    if reverso: vf = f"trim=duration={n / FPS + 0.2:.2f},reverse," + vf
    cmd = ['ffmpeg', '-v', 'error', '-ss', f'{s:.2f}', '-i', p, '-frames:v', str(n), '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    pr = subprocess.Popen(cmd, stdout=subprocess.PIPE); last = None
    for k in range(n):
        b = pr.stdout.read(W * HH * 3)
        if len(b) < W * HH * 3: b = last if last is not None else bytes(W * HH * 3)
        last = b; yield MF._aclara(np.frombuffer(b, np.uint8).reshape(HH, W, 3))
    pr.stdout.close(); pr.wait()


# ------------------------------------------------------------------ piezas auxiliares propias del montaje
def fx_ficha_alcasec(img, u):
    p = B5._pieza('ALCASEC'); p = p.resize((int(p.width * 0.8), int(p.height * 0.8)), Image.BILINEAR)
    v = B1.ease(u / 0.3); x = W * 0.70; y = HH * 0.52 + 80 * (1 - v)
    G.pegar_con_sombra(img, p, (x, y), 3, off=(18, 28), blur=26, opac=0.75 * v); return img


def fx_rejilla(img, u):
    d = ImageDraw.Draw(img, 'RGBA'); a = B1.ease(u / 0.4)
    for gx in range(0, W, 96): d.line([(gx, 0), (gx, HH)], fill=(80, 200, 255, int(60 * a)), width=2)
    for gy in range(int((u * 60) % 96), HH, 96): d.line([(0, gy), (W, gy)], fill=(80, 200, 255, int(60 * a)), width=2)
    r = random.Random(int(u * 30))
    for _ in range(14):
        x, y = r.randrange(0, W // 96) * 96, r.randrange(0, HH // 96) * 96; d.rectangle([x + 4, y + 4, x + 92, y + 92], outline=(255, 204, 0, int(120 * a)), width=2)
    return img


def fx_red_puntos(img, u):
    r = random.Random(5); pts = [(r.uniform(0.1, 0.9) * W, r.uniform(0.3, 0.85) * HH) for _ in range(14)]
    capa = Image.new('RGBA', (W, HH), (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    for k in range(len(pts)):
        for j in range(k + 1, len(pts)):
            if math.dist(pts[k], pts[j]) < 520 and B1.ease((u - 0.03 * k) / 0.4) > 0.5: d.line([pts[k], pts[j]], fill=(255, 204, 0, 150), width=3)
    for k, (x, y) in enumerate(pts):
        if B1.ease((u - 0.03 * k) / 0.3) > 0: d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(255, 235, 170, 255))
    img.alpha_composite(G.brillo(capa, 14, 1.4)); img.alpha_composite(capa); return img


def fx_sello(txt):
    return lambda img, u, us: (MF.sello(img, txt, us), img)[1]


def fx_apagar(img, u):
    t = B1.ease((u - 0.55) / 0.4); a = np.asarray(img, np.float32); a[..., :3] *= 1 - t
    return Image.fromarray(a.astype(np.uint8))


def alias(u):
    p, d, sw, sh = B3.pantalla_vacia(1400, 760, 'FORO · RECREACIÓN'); S = G.S
    txt = 'ALCASEC'[:max(1, int(7 * min(1, u / 0.6)))]
    d.text((120 * S, 330 * S), 'usuario:', font=G.F(B3.MONO, 44), fill=(120, 200, 160, 255), anchor='lm')
    d.text((420 * S, 330 * S), txt + ('_' if int(u * 8) % 2 == 0 else ''), font=G.F(B3.MONO, 96), fill=(235, 245, 240, 255), anchor='lm')
    return B1.titular(B2.pantalla_real(p), 'UN ALIAS')


def linea_pantalla(u):
    p, d, sw, sh = B3.pantalla_vacia(1400, 760, 'SISTEMA · RECREACIÓN'); S = G.S
    for k in range(6):
        d.text((90 * S, (180 + 80 * k) * S), '·' * 38, font=G.F(B3.MONO, 34), fill=(70, 80, 100, 255), anchor='lm')
    on = int(u * 6) % 2 == 0
    d.rectangle([80 * S, 370 * S, 1320 * S, 450 * S], fill=(255, 204, 0, 70 if on else 25))
    d.text((90 * S, 410 * S), 'CONDUCTOR ........ ███████', font=G.F(B3.MONO, 40), fill=(255, 230, 120, 255), anchor='lm')
    return B1.titular(B2.pantalla_real(p), 'UNA LÍNEA EN UNA PANTALLA')


def rotulo_sobre(bg_nombre, txt, sub=None, oscuro=0.30):
    def f(u, k=0):
        if bg_nombre is None:
            img = Image.new('RGBA', (W, HH), (0, 0, 0, 255))
        else:
            img = B2.fondo_foto(bg_nombre if not bg_nombre.endswith('.jpg') else bg_nombre, 0.5, oscuro) if not bg_nombre.endswith('.jpg') else _foto_osc(bg_nombre, oscuro)
        d = ImageDraw.Draw(img); a = B1.ease(u / 0.25)
        lines = MF._partir(txt, MF.font(MF.FA, 150), d) if d.textlength(txt, font=MF.font(MF.FA, 150)) > W - 160 else [txt]
        y0 = HH / 2 - len(lines) * 80 + 20 * (1 - a)
        for j, ln in enumerate(lines):
            d.text((W / 2, y0 + j * 158), ln, font=MF.font(MF.FA, 150), fill=(255, 255, 255, int(255 * a)), anchor='mm', stroke_width=7, stroke_fill=(0, 0, 0, int(220 * a)))
        if sub: d.text((W / 2, y0 + len(lines) * 158 + 10), sub, font=MF.font(MF.FI, 40), fill=(255, 205, 0, int(255 * a)), anchor='mm')
        return img
    return f


def _foto_osc(nombre, osc):
    im = Image.open(ruta(nombre)).convert('RGB'); im = ImageOps.fit(im, (W, HH)).filter(ImageFilter.GaussianBlur(14))
    a = np.asarray(im, np.float32) * osc * np.array([0.75, 0.9, 1.15]); return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA')


STG = 0.7
_LG = {}
def _logo():
    if 'l' not in _LG: _LG['l'] = Image.open(MF.LOGO).convert('RGBA')
    return _LG['l']


def stinger(img, t):
    """Stinger de marca de 0,7 s al inicio de cada capítulo: siempre el mismo diseño (destello, logo que entra con escala y aro rojo)."""
    if t >= STG: return img
    u = t / STG; a = math.sin(math.pi * u)
    L = Image.new('RGBA', (W, HH), (0, 0, 0, int(235 * min(1, a * 1.6)))); d = ImageDraw.Draw(L)
    sz = int(420 * (1.35 - 0.35 * B1.ease(u / 0.5)))
    lg = _logo().resize((sz, sz), Image.BILINEAR); al = min(1, a * 1.8)
    lg.putalpha(lg.getchannel('A').point(lambda v: int(v * al)))
    r = 260 + 40 * u; d.arc([W / 2 - r, HH / 2 - r, W / 2 + r, HH / 2 + r], -90, -90 + 360 * B1.ease(u / 0.8), fill=(226, 38, 46, int(230 * al)), width=8)
    L.alpha_composite(lg, (W // 2 - sz // 2, HH // 2 - sz // 2))
    if u < 0.12: L.alpha_composite(Image.new('RGBA', (W, HH), (255, 255, 255, int(200 * (1 - u / 0.12)))))
    img = img.copy(); img.alpha_composite(L); return img


CAJAS_MAPA = []   # (k, caja) en coordenadas del gráfico, para el control de márgenes


def mapa_v(k, n, row, txt, registro=None):
    """Mapa de España con pines: el encuadre contiene TODOS los pines con sus rótulos (margen superior para el título)."""
    bb = (-18.0, 13.3, 31.0, 49.0); b0 = MF.mapa_png(bb, [], os.path.join(MF.FIL, 'mapa_esp_ancho2.png')).convert('RGBA')
    PAD = 0; PX = 0; base = b0
    S_ = (row or '').upper() + ' ' + (txt or '').upper()
    pins = [p for p in MF.SITIOS if p in S_]
    if 'MADRID Y CANTABRIA' in S_ or 'MADRID Y EN CANTABRIA' in S_: pins = ['MADRID', 'CANTABRIA']
    if not pins: pins = ['MADRID']
    if '¿?' in S_: pins = ['BARCELONA', 'VALENCIA', 'ALGECIRAS', 'BILBAO', 'VIGO']
    X = lambda lo: PX + (lo - bb[0]) / (bb[1] - bb[0]) * b0.width; Y = lambda la: PAD + (bb[3] - la) / (bb[3] - bb[2]) * b0.height
    P = [(X(MF.SITIOS[p][0]), Y(MF.SITIOS[p][1])) for p in pins]
    u = k / max(1, n - 1)
    lab = lambda p: '¿?' if len(pins) > 3 else p
    f = MF.font(MF.FA, 84); dd = ImageDraw.Draw(base)
    # caja que debe verse: pines + rótulos (rótulo a la derecha, o a la izquierda si no cabe)
    x0 = min(x for x, y in P) - 60; x1 = max(x + 40 + dd.textlength(lab(p), font=f) for (x, y), p in zip(P, pins)) + 60
    y0 = min(y for x, y in P) - 120; y1 = max(y for x, y in P) + 150
    aspect = W / HH; bw, bh = x1 - x0, y1 - y0
    # zona libre: arriba se reserva el 30 % del cuadro para el título; resto con margen
    bh_tot = bh / 0.69; bw_tot = max(bw * 1.15, bh_tot * aspect); bh_tot = bw_tot / aspect
    cx = (x0 + x1) / 2; cy = y0 - 0.31 * bh_tot + bh_tot / 2
    if len(pins) == 1:   # un pin: acercamiento progresivo, sin cortar el rótulo
        bw_end = max(bw_tot, b0.width / 2.3); bw_tot = b0.width - (b0.width - bw_end) * B1.ease(u * 1.1); bh_tot = bw_tot / aspect
        kk = min(1, (b0.width - bw_tot) / max(1, b0.width - bw_end))
        cx = PX + b0.width / 2 + ((x0 + x1) / 2 - PX - b0.width / 2) * kk
        cy = PAD + b0.height / 2 + ((y0 + y1) / 2 - 0.10 * bh_tot - PAD - b0.height / 2) * kk
    bw_tot = min(bw_tot, base.width); bh_tot = min(bw_tot / aspect, base.height); bw_tot = bh_tot * aspect
    cx = min(max(cx, bw_tot / 2), base.width - bw_tot / 2); cy = min(max(cy, bh_tot / 2), base.height - bh_tot / 2)
    im = base.crop((int(cx - bw_tot / 2), int(cy - bh_tot / 2), int(cx + bw_tot / 2), int(cy + bh_tot / 2))).resize((W, HH), Image.BILINEAR).convert('RGBA')
    d = ImageDraw.Draw(im, 'RGBA'); sx = W / bw_tot
    for j, ((px, py), p) in enumerate(zip(P, pins)):
        qx, qy = (px - (cx - bw_tot / 2)) * sx, (py - (cy - bh_tot / 2)) * sx
        a = B1.ease((u - 0.15 - j * 0.1) / 0.2)
        if a <= 0: continue
        pr = 18 + 30 * ((k / 12 + j) % 1)
        d.ellipse([qx - pr, qy - pr, qx + pr, qy + pr], outline=MF.RED + (int(180 * (1 - (k / 12 + j) % 1)),), width=4)
        d.ellipse([qx - 16, qy - 16, qx + 16, qy + 16], fill=MF.RED + (255,), outline=MF.WHT + (255,), width=3)
        t_ = lab(p); tw = d.textlength(t_, font=f)
        tx_ = qx + 26 if qx + 26 + tw < W - 30 else qx - 26 - tw
        d.text((tx_, qy - 44), t_, font=f, fill=MF.WHT + (int(255 * a),), stroke_width=7, stroke_fill=(0, 0, 0, 220))
        if registro is not None:
            bx = d.textbbox((tx_, qy - 44), t_, font=f, stroke_width=7)
            registro.append((min(bx[0], qx - 20), min(bx[1], qy - 20), max(bx[2], qx + 20), max(bx[3], qy + 20), p))
    return im


def ruta_v(k, n, registro=None):
    """Ruta Ecuador → Jamaica → Barcelona con los tres rótulos dentro del cuadro y lejos del borde superior."""
    bb = (-90, 10, -8, 50); base = MF.mapa_png(bb, [], os.path.join(MF.FIL, 'mapa_atl.png')).convert('RGBA')
    X = lambda lo: (lo - bb[0]) / (bb[1] - bb[0]) * base.width; Y = lambda la: (bb[3] - la) / (bb[3] - bb[2]) * base.height
    u = k / max(1, n - 1); d = ImageDraw.Draw(base, 'RGBA'); pts = [(X(a), Y(b)) for a, b in MF.RUTA]
    tot = B1.ease(u / 0.8) * 2; f = MF.font(MF.FA, 70)
    for j in range(2):
        fr = max(0, min(1, tot - j))
        if fr <= 0: continue
        (x0, y0), (x1, y1) = pts[j], pts[j + 1]; d.line([x0, y0, x0 + (x1 - x0) * fr, y0 + (y1 - y0) * fr], fill=MF.RED + (255,), width=9)
    for j, (nom, (x, y)) in enumerate(zip(['ECUADOR', 'JAMAICA', 'BARCELONA'], pts)):
        if tot >= j - 0.05:
            d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=MF.RED + (255,))
            tw = d.textlength(nom, font=f); tx_ = x + 24 if x + 24 + tw < base.width - 40 else x - 24 - tw
            d.text((tx_, y - 40 if nom != 'BARCELONA' else y + 20), nom, font=f, fill=MF.WHT + (255,), stroke_width=6, stroke_fill=(0, 0, 0, 220))
            if registro is not None:
                bx = d.textbbox((tx_, y - 40 if nom != 'BARCELONA' else y + 20), nom, font=f, stroke_width=6); registro.append((min(bx[0], x - 14), min(bx[1], y - 14), max(bx[2], x + 14), max(bx[3], y + 14), nom))
    z = 1.0 + 0.03 * u; cw, ch = base.width / z, base.height / z
    if registro is not None:
        ox, oy, sc = (base.width - cw) / 2, (base.height - ch) / 2, W / cw
        registro[:] = [((a - ox) * sc, (b - oy) * sc, (c - ox) * sc, (e - oy) * sc, nm) for a, b, c, e, nm in registro]
    return base.crop((int((base.width - cw) / 2), int((base.height - ch) / 2), int((base.width + cw) / 2), int((base.height + ch) / 2))).resize((W, HH), Image.BILINEAR)


ESC = 0.82
def encuadre(img):
    """Reduce el gráfico y lo sube para dejar libre la franja de subtítulos (los títulos nunca pisan el subtítulo)."""
    w2, h2 = int(W * ESC), int(HH * ESC)
    peq = img.convert('RGB').resize((w2, h2), Image.BILINEAR)
    bg = img.convert('RGB').resize((192, 108), Image.BILINEAR).filter(ImageFilter.GaussianBlur(4)).resize((W, HH), Image.BILINEAR)
    bg = Image.fromarray((np.asarray(bg, np.float32) * 0.38).astype(np.uint8)).convert('RGBA')
    sh = Image.new('RGBA', (w2 + 60, h2 + 60), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle([30, 30, w2 + 30, h2 + 30], fill=(0, 0, 0, 170))
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)), ((W - w2) // 2 - 30, 14 - 30 + 8))
    bg.paste(peq, ((W - w2) // 2, 14)); return bg


def negro(u): return Image.new('RGBA', (W, HH), (0, 0, 0, 255))


# ------------------------------------------------------------------ plan por fila (FASE 3)
C = lambda f, **k: dict(t='clip', f=f, **k)              # clip o foto de archivo
Gf = lambda fn: dict(t='g', fn=fn)                        # gráfico propio a pantalla completa
MAPA = lambda row: dict(t='mapa', row=row)
RUTA = dict(t='ruta')
NOTA_M3 = dict(fuente='Policía Nacional · 04/12/2026 · vía Infobae / EFE', filas=['·  Siete detenidos en Madrid y Cantabria.', '·  Droga en prisión en folios impregnados por correo.'],
               clave='·  Uno de los internos, según la policía, accedía a la intranet de un puerto español y ofrecía sus servicios al narcotráfico.')
TB_BASE = ('ALCASEC', 'ESTREMERA', 'CELDA')
TB_2 = TB_BASE + ('HUERTAS', 'PNJ', 'DETENCIONES')
TB_3 = TB_2 + ('BORRASKA', 'MARTINEZ')
TB_4 = TB_3 + ('VALYRIO', 'MOLINA', 'NUEVE')
TB_5 = TB_4 + ('WAYRA', 'MADRE', 'NOVIA', 'TV')
TB_6 = TB_5 + ('PUERTO', 'PLATANOS')
TB = lambda vis, foco=(), tit=None: Gf(lambda u: B5.tablero(u, vis, foco, tit))
CTRL = lambda a, b: Gf(lambda u: B1.controles(a + (b - a) * u))
RECAP = lambda a, b: Gf(lambda u: B4.recapitulacion(a + (b - a) * u))
HITOS = [('OCT 2022', 'Punto Neutro Judicial'), ('MAYO 2025', 'Operación Borraska'), ('DIC 2026', 'Operación Wayra')]

PLAN = {
 0: [C('CELDA_202987', rec=1, fx=lambda im, u, us: B5.capa_barrotes(im, u))], 1: [C('MOVIL2_169445', rec=1)],
 2: [MAPA('¿? varios puertos'), C('PUERTO_N_380829')],
 3: [Gf(lambda u: B5.nota(u, 'SEGÚN LA POLICÍA', NOTA_M3['fuente'], ['·  Un preso dirigía una organización desde su celda.'], '·  Con un móvil, accedía a la intranet de un puerto español y ofrecía sus servicios al narcotráfico.', 'un puerto español'))],
 4: [C('PRISION_EXT_218979'), Gf(lambda u: B3.tabla(u, 'TERMINAL · CONTENEDORES'))], 5: [Gf(B1.contenedor)],
 6: [C('SILUETA_289001', rec=1)], 7: [C('SILUETA_289001', rec=1, pos=0.7, txt=0, fx=lambda im, u, us: fx_ficha_alcasec(im, u))],
 8: [TB(('ALCASEC',), ('ALCASEC',), 'EL HACKER MÁS FAMOSO')],
 9: [dict(t='montaje', partes=[C('CELDA_202987', pos=0.2, rec=1), C('FOLIOS_143683'), RUTA, C('GRUAS_AMANECER_129250')])],
 10: [Gf(lambda u: B5.diagrama(u))], 11: [Gf(lambda u: B5.diagrama(u, True))],
 12: [C('PUERTO_N_385123', congela=0.35, txt=0, fx=lambda im, u, us: B5.capa_congelar_rojo(im, u, 'FALLÓ'))],
 13: [C('PRISION_EXT_12411')], 14: [Gf(B1.contador)], 15: [C('ENFERMERIA_142506')], 16: [Gf(B1.calendario)],
 17: [MAPA('mapa estremera')], 18: [C('GOTA_199596')], 19: [C('ENFERMERIA_356489')], 20: [Gf(lambda u: B3.escaner(u))], 21: [C('PASILLO_20837')],
 22: [CTRL(0.0, 0.33)], 23: [CTRL(0.33, 0.66)], 24: [CTRL(0.66, 1.0)], 25: [Gf(lambda u: B1.controles(u, True))],
 26: [C('CARTA_100344')], 27: [C('FOLIOS_143683')], 28: [C('CARTA_8851', grande=1)],
 29: [TB(('ALCASEC', 'ESTREMERA'), ('ESTREMERA', 'ALCASEC'), 'CÓMO LOS PILLAN')],
 30: [Gf(lambda u: B1.contador(u, 50, 'FOLIOS')), C('CARTA_8851', pos=0.6, txt=0, fx=fx_sello('INTERCEPTADO'))],
 31: [TB(TB_BASE)], 32: [TB(TB_BASE, ('CELDA',), 'UNA CELDA')], 33: [C('PASILLO2_28237', rec=1)], 34: [C('CELDA_202987', rec=1, pos=0.5)],
 35: [C('MECHERO_34413'), C('MOVIL2_169445', pos=0.4, rec=1)], 36: [C('CELDA_202987', rec=1, pos=0.8)],
 37: [Gf(B3.chat)], 38: [Gf(B3.login)], 39: [C('CELDA_202987', rec=1, reverso=1, fx=lambda im, u, us: B5.capa_glitch(im, min(0.6, u)), grande=1)],
 40: [C('HABITACION_181093', rec=1)], 41: [Gf(lambda u: B5.linea_tiempo(u, HITOS, 0, 'HABITACION_181093'))],
 42: [TB(TB_BASE + ('HUERTAS',), ('HUERTAS',), 'JOSÉ LUIS HUERTAS')], 43: [Gf(alias)], 44: [Gf(B2.pnj)], 45: [Gf(lambda u: B2.ficha_ficticia(u))],
 46: [Gf(lambda u: B2.ficha_ficticia(u, 'fiscal'))], 47: [C('JUSTICIA_198896')], 48: [C('BANCO_F_2049948.jpg'), C('CARTA_100344', pos=0.7, txt=0)], 49: [C('HABITACION_377388', rec=1)],
 50: [C('SILUETA_44424')], 51: [Gf(B2.foro)], 52: [Gf(B2.noventa)], 53: [Gf(lambda u: B1.siluetas(u, 10, 9, '9 DE CADA 10', 'SUS DATOS', 'CIUDADANO'))],
 54: [C('MOVIL2_169445', pos=0.75, rec=1)], 55: [Gf(rotulo_sobre('DATOS_5364', '¿POR QUÉ VALEN TANTO?'))], 56: [Gf(B2.suplantacion)], 57: [C('DATOS_2176', pos=0.3)],
 58: [Gf(B2.mercado)], 59: [C('DATOS_12716')],
 60: [Gf(lambda u: B5.linea_tiempo(u, [('OCT 2022', 'Punto Neutro Judicial'), ('2022', 'ataque a una eléctrica')], 1, 'DATOS_2176', None, 'Holaluz · unos 37.000 clientes, según la prensa'))],
 61: [TB(TB_2, ('DETENCIONES',), 'LAS DETENCIONES')], 62: [Gf(B2.carne)],
 63: [Gf(lambda u: B5.iconos(u, [('1.er INTENTO', 'coche'), ('2.º INTENTO', 'coche'), ('3.er INTENTO', 'coche')], 'EL PRÁCTICO', tachar=(0, 1, 2), cabecera='EXAMEN'))],
 64: [Gf(lambda u: B2.carne(0.55 + 0.45 * u))], 65: [C('PODCAST_112468')], 66: [TB(TB_2, ('PNJ', 'DETENCIONES'), 'LO QUE CONSTA')], 67: [C('ESCALERA_49421')],
 68: [Gf(lambda u: B5.linea_tiempo(u, HITOS, 1, 'PRISION_EXT_12411'))], 69: [C('JUSTICIA_198896', pos=0.75)], 70: [Gf(B2.carpeta)], 71: [Gf(B5.red)],
 72: [TB(TB_3, ('MARTINEZ',), 'FRANCISCO MARTÍNEZ')], 73: [Gf(rotulo_sobre('MADRID_SKY_2287775.jpg', 'EX NÚMERO DOS DE INTERIOR', 'responsable de la seguridad del Estado'))],
 74: [Gf(lambda u: B5.partida(u, B5.foto('SILUETA_289007', 0.5), B5.foto('MADRID_F_2708993.jpg'), 'EL HACKER', 'LA SEGURIDAD DEL ESTADO', 'EN LA MISMA CAUSA'))],
 75: [TB(TB_3, ('ALCASEC', 'MARTINEZ'), 'LA MISMA CAUSA')], 76: [TB(TB_3 + ('VALYRIO', 'MOLINA'), ('VALYRIO', 'MOLINA'))], 77: [MAPA('mapa andorra'), C('CELDA2_203363')],
 78: [C('PANTALLA_391370')], 79: [C('DISCO_73328')],
 80: [Gf(lambda u: B5.nota(u, 'SU VERSIÓN', 'Infobae / EFE · 04/12/2026', [], '·  Francisco Martínez: solo le ofreció apoyo y asesoramiento como abogado.', None, 'LO QUE DIJO MARTÍNEZ', 'SEGÚN LO PUBLICADO'))],
 81: [C('CELDA2_187666')], 82: [TB(TB_4, ('NUEVE',), 'LA NOVENA DETENCIÓN')], 83: [C('JUSTICIA_198896', pos=0.4)],
 84: [Gf(rotulo_sobre('JUSTICIA_198896', '¿POR QUÉ?'))], 85: [C('DISCO_19179', fx=lambda im, u, us: B5.capa_candado(im, u))],
 86: [Gf(rotulo_sobre('JUSTICIA_198896', 'PROVISIONAL NO ES CONDENA', 'es una medida mientras se investiga'))], 87: [C('RELOJ_113733')],
 88: [Gf(lambda u: B5.iconos(u, [('REPETIRLO', 'repetir')], 'QUE NO SE REPITA', tachar=(0,), cabecera='RIESGO'))], 89: [C('PRISION_EXT_218979', rec=1, pos=0.6)],
 90: [C('HABITACION_377388', pos=0.7, rec=1, fx=lambda im, u, us: fx_apagar(im, u))], 91: [C('CAMARA_320453')], 92: [C('PUERTA_6714')], 93: [C('PASILLO2_126336')],
 94: [Gf(lambda u: B5.iconos(u, [('WIFI', 'wifi'), ('PORTÁTIL', 'portatil'), ('CABLE', 'cable')], 'SIN REDES', tachar=(0, 1, 2)))],
 95: [Gf(lambda u: B3.escaner(u, 'paquete'))], 96: [C('MOVIL2_169445', pos=0.2, rec=1)], 97: [Gf(lambda u: B4.celda_oficina(u))], 98: [C('CELDA_202987', rec=1, pos=0.3)],
 99: [C('PASILLO_20837', pos=0.7, fx=lambda im, u, us: B5.capa_lineas(im, u))], 100: [Gf(lambda u: B1.siluetas(u))], 101: [Gf(lambda u: B4.dia_clave(u))],
 102: [C('PRISION2_49346', grande=1)], 103: [C('LUCES_AZULES_7315')], 104: [MAPA('mapa madrid y cantabria')],
 105: [Gf(lambda u: B5.nota(u, '5 DELITOS', 'Infobae · 05/12/2026', [], ['·  Organización criminal.', '·  Contra la salud pública.', '·  Blanqueo de capitales.', '·  Daños informáticos.', '·  Falsedad documental.'], None, 'COMO PRESUNTOS AUTORES', 'SEGÚN LO PUBLICADO'))],
 106: [TB(TB_5, ('MADRE', 'NOVIA'), 'SU MADRE · SU NOVIA')], 107: [TB(TB_5, ('TV',), 'UN COLABORADOR DE TV')], 108: [TB(TB_5)],
 109: [Gf(lambda u: B5.nota(min(0.5, u * 0.6), 'LA ÚLTIMA FRASE', NOTA_M3['fuente'], NOTA_M3['filas'], NOTA_M3['clave'], None, scroll=True))],
 110: [Gf(lambda u: B5.nota(0.3 + 0.7 * u, 'LA ÚLTIMA FRASE', NOTA_M3['fuente'], NOTA_M3['filas'], NOTA_M3['clave'], 'un puerto español'))],
 111: [C('PUERTO_N_380829', pos=0.3)], 112: [C('CELDA_F_553836.jpg', rec=1)], 113: [C('PASILLO2_28237', pos=0.6, rec=1)], 114: [C('PUERTO_N_385123', pos=0.2)],
 115: [C('GRUAS_AMANECER_360536')], 116: [C('BARCO_32052')], 117: [C('PUERTO2_216314', txt=0, fx=lambda im, u, us: B5.capa_contador_barra(im, u))], 118: [Gf(B3.rejilla)],
 119: [C('BILLETES_133501')], 120: [C('ESTIBADOR_237249'), C('CAMION_145455')], 121: [C('SOMBRA_387872')],
 122: [Gf(lambda u: B5.iconos(u, [('HABLAN', 'bocadillo'), ('SE ARREPIENTEN', 'cara'), ('COBRAN', 'billete')], 'PERSONAS', cabecera='EL PUNTO DÉBIL'))],
 123: [C('PUERTO_N_385123', pos=0.5, fx=lambda im, u, us: fx_rejilla(im, u))], 124: [C('PUERTO_N_385123', pos=0.75, grande=1, fx=lambda im, u, us: fx_rejilla(im, 1))],
 125: [Gf(B3.login)], 126: [Gf(B3.ficha_recogida)], 127: [C('CAMION_98445')], 128: [C('GRUAS_AMANECER_129250', pos=0.6)], 129: [Gf(lambda u: B3.tabla(u))],
 130: [C('PUERTO_NOCHE_F_3541607.jpg')], 131: [C('CAMION_145455', pos=0.1, fx=lambda im, u, us: B5.capa_etiquetas(im, u))], 132: [Gf(B3.arco)], 133: [C('LANCHA_2946')],
 134: [Gf(linea_pantalla)], 135: [C('CAMARA_320453', pos=0.6), C('PRISION2_20466')], 136: [C('PUERTO_N_385123', pos=0.35, fx=lambda im, u, us: fx_red_puntos(im, u))],
 137: [MAPA('¿? varios puertos')], 138: [Gf(lambda u: B5.nota(0.55 + 0.45 * u, '«UN PUERTO ESPAÑOL»', NOTA_M3['fuente'], NOTA_M3['filas'], NOTA_M3['clave'], 'un puerto español'))],
 139: [MAPA('¿? varios puertos')], 140: [MAPA('mapa barcelona')], 141: [C('BCN_PUERTO_8000071_terminal.jpg')],
 142: [Gf(rotulo_sobre('BCN_PUERTO_8000071.jpg', 'FUENTES CITADAS POR EFE', 'no lo dice la nota oficial'))], 143: [C('GRUAS_AMANECER_360823')],
 144: [Gf(lambda u: B3.tabla(u, 'UN DATO VALE MÁS'))], 145: [TB(TB_6, ('PLATANOS',), 'UN CONTENEDOR DE PLÁTANOS')], 146: [RUTA], 147: [C('BARCO_23544')], 148: [RUTA],
 149: [C('BILLETES_3816')], 150: [Gf(lambda u: B5.iconos(u, [('ACCESOS', 'acceso'), ('DINERO', 'billete')], 'NO SOLO ACCESOS', cabecera='SERVICIOS', ok=(0, 1)))],
 151: [C('BILLETES_133501', pos=0.6)], 152: [Gf(B3.flujo_cripto)], 153: [Gf(rotulo_sobre('BILLETES_3816', '¿POR QUÉ IMPORTA?'))], 154: [C('BILLETES_133501', pos=0.3)],
 155: [C('BILLETES_187588')], 156: [C('BILLETES_174007')], 157: [C('CRIPTO_34616')], 158: [Gf(lambda u: B3.flujo_cripto(0.45 + 0.55 * u))],
 159: [Gf(lambda u: B4.celda_oficina(u, (('DROGA', None), ('PUERTO', 'puerto'), ('DINERO', None)), 'DROGA · PUERTO · DINERO'))], 160: [C('CELDA_F_553836.jpg', rec=1, mov='out')],
 161: [Gf(B3.lista_registros)], 162: [C('SILUETA_201748', anim='tach')], 163: [C('PUERTO_N_380829', pos=0.85, grande=1)],
 164: [C('PANTALLA_27706', fx=lambda im, u, us: B5.capa_glitch(im, u))], 165: [Gf(B4.preguntas)], 166: [Gf(B4.secreto)], 167: [C('CELDA_202987', rec=1, pos=0.65)],
 168: [Gf(B4.dos_moviles)], 169: [C('PUERTO_N_385123', pos=0.9)], 170: [MAPA('¿? varios puertos')], 171: [C('GRUAS_AMANECER_360536', pos=0.7)],
 172: [TB(TB_6 + ('BOCAABAJO',), ('BOCAABAJO',), 'CÓMO TERMINÓ')], 173: [TB(TB_6 + ('BOCAABAJO',), ('BOCAABAJO',))], 174: [Gf(negro)],
 175: [Gf(lambda u: B5.nota(u, 'ACCESO REAL', 'El Independiente · 12/12/2026', [], '·  Un «acceso real» al sistema de gestión de contenedores. El plan se desarticuló «antes de que el sistema manipulado llegara a funcionar».', None, 'SEGÚN EL INDEPENDIENTE', 'CITA'))],
 176: [Gf(B4.frustrado)], 177: [Gf(B1.contenedor)], 178: [RECAP(0.15, 0.25)], 179: [RECAP(0.42, 0.52)], 180: [RECAP(0.75, 1.0)], 181: [Gf(lambda u: B1.siluetas(u))],
 182: [C('CELDA_202987', rec=1, pos=0.9, fx=lambda im, u, us: fx_apagar(im, u))],
 183: [Gf(lambda u: B5.partida(u, B5.foto('PANTALLA_391370', 0.5), B5.foto('FOLIOS_143683', 0.5), 'LO DIGITAL', 'LO ANALÓGICO', 'LA PARADOJA', rec=False))],
 184: [C('CARTA_8851', pos=0.3), C('CELDA_202987', rec=1, pos=0.1)], 185: [Gf(lambda u: B4.leyenda(u))], 186: [Gf(B5.rastro)], 187: [C('ENFERMERIA_142527')],
 188: [Gf(lambda u: B1.siluetas(u))], 189: [C('GOTA_199596', pos=0.8)], 190: [C('SILUETA_289007', pos=0.3)], 191: [C('PASILLO2_397781')], 192: [Gf(lambda u: B4.leyenda(u, True))],
 193: [TB(TB_6, ('MADRE', 'BORRASKA', 'PUERTO'), 'MADRE · AUDIENCIA · PUERTO')], 194: [Gf(lambda u: B2.carpeta(max(0.05, 1 - 0.9 * u), 'OPERACIÓN WAYRA', 'Audiencia Nacional · causa secreta'))],
 195: [TB(TB_6 + ('PIEZA',), ('PIEZA',), 'NUEVA INVESTIGACIÓN')], 196: [C('PRISION_EXT_218979', pos=0.2)], 197: [Gf(B4.secreto)],
 198: [Gf(rotulo_sobre(None, 'NADIE HA SIDO JUZGADO', 'son acusaciones hasta que haya sentencia'))], 199: [C('PUERTO_NOCHE_F_3541607.jpg', mov='out')],
 200: [C('TIERRA_8947')], 201: [Gf(B4.encuesta)], 202: [Gf(lambda u: B5.iconos(u, [('TE LEO', 'comentario')], 'EN LOS COMENTARIOS', cabecera='TU OPINIÓN'))],
 203: [dict(t='final')],
}
assert sorted(PLAN) == list(range(len(R))), 'faltan filas en el plan'
CAPS = MF.CAPS


def archivos_usados():
    us = set()
    for i, partes in PLAN.items():
        for p in partes:
            for q in (p.get('partes') or [p]):
                if q.get('t') == 'clip': us.add(os.path.basename(ruta(q['f'])))
    src = ''.join(open(os.path.join(AQUI, f)).read() for f in ('graficos_b1.py', 'graficos_b2.py', 'graficos_b3.py', 'graficos_b4.py', 'graficos_b5.py', 'montar_v10.py'))
    for m in re.findall(r"(?:fotograma|fondo_foto|foto|fotograma_t)\('([A-Z0-9_]+(?:\.jpg)?)'", src): us.add(os.path.basename(ruta(m)))
    us.add('CELDA_F_553836.jpg')
    return us


MF.usados = archivos_usados


# ------------------------------------------------------------------ render
def segmentos():
    return MF.segmentos()


def _render_parte(p, i, k0, n, total_n, enc, tx, big=False):
    """Escribe n fotogramas de la parte p (k0 = primer fotograma de la parte dentro del plano)."""
    t = p['t']
    gen = None
    if t == 'clip':
        gen = clip_frames(p['f'], n, i * 7 + k0, p.get('mov', 'punch' if i in MF.PUNCH and k0 == 0 else 'push'), p.get('pos'), bool(p.get('reverso')))
    congel = None; ult = None
    for k in range(n):
        u = k / max(1, n - 1); us = (k0 + k) / FPS; kk = k0 + k
        if t == 'clip':
            fr = next(gen)
            if p.get('congela') is not None and u >= p['congela']:
                if congel is None: congel = fr
                fr = congel
            img = Image.fromarray(fr).convert('RGBA')
            if not p['f'].startswith(('DATOS', 'PANTALLA', 'BILLETES', 'CRIPTO')): MF.vineta(img, 0.55)
            if p.get('fx'): img = p['fx'](img, u, us).convert('RGBA')
            if p.get('rec'): MF.recreacion(img)
            if tx and p.get('txt', 1):
                g = p.get('grande')
                MF.DUR_T[0] = total_n / FPS
                MF.texto_grande(img, tx, us, y=HH / 2 - 90 if g else 110, size=150 if g else 112, anim=p.get('anim', ''))
        elif t == 'g':
            if k % 2 == 0 or ult is None:
                img = p['fn'](u).convert('RGBA')
                if img.size != (W, HH): img = img.resize((W, HH), Image.LANCZOS)
                img = encuadre(B1.grano(img.convert('RGB'), 4)); ult = img
            img = ult.copy()
        elif t == 'mapa':
            img = encuadre(mapa_v(k, n, p['row'], tx if 'estremera' not in p['row'] else 'ESTREMERA'))
            if tx and tx not in ('¿?',) and not any(w in p['row'] for w in ('barcelona', 'andorra', 'estremera')):
                MF.DUR_T[0] = total_n / FPS; MF.texto_grande(img, tx, us, y=40, size=96)
        elif t == 'ruta':
            img = encuadre(ruta_v(k, n))
        else:
            img = Image.new('RGBA', (W, HH), (0, 0, 0, 255))
        if i in CAPS:
            if kk / FPS >= STG: img = MF.tarjeta_capitulo(img, kk / FPS - STG, *CAPS[i])
            img = stinger(img, kk / FPS)
        enc.stdin.write(np.asarray(img.convert('RGB')).tobytes())


def _final_frames(enc, n, u0, D):
    import motor as MO
    bg = Image.open(os.path.join(M, 'fotos', 'PUERTO_NOCHE_F_3541607.jpg')).convert('RGB'); bg = ImageOps.fit(bg, (W, HH)).filter(ImageFilter.GaussianBlur(6))
    bg = Image.blend(bg, Image.new('RGB', (W, HH), (0, 0, 0)), 0.25)
    big = bg.resize((int(W * 1.15), int(HH * 1.15)), Image.BILINEAR); lg0 = _logo()
    fK = MF.font(MF.FA, 64); fS = MF.font(MF.FA, 56)
    for k in range(n):
        t = u0 + k / FPS; z = 1.0 + 0.12 * (t / D)
        cw, ch = big.width / z / 1.15, big.height / z / 1.15
        cx = big.width / 2 + 40 * math.sin(t * 0.25); cy = big.height / 2
        img = big.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((W, HH), Image.BILINEAR).convert('RGB')
        a = B1.ease(t / 0.8); d = ImageDraw.Draw(img, 'RGBA')
        d.rectangle([0, 0, W, HH], fill=(0, 0, 0, int(60 * a)))
        # huecos de la pantalla final de YouTube (vídeo a la izquierda, suscribirse a la derecha)
        d.rounded_rectangle([170, 420, 1070, 926], radius=18, outline=(255, 255, 255, int(150 * a)), width=4)
        d.ellipse([1300, 470, 1700, 870], outline=(255, 255, 255, int(150 * a)), width=4)
        d.text((620, 380), 'SIGUIENTE CASO', font=fK, fill=(255, 205, 0, int(255 * a)), anchor='mm')
        d.text((1500, 920), 'SUSCRÍBETE', font=fS, fill=(255, 255, 255, int(255 * a)), anchor='mm')
        # logo GRANDE centrado encima de los huecos, con entrada, latido y aros
        sc = (1.3 - 0.3 * B1.ease(t / 0.6)) * (1 + 0.025 * math.sin(t * 2.2)); sz = int(300 * sc)
        lg = lg0.resize((sz, sz), Image.BILINEAR); lg.putalpha(lg.getchannel('A').point(lambda v: int(v * a)))
        cxl, cyl = W // 2, 185
        for j in range(2):
            r = 172 + j * 20; a0 = (t * 90 * (1 if j else -1) + j * 90) % 360
            d.arc([cxl - r, cyl - r, cxl + r, cyl + r], a0, a0 + 230, fill=((226, 38, 46) if j else (255, 205, 0)) + (int(210 * a),), width=7)
        img = img.convert('RGBA'); img.alpha_composite(lg, (cxl - sz // 2, cyl - sz // 2))
        enc.stdin.write(np.asarray(img.convert('RGB')).tobytes())


def render_seg(sg):
    i = sg['i']; n = max(1, round((sg['b'] - sg['a']) * FPS)); out = os.path.join(FIL, f'f_{i}.mp4')
    if os.path.exists(out) and not os.environ.get('REHACER'): return out
    tmp = out + '.tmp.mp4'
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    if i in ('L', 'C'):
        enc.stdin.close(); enc.wait(); os.remove(tmp)
        return MF.render_seg(sg)
    if i == 'E' or (isinstance(i, int) and PLAN[i][0]['t'] == 'final'):
        r203 = [s for s in segmentos() if s['i'] == 203][0]; e = [s for s in segmentos() if s['i'] == 'E'][0]
        D = e['b'] - r203['a']; u0 = 0 if i != 'E' else e['a'] - r203['a']
        _final_frames(enc, n, u0, D)
    else:
        partes = PLAN[i]; tx = tx_de(i)
        if len(partes) == 1 and partes[0]['t'] == 'montaje':
            partes = partes[0]['partes']
        cortes = [round(n * j / len(partes)) for j in range(len(partes) + 1)]
        for j, p in enumerate(partes):
            _render_parte(p, i, cortes[j], cortes[j + 1] - cortes[j], n, enc, tx if j == 0 or p['t'] == 'clip' else None)
    enc.stdin.close(); enc.wait(); os.replace(tmp, out); return out


def filas(rango=None):
    seg = segmentos()
    if rango: seg = [s for s in seg if (isinstance(s['i'], int) and rango[0] <= s['i'] <= rango[1])]
    seg.sort(key=lambda s: -(s['b'] - s['a']))
    with Pool(4) as p:
        for o in p.imap_unordered(render_seg, seg): print(os.path.basename(o), flush=True)


def hoja():
    seg = [s for s in segmentos()]; ims = []
    for s in seg:
        f = os.path.join(FIL, f"f_{s['i']}.mp4")
        if not os.path.exists(f): continue
        d = s['b'] - s['a']
        r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{d * 0.7:.2f}', '-i', f, '-frames:v', '1', '-vf', 'scale=384:216', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True)
        import io
        try: im = Image.open(io.BytesIO(r.stdout)).convert('RGB')
        except Exception: continue
        ImageDraw.Draw(im).text((6, 4), str(s['i']), fill=(255, 255, 0)); ims.append(im)
    cols = 8
    for h0 in range(0, len(ims), 48):
        bloque = ims[h0:h0 + 48]; rows = math.ceil(len(bloque) / cols)
        m = Image.new('RGB', (384 * cols, 216 * rows))
        for k, im in enumerate(bloque): m.paste(im, ((k % cols) * 384, (k // cols) * 216))
        m.save(os.path.join(AQUI, 'HOJAS', f'v10_hoja_{h0 // 48 + 1}.jpg'), quality=80)
    print(len(ims), 'planos')


# ------------------------------------------------------------------ audio: música + SFX (fase 4) + voz con ducking
def audio():
    import audio as A, sfx_banco as SB, wave
    sys.argv = [sys.argv[0]]
    import fase4 as F4
    A.seccion = MF._seccion_ext(A, A.seccion)
    seg = segmentos(); dur = seg[-1]['b']; SR = A.SR
    res, usados, cortes, pl = F4.planificar(); F4.escribir() if hasattr(F4, 'escribir') else None
    cues = [(max(0, R[i]['t'] - 0.25), m) for i, m, _ in F4.TEMAS]
    for i in F4.SILENCIOS: cues.append((R[i]['t'] - 0.8, 'silencio_corto')); cues.append((R[i]['t'] + 0.05, [m for j, m, _ in F4.TEMAS if j <= i][-1]))
    fin = [s for s in seg if s['i'] == 'E'][0]['a']; cues.append((fin, 'final'))
    cues = sorted(cues)
    mus = A.componer_musica(dur, cues) * 0.55
    N = int(dur * SR); fx = np.zeros((N, 2))
    for t, n, an in list(usados):
        snd = SB.sonido(n); h = zlib.crc32(n.encode())
        A.poner(fx, max(0, t), snd * 0.5, 0.9 * 10 ** ((((zlib.crc32((n + str(round(t))).encode()) % 7) - 3) / 20) * 0.5), pan=((h % 5) - 2) * 0.08)
    # stinger de marca en cada capítulo: mismo diseño, SFX distinto cada vez (planificador con la regla de variedad)
    extra = []
    for fam, i in zip(('glitch', 'impacto', 'succion', 'whoosh', 'braam'), sorted(CAPS)):
        n = pl.elige(fam, R[i]['t'])
        if n: usados.append((R[i]['t'], n, 'corte')); extra.append((R[i]['t'], n))
    for t, n in extra:
        snd = SB.sonido(n); A.poner(fx, max(0, t), snd * 0.5, 1.0)
    import csv
    ev_csv = os.path.join(AQUI, 'eventos_sfx.csv')
    with open(ev_csv, 'a', newline='') as fh:
        w_ = csv.writer(fh)
        for t, n in extra: w_.writerow([f'{t:.2f}', n[6:] if n.startswith('BANCO/') else f'MONTAJE/SFX/{n}.wav', '' if n.startswith('BANCO/') else SB.familia_de(n)])
    au = subprocess.run([sys.executable, os.path.abspath(os.path.join(VID, '../../../../ESTUDIO/scripts/auditoria_sfx.py')), ev_csv], capture_output=True, text=True)
    print('stingers', extra, '· auditoría con stingers', au.returncode, au.stdout.strip().splitlines()[-1:] )
    L = [s for s in seg if s['i'] == 'L'][0]
    # voz
    with wave.open(os.path.join(VID, 'AUDIO', 'voz_completa.wav')) as wf:
        vz = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768; vsr = wf.getframerate()
    if vsr != SR:
        idx = np.arange(int(len(vz) * SR / vsr)) * vsr / SR; vz = np.interp(idx, np.arange(len(vz)), vz)
    voz = np.zeros(N); voz[:min(N, len(vz))] = vz[:N]
    # ducking: envolvente de la voz (ventana 50 ms), música −10 dB y SFX −4 dB bajo la voz, ataque 60 ms / suelta 400 ms
    win = int(0.05 * SR); env = np.sqrt(np.convolve(voz ** 2, np.ones(win) / win, mode='same'))
    act = (env > 0.02).astype(np.float32)
    def suav(x, ata, sue, rate):
        y = np.empty_like(x); a1 = math.exp(-1 / (ata * rate)); a2 = math.exp(-1 / (sue * rate)); s = 0.0
        for k0 in range(0, len(x), 4096):
            blk = x[k0:k0 + 4096]
            for j in range(len(blk)):
                v = blk[j]; s = (a1 * s + (1 - a1) * v) if v > s else (a2 * s + (1 - a2) * v); y[k0 + j] = s
        return y
    sub = act[::48]; sm = suav(sub, 0.06, 0.4, SR / 48)
    sm = np.repeat(sm, 48)[:N]
    if len(sm) < N: sm = np.pad(sm, (0, N - len(sm)), mode='edge')
    g_mus = 10 ** (-10 * sm / 20); g_fx = 10 ** (-4 * sm / 20)
    mus = mus / max(1e-6, np.abs(mus).max()) * 0.55; fx = fx / max(1e-6, np.abs(fx).max()) * 0.6
    mix = mus * g_mus[:, None] * 1.1 + fx * g_fx[:, None] * 0.75 + np.stack([voz, voz], -1) * 1.0
    mix = mix / max(1e-6, np.abs(mix).max()) * 0.89
    A.guardar(os.path.join(SAL, 'mezcla_v10.wav'), mix)
    print('mezcla', round(dur, 1), 's · eventos SFX', len(usados))


def final():
    seg = segmentos(); lst = os.path.join(FIL, 'lista.txt')
    def f_(s): return os.path.join(FIL if s['i'] not in ('L', 'C') else MF.FIL, f"f_{s['i']}.mp4")
    open(lst, 'w').write(''.join(f"file '{f_(s)}'\n" for s in seg))
    MF.ass(); crudo = os.path.join(FIL, 'crudo.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', crudo], check=True)
    pre = os.path.join(FIL, 'pre.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', crudo, '-i', os.path.join(SAL, 'mezcla_v10.wav'),
                    '-vf', f"lut3d={MF.LUT},eq=gamma=1.06:saturation=0.95:contrast=1.04,vignette=PI/5,noise=alls=6:allf=t+u,crop=iw-16:ih-16:x='8+3*sin(t*1.3)':y='8+3*cos(t*1.1)',scale=1920:1080" + ('' if os.environ.get('SIN_SUBS') else f",ass={os.path.join(MF.SAL, 'subs.ass')}"),
                    '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', '-ar', '48000', '-shortest', pre], check=True)
    # loudnorm en dos pasadas a −14 LUFS / −1,5 dBTP (vídeo copiado)
    m = subprocess.run(['ffmpeg', '-hide_banner', '-i', pre, '-vn', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    js = json.loads(m[m.rindex('{'):m.rindex('}') + 1])
    af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,"
          "alimiter=limit=0.70:level=false:attack=0.5:release=50")
    sal = os.path.join(SAL, 'alcasec2_CON_VOZ_v15_SIN_SUBS.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-map', '0:v', '-map', '0:a', '-c:v', 'copy', '-af', af, '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', sal], check=True)
    m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', sal, '-vn', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    j2 = json.loads(m2[m2.rindex('{'):m2.rindex('}') + 1]); print(sal, 'LUFS', j2['input_i'], 'TP', j2['input_tp'])


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'filas': filas((int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else None)
    elif c == 'hoja': hoja()
    elif c == 'audio': audio()
    elif c == 'final': final()
    elif c == 'usados': print(sorted(archivos_usados()))
