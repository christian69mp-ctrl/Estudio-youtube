"""Gráficos propios v2 de Alcasec 2 (fase 3): tablero de corcho, diagrama MÓVIL → SISTEMA → PUERTO y nota policial.
Objetivo: que no parezcan PowerPoint. Textura procedural, luz de flexo, sombras de contacto y proyectadas,
profundidad de campo, grano y la tipografía del canal (Anton para titulares, Inter para apoyo y máquina de escribir para documentos).
Se renderiza a 2x y se reduce (antialias). Uso: python3 graficos_v2.py  → MUESTRAS/*.png
"""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

AQUI = os.path.dirname(os.path.abspath(__file__))
FA = os.path.abspath(os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/montaje/datos/fuentes/Anton-Regular.ttf'))
FI = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'; FIB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; FIK = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
FM = '/usr/share/fonts/X11/Type1/c0419bt_.pfb'  # Courier 10 Pitch (máquina de escribir)
FMB = '/usr/share/fonts/X11/Type1/c0583bt_.pfb'
S = int(os.environ.get("GRAF_S", "2")); W, H = 1920 * S, 1080 * S
SAL = os.path.join(AQUI, 'MUESTRAS'); os.makedirs(SAL, exist_ok=True)
YEL = (255, 204, 0); RED = (214, 32, 32)
RNG = np.random.default_rng(7)


def F(p, s):
    try:
        return ImageFont.truetype(p, int(s * S))
    except OSError:
        return ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf', int(s * S))


# ------------------------------------------------------------------ utilidades
def ruido(h, w, escala, oct=4, seed=0):
    r = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(oct):
        sh, sw = max(2, int(h / escala * 2 ** o)), max(2, int(w / escala * 2 ** o))
        b = Image.fromarray((r.random((sh, sw)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
        out += np.asarray(b, np.float32) / 255 * amp; tot += amp; amp *= 0.5
    return out / tot


def luz_flexo(h, w, cx, cy, radio, base=0.28, pico=1.15):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((x - cx) / radio) ** 2 + ((y - cy) / (radio * 0.8)) ** 2)
    return base + (pico - base) * np.exp(-d ** 2 * 1.6)


def sombra(capa, offset=(18, 26), blur=28, opac=0.65):
    a = capa.split()[-1]
    sh = Image.new('RGBA', capa.size, (0, 0, 0, 0)); sh.putalpha(a.point(lambda v: int(v * opac)))
    sh = sh.filter(ImageFilter.GaussianBlur(blur * S / 2))
    out = Image.new('RGBA', (capa.width + abs(offset[0]) * S * 2, capa.height + abs(offset[1]) * S * 2), (0, 0, 0, 0))
    return sh, offset


def pegar_con_sombra(fondo, capa, xy, ang=0, off=(14, 22), blur=22, opac=0.6, contacto=True):
    c = capa.rotate(ang, resample=Image.BICUBIC, expand=True)
    a = c.split()[-1]
    sh = Image.new('RGBA', c.size, (0, 0, 0, 255)); sh.putalpha(a.point(lambda v: int(v * opac)))
    pad = int(blur * S * 2)
    shp = Image.new('RGBA', (c.width + pad * 2, c.height + pad * 2), (0, 0, 0, 0)); shp.paste(sh, (pad, pad), sh)
    shp = shp.filter(ImageFilter.GaussianBlur(blur * S / 2))
    x, y = int(xy[0] - c.width / 2), int(xy[1] - c.height / 2)
    fondo.alpha_composite(shp, (x - pad + off[0] * S, y - pad + off[1] * S))
    if contacto:
        shc = Image.new('RGBA', (c.width + 40, c.height + 40), (0, 0, 0, 0)); m = Image.new('RGBA', c.size, (0, 0, 0, 255)); m.putalpha(a.point(lambda v: int(v * 0.35)))
        shc.paste(m, (20, 20), m); shc = shc.filter(ImageFilter.GaussianBlur(3 * S))
        fondo.alpha_composite(shc, (x - 20 + 2 * S, y - 20 + 3 * S))
    fondo.alpha_composite(c, (x, y))


def grano(img, fuerza=7, seed=3):
    a = np.asarray(img.convert('RGB'), np.float32)
    n = np.random.default_rng(seed).normal(0, fuerza, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8))


def vineta(img, f=0.55):
    w, h = img.size; y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((x - w / 2) / (w / 2)) ** 2 + ((y - h / 2) / (h / 2)) ** 2)
    m = np.clip(1 - f * (d - 0.45).clip(0) ** 1.6, 0, 1)
    a = np.asarray(img.convert('RGB'), np.float32) * m[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def final(img, nombre):
    img = vineta(img, 0.7).resize((1920, 1080), Image.LANCZOS); img = grano(img, 5)
    p = os.path.join(SAL, nombre); img.save(p, quality=95); return p


# ------------------------------------------------------------------ 1 · TABLERO DE CORCHO
def textura_corcho(h, w):
    base = ruido(h, w, 60, 5, 11); fino = ruido(h, w, 6, 2, 12)
    gran = (np.random.default_rng(13).random((h, w)) > 0.985).astype(np.float32)
    gran = np.asarray(Image.fromarray((gran * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
    t = 0.55 + 0.35 * base + 0.25 * (fino - 0.5) - 0.5 * gran
    col = np.stack([150 * t, 104 * t, 62 * t], -1)
    return col


def ficha(titulo, sub, w=520, h=300, foto=False, rojo=False, seed=0):
    w, h = w * S, h * S; r = np.random.default_rng(seed)
    pap = ruido(h, w, 30, 3, 100 + seed); fib = ruido(h, w, 3, 1, 200 + seed)
    t = 0.93 + 0.05 * pap + 0.03 * (fib - 0.5)
    arr = np.stack([243 * t, 236 * t, 220 * t, np.full_like(t, 255)], -1).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(arr, 'RGBA'); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, 54 * S], fill=(28, 30, 36, 255))
    d.text((22 * S, 27 * S), 'EXPEDIENTE', font=F(FIB, 22), fill=(235, 235, 235, 255), anchor='lm')
    d.ellipse([w - 44 * S, 17 * S, w - 24 * S, 37 * S], fill=RED + (255,))
    x0 = 24 * S
    if foto:
        d.rectangle([24 * S, 74 * S, 150 * S, 230 * S], fill=(60, 62, 66, 255))
        d.ellipse([60 * S, 98 * S, 114 * S, 152 * S], fill=(34, 35, 38, 255)); d.pieslice([40 * S, 150 * S, 134 * S, 250 * S], 180, 360, fill=(34, 35, 38, 255))
        d.text((87 * S, 222 * S), 'SIN FOTO', font=F(FIB, 13), fill=(170, 170, 170, 255), anchor='mm')
        x0 = 176 * S
    d.text((x0, 112 * S), titulo, font=F(FA, 54), fill=(22, 22, 24, 255), anchor='lm')
    d.text((x0, 168 * S), sub, font=F(FM, 26), fill=(70, 66, 60, 255), anchor='lm')
    for k in range(3):
        y = (206 + 22 * k) * S
        d.line([(x0, y), (w - 30 * S - r.integers(0, 120) * S, y)], fill=(150, 145, 135, 200), width=2 * S)
    if rojo:
        cx, cy, rr = w * 0.62, h * 0.4, w * 0.36
        for k in range(3):
            j = r.normal(0, 3 * S, 2)
            d.ellipse([cx - rr + j[0], cy - rr * 0.55 + j[1], cx + rr + j[0], cy + rr * 0.55 + j[1]], outline=(200, 20, 20, 230), width=6 * S)
    return im


def chincheta(col=(200, 30, 30)):
    s = 44 * S; im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([4 * S, 4 * S, s - 4 * S, s - 4 * S], fill=col + (255,))
    d.ellipse([10 * S, 9 * S, 24 * S, 21 * S], fill=(255, 255, 255, 170))
    d.ellipse([12 * S, 11 * S, 18 * S, 16 * S], fill=(255, 255, 255, 240))
    return im


def hilo(d, p0, p1, sag=60, col=(190, 20, 20, 255), grosor=5):
    pts = []
    for k in range(41):
        u = k / 40; x = p0[0] + (p1[0] - p0[0]) * u; y = p0[1] + (p1[1] - p0[1]) * u + sag * S * 4 * u * (1 - u)
        pts.append((x, y))
    d.line(pts, fill=col, width=grosor * S, joint='curve')
    return pts


def muestra_corcho():
    base = textura_corcho(H, W) * luz_flexo(H, W, W * 0.42, H * 0.30, W * 0.55)[..., None]
    img = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA')
    # marco de madera
    d = ImageDraw.Draw(img); m = 34 * S
    for k in range(m):
        c = int(70 + 40 * (k / m)); d.rectangle([k, k, W - k, H - k], outline=(c, int(c * 0.65), int(c * 0.4), 255))
    fichas = [('ESTREMERA', 'prisión · módulos 5 y 6', (W * 0.25, H * 0.33), -4, False, False),
              ('ALCASEC', 'apodo · J. L. Huertas', (W * 0.53, H * 0.42), 2, True, True),
              ('PUNTO NEUTRO', 'oct. 2022 · justicia', (W * 0.80, H * 0.30), 5, False, False),
              ('WAYRA', 'dic. 2026 · 7 detenidos', (W * 0.30, H * 0.76), 3, False, False),
              ('EL PUERTO', 'según la policía', (W * 0.74, H * 0.74), -3, False, False)]
    capa_hilo = Image.new('RGBA', img.size, (0, 0, 0, 0)); dh = ImageDraw.Draw(capa_hilo)
    centros = [f[2] for f in fichas]; pin = [(c[0], c[1] - 118 * S) for c in centros]
    lejos = Image.new('RGBA', img.size, (0, 0, 0, 0))
    for k, (t, s_, c, a, foto, rojo) in enumerate(fichas):
        fi = ficha(t, s_, foto=foto, rojo=rojo, seed=k)
        destino = img if k == 1 else lejos
        pegar_con_sombra(destino, fi, c, a, off=(16, 24), blur=26, opac=0.7)
    # desenfoque de profundidad: las fichas lejanas se suavizan un poco
    lejos = lejos.filter(ImageFilter.GaussianBlur(1.6 * S))
    img = Image.alpha_composite(lejos, img) if False else img
    img.alpha_composite(lejos)
    f1 = ficha(*[fichas[1][0], fichas[1][1]], foto=True, rojo=True, seed=1); pegar_con_sombra(img, f1, fichas[1][2], fichas[1][3], off=(22, 34), blur=34, opac=0.75)
    # hilos rojos con sombra
    for a_, b_ in [(1, 0), (1, 2), (1, 3), (1, 4), (3, 4)]:
        hilo(dh, pin[a_], pin[b_], sag=50 + 10 * a_)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); sh.putalpha(capa_hilo.split()[-1].point(lambda v: int(v * 0.5)))
    sh = sh.filter(ImageFilter.GaussianBlur(6 * S)); img.alpha_composite(sh, (10 * S, 18 * S)); img.alpha_composite(capa_hilo)
    for p in pin:
        c = chincheta(); pegar_con_sombra(img, c, p, 0, off=(6, 9), blur=6, opac=0.7, contacto=False)
    # luz cálida y titular del canal
    img = vineta(img, 0.9).convert('RGBA')
    band = Image.new('RGBA', img.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
    for k in range(260 * S):
        bd.line([(0, k), (W, k)], fill=(0, 0, 0, int(190 * (1 - k / (260 * S)) ** 1.6)))
    img.alpha_composite(band); d = ImageDraw.Draw(img)
    d.text((W / 2, 112 * S), 'CÓMO LOS PILLAN', font=F(FA, 112), fill=(255, 255, 255, 255), anchor='mm', stroke_width=3 * S, stroke_fill=(0, 0, 0, 200))
    return final(img, 'M1_tablero_corcho.png')


# ------------------------------------------------------------------ 2 · DIAGRAMA MÓVIL → SISTEMA → PUERTO
def icono(tipo, s=260):
    s = s * S; im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = (235, 242, 250, 255); g = 7 * S
    if tipo == 'movil':
        d.rounded_rectangle([s * .30, s * .10, s * .70, s * .90], radius=26 * S, outline=c, width=g)
        d.rounded_rectangle([s * .35, s * .18, s * .65, s * .78], radius=8 * S, fill=(70, 150, 255, 120))
        d.ellipse([s * .47, s * .82, s * .53, s * .87], fill=c)
        for k in range(3): d.line([(s * .39, s * (.30 + .1 * k)), (s * (.58 - .06 * k), s * (.30 + .1 * k))], fill=c, width=4 * S)
    if tipo == 'sistema':
        for k in range(3):
            y = s * (.16 + .24 * k); d.rounded_rectangle([s * .18, y, s * .82, y + s * .19], radius=10 * S, outline=c, width=g)
            d.ellipse([s * .70, y + s * .07, s * .75, y + s * .12], fill=(80, 255, 160, 255))
            for j in range(4): d.line([(s * (.26 + .07 * j), y + s * .06), (s * (.26 + .07 * j), y + s * .13)], fill=c, width=4 * S)
    if tipo == 'puerto':
        d.line([(s * .20, s * .88), (s * .20, s * .18)], fill=c, width=g); d.line([(s * .12, s * .22), (s * .80, s * .22)], fill=c, width=g)
        d.line([(s * .20, s * .40), (s * .40, s * .22)], fill=c, width=4 * S); d.line([(s * .62, s * .22), (s * .62, s * .48)], fill=c, width=4 * S)
        d.rectangle([s * .48, s * .48, s * .76, s * .62], outline=c, width=g)
        for k, x in enumerate((.30, .55)):
            d.rectangle([s * x, s * .70, s * (x + .24), s * .86], outline=c, width=g)
    return im


def brillo(capa, radio=26, fuerza=1.0):
    g = capa.filter(ImageFilter.GaussianBlur(radio * S)); a = np.asarray(g, np.float32); a[..., 3] *= fuerza
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def muestra_diagrama():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    fondo = np.stack([8 + 10 * (1 - y / H), 14 + 16 * (1 - y / H), 26 + 26 * (1 - y / H)], -1)
    fondo *= luz_flexo(H, W, W * 0.5, H * 0.45, W * 0.6, 0.55, 1.25)[..., None]
    fondo += (ruido(H, W, 140, 3, 31)[..., None] - 0.5) * 14
    img = Image.fromarray(fondo.clip(0, 255).astype(np.uint8)).convert('RGBA')
    # rejilla en perspectiva (suelo) que se pierde hacia el horizonte
    rej = Image.new('RGBA', img.size, (0, 0, 0, 0)); dr = ImageDraw.Draw(rej); hz = H * 0.58
    for k in range(-24, 25):
        dr.line([(W / 2 + k * 40 * S, hz), (W / 2 + k * 420 * S, H)], fill=(90, 150, 220, 40), width=2 * S)
    for k in range(1, 18):
        yy = hz + (H - hz) * (k / 17) ** 2.2; dr.line([(0, yy), (W, yy)], fill=(90, 150, 220, int(16 + 34 * k / 17)), width=2 * S)
    img.alpha_composite(rej)
    nodos = [('movil', 'EL MÓVIL', 'en una celda de Estremera', W * 0.20), ('sistema', 'EL SISTEMA', 'intranet de la terminal', W * 0.50), ('puerto', 'EL PUERTO', 'contenedores y conductores', W * 0.80)]
    cy = H * 0.47
    # flujo: línea con guiones y partícula luminosa entre nodos (fotograma en el 70 % del recorrido)
    flujo = Image.new('RGBA', img.size, (0, 0, 0, 0)); df = ImageDraw.Draw(flujo)
    for a_, b_ in ((nodos[0][3], nodos[1][3]), (nodos[1][3], nodos[2][3])):
        x0, x1 = a_ + 190 * S, b_ - 190 * S
        for k in range(int((x1 - x0) / (28 * S))):
            xx = x0 + k * 28 * S; df.line([(xx, cy), (xx + 16 * S, cy)], fill=(255, 204, 0, 230), width=6 * S)
        df.polygon([(x1, cy - 16 * S), (x1 + 26 * S, cy), (x1, cy + 16 * S)], fill=(255, 204, 0, 255))
    px = nodos[1][3] + 190 * S + 0.7 * (nodos[2][3] - nodos[1][3] - 380 * S)
    df.ellipse([px - 16 * S, cy - 16 * S, px + 16 * S, cy + 16 * S], fill=(255, 240, 180, 255))
    img.alpha_composite(brillo(flujo, 18, 1.4)); img.alpha_composite(flujo)
    for k, (tipo, tit, sub, cx) in enumerate(nodos):
        w_, h_ = 330 * S, 330 * S
        tarj = Image.new('RGBA', (w_, h_), (0, 0, 0, 0)); dt = ImageDraw.Draw(tarj)
        dt.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=34 * S, fill=(20, 32, 52, 200), outline=(120, 180, 255, 160 if k < 2 else 255), width=3 * S)
        gl = Image.new('RGBA', (w_, h_), (0, 0, 0, 0)); dg = ImageDraw.Draw(gl)
        dg.rounded_rectangle([0, 0, w_ - 1, h_ * 0.45], radius=34 * S, fill=(255, 255, 255, 18)); tarj.alpha_composite(gl)
        ic = icono(tipo); tarj.alpha_composite(ic, (int((w_ - ic.width) / 2), int(30 * S)))
        if k == 2:
            halo = Image.new('RGBA', (w_ + 200 * S, h_ + 200 * S), (0, 0, 0, 0)); dhh = ImageDraw.Draw(halo)
            dhh.rounded_rectangle([100 * S, 100 * S, 100 * S + w_, 100 * S + h_], radius=34 * S, outline=(255, 204, 0, 255), width=10 * S)
            halo = brillo(halo, 30, 1.6); img.alpha_composite(halo, (int(cx - w_ / 2 - 100 * S), int(cy - h_ / 2 - 100 * S)))
        pegar_con_sombra(img, tarj, (cx, cy), 0, off=(0, 30), blur=40, opac=0.7, contacto=False)
        # reflejo en el suelo
        refl = tarj.transpose(Image.FLIP_TOP_BOTTOM); a = np.asarray(refl, np.float32)
        a[..., 3] *= np.linspace(0.22, 0, refl.height)[:, None]; refl = Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(4 * S))
        img.alpha_composite(refl, (int(cx - w_ / 2), int(cy + h_ / 2 + 12 * S)))
        d = ImageDraw.Draw(img)
        d.text((cx, cy + h_ / 2 + 70 * S), tit, font=F(FA, 66), fill=(255, 255, 255, 255) if k < 2 else YEL + (255,), anchor='mm')
        d.text((cx, cy + h_ / 2 + 122 * S), sub, font=F(FI, 30), fill=(170, 190, 215, 255), anchor='mm')
    d = ImageDraw.Draw(img)
    d.text((W / 2, 120 * S), 'DEL MÓVIL AL PUERTO', font=F(FA, 104), fill=(255, 255, 255, 255), anchor='mm')
    d.text((W / 2, 196 * S), 'PASO A PASO', font=F(FIB, 32), fill=YEL + (255,), anchor='mm')
    return final(img, 'M2_diagrama_movil_sistema_puerto.png')


# ------------------------------------------------------------------ 3 · NOTA POLICIAL CON SUBRAYADO
def muestra_nota():
    # mesa de madera oscura bajo flexo
    vet = ruido(H, W * 1, 18, 4, 41); lin = (np.sin(np.linspace(0, 90, W))[None, :] * 0.5 + 0.5) * 0.15
    t = 0.45 + 0.4 * vet + lin
    mesa = np.stack([70 * t, 46 * t, 30 * t], -1) * luz_flexo(H, W, W * 0.38, H * 0.25, W * 0.5, 0.25, 1.3)[..., None]
    img = Image.fromarray(mesa.clip(0, 255).astype(np.uint8)).convert('RGBA')
    pw, ph = 1180 * S, 1500 * S
    pap = ruido(ph, pw, 40, 4, 51); fib = ruido(ph, pw, 2.5, 1, 52)
    tt = 0.94 + 0.05 * pap + 0.03 * (fib - 0.5)
    sombra_pliegue = 1 - 0.06 * np.exp(-((np.arange(ph) - ph * 0.5) / (ph * 0.015)) ** 2)[:, None]
    arr = np.stack([246 * tt, 243 * tt, 234 * tt], -1) * sombra_pliegue[..., None]
    hoja = Image.fromarray(np.dstack([arr.clip(0, 255), np.full((ph, pw), 255)]).astype(np.uint8), 'RGBA'); d = ImageDraw.Draw(hoja)
    m = 90 * S
    d.rectangle([m, 80 * S, pw - m, 150 * S], fill=(24, 24, 28, 255))  # cabecera del canal: es un RESUMEN, no el documento original
    d.text((m + 24 * S, 115 * S), 'RESUMEN · NO ES EL TEXTO LITERAL', font=F(FIB, 28), fill=(255, 204, 0, 255), anchor='lm')
    d.text((m, 210 * S), 'Nota de la Policía Nacional · 04/12/2026', font=F(FM, 30), fill=(60, 60, 60, 255), anchor='lm')
    d.text((m, 290 * S), 'OPERACIÓN WAYRA', font=F(FMB, 44), fill=(20, 20, 20, 255), anchor='lm')
    cuerpo = ['La Policía Nacional, con el centro penitenciario, detiene', 'a una red que, según la investigación, metía droga en', 'la prisión en folios impregnados enviados por correo.', '',
              'Siete personas han sido detenidas en Madrid y Cantabria.', '']
    y = 380 * S
    for ln in cuerpo:
        d.text((m, y), ln, font=F(FM, 33), fill=(35, 35, 38, 255), anchor='lm'); y += 54 * S
    clave = ['Según la investigación, uno de los internos accedía a la', 'intranet de un puerto español y ofrecía sus servicios', 'a organizaciones de narcotráfico.']
    y_clave = y
    capa_marca = Image.new('RGBA', hoja.size, (0, 0, 0, 0)); dm = ImageDraw.Draw(capa_marca); r = np.random.default_rng(5)
    fnt = F(FM, 33)
    for k, ln in enumerate(clave):
        wln = d.textlength(ln, font=fnt); yy = y + k * 54 * S
        if k < 2 or True:
            # rotulador amarillo: trazo irregular, más denso en los extremos (fotograma con el subrayado completo)
            for j in range(5):
                off = r.normal(0, 2.2 * S)
                dm.line([(m - 8 * S, yy + off), (m + wln + 10 * S, yy + off + r.normal(0, 3 * S))], fill=(255, 226, 40, 70), width=40 * S)
        y += 54 * S
    hoja.alpha_composite(capa_marca.filter(ImageFilter.GaussianBlur(1.2 * S)))
    d = ImageDraw.Draw(hoja)
    for k, ln in enumerate(clave):
        d.text((m, y_clave + k * 54 * S), ln, font=F(FMB, 33), fill=(20, 20, 22, 255), anchor='lm')
    # círculo de rotulador rojo sobre «un puerto español»
    pre = 'intranet de '; x0 = m + d.textlength(pre, font=F(FMB, 33)); x1 = x0 + d.textlength('un puerto español', font=F(FMB, 33))
    yc = y_clave + 54 * S
    for j in range(3):
        jj = r.normal(0, 3 * S, 4)
        d.ellipse([x0 - 22 * S + jj[0], yc - 36 * S + jj[1], x1 + 22 * S + jj[2], yc + 36 * S + jj[3]], outline=(200, 22, 22, 220), width=6 * S)
    y = y_clave + 3 * 54 * S + 54 * S
    for ln in ['La investigación continúa abierta.']:
        d.text((m, y), ln, font=F(FM, 33), fill=(35, 35, 38, 255), anchor='lm')
    # la hoja ligeramente girada, con sombra
    pegar_con_sombra(img, hoja, (W * 0.47, H * 0.62), -3.5, off=(26, 40), blur=40, opac=0.75)
    # foco: lo que queda lejos de la frase subrayada se desenfoca (profundidad de campo)
    nitido = img.copy(); borroso = img.filter(ImageFilter.GaussianBlur(5 * S))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); fy = H * 0.50
    mask = np.clip(np.abs(yy - fy) / (H * 0.42), 0, 1) ** 1.4
    img = Image.composite(borroso, nitido, Image.fromarray((mask * 255).astype(np.uint8)))
    d = ImageDraw.Draw(img)
    # rótulo de fuente de la cita (permitido por la regla de créditos: forma parte de la narración)
    d.rounded_rectangle([60 * S, H - 120 * S, 760 * S, H - 64 * S], radius=10 * S, fill=(0, 0, 0, 170))
    d.text((84 * S, H - 92 * S), 'Fuente: Infobae / EFE, 04/12/2026 · resumen', font=F(FI, 26), fill=(235, 235, 235, 255), anchor='lm')
    band = Image.new('RGBA', img.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
    for k in range(230 * S): bd.line([(0, k), (W, k)], fill=(0, 0, 0, int(200 * (1 - k / (230 * S)) ** 1.6)))
    img = img.convert('RGBA'); img.alpha_composite(band); d = ImageDraw.Draw(img)
    d.text((W / 2, 104 * S), 'LA ÚLTIMA FRASE', font=F(FA, 108), fill=(255, 255, 255, 255), anchor='mm')
    return final(img, 'M3_nota_policial_subrayado.png')



# ================================================================== v2 de las muestras (tras autocrítica)
import subprocess
CLIPS = os.path.join(os.path.dirname(AQUI), 'MATERIAL', 'clips')


def fotograma(nombre, pos=0.5):
    f = os.path.join(CLIPS, nombre + '.mp4')
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{d * pos:.2f}', '-i', f, '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True)
    import io
    return Image.open(io.BytesIO(r.stdout)).convert('RGB')


