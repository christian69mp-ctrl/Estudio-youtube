"""Insertos con fotos REALES de la NASA (material real, D-055 / ≥45 %): para cada foto, una capa RGBA 1920×1080 con
  - etiqueta arriba a la izquierda: QUÉ se ve y DÓNDE, según la descripción oficial de la NASA (nasa.json), y «Foto real · NASA · misión, año»;
  - minimapa abajo a la derecha: la ruta más corta Madrid→Tokio (amarilla) y un punto blanco donde se hizo la foto
    (el punto marca la FOTO, no dice que la ruta pase por ahí).
La foto va debajo, a sangre, y el motor le aplica el Ken Burns; la capa no se mueve. También escribe una vista previa JPG.
Uso: python3 insertos_nasa.py land110.geojson CARPETA_MATERIAL_NASA CARPETA_SALIDA"""
import sys, os, json, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from pyproj import Geod

W, H = 1920, 1080
FB = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/fuentes/Fredoka-Bold.ttf'
AMA, NEG, BL = (255, 212, 0), (15, 15, 15), (255, 255, 255)
MAD, NRT = (-3.5722, 40.4934), (140.3887, 35.7686)
GC = [MAD] + Geod(ellps='WGS84').npts(*MAD, *NRT, 200) + [NRT]
# (archivo, qué se ve, crédito, (lat, lon) del lugar de la foto o None) — textos sacados de la descripción oficial de cada foto
FOTOS = [
    ('peninsula', 'La península ibérica', 'ISS · 2026', (40.0, -4.0)),
    ('europa_noche', 'Noroeste de Europa, de noche', 'ISS · 2011', (50.5, 3.0)),
    ('escandinavia_iss', 'Bélgica y Países Bajos, de noche', 'ISS · 2012', (51.5, 4.5)),
    ('escandinavia_aurora', 'Aurora boreal sobre Noruega y Suecia', 'Transbordador Discovery · 2006', (60.0, 14.0)),
    ('escandinavia_modis', 'Escandinavia de día: Suecia y el mar Báltico', 'Satélite Terra · 2002', (59.33, 18.07)),
    ('mar_blanco_arcangel', 'Arcángel, junto al mar Blanco (Rusia)', 'Satélite Terra · 2011', (64.54, 40.54)),
    ('siberia', 'Barnaúl, en Siberia (Rusia), en invierno', 'ISS · 2026', (53.35, 83.77)),
    ('tokio', 'Tokio, de noche', 'ISS · 2025', (35.68, 139.77)),
    ('tokio_2', 'Tokio y su bahía, de noche', 'ISS · 2025', (35.68, 139.77)),
    ('groenlandia_sur', 'Sur de Groenlandia', 'Transbordador · 1992', (62.0, -46.0)),
    ('nueva_zelanda', 'Lago Tekapo, Nueva Zelanda', 'ISS · 2024', (-44.0, 170.48)),
    ('africa_apollo17', 'La Tierra desde el Apolo 17, con África entera', 'Apolo 17 · 1972', None),
]
land = json.load(open(sys.argv[1]))['features']; src, out = sys.argv[2], sys.argv[3]; os.makedirs(out, exist_ok=True)
def F(t): return ImageFont.truetype(FB, t)

# minimapa (Mercator, mundo de 60°S a 80°N), una sola vez
MW, MH, S = 460, 300, 3
def y_m(la): return math.log(math.tan(math.pi / 4 + math.radians(max(min(la, 85), -85)) / 2))
YA, YB = y_m(80), y_m(-60)
def mp(lat, lon): return ((lon + 180) / 360 * MW * S, (YA - y_m(lat)) / (YA - YB) * MH * S)
mini = Image.new('RGBA', (MW * S, MH * S), (36, 120, 214, 255)); dm = ImageDraw.Draw(mini)
for f in land:
    g = f['geometry']; ps = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    for p in ps:
        a = np.array(p[0])
        if np.ptp(a[:, 0]) > 300: continue
        dm.polygon([mp(y, x) for x, y in a], fill=(236, 230, 214, 255))
R = [mp(la, lo) for lo, la in GC]; dm.line(R, fill=NEG, width=9 * S // 2); dm.line(R, fill=AMA, width=5 * S // 2)

for nombre, que, cred, pos in FOTOS:
    capa = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    # etiqueta
    f1, f2 = F(54), F(32); w = max(d.textlength(que, font=f1), d.textlength('Foto real · NASA · ' + cred, font=f2))
    d.rounded_rectangle((40, 40, 40 + w + 56, 40 + 140), 22, fill=(15, 15, 20, 205))
    d.text((68, 56), que, font=f1, fill=BL); d.text((68, 128), 'Foto real · NASA · ' + cred, font=f2, fill=AMA)
    # minimapa con marco y punto de la foto
    m = mini.copy(); dd = ImageDraw.Draw(m)
    if pos:
        x, y = mp(*pos); r = 9 * S; dd.ellipse((x - r - 4, y - r - 4, x + r + 4, y + r + 4), fill=NEG); dd.ellipse((x - r, y - r, x + r, y + r), fill=BL)
    m = m.resize((MW, MH), Image.LANCZOS); marco = Image.new('RGBA', (MW + 12, MH + 12), (15, 15, 15, 255)); marco.paste(m, (6, 6))
    mx, my = W - MW - 52, H - MH - 52; capa.alpha_composite(marco, (mx, my))
    if pos:                                                            # Fredoka no tiene «●»: el punto se dibuja
        d.ellipse((mx + 15, my + 17, mx + 31, my + 33), fill=BL, outline=NEG, width=2); d.text((mx + 40, my + 10), 'dónde es la foto', font=F(24), fill=BL, stroke_width=3, stroke_fill=NEG)
    capa.save(os.path.join(out, f'inserto_{nombre}.png'))
    # vista previa con la foto a sangre
    foto = ImageOps.fit(Image.open(os.path.join(src, nombre + '.jpg')).convert('RGB'), (W, H), Image.LANCZOS)
    prev = foto.convert('RGBA'); prev.alpha_composite(capa); prev.convert('RGB').resize((960, 540)).save(os.path.join(out, f'_previa_{nombre}.jpg'), quality=85)
    print('ok', nombre)
