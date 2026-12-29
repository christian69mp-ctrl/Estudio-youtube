"""Miniatura A de Haneda desde el plano 3D n.º 1 (ventanilla con fuego, Blender): «10 MINUTOS» en el tercio derecho + «RECREACIÓN».
Dato: el comandante sale el último unos 10 min después de pararse el avión (JTSB p. 132). Imagen sintética → rotulada RECREACIÓN.
Uso: python3 mini_a3d.py fotograma.jpg [salida.jpg]"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

src = sys.argv[1]
dst_dir = os.path.dirname(os.path.abspath(__file__))
SAL = sys.argv[2] if len(sys.argv) > 2 else os.path.join(dst_dir, 'A_10_MINUTOS_3D.jpg')
FB = '/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/BarlowCondensed-ExtraBold.ttf'

im = Image.open(src).convert('RGB')
W, H = im.size
# se recorta algo del respaldo (izquierda) para que la ventanilla quede en el centro y el tercio derecho sea pared
cx0 = int(W * 0.1); ch = int((W - cx0) * 9 / 16); cy0 = (H - ch) // 2
im = im.crop((cx0, cy0, W, cy0 + ch)).resize((1920, 1080), Image.LANCZOS)
im = ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.12)).enhance(1.08).convert('RGBA')
d = ImageDraw.Draw(im); ft = ImageFont.truetype(FB, 330); ft2 = ImageFont.truetype(FB, 185)
x0 = 1880
for txt, fo, col, y in (('10', ft, (255, 255, 255), 190), ('MINUTOS', ft2, (255, 176, 30), 575)):
    w = d.textlength(txt, font=fo); x = x0 - w
    sh = Image.new('RGBA', im.size); ImageDraw.Draw(sh).text((x + 10, y + 12), txt, font=fo, fill=(0, 0, 0, 240))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    d = ImageDraw.Draw(im); d.text((x, y), txt, font=fo, fill=col)
fo = ImageFont.truetype(FB, 40)
d.rectangle([40, 34, 60 + d.textlength('RECREACIÓN', font=fo) + 20, 92], fill=(6, 14, 24, 200))
d.text((60, 40), 'RECREACIÓN', font=fo, fill=(255, 255, 255, 235))
out = im.convert('RGB').resize((1280, 720), Image.LANCZOS)
out.save(SAL, quality=93)
out.resize((320, 180), Image.LANCZOS).save(SAL.replace('.jpg', '_movil.jpg'))
print('ok', SAL)
