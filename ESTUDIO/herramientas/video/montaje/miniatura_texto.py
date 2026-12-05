"""Miniaturas con texto ajustado a un ancho máximo y la imagen visible (zona de texto oscurecida, luces de policía).
Uso: from miniatura_texto import hacer; hacer(fondo, salida, línea1, línea2, 'izq'|'der', ...)."""
import numpy as np, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
W, H = 1280, 720
F = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'


def fondo(src, zoom, ax, ay, lado, espejo=False):
    im = Image.open(src).convert('RGB')
    if espejo:
        im = ImageOps.mirror(im)
    s = max(W / im.width, H / im.height) * zoom
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    x0 = int((im.width - W) * ax); y0 = int((im.height - H) * ay); im = im.crop((x0, y0, x0 + W, y0 + H))
    im = ImageEnhance.Color(im).enhance(0.85); im = ImageEnhance.Contrast(im).enhance(1.15)
    a = np.asarray(im).astype(np.float32)
    xx = np.linspace(0, 1, W)[None, :, None]; yy = np.linspace(0, 1, H)[:, None, None]
    zona = np.clip((0.46 - xx) / 0.34, 0, 1) if lado == 'izq' else np.clip((xx - 0.54) / 0.34, 0, 1)
    a *= 1 - 0.75 * zona
    a *= 1 - 0.35 * np.clip((xx - 0.5) ** 2 * 1.2 + (yy - 0.5) ** 2 * 1.6, 0, 1)
    a[..., 2] += 50 * np.exp(-((xx - 0.0) ** 2 + (yy - 0.1) ** 2) / 0.08)[..., 0]
    a[..., 0] += 40 * np.exp(-((xx - 1.0) ** 2 + (yy - 0.15) ** 2) / 0.06)[..., 0]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def linea(txt, alto, col, ancho_max, cond=0.74):
    f = ImageFont.truetype(F, alto); b = f.getbbox(txt)
    t = Image.new('RGBA', (b[2] - b[0] + 40, b[3] - b[1] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(t).text((20 - b[0], 20 - b[1]), txt, font=f, fill=col)
    t = t.resize((int(t.width * cond), t.height), Image.LANCZOS)
    if t.width > ancho_max:
        k = ancho_max / t.width; t = t.resize((ancho_max, int(t.height * k)), Image.LANCZOS)
    return t


def pegar(im, t, x, y):
    s = Image.new('RGBA', t.size, (0, 0, 0, 0))
    s.putalpha(t.split()[3].filter(ImageFilter.GaussianBlur(12)).point(lambda v: min(255, int(v * 1.7))))
    im.paste(s, (x + 5, y + 8), s); im.paste(t, (x, y), t)


def hacer(src, out, l1, l2, lado, zoom=1.1, ax=0.5, ay=0.5, espejo=False, s1=150, s2=232, y=170, ancho=540, c1=(255, 255, 255), c2=(255, 210, 0), a1=None, solape=34):
    im = fondo(src, zoom, ax, ay, lado, espejo)
    A = linea(l1, s1, c1, a1 or ancho, 0.70); B = linea(l2, s2, c2, ancho)
    for t, yy in ((A, y), (B, y + A.height - solape)):
        x = 30 if lado == 'izq' else W - 30 - t.width
        pegar(im, t, x, yy)
    im.save(out, quality=92)
