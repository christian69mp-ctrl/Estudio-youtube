"""Pieza PROYECCIÓN WEB (bloque 4, «lo llevas en el bolsillo»). Condición de Operaciones: sin logos ni capturas de apps.
Cuadrícula propia de EPSG:3857: el mundo entero en un cuadrado de teselas (zoom 2 = 4×4 teselas), cortado a ±85,06°
(E1, epsg.io). Dentro de un móvil genérico dibujado (sin marca). Rótulos: «PROYECCIÓN WEB · la que usan las apps de mapas»
y las marcas de 85° N y 85° S donde el mapa se corta. Salida: PNG 1920×1080 a sangre.
Uso: python3 pieza_proyeccion_web.py land110.geojson SALIDA.png"""
import sys, json, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, S = 1920, 1080, 2
FB = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/fuentes/Fredoka-Bold.ttf'
MAR, TIERRA, BORDE, AMA, NEG = (36, 120, 214), (236, 230, 214), (205, 196, 176), (255, 212, 0), (15, 15, 15)
LATMAX = math.degrees(2 * math.atan(math.exp(math.pi)) - math.pi / 2)        # 85,0511° (E1)
def F(t): return ImageFont.truetype(FB, t)
def txt(d, s, xy, tam, col, anc='la'): d.text(xy, s, font=F(tam), fill=col, anchor=anc, stroke_width=max(4, tam // 10), stroke_fill=NEG)   # se usa ya a 1920×1080

# fondo alegre: degradado claro con puntitos
fondo = Image.new('RGB', (W * S, H * S)); g = np.linspace(0, 1, H * S)[:, None, None]
fondo = Image.fromarray((np.array([255, 236, 170]) * (1 - g) + np.array([255, 200, 120]) * g).astype(np.uint8).repeat(W * S, 1))
d = ImageDraw.Draw(fondo)
for y in range(0, H * S, 70 * S):
    for x in range(((y // (70 * S)) % 2) * 35 * S, W * S, 70 * S): d.ellipse((x - 4 * S, y - 4 * S, x + 4 * S, y + 4 * S), fill=(255, 225, 150))

# mapa cuadrado (mundo entero EPSG:3857)
L = 860 * S
mapa = Image.new('RGB', (L, L), MAR); dm = ImageDraw.Draw(mapa)
def px(lon, lat):
    lat = np.clip(lat, -LATMAX, LATMAX); x = (np.asarray(lon) + 180) / 360 * L
    y = (1 - (np.log(np.tan(np.pi / 4 + np.radians(lat) / 2)) / np.pi)) / 2 * L; return x, y
for f in json.load(open(sys.argv[1]))['features']:
    gg = f['geometry']; ps = gg['coordinates'] if gg['type'] == 'MultiPolygon' else [gg['coordinates']]
    for p in ps:
        a = np.array(p[0]); x, y = px(a[:, 0], a[:, 1]); dm.polygon(list(zip(x, y)), fill=TIERRA, outline=BORDE)
for k in range(1, 4):                                                   # teselas de zoom 2
    c = k * L / 4; dm.line([(c, 0), (c, L)], fill=(255, 255, 255), width=3 * S); dm.line([(0, c), (L, c)], fill=(255, 255, 255), width=3 * S)

# el mapa como una tarjeta (sin dispositivo ni marca), con sombra y esquinas redondeadas
pant = (150 * S, (H * S - L) // 2)
sombra = Image.new('L', (W * S, H * S), 0); ImageDraw.Draw(sombra).rounded_rectangle((pant[0] + 20 * S, pant[1] + 26 * S, pant[0] + L + 20 * S, pant[1] + L + 26 * S), 40 * S, fill=120)
fondo.paste((120, 80, 30), (0, 0), sombra.filter(ImageFilter.GaussianBlur(28 * S)))
masc = Image.new('L', (L, L), 0); ImageDraw.Draw(masc).rounded_rectangle((0, 0, L, L), 40 * S, fill=255)
fondo.paste(mapa, pant, masc); d = ImageDraw.Draw(fondo)
d.rounded_rectangle((pant[0], pant[1], pant[0] + L, pant[1] + L), 40 * S, outline=NEG, width=8 * S)

# marcas del corte a ±85°
for lat, et in ((LATMAX, '85° N'), (-LATMAX, '85° S')):
    _, y = px(0, lat); y = pant[1] + y                                   # exactamente en el borde: aquí se corta
    d.line([(pant[0] + L + 10 * S, y), (pant[0] + L + 70 * S, y)], fill=AMA, width=6 * S)
fondo = fondo.resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(fondo)
x_r = (pant[0] + L) / S + 80
txt(d, '85° N', (x_r, pant[1] / S), 48, AMA, 'lm'); txt(d, '85° S', (x_r, (pant[1] + L) / S), 48, AMA, 'lm')
txt(d, 'PROYECCIÓN WEB', (1170, 330), 76, AMA); txt(d, 'la que usan las', (1174, 440), 56, (255, 255, 255)); txt(d, 'apps de mapas', (1174, 510), 56, (255, 255, 255))
txt(d, 'El mundo, en un cuadrado', (1174, 640), 42, (255, 255, 255)); txt(d, 'Los polos, fuera', (1174, 698), 42, (255, 255, 255))
fondo.save(sys.argv[2]); print('ok', sys.argv[2], f'corte a ±{LATMAX:.4f}°')
