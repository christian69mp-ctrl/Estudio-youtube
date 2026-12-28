"""Pieza PROYECCIONES (capítulo 7): el mismo mundo y la misma ruta Madrid→Tokio en 3 proyecciones reales (pyproj/PROJ).
  1. Mercator (EPSG:3857): la ruta más corta sale curvada; Groenlandia, enorme.
  2. Gall-Peters (cilíndrica equivalente, +proj=cea +lat_ts=45): tamaños reales; formas estiradas «como chicle».
  3. Gnomónica centrada sobre la ruta: la ruta más corta sale RECTA; no cabe ni medio mundo y deforma muchísimo.
Misma paleta que la miniatura A (curva amarilla = más corta; roja discontinua = rumbo fijo). Salida: 3 PNG 1920×1080.
Uso: python3 pieza_proyecciones.py land110.geojson CARPETA_SALIDA"""
import sys, json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from pyproj import Transformer, Geod

W, H, S = 1920, 1080, 2
FB = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/fuentes/Fredoka-Bold.ttf'
MAR, TIERRA, BORDE = (36, 120, 214), (236, 230, 214), (205, 196, 176)
AMA, ROJO, NEG = (255, 212, 0), (230, 40, 40), (15, 15, 15)
MAD, NRT = (-3.5722, 40.4934), (140.3887, 35.7686)            # lon, lat (aeropuertos, como calculos.py)
g = Geod(ellps='WGS84')
GC = [MAD] + g.npts(*MAD, *NRT, 400) + [NRT]
def lox(n=400):
    y = lambda la: math.log(math.tan(math.pi / 4 + math.radians(la) / 2)); o = []
    for k in range(n + 1):
        t = k / n; yy = y(MAD[1]) + (y(NRT[1]) - y(MAD[1])) * t
        o.append((MAD[0] + (NRT[0] - MAD[0]) * t, math.degrees(2 * math.atan(math.exp(yy)) - math.pi / 2)))
    return o
LOX = lox()
land = json.load(open(sys.argv[1]))['features']
def anillos():
    for f in land:
        gg = f['geometry']; ps = gg['coordinates'] if gg['type'] == 'MultiPolygon' else [gg['coordinates']]
        for p in ps: yield np.array(p[0])

PROY = [
    ('mercator', 'EPSG:3857', 'MERCATOR', 'Rumbos rectos\ntamaños inflados', (-58, 84), None),
    ('peters', '+proj=cea +lat_ts=45 +lon_0=10 +datum=WGS84', 'TAMAÑOS REALES', 'Gall-Peters\nformas estiradas', (-58, 84), None),
    ('gnomonica', '+proj=gnom +lat_0=62 +lon_0=60 +datum=WGS84', 'GNOMÓNICA', 'Rutas más cortas rectas · menos de medio mundo', (-90, 90), (62, 60)),
]

