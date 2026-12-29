"""Maquetas de miniatura · Jager Explica · aviones (laboratorio de paquetes, 29/12/2026).
Gráfico plano limpio (patrón ganador del tablero, excepción a D-072 registrada para Explica): mar azul, tierra crema,
la línea más corta real (geodésica WGS 84, pyproj) en amarillo y la «recta» del mapa (loxodrómica) roja discontinua.
Tipografía del canal: Fredoka Bold (CANALES/jager-explica/MARCA/fuentes). Sin avión dibujado sobre la ruta
(riesgo de veracidad señalado en TITULOS_Y_MINIATURAS.md: desde 2022 los vuelos reales evitan Rusia).
Datos: land50.geojson de Natural Earth (dominio público), ya en el repositorio.
Uso: python3 maquetas_explica.py carpeta_salida"""
import sys, os, json, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from pyproj import Geod

FUENTE = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/fuentes/Fredoka-Bold.ttf'
LAND = '/home/user/Estudio-youtube/CANALES/archivos-sagrados/MOTOR2/land50.geojson'
F = lambda s: ImageFont.truetype(FUENTE, s)
MAR = (36, 120, 214); TIERRA = (236, 230, 214); BORDE = (205, 196, 176)
AMA = (255, 212, 0); ROJO = (232, 42, 42); NEGRO = (14, 14, 14); BLANCO = (255, 255, 255); VERDE = (40, 190, 90)
W, H, S = 1280, 720, 3
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
POL = []
for f in json.load(open(LAND))['features']:
    g = f['geometry']; ps = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    POL += [p[0] for p in ps]
g = Geod(ellps='WGS84'); MAD = (40.4934, -3.5722); NRT = (35.7686, 140.3887)
GC = [MAD] + [(la, lo) for lo, la in g.npts(MAD[1], MAD[0], NRT[1], NRT[0], 400)] + [NRT]


def ym(lat): return math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))


def LOX(n=400):
    o = []
    for k in range(n + 1):
        t = k / n; yy = ym(MAD[0]) + (ym(NRT[0]) - ym(MAD[0])) * t
        o.append((math.degrees(2 * math.atan(math.exp(yy)) - math.pi / 2), MAD[1] + (NRT[1] - MAD[1]) * t))
    return o


def mercator(w, h, lon0, lon1, lat0, lat1):
    """Devuelve (imagen RGB a superresolución, función de proyección lat,lon → píxel)."""
    YA, YB = ym(lat1), ym(lat0)
    def px(la, lo): return ((lo - lon0) / (lon1 - lon0) * w * S, (YA - ym(max(min(la, 84), -84))) / (YA - YB) * h * S)
    im = Image.new('RGB', (w * S, h * S), MAR); d = ImageDraw.Draw(im)
    for p in POL:
        if max(x for x, y in p) < lon0 - 5 or min(x for x, y in p) > lon1 + 5: continue
        d.polygon([px(y, x) for x, y in p], fill=TIERRA, outline=BORDE)
    return im, px