def textura_corcho2(h, w):
    r = np.random.default_rng(21)
    manchas = ruido(h, w, 220, 4, 22); medio = ruido(h, w, 40, 3, 23)
    t = 0.78 + 0.22 * (manchas - 0.5) * 2 * 0.6 + 0.12 * (medio - 0.5)
    col = np.stack([196 * t, 146 * t, 96 * t], -1)
    for dens, tam, val in ((0.03, 1.0, -70), (0.012, 1.8, -55), (0.02, 0.8, 40), (0.004, 2.6, -40)):
        g = (r.random((h, w)) < dens).astype(np.float32)
        g = np.asarray(Image.fromarray((g * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(tam * S / 2)), np.float32) / 255
        g = g / max(1e-6, g.max()); col += val * g[..., None]
    return col


def papel(w, h, rgb=(243, 236, 220), seed=0, fibra=0.03):
    pap = ruido(h, w, 30, 3, 100 + seed); fib = ruido(h, w, 3, 1, 200 + seed)
    t = 0.93 + 0.05 * pap + fibra * (fib - 0.5)
    return Image.fromarray(np.stack([rgb[0] * t, rgb[1] * t, rgb[2] * t, np.full_like(t, 255)], -1).clip(0, 255).astype(np.uint8), 'RGBA')


def ficha_indice(titulo, sub, seed):
    w, h = 470 * S, 290 * S; im = papel(w, h, seed=seed); d = ImageDraw.Draw(im)
    d.line([(0, 70 * S), (w, 70 * S)], fill=(210, 80, 80, 200), width=3 * S)
    for k in range(6): d.line([(0, (110 + 34 * k) * S), (w, (110 + 34 * k) * S)], fill=(150, 175, 210, 150), width=2 * S)
    d.text((26 * S, 40 * S), 'EXPEDIENTE', font=F(FMB, 24), fill=(120, 40, 40, 255), anchor='lm')
    d.text((26 * S, 128 * S), titulo, font=F(FA, 58), fill=(20, 20, 22, 255), anchor='lm')
    d.text((26 * S, 196 * S), sub, font=F(FM, 27), fill=(55, 52, 48, 255), anchor='lm')
    return im


def polaroid(titulo, sub, seed):
    w, h = 430 * S, 520 * S; im = papel(w, h, (247, 246, 240), seed, 0.015); d = ImageDraw.Draw(im)
    fx0, fy0, fx1, fy1 = 28 * S, 28 * S, w - 28 * S, 370 * S
    y, x = np.mgrid[0:fy1 - fy0, 0:fx1 - fx0].astype(np.float32)
    g = np.exp(-(((x - (fx1 - fx0) * 0.5) / ((fx1 - fx0) * 0.7)) ** 2 + ((y - (fy1 - fy0) * 0.35) / ((fy1 - fy0) * 0.8)) ** 2))
    foto = np.stack([30 + 40 * g, 34 + 44 * g, 40 + 52 * g], -1)
    im.paste(Image.fromarray(foto.astype(np.uint8)), (fx0, fy0)); d = ImageDraw.Draw(im)
    cx = (fx0 + fx1) / 2; d.ellipse([cx - 62 * S, 110 * S, cx + 62 * S, 234 * S], fill=(14, 15, 18, 255)); d.pieslice([cx - 130 * S, 220 * S, cx + 130 * S, 470 * S], 180, 360, fill=(14, 15, 18, 255))
    d.rectangle([fx0, fy0, fx1, fy1], outline=(0, 0, 0, 60), width=2 * S)
    d.text((w / 2, 416 * S), titulo, font=F(FA, 62), fill=(20, 20, 22, 255), anchor='mm')
    d.text((w / 2, 486 * S), sub, font=F(FM, 25), fill=(60, 56, 50, 255), anchor='mm')
    return im


def nota_adhesiva(lineas, seed):
    w = h = 330 * S; im = papel(w, h, (250, 222, 90), seed, 0.02); d = ImageDraw.Draw(im)
    a = np.asarray(im, np.float32); a[: int(h * 0.12), :, :3] *= 0.93; im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im)
    for k, (t, f, sz) in enumerate(lineas):
        d.text((26 * S, (78 + 72 * k) * S), t, font=F(f, sz), fill=(30, 28, 20, 255), anchor='lm')
    return im


