"""Jager Aviación · animaciones técnicas por código (18/12/2026): ala con flaps, curva de sustentación, pistas paralelas,
indicadores N1, pseudocódigo, redundancia y mapa de Mallorca. Mismo estilo «expediente de vuelo» (estilo_ja).
Todas se mueven de principio a fin (D-MONTAJE-JA-3: nada quieto más de 3–4 s).
"""
import math, random
import numpy as np
from PIL import Image, ImageDraw
import estilo_ja as J
import vuelo_ja as V
from estilo_ja import (W, H, F, B6, B6B, BCX, NAVY, NAVY2, GRID, CYAN, MAG, AMB, WHT, GRY, RED, ICE, cl, capa, pegar, tw, txt,
                       ease, ease_back, fade, avion_icono)

FONDO = (8, 20, 34)


def _base():
    im = Image.new('RGB', (W, H), FONDO); d = ImageDraw.Draw(im, 'RGBA')
    for x in range(0, W, 80):
        d.line([(x, 0), (x, H)], fill=GRID + (110,), width=1)
    for y in range(0, H, 80):
        d.line([(0, y), (W, y)], fill=GRID + (110,), width=1)
    return im, d


def _pie(d, s='ESQUEMA · NO A ESCALA'):
    d.text((W - 40, H - 40), s, font=F(B6, 22), fill=GRY + (220,), anchor='rd')


def _fin(img, im, u, D):
    a = fade(u, D, 0.3, 0.3)
    return Image.blend(img, im, a) if a < 1 else im


# ------------------------------------------------------------------ ala en corte con flaps y slats
POS = ['0', '1', '2', '3', 'MÁX']


def _perfil(cx, cy, c, ang=0.0):
    """Perfil alar (NACA-ish) de cuerda c centrado en cx,cy."""
    pts_s, pts_i = [], []
    for i in range(41):
        x = i / 40
        yt = 0.13 * (0.2969 * math.sqrt(x) - 0.126 * x - 0.3516 * x ** 2 + 0.2843 * x ** 3 - 0.1036 * x ** 4) / 0.2
        yc = 0.04 * (2 * 0.4 * x - x ** 2) / 0.16 if x < 0.4 else 0.04 * ((1 - 0.8) + 0.8 * x - x ** 2) / 0.36
        pts_s.append((x, yc + yt)); pts_i.append((x, yc - yt))
    out = pts_s + pts_i[::-1]
    ca, sa = math.cos(ang), math.sin(ang)
    return [(cx + (x - 0.5) * c * ca + y * c * sa, cy - y * c * ca + (x - 0.5) * c * sa) for x, y in out]


