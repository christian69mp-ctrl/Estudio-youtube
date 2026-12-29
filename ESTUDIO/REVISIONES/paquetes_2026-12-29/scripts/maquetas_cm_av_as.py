"""Laboratorio de paquetes 29/12/2026 · maquetas locales (PIL) de 3 miniaturas por vídeo + prueba de lectura a 168 px.
Sin IA generativa ni servicios de pago. Las maquetas son guías de composición: la imagen final la hace Christian con Gemini.
Uso: python3 ESTUDIO/REVISIONES/paquetes_2026-12-29/scripts/maquetas_cm_av_as.py."""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..'))
OUT = os.path.join(R, 'ESTUDIO/REVISIONES/paquetes_2026-12-29')
SHAP_MP4 = '/tmp/claude-0/s/936823203060/scratchpad/shap/v2.mp4'   # copia de revisión v2 (fuera de git)
F = os.path.join(R, 'ESTUDIO/herramientas/video/fuentes')
ANTON = os.path.join(R, 'ESTUDIO/herramientas/video/montaje/datos/fuentes/Anton-Regular.ttf')
BARLOW = f'{F}/BarlowCondensed-ExtraBold.ttf'; B612 = f'{F}/B612-Bold.ttf'
GARA = f'{F}/EBGaramond-ExtraBold.ttf'; GARA_R = f'{F}/EBGaramond-Bold.ttf'
CMV = os.path.join(R, 'CANALES/codigo-mafia/VIDEOS/2026-12-28_pcc-asalto-clinica-bolivia/MINIATURAS')
AVV = os.path.join(R, 'CANALES/jager-aviacion/VIDEOS/2026-12-28_haneda-jal516')
ASV = os.path.join(R, 'CANALES/archivos-sagrados/VIDEOS/2026-12-28_pergamino-shapira/miniaturas')
REF = os.path.join(R, 'ESTUDIO/REFERENCIAS_TANDA2')
W, H = 1280, 720
random.seed(7); np.random.seed(7)

def font(p, s): return ImageFont.truetype(p, s)

def cover(im, w=W, h=H, cx=0.5, cy=0.5):
    im = im.convert('RGB'); s = max(w / im.width, h / im.height)
    im = im.resize((math.ceil(im.width * s), math.ceil(im.height * s)), Image.LANCZOS)
    x = int((im.width - w) * cx); y = int((im.height - h) * cy)
    return im.crop((x, y, x + w, y + h))

def grain(im, a=10):
    n = np.random.normal(0, a, (im.height, im.width, 1))
    return Image.fromarray(np.clip(np.asarray(im).astype(np.float32) + n, 0, 255).astype(np.uint8))

def vignette(im, k=0.55):
    y, x = np.ogrid[:im.height, :im.width]
    d = np.sqrt(((x - im.width / 2) / (im.width / 2)) ** 2 + ((y - im.height / 2) / (im.height / 2)) ** 2)
    m = np.clip(1 - k * np.clip(d - 0.35, 0, None) ** 1.4, 0, 1)[..., None]
    return Image.fromarray((np.asarray(im).astype(np.float32) * m).astype(np.uint8))

def text(im, xy, s, f, fill, stroke=0, sc=(0, 0, 0), anchor='la', shadow=True, glow=None):
    d = ImageDraw.Draw(im)
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
        ds.text((xy[0] + 6, xy[1] + 8), s, font=f, fill=(0, 0, 0, 200), anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0, 200))
        sh = sh.filter(ImageFilter.GaussianBlur(9)); im.paste(sh, (0, 0), sh)
    if glow:
        gl = Image.new('RGBA', im.size, (0, 0, 0, 0)); dg = ImageDraw.Draw(gl)
        dg.text(xy, s, font=f, fill=glow, anchor=anchor); gl = gl.filter(ImageFilter.GaussianBlur(14)); im.paste(gl, (0, 0), gl)
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sc)
    return d.textbbox(xy, s, font=f, anchor=anchor, stroke_width=stroke)

