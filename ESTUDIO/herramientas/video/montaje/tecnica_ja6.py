"""Jager Aviación · animaciones de «Los ruidos del avión» (22/12/2026).

Contenido:
- los tres sistemas hidráulicos del A320 y la PTU (normal / ladrido / fallo del JetBlue 194);
- onda del «ladrido» (esquema, no es una grabación);
- ala en corte con slats y flaps, coloreados por sistema hidráulico (con atasco en posición 1);
- pista mojada: tocar en su sitio frente a flotar;
- motor con reversas abriéndose;
- Midway 2005 en esquema.

Datos: NTSB DCA12IA096, AIR-26-04 y AAR-07/06 (ver INVESTIGACION.md del proyecto). Todo es esquema o recreación.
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
VERDE, AZUL, AMAR = (60, 200, 110), (70, 140, 255), (245, 200, 40)
APAG = (70, 76, 86)


def _circuito(d, cx, cy, col, nombre, nivel, u, vivo=True):
    """Lazo de un sistema hidráulico con flujo animado. nivel 0..1 = presión."""
    w, h = 300, 420
    c = col if nivel > 0.05 else APAG
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 60, outline=c + (255,), width=14)
    if vivo and nivel > 0.05:
        per = 2 * (w + h)
        for j in range(10):
            s = ((u * 260 * nivel) + j * per / 10) % per
            if s < w:
                x, y = cx - w / 2 + s, cy - h / 2
            elif s < w + h:
                x, y = cx + w / 2, cy - h / 2 + (s - w)
            elif s < 2 * w + h:
                x, y = cx + w / 2 - (s - w - h), cy + h / 2
            else:
                x, y = cx - w / 2, cy + h / 2 - (s - 2 * w - h)
            d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=WHT + (230,))
    d.text((cx, cy - h / 2 - 50), nombre, font=F(BCX, 56), fill=c + (255,), anchor='mm')
    # manómetro
    d.rectangle([cx - 30, cy - 120, cx + 30, cy + 120], outline=GRY + (200,), width=3)
    hh = 236 * cl(nivel)
    d.rectangle([cx - 26, cy + 116 - hh, cx + 26, cy + 116], fill=c + (220,))
    d.text((cx, cy + 160), 'PRESIÓN' if nivel > 0.05 else 'SIN PRESIÓN', font=F(B6B, 30), fill=(WHT if nivel > 0.05 else RED) + (230,), anchor='mm')


def hidraulica(img, u, D, p):
    """p: estado 'normal' | 'ptu' (la PTU arranca y para: ladrido) | 'falla' (verde se vacía, PTU a tope, amarillo cae) ; titulo"""
    im, d = _base()
    est = p.get('estado', 'normal')
    gx, bx, yx, cy = 420, 960, 1500, 560
    ng = na = 1.0
    if est == 'ptu':
        ng = 0.82 + 0.18 * (0.5 + 0.5 * math.sin(u * 3))
    if est == 'falla':
        ng = 1 - cl((u - 0.4) / 1.2)
        na = 1 - cl((u - 3.2) / 1.6)
    _circuito(d, gx, cy, VERDE, 'VERDE', ng, u)
    _circuito(d, bx, cy, AZUL, 'AZUL', 1.0, u)
    _circuito(d, yx, cy, AMAR, 'AMARILLO', na, u)
    # PTU: enlace mecánico entre verde y amarillo (pasa por debajo del azul)
    py = 900
    d.line([(gx, cy + 210), (gx, py), (yx, py), (yx, cy + 210)], fill=GRY + (200,), width=6)
    act = (est == 'ptu' and (math.sin(u * 9) > 0.2)) or (est == 'falla' and 0.8 < u)
    calor = est == 'falla' and u > 2.2
    col = RED if calor else (CYAN if act else GRY)
    r = 70 + (10 * math.sin(u * 40) if act else 0)
    d.ellipse([bx - r, py - r * 0.6, bx + r, py + r * 0.6], fill=(20, 26, 34, 255), outline=col + (255,), width=8)
    d.text((bx, py), 'PTU', font=F(BCX, 48), fill=col + (255,), anchor='mm')
    if act:
        for k in range(3):
            a = (u * 6 + k) % 3 / 3
            rr = r + 30 + a * 110
            d.arc([bx - rr, py - rr * 0.6, bx + rr, py + rr * 0.6], 200, 340, fill=col + (int(200 * (1 - a)),), width=5)
    if calor:
        d.text((bx, py + 100), 'SOBRECALENTADA', font=F(BCX, 46), fill=RED + (255,), anchor='mm')
    nota = {'normal': 'TRES SISTEMAS · TRES COLORES', 'ptu': 'SE ACTIVA SOLA CON 500 PSI DE DIFERENCIA', 'falla': 'JETBLUE 194 · 17 JUN 2012'}[est]
    d.text((60, 50), p.get('titulo', 'HIDRÁULICA DEL A320'), font=F(BCX, 64), fill=WHT + (255,))
    d.text((60, 125), p.get('nota', nota), font=F(B6B, 34), fill=AMB + (255,))
    _pie(d, 'ESQUEMA · NTSB DCA12IA096 · NO A ESCALA')
    return _fin(img, im, u, D)


def onda(img, u, D, p):
    """Onda del «ladrido»: ráfagas cortas que arrancan y paran. p: texto"""
    im, d = _base()
    cy = 540
    d.line([(80, cy), (W - 80, cy)], fill=GRY + (120,), width=2)
    pts = []
    for x in range(80, W - 80, 4):
        t = (x - 80) / 220 - u * 2.2
        env = max(0.0, math.sin(t * math.pi)) ** 6 if (t % 2) < 1 else 0.0
        y = cy - 300 * env * math.sin(x * 0.35 + u * 30)
        pts.append((x, y))
    d.line(pts, fill=CYAN + (255,), width=5)
    q = ease_back(cl(u / 0.5))
    d.text((W / 2, 150), p.get('texto', 'ARRANCA · IGUALA · SE PARA'), font=F(BCX, int(80 * q) + 1), fill=WHT + (255,), anchor='mm')
    _pie(d, 'ESQUEMA DEL PATRÓN · NO ES UNA GRABACIÓN')
    return _fin(img, im, u, D)


def alas(img, u, D, p):
    """Ala en corte: slat delante (verde+azul) y flap detrás (verde+amarillo). p: atasco (bool), titulo"""
    im, d = _base()
    k = ease(cl((u - 0.4) / 2.0))
    if p.get('atasco'):
        k = min(k, 0.3)
    cx, cy = 900, 520
    # perfil principal
    d.polygon([(cx - 520, cy), (cx - 470, cy - 60), (cx - 300, cy - 95), (cx + 200, cy - 70), (cx + 520, cy - 10), (cx + 520, cy + 10),
               (cx + 200, cy + 30), (cx - 300, cy + 40), (cx - 470, cy + 30)], fill=(200, 206, 216, 255))
    # slat
    sx, sy = cx - 520 - 120 * k, cy + 60 * k
    d.polygon([(sx - 60, sy + 10), (sx, sy - 50), (sx + 70, sy - 70), (sx + 40, sy + 10)], fill=VERDE + (255,), outline=AZUL + (255,), width=6)
    # flap
    fx, fy = cx + 560 + 60 * k, cy + 10 + 40 * k
    ang = 0.55 * k
    pts = [(0, -20), (260, 0), (260, 10), (0, 30)]
    ca, sa = math.cos(ang), math.sin(ang)
    d.polygon([(fx - 40 + a * ca - b * sa, fy + a * sa + b * ca) for a, b in pts], fill=VERDE + (255,), outline=AMAR + (255,), width=6)
    d.text((sx - 40, sy + 90), 'SLAT · VERDE + AZUL', font=F(B6B, 32), fill=WHT + (255,))
    d.text((cx + 300, cy + 220), 'FLAP · VERDE + AMARILLO', font=F(B6B, 32), fill=WHT + (255,))
    if p.get('atasco') and u > 2.0:
        qq = ease_back(cl((u - 2.0) / 0.4))
        d.text((W / 2, 900), 'ATASCADOS EN POSICIÓN 1', font=F(BCX, int(76 * qq) + 1), fill=RED + (255,), anchor='mm')
    d.text((60, 50), p.get('titulo', 'FLAPS Y SLATS'), font=F(BCX, 66), fill=WHT + (255,))
    d.text((60, 128), 'MANDO ELÉCTRICO · MOVIMIENTO HIDRÁULICO', font=F(B6B, 34), fill=AMB + (255,))
    _pie(d, 'ESQUEMA · NTSB DCA12IA096 · NO A ESCALA')
    return _fin(img, im, u, D)


def pista_mojada(img, u, D, p):
    """Pista mojada desde arriba. p: fase 'zona' (toca en su sitio) | 'largo' (flota y toca tarde); titulo"""
    im, d = _base()
    x0, x1, y = 120, 1800, 600
    d.rectangle([x0, y - 120, x1, y + 120], fill=(40, 46, 56, 255))
    random.seed(4)
    for _ in range(160):   # charcos
        xx = random.uniform(x0, x1); yy = random.uniform(y - 110, y + 110); r = random.uniform(8, 30)
        d.ellipse([xx - r * 2, yy - r * 0.6, xx + r * 2, yy + r * 0.6], fill=(90, 130, 180, 90))
    zx0, zx1 = x0 + 220, x0 + 620
    d.rectangle([zx0, y - 120, zx1, y + 120], outline=CYAN + (255,), width=5)
    d.text(((zx0 + zx1) / 2, y - 150), 'ZONA DE TOMA', font=F(B6B, 32), fill=CYAN + (255,), anchor='mm')
    for i in range(int((u * 40) % 40)):   # lluvia
        pass
    random.seed(int(u * 12))
    for _ in range(120):
        xx = random.uniform(0, W); yy = random.uniform(0, H)
        d.line([(xx, yy), (xx - 8, yy + 34)], fill=(170, 200, 240, 110), width=2)
    largo = p.get('fase') == 'largo'
    toca = zx0 + 160 if not largo else zx1 + 520
    k = ease(cl(u / 2.4))
    xa = x0 - 200 + (toca - x0 + 200) * k
    J.avion_icono(d, xa, y, 64, math.pi / 2)
    if k >= 1:
        col = RED if largo else (60, 200, 110)
        d.ellipse([toca - 18, y - 18, toca + 18, y + 18], fill=col + (255,))
        txt = 'TOCA TARDE · MENOS PISTA PARA FRENAR' if largo else 'TOCA EN SU SITIO'
        d.text((W / 2, 900), txt, font=F(BCX, 62), fill=col + (255,), anchor='mm')
    d.text((60, 50), p.get('titulo', 'PISTA MOJADA'), font=F(BCX, 66), fill=WHT + (255,))
    _pie(d, 'ESQUEMA · NTSB AIR-26-04 · NO A ESCALA')
    return _fin(img, im, u, D)


def reversas(img, u, D, p):
    """Motor de lado: las compuertas se abren y el aire sale hacia delante. p: titulo"""
    im, d = _base()
    cx, cy = 900, 540
    k = ease(cl((u - 0.6) / 0.9))
    d.rounded_rectangle([cx - 420, cy - 180, cx + 380, cy + 180], 120, fill=(150, 158, 172, 255))
    d.ellipse([cx - 470, cy - 180, cx - 370, cy + 180], fill=(40, 44, 52, 255))
    # compuertas
    for s in (-1, 1):
        x = cx + 60
        d.polygon([(x, cy + s * 180), (x + 160, cy + s * 180), (x + 160 - 40 * k, cy + s * (180 + 130 * k)), (x - 40 * k, cy + s * (180 + 130 * k))],
                  fill=(AMB if k > 0.1 else (120, 126, 138)) + (255,))
    # flujo
    for j in range(16):
        f = (u * 1.6 + j / 16) % 1
        if k < 0.3:
            x = cx - 380 + f * 1100; yy = cy + (j % 5 - 2) * 50
            d.line([(x, yy), (x + 70, yy)], fill=WHT + (160,), width=4)
        else:
            s = 1 if j % 2 else -1
            x = cx + 140 - f * 520; yy = cy + s * (220 + f * 160)
            d.line([(x, yy), (x - 70, yy - s * 10)], fill=CYAN + (200,), width=5)
    if k > 0.5:
        d.polygon([(cx - 420, 950), (cx - 370, 920), (cx - 370, 980)], fill=CYAN + (255,))
        d.line([(cx - 370, 950), (cx - 250, 950)], fill=CYAN + (255,), width=10)
        d.text((cx - 220, 950), 'EL AIRE SALE HACIA DELANTE', font=F(BCX, 56), fill=CYAN + (255,), anchor='lm')
    d.text((60, 50), p.get('titulo', 'REVERSAS'), font=F(BCX, 66), fill=WHT + (255,))
    _pie(d, 'ESQUEMA · NTSB AAR-07/06 · NO A ESCALA')
    return _fin(img, im, u, D)


def midway(img, u, D, p):
    """Esquema del final de la pista 31C de Midway: el avión cruza la valla y llega a la calle."""
    im, d = _base()
    y = 560
    d.rectangle([0, y - 90, 1300, y + 90], fill=(220, 226, 236, 255))     # pista nevada
    d.text((300, y - 130), 'PISTA 31C · NIEVE', font=F(B6B, 32), fill=WHT + (255,))
    d.line([(1330, y - 200), (1330, y + 200)], fill=GRY + (255,), width=6)   # vallas
    d.line([(1420, y - 200), (1420, y + 200)], fill=GRY + (255,), width=6)
    d.text((1330, y + 220), 'VALLAS', font=F(B6, 26), fill=GRY + (255,), anchor='ma')
    d.rectangle([1520, 0, 1700, H], fill=(56, 60, 70, 255))              # calle
    d.text((1610, 80), 'CALLE', font=F(B6B, 30), fill=WHT + (255,), anchor='mm')
    k = ease(cl(u / 3.0))
    xa = 200 + (1560 - 200) * k
    J.avion_icono(d, xa, y, 70, math.pi / 2)
    if k >= 1:
        d.text((W / 2, 900), '8 DIC 2005 · SOUTHWEST 1248', font=F(BCX, 58), fill=AMB + (255,), anchor='mm')
    d.text((60, 50), p.get('titulo', 'CHICAGO MIDWAY'), font=F(BCX, 66), fill=WHT + (255,))
    _pie(d, 'ESQUEMA · NTSB AAR-07/06 · NO A ESCALA')
    return _fin(img, im, u, D)


ANIM = dict(jr_hidraulica=hidraulica, jr_onda=onda, jr_alas=alas, jr_pista=pista_mojada, jr_reversas=reversas, jr_midway=midway)
J.M.ANIM.update(ANIM)
J.M.CENTRALES |= set(ANIM)
V.LLENAS |= set(ANIM)
J.MotorJA.LLENAS = V.LLENAS
J.M.CONVIVEN |= {(a, b) for a in ANIM for b in V.ENCIMA}
