"""Pieza MAPA 1569: el mapamundi real de Mercator (1569, dominio público, Wikimedia Commons; MATERIAL/commons/) con marco,
al ~68 % del ancho (la imagen es de 1158×737: no va a sangre), sobre papel. Crédito en pantalla según Operaciones.
Uso: python3 pieza_mapa_1569.py Mercator_1569.png SALIDA.png"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1920, 1080
FB = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/fuentes/Fredoka-Bold.ttf'
m = Image.open(sys.argv[1]).convert('RGB'); w = int(W * 0.68); h = int(w * m.height / m.width); m = m.resize((w, h), Image.LANCZOS)
fondo = Image.new('RGB', (W, H), (232, 220, 194)); x, y = (W - w) // 2, 70
sombra = Image.new('L', (W, H), 0); ImageDraw.Draw(sombra).rectangle((x + 14, y + 18, x + w + 14, y + h + 18), fill=140)
fondo.paste((90, 70, 45), (0, 0), sombra.filter(ImageFilter.GaussianBlur(18)))
d = ImageDraw.Draw(fondo); d.rectangle((x - 18, y - 18, x + w + 18, y + h + 18), fill=(70, 45, 25)); d.rectangle((x - 8, y - 8, x + w + 8, y + h + 8), fill=(200, 165, 90))
fondo.paste(m, (x, y)); f = ImageFont.truetype(FB, 34)
d.text((W // 2, y + h + 70), 'Gerardus Mercator, 1569 · Dominio público · Wikimedia Commons', font=f, fill=(60, 45, 30), anchor='mm')
fondo.save(sys.argv[2]); print('ok', sys.argv[2], w, h)
