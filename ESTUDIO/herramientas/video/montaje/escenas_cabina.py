"""Jager Aviación · escenas de cabina en 2,5D (fotogramas de prueba para «Solo en la cabina», 27/12/2026).
Ilustración cinematográfica por capas, sin modelos 3D ni maniquíes: siluetas a contraluz, pantallas con brillo,
grano y viñeta. Cada escena se dibuja a 2x y se reduce (antialias). Uso:
    python3 escenas_cabina.py cabina|puerta|pasillo salida.png [--desplome 0..1]
"""
import sys, math, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1920, 1080
K = 2                      # supermuestreo
WW, HH = W * K, H * K
FUENTE = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'


def capa():
    return Image.new('RGBA', (WW, HH), (0, 0, 0, 0))


def brillo(img, r, fuerza=1.0):
    """Halo: desenfoque gaussiano de la capa sumado encima (bloom barato)."""
    a = np.asarray(img).astype(np.float32)
    b = cv2.GaussianBlur(a, (0, 0), r * K)
    return Image.fromarray(np.clip(a + b * fuerza, 0, 255).astype(np.uint8), 'RGBA')


def suma(base, *capas):
    for c in capas:
        base = Image.alpha_composite(base, c)
    return base


def degradado_v(c0, c1, y0=0, y1=None):
    y1 = HH if y1 is None else y1
    g = np.zeros((HH, WW, 4), np.float32)
    t = np.clip((np.arange(HH)[:, None] - y0) / max(1, (y1 - y0)), 0, 1)
    for i in range(3):
        g[..., i] = c0[i] + (c1[i] - c0[i]) * t
    g[..., 3] = 255
    return Image.fromarray(g.astype(np.uint8), 'RGBA')