def ala(img, u, D, p):
    """Corte del ala. p: etapas=[(t, n)] con n 0–4 (posición de la palanca), bloqueado (t) o None, titulo, flujo"""
    im, d = _base()
    etapas = p.get('etapas', [(0, 0)])
    n = 0.0
    for t0, v in etapas:
        if u >= t0:
            prev = n; n = prev + (v - prev) * ease(cl((u - t0) / 0.9))
    bloq = p.get('bloqueado')
    if bloq is not None and u >= bloq:
        n = min(n, 0.0)
    cx, cy, c = W * 0.38, H * 0.52, 880
    k = n / 4
    # flujo de aire (líneas que se curvan más cuanto más sale el flap)
    for i in range(9):
        y0 = cy - 230 + i * 58
        pts = []
        for xx in range(0, W + 40, 40):
            off = (xx - u * 520) % 80
            dist = math.exp(-((xx - cx) / 420) ** 2)
            pts.append((xx - off * 0, y0 - dist * (60 + 120 * k) * (1 if y0 < cy else 0.4) + dist * 90 * k * (0 if y0 < cy else 1)))
        for a_, b_ in zip(pts, pts[1:]):
            if int((a_[0] - u * 300) / 40) % 2 == 0:
                d.line([a_, b_], fill=CYAN + (90,), width=3)
    # slat (borde de ataque) y flap (borde de salida)
    ala_pts = _perfil(cx, cy, c)
    d.polygon(ala_pts, fill=(196, 206, 220, 255), outline=WHT + (255,))
    sx, sy = cx - c * 0.5 - 40 * k, cy + 10 + 30 * k
    d.polygon(_perfil(sx, sy, 150, -0.5 * k), fill=(170, 180, 196, 255), outline=WHT + (200,))
    fx, fy = cx + c * 0.5 + 60 * k, cy + 40 * k + 10
    ang = 0.55 * k
    d.polygon(_perfil(fx + 40, fy + 60 * math.sin(ang), 300, ang), fill=(170, 180, 196, 255) if bloq is None or u < bloq else (200, 120, 120, 255),
              outline=WHT + (200,))
    # etiquetas
    d.text((sx - 80, sy - 120), 'SLAT', font=F(B6B, 34), fill=CYAN + (255,), anchor='mm')
    d.text((fx + 160, fy + 170), 'FLAP', font=F(B6B, 34), fill=CYAN + (255,), anchor='mm')
    # palanca
    px, py = 1700, 300
    d.rounded_rectangle([px - 70, py - 40, px + 70, py + 480], 18, fill=(20, 32, 48, 255), outline=GRY + (255,), width=3)
    for i, s in enumerate(POS):
        yy = py + i * 105
        d.text((px - 100, yy), s, font=F(B6B, 30), fill=(WHT if abs(i - n) < 0.5 else GRY) + (255,), anchor='rm')
        d.line([(px - 40, yy), (px + 40, yy)], fill=GRY + (255,), width=3)
    ny = py + n * 105 if bloq is None or u < bloq else py + max(etapas[-1][1], 1) * 105
    d.rounded_rectangle([px - 55, ny - 22, px + 55, ny + 22], 10, fill=AMB + (255,))
    d.text((px, py - 80), 'PALANCA', font=F(B6B, 28), fill=WHT + (255,), anchor='mm')
    if bloq is not None and u >= bloq:
        kk = ease_back(cl((u - bloq) / 0.4))
        x0, y0 = fx + 40, fy + 40
        r = 90 * kk
        d.line([(x0 - r, y0 - r), (x0 + r, y0 + r)], fill=RED + (255,), width=16)
        d.line([(x0 - r, y0 + r), (x0 + r, y0 - r)], fill=RED + (255,), width=16)
        d.text((W / 2, 140), p.get('aviso', 'LOS FLAPS NO SALEN'), font=F(BCX, 110), fill=RED + (int(255 * cl((u - bloq) / 0.3)),), anchor='mm')
    elif p.get('titulo'):
        d.text((W / 2, 140), p['titulo'], font=F(BCX, 90), fill=WHT + (255,), anchor='mm')
    _pie(d)
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ curva sustentación / velocidad
def curva(img, u, D, p):
    im, d = _base()
    x0, y0, x1, y1 = 300, 860, 1500, 200
    d.line([(x0, y0), (x1 + 40, y0)], fill=WHT + (255,), width=4)
    d.line([(x0, y0), (x0, y1 - 40)], fill=WHT + (255,), width=4)
    d.text((x1 + 40, y0 + 40), 'VELOCIDAD', font=F(B6B, 32), fill=WHT + (255,), anchor='rm')
    d.text((x0 - 20, y1 - 60), 'SUSTENTACIÓN', font=F(B6B, 32), fill=WHT + (255,), anchor='lm')
    k = ease(cl(u / 2.2))
    pts = [(x0 + (x1 - x0) * v, y0 - (y0 - y1) * v * v) for v in np.linspace(0, k, 60)]
    if len(pts) > 1:
        d.line(pts, fill=CYAN + (255,), width=8)
    if u > 2.4:
        kk = ease(cl((u - 2.4) / 0.8))
        for v, col, lab in ((1.0, AMB, 'VELOCIDAD x1'), (0.5, MAG, 'MITAD DE VELOCIDAD')):
            x = x0 + (x1 - x0) * v; y = y0 - (y0 - y1) * v * v
            d.line([(x, y0), (x, y0 - (y0 - y) * kk)], fill=col + (200,), width=3)
            d.line([(x0, y), (x0 + (x - x0) * kk, y)], fill=col + (200,), width=3)
            d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=col + (int(255 * kk),))
            d.text((x + 30, y - 10), lab, font=F(B6B, 30), fill=col + (int(255 * kk),), anchor='ls')
    if u > 3.4:
        kk = ease_back(cl((u - 3.4) / 0.4))
        d.text((620, 430), '¼', font=F(BCX, int(260 * kk) + 1), fill=MAG + (255,), anchor='mm')
        d.text((620, 590), 'DE SUSTENTACIÓN', font=F(B6B, 36), fill=MAG + (int(255 * kk),), anchor='mm')
    _pie(d, 'ESQUEMA · LA SUSTENTACIÓN CRECE CON EL CUADRADO DE LA VELOCIDAD')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ pistas paralelas de Palma (vista cenital)
