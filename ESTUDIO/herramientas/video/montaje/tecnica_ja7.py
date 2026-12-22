"""Jager Aviación · Aloha 243 (22/12/2026): un solo «mundo» continuo con cámara que viaja (fórmula de Muse del 22/12).

ja7_mundo: el 737 en vuelo visto de lado, con escenas encadenadas en el mismo espacio:
  'crucero' · 'estallido' (el techo se desprende) · 'sin_techo' · 'descenso' (altímetro bajando) · 'aproximacion' (Maui) · 'pista'.
ja7_grieta: primer plano de la piel con tres filas de remaches y una grieta que avanza por la fila superior.
ja7_junta: corte de la junta solapada (pegado + remaches) que «respira» con cada ciclo de presión, con contador de ciclos.

Datos: NTSB AAR-89/03. Todo es recreación o esquema; el avión no es el real.
"""
import math, random
from PIL import Image, ImageDraw
import estilo_ja as J
import vuelo_ja as V
import tecnica_ja as T
from estilo_ja import (W, H, F, B6, B6B, BCX, CYAN, AMB, WHT, GRY, RED, cl, ease, ease_back)

_base, _pie, _fin = T._base, T._pie, T._fin
_eb0 = ease_back
ease_back = lambda x: max(0.0, _eb0(x))
PIEL = (226, 230, 236)
AZUL_LIB = (40, 90, 160)


def _cielo(d, u, modo):
    if modo in ('aproximacion', 'pista'):
        top, bot = (96, 150, 210), (190, 214, 236)
    else:
        top, bot = (40, 96, 178), (150, 190, 230)
    for y in range(0, H, 8):
        k = y / H
        c = tuple(int(top[i] + (bot[i] - top[i]) * k) for i in range(3))
        d.rectangle([0, y, W, y + 8], fill=c + (255,))
    random.seed(3)
    for i in range(14):           # nubes con paralaje: dan movimiento continuo
        y = random.uniform(80, H - 120); s = random.uniform(0.4, 1.0)
        x = (random.uniform(0, W * 1.6) - u * 420 * s) % (W + 600) - 300
        for j in range(5):
            r = 60 * s + j * 12
            d.ellipse([x + j * 50 * s - r, y - r * 0.45, x + j * 50 * s + r, y + r * 0.45], fill=(255, 255, 255, int(110 * s)))


