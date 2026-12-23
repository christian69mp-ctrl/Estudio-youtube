"""Motor «cuaderno 2.0» de Jager Explica (0 créditos): primitivas animadas con código.
- trazo progresivo (diagramas que se dibujan solos), contadores de cifras, manómetro, termómetro,
- partículas con física real (gravedad, rozamiento), zoom de escala, círculo a mano, sello.
Todo dibuja sobre una imagen RGBA de PIL. Pensado para 1920x1080 y 1080x1920."""
import math, random, os
from PIL import Image, ImageDraw, ImageFont
FU = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'fuentes')
PAPEL = (246, 241, 228); TINTA = (31, 75, 255); AMARILLO = (255, 212, 0); CORAL = (255, 90, 78); NEGRO = (25, 25, 30); VERDE = (40, 170, 90); BLANCO = (255, 255, 255)
_f = {}
def FB(s): return _f.setdefault(('b', s), ImageFont.truetype(os.path.join(FU, 'Fredoka-Bold.ttf'), s, layout_engine=ImageFont.Layout.BASIC))
def FC(s): return _f.setdefault(('c', s), ImageFont.truetype(os.path.join(FU, 'Caveat-Bold.ttf'), s, layout_engine=ImageFont.Layout.BASIC))
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def ease_io(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, u): return a + (b - a) * u
def papel(W, H):
    im = Image.new('RGBA', (W, H), PAPEL + (255,)); d = ImageDraw.Draw(im)
    for y in range(60, H, 54): d.line([(0, y), (W, y)], fill=(200, 210, 235, 255), width=2)
    d.line([(int(W * 0.06), 0), (int(W * 0.06), H)], fill=(255, 150, 150, 255), width=3)
    return im
def trazo(d, pts, p, col=TINTA, w=8):
    """Polilínea que se dibuja sola: p de 0 a 1."""
    if len(pts) < 2 or p <= 0: return
    L = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; tot = sum(L) * min(1, p); out = [pts[0]]
    for i, l in enumerate(L):
        if tot >= l: out.append(pts[i + 1]); tot -= l
        else:
            a, b = pts[i], pts[i + 1]; out.append((a[0] + (b[0] - a[0]) * tot / l, a[1] + (b[1] - a[1]) * tot / l)); break
    d.line(out, fill=col, width=w, joint='curve')
def circulo_mano(d, cx, cy, rx, ry, p, col=CORAL, w=12, semilla=3):
    rnd = random.Random(semilla); n = 70
    pts = [(cx + rx * (1 + 0.04 * math.sin(i * 0.7 + rnd.random())) * math.cos(-math.pi / 2 + 2.12 * math.pi * i / n),
            cy + ry * (1 + 0.04 * math.cos(i * 0.5)) * math.sin(-math.pi / 2 + 2.12 * math.pi * i / n)) for i in range(n + 1)]
    trazo(d, pts, p, col, w)
def pill(img, txt, cx, y, f, bg, fg=NEGRO, rot=0.0, escala=1.0):
    d0 = ImageDraw.Draw(img); l, t, r, b = d0.textbbox((0, 0), txt, font=f); w, h = r - l + 70, b - t + 46
    L = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((10, 12, w + 10, h + 12), 22, fill=NEGRO + (255,)); d.rounded_rectangle((4, 4, w + 4, h + 4), 22, fill=bg + (255,))
    d.text((39 - l, 27 - t), txt, font=f, fill=fg)
    if escala != 1.0: L = L.resize((max(1, int(L.width * escala)), max(1, int(L.height * escala))))
    if rot: L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(L, (int(cx - L.width / 2), int(y)))
def contador(img, valor, fmt, cx, y, f, col=TINTA, sombra=True, coma=False, sufijo=''):
    d = ImageDraw.Draw(img); txt = fmt.format(valor); txt = (txt.replace('.', ',') if coma else txt) + sufijo; w = d.textlength(txt, font=f)
    if sombra: d.text((cx - w / 2 + 5, y + 5), txt, font=f, fill=NEGRO)
    d.text((cx - w / 2, y), txt, font=f, fill=col)