def pistas(img, u, D, p):
    """p: fase 'oferta'|'eleccion'|'aterriza', bomberos bool"""
    im, d = _base()
    fase = p.get('fase', 'oferta')
    pistas_ = [('24R', 3270, 330, CYAN), ('24L', 3000, 640, AMB)]
    esc = 0.42
    for nom, largo, y, col in pistas_:
        L = largo * esc; x0 = W / 2 + L / 2; x1 = W / 2 - L / 2      # pista 24: se aterriza hacia el oeste (derecha → izquierda)
        sel = (fase == 'oferta' and nom == '24R') or (fase != 'oferta' and nom == '24L')
        k = ease(cl(u / 0.6))
        d.rectangle([x1, y - 45, x1 + (x0 - x1) * k, y + 45], fill=(46, 52, 60, 255), outline=(col if sel else GRY) + (255,), width=5 if sel else 2)
        for i in range(0, int((x0 - x1) * k) - 60, 60):
            d.line([(x1 + i + 20, y), (x1 + i + 50, y)], fill=WHT + (200,), width=4)
        d.text((x0 + 30, y), nom, font=F(BCX, 80), fill=(col if sel else GRY) + (255,), anchor='lm')
        d.text((W / 2, y + 90), f'{largo:,} m'.replace(',', '.'), font=F(B6B, 40), fill=(col if sel else GRY) + (int(255 * k),), anchor='mm')
    if fase == 'oferta':
        kk = ease(cl((u - 1.0) / 0.5))
        d.text((W / 2, 140), 'OFRECIDA: 24R, LA MÁS LARGA', font=F(BCX, 90), fill=CYAN + (int(255 * kk),), anchor='mm')
    elif fase == 'eleccion':
        kk = ease(cl((u - 0.6) / 0.5))
        d.text((W / 2, 140), 'ELEGIDA: 24L', font=F(BCX, 100), fill=AMB + (int(255 * kk),), anchor='mm')
        if u > 1.6:
            q = ease_back(cl((u - 1.6) / 0.4))
            d.text((W / 2, 900), '¿POR QUÉ?', font=F(BCX, int(110 * q) + 1), fill=WHT + (255,), anchor='mm')
    else:   # aterriza
        k = cl(u / max(D - 0.5, 0.1))
        y = 640; x = W + 200 - (W + 400) * ease(k)
        avion_icono(d, x, y, 70, -math.pi / 2, WHT)
        d.text((W / 2, 140), '10:28 · TOMA EN LA 24L', font=F(BCX, 90), fill=WHT + (255,), anchor='mm')
    if p.get('bomberos'):
        for i in range(3):
            bx = 520 + i * 160; by = 800
            on = (int(u * 4) + i) % 2
            d.rounded_rectangle([bx, by, bx + 110, by + 50], 8, fill=(230, 60, 40, 255))
            d.ellipse([bx + 40, by - 18, bx + 70, by + 4], fill=((80, 160, 255) if on else (255, 220, 80)) + (255,))
        d.text((1050, 825), 'BOMBEROS EN POSICIÓN', font=F(B6B, 34), fill=WHT + (255,), anchor='lm')
    _pie(d, 'ESQUEMA · NO A ESCALA · PISTAS DE PALMA (AIP)')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ indicadores de motor (N1)
def _dial(d, cx, cy, r, v, col, lab, apagado=False):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(14, 20, 28, 255), outline=GRY + (255,), width=4)
    for i in range(11):
        a = math.radians(210 - i * 24)
        d.line([(cx + (r - 26) * math.cos(a), cy - (r - 26) * math.sin(a)), (cx + (r - 6) * math.cos(a), cy - (r - 6) * math.sin(a))],
               fill=WHT + (200,), width=3)
    a = math.radians(210 - 240 * cl(v / 100))
    d.line([(cx, cy), (cx + (r - 30) * math.cos(a), cy - (r - 30) * math.sin(a))], fill=col + (255,), width=10)
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=col + (255,))
    d.text((cx, cy + r * 0.55), f'{v:4.1f}', font=F(B6B, 46), fill=col + (255,), anchor='mm')
    d.text((cx, cy - r - 40), lab, font=F(B6B, 32), fill=WHT + (255,), anchor='mm')
    if apagado:
        d.text((cx, cy + r + 50), 'APAGADO', font=F(BCX, 70), fill=RED + (255,), anchor='mm')