def _avion(d, cx, cy, e, u, techo=1.0, temblor=0.0, motor_izq=True, flaps=0.0, tren=0.0, capa=None):
    """737-200 de lado (morro a la derecha). e = escala. techo: 1 entero, 0 sin la sección superior."""
    sx = lambda x: cx + x * e
    sy = lambda y: cy + y * e + temblor * math.sin(u * 47 + x_hash(y))
    L = 900
    # fuselaje
    body = [(sx(-L / 2), sy(-40)), (sx(L / 2 - 90), sy(-55)), (sx(L / 2 - 20), sy(-30)), (sx(L / 2), sy(5)), (sx(L / 2 - 40), sy(45)),
            (sx(-L / 2 + 60), sy(50)), (sx(-L / 2), sy(20))]
    d.polygon(body, fill=PIEL + (255,))
    d.line([(sx(-L / 2 + 40), sy(8)), (sx(L / 2 - 30), sy(8))], fill=AZUL_LIB + (255,), width=max(2, int(9 * e)))
    # deriva y estabilizador
    d.polygon([(sx(-L / 2 + 10), sy(-40)), (sx(-L / 2 + 120), sy(-45)), (sx(-L / 2 + 40), sy(-210)), (sx(-L / 2 - 30), sy(-210))], fill=AZUL_LIB + (255,))
    d.polygon([(sx(-L / 2 - 20), sy(0)), (sx(-L / 2 + 110), sy(-5)), (sx(-L / 2 + 120), sy(10)), (sx(-L / 2 - 40), sy(15))], fill=(190, 196, 206, 255))
    # ventanillas
    for i in range(26):
        x = -L / 2 + 120 + i * 26
        if 125 <= x <= 330 and techo < 0.5:
            continue
        d.rounded_rectangle([sx(x), sy(-22), sx(x + 10), sy(-8)], 3, fill=(40, 50, 70, 255))
    d.polygon([(sx(L / 2 - 75), sy(-38)), (sx(L / 2 - 35), sy(-30)), (sx(L / 2 - 40), sy(-18)), (sx(L / 2 - 80), sy(-24))], fill=(30, 40, 60, 255))
    # ala y motores (JT8D, largos y finos)
    d.polygon([(sx(-60), sy(25)), (sx(130), sy(25)), (sx(-40), sy(140)), (sx(-110), sy(140))], fill=(200, 205, 214, 255))
    if flaps > 0:
        d.polygon([(sx(-110), sy(140)), (sx(-40), sy(140)), (sx(-60), sy(140 + 40 * flaps)), (sx(-130), sy(140 + 40 * flaps))], fill=(180, 186, 196, 255))
    for k, dx in enumerate((0, 1)):
        col = (150, 156, 168) if (k == 1 or motor_izq) else (100, 104, 112)
        d.rounded_rectangle([sx(20 - dx * 10), sy(62 + dx * 14), sx(170 - dx * 10), sy(98 + dx * 14)], int(16 * e), fill=col + (255,))
    if tren > 0:
        for gx in (60, L / 2 - 150):
            d.line([(sx(gx), sy(48)), (sx(gx), sy(48 + 70 * tren))], fill=(60, 60, 66, 255), width=max(2, int(8 * e)))
            r = 16 * e
            d.ellipse([sx(gx) - r, sy(48 + 70 * tren) - r, sx(gx) + r, sy(48 + 70 * tren) + r], fill=(24, 24, 28, 255))
    # hueco del techo: desde detrás de la puerta delantera (x≈330) hacia atrás unos 5,5 m (x≈130), casi hasta el ala
    if techo < 1.0 and capa is not None:
        a = 1 - techo
        x0, x1 = 130, 330
        base = sy(-2 + 52 * (1 - a))
        borr = ImageDraw.Draw(capa)
        borr.polygon([(sx(x0), sy(-80)), (sx(x1), sy(-80)), (sx(x1), base), (sx(x0), base)], fill=(0, 0, 0, 0))
        y_a, y_b = sorted((base, sy(10)))
        d.rectangle([sx(x0), y_a, sx(x1), y_b], fill=(40, 44, 54, 255))       # suelo e interior
        for i in range(6):        # respaldos de asientos asomando
            x = x0 + 12 + i * 32
            d.rectangle([sx(x), base - 24 * e * a, sx(x + 12), base + 6 * e + 0.01], fill=(80, 92, 120, 255))
        d.line([(sx(x0), base), (sx(x1), base)], fill=(230, 234, 240, 255), width=max(2, int(3 * e)))
        for xx in (x0, x1):       # bordes rasgados
            for j in range(6):
                yy = base - j * 8 * e
                d.line([(sx(xx), yy), (sx(xx + (6 if xx == x0 else -6)), yy - 4 * e)], fill=(200, 204, 210, 255), width=max(1, int(2 * e)))


def x_hash(y):
    return (y * 0.37) % 6.28


