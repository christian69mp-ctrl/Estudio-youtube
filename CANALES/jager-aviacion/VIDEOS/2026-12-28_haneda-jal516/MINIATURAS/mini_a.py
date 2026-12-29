"""Miniatura A de Haneda (plan B, 29/12, sin foto de Commons): fuego visto por la ventanilla desde dentro + «10 MINUTOS».
Composición propia → rotulada RECREACIÓN. Dato: el comandante sale el último ~10 min tras pararse el avión (JTSB p. 132). 1280x720."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
M_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'MONTAJE')
sys.path.insert(0, M_DIR); os.chdir(M_DIR)
import montaje_haneda as M
F, total = M.PL.filas(); f = F[0]
src, _ = M.fuente_fila(f, {}, 1, 0.0, f['dur'])
T_FUEGO = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5
BRILLO = float(sys.argv[2]) if len(sys.argv) > 2 else 1.25
img = M.efecto(1, src(0.15, 0.5), T_FUEGO, f['dur']) * BRILLO
im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert('RGBA')
FB = '/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/BarlowCondensed-ExtraBold.ttf'
# v2.2b: sin silueta (parecía hecha a mano); la ventanilla se amplía para ocupar ~2/3 del plano
im = im.crop((470, 0, 470 + 1300, 731)).resize((1920, 1080), Image.LANCZOS)
d = ImageDraw.Draw(im); ft = ImageFont.truetype(FB, 330); ft2 = ImageFont.truetype(FB, 230)
x0 = 1880
for txt, fo, col, y in (('10', ft, (255, 255, 255), 170), ('MINUTOS', ft2, (255, 176, 30), 560)):
    w = d.textlength(txt, font=fo); x = x0 - w
    sh = Image.new('RGBA', im.size); ImageDraw.Draw(sh).text((x + 10, y + 12), txt, font=fo, fill=(0, 0, 0, 235)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    d = ImageDraw.Draw(im); d.text((x, y), txt, font=fo, fill=col)
fo = ImageFont.truetype(FB, 40); d.rectangle([40, 34, 60 + d.textlength('RECREACIÓN', font=fo) + 20, 92], fill=(6, 14, 24, 200)); d.text((60, 40), 'RECREACIÓN', font=fo, fill=(255, 255, 255, 235))
out = im.convert('RGB').resize((1280, 720), Image.LANCZOS)
dst = os.path.join(os.path.dirname(os.path.abspath(__file__)))
SAL = sys.argv[3] if len(sys.argv) > 3 else os.path.join(dst, 'A_10_MINUTOS.jpg')
out.save(SAL, quality=93)
if len(sys.argv) <= 3: out.resize((320, 180), Image.LANCZOS).save(os.path.join(dst, 'A_movil.jpg'))
print('ok')