def linea_amarilla(d, P, w=26):
    d.line(P, fill=NEGRO, width=w * S // 2 + 12, joint='curve'); d.line(P, fill=AMA, width=w * S // 2, joint='curve')


def linea_roja(d, P, w=18, paso=8):
    for k in range(0, len(P) - 1, paso): d.line(P[k:k + 5], fill=ROJO, width=w * S // 2)


def chincheta(d, x, y, col=ROJO, r=22):
    r = r * S; d.ellipse((x - r, y - 2.2 * r, x + r, y - 0.2 * r), fill=col, outline=NEGRO, width=2 * S)
    d.polygon([(x - r * 0.6, y - 0.9 * r), (x + r * 0.6, y - 0.9 * r), (x, y)], fill=col, outline=NEGRO); d.ellipse((x - r * 0.4, y - 1.6 * r, x + r * 0.4, y - 0.8 * r), fill=BLANCO)


def texto(d, s, xy, tam, col, ancla='la', borde=None):
    f = F(tam); d.text(xy, s, font=f, fill=col, anchor=ancla, stroke_width=borde or max(5, tam // 11), stroke_fill=NEGRO)


def pastilla(d, s, xy, tam, fondo, col=NEGRO, ancla='mm'):
    f = F(tam); x0, y0, x1, y1 = d.textbbox(xy, s, font=f, anchor=ancla); p = tam // 4
    d.rounded_rectangle((x0 - 2 * p, y0 - p, x1 + 2 * p, y1 + p), radius=p * 2, fill=fondo, outline=NEGRO, width=max(3, tam // 18))
    d.text(xy, s, font=f, fill=col, anchor=ancla)


def globo(dia, lat0, lon0, rotar_ruta=True):
    """Globo ortográfico centrado en (lat0, lon0), por muestreo inverso de una máscara de tierra equirrectangular."""
    mw, mh = 4096, 2048; m = Image.new('L', (mw, mh), 0); dm = ImageDraw.Draw(m)
    for p in POL: dm.polygon([((x + 180) / 360 * mw, (90 - y) / 180 * mh) for x, y in p], fill=255)
    M = np.asarray(m)
    n = dia * S; yy, xx = np.mgrid[0:n, 0:n]; x = (xx - n / 2) / (n / 2); y = -(yy - n / 2) / (n / 2); rho = np.sqrt(x ** 2 + y ** 2)
    dentro = rho <= 1; c = np.arcsin(np.clip(rho, 0, 1)); f0, l0 = math.radians(lat0), math.radians(lon0)
    with np.errstate(invalid='ignore', divide='ignore'):
        lat = np.arcsin(np.cos(c) * math.sin(f0) + np.where(rho > 0, y * np.sin(c) * math.cos(f0) / np.where(rho > 0, rho, 1), 0))
        lon = l0 + np.arctan2(x * np.sin(c), rho * np.cos(c) * math.cos(f0) - y * np.sin(c) * math.sin(f0))
    lo = (np.degrees(lon) + 180) % 360; la = np.degrees(lat)
    tierra = M[np.clip(((90 - la) / 180 * mh).astype(int), 0, mh - 1), np.clip((lo / 360 * mw).astype(int), 0, mw - 1)] > 127
    sombra = np.clip(0.80 + 0.20 * (1 - rho), 0, 1)[..., None]
    rgb = np.where(tierra[..., None], np.array(TIERRA), np.array(MAR)) * sombra
    a = np.dstack([rgb, np.where(dentro, 255, 0)]).astype(np.uint8)
    im = Image.fromarray(a, 'RGBA')
    def px(la_, lo_):
        f, l = math.radians(la_), math.radians(lo_)
        cosc = math.sin(f0) * math.sin(f) + math.cos(f0) * math.cos(f) * math.cos(l - l0)
        X = math.cos(f) * math.sin(l - l0); Y = math.cos(f0) * math.sin(f) - math.sin(f0) * math.cos(f) * math.cos(l - l0)
        return (n / 2 + X * n / 2, n / 2 - Y * n / 2, cosc > 0)
    return im, px


def guardar(im, nombre):
    im = im.resize((W, H), Image.LANCZOS); p = os.path.join(OUT, nombre); im.save(p, quality=93); print('ok', p); return p


# ---------- EX-1 · «¿A o B?» (pregunta al espectador) ----------
def ex1():
    im, px = mercator(W, H, -30, 165, -14, 78); d = ImageDraw.Draw(im)
    L = [px(*q) for q in LOX()]; P = [px(*q) for q in GC]
    linea_roja(d, L); linea_amarilla(d, P)
    for q in (MAD, NRT): chincheta(d, *px(*q))
    # etiquetas A (roja, recta) y B (amarilla, curva)
    xa, ya = L[int(len(L) * 0.42)]; xb, yb = P[len(P) // 2]
    for (x, y, t, col) in ((xa, ya + 2 * S, 'A', ROJO), (xb, yb - 2 * S, 'B', AMA)):
        r = 46 * S; d.ellipse((x - r, y - r, x + r, y + r), fill=col, outline=NEGRO, width=6 * S)
        d.text((x, y + 2 * S), t, font=F(70 * S), fill=BLANCO if col == ROJO else NEGRO, anchor='mm')
    texto(d, '¿CUÁL ES MÁS CORTA?', (W * S * 0.5, H * S * 0.735), 62 * S, BLANCO, 'ms', 7 * S)
    texto(d, '¿A o B?', (W * S * 0.5, H * S * 0.975), 175 * S, AMA, 'ms', 16 * S)
    texto(d, 'MADRID', (px(*MAD)[0], px(*MAD)[1] + 10 * S), 40 * S, BLANCO, 'ma')
    texto(d, 'TOKIO', (px(*NRT)[0], px(*NRT)[1] + 10 * S), 40 * S, BLANCO, 'ma')
    return guardar(im, 'EX1_A_o_B.jpg')


# ---------- EX-2 · «MAPA | GLOBO» (antes/después: la misma ruta, curva en el mapa y recta en la esfera) ----------
def ex2():
    im = Image.new('RGB', (W * S, H * S), (246, 241, 228))
    izq, px = mercator(W // 2, H, -20, 155, 14, 80); d = ImageDraw.Draw(izq)
    linea_roja(d, [px(*q) for q in LOX()], 14, 9); linea_amarilla(d, [px(*q) for q in GC], 20)
    for q in (MAD, NRT): chincheta(d, *px(*q), r=18)
    im.paste(izq, (0, 0))
    # globo centrado en el punto medio de la geodésica → la geodésica sale recta (círculo máximo visto de frente)
    mid = GC[len(GC) // 2]; dia = 600
    gl, gp = globo(dia, mid[0], mid[1]); dg = ImageDraw.Draw(gl)
    def tramo(Q):
        return [(x, y) for x, y, v in (gp(*q) for q in Q) if v]
    Lg = tramo(LOX()); Pg = tramo(GC)
    for k in range(0, len(Lg) - 1, 9): dg.line(Lg[k:k + 5], fill=ROJO, width=14 * S // 2)
    linea_amarilla(dg, Pg, 20)
    for q in (MAD, NRT): x, y, _ = gp(*q); chincheta(dg, x, y, r=18)
    gx, gy = W * S * 3 // 4 - dia * S // 2, (H * S - dia * S) // 2 + 20 * S
    halo = Image.new('RGBA', gl.size, (0, 0, 0, 0)); ImageDraw.Draw(halo).ellipse((0, 0, gl.size[0] - 1, gl.size[1] - 1), outline=NEGRO + (255,), width=6 * S)
    im.paste(gl, (gx, gy), gl); im.paste(halo, (gx, gy), halo)
    d = ImageDraw.Draw(im)
    d.line([(W * S // 2, 0), (W * S // 2, H * S)], fill=NEGRO, width=8 * S)
    pastilla(d, 'MAPA', (W * S * 0.25, 70 * S), 64 * S, BLANCO)
    pastilla(d, 'GLOBO', (W * S * 0.75, 70 * S), 64 * S, AMA)
    # marcas: curva ✗ en el mapa, recta ✓ en el globo
    texto(d, 'CURVA', (W * S * 0.25, H * S * 0.95), 110 * S, BLANCO, 'ms', 11 * S)
    texto(d, 'RECTA', (W * S * 0.75, H * S * 0.95), 110 * S, AMA, 'ms', 11 * S)
    return guardar(im, 'EX2_MAPA_GLOBO.jpg')


# ---------- EX-3 · «¿POR AQUÍ?» (dato absurdo y cierto: la línea más corta Madrid-Tokio pasa a ~5 km de Estocolmo) ----------
def ex3():
    im, px = mercator(W, H, -16, 162, 8, 77); d = ImageDraw.Draw(im)
    L = [px(*q) for q in LOX()]; P = [px(*q) for q in GC]
    linea_roja(d, L, 14, 9); linea_amarilla(d, P, 24)
    for q in (MAD, NRT): chincheta(d, *px(*q))
    sx, sy = px(59.3293, 18.0686)
    r = 92 * S; pts = [(sx + r * 1.15 * math.cos(a) * (1 + 0.05 * math.sin(3 * a)), sy + r * 0.9 * math.sin(a)) for a in np.linspace(-0.5, 2 * math.pi + 0.3, 80)]
    d.line(pts, fill=NEGRO, width=22 * S, joint='curve'); d.line(pts, fill=ROJO, width=14 * S, joint='curve')
    texto(d, 'ESTOCOLMO', (sx, sy + r + 8 * S), 36 * S, BLANCO, 'ma')
    texto(d, 'MADRID', (px(*MAD)[0], px(*MAD)[1] + 10 * S), 40 * S, BLANCO, 'ma')
    texto(d, 'TOKIO', (px(*NRT)[0], px(*NRT)[1] + 10 * S), 40 * S, BLANCO, 'ma')
    texto(d, '¿POR AQUÍ?', (W * S * 0.50, H * S * 0.96), 165 * S, AMA, 'ms', 16 * S)
    return guardar(im, 'EX3_POR_AQUI_Estocolmo.jpg')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    ex1(); ex2(); ex3()