def ring(im, box, color, w=12, glow=True):
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse(box, outline=color + (255,), width=w)
    if glow:
        g = lay.filter(ImageFilter.GaussianBlur(8)); im.paste(g, (0, 0), g)
    im.paste(lay, (0, 0), lay)

def add_light(im, cx, cy, r, color, a=0.9):
    y, x = np.ogrid[:im.height, :im.width]
    m = np.exp(-(((x - cx) ** 2 + (y - cy) ** 2) / (2 * r * r)))[..., None] * a
    arr = np.asarray(im).astype(np.float32)
    arr = arr + m * np.array(color, np.float32)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

# ---------------------------------------------------------------- Código Mafia
def silueta(d, x, y, h, flip=False, col=(4, 4, 6)):
    """Figura armada esquemática de frente, a contraluz, con el fusil cruzado (sin cara). x,y = pies; h = altura."""
    s = h / 100.0; X = (lambda v: x - v * s) if flip else (lambda v: x + v * s); Y = lambda v: y - v * s
    P = lambda pts: d.polygon([(X(a), Y(b)) for a, b in pts], fill=col)
    d.ellipse([min(X(-6.5), X(6.5)), Y(100), max(X(-6.5), X(6.5)), Y(87)], fill=col)              # cabeza
    P([(-7.5, 93), (7.5, 93), (9, 86), (-9, 86)])                                               # capucha/gorra
    P([(-3, 87.5), (3, 87.5), (3.5, 84), (-3.5, 84)])                                           # cuello
    P([(-14, 84), (14, 84), (16, 80), (13, 56), (11, 50), (-11, 50), (-13, 56), (-16, 80)])     # torso con chaleco
    P([(-16, 80), (-12, 82), (-13, 66), (-6, 58), (-9, 55), (-18, 64)])                          # brazo izq. doblado
    P([(16, 80), (12, 82), (11, 68), (4, 62), (6, 58), (17, 66)])                                # brazo der. doblado
    P([(-17, 52), (-14, 49.5), (18, 82), (15, 84.5)])                                            # fusil en diagonal
    P([(12, 79), (16, 77), (22, 88), (19, 90)])                                                  # cañón
    P([(-2, 63), (2, 61), (4, 54), (0, 55)])                                                     # cargador
    P([(-11, 51), (-1, 51), (-2, 30), (-4, 2), (-10, 0), (-11, 30)])                             # pierna izq.
    P([(1, 51), (11, 51), (11, 30), (10, 4), (4, 1), (2, 30)])                                   # pierna der.
    P([(-12, 2), (-3, 2), (-3, -1), (-13, -1)]); P([(3, 3), (12, 3), (12, -1), (3, -1)])         # botas

def cm_label(im):
    text(im, (22, H - 22), 'RECREACIÓN', font(ANTON, 26), (235, 235, 235), stroke=3, anchor='lb', shadow=False)

def cm_A():
    """CM-A · pasillo de clínica de noche, 4 figuras armadas a contraluz, «30 A POR 1»."""
    im = Image.open(f'{CMV}/BOLIVIA_A4_sin_texto.jpg').convert('RGB').resize((W, H))
    im = ImageEnhance.Brightness(im).enhance(0.9)
    im = add_light(im, 760, 330, 120, (255, 60, 60), 0.6)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for (x, y, h, fl) in [(760, 440, 120, False), (690, 470, 170, True), (850, 500, 215, False), (720, 560, 290, True), (960, 610, 360, False)]:
        silueta(d, x, y, h, fl)
    lay = lay.filter(ImageFilter.GaussianBlur(2.2))
    rim = lay.filter(ImageFilter.GaussianBlur(6)); rr = Image.new('RGBA', im.size, (255, 70, 90, 0)); rr.putalpha(rim.split()[3].point(lambda v: int(v * 0.55)))
    im.paste(rr, (0, 0), rr); im.paste(lay, (0, 0), lay)
    haze = Image.new('RGB', im.size, (150, 50, 90)); im = Image.blend(im, haze, 0.10)
    im = vignette(im, 0.5)
    text(im, (36, 40), '30', font(ANTON, 360), (255, 255, 255), stroke=9)
    text(im, (40, 455), 'A POR 1', font(ANTON, 150), (255, 214, 0), stroke=8)
    cm_label(im); return grain(im, 7)

