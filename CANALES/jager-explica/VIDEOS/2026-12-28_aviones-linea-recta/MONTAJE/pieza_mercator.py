"""Pieza MERCATOR 1569: el retrato real de Gerardus Mercator que reproduce el manual del USGS (Snyder 1987, fig. 7, pág. 39;
publicación del Gobierno de EE. UU., dominio público) y una ficha con los datos de S-p.38: 1569 · ~1,3 × 2 m (Snyder p. 38; se quita «21 hojas»: las fuentes no coinciden) · «para uso de navegantes».
Uso: python3 pieza_mercator.py pagina_51.png SALIDA.png"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
W, H = 1920, 1080
FB = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/fuentes/Fredoka-Bold.ttf'
pag = Image.open(sys.argv[1]).convert('RGB'); k = pag.width / 1734                       # coordenadas medidas sobre la página a 1734 px de ancho
ret = pag.crop((int(312 * k), int(180 * k), int(1278 * k), int(1438 * k)))
ret = ImageOps.colorize(ret.convert('L'), black=(40, 28, 18), white=(246, 236, 214))     # tono de grabado antiguo
lienzo = Image.new('RGB', (W, H), (246, 236, 214)); h = H - 120; r = ret.resize((int(ret.width * h / ret.height), h), Image.LANCZOS)
lienzo.paste(r, (110, 60)); d = ImageDraw.Draw(lienzo); d.rectangle((110, 60, 110 + r.width, 60 + h), outline=(40, 28, 18), width=6)
x = 110 + r.width + 90; f = lambda t: ImageFont.truetype(FB, t)
d.text((x, 120), 'GERARDUS', font=f(64), fill=(40, 28, 18)); d.text((x, 190), 'MERCATOR', font=f(110), fill=(180, 40, 30))
d.text((x, 320), '1512-1594', font=f(48), fill=(90, 70, 50))
for i, (a, b) in enumerate([('1569', 'su mapa del mundo'), ('Enorme', 'unos 1,3 × 2 m'), ('Para uso de', 'navegantes')]):
    y = 450 + i * 160; d.rounded_rectangle((x, y, W - 90, y + 130), 22, fill=(255, 212, 0)); d.text((x + 30, y + 14), a, font=f(58), fill=(20, 20, 20)); d.text((x + 30, y + 80), b, font=f(36), fill=(60, 50, 30))
d.text((x, H - 70), 'Retrato: Snyder, USGS (1987), fig. 7 · dominio público', font=f(26), fill=(90, 70, 50))
lienzo.save(sys.argv[2]); print('ok', sys.argv[2])
