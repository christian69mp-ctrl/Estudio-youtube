"""Miniatura A (gráfico limpio, patrón ganador del tablero REFERENCIAS_TANDA2): mapa de Mercator liso, la línea más corta real
Madrid→Tokio (amarilla, curva) frente a la «recta» del mapa (roja discontinua), chinchetas y «¿RECTO?» enorme en Fredoka.
Las rutas son las de calculos.py (geodésica WGS84 y loxodrómica). Uso: python3 miniatura_A.py land110.geojson salida.jpg"""
import sys, json, math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pyproj import Geod
W, H = 1280, 720; S = 3                     # superresolución ×3
FUENTE = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/fuentes/Fredoka-Bold.ttf'
LON0, LON1, LAT0, LAT1 = -38, 162, 9, 78     # encuadre: de Madrid a Tokio, con el norte de Rusia
def y_m(lat): return math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))
YA, YB = y_m(LAT1), y_m(LAT0)
def px(lat, lon): return ((lon - LON0) / (LON1 - LON0) * W * S, (YA - y_m(lat)) / (YA - YB) * H * S)
im = Image.new('RGB', (W * S, H * S), (36, 120, 214)); d = ImageDraw.Draw(im)
for f in json.load(open(sys.argv[1]))['features']:
    polys = f['geometry']['coordinates'] if f['geometry']['type'] == 'MultiPolygon' else [f['geometry']['coordinates']]
    for p in polys:
        d.polygon([px(max(min(y, 84), -84), x) for x, y in p[0]], fill=(236, 230, 214), outline=(205, 196, 176))
g = Geod(ellps='WGS84'); MAD = (40.4934, -3.5722); NRT = (35.7686, 140.3887)
gc = [MAD] + [(la, lo) for lo, la in g.npts(MAD[1], MAD[0], NRT[1], NRT[0], 300)] + [NRT]
def lox(n=300):
    o = []
    for k in range(n + 1):
        t = k / n; yy = y_m(MAD[0]) + (y_m(NRT[0]) - y_m(MAD[0])) * t; o.append((math.degrees(2 * math.atan(math.exp(yy)) - math.pi / 2), MAD[1] + (NRT[1] - MAD[1]) * t))
    return o
# recta del mapa: roja discontinua
L = [px(*q) for q in lox()]
for k in range(0, len(L) - 1, 8): d.line(L[k:k + 5], fill=(230, 40, 40), width=18 * S // 2)
# círculo polar ártico (v7, panel v6): fina, discontinua y blanca, para que se vea que la curva lo cruza (C16: lo cruza dos veces)
POLAR = os.environ.get('POLAR') == '1'; LAT_POLAR = 66.5634
if POLAR:
    yp = px(LAT_POLAR, 0)[1]; paso = 34 * S
    for x_ in range(0, W * S, paso): d.line([(x_, yp), (x_ + paso * 0.55, yp)], fill=(255, 255, 255), width=5 * S // 2 + 2)
# línea más corta: amarilla gruesa con borde oscuro
P = [px(*q) for q in gc]
d.line(P, fill=(20, 20, 20), width=26 * S // 2 + 10, joint='curve'); d.line(P, fill=(255, 212, 0), width=26 * S // 2, joint='curve')
def chincheta(x, y, col):
    r = 44 * S // 2; d.ellipse((x - r, y - 2.2 * r, x + r, y - 0.2 * r), fill=col, outline=(20, 20, 20), width=6)
    d.polygon([(x - r * 0.6, y - 0.9 * r), (x + r * 0.6, y - 0.9 * r), (x, y)], fill=col, outline=(20, 20, 20)); d.ellipse((x - r * 0.4, y - 1.6 * r, x + r * 0.4, y - 0.8 * r), fill=(255, 255, 255))
k0 = max(range(len(P)), key=lambda k: -P[k][1]); (x0, y0), (x1, y1) = P[k0 - 3], P[k0 + 3]; ang = math.atan2(y1 - y0, x1 - x0); cx, cy = P[k0]
AV = [(1.0, 0), (0.55, 0.08), (0.1, 0.62), (-0.05, 0.62), (0.15, 0.1), (-0.55, 0.1), (-0.72, 0.32), (-0.82, 0.32), (-0.72, 0), (-0.82, -0.32), (-0.72, -0.32), (-0.55, -0.1), (0.15, -0.1), (-0.05, -0.62), (0.1, -0.62), (0.55, -0.08)]
esc = 120 * S // 2
pts = [(cx + esc * (x * math.cos(ang) - y * math.sin(ang)), cy + esc * (x * math.sin(ang) + y * math.cos(ang))) for x, y in AV]
d.polygon([(x + 6, y + 6) for x, y in pts], fill=(20, 20, 20)); d.polygon(pts, fill=(255, 255, 255), outline=(20, 20, 20), width=5)
for q in (MAD, NRT): chincheta(*px(*q), (230, 40, 40))
im = im.resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(im)
def texto(s, xy, tam, col, ancla='la'):
    f = ImageFont.truetype(FUENTE, tam); d.text(xy, s, font=f, fill=col, anchor=ancla, stroke_width=max(6, tam // 11), stroke_fill=(10, 10, 10))
import os
TXT = os.environ.get('TEXTO', '¿RECTO?')   # variante A/B del texto (Operaciones 28/12: «+1.801 KM» frente a «¿RECTO?»)
if os.environ.get('SIN_TEXTO') != '1': texto(TXT, (W * 0.5, H * 0.95), 186 if len(TXT) <= 8 else 160, (255, 212, 0) if TXT.startswith('¿') else (235, 45, 45), 'ms')   # la cifra, en rojo como la recta a la que se refiere   # SIN_TEXTO=1: primer fotograma del vídeo (D-078)
texto('MADRID', (px(*MAD)[0] / S, px(*MAD)[1] / S + 10), 44, (255, 255, 255), 'ma')
texto('TOKIO', (px(*NRT)[0] / S, px(*NRT)[1] / S + 10), 44, (255, 255, 255), 'ma')
if POLAR: texto('CÍRCULO POLAR', (W - 24, px(LAT_POLAR, 0)[1] / S - 12), 30, (255, 255, 255), 'rs')
im.save(sys.argv[2], quality=92); print('ok', sys.argv[2])