def mundo(img, u, D, p):
    """p: escena, cam=((z0, x0, y0), (z1, x1, y1)) interpolada sobre D, alt=(a0, a1) para el altímetro, rotulo"""
    esc = p.get('escena', 'crucero')
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im, 'RGBA')
    _cielo(d, u, esc)
    k = ease(cl(u / max(D, 0.1)))
    (z0, x0, y0), (z1, x1, y1) = p.get('cam', ((1.0, 0, 0), (1.12, 0, 0)))
    z = z0 + (z1 - z0) * k; ox = x0 + (x1 - x0) * k; oy = y0 + (y1 - y0) * k
    cx, cy = W / 2 + ox, H / 2 + oy
    if esc in ('aproximacion', 'pista'):
        # mar e isla de Maui (esquema) que se acerca
        d.rectangle([0, H * 0.72, W, H], fill=(30, 90, 140, 255))
        isx = W * 0.8 - (1300 * k if esc == 'aproximacion' else 1300)
        d.polygon([(isx - 500, H * 0.72), (isx - 200, H * 0.62), (isx + 300, H * 0.60), (isx + 900, H * 0.72)], fill=(70, 120, 70, 255))
        if esc == 'pista':
            d.rectangle([0, H * 0.70, W, H], fill=(70, 120, 70, 255))
            d.rectangle([0, H * 0.78, W, H * 0.86], fill=(60, 64, 72, 255))
            for i in range(12):
                xx = (i * 220 - u * 900) % (W + 200) - 100
                d.rectangle([xx, H * 0.815, xx + 110, H * 0.825], fill=WHT + (220,))
    techo = 1.0
    tem = 0.0
    if esc == 'estallido':
        te = p.get('t_estallido', 0.8)
        techo = 1 - ease(cl((u - te) / 0.35))
        tem = 6 if u > te else 0
        if u > te:   # restos y aislamiento gris saliendo hacia atrás
            random.seed(11)
            for i in range(60):
                vx = random.uniform(300, 1400); vy = random.uniform(-500, 200); tt = u - te
                px = cx + 230 * z - vx * tt; py = cy - 60 * z + vy * tt + 260 * tt * tt
                r = random.uniform(4, 16)
                col = random.choice([(150, 150, 156), (210, 214, 220), (120, 124, 130)])
                d.rectangle([px - r, py - r * 0.6, px + r, py + r * 0.6], fill=col + (230,))
            if u - te < 0.4:
                q = 1 - (u - te) / 0.4
                d.ellipse([cx + 230 * z - 260 * q, cy - 80 * z - 160 * q, cx + 230 * z + 260 * q, cy - 80 * z + 160 * q], fill=(255, 255, 255, int(200 * q)))
    elif esc != 'crucero':
        techo = 0.0
        tem = 3.0 if esc in ('sin_techo', 'descenso', 'aproximacion') else 1.0
    if esc == 'sin_techo' or (esc == 'estallido' and techo < 0.5):
        for i in range(18):   # flujo de aire sobre el hueco
            yy = cy - 70 * z - i * 9 * z
            xx = (cx + 340 * z - ((u * 1600 + i * 137) % (900 * z)))
            d.line([(xx, yy), (xx - 120 * z, yy)], fill=(255, 255, 255, 150), width=3)
    ang = {'descenso': -10, 'aproximacion': -3, 'pista': 0}.get(esc, 0)
    capa = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dc = ImageDraw.Draw(capa, 'RGBA')
    _avion(dc, cx, cy, z, u, techo=techo, temblor=tem, motor_izq=(esc not in ('aproximacion', 'pista')),
           flaps=(0.5 if esc in ('aproximacion', 'pista') else 0.0), tren=(1.0 if esc in ('aproximacion', 'pista') else 0.0), capa=capa)
    if ang:
        capa = capa.rotate(ang, center=(cx, cy), resample=Image.BICUBIC)
    im = im.convert('RGBA'); im.alpha_composite(capa); im = im.convert('RGB'); d = ImageDraw.Draw(im, 'RGBA')
    if p.get('alt'):
        a0, a1 = p['alt']
        alt = a0 + (a1 - a0) * k
        d.rounded_rectangle([W - 420, 60, W - 60, 220], 18, fill=(10, 14, 20, 200))
        d.text((W - 240, 110), f'{int(alt):,} FT'.replace(',', '.'), font=F(BCX, 70), fill=(AMB if a1 < a0 else WHT) + (255,), anchor='mm')
        d.text((W - 240, 180), p.get('alt_pie', 'ALTITUD'), font=F(B6B, 26), fill=GRY + (255,), anchor='mm')
    if p.get('rotulo'):
        q = ease_back(cl((u - 0.2) / 0.4))
        d.text((W / 2, H - 140), p['rotulo'], font=F(BCX, int(72 * q) + 1), fill=WHT + (255,), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0))
    _pie(d, 'RECREACIÓN · AVIÓN GENÉRICO, NO ES EL REAL')
    return _fin(img, im, u, D)


