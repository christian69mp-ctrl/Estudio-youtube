"""Jager Aviación · animaciones de polizones (21/12/2026): hueco del tren, retícula de siluetas, las tres pruebas,
altura/frío/oxígeno, cuerpo que se enfría y fichas de casos. Mismo estilo que tecnica_ja; nada quieto más de 3–4 s.
Siluetas neutras: nunca se representa a una persona herida ni cayendo.
"""
import math
from PIL import Image, ImageDraw
import estilo_ja as J
import vuelo_ja as V
import tecnica_ja as T
from estilo_ja import (W, H, F, B6, B6B, BCX, CYAN, MAG, AMB, WHT, GRY, RED, ICE, cl, ease, ease_back)

_base, _pie, _fin = T._base, T._pie, T._fin
_eb0 = ease_back
ease_back = lambda x: max(0.0, _eb0(x))   # sin valores negativos (-0.0) que rompan rectángulos
NEUTRO = (150, 165, 185)


def silueta(d, x, y, s, col, a=255, encogida=False):
    """Persona esquemática (cabeza + cuerpo redondeado). encogida: sentada con las rodillas al pecho."""
    c = col + (a,)
    if encogida:
        d.ellipse([x - 0.22 * s, y - 0.62 * s, x + 0.22 * s, y - 0.18 * s], fill=c)
        d.rounded_rectangle([x - 0.38 * s, y - 0.16 * s, x + 0.38 * s, y + 0.5 * s], int(0.3 * s), fill=c)
    else:
        d.ellipse([x - 0.2 * s, y - 1.0 * s, x + 0.2 * s, y - 0.6 * s], fill=c)
        d.rounded_rectangle([x - 0.3 * s, y - 0.55 * s, x + 0.3 * s, y + 0.5 * s], int(0.25 * s), fill=c)


# ------------------------------------------------------------------ hueco del tren (corte lateral)
def tren(img, u, D, p):
    """p: fase 'sube' (el tren se recoge, el espacio libre se encoge, la compuerta se cierra) | 'baja' (se abre, hueco vacío);
    silueta bool; titulo"""
    im, d = _base()
    fase = p.get('fase', 'sube')
    # vientre del fuselaje
    fy = 300
    d.rectangle([0, 120, W, fy], fill=(196, 206, 220, 255))
    d.line([(0, fy), (W, fy)], fill=WHT + (255,), width=4)
    for x in range(60, W, 120):
        d.ellipse([x, 170, x + 34, 210], fill=(60, 90, 130, 255))
    # hueco
    hx0, hx1, hy0, hy1 = 420, 1500, fy, 700
    d.rectangle([hx0, hy0, hx1, hy1], fill=(18, 24, 32, 255), outline=GRY + (255,), width=4)
    for i in range(5):     # conductos hidráulicos
        yy = hy0 + 40 + i * 22
        d.line([(hx0 + 20, yy), (hx1 - 20, yy + (8 if i % 2 else -8))], fill=(200, 120, 60, 160), width=5)
    if fase == 'sube':
        k = ease(cl((u - 0.5) / 2.0))
    else:
        k = 1 - ease(cl((u - 0.4) / 2.0))
    # pata y rueda: pivota en (hx0+110, hy0+110); recogida = horizontal dentro del hueco
    px, py = hx0 + 110, hy0 + 110
    ang = math.radians(90 - 90 * k)
    L = 440
    rx, ry = px + L * math.cos(ang), py + L * math.sin(ang)
    d.line([(px, py), (rx, ry)], fill=(170, 176, 186, 255), width=46)
    d.line([(px, py), (rx, ry)], fill=(120, 126, 136, 255), width=18)
    d.ellipse([px - 34, py - 34, px + 34, py + 34], fill=(150, 156, 166, 255))
    gir = u * (6 * (1 - k)) if fase == 'sube' else u * 2
    r = 110
    d.ellipse([rx - r, ry - r, rx + r, ry + r], fill=(26, 26, 28, 255), outline=(70, 70, 74, 255), width=10)
    d.ellipse([rx - 50, ry - 50, rx + 50, ry + 50], fill=(150, 156, 166, 255))
    for j in range(5):
        a = gir + j * 2 * math.pi / 5
        d.line([(rx, ry), (rx + 46 * math.cos(a), ry + 46 * math.sin(a))], fill=(90, 96, 106, 255), width=6)
    # espacio libre: de casi todo el hueco al rincón inferior derecho
    lx0 = hx0 + 200 + (1150 - hx0 - 200) * k
    ly0 = hy0 + 20 + (250 - 20) * k
    if fase == 'sube' and p.get('espacio', True):
        d.rectangle([lx0, ly0, hx1 - 20, hy1 - 20], outline=CYAN + (255,), width=4)
        d.text((hx1 - 30, hy1 - 34), 'ESPACIO LIBRE', font=F(B6B, 30), fill=CYAN + (255,), anchor='rm')
        if p.get('silueta', True):
            sx_ = (lx0 + hx1 - 20) / 2 if k > 0.3 else hx1 - 170
            silueta(d, max(sx_, 1230), hy1 - 150, 190, NEUTRO, 230, encogida=True)
    # compuertas
    if fase == 'sube':
        kc = ease(cl((u - 2.6) / 0.6))
    else:
        kc = 1 - ease(cl(u / 0.5))
    dw = (hx1 - hx0) / 2
    d.polygon([(hx0, hy1), (hx0 + dw * kc, hy1), (hx0 + dw * kc - 10, hy1 + 30 * (1 - kc)), (hx0, hy1 + 320 * (1 - kc))], fill=(176, 186, 200, 255))
    d.polygon([(hx1, hy1), (hx1 - dw * kc, hy1), (hx1 - dw * kc + 10, hy1 + 30 * (1 - kc)), (hx1, hy1 + 320 * (1 - kc))], fill=(176, 186, 200, 255))
    if fase == 'baja':
        if u > 1.8:
            q = ease_back(cl((u - 1.8) / 0.4))
            d.text((W / 2, 1010), p.get('aviso', 'EL SUELO SE ABRE'), font=F(BCX, int(90 * q) + 1), fill=RED + (255,), anchor='mm')
    tit = p.get('titulo', 'SEGUNDOS DESPUÉS DE DESPEGAR' if fase == 'sube' else 'AL BAJAR EL TREN')
    d.text((W / 2, 70), tit, font=F(BCX, 84), fill=WHT + (255,), anchor='mm')
    _pie(d, 'RECREACIÓN · ESQUEMA DE UN HUECO DE TREN')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ retícula de siluetas (n de 100 en rojo)
