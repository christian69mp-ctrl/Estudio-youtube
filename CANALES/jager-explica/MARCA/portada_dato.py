"""Portada limpia 9:16 (1–3 palabras) para «Dato absurdo». Uso: python3 portada_dato.py fotograma.jpg salida.jpg 'LÍNEA1|LÍNEA2' [amarillo|azul]"""
import sys, os
from PIL import Image, ImageDraw, ImageEnhance
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'anim'))
from cuaderno import FB
src, out, txt = sys.argv[1:4]; col = {'amarillo': (255, 212, 0), 'azul': (120, 190, 255)}[sys.argv[4] if len(sys.argv) > 4 else 'amarillo']
im = ImageEnhance.Contrast(Image.open(src).convert('RGB').resize((1080, 1920))).enhance(1.12); d = ImageDraw.Draw(im)
lineas = txt.split('|'); y = 330
for i, s in enumerate(lineas):
    t = 230; f = FB(t)
    while d.textlength(s, font=f) > 980: t -= 8; f = FB(t)
    w = d.textlength(s, font=f); d.text(((1080 - w) / 2, y), s, font=f, fill=(255, 255, 255) if i == 0 and len(lineas) > 1 else col, stroke_width=16, stroke_fill=(0, 0, 0)); y += t + 30
im.save(out, quality=92); print(out)
