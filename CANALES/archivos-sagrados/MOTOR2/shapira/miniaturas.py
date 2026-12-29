"""Miniaturas A/B del Shapira (28/12, nota de Operaciones): A = Moisés de Rembrandt + 1.000.000 LIBRAS + la tira (50 % mayor, filo ámbar);
B = la tira real (15 % más clara) + ¿FALSO?, sin el «1883». 1280×720. Fuentes: Rembrandt (DP, Gemäldegalerie Berlín); Dersh1.png (I. Dershowitz, CC BY 4.0)."""
import os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R
OUT = '/home/user/Estudio-youtube/CANALES/archivos-sagrados/VIDEOS/2026-12-28_pergamino-shapira/miniaturas'
W, H = 1280, 720; AMB = (242, 196, 109)
FG = R.FG

def texto(im, xy, txt, size, fill=AMB, anchor='la'):
    f = R.F(FG, size); m = Image.new('L', im.size, 0); ImageDraw.Draw(m).text((xy[0] + 6, xy[1] + 8), txt, font=f, anchor=anchor, fill=230, stroke_width=8, stroke_fill=230)
    im.paste((0, 0, 0), (0, 0), m.filter(ImageFilter.GaussianBlur(9)))
    ImageDraw.Draw(im).text(xy, txt, font=f, fill=fill, anchor=anchor, stroke_width=4, stroke_fill=(20, 10, 4))

def tira(brillo=1.0):
    c, _ = R.fuente('foto_tira1.jpg'); c = c.resize((int(c.width * 0.62), int(c.height * 0.62)), Image.LANCZOS)
    return ImageEnhance.Brightness(c).enhance(brillo)

def etiqueta(im, x, y, anchor='la'):
    """«REPRODUCCIÓN» sobre la tira (laboratorio de paquetes, 29/12): no es una foto verificada de 1883"""
    f = R.F(R.FB, 30); d = ImageDraw.Draw(im, 'RGBA'); tw = d.textlength('REPRODUCCIÓN', font=f)
    if anchor == 'ra': x -= tw + 20
    d.rounded_rectangle((x, y, x + tw + 20, y + 40), 6, fill=(12, 8, 4, 200)); d.text((x + 10, y + 20), 'REPRODUCCIÓN', font=f, fill=(245, 236, 216), anchor='lm')

def mini_a(lineas=('1.000.000', 'LIBRAS')):
    r = Image.open(f'{R.IMG}/rembrandt_moises.jpg').convert('RGB')
    im = ImageOps.fit(r, (W, H), Image.LANCZOS, centering=(0.5, 0.36))
    im = ImageEnhance.Contrast(im).enhance(1.08)
    v = Image.new('L', (W, H), 0); ImageDraw.Draw(v).ellipse((-W * 0.1, -H * 0.3, W * 1.25, H * 1.3), fill=255)
    im = Image.composite(im, ImageEnhance.Brightness(im).enhance(0.35), v.filter(ImageFilter.GaussianBlur(120)))
    t = tira(1.15); tw = int(330 * 1.5); t = ImageOps.fit(t, (tw, int(tw * 0.42)), Image.LANCZOS, centering=(0.45, 0.5))
    x0, y0 = 26, H - t.height - 26
    sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rectangle((x0 + 10, y0 + 14, x0 + tw + 10, y0 + t.height + 14), fill=210); im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
    im.paste(t, (x0, y0)); ImageDraw.Draw(im).rectangle((x0 - 2, y0 - 2, x0 + tw + 1, y0 + t.height + 1), outline=AMB, width=6)
    etiqueta(im, x0 + tw - 10, y0 + 10, 'ra')
    texto(im, (24, 26), lineas[0], 118); texto(im, (24, 150), lineas[1], 118)
    return im

def mini_b():
    t = tira(1.15); im = ImageOps.fit(t, (W, H), Image.LANCZOS, centering=(0.42, 0.5))
    texto(im, (W - 40, 30), '¿FALSO?', 170, anchor='ra'); etiqueta(im, 30, H - 70)
    return im

if __name__ == '__main__':
    a, b = mini_a(), mini_b()
    for n in os.listdir(OUT):
        if n.endswith('.png'): os.remove(f'{OUT}/{n}')
    mini_a(('DE 1.000.000 £', 'A 10 £')).save(f'{OUT}/PROPUESTA_A_moises_millon_a_10.png')   # propuesta del laboratorio de paquetes (decide Christian)
    a.save(f'{OUT}/A_moises_millon.png'); b.save(f'{OUT}/B_falso_tira_real.png')
    c = Image.new('RGB', (2 * 360 + 60, 240), (249, 249, 249)); c.paste(a.resize((360, 202)), (20, 20)); c.paste(b.resize((360, 202)), (400, 20))
    ImageDraw.Draw(c).text((20, 228), 'A · Moisés + 1.000.000 LIBRAS (recomendada)        B · ¿FALSO? sobre la tira real', font=R.F(R.FB, 20), fill=(30, 30, 30), anchor='ls')
    c.save(f'{OUT}/comparacion_movil.jpg', quality=90); print('ok')