def siluetas(img, u, D, p):
    """p: rojos=76, blancos_resaltan=bool, titulo, nota"""
    im, d = _base()
    rojos = p.get('rojos', 76)
    x0, y0, sx, sy = 200, 300, 80, 150
    k = cl((u - 0.3) / 2.2)
    for i in range(100):
        r, c = divmod(i, 20)
        x, y = x0 + c * sx, y0 + r * sy
        col = RED if (i < rojos and i < k * 100) else (WHT if p.get('blancos_resaltan') and i >= rojos and u > 2.8 else NEUTRO)
        silueta(d, x, y + 60, 64, col, 255)
    q = ease_back(cl((u - 1.6) / 0.4))
    d.text((W / 2, 110), p.get('titulo', '3 DE CADA 4 MUEREN'), font=F(BCX, int(100 * q) + 1), fill=RED + (255,), anchor='mm')
    d.text((W / 2, H - 70), p.get('nota', 'FAA · INTENTOS CONOCIDOS 1947–2015'), font=F(B6B, 30), fill=GRY + (255,), anchor='mm')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ las tres pruebas
def _ico_rueda(d, x, y, r, col):
    d.ellipse([x - r, y - r, x + r, y + r], outline=col + (255,), width=10)
    d.ellipse([x - r * 0.4, y - r * 0.4, x + r * 0.4, y + r * 0.4], fill=col + (255,))


def _ico_copo(d, x, y, r, col):
    for j in range(3):
        a = j * math.pi / 3
        d.line([(x - r * math.cos(a), y - r * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a))], fill=col + (255,), width=10)


def _ico_caida(d, x, y, r, col):
    d.line([(x, y - r), (x, y + r * 0.6)], fill=col + (255,), width=12)
    d.polygon([(x - r * 0.5, y + r * 0.3), (x + r * 0.5, y + r * 0.3), (x, y + r)], fill=col + (255,))


def pruebas(img, u, D, p):
    """p: activa=None|1|2|3 (resalta una), paso=1.0 (segundos entre iconos)"""
    im, d = _base()
    paso = p.get('paso', 1.0); act = p.get('activa')
    labs = [('APLASTADO', _ico_rueda, AMB), ('CONGELADO', _ico_copo, ICE), ('CAÍDA', _ico_caida, RED)]
    for i, (lab, ico, col) in enumerate(labs):
        k = ease_back(cl((u - 0.2 - i * paso) / 0.4))
        if k <= 0:
            continue
        cx = W * (0.22 + 0.28 * i); cy = 520
        on = act is None or act == i + 1
        cc = col if on else GRY
        r = 150 * k * (1.12 if (act == i + 1 and int(u * 3) % 2) else 1)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(14, 22, 34, 255), outline=cc + (255,), width=8)
        ico(d, cx, cy, 70 * k, cc)
        d.text((cx, cy + 220), f'{i + 1} · {lab}', font=F(BCX, 70), fill=cc + (255,), anchor='mm')
    d.text((W / 2, 130), p.get('titulo', 'TRES PRUEBAS'), font=F(BCX, 96), fill=WHT + (255,), anchor='mm')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ altura · frío · oxígeno