def recorte_prensa(titular, sub, seed):
    w, h = 520 * S, 330 * S; im = papel(w, h, (226, 222, 210), seed, 0.05); d = ImageDraw.Draw(im)
    d.text((24 * S, 60 * S), titular, font=F(FA, 70), fill=(16, 16, 16, 255), anchor='lm')
    d.text((24 * S, 122 * S), sub, font=F(FIB, 24), fill=(40, 40, 40, 255), anchor='lm')
    r = np.random.default_rng(seed)
    for col in range(3):
        for k in range(7):
            x0 = (24 + col * 162) * S; y0 = (158 + 22 * k) * S
            d.line([(x0, y0), (x0 + (140 - r.integers(0, 40)) * S, y0)], fill=(90, 90, 90, 200), width=5 * S)
    # borde rasgado
    a = np.asarray(im).copy(); rr = np.random.default_rng(seed + 9)
    for xx in range(0, w, 3 * S):
        cut = int(abs(rr.normal(0, 5 * S))); a[h - cut:, xx:xx + 3 * S, 3] = 0
    return Image.fromarray(a)


def foto_impresa(img_rgb, w, h, pie, seed):
    marco = papel(w, h, (245, 244, 238), seed, 0.01); f = img_rgb.copy()
    f = f.resize((w - 40 * S, h - 110 * S), Image.LANCZOS)
    a = np.asarray(f, np.float32); g = a.mean(-1, keepdims=True); a = a * 0.7 + g * 0.3; f = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    marco.paste(f, (20 * S, 20 * S)); d = ImageDraw.Draw(marco)
    d.text((24 * S, h - 48 * S), pie, font=F(FM, 26), fill=(40, 38, 34, 255), anchor='lm')
    return marco


