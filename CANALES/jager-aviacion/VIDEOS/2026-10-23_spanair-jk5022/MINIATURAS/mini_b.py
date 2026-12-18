"""Miniatura B de Spanair JK5022 a partir de la de Christian (TA-1437): se quita el texto de abajo y se pone «FALTABA ESTO» arriba + flecha al ala."""
import os, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
im = Image.open(os.path.join(D, 'spanair_A_la-alarma-nunca-sono.jpg')).convert('RGB')
W, H = im.size
# 1) tapar el texto de abajo: banda de suelo de y=470..520 estirada y difuminada
banda = im.crop((0, 470, W, 520)).resize((W, H - 470), Image.BILINEAR).filter(ImageFilter.GaussianBlur(14))
mask = Image.new('L', (W, H - 470), 255)
md = ImageDraw.Draw(mask)
for y in range(40):
    md.line([(0, y), (W, y)], fill=int(255 * y / 40))
im.paste(banda, (0, 470), mask)
# oscurecer arriba para el texto
grad = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(grad)
for y in range(200):
    gd.line([(0, y), (W, y)], fill=int(150 * (1 - y / 200)))
im = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), im, grad)
d = ImageDraw.Draw(im)
F = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf', 120)
txt1, txt2 = 'FALTABA ', 'ESTO'
w1 = d.textlength(txt1, font=F); w2 = d.textlength(txt2, font=F)
x = (W - w1 - w2) / 2; y = 12
for t, xx, col in ((txt1, x, (255, 255, 255)), (txt2, x + w1, (255, 221, 0))):
    d.text((xx, y), t, font=F, fill=col, stroke_width=10, stroke_fill=(0, 0, 0))
# 2) flecha roja gruesa hacia el borde del ala (zona marcada en rojo)
def flecha(d, p0, p1, ancho=26, cab=70):
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    base = (p1[0] - cab * math.cos(ang), p1[1] - cab * math.sin(ang))
    for w, c in ((ancho + 14, (0, 0, 0)), (ancho, (235, 20, 20))):
        d.line([p0, base], fill=c, width=w)
        k = cab + (7 if w > ancho else 0)
        pts = [p1 if w == ancho else (p1[0] + 9 * math.cos(ang), p1[1] + 9 * math.sin(ang))]
        for s in (1, -1):
            pts.append((base[0] + s * (k * 0.6) * math.sin(ang) - (7 if w > ancho else 0) * math.cos(ang),
                        base[1] - s * (k * 0.6) * math.cos(ang) - (7 if w > ancho else 0) * math.sin(ang)))
        d.polygon(pts, fill=c)
flecha(d, (560, 610), (770, 400))
# círculo en el ala
d.ellipse((700, 270, 1080, 430), outline=(0, 0, 0), width=16)
d.ellipse((700, 270, 1080, 430), outline=(235, 20, 20), width=9)
im.save(os.path.join(D, 'spanair_B_faltaba-esto.jpg'), quality=92)
print(im.size)