def altura(img, u, D, p):
    """p: hasta=11000 (m), crono=False (muestra «30–60 S»), descenso=False"""
    im, d = _base()
    k = ease(cl(u / max(D - 0.8, 1.0)))
    if p.get('descenso'):
        k = 1 - k
    alt = p.get('hasta', 11000) * k
    temp = 15 - 75 * k                     # esquema: ~15 °C en tierra → ~−60 °C arriba
    o2 = 1 - 0.75 * k
    # altímetro (columna)
    x, y0, y1 = 300, 900, 200
    d.rectangle([x - 40, y1, x + 40, y0], outline=WHT + (255,), width=4)
    d.rectangle([x - 34, y0 - (y0 - y1) * k, x + 34, y0], fill=CYAN + (255,))
    d.text((x, y1 - 50), 'ALTURA', font=F(B6B, 34), fill=WHT + (255,), anchor='mm')
    d.text((x, y0 + 50), f'{alt:,.0f} m'.replace(',', '.'), font=F(BCX, 60), fill=CYAN + (255,), anchor='mm')
    # termómetro
    x = 760
    d.rectangle([x - 30, y1, x + 30, y0 - 60], outline=WHT + (255,), width=4)
    d.ellipse([x - 60, y0 - 110, x + 60, y0 + 10], outline=WHT + (255,), width=4)
    col = AMB if temp > 0 else ICE
    lvl = (temp + 70) / 100
    d.rectangle([x - 24, y0 - 60 - (y0 - 60 - y1) * lvl, x + 24, y0 - 60], fill=col + (255,))
    d.ellipse([x - 52, y0 - 102, x + 52, y0 + 2], fill=col + (255,))
    d.text((x, y1 - 50), 'TEMPERATURA', font=F(B6B, 34), fill=WHT + (255,), anchor='mm')
    d.text((x + 90, y0 - 50), f'{temp:+.0f} °C', font=F(BCX, 60), fill=col + (255,), anchor='lm')
    # oxígeno
    x = 1300
    d.rectangle([x - 50, y1, x + 50, y0], outline=WHT + (255,), width=4)
    d.rectangle([x - 44, y0 - (y0 - y1) * o2, x + 44, y0], fill=(MAG if o2 < 0.5 else (90, 200, 140)) + (255,))
    d.text((x, y1 - 50), 'OXÍGENO', font=F(B6B, 34), fill=WHT + (255,), anchor='mm')
    if p.get('crono'):
        q = ease_back(cl((u - 1.0) / 0.4))
        d.rounded_rectangle([1430, 420, 1860, 640], 20, fill=(20, 30, 44, 255), outline=RED + (255,), width=5)
        d.text((1645, 500), '30–60 S', font=F(BCX, int(100 * q) + 1), fill=RED + (255,), anchor='mm')
        d.text((1645, 590), 'DE CONCIENCIA ÚTIL', font=F(B6B, 30), fill=WHT + (255,), anchor='mm')
    elif k > 0.85 and not p.get('descenso'):
        a = int(255 * cl((k - 0.85) / 0.1))
        d.text((1645, 520), 'INCONSCIENTE', font=F(BCX, 80), fill=RED + (a,), anchor='mm')
    elif p.get('descenso') and k < 0.3:
        d.text((1645, 520), 'VUELVE EL AIRE', font=F(BCX, 70), fill=(90, 200, 140, 255), anchor='mm')
    _pie(d, 'ESQUEMA · VALORES APROXIMADOS')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ cuerpo que se enfría: núcleo cálido
