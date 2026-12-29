"""Prueba de lectura en móvil: nuestras 3 maquetas a 168 px de ancho junto a 5 miniaturas del tablero de competencia
(recortadas de ESTUDIO/REFERENCIAS_TANDA2/*.jpg, celdas de 320x180). Salida: hoja a tamaño real (1x) y ampliada x3 sin suavizado.
Uso: python3 prueba_168.py tablero.jpg "f,c;f,c;..." "tit1|tit2|..." salida_base nuestra1.jpg "titulo1" nuestra2.jpg "titulo2" ..."""
import sys
from PIL import Image, ImageDraw, ImageFont
F = ImageFont.truetype('/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/BarlowCondensed-SemiBold.ttf', 11)
tab, celdas, tits, base = sys.argv[1], sys.argv[2], sys.argv[3].split('|'), sys.argv[4]
nuestras = list(zip(sys.argv[5::2], sys.argv[6::2]))
T = Image.open(tab).convert('RGB'); tiles = []
for (rc, t) in zip(celdas.split(';'), tits):
    r, c = map(int, rc.split(',')); tiles.append((T.crop((c * 320, r * 240, c * 320 + 320, r * 240 + 180)), t, False))
for p, t in nuestras: tiles.append((Image.open(p).convert('RGB'), t, True))
# orden: competidor, nuestra, competidor… (como un feed mezclado)
comp = [x for x in tiles if not x[2]]; nos = [x for x in tiles if x[2]]; orden = []
while comp or nos:
    if comp: orden.append(comp.pop(0))
    if nos: orden.append(nos.pop(0))
tw, th, cols = 168, 95, 4; ch = th + 34
hoja = Image.new('RGB', (cols * (tw + 12) + 12, ((len(orden) + cols - 1) // cols) * (ch + 10) + 10), (15, 15, 15)); d = ImageDraw.Draw(hoja)
for i, (im, t, es) in enumerate(orden):
    x = 12 + (i % cols) * (tw + 12); y = 10 + (i // cols) * (ch + 10)
    hoja.paste(im.resize((tw, th), Image.LANCZOS), (x, y))
    if es: d.rectangle([x - 3, y - 3, x + tw + 2, y + th + 2], outline=(255, 210, 0), width=2)
    # título en dos líneas como en el feed
    pal = t.split(); l1 = ''; l2 = ''
    for w in pal:
        if F.getlength(l1 + ' ' + w) < tw and not l2: l1 = (l1 + ' ' + w).strip()
        else: l2 = (l2 + ' ' + w).strip()
    if F.getlength(l2) > tw:
        while F.getlength(l2 + '…') > tw: l2 = l2[:-1]
        l2 += '…'
    d.text((x, y + th + 4), l1, font=F, fill=(240, 240, 240)); d.text((x, y + th + 17), l2, font=F, fill=(240, 240, 240))
hoja.save(base + '_1x.png'); hoja.resize((hoja.width * 3, hoja.height * 3), Image.NEAREST).save(base + '_x3.png'); print('ok', base)
