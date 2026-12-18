"""Miniaturas finales de Erebus (D-MINI-JA: avión grande centrado, texto arriba en una línea, flecha roja al detalle).
Todo por código: DC-10 genérico de vuelo_ja + ladera blanca casi invisible (whiteout). Rotulable como recreación."""
import os, sys, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/montaje'))
import vuelo_ja as VJ
W, H = 1280, 720
FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'

def fondo():
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):  # cielo cubierto gris claro → hielo blanco
        k = y / H
        c = (int(150 + 85 * k), int(162 + 78 * k), int(180 + 66 * k))
        d.line([(0, y), (W, y)], fill=c)
    # ladera del Erebus: casi del mismo blanco (eso es el whiteout)
    lad = Image.new('L', (W, H), 0); ld = ImageDraw.Draw(lad)
    pts = [(560, H), (880, 330), (1010, 250), (1120, 300), (W, 360), (W, H)]
    ld.polygon(pts, fill=255)
    lad = lad.filter(ImageFilter.GaussianBlur(10))
    im = Image.composite(Image.new('RGB', (W, H), (226, 232, 240)), im, lad)
    return im.filter(ImageFilter.GaussianBlur(1.5)), pts

def texto(im, a, b, col_b):
    d = ImageDraw.Draw(im); F = ImageFont.truetype(FB, 118)
    wa = d.textlength(a + ' ', font=F); wb = d.textlength(b, font=F); x = (W - wa - wb) / 2
    d.text((x, 14), a + ' ', font=F, fill=(255, 255, 255), stroke_width=10, stroke_fill=(0, 0, 0))
    d.text((x + wa, 14), b, font=F, fill=col_b, stroke_width=10, stroke_fill=(0, 0, 0))

def discontinua(d, pts, col, w, seg=26):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(math.hypot(x1 - x0, y1 - y0) / seg)
        for i in range(0, n, 2):
            a = i / n; b = min(1, (i + 1) / n)
            d.line([(x0 + (x1 - x0) * a, y0 + (y1 - y0) * a), (x0 + (x1 - x0) * b, y0 + (y1 - y0) * b)], fill=col, width=w)

def flecha(d, p0, p1, ancho=24, cab=64):
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for w, c, ex in ((ancho + 14, (0, 0, 0), 8), (ancho, (230, 20, 20), 0)):
        base = (p1[0] - cab * math.cos(ang), p1[1] - cab * math.sin(ang))
        d.line([p0, base], fill=c, width=w)
        tip = (p1[0] + ex * math.cos(ang), p1[1] + ex * math.sin(ang))
        s = cab * 0.62 + ex
        d.polygon([tip, (base[0] + s * math.sin(ang) - ex * math.cos(ang), base[1] - s * math.cos(ang) - ex * math.sin(ang)),
                   (base[0] - s * math.sin(ang) - ex * math.cos(ang), base[1] + s * math.cos(ang) - ex * math.sin(ang))], fill=c)

def hacer(nombre, a, b, col_b, ruta=False):
    im, pts = fondo()
    av = VJ.avion_sprite(largo=820)
    av = av.resize((av.width // 2, av.height // 2), Image.LANCZOS) if av.width > 1200 else av
    base = im.convert('RGBA')
    sombra = Image.new('RGBA', av.size, (0, 0, 0, 0)); sombra.putalpha(av.getchannel('A').point(lambda v: v // 3))
    base.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(12)), (110, 330))
    base.alpha_composite(av, (90, 250))
    d = ImageDraw.Draw(base)
    if ruta:   # la ruta del ordenador: línea magenta recta hacia la montaña
        discontinua(d, [(870, 470), (1010, 330)], (255, 63, 210), 9)
    discontinua(d, pts[1:5], (230, 20, 20), 8)
    flecha(d, (1180, 640), (1040, 360))
    texto(base, a, b, col_b)
    d.text((W - 16, H - 14), 'RECREACIÓN', font=ImageFont.truetype(FB, 20), fill=(60, 70, 85), anchor='rb')
    base.convert('RGB').save(os.path.join(AQUI, nombre), quality=92)

hacer('erebus_A_no-lo-vieron.jpg', 'NO LO', 'VIERON', (255, 221, 0))
hacer('erebus_B_ruta-cambiada.jpg', 'RUTA', 'CAMBIADA', (255, 63, 63), ruta=True)
print('ok')
