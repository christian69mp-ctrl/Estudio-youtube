"""Texturas genéricas para los planos 3D (RECREACIÓN): etiqueta sin marca, cara de brik sin marca y garabato ilegible de nota.
Nada reproduce un documento real del caso: las notas llevan trazos ilegibles a propósito (no se inventa su texto)."""
import random, math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, *(['..'] * 6), 'ESTUDIO', 'herramientas', 'video', 'fuentes')
def fuente(n, t): return ImageFont.truetype(os.path.join(F, n), t)
random.seed(7)
# etiqueta de botella: papel crema, filete marrón, palabra genérica
im = Image.new('RGB', (2048, 512), (226, 214, 188)); d = ImageDraw.Draw(im)
d.rectangle((0, 40, 2048, 52), fill=(120, 84, 52)); d.rectangle((0, 460, 2048, 472), fill=(120, 84, 52))
f = fuente('EBGaramond-Bold.ttf', 170); w = d.textlength('HORCHATA', font=f); d.text(((2048 - w) / 2, 150), 'HORCHATA', font=f, fill=(92, 58, 34))
for _ in range(9000):
    x, y = random.randrange(2048), random.randrange(512); c = random.randint(-14, 8); p = im.getpixel((x, y)); im.putpixel((x, y), tuple(max(0, min(255, v + c)) for v in p))
im.filter(ImageFilter.GaussianBlur(0.6)).save(os.path.join(D, 'tex_etiqueta.png'))
# cara de brik: fondo blanco roto, franja naranja degradada, franjas abstractas, «ZUMO»
im = Image.new('RGB', (512, 1024), (236, 232, 222)); d = ImageDraw.Draw(im)
for y in range(380, 760):
    t = (y - 380) / 380; d.line((0, y, 512, y), fill=(int(232 - 30 * t), int(128 - 40 * t), int(40 - 10 * t)))
for k in range(5): d.rectangle((0, 420 + k * 70, 512, 440 + k * 70), fill=(246, 214, 150))   # franjas abstractas (sin sabor: no consta)
f = fuente('BarlowCondensed-ExtraBold.ttf', 150); w = d.textlength('ZUMO', font=f); d.text(((512 - w) / 2, 140), 'ZUMO', font=f, fill=(196, 84, 24))
d.rectangle((60, 860, 452, 900), fill=(200, 192, 178)); d.rectangle((60, 920, 300, 950), fill=(200, 192, 178))
im.filter(ImageFilter.GaussianBlur(0.8)).save(os.path.join(D, 'tex_brik.png'))
# nota: papel con renglones y garabato ilegible (curvas sin letras)
im = Image.new('RGB', (1024, 512), (230, 224, 206)); d = ImageDraw.Draw(im)
for y in range(70, 512, 56): d.line((0, y, 1024, y), fill=(196, 204, 214), width=2)
for fila in range(4):
    y0 = 108 + fila * 56; x = 70 + random.randint(0, 30); fin = 950 - random.randint(0, 260) if fila < 3 else 520
    pts = []
    while x < fin:
        pts.append((x, y0 - 10 + 14 * math.sin(x * 0.11 + fila) * random.uniform(0.4, 1.0) - random.uniform(0, 10))); x += random.uniform(5, 9)
        if random.random() < 0.06: d.line(pts, fill=(22, 26, 52), width=7) if len(pts) > 1 else None; pts = []; x += 22
    if len(pts) > 1: d.line(pts, fill=(22, 26, 52), width=7)
im.filter(ImageFilter.GaussianBlur(1.0)).save(os.path.join(D, 'tex_nota.png'))
print('ok')
# etiqueta impresa de la bolsa de pruebas (solo «PRUEBA» y «DIC 2001», campos vacíos: no se inventa nada más)
im = Image.new('RGB', (1024, 512), (236, 233, 224)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 1024, 120), fill=(150, 28, 24)); f = fuente('BarlowCondensed-ExtraBold.ttf', 104)
d.text((40, 4), 'PRUEBA', font=f, fill=(244, 238, 228))
f2 = fuente('CourierPrime-Bold.ttf', 70); d.text((40, 150), 'DIC 2001', font=f2, fill=(28, 26, 24))
for k, y in enumerate((280, 360, 440)):
    d.line((40, y + 40, 980, y + 40), fill=(120, 116, 108), width=3)
d.rectangle((4, 4, 1019, 507), outline=(150, 28, 24), width=8)
im.filter(ImageFilter.GaussianBlur(0.7)).save(os.path.join(D, 'tex_etiqueta_prueba.png'))
