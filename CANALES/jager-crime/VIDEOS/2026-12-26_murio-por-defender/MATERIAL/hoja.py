import json, os, sys
from PIL import Image, ImageDraw, ImageFont
V = os.path.dirname(os.path.abspath(__file__)); c = json.load(open(os.path.join(V, 'catalogo.json')))
F = ImageFont.truetype('/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/CourierPrime-Bold.ttf', 18)
items = []
for x in c:
    p = os.path.join(V, 'fotos', x['id'] + '.jpg') if x['tipo'] == 'foto' else os.path.join(V, 'clips', x['id'], 'f_0030.jpg')
    if os.path.exists(p): items.append((x['id'] + ' ' + x['temas'][0], p))
n = 30; out = sys.argv[1]
for k in range(0, len(items), n):
    s = Image.new('RGB', (6 * 320, 5 * 200), 'black'); d = ImageDraw.Draw(s)
    for j, (lab, p) in enumerate(items[k:k + n]):
        im = Image.open(p).convert('RGB'); im.thumbnail((320, 180)); x, y = (j % 6) * 320, (j // 6) * 200
        s.paste(im, (x, y)); d.text((x + 3, y + 180), lab, font=F, fill='yellow')
    s.save(f'{out}/hoja_{k//n}.jpg', quality=80)
print(len(items))