def n1(img, u, D, p):
    """p: fase 'descenso' (bajan despacio y saltan las banderas) | 'toma' (los dos a cero)"""
    im, d = _base()
    fase = p.get('fase', 'descenso')
    if fase == 'descenso':
        obj = 25.0
        real = 25 + 45 * math.exp(-u / 2.6)
        esperado = 25 + 45 * math.exp(-u / 0.9)
        for i, cx in enumerate((W * 0.30, W * 0.70)):
            _dial(d, cx, 520, 240, real, AMB if u > 1.6 else WHT, f'MOTOR {"IZQ" if i == 0 else "DCHO"} · N1 %')
            d.text((cx, 870), f'ESPERADO EN TIERRA: {esperado:4.1f}', font=F(B6, 28), fill=GRY + (255,), anchor='mm')
            if u > 1.6:
                q = ease_back(cl((u - 1.6) / 0.35))
                d.rounded_rectangle([cx - 230, 70, cx + 230, 70 + 80 * q], 10, fill=RED + (230,))
                d.text((cx, 110), 'FALLO DETECTADO', font=F(BCX, int(60 * q) + 1), fill=WHT + (255,), anchor='mm')
        if u > 3.0:
            d.text((W / 2, 980), 'LA ALERTA SE QUEDA «ENGANCHADA»', font=F(BCX, 70), fill=AMB + (int(255 * cl((u - 3.0) / 0.4)),), anchor='mm')
    else:
        t0 = p.get('t0', 1.2)
        for i, cx in enumerate((W * 0.30, W * 0.70)):
            v = 25.0 if u < t0 else 25.0 * math.exp(-(u - t0) / 0.7)
            _dial(d, cx, 520, 240, v, RED if u > t0 else WHT, f'MOTOR {"IZQ" if i == 0 else "DCHO"} · N1 %', apagado=u > t0 + 0.8)
        if u < t0:
            d.text((W / 2, 140), 'PESO SOBRE LAS RUEDAS', font=F(BCX, 90), fill=CYAN + (255,), anchor='mm')
        else:
            d.text((W / 2, 140), 'LOS DOS MOTORES SE APAGAN', font=F(BCX, 90), fill=RED + (255,), anchor='mm')
    _pie(d, 'RECREACIÓN ILUSTRATIVA · NO SON LOS DATOS DEL VUELO')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ pseudocódigo
CODIGO = ['si palanca == RALENTÍ:', '    esperar que el motor baje de vueltas', '    si baja más despacio de lo previsto:',
          '        marcar("EMPUJE SIN CONTROL")      # ← no tiene en cuenta la altitud', '',
          'si marcado y peso_sobre_ruedas:', '    apagar_motor()', '', '# la marca solo se borra al apagar el motor']


def codigo(img, u, D, p):
    im, d = _base()
    d.rectangle([140, 120, W - 140, H - 140], fill=(6, 12, 20, 240), outline=CYAN + (180,), width=3)
    d.text((180, 160), 'PSEUDOCÓDIGO ILUSTRATIVO · NO ES EL CÓDIGO REAL', font=F(B6B, 28), fill=AMB + (255,))
    lineas = p.get('lineas', CODIGO); malo = p.get('malo', 3)
    cps = 34; t = 0.3
    for i, ln in enumerate(lineas):
        y = 240 + i * 74
        vis = J.escribir(ln, u - t, cps) if u > t else ''
        col = RED if (i == malo and u > t + len(ln) / cps) else (CYAN if ln.startswith('#') else WHT)
        if i == malo and u > t + len(ln) / cps:
            d.rectangle([170, y - 8, W - 170, y + 56], fill=RED + (50,))
        d.text((200, y), vis, font=F(B6, 40), fill=col + (255,))
        t += max(len(ln) / cps, 0.15)
    if int(u * 2) % 2 == 0:
        d.rectangle([200, 240 + len(lineas) * 74, 222, 240 + len(lineas) * 74 + 44], fill=CYAN + (255,))
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ redundancia: dos motores, un error
def redundancia(img, u, D, p):
    im, d = _base()
    for i, cx in enumerate((W * 0.30, W * 0.70)):
        k = ease(cl((u - i * 0.3) / 0.5))
        d.rounded_rectangle([cx - 260, 300, cx + 260, 700], 26, fill=(22, 34, 50, int(255 * k)), outline=GRY + (255,), width=4)
        d.text((cx, 350), f'MOTOR {i + 1}', font=F(BCX, 70), fill=WHT + (int(255 * k),), anchor='mm')
        chip = RED if u > 2.2 else CYAN
        d.rectangle([cx - 150, 450, cx + 150, 620], fill=(12, 20, 30, 255), outline=chip + (255,), width=5)
        for j in range(6):
            d.line([(cx - 150 + 25 + j * 50, 440), (cx - 150 + 25 + j * 50, 450)], fill=chip + (255,), width=5)
            d.line([(cx - 150 + 25 + j * 50, 620), (cx - 150 + 25 + j * 50, 630)], fill=chip + (255,), width=5)
        d.text((cx, 535), 'MISMO\nSOFTWARE', font=F(B6B, 38), fill=chip + (255,), anchor='mm', align='center')
    if u > 1.4:
        q = ease(cl((u - 1.4) / 0.8))
        d.line([(W / 2, 820), (W * 0.30 + (W / 2 - W * 0.30) * (1 - q), 640)], fill=RED + (255,), width=8)
        d.line([(W / 2, 820), (W * 0.70 - (W * 0.70 - W / 2) * (1 - q), 640)], fill=RED + (255,), width=8)
        d.ellipse([W / 2 - 40, 790, W / 2 + 40, 870], fill=RED + (255,))
        d.text((W / 2, 930), 'UN SOLO ERROR', font=F(BCX, 80), fill=RED + (255,), anchor='mm')
    d.text((W / 2, 170), p.get('titulo', 'DOS MOTORES · UN SOLO ERROR'), font=F(BCX, 100), fill=WHT + (255,), anchor='mm')
    _pie(d)
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ Mallorca y la espera sobre Capdepera
MALLORCA = [(2.33, 39.58), (2.38, 39.54), (2.50, 39.46), (2.60, 39.51), (2.66, 39.55), (2.74, 39.50), (2.79, 39.36), (2.99, 39.32),
            (3.05, 39.27), (3.17, 39.35), (3.27, 39.42), (3.37, 39.53), (3.47, 39.71), (3.30, 39.77), (3.12, 39.85), (3.21, 39.96),
            (3.00, 39.92), (2.80, 39.86), (2.69, 39.80), (2.50, 39.70)]
