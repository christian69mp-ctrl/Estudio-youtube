"""Miniaturas A/B/C de Erebus (D-MINI-JA: texto arriba, centrado, una línea; D-ESTUDIO-012: prueba A/B).

Uso: python3 miniaturas.py [imagen_base]   (por defecto, el render de MINIATURAS/base_render.jpg si existe;
si no, una foto de Pixabay como maqueta provisional, marcada como tal en el nombre del archivo).
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

AQUI = os.path.dirname(os.path.abspath(__file__)); D = os.path.dirname(AQUI)
FD = os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/fuentes/')
W, H = 1280, 720
VARIANTES = [('A', 'NO LO', 'VIERON', (255, 212, 0)), ('B', 'RUTA', 'CAMBIADA', (255, 64, 64)), ('C', 'TODO', 'BLANCO', (63, 208, 255))]


def hacer(base, salida, w1, w2, col2):
    im = ImageOps.fit(Image.open(base).convert('RGB'), (W, H), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(1.08)
    d = ImageDraw.Draw(im, 'RGBA')
    for y in range(200):        # degradado superior para que el texto se lea
        d.line([(0, y), (W, y)], fill=(6, 14, 24, int(170 * (1 - y / 200))))
    ft = ImageFont.truetype(FD + 'BarlowCondensed-ExtraBold.ttf', 150)
    t = f'{w1} {w2}'; tw = ft.getlength(t)
    if tw > W - 80:
        ft = ImageFont.truetype(FD + 'BarlowCondensed-ExtraBold.ttf', int(150 * (W - 80) / tw)); tw = ft.getlength(t)
    x = (W - tw) / 2; y = 18
    capa = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dc = ImageDraw.Draw(capa)
    dc.text((x, y), w1 + ' ', font=ft, fill=(0, 0, 0, 255), stroke_width=10, stroke_fill=(0, 0, 0, 255))
    dc.text((x + ft.getlength(w1 + ' '), y), w2, font=ft, fill=(0, 0, 0, 255), stroke_width=10, stroke_fill=(0, 0, 0, 255))
    sombra = capa.filter(ImageFilter.GaussianBlur(8))
    im.paste(sombra, (4, 6), sombra)
    d = ImageDraw.Draw(im)
    d.text((x, y), w1 + ' ', font=ft, fill=(255, 255, 255), stroke_width=7, stroke_fill=(0, 0, 0))
    d.text((x + ft.getlength(w1 + ' '), y), w2, font=ft, fill=col2, stroke_width=7, stroke_fill=(0, 0, 0))
    im.save(salida, quality=92)


if __name__ == '__main__':
    base = sys.argv[1] if len(sys.argv) > 1 else os.path.join(D, 'MINIATURAS', 'base_render.jpg')
    maqueta = not os.path.exists(base)
    if maqueta:
        base = os.path.join(D, 'MATERIAL', 'fotos', 'pf7788590.jpg')
    os.makedirs(os.path.join(D, 'MINIATURAS'), exist_ok=True)
    for k, w1, w2, col in VARIANTES:
        nombre = f"mini_{k}_{(w1 + '_' + w2).lower().replace(' ', '_')}{'_MAQUETA' if maqueta else ''}.jpg"
        hacer(base, os.path.join(D, 'MINIATURAS', nombre), w1, w2, col)
        print(nombre)