def cm_B():
    """CM-B · monitor de la habitación, línea del ECG, luz de sirena y la sombra de un arma en la pared: «¿LIBERARLO O CALLARLO?»."""
    im = Image.open(f'{CMV}/BOLIVIA_B3_rescate.jpg').convert('RGB').resize((W, H))
    # quitamos el texto de B3 tapando la franja inferior con un degradado oscuro
    arr = np.asarray(im).astype(np.float32); g = np.clip((np.arange(H) - 330) / 120.0, 0, 1)[:, None, None]
    arr = arr * (1 - 0.985 * g)
    arr[:, :, :] = arr; arr[380:, 380:1100] *= 0.15; im = Image.fromarray(arr.astype(np.uint8))
    im = add_light(im, 1150, 120, 260, (40, 70, 255), 0.75); im = add_light(im, 80, 120, 230, (255, 40, 40), 0.7)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    silueta(d, 1090, 760, 700, False, col=(0, 0, 0)); sh = sh.filter(ImageFilter.GaussianBlur(14))
    sh.putalpha(sh.split()[3].point(lambda v: int(v * 0.82))); im.paste(sh, (0, 0), sh)
    im = vignette(im, 0.45)
    text(im, (40, 360), '¿LIBERARLO', font(ANTON, 150), (255, 255, 255), stroke=8)
    text(im, (40, 515), 'O CALLARLO?', font(ANTON, 150), (255, 214, 0), stroke=8)
    cm_label(im); return grain(im, 7)

