"""Grafismo del vídeo PCC / Clínica Las Américas (estilo «informativo de investigación», D-ESTUDIO-074).
Todo a 1920x1080, RGB (PIL). Cada función devuelve una imagen para el instante u ∈ [0, 1] del plano.
Paleta: negro azulado, amarillo de canal (AM), rojo alerta, azul policial. Tipografías: Anton (titulares) e Inter (datos).
Franja de subtítulos libre: nada importante por debajo de y = 900.
"""
import os, math, functools, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1920, 1080
AQUI = os.path.dirname(os.path.abspath(__file__))
HERR = os.path.abspath(os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/montaje'))
FA = os.path.join(HERR, 'datos', 'fuentes', 'Anton-Regular.ttf')
FI = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
FIB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
FMONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
FIR = '/usr/share/fonts/opentype/inter/Inter-Medium.otf' if os.path.exists('/usr/share/fonts/opentype/inter/Inter-Medium.otf') else FI
LOGO = os.path.abspath(os.path.join(AQUI, '../../../MARCA/logo_canal_original.png'))
AM = (255, 206, 0); ROJO = (230, 40, 40); AZUL = (60, 120, 255); BL = (245, 245, 245); GR = (150, 155, 165); FONDO = (10, 12, 18)
SUB_Y = 900


@functools.lru_cache(maxsize=64)
def font(p, s): return ImageFont.truetype(p, int(s))


def ease(u): u = max(0.0, min(1.0, u)); return 1 - (1 - u) ** 3
def ease_io(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def seg(u, a, b): return max(0.0, min(1.0, (u - a) / max(1e-6, b - a)))


# ------------------------------------------------------------------ texturas de fondo
@functools.lru_cache(maxsize=4)
def _ruido(seed=1):
    r = np.random.default_rng(seed).normal(0, 1, (H // 2, W // 2)).astype(np.float32)
    return r


@functools.lru_cache(maxsize=4)
def fondo_expediente(seed=3):
    """Mesa oscura cálida con viñeta (textura de papel/madera difusa), para tableros y fichas."""
    rng = np.random.default_rng(seed)
    base = np.zeros((H, W, 3), np.float32) + np.array([12, 18, 30], np.float32)
    n = np.asarray(Image.fromarray((rng.random((H // 8, W // 8)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    base += (n[..., None] - 0.5) * 18
    yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W * 0.5) / W) ** 2 + ((yy - H * 0.42) / H) ** 2)
    base *= np.clip(1.35 - d * 1.6, 0.25, 1.2)[..., None]
    base[::60, :, :] += 7; base[:, ::60, :] += 7; base[::3, :, :] *= 0.94   # rejilla y líneas de pantalla
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))


@functools.lru_cache(maxsize=4)
def fondo_noche(seed=5):
    rng = np.random.default_rng(seed)
    base = np.zeros((H, W, 3), np.float32) + np.array([8, 11, 20], np.float32)
    n = np.asarray(Image.fromarray((rng.random((H // 10, W // 10)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    base += (n[..., None] - 0.5) * np.array([6, 8, 14])
    yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W * 0.5) / W) ** 2 + ((yy - H * 0.45) / H) ** 2)
    base *= np.clip(1.4 - d * 1.5, 0.3, 1.25)[..., None]
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))


def oscurecer(img, k=0.45):
    return Image.blend(img, Image.new('RGB', img.size, (0, 0, 0)), k)


# ------------------------------------------------------------------ texto
def txt_sombra(img, xy, t, f, fill=BL, sombra=8, ancla='la', stroke=0):
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.text((xy[0] + 4, xy[1] + 6), t, font=f, fill=(0, 0, 0, 220), anchor=ancla)
    sh = sh.filter(ImageFilter.GaussianBlur(sombra))
    img.paste(sh, (0, 0), sh)
    ImageDraw.Draw(img).text(xy, t, font=f, fill=fill, anchor=ancla, stroke_width=stroke, stroke_fill=(0, 0, 0))
    return img


def ancho(t, f): return ImageDraw.Draw(Image.new('RGB', (1, 1))).textlength(t, font=f)


def chip_dato(img, u, cifra, texto, fuente=None, x=110, y=690):
    """Rótulo de dato de informativo: barra amarilla + cifra grande + texto + fuente. Entra deslizando."""
    a = ease(seg(u, 0.0, 0.18));
    if a <= 0: return img
    fc = font(FA, 112); ft = font(FI, 38); ff = font(FIR, 26)
    wc = ancho(cifra, fc) if cifra else 0; wt = ancho(texto, ft); wf = ancho(fuente, ff) if fuente else 0
    wbox = int((wc + 34 if cifra else 0) + max(wt, wf) + 70)
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    dx = int((1 - a) * -wbox)
    d.rectangle((x + dx - 30, y - 18, x + dx + wbox, y + 150), fill=(0, 0, 0, 170))
    d.rectangle((x + dx - 30, y - 18, x + dx - 18, y + 150), fill=AM + (255,))
    img.paste(ov, (0, 0), ov)
    if cifra: txt_sombra(img, (x + dx, y - 6), cifra, fc, AM, 6)
    txt_sombra(img, (x + dx + (wc + 34 if cifra else 0), y + 38), texto, ft, BL, 6)
    if fuente: ImageDraw.Draw(img).text((x + dx + (wc + 34 if cifra else 0), y + 92), fuente, font=ff, fill=GR)
    return img


def titular(img, u, texto, sub=None, y=380, color=BL, size=150):
    """Titular central grande (tarjeta de capítulo sobreimpresa o golpe de texto)."""
    a = ease(seg(u, 0.0, 0.15)); f = font(FA, size)
    if a <= 0: return img
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rectangle((0, y - 40, W, y + int(size * 1.02) * len(texto.split('\n')) + (int(size * 0.22) + 70 if sub else 30)), fill=(0, 0, 0, int(120 * a)))
    img.paste(ov, (0, 0), ov)
    lines = texto.split('\n'); yy = y
    for ln in lines:
        txt_sombra(img, (W // 2, yy + int((1 - a) * 30)), ln, f, color, 10, 'ma'); yy += int(size * 1.02)
    if sub: txt_sombra(img, (W // 2, yy + int(size * 0.22)), sub, font(FI, 40), AM, 6, 'ma')
    return img


def capitulo(img, u, num, titulo):
    """Título de capítulo sobreimpreso 1,5 s: número amarillo + título, con línea que se dibuja."""
    a = ease(seg(u, 0.0, 0.25)); b = 1 - ease(seg(u, 0.8, 1.0))
    k = min(a, b)
    if k <= 0: return img
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rectangle((0, 0, W, H), fill=(0, 0, 0, int(110 * k)))
    img.paste(ov, (0, 0), ov)
    f1 = font(FA, 70); f2 = font(FA, 130)
    txt_sombra(img, (W // 2, 330), f'CAPÍTULO {num}', f1, AM, 6, 'ma')
    txt_sombra(img, (W // 2, 420), titulo, f2, BL, 10, 'ma')
    L = int(700 * a); ImageDraw.Draw(img).rectangle((W // 2 - L // 2, 590, W // 2 + L // 2, 596), fill=AM)
    return img


def cita(img, u, texto, autor):
    a = ease(seg(u, 0.0, 0.2))
    if a <= 0: return img
    img = Image.blend(img, oscurecer(img, 0.6), a)
    f = font(FIB, 58); lines = []; cur = ''
    for w_ in ('«' + texto + '»').split():
        if ancho(cur + ' ' + w_, f) > 1500: lines.append(cur); cur = w_
        else: cur = (cur + ' ' + w_).strip()
    lines.append(cur); y = 470 - len(lines) * 40
    n_vis = len(lines) if u > 0.35 else max(1, int(len(lines) * seg(u, 0.05, 0.35) + 0.999))
    for ln in lines[:n_vis]:
        txt_sombra(img, (W // 2, y), ln, f, BL, 8, 'ma'); y += 78
    txt_sombra(img, (W // 2, y + 20), '— ' + autor, font(FI, 34), AM, 6, 'ma')
    return img


def sello(img, u, texto, col=ROJO, cx=W // 2, cy=420, ang=-8, size=110):
    """Etiqueta de noticiario: caja sólida horizontal que entra deslizando (sustituye al sello de tinta, D-crítica 28/12)."""
    a = ease(seg(u, 0.05, 0.2))
    if a <= 0: return img
    f = font(FA, int(size * 0.62)); tw = ancho(texto, f); pw, ph = int(tw + 56), int(size * 0.62 * 1.45)
    x0 = int(cx - pw / 2); y0 = int(cy - ph / 2); wv = int(pw * a)
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rectangle((x0 + 8, y0 + 10, x0 + wv + 8, y0 + ph + 10), fill=(0, 0, 0, 150))
    d.rectangle((x0, y0, x0 + wv, y0 + ph), fill=col + (255,))
    img.paste(ov, (0, 0), ov)
    if a > 0.6:
        tc = (15, 15, 15) if col == AM else BL
        ImageDraw.Draw(img).text((x0 + pw // 2, y0 + ph // 2), texto, font=f, fill=tc, anchor='mm')
    return img


def recreacion(img):
    f = font(FI, 30); d = ImageDraw.Draw(img); t = 'IMAGEN ILUSTRATIVA'
    w_ = ancho(t, f); d.rectangle((W - w_ - 78, 40, W - 40, 92), fill=(0, 0, 0)); d.rectangle((W - w_ - 78, 40, W - w_ - 70, 92), fill=AM)
    d.text((W - w_ - 56, 48), t, font=f, fill=BL)
    return img


def ilustrativo(img):
    return recreacion(img)


def ultima_hora(img, u, texto):
    """Cinta de «última hora» (solo en el gancho)."""
    a = ease(seg(u, 0, 0.2)); d = ImageDraw.Draw(img); y = 790
    x0 = int(-700 * (1 - a))
    d.rectangle((x0 + 0, y, x0 + 330, y + 70), fill=ROJO); d.text((x0 + 22, y + 10), 'ÚLTIMA HORA', font=font(FA, 46), fill=BL)
    d.rectangle((x0 + 330, y, x0 + 330 + 1100, y + 70), fill=(0, 0, 0)); d.text((x0 + 360, y + 15), texto, font=font(FI, 36), fill=BL)
    return img


# ------------------------------------------------------------------ contador 7 contra 30
def _escudo(d, cx, cy, s, col, alpha=255):
    pts = [(cx - s, cy - s * 1.1), (cx + s, cy - s * 1.1), (cx + s, cy + s * 0.1), (cx, cy + s * 1.2), (cx - s, cy + s * 0.1)]
    d.polygon(pts, fill=col + (alpha,))


def _silueta(d, cx, cy, s, col, alpha=255):
    d.ellipse((cx - s * 0.32, cy - s * 1.35, cx + s * 0.32, cy - s * 0.72), fill=col + (alpha,))
    d.rounded_rectangle((cx - s * 0.5, cy - s * 0.66, cx + s * 0.5, cy + s * 0.55), int(s * 0.18), fill=col + (alpha,))
    d.rectangle((cx - s * 0.42, cy + s * 0.5, cx - s * 0.08, cy + s * 1.35), fill=col + (alpha,))
    d.rectangle((cx + s * 0.08, cy + s * 0.5, cx + s * 0.42, cy + s * 1.35), fill=col + (alpha,))
    d.line((cx + s * 0.2, cy - s * 0.3, cx + s * 1.05, cy - s * 0.55), fill=col + (alpha,), width=max(3, int(s * 0.14)))


def siete_contra_30(img, u, policias=7, atacantes=30, mirar='puerta', retenidos=0, fade=0.0, escala=1.0):
    """Motivo recurrente: 7 escudos azules frente a 30 siluetas rojas. mirar: 'puerta' | 'cama'."""
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    a = ease(seg(u, 0, 0.35)); al = int(255 * (1 - fade))
    s = 28 * escala
    for k in range(policias):
        if k / max(1, policias) > a + 0.01: break
        x = 260 + (k % 4) * 78 * escala; y = 380 + (k // 4) * 120 * escala
        sep = (k < retenidos)
        _escudo(d, x + (40 if sep else 0), y + (40 if sep else 0), s, AZUL if not sep else (90, 90, 110), al)
    for k in range(atacantes):
        if k / max(1, atacantes) > a + 0.01: break
        c, r = k % 10, k // 10
        x = 900 + c * 82 * escala; y = 330 + r * 140 * escala
        _silueta(d, x, y, s * 1.3, ROJO, al)
    img.paste(ov, (0, 0), ov)
    f = font(FA, 120)
    if policias: txt_sombra(img, (360, 640), f'{policias}', f, (120, 170, 255), 6, 'ma')
    txt_sombra(img, (1270, 640), f'{atacantes}', f, (255, 90, 90), 6, 'ma')
    if policias: txt_sombra(img, (360, 780), 'POLICÍAS', font(FA, 50), BL, 5, 'ma')
    txt_sombra(img, (1270, 780), 'HOMBRES ARMADOS', font(FA, 50), BL, 5, 'ma')
    if mirar == 'cama':
        txt_sombra(img, (W // 2, 200), '¿RESCATE... O ALGO PEOR?', font(FA, 78), AM, 6, 'ma')
    return img


# ------------------------------------------------------------------ mapas (Natural Earth, equirectangular)
MAPA_BB = (-112.0, -45.0, 30.0, 62.0)     # lon0, lat0, lon1, lat1 del lienzo grande
MAPA_PX = 26                              # px por grado
SITIOS = {'SANTA CRUZ': (-63.18, -17.78), 'GOIÂNIA': (-49.25, -16.68), 'SÃO PAULO': (-46.63, -23.55), 'TAUBATÉ': (-45.56, -23.03),
          'P. VENCESLAU': (-51.85, -21.87), 'SANTOS': (-46.33, -23.96), 'AMBERES': (4.40, 51.22), 'LISBOA': (-9.14, 38.72),
          'ESPAÑA': (-3.7, 40.4), 'VIRGINIA': (-77.05, 38.80), 'BOLIVIA': (-64.7, -16.5), 'BRASIL': (-51.9, -10.5), 'GOIÁS': (-49.6, -15.9),
          'PARAGUAY': (-58.4, -23.4), 'CLÍNICA': (-63.18, -17.78), 'FRONTERA_E': (-58.9, -16.3), 'CONCEPCIÓN': (-62.02, -16.14), 'PERÚ': (-75.0, -9.5), 'COLOMBIA': (-73.5, 4.0), 'PORTUGAL': (-8.2, 39.6)}


@functools.lru_cache(maxsize=1)
def _lienzo_mapa():
    d = np.load(os.path.join(HERR, 'datos', 'natural_earth_10m.npz'), allow_pickle=True)
    lon0, lat0, lon1, lat1 = MAPA_BB; Wm = int((lon1 - lon0) * MAPA_PX); Hm = int((lat1 - lat0) * MAPA_PX)
    def P(pts): return [((x - lon0) * MAPA_PX, (lat1 - y) * MAPA_PX) for x, y in pts]
    def polys(kp, ki):
        pts, idx = d[kp], d[ki]; out = []; s = 0
        for e in idx:
            out.append(pts[s:e]); s = e
        return out
    im = Image.new('RGB', (Wm, Hm), (9, 14, 24)); dr = ImageDraw.Draw(im)
    for pl in polys('land_pts', 'land_idx'):
        if len(pl) < 3: continue
        xs, ys = pl[:, 0], pl[:, 1]
        if xs.max() < lon0 - 5 or xs.min() > lon1 + 5 or ys.max() < lat0 - 5 or ys.min() > lat1 + 5: continue
        dr.polygon(P(pl), fill=(46, 56, 76), outline=(105, 125, 155))
    for pl in polys('fronteras_pts', 'fronteras_idx'):
        if len(pl) < 2: continue
        xs, ys = pl[:, 0], pl[:, 1]
        if xs.max() < lon0 or xs.min() > lon1 or ys.max() < lat0 or ys.min() > lat1: continue
        dr.line(P(pl), fill=(130, 145, 175), width=4)
    return im


def lonlat_px(lon, lat):
    lon0, lat0, lon1, lat1 = MAPA_BB
    return (lon - lon0) * MAPA_PX, (lat1 - lat) * MAPA_PX


def _resaltar_pais(base, nombre_lonlat, col):
    return base


def mapa(u, vista0, vista1=None, pins=(), rutas=(), etiquetas=(), titulo=None, ola=None, frontera=None, coches=False):
    """vista = (lon_centro, lat_centro, ancho_grados). pins = [(nombre, color)], rutas = [(lista de nombres, color, a, b)] (dibujo entre u=a y u=b),
    etiquetas = [(texto, lon, lat, color)], ola = [(lon, lat)] puntos que estallan en secuencia."""
    big = _lienzo_mapa()
    v1 = vista1 or vista0; k = ease_io(u)
    cx = vista0[0] + (v1[0] - vista0[0]) * k; cy = vista0[1] + (v1[1] - vista0[1]) * k; wd = vista0[2] + (v1[2] - vista0[2]) * k
    wpx = wd * MAPA_PX; hpx = wpx * H / W; px, py = lonlat_px(cx, cy)
    box = (px - wpx / 2, py - hpx / 2, px + wpx / 2, py + hpx / 2)
    img = big.transform((W, H), Image.EXTENT, box, Image.BILINEAR)
    sc = W / wpx
    def S(lon, lat):
        x, y = lonlat_px(lon, lat); return ((x - box[0]) * sc, (y - box[1]) * sc)
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    if frontera:   # (lista lon,lat) que se dibuja con brillo
        a, b = frontera[1], frontera[2]; t = seg(u, a, b); pts = [S(*p) for p in frontera[0]]
        n = max(2, int(len(pts) * t))
        if n >= 2: d.line(pts[:n], fill=AM + (255,), width=6)
    for nombres, col, a, b in rutas:
        t = ease(seg(u, a, b))
        if t <= 0: continue
        pts = [S(*SITIOS[n]) for n in nombres]
        segs = list(zip(pts[:-1], pts[1:])); L = [math.dist(p, q) for p, q in segs]; tot = sum(L) * t; acc = 0
        for (p, q), l in zip(segs, L):
            if acc >= tot: break
            r = min(1, (tot - acc) / max(1e-6, l)); e = (p[0] + (q[0] - p[0]) * r, p[1] + (q[1] - p[1]) * r)
            # arco ligero
            d.line([p, e], fill=col + (90,), width=16); d.line([p, e], fill=col + (255,), width=6)
            acc += l
        if t < 1 and not coches:
            d.ellipse((e[0] - 10, e[1] - 10, e[0] + 10, e[1] + 10), fill=BL + (255,))
        if coches and 0 < t < 1:   # convoy de todoterrenos como iconos
            ang = math.atan2(e[1] - p[1], e[0] - p[0])
            for c in range(4):
                cx_, cy_ = e[0] - math.cos(ang) * c * 34, e[1] - math.sin(ang) * c * 34
                d.rounded_rectangle((cx_ - 14, cy_ - 9, cx_ + 14, cy_ + 9), 4, fill=(20, 20, 24, 255), outline=ROJO + (255,), width=3)
    if ola:
        for j, (lo, la) in enumerate(ola):
            t = seg(u, 0.1 + 0.6 * j / max(1, len(ola)), 0.2 + 0.6 * j / max(1, len(ola)))
            if t <= 0: continue
            x, y = S(lo, la); r = 6 + 22 * (1 - t) if t < 1 else 6
            d.ellipse((x - r, y - r, x + r, y + r), outline=ROJO + (int(255 * (1 - t * 0.6)),), width=3); d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=ROJO + (255,))
    img.paste(ov, (0, 0), ov)
    fl = font(FA, 44)
    for nombre, col in pins:
        x, y = S(*SITIOS[nombre]); pul = 0.5 + 0.5 * math.sin(u * 12)
        d2 = ImageDraw.Draw(img)
        r = 16 + 10 * pul; d2.ellipse((x - r, y - r, x + r, y + r), outline=col, width=4); d2.ellipse((x - 9, y - 9, x + 9, y + 9), fill=col)
        txt_sombra(img, (x + 26, y - 30), nombre, fl, BL, 5)
    for texto, lo, la, col in etiquetas:
        x, y = S(lo, la); txt_sombra(img, (x, y), texto, font(FA, 56), col, 6, 'mm')
    if titulo: txt_sombra(img, (W // 2, 50), titulo, font(FA, 72), AM, 8, 'ma')
    return img


# ------------------------------------------------------------------ red ADE-PCC-Marset (tablero que se construye)
NODOS = {'CLÍNICA': (370, 300, 'SANTA CRUZ · 07/12'), 'ENGRI': (960, 250, 'ACUSADO · «PABLO ESCOBAR DE GOIÁS»'),
         'ADE': (960, 610, 'AMIGOS DO ESTADO'), 'PCC': (1550, 610, 'PRIMEIRO COMANDO DA CAPITAL'), 'MARSET': (370, 760, 'RED DE SEBASTIÁN MARSET'),
         '¿PARA QUIÉN?': (960, 610, 'PISTA ABIERTA')}
ARISTAS = {('CLÍNICA', 'ENGRI'): 'OBJETIVO', ('ENGRI', 'ADE'): 'LÍDER (MP DE GOIÁS)', ('ADE', 'PCC'): 'ALIADA', ('ADE', 'MARSET'): 'SEGURIDAD DE CARGAS',
           ('ENGRI', '¿PARA QUIÉN?'): '?'}


def _ficha(img, cx, cy, titulo, sub, col_borde=BL, foco=False, tapada=False, alpha=1.0):
    w_, h_ = 540, 210
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rectangle((cx - w_ // 2 + 10, cy - h_ // 2 + 12, cx + w_ // 2 + 10, cy + h_ // 2 + 12), fill=(0, 0, 0, int(140 * alpha)))
    d.rectangle((cx - w_ // 2, cy - h_ // 2, cx + w_ // 2, cy + h_ // 2), fill=(14, 22, 38, int(240 * alpha)), outline=(AM if foco else (70, 110, 170)) + (int(255 * alpha),), width=6 if foco else 2)
    d.rectangle((cx - w_ // 2, cy - h_ // 2, cx + w_ // 2, cy - h_ // 2 + 8), fill=(AM if foco else AZUL) + (int(255 * alpha),))
    d.rectangle((cx - w_ // 2 + 16, cy - h_ // 2 + 16, cx - w_ // 2 + 156, cy + h_ // 2 - 16), fill=(24, 34, 54, int(255 * alpha)))
    _silueta(d, cx - w_ // 2 + 86, cy + 22, 52, (70, 90, 120), int(255 * alpha))
    img.paste(ov, (0, 0), ov); dd = ImageDraw.Draw(img)
    if tapada:
        dd.rectangle((cx - w_ // 2 + 172, cy - 50, cx + w_ // 2 - 18, cy + 50), fill=(20, 20, 20)); dd.text((cx + 80, cy), '?', font=font(FA, 90), fill=AM, anchor='mm')
    else:
        dd.text((cx - w_ // 2 + 176, cy - 74), titulo, font=font(FA, 60), fill=BL)
        f = font(FMONO, 23); words = sub.split(); l1, l2 = '', ''
        for w2 in words:
            if ancho(l1 + ' ' + w2, f) < 330 and not l2: l1 = (l1 + ' ' + w2).strip()
            else: l2 = (l2 + ' ' + w2).strip()
        dd.text((cx - w_ // 2 + 176, cy + 6), l1, font=f, fill=(160, 190, 230)); dd.text((cx - w_ // 2 + 176, cy + 40), l2, font=f, fill=(160, 190, 230))
        return img


def red(u, visibles, aristas, foco=(), corte=None, tapada=(), titulo=None, nueva=None):
    """Tablero de corcho oscuro: fichas visibles + hilos rojos. nueva = nodo que entra en este plano (animado);
    corte = arista que se corta (animación)."""
    img = fondo_expediente().copy()
    d = ImageDraw.Draw(img); etiquetas_ = []
    for (a, b) in aristas:
        if a not in visibles or b not in visibles: continue
        pa, pb = NODOS[a][:2], NODOS[b][:2]
        t = 1.0 if nueva not in (a, b) else ease(seg(u, 0.25, 0.6))
        if (a, b) == corte:
            k = seg(u, 0.3, 0.6); mid = ((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2)
            d.line([pa, (pa[0] + (mid[0] - pa[0]) * (1 - 0.15 * k), pa[1] + (mid[1] - pa[1]) * (1 - 0.15 * k))], fill=(190, 25, 25), width=5)
            d.line([(pb[0] + (mid[0] - pb[0]) * (1 - 0.15 * k), pb[1] + (mid[1] - pb[1]) * (1 - 0.15 * k)), pb], fill=(190, 25, 25), width=5)
            continue
        e = (pa[0] + (pb[0] - pa[0]) * t, pa[1] + (pb[1] - pa[1]) * t)
        d.line([pa, e], fill=(190, 25, 25), width=5)
        if t >= 1 and ARISTAS.get((a, b)): etiquetas_.append((pa, pb, ARISTAS[(a, b)]))
    for n in visibles:
        x, y, sub = NODOS[n]; al = 1.0 if n != nueva else ease(seg(u, 0.0, 0.3))
        dy = 0 if n != nueva else int((1 - al) * -60)
        _ficha(img, x, y + dy, n, sub, foco=(n in foco), tapada=(n in tapada), alpha=al)
    d = ImageDraw.Draw(img)
    for pa, pb, lab in etiquetas_:
        m = ((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2); fw = ancho(lab, font(FI, 26))
        d.rectangle((m[0] - fw / 2 - 12, m[1] - 20, m[0] + fw / 2 + 12, m[1] + 20), fill=(15, 15, 15), outline=AM, width=2); d.text(m, lab, font=font(FI, 26), fill=AM, anchor='mm')
    if titulo: txt_sombra(img, (W // 2, 40), titulo, font(FA, 64), AM, 6, 'ma')
    return img


# ------------------------------------------------------------------ piezas sueltas
def contador(img, u, n0, n1, rotulo, fuente=None, color=AM, y=330, fmt='{:,}'):
    v = n0 + (n1 - n0) * ease(seg(u, 0.0, 0.55))
    s = fmt.format(int(round(v))).replace(',', '.')
    txt_sombra(img, (W // 2, y), s, font(FA, 230), color, 10, 'ma')
    txt_sombra(img, (W // 2, y + 270), rotulo, font(FA, 64), BL, 6, 'ma')
    if fuente: ImageDraw.Draw(img).text((W // 2, y + 360), fuente, font=font(FIR, 30), fill=GR, anchor='ma')
    return img


def calendario(img, u, dia, mes, anio, sem):
    a = ease(seg(u, 0, 0.25)); cx, cy = W // 2, 430
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov); s = 0.8 + 0.2 * a
    w_, h_ = int(420 * s), int(460 * s)
    d.rectangle((cx - w_ // 2, cy - h_ // 2, cx + w_ // 2, cy + h_ // 2), fill=(240, 238, 230, int(255 * a)))
    d.rectangle((cx - w_ // 2, cy - h_ // 2, cx + w_ // 2, cy - h_ // 2 + int(110 * s)), fill=ROJO + (int(255 * a),))
    img.paste(ov, (0, 0), ov); dd = ImageDraw.Draw(img)
    if a > 0.3:
        dd.text((cx, cy - h_ // 2 + int(55 * s)), f'{mes} {anio}', font=font(FA, int(60 * s)), fill=BL, anchor='mm')
        dd.text((cx, cy + int(40 * s)), dia, font=font(FA, int(230 * s)), fill=(20, 20, 20), anchor='mm')
        dd.text((cx, cy + int(185 * s)), sem, font=font(FI, int(36 * s)), fill=(90, 90, 90), anchor='mm')
    return img


def linea_tiempo(img, u, hitos, foco=None, y=470):
    """hitos = [(año, texto)]; se dibujan en secuencia."""
    d = ImageDraw.Draw(img); x0, x1 = 180, W - 180
    L = ease(seg(u, 0, 0.4)); d.rectangle((x0, y - 3, x0 + (x1 - x0) * L, y + 3), fill=GR)
    for j, (an, tx) in enumerate(hitos):
        x = x0 + (x1 - x0) * (j / max(1, len(hitos) - 1)); t = seg(u, 0.15 + 0.5 * j / len(hitos), 0.3 + 0.5 * j / len(hitos))
        if t <= 0: continue
        col = AM if (foco is None or foco == j) else GR
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=col)
        txt_sombra(img, (x, y - 110), an, font(FA, 64), col, 6, 'ma')
        f = font(FI, 28)
        for k, ln in enumerate(tx.split('\n')): d.text((x, y + 40 + k * 36), ln, font=f, fill=BL, anchor='ma')
    return img


def abecedario(img, u):
    letras = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; f = font(FA, 64); d = ImageDraw.Draw(img)
    x0 = (W - 26 * 64) // 2; y = 380
    k = int(seg(u, 0.05, 0.65) * 16)
    for i, c in enumerate(letras):
        col = GR
        if i < k: col = (120, 120, 120)
        if i == 15 and k >= 16: col = AM
        if i == 2 and u > 0.75: col = AM
        d.text((x0 + i * 64 + 32, y), c, font=f, fill=col, anchor='ma')
    if k >= 16: txt_sombra(img, (x0 + 15 * 64 + 32, y + 90), '15', font(FA, 60), AM, 5, 'ma')
    if u > 0.75: txt_sombra(img, (x0 + 2 * 64 + 32, y + 90), '3', font(FA, 60), AM, 5, 'ma')
    if u > 0.85: txt_sombra(img, (W // 2, y + 220), 'P · C · C   =   15 · 3 · 3', font(FA, 90), BL, 8, 'ma')
    return img


def rejilla(img, u, rojas, grises, rot1, rot2, fuente):
    """Rejilla de siluetas (1 = 1.000)."""
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov); tot = rojas + grises
    k = int(tot * ease(seg(u, 0, 0.6)))
    for j in range(k):
        c, r = j % 20, j // 20; x = 330 + c * 64; y = 260 + r * 105
        _silueta(d, x, y, 24, ROJO if j < rojas else (120, 125, 135))
    img.paste(ov, (0, 0), ov)
    txt_sombra(img, (330, 820), rot1, font(FA, 52), (255, 90, 90), 6); txt_sombra(img, (1000, 820), rot2, font(FA, 52), (190, 195, 205), 6)
    ImageDraw.Draw(img).text((W // 2, 140), fuente, font=font(FIR, 30), fill=GR, anchor='ma')
    return img


def barra_division(img, u, total, a_n, a_txt, b_n, b_txt, fuente):
    v = int(total * ease(seg(u, 0, 0.35)))
    txt_sombra(img, (W // 2, 170), f'{v}', font(FA, 200), BL, 10, 'ma')
    txt_sombra(img, (W // 2, 400), 'MUERTOS EN 10 DÍAS', font(FA, 56), BL, 6, 'ma')
    t = ease(seg(u, 0.4, 0.7)); x0, x1, y = 260, W - 260, 540
    d = ImageDraw.Draw(img); xa = x0 + (x1 - x0) * a_n / total
    d.rectangle((x0, y, x0 + (xa - x0) * t, y + 70), fill=AZUL); d.rectangle((xa, y, xa + (x1 - xa) * t, y + 70), fill=(120, 125, 135))
    if t > 0.9:
        txt_sombra(img, (x0, y + 90), f'{a_n} {a_txt}', font(FA, 48), (120, 170, 255), 5)
        txt_sombra(img, (x1, y + 90), f'{b_n} {b_txt}', font(FA, 48), (200, 205, 215), 5, 'ra')
    d.text((W // 2, 760), fuente, font=font(FIR, 28), fill=GR, anchor='ma')
    return img


def balanza(img, u, izq, der, fuente):
    d = ImageDraw.Draw(img); a = ease(seg(u, 0, 0.3))
    d.rectangle((W // 2 - 4, 260, W // 2 + 4, 640), fill=GR); d.line((W // 2 - 420, 330 + 30 * a, W // 2 + 420, 330 - 30 * a), fill=GR, width=8)
    txt_sombra(img, (W // 2 - 420, 400 + 30 * a), izq, font(FA, 70), ROJO, 6, 'ma'); txt_sombra(img, (W // 2 + 420, 400 - 30 * a), der, font(FA, 70), (90, 220, 120), 6, 'ma')
    d.text((W // 2, 720), fuente, font=font(FIR, 30), fill=GR, anchor='ma')
    return img


# ------------------------------------------------------------------ logo y pantalla final
@functools.lru_cache(maxsize=4)
def logo(px):
    im = Image.open(LOGO).convert('RGBA'); r = px / max(im.size); return im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)


def con_logo(img, u, px=420):
    a = ease(seg(u, 0, 0.3)); lg = logo(px)
    if a < 1: lg = lg.resize((max(1, int(lg.width * (0.8 + 0.2 * a))), max(1, int(lg.height * (0.8 + 0.2 * a)))), Image.LANCZOS)
    alpha = lg.split()[3].point(lambda v: int(v * a)); lg.putalpha(alpha)
    img = oscurecer(img, 0.5 * a)
    img.paste(lg, (W // 2 - lg.width // 2, H // 2 - lg.height // 2 - 40), lg)
    return img


def pantalla_final(fondo, u):
    img = oscurecer(fondo, 0.55)
    d = ImageDraw.Draw(img); cx, cy = 960, 230
    for k in range(3):
        r = 170 + k * 26 + 8 * math.sin(u * 6 + k); a0 = (u * 120 * (1 if k % 2 else -1) + k * 40) % 360
        d.arc((cx - r, cy - r, cx + r, cy + r), a0, a0 + 250, fill=AM if k == 0 else (200, 200, 200), width=4)
    lg = logo(300); img.paste(lg, (cx - lg.width // 2, cy - lg.height // 2), lg)
    for x0, t in ((210, 'SIGUIENTE CASO'), (1110, 'SUSCRÍBETE')):
        d.rectangle((x0, 470, x0 + 600, 810), outline=BL, width=4)
        txt_sombra(img, (x0 + 300, 600), t, font(FA, 64), AM if t == 'SUSCRÍBETE' else BL, 6, 'ma')
    return img


def comando(u, n=5, capucha=False, movil=False):
    """Reconstrucción: siluetas de un comando avanzando por un pasillo a contraluz (sin caras, sin insignias)."""
    img = Image.new('RGB', (W, H), (6, 8, 14)); d = ImageDraw.Draw(img)
    vx, vy = W // 2, int(H * 0.42)
    for k in range(9):
        z = (k + (u * 2) % 1) / 9; x0 = int(vx - (W * 0.55) * (1 - z) - 60); x1 = int(vx + (W * 0.55) * (1 - z) + 60)
        y1 = int(vy + (H * 0.62) * (1 - z) + 30); g = int(18 + 30 * (1 - z))
        d.line((x0, y1, x1, y1), fill=(g, g + 4, g + 12), width=2)
    d.polygon([(vx - 60, vy - 40), (vx + 60, vy - 40), (vx + 60, vy + 40), (vx - 60, vy + 40)], fill=(190, 210, 255))
    glow = Image.new('RGB', (W, H), (0, 0, 0)); ImageDraw.Draw(glow).ellipse((vx - 380, vy - 260, vx + 380, vy + 260), fill=(70, 100, 170))
    img = Image.fromarray(np.clip(np.asarray(img).astype(np.int16) + np.asarray(glow.filter(ImageFilter.GaussianBlur(120))).astype(np.int16) // 2, 0, 255).astype(np.uint8))
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(ov)
    for j in sorted(range(n), key=lambda j: (j / n + u * 0.35) % 1.0):
        z = 0.25 + 0.75 * ((j / n + u * 0.35) % 1.0); s = 30 + 260 * z
        x = vx + (j - n / 2) * 120 * z + math.sin(j * 1.7) * 40 * z; y = vy + 40 + 330 * z
        _silueta(dd, x, y, s, (4, 5, 8), 255)
        if capucha: dd.ellipse((x - s * 0.36, y - s * 1.42, x + s * 0.36, y - s * 0.95), fill=(4, 5, 8, 255))
    img.paste(ov, (0, 0), ov)
    rb = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(rb)
    a = int(60 + 50 * (0.5 + 0.5 * math.sin(u * 20)))
    dr.rectangle((0, 0, W // 2, H), fill=(40, 70, 255, a // 3)); dr.rectangle((W // 2, 0, W, H), fill=(255, 30, 30, a // 3))
    img.paste(rb, (0, 0), rb)
    if movil:
        f = Image.new('RGBA', (W, H), (0, 0, 0, 0)); df = ImageDraw.Draw(f); df.rectangle((120, 90, W - 120, H - 90), outline=(240, 240, 240, 200), width=4)
        df.text((150, 110), '● REC', font=font(FI, 40), fill=(255, 60, 60, 230)); img.paste(f, (0, 0), f)
    return img
