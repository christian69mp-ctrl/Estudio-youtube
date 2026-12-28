"""Pieza TAMAÑO REAL (fase 3, bloque 3): Groenlandia baja por la esfera hasta el ecuador, al lado de África, y encoge en el mapa de Mercator.
Mueve la forma real SOBRE LA ESFERA (rotación de Rodrigues: el contorno no se deforma en el globo); solo cambia
cómo la pinta Mercator. El contador muestra el área que ocupa en el mapa (área plana en Mercator ÷ escala del ecuador²),
calculada en cada fotograma; al final se compara con el área real geodésica (pyproj, WGS84). Tono alegre (D-074): rebote al llegar.
Uso: python3 pieza_tamano_real.py ne50.geojson land110.geojson SALIDA.mp4"""
import sys, json, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from pyproj import Geod, Transformer

W, H, S, FPS = 1920, 1080, 2, 30
FB = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/fuentes/Fredoka-Bold.ttf'
LON0, LON1 = -168, 168                                # encuadre: mapamundi de 38°S a 84°N (Groenlandia entera arriba, África abajo)
T3857 = Transformer.from_crs('EPSG:4326', 'EPSG:3857', always_xy=True)
YN, YS_ = T3857.transform(0, 84.5)[1], T3857.transform(0, -42)[1]
ESC = H * S / (YN - YS_); YC = (YN + YS_) / 2                 # la escala la fija el alto: de 42°S a 84,5°N entra entero
XC = T3857.transform(10, 0)[0]; XA = XC - W * S / 2 / ESC       # centrado en 10°E
def px(lon, lat):
    _, y = T3857.transform(np.zeros_like(np.asarray(lat, float)), np.clip(lat, -85, 85))
    x = np.radians(np.asarray(lon, float)) * 6378137.0          # x lineal a mano: pyproj devuelve lon > 180 al otro lado y salen franjas
    return (x - XA) * ESC, H * S / 2 - (np.asarray(y) - YC) * ESC

ne = json.load(open(sys.argv[1]))['features']
def anillos(f):
    g = f['geometry']; ps = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    return [np.array(p[0]) for p in ps]
GRL = [a for f in ne if f['properties']['ADM0_A3'] == 'GRL' for a in anillos(f)]
AFR = [a for f in ne if f['properties'].get('CONTINENT') == 'Africa' for a in anillos(f)]
geod = Geod(ellps='WGS84')
A_REAL = sum(abs(geod.polygon_area_perimeter(a[:, 0], a[:, 1])[0]) for a in GRL) / 1e6
A_AFR = sum(abs(geod.polygon_area_perimeter(a[:, 0], a[:, 1])[0]) for a in AFR) / 1e6

def xyz(lon, lat):
    lo, la = np.radians(lon), np.radians(lat); return np.stack([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)], -1)
def lonlat(v): return np.degrees(np.arctan2(v[..., 1], v[..., 0])), np.degrees(np.arcsin(np.clip(v[..., 2], -1, 1)))
C0 = xyz(-41.0, 72.5); C1 = xyz(-22.0, 4.0)            # centro de Groenlandia → junto a la costa de África occidental, en el ecuador
EJE = np.cross(C0, C1); EJE /= np.linalg.norm(EJE); ANG = math.acos(float(np.dot(C0, C1)))
def rot(v, a):                                         # Rodrigues
    k = EJE; return v * math.cos(a) + np.cross(k, v) * math.sin(a) + np.outer(v @ k, k) * (1 - math.cos(a))

def area_mapa(anls):                                   # área en el mapa (km² «aparentes», a la escala del ecuador)
    tot = 0
    for lo, la in anls:
        x, y = T3857.transform(lo, np.clip(la, -85, 85)); tot += abs(0.5 * np.sum(x * np.roll(y, 1) - np.roll(x, 1) * y))
    return tot / 1e6 * (6371000 / 6378137) ** 2        # misma esfera que calculos.py (R = 6.371 km): cuadra con C8 (35,3 M)

def ease(t):                                           # entrada y salida suaves (cúbica); el rebote alegre va en el tamaño del rótulo al llegar
    t = min(max(t, 0), 1); return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2