def F(t): return ImageFont.truetype(FB, t * S)
def txt(d, s, xy, tam, col, anc='la'): d.text(xy, s, font=F(tam), fill=col, anchor=anc, stroke_width=max(4, tam // 10) * S, stroke_fill=NEG)

def discontinua(d, pts, guion, hueco, col, ancho):
    """Línea discontinua por longitud de arco en píxeles (no por número de puntos), igual en cualquier proyección."""
    pts = np.array(pts); seg = np.hypot(*np.diff(pts, axis=0).T); acum = np.concatenate([[0], np.cumsum(seg)])
    paso = guion + hueco; s0 = 0.0
    while s0 < acum[-1]:
        s1 = min(s0 + guion, acum[-1]); idx = (acum > s0) & (acum < s1)
        a = (np.interp(s0, acum, pts[:, 0]), np.interp(s0, acum, pts[:, 1])); b = (np.interp(s1, acum, pts[:, 0]), np.interp(s1, acum, pts[:, 1]))
        d.line([a] + [tuple(q) for q in pts[idx]] + [b], fill=col, width=ancho)
        s0 += paso

def visible(lon, lat, centro):                                  # gnomónica: solo el hemisferio de delante (y con margen)
    if centro is None: return np.ones_like(lon, bool)
    la0, lo0 = map(math.radians, centro); la, lo = np.radians(lat), np.radians(lon)
    c = math.sin(la0) * np.sin(la) + math.cos(la0) * np.cos(la) * np.cos(lo - lo0)
    return c > 0.25                                             # cos(c) > 0,25 → hasta ~75° del centro

MASK_IM = Image.new('1', (3600, 1800)); dm = ImageDraw.Draw(MASK_IM)
for a in anillos():
    if np.ptp(a[:, 0]) > 300: continue
    dm.polygon([((x + 180) * 10, (90 - y) * 10) for x, y in a], fill=1)
MASCARA = np.array(MASK_IM)
os.makedirs(sys.argv[2], exist_ok=True)
for nombre, crs, titulo, sub, (la_min, la_max), centro in PROY:
    T = Transformer.from_crs('EPSG:4326', crs, always_xy=True)
    # encuadre: todo lo visible, con margen
    xs, ys = [], []
    for lo in np.arange(-180, 181, 5):
        for la in np.arange(la_min, la_max + 1, 5):
            if visible(np.array([lo]), np.array([la]), centro)[0]:
                x, y = T.transform(lo, la)
                if np.isfinite(x) and np.isfinite(y): xs.append(x); ys.append(y)
    xs, ys = np.array(xs), np.array(ys)
    if centro is not None:                                      # gnomónica: encuadre fijo alrededor de la ruta
        pts = GC + [q for q in LOX if visible(np.array([q[0]]), np.array([q[1]]), centro)[0]]
        rx, ry = T.transform(*zip(*pts)); xs, ys = np.array(rx), np.array(ry)
        cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2 + (ys.max() - ys.min()) * 0.12; span = (xs.max() - xs.min()) * 1.3
        x0, x1, y0, y1 = cx - span / 2, cx + span / 2, cy - span / 2 * H / W, cy + span / 2 * H / W
    else:
        # a sangre: el ancho es la vuelta entera al mundo; arriba, 84,5°N; abajo se recorta lo que no quepa (Antártico)
        x0, x1 = xs.min(), xs.max(); y1 = T.transform(0, la_max)[1]; y0 = y1 - (x1 - x0) * H / W
    def P(lo, la):
        x, y = T.transform(lo, la); return (np.asarray(x) - x0) / (x1 - x0) * W * S, (y1 - np.asarray(y)) / (y1 - y0) * H * S
    im = Image.new('RGB', (W * S, H * S), MAR); d = ImageDraw.Draw(im)
    # contorno del mundo (fondo de mar solo dentro del mapa) para cilíndricas
    # cilíndricas a sangre: todo el plano es mar (antes había un fondo oscuro fuera del mapa)
    # retícula cada 15°
    for lo in range(-180, 181, 15):
        la = np.linspace(la_min, la_max, 200); lov = np.full_like(la, lo); m = visible(lov, la, centro)
        if m.sum() > 1: x, y = P(lov[m], la[m]); d.line(list(zip(x, y)), fill=(90, 160, 230), width=2 * S)
    for la_ in [v for v in range(-75, 76, 15) if la_min <= v <= la_max]:
        lo = np.linspace(-180, 180, 400); lav = np.full_like(lo, la_); m = visible(lo, lav, centro)
        if m.sum() > 1:
            x, y = P(lo[m], lav[m]); pts = list(zip(x, y))
            seg = [pts[0]]
            for a, b in zip(pts, pts[1:]):
                if abs(b[0] - a[0]) > W * S / 3: d.line(seg, fill=(90, 160, 230), width=2 * S); seg = []
                seg.append(b)
            if len(seg) > 1: d.line(seg, fill=(90, 160, 230), width=2 * S)
    # tierra
    if centro is not None:
        gx, gy = np.meshgrid(np.linspace(x0, x1, W * S // 2), np.linspace(y1, y0, H * S // 2))
        lo, la = Transformer.from_crs(crs, 'EPSG:4326', always_xy=True).transform(gx, gy)
        ok = np.isfinite(lo) & np.isfinite(la) & visible(np.nan_to_num(lo), np.nan_to_num(la), centro)
        ix = np.clip(((np.nan_to_num(lo) + 180) * 10).astype(int), 0, 3599); iy = np.clip(((90 - np.nan_to_num(la)) * 10).astype(int), 0, 1799)
        t = MASCARA[iy, ix] & ok
        capa = np.zeros((H * S // 2, W * S // 2, 3), np.uint8); capa[:] = MAR; capa[t] = TIERRA; capa[~ok] = (20, 70, 140)
        im.paste(Image.fromarray(capa).resize((W * S, H * S), Image.BILINEAR)); d = ImageDraw.Draw(im)
        # la retícula se vuelve a dibujar encima, más abajo no: se dibujó antes; la redibujamos
        for lo_ in range(-180, 181, 15):
            la_v = np.linspace(-90, 90, 300); lov = np.full_like(la_v, lo_); m = visible(lov, la_v, centro)
            if m.sum() > 1: x, y = P(lov[m], la_v[m]); d.line(list(zip(x, y)), fill=(90, 160, 230), width=2 * S)
        for la_ in range(-75, 90, 15):
            lo_v = np.linspace(-180, 180, 600); lav = np.full_like(lo_v, la_); m = visible(lo_v, lav, centro)
            if m.sum() > 1: x, y = P(lo_v[m], lav[m]); d.line(list(zip(x, y)), fill=(90, 160, 230), width=2 * S)
    for a in ([] if centro is not None else anillos()):
        lo, la = a[:, 0], np.clip(a[:, 1], la_min, la_max)
        m = visible(lo, la, centro)
        x, y = P(lo, la)
        if not (np.isfinite(x).all() and np.isfinite(y).all()): continue
        d.polygon(list(zip(x, y)), fill=TIERRA, outline=BORDE)
    # rumbo fijo (rojo discontinuo) y ruta más corta (amarilla)
    L = [P(lo, la) for lo, la in LOX if visible(np.array([lo]), np.array([la]), centro)[0]]
    L = [(float(a), float(b)) for a, b in L]
    discontinua(d, L, 30 * S, 20 * S, ROJO, 8 * S)          # mismo trazo en las 3 piezas: guiones de 30 px y huecos de 20 px
    G = [(float(a), float(b)) for a, b in (P(lo, la) for lo, la in GC)]
    d.line(G, fill=NEG, width=16 * S, joint='curve'); d.line(G, fill=AMA, width=11 * S, joint='curve')
    for q in (MAD, NRT):
        x, y = P(*q); r = 13 * S; d.ellipse((x - r, y - r, x + r, y + r), fill=ROJO, outline=NEG, width=4 * S)
    etq = [(n, *[float(v) / S for v in P(*q)]) for q, n in ((MAD, 'MADRID'), (NRT, 'TOKIO'))]
    im = im.resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(im); S_ = S; S = 1
    if centro is None:                                          # abajo a la izquierda: Pacífico sur, sin tierra (todo a la izquierda de ~105°O)
        txt(d, titulo, (50, H - 230), 72, AMA)
        for k_, linea in enumerate(sub.split('\n')): txt(d, linea, (52, H - 140 + 46 * k_), 38, (255, 255, 255))
    else: txt(d, titulo, (60, 40), 84, AMA); txt(d, sub, (62, 140), 42, (255, 255, 255))
    for n, x, y in etq: txt(d, n, (x, y + 22), 38, (255, 255, 255), 'ma')
    S = S_
    out = os.path.join(sys.argv[2], f'proyeccion_{nombre}.png'); im.save(out); print('ok', out)
