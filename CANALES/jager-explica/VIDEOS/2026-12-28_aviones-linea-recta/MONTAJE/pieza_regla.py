"""Pieza REGLA (0:54, «une Madrid y Tokio con una regla»; panel v4): sobre el mismo mapa de Mercator dibujado que la miniatura
(encuadre de miniatura_A.py, sin el texto), una regla graduada amarilla de cuaderno se apoya entre Madrid y Tokio y un rotulador
traza la recta roja (el rumbo fijo, recto en Mercator). La curva amarilla (geodésica) ya está, más tenue. 1920×1080, 25 fps, 6 s.
Uso: python3 pieza_regla.py land110.geojson SALIDA.mp4"""
import sys, json, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from pyproj import Geod
W, H, S, FPS, DUR = 1920, 1080, 2, 25, 6.0
FB = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/fuentes/Fredoka-Bold.ttf'
LON0, LON1, LAT0, LAT1 = -38, 162, 9, 78
y_m = lambda la: math.log(math.tan(math.pi / 4 + math.radians(la) / 2)); YA, YB = y_m(LAT1), y_m(LAT0)
def px(lat, lon): return ((lon - LON0) / (LON1 - LON0) * W * S, (YA - y_m(lat)) / (YA - YB) * H * S)
MAD, NRT = (40.4934, -3.5722), (35.7686, 140.3887)
base = Image.new('RGB', (W * S, H * S), (36, 120, 214)); d = ImageDraw.Draw(base)
for f in json.load(open(sys.argv[1]))['features']:
    g = f['geometry']; ps = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    for p in ps: d.polygon([px(max(min(y, 84), -84), x) for x, y in p[0]], fill=(236, 230, 214), outline=(205, 196, 176))
gc = [MAD] + [(la, lo) for lo, la in Geod(ellps='WGS84').npts(MAD[1], MAD[0], NRT[1], NRT[0], 300)] + [NRT]
d.line([px(*q) for q in gc], fill=(240, 205, 60), width=10 * S // 2, joint='curve')          # la curva, ya conocida, más tenue
A, B = np.array(px(*MAD)), np.array(px(*NRT)); v = (B - A) / np.linalg.norm(B - A); nrm = np.array([-v[1], v[0]])
def chincheta(dd, x, y):
    r = 22 * S; dd.ellipse((x - r, y - 2.2 * r, x + r, y - 0.2 * r), fill=(230, 40, 40), outline=(20, 20, 20), width=5)
    dd.polygon([(x - r * 0.6, y - 0.9 * r), (x + r * 0.6, y - 0.9 * r), (x, y)], fill=(230, 40, 40), outline=(20, 20, 20)); dd.ellipse((x - r * 0.4, y - 1.6 * r, x + r * 0.4, y - 0.8 * r), fill=(255, 255, 255))
F = ImageFont.truetype(FB, 40 * S)
pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', sys.argv[2]], stdin=subprocess.PIPE)
ease = lambda x: (lambda t: t * t * (3 - 2 * t))(min(max(x, 0), 1))
for i in range(int(DUR * FPS)):
    t = i / FPS; im = base.copy().convert('RGBA'); dd = ImageDraw.Draw(im)
    llega = ease(t / 1.0)                                   # 0-1 s: la regla baja y se apoya
    traza = ease((t - 1.2) / 3.9)                           # 1,2-5,1 s: el rotulador traza la recta (v8: quieta ≤1 s al final)
    off = nrm * (1 - llega) * -300 * S
    L = np.linalg.norm(B - A) * 1.08; c0 = A - v * L * 0.04 + nrm * 26 * S + off
    esq = [c0, c0 + v * L, c0 + v * L + nrm * 70 * S, c0 + nrm * 70 * S]
    sombra = [tuple(p + np.array([10, 14]) * S) for p in esq]; dd.polygon(sombra, fill=(0, 0, 0, 70))
    dd.polygon([tuple(p) for p in esq], fill=(255, 212, 0, 240), outline=(120, 90, 0, 255))
    for k in range(0, 41):                                  # graduación de la regla
        p0 = c0 + v * L * k / 40; dd.line([tuple(p0), tuple(p0 + nrm * (24 if k % 5 == 0 else 12) * S)], fill=(60, 45, 0, 255), width=3)
    if traza > 0:
        P = A + (B - A) * traza; dd.line([tuple(A), tuple(P)], fill=(20, 20, 20, 255), width=13 * S // 2 + 6); dd.line([tuple(A), tuple(P)], fill=(230, 40, 40, 255), width=13 * S // 2)
        if traza < 1: dd.ellipse((P[0] - 14 * S, P[1] - 14 * S, P[0] + 14 * S, P[1] + 14 * S), fill=(230, 40, 40, 255), outline=(20, 20, 20, 255), width=4)
    chincheta(dd, *A); chincheta(dd, *B)
    for q, n in ((A, 'MADRID'), (B, 'TOKIO')): dd.text((q[0], q[1] - 50 * S), n, font=F, fill=(255, 255, 255), anchor='md', stroke_width=6 * S, stroke_fill=(10, 10, 10))
    z = 1 + 0.12 * ease(t / DUR); cx, cy = (A + B) / 2; cw, ch = W * S / z, H * S / z   # v8: empuje lento de cámara todo el plano
    cx = min(max(cx, cw / 2), W * S - cw / 2); cy = min(max(cy, ch / 2), H * S - ch / 2)
    pr.stdin.write(im.convert('RGB').crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((W, H), Image.LANCZOS).tobytes())
pr.stdin.close(); pr.wait(); print('ok', sys.argv[2])