def cuerpo(img, u, D, p):
    im, d = _base()
    k = ease(cl(u / 2.5))
    cx, cy = W / 2, 560
    ext = tuple(int(a + (b - a) * k) for a, b in zip((230, 140, 60), ICE))
    # extremidades
    for dx in (-1, 1):
        d.line([(cx + dx * 90, cy - 160), (cx + dx * 260, cy + 60)], fill=ext + (255,), width=56)
        d.line([(cx + dx * 60, cy + 180), (cx + dx * 120, cy + 440)], fill=ext + (255,), width=62)
    d.ellipse([cx - 80, cy - 380, cx + 80, cy - 220], fill=(230, 130, 60, 255))
    d.rounded_rectangle([cx - 120, cy - 220, cx + 120, cy + 200], 60, fill=(230, 120, 50, 255))
    r = 60 + 10 * math.sin(u * 4)
    d.ellipse([cx - r, cy - 80 - r, cx + r, cy - 80 + r], fill=(255, 90, 60, 200))
    d.text((cx + 300, cy - 120), 'NÚCLEO: SE PROTEGE', font=F(B6B, 38), fill=AMB + (255,), anchor='lm')
    d.text((cx - 300, cy + 300), 'EXTREMIDADES: SE ENFRÍAN', font=F(B6B, 38), fill=ICE + (int(255 * k),), anchor='rm')
    q = ease_back(cl((u - 2.2) / 0.4))
    d.text((W / 2, 120), p.get('titulo', 'EL FRÍO, A FAVOR'), font=F(BCX, int(96 * q) + 1), fill=WHT + (255,), anchor='mm')
    _pie(d, 'ESQUEMA · FAA, ESTUDIO DE 1996')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ fichas de casos que entran en cascada
def fichas(img, u, D, p):
    """p: items=[(fecha, texto, color)], paso=0.9, titulo"""
    im, d = _base()
    items = p.get('items', []); paso = p.get('paso', 0.9)
    n = len(items); hh = min(200, 760 / max(n, 1))
    for i, (f, t, col) in enumerate(items):
        k = ease(cl((u - 0.2 - i * paso) / 0.5))
        if k <= 0:
            continue
        y = 220 + i * (hh + 20)
        x = 160 - (1 - k) * 900
        d.rounded_rectangle([x, y, x + W - 320, y + hh], 18, fill=(18, 28, 42, 245), outline=col + (255,), width=5)
        d.rectangle([x, y, x + 24, y + hh], fill=col + (255,))
        d.text((x + 60, y + hh / 2), f, font=F(BCX, int(hh * 0.42)), fill=col + (255,), anchor='lm')
        d.text((x + 520, y + hh / 2), t, font=F(B6B, int(hh * 0.22)), fill=WHT + (255,), anchor='lm')
    if p.get('titulo'):
        d.text((W / 2, 110), p['titulo'], font=F(BCX, 90), fill=WHT + (255,), anchor='mm')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ indicador del tren en cabina: todo «normal»
def indicador(img, u, D, p):
    im, d = _base()
    cx, cy = W / 2, 520
    d.rounded_rectangle([cx - 420, cy - 300, cx + 420, cy + 300], 30, fill=(14, 18, 24, 255), outline=GRY + (255,), width=6)
    d.text((cx, cy - 240), 'TREN DE ATERRIZAJE', font=F(B6B, 40), fill=WHT + (255,), anchor='mm')
    sub = u > 1.0
    for i, dx in enumerate((-240, 0, 240)):
        col = (60, 220, 100) if not sub else (60, 60, 60)
        d.rounded_rectangle([cx + dx - 80, cy - 120, cx + dx + 80, cy + 20], 14, fill=col + (255,))
        d.text((cx + dx, cy - 50), 'DOWN' if not sub else '', font=F(BCX, 50), fill=(10, 30, 10, 255), anchor='mm')
    pal_y = cy + 170 if not sub else cy + 90
    d.rounded_rectangle([cx - 60, pal_y - 40, cx + 60, pal_y + 40], 30, fill=(220, 220, 220, 255))
    d.text((cx + 120, cy + 150), 'UP' if sub else 'DOWN', font=F(BCX, 60), fill=WHT + (255,), anchor='lm')
    if u > 1.6:
        q = ease(cl((u - 1.6) / 0.5))
        d.text((W / 2, 960), p.get('nota', 'EN CABINA, TODO PARECE NORMAL'), font=F(BCX, 70), fill=AMB + (int(255 * q),), anchor='mm')
    _pie(d, 'ESQUEMA · NO ES UN PANEL REAL')
    return _fin(img, im, u, D)


ANIM = dict(jp_tren=tren, jp_siluetas=siluetas, jp_pruebas=pruebas, jp_altura=altura, jp_cuerpo=cuerpo, jp_fichas=fichas,
            jp_indicador=indicador)
J.M.ANIM.update(ANIM)
J.M.CENTRALES |= set(ANIM)
V.LLENAS |= set(ANIM)
J.MotorJA.LLENAS = V.LLENAS
J.M.CONVIVEN |= {(a, b) for a in ANIM for b in V.ENCIMA}