def manometro(d, cx, cy, r, v, vmax, etiqueta, f_et, f_num):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=BLANCO, outline=NEGRO, width=8)
    for i in range(int(vmax) + 1):
        a = math.radians(225 - 270 * i / vmax); x1, y1 = cx + r * 0.82 * math.cos(a), cy - r * 0.82 * math.sin(a); x2, y2 = cx + r * 0.95 * math.cos(a), cy - r * 0.95 * math.sin(a)
        d.line((x1, y1, x2, y2), fill=NEGRO, width=5)
    a = math.radians(225 - 270 * min(v, vmax) / vmax)
    d.line((cx, cy, cx + r * 0.75 * math.cos(a), cy - r * 0.75 * math.sin(a)), fill=CORAL, width=10); d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=NEGRO)
    w = d.textlength(etiqueta, font=f_et); d.text((cx - w / 2, cy + r * 0.35), etiqueta, font=f_et, fill=NEGRO)
def termometro(d, x, y, h, v, vmin, vmax):
    d.rounded_rectangle((x - 22, y, x + 22, y + h), 22, fill=BLANCO, outline=NEGRO, width=6); d.ellipse((x - 42, y + h - 20, x + 42, y + h + 64), fill=CORAL, outline=NEGRO, width=6)
    u = (min(v, vmax) - vmin) / (vmax - vmin); d.rounded_rectangle((x - 11, y + h - (h - 20) * u, x + 11, y + h + 10), 10, fill=CORAL)
class Particulas:
    """Partículas con física: gravedad g (px/s²), rozamiento k (1/s)."""
    def __init__(self, n, x, y, vmin, vmax, g=1800, k=0.8, semilla=7, ang=(0, 360), vida=3.0, tam=(8, 22), colores=((255, 225, 120), (210, 140, 40))):
        r = random.Random(semilla); self.p = []
        for _ in range(n):
            a = math.radians(r.uniform(*ang)); v = r.uniform(vmin, vmax)
            self.p.append(dict(x=x, y=y, vx=v * math.cos(a), vy=-v * math.sin(a), t=tam[0] + r.random() * (tam[1] - tam[0]), c=r.choice(colores), rot=r.uniform(0, 6)))
        self.g, self.k, self.vida = g, k, vida
    def dibujar(self, d, t, suelo=None):
        if t < 0 or t > self.vida: return
        for q in self.p:
            # solución analítica con rozamiento lineal
            e = math.exp(-self.k * t); vx, vy = q['vx'], q['vy']
            x = q['x'] + vx * (1 - e) / self.k
            y = q['y'] + (vy + self.g / self.k) * (1 - e) / self.k - self.g * t / self.k
            if suelo and y > suelo: y = suelo
            s = q['t'] * (1 - 0.3 * t / self.vida); a = q['rot'] + t * 6
            pts = [(x + s * math.cos(a + i * 2.1), y + s * math.sin(a + i * 2.1)) for i in range(3)]
            d.polygon(pts, fill=q['c'], outline=NEGRO)
def subt_karaoke(img, pal, t, y, W, grande=104, peq=74, claves=()):
    if not pal or t > pal[-1][2] + 0.4: return
    i = max([k for k, w in enumerate(pal) if w[1] <= t + 0.03] or [0]); ini = i - (i % 4); g = pal[ini:ini + 4]
    d = ImageDraw.Draw(img); fs = [FB(grande) if ini + j == i else FB(peq) for j in range(len(g))]
    an = [f.getlength(w[0] + ' ') for f, w in zip(fs, g)]; x = (W - sum(an)) / 2
    for j, ((w, s, e), a, f) in enumerate(zip(g, an, fs)):
        act = ini + j == i; reb = int(12 * max(0, 1 - (t - s) / 0.15)) if act else 0
        col = AMARILLO if act else (BLANCO if s <= t else (255, 255, 255, 120))
        d.text((x, y - reb - (14 if act else 0)), w, font=f, fill=col, stroke_width=8, stroke_fill=NEGRO); x += a