PALMA_LEPA = (2.74, 39.55); CAPDEPERA = (3.43, 39.70)


def _espera(c, r=0.07):
    return [(c[0] + r * 1.6 * math.cos(a), c[1] + r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 24)]


def mapa_mallorca(img, u, D, p):
    """Carta de Mallorca: llegada, frustrada, espera en Capdepera y vuelta a Palma. Esquema, no la trayectoria real."""
    cap = [('costa', MALLORCA, 0), ('punto', PALMA_LEPA, 'PALMA · LEPA', J.CYAN, 0.3)]
    fase = p.get('fase', 'llegada')
    if fase in ('llegada', 'frustrada', 'espera', 'vuelta'):
        cap.append(('ruta', [(2.2, 41.2), (2.6, 40.2), (2.95, 39.62), PALMA_LEPA], J.CYAN, 0.4, 2.4, 'DESDE LONDRES', False, (40, -60)))
    if fase in ('frustrada', 'espera', 'vuelta'):
        cap.append(('ruta', [PALMA_LEPA, (2.6, 39.45), (2.75, 39.62), (3.1, 39.72), CAPDEPERA], J.AMB, 0.3 if fase != 'frustrada' else 0.8,
                    0.4 if fase != 'frustrada' else 3.2, 'MOTOR Y AL AIRE', True, (-60, 80)))
    if fase in ('espera', 'vuelta'):
        cap.append(('punto', CAPDEPERA, 'CAPDEPERA', J.AMB, 0.2))
        cap.append(('ruta', _espera(CAPDEPERA) + _espera(CAPDEPERA), J.MAG, 0.6, 5.0 if fase == 'espera' else 0.7, 'ESPERAS', True, (60, -90)))
    if fase == 'vuelta':
        cap.append(('ruta', [CAPDEPERA, (3.2, 39.62), (3.0, 39.56), PALMA_LEPA], J.RED, 0.8, 3.6, 'FINAL MÁS LARGA · MÁS RÁPIDO', False, (0, 70)))
    cams = p.get('cams', [(0, 3.0, 39.62, 1150)])
    out = J.carta(img, u, D, dict(cams=cams, capas=cap, titulo=p.get('titulo', 'MALLORCA · 15 DIC 2026'), norte=True))
    return out


ANIM = dict(jt_ala=ala, jt_curva=curva, jt_pistas=pistas, jt_n1=n1, jt_codigo=codigo, jt_redundancia=redundancia, jt_mallorca=mapa_mallorca)
J.M.ANIM.update(ANIM)
J.M.CENTRALES |= set(ANIM)
V.LLENAS |= set(ANIM)
J.MotorJA.LLENAS = V.LLENAS
J.M.CONVIVEN |= {(a, b) for a in ANIM for b in V.ENCIMA}
