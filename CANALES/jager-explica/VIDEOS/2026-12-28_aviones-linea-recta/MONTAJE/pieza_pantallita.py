"""Pieza PANTALLITA (gancho, frase 2): la pantalla genérica del respaldo de un asiento con el mapa de la ruta curva.
Sin aerolínea, marca ni logotipo (separación de canales; condición de Operaciones). Es una RECREACIÓN (lleva el rótulo en el montaje).
El mapa es el primer fotograma (miniatura A sin texto). Uso: python3 pieza_pantallita.py primer_fotograma.jpg SALIDA.png"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1920, 1080
FB = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/fuentes/Fredoka-Bold.ttf'
mapa = Image.open(sys.argv[1]).convert('RGB')
# respaldo del asiento: tela gris azulada con degradado y una costura
g = np.linspace(0, 1, H)[:, None, None]
fondo = Image.fromarray((np.array([58, 66, 84]) * (1 - g) + np.array([30, 34, 46]) * g).astype(np.uint8).repeat(W, 1))
ruido = Image.effect_noise((W, H), 18).convert('RGB'); fondo = Image.blend(fondo, ruido, 0.05)
d = ImageDraw.Draw(fondo)
d.line([(0, 70), (W, 70)], fill=(80, 90, 110), width=4); d.line([(0, H - 70), (W, H - 70)], fill=(80, 90, 110), width=4)
# carcasa de la pantalla
x0, y0, sw, sh = 300, 150, 1320, 780
sombra = Image.new('L', (W, H), 0); ImageDraw.Draw(sombra).rounded_rectangle((x0 + 10, y0 + 24, x0 + sw + 10, y0 + sh + 24), 40, fill=160)
fondo.paste((5, 5, 8), (0, 0), sombra.filter(ImageFilter.GaussianBlur(22)))
d = ImageDraw.Draw(fondo); d.rounded_rectangle((x0, y0, x0 + sw, y0 + sh), 40, fill=(12, 13, 16))
px0, py0, pw, ph = x0 + 40, y0 + 40, sw - 80, sh - 80
pant = mapa.resize((pw, int(pw * mapa.height / mapa.width)), Image.LANCZOS).crop((0, 0, pw, ph))
pant = Image.blend(pant, Image.new('RGB', pant.size, (0, 10, 30)), 0.12)          # un punto más oscura: brillo de pantalla
fondo.paste(pant, (px0, py0))
d = ImageDraw.Draw(fondo)
d.rectangle((px0, py0, px0 + pw, py0 + 70), fill=(10, 14, 24))                    # barra de información genérica, sin marca
d.text((px0 + 30, py0 + 12), 'DE MADRID A TOKIO', font=ImageFont.truetype(FB, 40), fill=(255, 255, 255))
# reflejo suave en el cristal
ref = Image.new('L', (pw, ph), 0); dr = ImageDraw.Draw(ref); dr.polygon([(0, 0), (pw * 0.35, 0), (pw * 0.15, ph), (0, ph)], fill=26)
fondo.paste((255, 255, 255), (px0, py0), ref)
fondo.save(sys.argv[2]); print('ok', sys.argv[2])
