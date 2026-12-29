"""Genera la secuencia animada de la pantalla del monitor (E4): barrido de izquierda a derecha con zona de borrado,
ECG a 72 lpm y pletismografía; el número pasa de 72 a 73 una vez. Monitor genérico, sin marca.
Uso: python3 pantalla_ecg.py CARPETA [FRAMES]"""
import sys, os, math
from PIL import Image, ImageDraw, ImageFont
out = sys.argv[1]; NF = int(sys.argv[2]) if len(sys.argv) > 2 else 105
os.makedirs(out, exist_ok=True)
W, H, FPS, V, GAP = 800, 500, 30, 260.0, 36      # px/s de barrido y ancho de la zona de borrado
X0, X1 = 20, 575
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 72)
P = 60.0 / 72
def ecg(t):
    u = (t % P) / P
    g = lambda c, w, a: a * math.exp(-((u - c) / w) ** 2)
    return g(0.12, 0.03, 8) - g(0.27, 0.012, 10) + g(0.30, 0.012, 70) - g(0.33, 0.014, 18) + g(0.55, 0.05, -9)
def pleth(t):
    u = ((t - 0.18) % P) / P
    return 22 * math.sin(2 * math.pi * u) + 6 * math.sin(4 * math.pi * u + 0.8)
for f in range(1, NF + 1):
    t = (f - 1) / FPS
    im = Image.new('RGB', (W, H), (2, 10, 8)); d = ImageDraw.Draw(im)
    for x in range(0, W, 40): d.line((x, 0, x, H), fill=(6, 26, 18))
    for y in range(0, H, 40): d.line((0, y, W, y), fill=(6, 26, 18))
    xs = X0 + (t * V) % (X1 - X0)
    for base, fn, col in ((160, ecg, (70, 255, 120)), (330, pleth, (80, 200, 255))):
        seg = []
        for x in range(X0, X1):
            if xs <= x < xs + GAP or (xs + GAP > X1 and x < X0 + (xs + GAP - X1)):
                if len(seg) > 1: d.line(seg, fill=col, width=3)
                seg = []; continue
            lag = (xs - x) / V if x < xs else (xs + (X1 - X0) - x) / V
            seg.append((x, base - fn(t - lag)))
        if len(seg) > 1: d.line(seg, fill=col, width=3)
        d.ellipse((xs - 4, base - fn(t) - 4, xs + 4, base - fn(t) + 4), fill=(230, 255, 240))
    d.text((600, 40), '73' if f >= 62 else '72', font=F, fill=(70, 255, 120))
    d.text((600, 280), '97', font=F, fill=(80, 200, 255))
    im.save(os.path.join(out, 'pant_%04d.png' % f))
print('OK', NF)
