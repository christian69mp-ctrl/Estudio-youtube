"""Miniatura B (formato FOTO REAL para la prueba A/B contra el gráfico A): globo terráqueo real con un hilo amarillo tenso que sale de
España y sube hacia el norte. PROVISIONAL sobre Pixabay 9872747 (Joa70, Pixabay Content License) hasta que llegue la foto de Christian.
El texto es el mismo que en A («¿RECTO?»), para que la prueba mida solo el formato. Uso: python3 miniatura_B.py foto.jpg salida.jpg"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W, H = 1280, 720
im = Image.open(sys.argv[1]).convert('RGB')
iw, ih = im.size; y0 = int(ih * 0.40); h = ih - y0; w = int(h * 16 / 9); x0 = int(iw * 0.10)
im = im.crop((x0, y0, min(iw, x0 + w), ih)).resize((W, H), Image.LANCZOS)
im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.15)).enhance(1.08)
# viñeta suave
v = Image.new('L', (W, H), 0); dv = ImageDraw.Draw(v); dv.ellipse((-W * 0.25, -H * 0.35, W * 1.25, H * 1.35), fill=255); v = v.filter(ImageFilter.GaussianBlur(120))
im = Image.composite(im, ImageEnhance.Brightness(im).enhance(0.55), v)
# hilo: curva de Bézier de España (abajo a la izquierda) hacia el noreste
def bez(p0, p1, p2, n=200): return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in [k / n for k in range(n + 1)]]
C = bez((150, 600), (560, 130), (1270, 330))
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); ds.line([(x + 7, y + 9) for x, y in C], fill=(0, 0, 0, 150), width=12)
im = Image.alpha_composite(im.convert('RGBA'), sh.filter(ImageFilter.GaussianBlur(5))).convert('RGB'); d = ImageDraw.Draw(im)
d.line(C, fill=(255, 212, 0), width=11); d.line([(x, y - 2) for x, y in C], fill=(255, 240, 150), width=3)
for (x, y) in (C[0],): d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=(230, 40, 40), outline=(20, 20, 20), width=4)
f = ImageFont.truetype('/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/fuentes/Fredoka-Bold.ttf', 200)
d.text((W * 0.5, H * 0.93), '¿RECTO?', font=f, fill=(255, 212, 0), anchor='ms', stroke_width=18, stroke_fill=(10, 10, 10))
im.save(sys.argv[2], quality=92); print('ok')
