"""Hoja 3D v2 (Jubany): 4 planos + maqueta de miniatura A con «ADN: ¿BASTA?» y prueba de lectura a 168 px."""
import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, '..', 'MATERIAL', '3d')
F = os.path.join(D, *(['..'] * 5), 'ESTUDIO', 'herramientas', 'video', 'fuentes', 'BarlowCondensed-ExtraBold.ttf')
mini = Image.open(os.path.join(M, '00_jersey_bolsa', 'miniatura_1280.png')).convert('RGB'); d = ImageDraw.Draw(mini)
f = ImageFont.truetype(F, 150)
for i, (t, c) in enumerate((('ADN:', (240, 236, 228)), ('¿BASTA?', (214, 40, 30)))):
    w = d.textlength(t, font=f); d.text((1225 - w, 170 + i * 165), t, font=f, fill=c)   # v3: 20-25 px más lejos del haz
d.text((1110, 680), 'RECREACIÓN', font=ImageFont.truetype(F, 30), fill=(170, 165, 158))
mini.save(os.path.join(M, '00_jersey_bolsa', 'miniatura_maqueta_texto.png'))
pan = [('00 jersey · plano', '00_jersey_bolsa/plano_1920.png'), ('00 miniatura A (maqueta con texto)', None),
       ('03 regalos · plano', '03_regalos/plano_1920.png'), ('57 laboratorio · detalle', '57_laboratorio/detalle_1920.png')]
W, H = 960, 540; hoja = Image.new('RGB', (W * 2, H * 2 + 140), (14, 13, 12)); dh = ImageDraw.Draw(hoja); fl = ImageFont.truetype(F, 26)
for k, (nom, ruta) in enumerate(pan):
    im = mini if ruta is None else Image.open(os.path.join(M, ruta)).convert('RGB')
    x, y = (k % 2) * W, (k // 2) * H; hoja.paste(im.resize((W, H)), (x, y)); dh.text((x + 10, y + 6), nom, font=fl, fill=(255, 90, 80))
y0 = H * 2 + 20
for j, ancho in enumerate((168, 246)):
    p = mini.resize((ancho, ancho * 9 // 16)); hoja.paste(p, (20 + j * 300, y0))
dh.text((600, y0 + 30), 'Miniatura a 168 px y 246 px (lista y portada de YouTube en móvil)', font=fl, fill=(200, 196, 190))
hoja.save(os.path.join(D, 'hoja_3d_v2.jpg'), quality=88); print('ok')
