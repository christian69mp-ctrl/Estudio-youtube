"""Miniaturas por código de Jager Aviación (D-MINI-JA): avión grande, texto arriba en una línea, flecha roja al detalle.
Uso: python3 miniaturas_ja.py easyjet|a220 DIR_SALIDA"""
import sys, math, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import estilo_ja as J, vuelo_ja as V, tecnica_ja as T
W, H = 1920, 1080
FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'


def texto(im, a, b, col_b, size=150):
    d = ImageDraw.Draw(im); F = ImageFont.truetype(FB, size)
    wa = d.textlength(a + ' ', font=F); wb = d.textlength(b, font=F)
    while wa + wb > W - 120:
        size -= 6; F = ImageFont.truetype(FB, size); wa = d.textlength(a + ' ', font=F); wb = d.textlength(b, font=F)
    x = (W - wa - wb) / 2
    d.text((x, 26), a + ' ', font=F, fill=(255, 255, 255), stroke_width=14, stroke_fill=(0, 0, 0))
    d.text((x + wa, 26), b, font=F, fill=col_b, stroke_width=14, stroke_fill=(0, 0, 0))


def flecha(d, p0, p1, ancho=34, cab=90):
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for w, c, ex in ((ancho + 18, (0, 0, 0), 10), (ancho, (230, 20, 20), 0)):
        base = (p1[0] - cab * math.cos(ang), p1[1] - cab * math.sin(ang))
        d.line([p0, base], fill=c, width=w)
        tip = (p1[0] + ex * math.cos(ang), p1[1] + ex * math.sin(ang)); s = cab * 0.62 + ex
        d.polygon([tip, (base[0] + s * math.sin(ang) - ex * math.cos(ang), base[1] - s * math.cos(ang) - ex * math.sin(ang)),
                   (base[0] - s * math.sin(ang) - ex * math.cos(ang), base[1] + s * math.cos(ang) - ex * math.sin(ang))], fill=c)


def escena(modo, sprite, avion, esc, inclin=0, u=1.0, wo=0.0):
    base = Image.new('RGB', (W, H))
    im = V.escena_vuelo(base, u, 10, dict(modo=modo, sprite=sprite, avion=avion, esc=esc, inclin=inclin, fi=0.0, whiteout=wo, rec=' '))
    return ImageEnhance.Contrast(im).enhance(1.15).convert('RGB')


def rec(im):
    ImageDraw.Draw(im).text((W - 24, H - 20), 'RECREACIÓN', font=ImageFont.truetype(FB, 28), fill=(255, 255, 255), anchor='rb', stroke_width=3, stroke_fill=(0, 0, 0))


def easyjet(out):
    im = escena('oceano', 'a319', (0.5, 0.55, 0.5, 0.55), 1.6, -4)
    d = ImageDraw.Draw(im)
    d.ellipse((600, 720, 960, 900), outline=(0, 0, 0), width=22); d.ellipse((600, 720, 960, 900), outline=(235, 20, 20), width=12)
    flecha(d, (260, 1060), (600, 880))
    texto(im, 'NO', 'BAJARON', (255, 221, 0)); rec(im)
    im.resize((1280, 720), Image.LANCZOS).save(os.path.join(out, 'easyjet_A_no-bajaron.jpg'), quality=92)
    im = escena('despegue', 'a319', (0.5, 0.52, 0.5, 0.52), 1.5, -2, u=2.0)
    d = ImageDraw.Draw(im, 'RGBA')
    for i in range(16):
        y = random.Random(i).uniform(300, 900); x = random.Random(i + 50).uniform(0, 600)
        d.line([(x, y), (x + 380, y)], fill=(255, 255, 255, 140), width=6)
    for i in range(3):
        bx, by = 1300 + i * 190, 930
        d.rounded_rectangle([bx, by, bx + 160, by + 70], 10, fill=(230, 50, 30, 255))
        d.ellipse([bx + 60, by - 26, bx + 100, by + 6], fill=(80, 160, 255, 255))
    texto(im, 'SIN', 'FLAPS', (255, 221, 0)); rec(im)
    im.resize((1280, 720), Image.LANCZOS).save(os.path.join(out, 'easyjet_B_sin-flaps.jpg'), quality=92)


def a220(out):
    im = escena('despegue', 'a220', (0.5, 0.56, 0.5, 0.56), 1.6, 0, u=0.2)
    d = ImageDraw.Draw(im, 'RGBA')
    F = ImageFont.truetype(J.B6B, 62)
    for i, ln in enumerate(['if (n1 > esperado) marcar()', 'if (marcado && ruedas)', '    apagar_motor(1)', '    apagar_motor(2)']):
        d.text((900 + (i % 2) * 50, 230 + i * 82), ln, font=F, fill=(255, 50, 50, 235), stroke_width=3, stroke_fill=(40, 0, 0))
    texto(im, 'NO FUE EL', 'PILOTO', (255, 64, 64)); rec(im)
    im.resize((1280, 720), Image.LANCZOS).save(os.path.join(out, 'a220_A_no-fue-el-piloto.jpg'), quality=92)
    base = Image.new('RGB', (W, H))
    im = T.n1(base, 3.0, 10, dict(fase='toma', t0=0.1)).convert('RGB')
    im = im.crop((160, 200, W - 160, H - 60)).resize((W, H))
    texto(im, '', 'APAGADOS', (255, 64, 64), size=190); rec(im)
    im.resize((1280, 720), Image.LANCZOS).save(os.path.join(out, 'a220_B_apagados.jpg'), quality=92)


def v2(out_easy, out_a220):
    """Variantes del 20/12 (alerta 6 h de Jager): A/B con promesas distintas y 3 palabras como máximo."""
    base = Image.new('RGB', (W, H))
    im = T.pistas(base, 1.4, 10, dict(fase='eleccion')).convert('RGB')
    d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 230], fill=(8, 20, 34)); d.rectangle([0, 860, W, H], fill=(8, 20, 34))
    texto(im, '¿PISTA', 'CORTA?', (255, 190, 60), size=170); rec(im)
    im.resize((1280, 720), Image.LANCZOS).save(os.path.join(out_easy, 'easyjet_B_pista-corta.jpg'), quality=92)
    im = T.redundancia(base, 3.0, 10, dict(titulo=' ')).convert('RGB')
    d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 240], fill=(8, 20, 34))
    texto(im, 'DOS', 'A LA VEZ', (255, 64, 64), size=170); rec(im)
    im.resize((1280, 720), Image.LANCZOS).save(os.path.join(out_a220, 'a220_B_dos-a-la-vez.jpg'), quality=92)


if __name__ == '__main__':
    if sys.argv[1] == 'v2':
        v2(sys.argv[2], sys.argv[3])
    else:
        {'easyjet': easyjet, 'a220': a220}[sys.argv[1]](sys.argv[2])
