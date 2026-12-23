"""Miniatura B en 3D (D-ESTUDIO-043): el grano a punto de reventar, render del mundo cocina3d (mini3d.js) + manómetro y 2 palabras."""
import sys; sys.path.insert(0, '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/anim')
from cuaderno import *
from PIL import Image, ImageDraw, ImageEnhance
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB').resize((1280, 720), Image.LANCZOS); im = ImageEnhance.Contrast(im).enhance(1.12).convert('RGBA')
d = ImageDraw.Draw(im)
manometro(d, 1080, 470, 150, 9, 10, 'atm', FB(34), FB(64))
pill(im, '¡VA A REVENTAR!', 440, 30, FB(80), CORAL, BLANCO, rot=-3)
d.text((1150, 690), 'Recreación', font=FB(20), fill=(255, 255, 255, 200))
im.convert('RGB').save(out, quality=93)