def muestra_corcho():
    base = textura_corcho2(H, W) * luz_flexo(H, W, W * 0.48, H * 0.36, W * 0.52, 0.30, 1.22)[..., None]
    base *= np.array([1.0, 0.95, 0.86])  # luz cálida de flexo
    img = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA')
    mapa = Image.open(os.path.join(AQUI, 'FILAS', 'mapa_atl.png')).convert('RGB')
    a_ = np.asarray(mapa, np.float32); a_ = 40 + a_ * 1.9; mapa = Image.fromarray(a_.clip(0, 255).astype(np.uint8)); dmp = ImageDraw.Draw(mapa)
    mw, mh = mapa.size; ruta = [(0.20, 0.78), (0.33, 0.50), (0.78, 0.30)]
    dmp.line([(x * mw, y * mh) for x, y in ruta], fill=(220, 30, 30), width=max(4, mw // 160), joint='curve')
    for x, y in ruta: dmp.ellipse([x * mw - mw / 80, y * mh - mw / 80, x * mw + mw / 80, y * mh + mw / 80], fill=(255, 210, 0))
    piezas = [  # (capa, centro, ángulo, profundidad 0 = foco)
        (ficha_indice('ESTREMERA', 'prisión · módulos 5 y 6', 1), (W * 0.20, H * 0.34), -5, 1),
        (nota_adhesiva([('PUNTO NEUTRO', FA, 50), ('JUDICIAL', FA, 50), ('oct. 2022', FM, 30)], 2), (W * 0.80, H * 0.30), 6, 1),
        (recorte_prensa('7 DETENIDOS', 'Madrid y Cantabria · 04/12/2026', 3), (W * 0.24, H * 0.77), 3, 1),
        (foto_impresa(mapa, 520 * S, 360 * S, 'Ecuador › Jamaica › Barcelona', 4), (W * 0.77, H * 0.76), -4, 1),
        (polaroid('ALCASEC', 'J. L. Huertas · apodo', 5), (W * 0.50, H * 0.53), 2, 0),
    ]
    lejos = Image.new('RGBA', img.size, (0, 0, 0, 0)); cerca = Image.new('RGBA', img.size, (0, 0, 0, 0))
    for capa, c, a, prof in piezas:
        pegar_con_sombra(cerca if prof == 0 else lejos, capa, c, a, off=(18 + 10 * (1 - prof), 28 + 14 * (1 - prof)), blur=26 + 14 * (1 - prof), opac=0.72)
    img.alpha_composite(lejos.filter(ImageFilter.GaussianBlur(2.2 * S)))
    # hilos y chinchetas (por detrás de la polaroid central)
    pins = [(W * 0.20, H * 0.34 - 128 * S), (W * 0.80, H * 0.30 - 150 * S), (W * 0.24, H * 0.77 - 150 * S), (W * 0.77, H * 0.76 - 170 * S), (W * 0.50, H * 0.53 - 245 * S)]
    capa_hilo = Image.new('RGBA', img.size, (0, 0, 0, 0)); dh = ImageDraw.Draw(capa_hilo)
    for k in range(4): hilo(dh, pins[4], pins[k], sag=40 + 15 * k, grosor=4)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 255)); sh.putalpha(capa_hilo.split()[-1].point(lambda v: int(v * 0.45)))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5 * S)), (9 * S, 16 * S)); img.alpha_composite(capa_hilo)
    img.alpha_composite(cerca)
    for k, p in enumerate(pins):
        pegar_con_sombra(img, chincheta((200, 30, 30) if k == 4 else (40, 90, 200)), p, 0, off=(6, 10), blur=6, opac=0.7, contacto=False)
    # círculo de rotulador SOLO en el nombre de la polaroid
    d = ImageDraw.Draw(img); r = np.random.default_rng(8); cx, cy = W * 0.50 + 4 * S, H * 0.53 + 158 * S
    for j in range(3):
        jj = r.normal(0, 3 * S, 4); d.ellipse([cx - 135 * S + jj[0], cy - 50 * S + jj[1], cx + 135 * S + jj[2], cy + 40 * S + jj[3]], outline=(205, 20, 20, 215), width=6 * S)
    img = vineta(img, 1.0).convert('RGBA')
    band = Image.new('RGBA', img.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
    for k in range(250 * S): bd.line([(0, k), (W, k)], fill=(0, 0, 0, int(200 * (1 - k / (250 * S)) ** 1.6)))
    img.alpha_composite(band); d = ImageDraw.Draw(img)
    d.text((W / 2, 100 * S), 'CÓMO LOS PILLAN', font=F(FA, 108), fill=(255, 255, 255, 255), anchor='mm')
    return final(img, 'M1_tablero_corcho.png')


def tarjeta_foto(img_rgb, w, h, borde, seed):
    t = Image.new('RGBA', (w, h), (0, 0, 0, 0)); f = img_rgb.copy()
    f = f.resize((w, h), Image.LANCZOS) if f.width / f.height < w / h else f.resize((int(f.width * h / f.height), h), Image.LANCZOS)
    f = f.crop(((f.width - w) // 2, 0, (f.width - w) // 2 + w, h))
    a = np.asarray(f, np.float32) / 255; a = a ** 1.1; a = a * np.array([0.86, 0.95, 1.08]); f = Image.fromarray((a * 255).clip(0, 255).astype(np.uint8))
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=26 * S, fill=255)
    t.paste(f, (0, 0), m); d = ImageDraw.Draw(t)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=26 * S, outline=borde, width=4 * S)
    sh = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    for k in range(int(h * 0.45)): ds.line([(0, h - k), (w, h - k)], fill=(0, 0, 0, int(170 * (1 - k / (h * 0.45)) ** 1.5)))
    t.alpha_composite(Image.composite(sh, Image.new('RGBA', (w, h), (0, 0, 0, 0)), m))
    return t


def muestra_diagrama():
    bg = fotograma('PUERTO_N_380829', 0.5).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(14 * S))
    a = np.asarray(bg, np.float32) * 0.32 * np.array([0.75, 0.9, 1.15]); img = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA')
    fotos = [fotograma('CELDA_202987', 0.4), fotograma('PANTALLA_391370', 0.5), fotograma('GRUAS_AMANECER_360823', 0.5)]
    nodos = [('movil', 'EL MÓVIL', 'una celda de Estremera'), ('sistema', 'EL SISTEMA', 'la intranet de la terminal'), ('puerto', 'EL PUERTO', 'contenedores y conductores')]
    xs = [W * 0.18, W * 0.50, W * 0.82]; cy = H * 0.50; tw, th = 420 * S, 300 * S
    # cable de datos con flujo luminoso
    flujo = Image.new('RGBA', img.size, (0, 0, 0, 0)); df = ImageDraw.Draw(flujo)
    for a_, b_ in ((xs[0], xs[1]), (xs[1], xs[2])):
        x0, x1 = a_ + tw / 2 + 14 * S, b_ - tw / 2 - 14 * S
        df.line([(x0, cy), (x1, cy)], fill=(255, 204, 0, 90), width=4 * S)
        for k in range(int((x1 - x0) / (34 * S))):
            xx = x0 + k * 34 * S; df.line([(xx, cy), (xx + 16 * S, cy)], fill=(255, 214, 40, 255), width=8 * S)
    px = xs[1] + tw / 2 + 14 * S + 0.65 * (xs[2] - xs[1] - tw - 28 * S)
    df.ellipse([px - 18 * S, cy - 18 * S, px + 18 * S, cy + 18 * S], fill=(255, 246, 200, 255))
    img.alpha_composite(brillo(flujo, 22, 1.8)); img.alpha_composite(flujo)
    for k, ((tipo, tit, sub), x, f) in enumerate(zip(nodos, xs, fotos)):
        borde = (255, 204, 0, 255) if k == 2 else (200, 220, 255, 140)
        t = tarjeta_foto(f, tw, th, borde, k)
        ic = icono(tipo, 120); badge = Image.new('RGBA', (150 * S, 150 * S), (0, 0, 0, 0)); db = ImageDraw.Draw(badge)
        db.ellipse([0, 0, 150 * S - 1, 150 * S - 1], fill=(12, 18, 30, 230), outline=borde, width=4 * S); badge.alpha_composite(ic, (15 * S, 15 * S))
        if k == 2:
            halo = Image.new('RGBA', (tw + 240 * S, th + 240 * S), (0, 0, 0, 0)); ImageDraw.Draw(halo).rounded_rectangle([120 * S, 120 * S, 120 * S + tw, 120 * S + th], radius=26 * S, outline=(255, 204, 0, 255), width=12 * S)
            img.alpha_composite(brillo(halo, 34, 1.7), (int(x - tw / 2 - 120 * S), int(cy - th / 2 - 120 * S)))
        pegar_con_sombra(img, t, (x, cy), 0, off=(0, 34), blur=44, opac=0.8, contacto=False)
        pegar_con_sombra(img, badge, (x, cy - th / 2), 0, off=(0, 10), blur=14, opac=0.7, contacto=False)
        d = ImageDraw.Draw(img)
        d.text((x, cy + th / 2 + 72 * S), tit, font=F(FA, 70), fill=YEL + (255,) if k == 2 else (255, 255, 255, 255), anchor='mm')
        d.text((x, cy + th / 2 + 128 * S), sub, font=F(FI, 30), fill=(190, 205, 225, 255), anchor='mm')
    d = ImageDraw.Draw(img)
    d.text((W / 2, 112 * S), 'DEL MÓVIL AL PUERTO', font=F(FA, 104), fill=(255, 255, 255, 255), anchor='mm')
    return final(img, 'M2_diagrama_movil_sistema_puerto.png')