def cm_C():
    """CM-C · tablero de investigación con hilos rojos: fichas sin cara, flecha a «?» · «¿POR QUÉ ÉL?»."""
    im = Image.new('RGB', (W, H), (38, 28, 22)); arr = np.asarray(im).astype(np.float32)
    arr += np.random.normal(0, 14, (H, W, 1)); im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    im = add_light(im, 820, 260, 380, (120, 70, 30), 0.9)
    d = ImageDraw.Draw(im)
    cards = {'det': (640, 120, 880, 400), 'pcc': (980, 60, 1200, 230), 'cli': (930, 420, 1210, 600), 'q': (420, 470, 640, 680), 'map': (1010, 250, 1240, 400)}
    pins = {}
    for k, (x0, y0, x1, y1) in cards.items():
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((x0 + 10, y0 + 14, x1 + 10, y1 + 14), fill=(0, 0, 0, 170))
        sh = sh.filter(ImageFilter.GaussianBlur(10)); im.paste(sh, (0, 0), sh)
        d.rectangle((x0, y0, x1, y1), fill=(225, 220, 205)); pins[k] = ((x0 + x1) // 2, y0 + 16)
    x0, y0, x1, y1 = cards['det']; d.rectangle((x0 + 16, y0 + 16, x1 - 16, y1 - 60), fill=(60, 60, 64))
    cx = (x0 + x1) // 2; d.ellipse((cx - 40, y0 + 45, cx + 40, y0 + 130), fill=(20, 20, 22)); d.chord((cx - 85, y0 + 140, cx + 85, y0 + 300), 180, 360, fill=(20, 20, 22))
    d.text((cx, y1 - 32), 'EL DETENIDO', font=font(ANTON, 34), fill=(30, 30, 30), anchor='mm')
    for k, t in [('pcc', 'PCC'), ('cli', 'CLÍNICA\nSANTA CRUZ'), ('map', 'DE BRASIL\nA BOLIVIA')]:
        x0, y0, x1, y1 = cards[k]; d.multiline_text(((x0 + x1) // 2, (y0 + y1) // 2 + 6), t, font=font(ANTON, 40), fill=(30, 30, 30), anchor='mm', align='center')
    x0, y0, x1, y1 = cards['q']; d.text(((x0 + x1) // 2, (y0 + y1) // 2 + 10), '?', font=font(ANTON, 170), fill=(200, 20, 20), anchor='mm')
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for a, b in [('det', 'pcc'), ('det', 'cli'), ('det', 'map'), ('det', 'q'), ('pcc', 'q')]:
        dl.line([pins[a], pins[b]], fill=(210, 20, 25, 255), width=5)
    im.paste(lay, (0, 0), lay)
    for p in pins.values(): d.ellipse((p[0] - 9, p[1] - 9, p[0] + 9, p[1] + 9), fill=(230, 30, 30))
    # flecha roja hacia la «?»
    d.line([(330, 380), (440, 520)], fill=(235, 25, 25), width=22); d.polygon([(470, 560), (395, 520), (455, 470)], fill=(235, 25, 25))
    im = vignette(im, 0.6)
    text(im, (36, 40), '¿POR QUÉ', font(ANTON, 170), (255, 255, 255), stroke=9)
    text(im, (36, 230), 'ÉL?', font(ANTON, 200), (255, 214, 0), stroke=8)
    return grain(im, 6)

# ---------------------------------------------------------------- Jager Aviación
def hoja(path, col, row, cell=(320, 180), top=26):
    im = Image.open(path).convert('RGB'); x, y = col * cell[0], row * cell[1]
    return im.crop((x, y + top, x + cell[0], y + cell[1]))

def av_label(im, t='RECREACIÓN · IMAGEN GENERADA'):
    text(im, (24, H - 22), t, font(B612, 22), (63, 208, 255), anchor='lb', shadow=False)

def upscale(im):
    im = im.resize((W, int(W * im.height / im.width)), Image.LANCZOS)
    return cover(im).filter(ImageFilter.UnsharpMask(3, 90, 2))

def av_A():
    """AV-A · ventanilla vista desde dentro, con fuego fuera (recreación; fuego = textura del fotograma 0:00 de la v1.9) · «10 MINUTOS»."""
    fuego = ImageEnhance.Color(upscale(hoja(f'{AVV}/HOJAS/v1_global_20s.jpg', 0, 0))).enhance(1.3)
    fuego = ImageEnhance.Brightness(fuego).enhance(1.5).filter(ImageFilter.GaussianBlur(3))
    yy = np.linspace(0, 1, H)[:, None, None]; xx = np.linspace(0, 1, W)[None, :, None]
    pared = (np.array([30, 34, 42], np.float32) * (1.1 - 0.5 * yy) * (1.05 - 0.3 * xx)) + np.random.normal(0, 3, (H, W, 1))
    im = Image.fromarray(np.clip(pared, 0, 255).astype(np.uint8))
    im = add_light(im, 360, 360, 330, (255, 110, 30), 0.55)
    box = (170, 95, 560, 625)
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rounded_rectangle(box, radius=150, fill=255)
    im.paste(fuego, (0, 0), m)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((box[0] - 34, box[1] - 34, box[2] + 34, box[3] + 34), radius=180, outline=(70, 74, 84), width=30)
    d.rounded_rectangle((box[0] - 6, box[1] - 6, box[2] + 6, box[3] + 6), radius=154, outline=(18, 18, 22), width=12)
    d.rectangle((box[0] - 10, box[1] - 30, box[2] + 10, box[1] + 40), fill=(52, 55, 62))          # persiana a medio bajar
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    ds.ellipse((-160, 470, 300, 900), fill=(6, 6, 8, 255))                                           # hombro/cabeza de pasajero, de espaldas
    ds.ellipse((40, 330, 230, 560), fill=(6, 6, 8, 255)); sh = sh.filter(ImageFilter.GaussianBlur(10)); im.paste(sh, (0, 0), sh)
    im = vignette(im, 0.35)
    text(im, (1240, 120), '10', font(BARLOW, 330), (255, 255, 255), stroke=8, anchor='ra')
    text(im, (1240, 470), 'MINUTOS', font(BARLOW, 150), (255, 176, 0), stroke=7, anchor='ra')
    av_label(im); return grain(im, 7)

def av_B():
    """AV-B · plano de las 8 puertas sobre el fuego (B+ de la FICHA) · «3 DE 8»."""
    fondo = upscale(hoja(f'{AVV}/HOJAS/v1_global_20s.jpg', 0, 3))          # 6:00 · textura de fuego
    fondo = ImageEnhance.Brightness(fondo).enhance(0.55)
    plano = Image.open(f'{AVV}/MINIATURAS/B_5_NO_SE_ABRIAN.jpg').convert('RGB').crop((90, 230, 1240, 640)).resize((1150, 410))
    pl = np.asarray(plano).astype(np.float32); base = np.array([22, 38, 62], np.float32)
    a = np.clip((np.abs(pl - base).sum(axis=2) - 40) / 120, 0, 1)[..., None]   # solo las líneas, sin el azul de fondo
    fa = np.asarray(fondo).astype(np.float32); y0, x0 = 300, 65
    fa[y0:y0 + 410, x0:x0 + 1150] = fa[y0:y0 + 410, x0:x0 + 1150] * (1 - a) + pl * a
    im = Image.fromarray(fa.astype(np.uint8)); im = vignette(im, 0.4)
    text(im, (640, 20), '3 DE 8', font(BARLOW, 260), (255, 255, 255), stroke=8, anchor='ma')
    av_label(im, 'RECREACIÓN · datos JTSB (borrador)'); return grain(im, 7)

def av_C():
    """AV-C · cabina a oscuras con pasajeros de espaldas y resplandor naranja · «A GRITOS»."""
    im = upscale(hoja(f'{AVV}/HOJAS/v1_global_20s.jpg', 1, 4))           # 8:20 · pasaje de espaldas (stock)
    im = ImageEnhance.Brightness(im).enhance(0.8)
    im = add_light(im, 120, 260, 260, (255, 110, 20), 0.7); im = add_light(im, 1200, 230, 200, (255, 90, 10), 0.45)
    im = vignette(im, 0.4)
    text(im, (40, 40), 'A GRITOS', font(BARLOW, 230), (255, 255, 255), stroke=8)
    text(im, (46, 290), 'SIN MEGAFONÍA', font(B612, 56), (255, 176, 0), stroke=4)
    av_label(im, 'RECREACIÓN · IMAGEN ILUSTRATIVA'); return grain(im, 8)

def av_commons():
    """Guía de composición para cuando llegue la foto real de Commons (restos del JA13XJ). No es una miniatura."""
    im = Image.new('RGB', (W, H), (11, 27, 43)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 820, H), fill=(52, 58, 64))
    for i in range(-H, 820, 40): d.line([(i, 0), (i + H, H)], fill=(60, 67, 74), width=2)
    d.multiline_text((410, 300), 'FOTO REAL DE COMMONS\nrestos del JA13XJ (de día)\nsujeto en el tercio izquierdo\nsin logo legible · sin caras\nsin llamas añadidas', font=font(B612, 34), fill=(200, 205, 210), anchor='mm', align='center')
    text(im, (1250, 110), '10', font(BARLOW, 320), (255, 255, 255), stroke=8, anchor='ra')
    text(im, (1250, 450), 'MINUTOS', font(BARLOW, 140), (255, 176, 0), stroke=7, anchor='ra')
    text(im, (24, H - 22), 'FOTO REAL · [autor] · CC BY-SA · Wikimedia Commons', font(B612, 22), (63, 208, 255), anchor='lb', shadow=False)
    return im

# ---------------------------------------------------------------- Archivos Sagrados
PERG, AMBAR, ORO = (233, 220, 192), (232, 163, 61), (201, 162, 91)

def rembrandt():
    a = Image.open(f'{ASV}/A_moises_millon.png').convert('RGB')
    return a.crop((525, 0, 1280, 720))                 # zona sin texto: rostro, brazos y tablas

def tira(w):
    b = Image.open(f'{ASV}/B_falso_tira_real.png').convert('RGB').crop((0, 30, 590, 600))
    b = ImageEnhance.Brightness(b).enhance(1.25); h = int(w * b.height / b.width)
    return b.resize((w, h), Image.LANCZOS)

def framed(im, t, xy, ang=0, edge=ORO):
    t = t.copy(); ImageDraw.Draw(t).rectangle((0, 0, t.width - 1, t.height - 1), outline=edge, width=6)
    dt = ImageDraw.Draw(t); ft = font(GARA_R, max(18, t.width // 28))
    dt.rectangle((6, 6, int(dt.textlength('REPRODUCCIÓN', font=ft)) + 30, ft.size + 22), fill=(14, 11, 8))
    dt.text((18, 12), 'REPRODUCCIÓN', font=ft, fill=PERG, anchor='la')
    t = t.convert('RGBA').rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); m = t.split()[3]
    sh.paste((0, 0, 0, 210), (xy[0] + 14, xy[1] + 18), m); sh = sh.filter(ImageFilter.GaussianBlur(14))
    im.paste(sh, (0, 0), sh); im.paste(t, xy, t)

def as_base():
    im = Image.new('RGB', (W, H), (14, 11, 8)); r = rembrandt()
    r = r.resize((int(r.width * 1.0), 720)); im.paste(r, (W - r.width, 0))
    arr = np.asarray(im).astype(np.float32); x = np.arange(W)
    m = np.clip((x - (W - r.width)) / 110.0, 0, 1)[None, :, None]
    arr = arr * m + np.array([14, 11, 8], np.float32) * (1 - m)
    return add_light(Image.fromarray(arr.astype(np.uint8)), 330, 520, 260, (232, 163, 61), 0.25)

def as_A():
    """AS-A · Moisés (Rembrandt, DP) + la tira real enorme con un círculo rojo · «¿FALSO?»."""
    im = as_base(); t = tira(510); framed(im, t, (20, 290), 3)
    ring(im, (90, 380, 400, 600), (200, 30, 25), 11)
    text(im, (34, 40), '¿FALSO?', font(GARA, 165), AMBAR, stroke=6, sc=(20, 12, 4), glow=(232, 163, 61, 120))
    text(im, (W - 18, H - 14), 'Rembrandt, 1659 · tira: I. Dershowitz, CC BY 4.0', font(GARA_R, 20), PERG, anchor='rb', shadow=False)
    return grain(vignette(im, 0.35), 6)

def as_B():
    """AS-B · evolución de la A vigente: Moisés + tira + «1.000.000 £» tachado en rojo → «10 £»."""
    im = as_base(); t = tira(420); framed(im, t, (40, 470), -2)
    f = font(GARA, 128); bb = text(im, (34, 36), '1.000.000 £', f, PERG, stroke=6, sc=(20, 12, 4))
    d = ImageDraw.Draw(im); d.line([(bb[0] - 6, bb[3] - 20), (bb[2] + 6, bb[1] + 40)], fill=(200, 30, 25), width=16)
    d.polygon([(50, 300), (150, 300), (150, 270), (215, 330), (150, 390), (150, 360), (50, 360)], fill=AMBAR, outline=(20, 12, 4))
    text(im, (240, 205), '10 £', font(GARA, 200), AMBAR, stroke=6, sc=(20, 12, 4), glow=(232, 163, 61, 120))
    text(im, (W - 18, H - 14), 'Rembrandt, 1659 · tira: I. Dershowitz, CC BY 4.0', font(GARA_R, 20), PERG, anchor='rb', shadow=False)
    return grain(vignette(im, 0.35), 6)

def as_C():
    """AS-C · Museo Británico (LoC, h. 1890, fotograma de la copia v2) + la tira con círculo · «138 AÑOS DESPUÉS»."""
    import subprocess, tempfile
    tmp = os.path.join(tempfile.gettempdir(), 'as_bm.png')
    if os.path.exists(SHAP_MP4):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '2.5', '-i', SHAP_MP4, '-frames:v', '1', tmp], check=True)
        bm = Image.open(tmp).convert('RGB').crop((440, 100, 1710, 990))
    else:
        bm = Image.new('RGB', (1270, 890), (60, 50, 40))
    im = cover(bm, cy=0.4); im = ImageEnhance.Color(im).enhance(0.5); im = ImageEnhance.Brightness(im).enhance(0.42)
    arr = np.asarray(im).astype(np.float32) * np.array([1.05, 0.92, 0.72]); im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    t = tira(700); framed(im, t, (520, 250), -3); ring(im, (640, 330, 1000, 600), (200, 30, 25), 11)
    text(im, (40, 40), '138 AÑOS', font(GARA, 165), PERG, stroke=6, sc=(20, 12, 4))
    text(im, (44, 210), 'DESPUÉS', font(GARA, 120), AMBAR, stroke=6, sc=(20, 12, 4), glow=(232, 163, 61, 110))
    text(im, (W - 18, H - 14), 'Museo Británico, LoC (h. 1890) · tira: I. Dershowitz, CC BY 4.0', font(GARA_R, 20), PERG, anchor='rb', shadow=False)
    return grain(vignette(im, 0.4), 6)

# ---------------------------------------------------------------- prueba de lectura a 168 px
def tablero_cell(name, col, row):
    im = Image.open(f'{REF}/{name}.jpg').convert('RGB'); return im.crop((col * 320, row * 240, col * 320 + 320, row * 240 + 180))

def prueba(canal, nuestras, refs, fichero):
    tw, th = 168, 94; pad = 14; cols = len(nuestras) + len(refs)
    S = Image.new('RGB', (pad + cols * (tw + pad), 250), (15, 15, 15)); d = ImageDraw.Draw(S)
    ft = font(f'{F}/BarlowCondensed-SemiBold.ttf', 15); fc = font(f'{F}/BarlowCondensed-SemiBold.ttf', 13)
    d.text((pad, 8), f'{canal} · prueba de lectura a 168 px (feed móvil). Izquierda: nuestras maquetas. Derecha: tablero de la competencia.', font=ft, fill=(230, 230, 230))
    x = pad
    for img, tit, lab in nuestras + refs:
        t = img.resize((tw, th), Image.LANCZOS); S.paste(t, (x, 40))
        lines, cur = [], ''
        for w_ in tit.split():
            if d.textlength(cur + ' ' + w_, font=fc) > tw: lines.append(cur.strip()); cur = w_
            else: cur += ' ' + w_
        lines.append(cur.strip())
        d.multiline_text((x, 40 + th + 6), '\n'.join(lines[:3]), font=fc, fill=(240, 240, 240), spacing=2)
        d.text((x, 225), lab, font=fc, fill=(255, 200, 0) if lab.startswith('NUESTRA') else (150, 150, 150))
        x += tw + pad
    S = S.resize((S.width * 2, S.height * 2), Image.NEAREST)   # ampliado x2 para verlo; la miniatura sigue siendo de 168 px
    S.save(fichero, quality=92)

if __name__ == '__main__':
    def save(im, p): im.save(p, quality=92); print('ok', os.path.relpath(p, R))
    cm = {k: f() for k, f in [('CM-A_30_a_por_1', cm_A), ('CM-B_liberarlo_o_callarlo', cm_B), ('CM-C_por_que_el', cm_C)]}
    for k, v in cm.items(): save(v, f'{OUT}/codigo-mafia/{k}.jpg')
    av = {k: f() for k, f in [('AV-A_ventanilla_10_minutos', av_A), ('AV-B_puertas_3_de_8', av_B), ('AV-C_a_gritos', av_C)]}
    for k, v in av.items(): save(v, f'{OUT}/jager-aviacion/{k}.jpg')
    save(av_commons(), f'{OUT}/jager-aviacion/AV-guia_foto_commons_10_minutos.jpg')
    asg = {k: f() for k, f in [('AS-A_falso_tira_grande', as_A), ('AS-B_millon_a_10_libras', as_B), ('AS-C_138_anos_despues', as_C)]}
    for k, v in asg.items(): save(v, f'{OUT}/archivos-sagrados/{k}.jpg')
    c = lambda n, i, j: tablero_cell(n, i, j)
    prueba('Código Mafia', [
        (cm['CM-A_30_a_por_1'], 'Asaltaron una clínica de madrugada. ¿A por quién iban?', 'NUESTRA CM-A'),
        (cm['CM-B_liberarlo_o_callarlo'], '30 armados asaltan una clínica por UN paciente', 'NUESTRA CM-B'),
        (cm['CM-C_por_que_el'], '30 hombres armados entran en una clínica a por UN detenido', 'NUESTRA CM-C')],
        [(c('CM_asalto_clinica_PCC', 2, 0), "Iban por el 'Pablo Escobar de Goias': 30 sicarios atacan hospital", 'Latina 684 K'),
         (c('CM_asalto_clinica_PCC', 0, 1), 'Incursión en hospital de Bolivia: 32 hombres armados', 'MIRROR 381 K'),
         (c('CM_asalto_clinica_PCC', 1, 1), 'Rescate narcoterrorista de película: más de 30 sicarios', 'Latina 319 K'),
         (c('CM_asalto_clinica_PCC', 2, 1), 'Bolivia: comando armado irrumpe en una clínica', 'DNews 306 K'),
         (c('CM_asalto_clinica_PCC', 0, 0), 'Gegê do Mangue | PCC - Primeiro Cartel da Capital', 'UOL 5,9 M')],
        f'{OUT}/codigo-mafia/PRUEBA_168px.jpg')
    prueba('Jager Aviación', [
        (av['AV-A_ventanilla_10_minutos'], 'Ardía con 379 dentro y la megafonía no funcionaba', 'NUESTRA AV-A'),
        (av['AV-B_puertas_3_de_8'], 'Ardía con 379 dentro y la megafonía no funcionaba', 'NUESTRA AV-B'),
        (av['AV-C_a_gritos'], '379 personas, un avión en llamas y solo 3 puertas', 'NUESTRA AV-C')],
        [(c('Aviacion_Haneda', 0, 0), 'Moment Japan Airlines plane explodes on landing in Tokyo', 'Times Radio 2,2 M'),
         (c('Aviacion_Haneda', 1, 0), 'Hundreds of passengers escape after jet collides', 'Sky 1,8 M'),
         (c('Aviacion_Haneda', 2, 0), 'HOW DID IT HAPPEN? JAL516 Tokyo Haneda Crash', 'Wyngx 1,7 M'),
         (c('Aviacion_Haneda', 3, 0), 'Japan Airlines Crash: How All 379 Onboard Survived', 'WSJ 1,7 M'),
         (c('Aviacion_Haneda', 2, 2), 'Japan Airlines fireball: passenger videos', 'BBC 635 K')],
        f'{OUT}/jager-aviacion/PRUEBA_168px.jpg')
    prueba('Archivos Sagrados', [
        (asg['AS-A_falso_tira_grande'], 'El pergamino de MOISÉS que nadie creyó (y ha desaparecido)', 'NUESTRA AS-A'),
        (asg['AS-B_millon_a_10_libras'], 'El pergamino de MOISÉS que nadie creyó (y ha desaparecido)', 'NUESTRA AS-B'),
        (asg['AS-C_138_anos_despues'], 'Lo llamaron FALSO en 1883… ¿y si era auténtico?', 'NUESTRA AS-C')],
        [(c('Archivos_Shapira', 1, 0), '¡Este Pergamino De 2200 Años Sobre Jesús y Dios Conmociona!', 'Descubrim. 94 K'),
         (c('Archivos_Shapira', 2, 0), 'Discovery of Ancient Hebrew Scroll Attributed to Moses', 'Gnostic 75 K'),
         (c('Archivos_Shapira', 0, 1), '¿Fue el manuscrito del Mar Muerto más antiguo… declarado erróneamente?', 'Tabor 51 K'),
         (c('Archivos_Shapira', 0, 2), 'Los Rollos del Mar Muerto: NO son lo que la mayoría cree', 'F. Judía 14 K'),
         (c('Archivos_Shapira', 2, 2), '¿Realidad o ficción? Los Rollos de Shapira', 'Kedem 12 K')],
        f'{OUT}/archivos-sagrados/PRUEBA_168px.jpg')
