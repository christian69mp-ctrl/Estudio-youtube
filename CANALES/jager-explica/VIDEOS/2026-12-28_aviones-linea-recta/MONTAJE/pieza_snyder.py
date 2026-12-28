"""Pieza SNYDER: la página real del manual del USGS (Snyder, «Map Projections—A Working Manual», USGS Professional Paper 1395, 1987;
dominio público) con la frase citada subrayada en amarillo. Busca las palabras en la propia capa de texto del PDF (pdftotext -bbox).
Uso: python3 pieza_snyder.py snyder.pdf PAGINA_PDF 'palabra_inicial' N_PALABRAS 'pie' SALIDA.png"""
import sys, re, subprocess, tempfile, os
from PIL import Image, ImageDraw, ImageFont
pdf, pag, ini, n, pie, sal = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), sys.argv[5], sys.argv[6]
W, H, DPI = 1920, 1080, 200
FB = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/fuentes/Fredoka-Bold.ttf'
tmp = tempfile.mkdtemp()
subprocess.run(['pdftoppm', '-f', str(pag), '-l', str(pag), '-r', str(DPI), '-png', pdf, os.path.join(tmp, 'p')], check=True)
subprocess.run(['pdftotext', '-f', str(pag), '-l', str(pag), '-bbox', pdf, os.path.join(tmp, 'b.html')], check=True)
h = open(os.path.join(tmp, 'b.html')).read()
ws = [(float(a), float(b), float(c), float(d_), t) for a, b, c, d_, t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', h)]
i0 = next(i for i, w in enumerate(ws) if w[4].startswith(ini)); sel = ws[i0:i0 + n]
k = DPI / 72; img = Image.open([os.path.join(tmp, f) for f in os.listdir(tmp) if f.endswith('.png')][0]).convert('RGB')
lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
for x0, y0, x1, y1, _ in sel: dl.rectangle((x0 * k - 4, y0 * k - 3, x1 * k + 4, y1 * k + 5), fill=(255, 220, 0, 120))
img = Image.alpha_composite(img.convert('RGBA'), lay).convert('RGB')
cy = (min(w[1] for w in sel) + max(w[3] for w in sel)) / 2 * k              # recorte centrado en la cita
alto = 300 * k / 2.78; recorte = img.crop((0, max(0, cy - alto), img.width, min(img.height, cy + alto)))
lienzo = Image.new('RGB', (W, H), (245, 238, 220)); escala = min((W - 160) / recorte.width, (H - 220) / recorte.height)
r = recorte.resize((int(recorte.width * escala), int(recorte.height * escala)), Image.LANCZOS)
lienzo.paste(r, ((W - r.width) // 2, 60))
d = ImageDraw.Draw(lienzo); f = ImageFont.truetype(FB, 40)
d.text((W // 2, H - 70), pie, font=f, fill=(40, 40, 40), anchor='mm')
lienzo.save(sal); print('ok', sal, ' '.join(w[4] for w in sel))