def acabado(img, grano=7, vineta=0.55, semilla=1):
    """Reducción, aberración cromática leve, viñeta y grano de película."""
    im = img.convert('RGB').resize((W, H), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    # aberración cromática: canal rojo un pelo hacia fuera
    M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, 1.0015)
    a[..., 0] = cv2.warpAffine(a[..., 0], M, (W, H), borderMode=cv2.BORDER_REFLECT)
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= (1 - vineta * np.clip(d - 0.35, 0, 1) ** 1.6)[..., None]
    rng = np.random.default_rng(semilla)
    a += rng.normal(0, grano, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


# ---------------------------------------------------------------- piezas comunes
def silueta_piloto(dr, cx, base_y, esc, inclinar=0.0, gorra=False, col=(6, 9, 14, 255)):
    """Cabeza con cascos, cuello y hombros vistos de espaldas (polígono suave). inclinar: radianes (desplome)."""
    def rot(px, py):
        x, y = px - cx, py - base_y
        c, s = math.cos(inclinar), math.sin(inclinar)
        return cx + x * c - y * s, base_y + x * s + y * c
    s = esc
    # hombros y espalda (trapecio redondeado)
    hombros = [(-150, 0), (-142, -60), (-120, -95), (-60, -120), (60, -120), (120, -95), (142, -60), (150, 0)]
    dr.polygon([rot(cx + x * s, base_y + y * s) for x, y in hombros] + [rot(cx + 150 * s, base_y + 40 * s), rot(cx - 150 * s, base_y + 40 * s)], fill=col)
    # cuello
    dr.polygon([rot(cx + x * s, base_y + y * s) for x, y in [(-26, -110), (26, -110), (24, -150), (-24, -150)]], fill=col)
    # cabeza (elipse aproximada con polígono para poder rotarla)
    hx, hy, rx, ry = 0, -205, 52, 64
    cab = [(hx + rx * math.cos(a), hy + ry * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 48)]
    dr.polygon([rot(cx + x * s, base_y + y * s) for x, y in cab], fill=col)
    # diadema de los cascos y auriculares
    arco = [(hx + 58 * math.cos(a), hy - 4 + 70 * math.sin(a)) for a in np.linspace(math.pi * 1.05, math.pi * 1.95, 24)]
    dr.line([rot(cx + x * s, base_y + y * s) for x, y in arco], fill=col, width=int(14 * s))
    for lado in (-1, 1):
        aur = [(lado * 56 + 16 * math.cos(a), -200 + 26 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 24)]
        dr.polygon([rot(cx + x * s, base_y + y * s) for x, y in aur], fill=col)


def borde_luz(sil_img, col, r, desde='abajo', fuerza=0.9):
    """Luz de recorte: el contorno de la silueta se tiñe del color de las pantallas."""
    a = np.asarray(sil_img)[..., 3].astype(np.float32) / 255
    k = int(r * K) | 1
    er = cv2.erode(a, np.ones((k, k), np.uint8))
    borde = np.clip(a - er, 0, 1)
    yy = np.linspace(0, 1, HH)[:, None]
    grad = (yy if desde == 'abajo' else 1 - yy)
    borde = cv2.GaussianBlur(borde * (0.4 + 0.6 * grad), (0, 0), 2 * K) * fuerza
    out = np.zeros((HH, WW, 4), np.float32)
    out[..., :3] = col
    out[..., 3] = np.clip(borde * 255, 0, 255)
    return Image.fromarray(out.astype(np.uint8), 'RGBA')


def pantalla(dr, x, y, w, h, tipo, rng):
    """Pantalla de cabina genérica (sin marcas): horizonte artificial, navegación o motor."""
    dr.rectangle([x, y, x + w, y + h], fill=(4, 8, 12, 255))
    m = int(w * 0.05)
    if tipo == 'pfd':
        cxp, cyp = x + w / 2, y + h * 0.48
        dr.rectangle([x + m, y + m, x + w - m, cyp], fill=(40, 110, 200, 255))
        dr.rectangle([x + m, cyp, x + w - m, y + h - m], fill=(120, 72, 30, 255))
        dr.line([x + m, cyp, x + w - m, cyp], fill=(240, 240, 240, 255), width=3 * K)
        for i in range(-3, 4):
            yy = cyp + i * h * 0.07
            dr.line([cxp - w * (0.12 if i % 2 else 0.2), yy, cxp + w * (0.12 if i % 2 else 0.2), yy], fill=(230, 230, 230, 230), width=2 * K)
        dr.line([cxp - w * 0.3, cyp, cxp - w * 0.1, cyp], fill=(255, 200, 0, 255), width=6 * K)
        dr.line([cxp + w * 0.1, cyp, cxp + w * 0.3, cyp], fill=(255, 200, 0, 255), width=6 * K)
        dr.rectangle([x + m, y + m, x + m + w * 0.14, y + h - m], fill=(30, 34, 40, 255))
        dr.rectangle([x + w - m - w * 0.14, y + m, x + w - m, y + h - m], fill=(30, 34, 40, 255))
    elif tipo == 'nd':
        cxp, cyp = x + w / 2, y + h * 0.78
        for r_ in (0.25, 0.45, 0.65):
            rr = w * r_
            dr.arc([cxp - rr, cyp - rr, cxp + rr, cyp + rr], 200, 340, fill=(220, 220, 220, 200), width=2 * K)
        pts = [(cxp, cyp), (cxp + w * 0.08, cyp - h * 0.3), (cxp + w * 0.02, cyp - h * 0.55), (cxp + w * 0.12, cyp - h * 0.75)]
        dr.line(pts, fill=(255, 63, 210, 255), width=4 * K)
        dr.polygon([(cxp, cyp - 14 * K), (cxp - 10 * K, cyp + 8 * K), (cxp + 10 * K, cyp + 8 * K)], fill=(255, 220, 0, 255))
        for _ in range(5):
            px, py = x + rng.uniform(0.15, 0.85) * w, y + rng.uniform(0.15, 0.6) * h
            dr.ellipse([px - 4 * K, py - 4 * K, px + 4 * K, py + 4 * K], outline=(63, 208, 255, 255), width=2 * K)
    else:   # motor / avisos
        for i in range(2):
            cxp, cyp, rr = x + w * (0.3 + 0.4 * i), y + h * 0.32, w * 0.15
            dr.arc([cxp - rr, cyp - rr, cxp + rr, cyp + rr], 150, 390, fill=(230, 230, 230, 230), width=3 * K)
            dr.line([cxp, cyp, cxp + rr * 0.8, cyp - rr * 0.3], fill=(80, 255, 120, 255), width=3 * K)
        for j in range(4):
            yy = y + h * (0.62 + j * 0.08)
            dr.line([x + w * 0.12, yy, x + w * (0.3 + rng.uniform(0.1, 0.5)), yy], fill=(80, 255, 120, 220), width=3 * K)


# ---------------------------------------------------------------- escena 1: cabina desde atrás
def cabina(desplome=0.0, semilla=3):
    rng = np.random.default_rng(semilla)
    base = degradado_v((2, 5, 10), (1, 2, 4))
    # cielo nocturno por el parabrisas
    cielo = capa(); d = ImageDraw.Draw(cielo)
    ventana = [(560 * K, 120 * K), (1360 * K, 120 * K), (1560 * K, 430 * K), (360 * K, 430 * K)]
    d.polygon(ventana, fill=(10, 22, 40, 255))
    cielo_g = degradado_v((8, 18, 38), (40, 60, 90), 120 * K, 430 * K)
    mask = Image.new('L', (WW, HH), 0); ImageDraw.Draw(mask).polygon(ventana, fill=255)
    cielo = Image.composite(cielo_g, cielo, mask)
    d = ImageDraw.Draw(cielo)
    for _ in range(140):     # estrellas
        x, y = rng.uniform(400, 1520) * K, rng.uniform(125, 330) * K
        if mask.getpixel((int(x), int(y))):
            r = rng.uniform(0.6, 1.8) * K; v = int(rng.uniform(120, 255))
            d.ellipse([x - r, y - r, x + r, y + r], fill=(v, v, min(255, v + 20), 255))
    # nubes bajas con luz de luna
    nubes = capa(); dn = ImageDraw.Draw(nubes)
    for _ in range(60):
        x, y = rng.uniform(380, 1540) * K, rng.uniform(360, 430) * K
        rx, ry = rng.uniform(60, 180) * K, rng.uniform(10, 26) * K
        dn.ellipse([x - rx, y - ry, x + rx, y + ry], fill=(70, 90, 120, 60))
    nubes = Image.fromarray(cv2.GaussianBlur(np.asarray(nubes), (0, 0), 10 * K))
    nubes = Image.composite(nubes, capa(), mask)
    # estructura: marco del parabrisas, techo, panel
    est = capa(); de = ImageDraw.Draw(est)
    de.polygon([(0, 0), (WW, 0), (WW, 140 * K), (1360 * K, 120 * K), (560 * K, 120 * K), (0, 140 * K)], fill=(12, 15, 20, 255))
    de.polygon([(0, 140 * K), (560 * K, 120 * K), (360 * K, 430 * K), (0, 520 * K)], fill=(10, 13, 18, 255))
    de.polygon([(WW, 140 * K), (1360 * K, 120 * K), (1560 * K, 430 * K), (WW, 520 * K)], fill=(10, 13, 18, 255))
    de.line([(960 * K, 120 * K), (960 * K, 430 * K)], fill=(12, 15, 20, 255), width=26 * K)   # montante central
    # visera (glareshield) y panel
    de.polygon([(250 * K, 470 * K), (1670 * K, 470 * K), (1720 * K, 540 * K), (200 * K, 540 * K)], fill=(16, 18, 22, 255))
    de.polygon([(200 * K, 540 * K), (1720 * K, 540 * K), (1800 * K, 760 * K), (120 * K, 760 * K)], fill=(22, 25, 30, 255))
    # pedestal central y palancas de gases
    de.polygon([(820 * K, 760 * K), (1100 * K, 760 * K), (1180 * K, HH), (740 * K, HH)], fill=(18, 20, 24, 255))
    pant = capa(); dp = ImageDraw.Draw(pant)
    xs = [(250, 'pfd'), (470, 'nd'), (840, 'eng'), (1210, 'nd'), (1430, 'pfd')]
    for x, t in xs:
        pantalla(dp, x * K, 575 * K, 210 * K, 165 * K, t, rng)
    # aviso ámbar encendido en la visera
    dp.rounded_rectangle([905 * K, 490 * K, 1015 * K, 520 * K], 4 * K, fill=(255, 176, 0, 255))
    pant = brillo(pant, 14, 0.9)
    gas = capa(); dg = ImageDraw.Draw(gas)
    for i, dx in enumerate((-60, -20, 20, 60)):
        x = 960 * K + dx * K
        dg.line([(x, 820 * K), (x + 6 * K, 700 * K)], fill=(8, 10, 13, 255), width=16 * K)
        dg.rounded_rectangle([x - 20 * K, 690 * K, x + 30 * K, 712 * K], 6 * K, fill=(10, 12, 15, 255))
    # asientos y pilotos
    sil = capa(); ds = ImageDraw.Draw(sil)
    for cx in (520, 1400):
        ds.rounded_rectangle([(cx - 190) * K, 640 * K, (cx + 190) * K, HH + 40 * K], 60 * K, fill=(5, 7, 10, 255))   # respaldo
        ds.rounded_rectangle([(cx - 120) * K, 560 * K, (cx + 120) * K, 700 * K], 40 * K, fill=(5, 7, 10, 255))       # reposacabezas
    silp = capa(); dsp = ImageDraw.Draw(silp)
    silueta_piloto(dsp, 1400 * K, 760 * K, 1.7 * K, inclinar=0.0)                          # piloto derecho (copiloto)
    if desplome <= 0:
        silueta_piloto(dsp, 520 * K, 760 * K, 1.7 * K)                                     # comandante en su asiento
    rim = borde_luz(Image.alpha_composite(sil, silp), (90, 200, 255), 5, 'arriba', 0.8)
    img = suma(base, cielo, nubes, est, pant, gas, sil, silp, rim)
    # luz difusa de pantallas sobre todo
    glow = capa(); dgl = ImageDraw.Draw(glow)
    dgl.ellipse([300 * K, 520 * K, 1620 * K, 900 * K], fill=(40, 120, 200, 40))
    glow = Image.fromarray(cv2.GaussianBlur(np.asarray(glow), (0, 0), 80 * K))
    img = Image.alpha_composite(img, glow)
    return acabado(img, semilla=semilla)


# ---------------------------------------------------------------- escena 2: puerta blindada desde la cabina de pasaje
def puerta(semilla=5):
    rng = np.random.default_rng(semilla)
    base = degradado_v((38, 36, 34), (14, 13, 12))
    est = capa(); d = ImageDraw.Draw(est)
    # paredes de la galera en perspectiva (punto de fuga al centro)
    vx, vy = 960 * K, 470 * K
    d.polygon([(0, 0), (520 * K, 150 * K), (520 * K, 930 * K), (0, HH)], fill=(52, 50, 47, 255))        # pared izquierda
    d.polygon([(WW, 0), (1400 * K, 150 * K), (1400 * K, 930 * K), (WW, HH)], fill=(46, 44, 41, 255))    # pared derecha
    d.polygon([(0, HH), (520 * K, 930 * K), (1400 * K, 930 * K), (WW, HH)], fill=(28, 27, 26, 255))      # suelo
    d.polygon([(0, 0), (520 * K, 150 * K), (1400 * K, 150 * K), (WW, 0)], fill=(60, 58, 55, 255))        # techo
    d.rectangle([520 * K, 150 * K, 1400 * K, 930 * K], fill=(66, 64, 60, 255))                           # mamparo frontal
    # paneles de la pared
    for x in (560, 1260):
        d.rectangle([x * K, 200 * K, (x + 100) * K, 880 * K], outline=(80, 78, 74, 255), width=3 * K)
    # puerta blindada
    d.rounded_rectangle([760 * K, 230 * K, 1160 * K, 930 * K], 10 * K, fill=(74, 76, 78, 255))
    d.rounded_rectangle([775 * K, 245 * K, 1145 * K, 915 * K], 8 * K, outline=(54, 56, 58, 255), width=4 * K)
    # manilla, mirilla y placa
    d.rounded_rectangle([1100 * K, 560 * K, 1125 * K, 640 * K], 8 * K, fill=(40, 42, 44, 255))
    d.ellipse([948 * K, 380 * K, 972 * K, 404 * K], fill=(14, 15, 16, 255))
    # rejilla de ventilación
    for j in range(6):
        d.line([(860 * K, (820 + j * 12) * K), (1060 * K, (820 + j * 12) * K)], fill=(50, 52, 54, 255), width=4 * K)
    # textura metálica: ruido estirado en vertical
    ruido = (rng.normal(0, 1, (HH // 8, WW // 8)) * 6).astype(np.float32)
    ruido = cv2.resize(cv2.GaussianBlur(ruido, (1, 9), 0), (WW, HH))
    # teclado a la derecha de la puerta
    tec = capa(); dt = ImageDraw.Draw(tec)
    dt.rounded_rectangle([1205 * K, 470 * K, 1305 * K, 640 * K], 8 * K, fill=(24, 25, 27, 255))
    for i in range(4):
        for j in range(3):
            x, y = (1220 + j * 28) * K, (490 + i * 34) * K
            dt.rounded_rectangle([x, y, x + 20 * K, y + 24 * K], 4 * K, fill=(70, 160, 190, 200))
    luz = capa(); dl = ImageDraw.Draw(luz)
    dl.ellipse([1246 * K, 616 * K, 1264 * K, 634 * K], fill=(255, 30, 30, 255))      # LED rojo
    luz = brillo(luz, 10, 2.2)
    tec = brillo(tec, 5, 0.5)
    # luz cenital cálida de la galera
    cen = capa(); dc = ImageDraw.Draw(cen)
    dc.ellipse([560 * K, 60 * K, 1360 * K, 520 * K], fill=(255, 210, 150, 70))
    cen = Image.fromarray(cv2.GaussianBlur(np.asarray(cen), (0, 0), 90 * K))
    img = suma(base, est)
    a = np.asarray(img).astype(np.float32); a[..., :3] += ruido[..., None]
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA')
    img = suma(img, tec, luz, cen)
    return acabado(img, vineta=0.65, semilla=semilla)


# ---------------------------------------------------------------- escena 3: pasillo con nucas hacia la puerta
def pasillo(semilla=7):
    rng = np.random.default_rng(semilla)
    base = degradado_v((10, 16, 28), (4, 6, 10))
    vx, vy = 960 * K, 500 * K
    est = capa(); d = ImageDraw.Draw(est)
    # techo y portaequipajes
    d.polygon([(0, 0), (WW, 0), (1120 * K, 420 * K), (800 * K, 420 * K)], fill=(30, 36, 48, 255))
    d.polygon([(0, 0), (800 * K, 420 * K), (800 * K, 470 * K), (0, 330 * K)], fill=(38, 44, 58, 255))
    d.polygon([(WW, 0), (1120 * K, 420 * K), (1120 * K, 470 * K), (WW, 330 * K)], fill=(34, 40, 54, 255))
    # tira de luz ambiente azul bajo los portaequipajes
    luz = capa(); dl = ImageDraw.Draw(luz)
    dl.line([(0, 335 * K), (800 * K, 472 * K)], fill=(80, 130, 255, 200), width=6 * K)
    dl.line([(WW, 335 * K), (1120 * K, 472 * K)], fill=(80, 130, 255, 200), width=6 * K)
    # puerta del fondo (cerrada) con su luz
    d.rectangle([880 * K, 430 * K, 1040 * K, 640 * K], fill=(58, 60, 64, 255))
    dl.ellipse([1048 * K, 520 * K, 1058 * K, 530 * K], fill=(255, 40, 40, 255))
    # suelo del pasillo
    d.polygon([(860 * K, 640 * K), (1060 * K, 640 * K), (1250 * K, HH), (670 * K, HH)], fill=(18, 20, 28, 255))
    luz = brillo(luz, 12, 1.4)
    # filas de asientos con nucas (de atrás hacia delante, cada fila más grande)
    filas = capa(); df = ImageDraw.Draw(filas)
    nfilas = 9
    for i in range(nfilas):
        t = i / (nfilas - 1)
        esc = 0.18 + 1.0 * t ** 1.8
        yb = (600 + 520 * t ** 1.6) * K
        tono = int(10 + 22 * (1 - t))
        col = (tono, tono + 3, tono + 8, 255)
        for lado in (-1, 1):
            xin = vx + lado * (90 + 470 * t ** 1.7) * K          # borde del pasillo
            for k in range(3):                                   # tres asientos por lado
                cx = xin + lado * (140 + k * 250) * esc * K
                df.rounded_rectangle([cx - 115 * esc * K, yb - 230 * esc * K, cx + 115 * esc * K, yb + 260 * esc * K], int(40 * esc * K) + 1, fill=col)
                if rng.random() < 0.82:                          # nuca del pasajero (no todos los asientos ocupados)
                    hx = cx + rng.uniform(-15, 15) * esc * K; hy = yb - (250 + rng.uniform(-10, 25)) * esc * K
                    rx, ry = 52 * esc * K, 62 * esc * K
                    df.ellipse([hx - rx, hy - ry, hx + rx, hy + ry], fill=(max(0, tono - 6), max(0, tono - 5), tono, 255))
    rim = borde_luz(filas, (90, 140, 255), 3, 'arriba', 0.6)
    img = suma(base, est, filas, rim, luz)
    return acabado(img, vineta=0.6, semilla=semilla)


if __name__ == '__main__':
    escena, salida = sys.argv[1], sys.argv[2]
    dsp = float(sys.argv[sys.argv.index('--desplome') + 1]) if '--desplome' in sys.argv else 0.0
    im = {'cabina': lambda: cabina(dsp), 'puerta': puerta, 'pasillo': pasillo}[escena]()
    im.save(salida)
    print(salida)