def grieta(img, u, D, p):
    """Piel del fuselaje en primer plano: 3 filas de remaches y una grieta que avanza por la fila superior. p: titulo"""
    im = Image.new('RGB', (W, H), (176, 182, 192)); d = ImageDraw.Draw(im, 'RGBA')
    off = u * 40      # la cámara se desliza
    for y in range(0, H, 6):
        d.line([(0, y), (W, y)], fill=(180 + (y // 6) % 3, 186, 196, 255))
    filas = [420, 500, 580]
    for fy in filas:
        for i in range(-2, 32):
            x = i * 70 - off % 70
            d.ellipse([x - 9, fy - 9, x + 9, fy + 9], fill=(150, 156, 166, 255), outline=(120, 124, 132, 255), width=2)
    d.line([(0, 380), (W, 380)], fill=(140, 146, 156, 255), width=4)    # borde de la solapa
    k = ease(cl((u - 0.5) / max(D - 1.2, 0.5)))
    xe = 100 + (W - 200) * k
    pts = []
    x = 100
    random.seed(5)
    while x < xe:
        pts.append((x, filas[0] + random.uniform(-6, 6))); x += 22
    if len(pts) > 1:
        d.line(pts, fill=(20, 20, 22, 255), width=5)
    d.text((60, 60), p.get('titulo', 'UNA GRIETA EN LA FILA DE REMACHES'), font=F(BCX, 64), fill=(20, 24, 30, 255))
    _pie(d, 'RECREACIÓN · ESQUEMA DE LA JUNTA S-10L · NTSB AAR-89/03')
    return _fin(img, im, u, D)


def junta(img, u, D, p):
    """Corte de la junta solapada: dos chapas, pegado y remaches. Respira con cada ciclo; el pegado se despega,
    aparece corrosión y grietas. p: ciclos (número final), fase 'respira' | 'falla'; titulo"""
    im, d = _base()
    fase = p.get('fase', 'respira')
    resp = 0.5 + 0.5 * math.sin(u * 5)
    cy = 560 - 30 * resp
    d.rectangle([140, cy - 60, 1200, cy - 20], fill=(200, 206, 216, 255))          # chapa superior
    d.rectangle([700, cy - 20, 1780, cy + 20], fill=(188, 194, 204, 255))          # chapa inferior
    sep = 0 if fase == 'respira' else 14 * ease(cl((u - 0.6) / 1.5))
    d.rectangle([700, cy - 22 - sep, 1200, cy - 18], fill=(230, 190, 90, 255) if sep < 4 else (120, 90, 40, 255))   # pegado
    for i, x in enumerate((780, 950, 1120)):
        d.rectangle([x - 10, cy - 70, x + 10, cy + 30], fill=(140, 146, 156, 255))
        if fase == 'falla' and u > 1.6 + i * 0.4:
            d.line([(x + 10, cy - 50), (x + 60, cy - 54)], fill=RED + (255,), width=4)
    if fase == 'falla' and u > 1.0:
        random.seed(2)
        for _ in range(int(40 * cl((u - 1.0) / 1.5))):
            x = random.uniform(710, 1190); r = random.uniform(4, 10)
            d.ellipse([x - r, cy - 20 - r, x + r, cy - 20 + r], fill=(150, 90, 40, 200))
    n = p.get('ciclos', 89680)
    c = int(n * ease(cl(u / max(D - 0.8, 0.5)))) if fase == 'respira' else n
    d.text((W / 2, 220), f'{c:,}'.replace(',', '.'), font=F(BCX, 130), fill=WHT + (255,), anchor='mm')
    d.text((W / 2, 320), 'CICLOS · DESPEGUES Y ATERRIZAJES', font=F(B6B, 34), fill=AMB + (255,), anchor='mm')
    lab = 'PEGADA Y REMACHADA (3 FILAS)' if fase == 'respira' else 'PEGADO SUELTO · CORROSIÓN · GRIETAS'
    d.text((W / 2, 860), lab, font=F(BCX, 60), fill=(WHT if fase == 'respira' else RED) + (255,), anchor='mm')
    d.text((60, 50), p.get('titulo', 'LA JUNTA DEL FUSELAJE'), font=F(BCX, 64), fill=WHT + (255,))
    _pie(d, 'ESQUEMA · NTSB AAR-89/03 · NO A ESCALA')
    return _fin(img, im, u, D)


ANIM = dict(ja7_mundo=mundo, ja7_grieta=grieta, ja7_junta=junta)
J.M.ANIM.update(ANIM)
J.M.CENTRALES |= set(ANIM)
V.LLENAS |= set(ANIM)
J.MotorJA.LLENAS = V.LLENAS
J.M.CONVIVEN |= {(a, b) for a in ANIM for b in V.ENCIMA}
