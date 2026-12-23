"""Miniaturas «que convierten» de HistoriasProhibidas (D-ESTUDIO-044/045), según el patrón del top 10 de true crime español.

Patrón aplicado (ver CANALES/jager-crime/ESTILO.md, «Patrón de miniaturas»), sin caras reales:
  - foto a sangre, nítida y con color (no sepia plano): contraste alto, sombras frías y luces cálidas, viñeta fuerte;
  - un objeto o lugar clave grande, rodeado con un círculo a pluma en rojo lacre (el «detalle señalado»);
  - texto enorme abajo, ≤ 3 palabras, EB Garamond ExtraBold en hueso con contorno negro grueso y la palabra clave en lacre;
  - sello de serie arriba a la izquierda («LA ESPAÑA MALDITA»), como el número de episodio de los canales grandes.
Uso: python3 miniatura_hp3.py foto.jpg salida.jpg "LINEA 1|LINEA 2" palabra_roja cx,cy,r [recorte x0,y0,x1,y1|-] [serie] [--arriba]
"""
import sys, os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fuentes')
G = lambda s: ImageFont.truetype(os.path.join(FD, 'EBGaramond-ExtraBold.ttf'), s)
E = lambda s: ImageFont.truetype(os.path.join(FD, 'SpecialElite-Regular.ttf'), s)
HUESO = (244, 236, 218); LACRE = (205, 32, 28); W, H = 1280, 720


def grado(im):
    a = np.asarray(im).astype(np.float32) / 255
    y = a.mean(-1, keepdims=True)
    frio = np.array([0.80, 0.95, 1.10]); calido = np.array([1.12, 1.0, 0.82])
    a = a * (frio * (1 - y) + calido * y)                          # sombras frías, luces cálidas
    a = np.clip((a - 0.5) * 1.28 + 0.52, 0, 1)                     # contraste
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= np.clip(1.15 - 0.55 * r ** 1.6, 0.25, 1)[..., None]       # viñeta
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def circulo(d, cx, cy, r):
    pts = []
    for i in range(70):
        ang = -0.4 + 2.15 * math.pi * i / 69
        rr = r * (1 + 0.06 * math.sin(i * 0.7))
        pts.append((cx + rr * 1.15 * math.cos(ang), cy + rr * 0.85 * math.sin(ang)))
    for w, col in ((16, (0, 0, 0, 120)), (10, LACRE + (255,))):
        d.line(pts, fill=col, width=w, joint='curve')


def texto(d, lineas, roja, arriba=False):
    y = H - 40
    if arriba:
        y = 96 + sum(int(max(60, min(200, 200)) * 0.98) for _ in lineas)
    for ln in reversed(lineas):
        size = 200
        while G(size).getlength(ln) > W - 90 and size > 60:
            size -= 6
        ft = G(size); y -= int(size * 0.98)
        x = 48
        for pal in ln.split(' '):
            col = LACRE if pal.strip('.,…¿?¡!').upper() == roja.upper() else HUESO
            d.text((x, y), pal, font=ft, fill=col, stroke_width=max(6, size // 18), stroke_fill=(0, 0, 0))
            x += ft.getlength(pal + ' ')


def hacer(foto, salida, lineas, roja, circ=None, recorte=None, serie='LA ESPAÑA MALDITA', arriba=False):
    im = Image.open(foto).convert('RGB')
    if recorte:
        im = im.crop(recorte)
    s = max(W / im.width, H / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x0 = (im.width - W) // 2; y0 = (im.height - H) // 2; im = im.crop((x0, y0, x0 + W, y0 + H))
    im = ImageEnhance.Sharpness(im).enhance(1.3)
    im = grado(im)
    a = np.asarray(im).astype(np.float32)
    if arriba:
        a[:int(H * 0.45)] *= np.linspace(0.55, 1, int(H * 0.45))[:, None, None]
    else:
        a[int(H * 0.55):] *= np.linspace(1, 0.55, H - int(H * 0.55))[:, None, None]
    im = Image.fromarray(a.astype(np.uint8)).convert('RGBA')
    d = ImageDraw.Draw(im)
    if circ:
        circulo(d, *circ)
    if serie:
        ft = E(30); w = ft.getlength(serie) + 40
        d.rectangle([28, 26, 28 + w, 78], fill=LACRE + (235,)); d.text((48, 52), serie, font=ft, fill=HUESO, anchor='lm')
    texto(d, lineas, roja, arriba)
    im.convert('RGB').save(salida, quality=92)
    return salida


if __name__ == '__main__':
    a = sys.argv[1:]
    circ = tuple(int(v) for v in a[4].split(',')) if len(a) > 4 and a[4] != '-' else None
    rec = tuple(int(v) for v in a[5].split(',')) if len(a) > 5 and a[5] != '-' else None
    print(hacer(a[0], a[1], a[2].split('|'), a[3], circ, rec, a[6] if len(a) > 6 else 'LA ESPAÑA MALDITA', '--arriba' in a))