land = json.load(open(sys.argv[2]))['features']
base = Image.new('RGB', (W * S, H * S), (36, 120, 214)); d = ImageDraw.Draw(base)
for f in land:
    for a in anillos(f):
        for dl in ((-360, 0, 360) if np.ptp(a[:, 0]) < 180 else (0,)):   # copias a ±360° (no las de polígonos que ya cruzan el antimeridiano)
            x, y = px(a[:, 0] + dl, a[:, 1])
            if x.max() < 0 or x.min() > W * S: continue          # fuera de cuadro: PIL pinta franjas con coordenadas muy lejanas
            d.polygon(list(zip(x, y)), fill=(236, 230, 214))
for a in AFR:
    x, y = px(a[:, 0], a[:, 1]); d.polygon(list(zip(x, y)), fill=(255, 170, 60))
def F(t): return ImageFont.truetype(FB, t * S)
def rot_txt(dd, s, xy, tam, col, anc='mm'): dd.text(xy, s, font=F(tam), fill=col, anchor=anc, stroke_width=6 * S, stroke_fill=(15, 15, 15))
xa, ya = px(27, -6); rot_txt(d, 'ÁFRICA', (float(xa), float(ya)), 70, (255, 255, 255))
fant = Image.new('RGBA', base.size, (0, 0, 0, 0)); df = ImageDraw.Draw(fant)
for a in GRL:
    x, y = px(a[:, 0], a[:, 1]); df.polygon(list(zip(x, y)), outline=(255, 255, 255, 200), width=4 * S)
base = Image.alpha_composite(base.convert('RGBA'), fant)

T_QUIETO, T_MOV, T_FIN = 1.0, 4.0, 2.5
n = int((T_QUIETO + T_MOV + T_FIN) * FPS)
pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', sys.argv[3]], stdin=subprocess.PIPE)
V = [xyz(a[:, 0], a[:, 1]) for a in GRL]
A_INI = None
for i in range(n):
    t = i / FPS; e = ease((t - T_QUIETO) / T_MOV)
    anls = [lonlat(rot(v, ANG * e)) for v in V]
    am = area_mapa(anls); A_INI = A_INI or am
    im = base.copy(); dd = ImageDraw.Draw(im)
    for lo, la in anls:
        x, y = px(lo, la); P = list(zip(x, y))
        dd.polygon([(a + 8 * S, b + 8 * S) for a, b in P], fill=(15, 15, 15, 255))
        dd.polygon(P, fill=(80, 220, 140, 255), outline=(15, 15, 15, 255), width=3 * S)
    xs = np.concatenate([px(lo, la)[0] for lo, la in anls]); ys = np.concatenate([px(lo, la)[1] for lo, la in anls])
    if e < 0.6: rot_txt(dd, 'GROENLANDIA', (float(xs.mean()), float(max(ys.min() - 14 * S, 40 * S))), 46, (255, 255, 255), 'ms')   # encima de la isla
    else: rot_txt(dd, 'GROENLANDIA', (float(xs.min() - 16 * S), float(ys.mean())), 46, (255, 255, 255), 'rm')                      # al llegar, a su izquierda
    # contador: área que ocupa en el mapa (millones de km² aparentes)
    rot_txt(dd, 'En el mapa:', (W * S - 60 * S, 70 * S), 48, (255, 255, 255), 'ra')
    rot_txt(dd, f'{am / 1e6:,.1f} M km²'.replace('.', ','), (W * S - 60 * S, 130 * S), 96, (255, 212, 0), 'ra')
    if t > T_QUIETO + T_MOV:
        k = min(1, (t - T_QUIETO - T_MOV) / 0.4)
        rot_txt(dd, f'Real: {A_REAL / 1e6:,.1f} M km²'.replace('.', ','), (W * S - 60 * S, 250 * S), int(60 * (0.6 + 0.4 * k)), (255, 255, 255), 'ra')
    pr.stdin.write(im.convert('RGB').resize((W, H), Image.LANCZOS).tobytes())
pr.stdin.close(); pr.wait()
print(f'ok · área en el mapa al inicio {A_INI / 1e6:.2f} M km² · real {A_REAL / 1e6:.2f} M km² · África real {A_AFR / 1e6:.1f} M km² · final {am / 1e6:.2f}')