def partir(texto, fnt, ancho, d):
    out, ln = [], ''
    for w_ in texto.split():
        t = (ln + ' ' + w_).strip()
        if d.textlength(t, font=fnt) <= ancho: ln = t
        else: out.append(ln); ln = w_
    if ln: out.append(ln)
    return out


def muestra_nota():
    vet = ruido(H, W, 18, 4, 41); lin = (np.sin(np.linspace(0, 70, W))[None, :] * 0.5 + 0.5) * 0.12
    t = 0.5 + 0.38 * vet + lin
    mesa = np.stack([74 * t, 49 * t, 32 * t], -1) * luz_flexo(H, W, W * 0.42, H * 0.38, W * 0.55, 0.22, 1.35)[..., None]
    img = Image.fromarray(mesa.clip(0, 255).astype(np.uint8)).convert('RGBA')
    pw, ph = 1320 * S, 1700 * S; hoja = papel(pw, ph, (247, 244, 236), 51, 0.02); d = ImageDraw.Draw(hoja)
    m = 96 * S; ancho = pw - 2 * m; fn = F(FM, 34); fb = F(FMB, 34)
    d.rectangle([m, 90 * S, pw - m, 160 * S], fill=(24, 24, 28, 255))
    d.text((m + 24 * S, 125 * S), 'RESUMEN DEL CANAL · NO ES EL TEXTO LITERAL', font=F(FIB, 28), fill=(255, 204, 0, 255), anchor='lm')
    d.text((m, 220 * S), 'Nota de la Policía Nacional · 04/12/2026', font=F(FM, 30), fill=(70, 70, 70, 255), anchor='lm')
    d.text((m, 300 * S), 'OPERACIÓN WAYRA', font=F(FMB, 46), fill=(20, 20, 20, 255), anchor='lm')
    y = 390 * S
    for par in ['La Policía Nacional, con el centro penitenciario, detiene a una red que, según la investigación, metía droga en la prisión en folios impregnados enviados por correo.',
                'Siete detenidos en Madrid y Cantabria.']:
        for ln in partir(par, fn, ancho, d):
            d.text((m, y), ln, font=fn, fill=(38, 38, 40, 255), anchor='lm'); y += 56 * S
        y += 30 * S
    clave = partir('Según la investigación, uno de los internos accedía a la intranet de un puerto español y ofrecía sus servicios a organizaciones de narcotráfico.', fb, ancho, d)
    capa = Image.new('RGBA', hoja.size, (0, 0, 0, 0)); dm = ImageDraw.Draw(capa); r = np.random.default_rng(5)
    for k, ln in enumerate(clave):
        wl = d.textlength(ln, font=fb); yy = y + k * 56 * S
        for j in range(5):
            o = r.normal(0, 2 * S); dm.line([(m - 10 * S, yy + o), (m + wl + 12 * S, yy + o + r.normal(0, 3 * S))], fill=(255, 224, 30, 68), width=42 * S)
    hoja.alpha_composite(capa.filter(ImageFilter.GaussianBlur(1.2 * S))); d = ImageDraw.Draw(hoja)
    for k, ln in enumerate(clave):
        yy = y + k * 56 * S; d.text((m, yy), ln, font=fb, fill=(18, 18, 20, 255), anchor='lm')
        if 'un puerto español' in ln:
            x0 = m + d.textlength(ln.split('un puerto español')[0], font=fb); x1 = x0 + d.textlength('un puerto español', font=fb)
            for j in range(3):
                jj = r.normal(0, 3 * S, 4); d.ellipse([x0 - 22 * S + jj[0], yy - 38 * S + jj[1], x1 + 22 * S + jj[2], yy + 38 * S + jj[3]], outline=(200, 22, 22, 225), width=6 * S)
    # encuadre: plano medio sobre la frase clave, hoja girada, la parte baja sale de cuadro
    pegar_con_sombra(img, hoja, (W * 0.54, H * 0.80 + 110 * S), -3, off=(28, 42), blur=44, opac=0.78)
    nit = img.copy(); bor = img.filter(ImageFilter.GaussianBlur(6 * S))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    mask = np.clip((np.abs(yy - H * 0.66) / (H * 0.55)) ** 2 + (np.abs(xx - W * 0.5) / (W * 0.62)) ** 4, 0, 1)
    img = Image.composite(bor, nit, Image.fromarray((mask * 255).astype(np.uint8))).convert('RGBA')
    band = Image.new('RGBA', img.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
    for k in range(190 * S): bd.line([(0, k), (W, k)], fill=(0, 0, 0, int(170 * (1 - k / (190 * S)) ** 1.6)))
    img.alpha_composite(band); d = ImageDraw.Draw(img)
    d.text((70 * S, 86 * S), 'LA ÚLTIMA FRASE', font=F(FA, 96), fill=(255, 255, 255, 255), anchor='lm')
    d.text((W - 70 * S, 70 * S), 'Resumen del canal', font=F(FIB, 26), fill=(255, 204, 0, 255), anchor='rm')
    d.text((W - 70 * S, 106 * S), 'Fuente: nota policial recogida por Infobae / EFE, 04/12/2026', font=F(FI, 24), fill=(225, 225, 225, 255), anchor='rm')
    return final(img, 'M3_nota_policial_subrayado.png')



def muestra_nota():
    """v3 (veracidad, Operaciones 27/12): no imita un documento oficial. Es una FICHA DEL CANAL en el tablero de corcho:
    «LO QUE DICE LA NOTA (resumen)», con la fuente visible y el texto en nuestras palabras."""
    base = textura_corcho2(H, W) * luz_flexo(H, W, W * 0.5, H * 0.45, W * 0.55, 0.30, 1.22)[..., None]
    base *= np.array([1.0, 0.95, 0.86]); img = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA')
    # piezas de contexto desenfocadas al fondo
    lejos = Image.new('RGBA', img.size, (0, 0, 0, 0))
    pegar_con_sombra(lejos, recorte_prensa('7 DETENIDOS', 'Madrid y Cantabria', 3), (W * 0.12, H * 0.30), -6, opac=0.6)
    pegar_con_sombra(lejos, polaroid('ALCASEC', 'apodo', 5), (W * 0.90, H * 0.70), 7, opac=0.6)
    img.alpha_composite(lejos.filter(ImageFilter.GaussianBlur(4 * S)))
    fw, fh = 1240 * S, 620 * S; fi = papel(fw, fh, (244, 238, 222), 61, 0.03); d = ImageDraw.Draw(fi)
    for k in range(14): d.line([(0, (210 + 40 * k) * S), (fw, (210 + 40 * k) * S)], fill=(150, 175, 210, 110), width=2 * S)
    d.line([(90 * S, 0), (90 * S, fh)], fill=(210, 80, 80, 150), width=3 * S)
    d.rectangle([0, 0, fw, 118 * S], fill=(26, 26, 30, 255))
    d.text((120 * S, 60 * S), 'LO QUE DICE LA NOTA', font=F(FA, 66), fill=(255, 255, 255, 255), anchor='lm')
    d.text((fw - 40 * S, 60 * S), 'RESUMEN', font=F(FIB, 30), fill=(255, 204, 0, 255), anchor='rm')
    d.text((120 * S, 166 * S), 'Policía Nacional · 04/12/2026 · vía Infobae / EFE', font=F(FIB, 28), fill=(120, 40, 40, 255), anchor='lm')
    fn = F(FM, 34); fb = F(FMB, 36); x = 120 * S; ancho = fw - x - 60 * S
    filas = [('·  Siete detenidos en Madrid y Cantabria.', fn), ('·  Droga en prisión en folios impregnados por correo.', fn)]
    y = 250 * S
    for t, f in filas:
        d.text((x, y), t, font=f, fill=(38, 38, 40, 255), anchor='lm'); y += 62 * S
    y += 26 * S
    clave = partir('·  Uno de los internos, según la policía, accedía a la intranet de un puerto español y ofrecía sus servicios al narcotráfico.', fb, ancho, d)
    capa = Image.new('RGBA', fi.size, (0, 0, 0, 0)); dm = ImageDraw.Draw(capa); r = np.random.default_rng(5)
    for k, ln in enumerate(clave):
        wl = d.textlength(ln, font=fb); yy = y + k * 62 * S
        for j in range(5):
            o = r.normal(0, 2 * S); dm.line([(x - 10 * S, yy + o), (x + wl + 12 * S, yy + o + r.normal(0, 3 * S))], fill=(255, 224, 30, 70), width=44 * S)
    fi.alpha_composite(capa.filter(ImageFilter.GaussianBlur(1.2 * S))); d = ImageDraw.Draw(fi)
    for k, ln in enumerate(clave):
        yy = y + k * 62 * S; d.text((x, yy), ln, font=fb, fill=(18, 18, 20, 255), anchor='lm')
        if 'un puerto español' in ln:
            x0 = x + d.textlength(ln.split('un puerto español')[0], font=fb); x1 = x0 + d.textlength('un puerto español', font=fb)
            for j in range(3):
                jj = r.normal(0, 3 * S, 4); d.ellipse([x0 - 22 * S + jj[0], yy - 40 * S + jj[1], x1 + 22 * S + jj[2], yy + 40 * S + jj[3]], outline=(200, 22, 22, 225), width=6 * S)
    pegar_con_sombra(img, fi, (W * 0.50, H * 0.55), -1.5, off=(22, 34), blur=34, opac=0.75)
    for p_ in [(W * 0.50 - 560 * S, H * 0.55 - 300 * S), (W * 0.50 + 560 * S, H * 0.55 - 316 * S)]:
        pegar_con_sombra(img, chincheta((200, 30, 30)), p_, 0, off=(6, 10), blur=6, opac=0.7, contacto=False)
    img = vineta(img, 1.0).convert('RGBA')
    band = Image.new('RGBA', img.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
    for k in range(200 * S): bd.line([(0, k), (W, k)], fill=(0, 0, 0, int(190 * (1 - k / (200 * S)) ** 1.6)))
    img.alpha_composite(band); d = ImageDraw.Draw(img)
    d.text((W / 2, 92 * S), 'LA ÚLTIMA FRASE', font=F(FA, 100), fill=(255, 255, 255, 255), anchor='mm')
    return final(img, 'M3_nota_policial_subrayado.png')


if __name__ == '__main__':
    for f in (muestra_corcho, muestra_diagrama, muestra_nota):
        print(f())
