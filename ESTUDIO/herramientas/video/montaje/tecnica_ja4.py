"""Jager Aviación · animaciones del Learjet 60 de Florida (21/12/2026).

Contenido:
- carta de Florida;
- radar meteorológico;
- cola con el timón de profundidad que se separa;
- caída según el ADS-B;
- mapa de piezas;
- grabadoras (CVR sí, FDR no).

Datos: informe preliminar de la NTSB ERA27MA026. Contornos esquemáticos hechos a mano; todo va rotulado como esquema o recreación.
"""
import math, random
from PIL import Image, ImageDraw
import estilo_ja as J
import vuelo_ja as V
import tecnica_ja as T
import tecnica_ja2 as T2
from estilo_ja import (W, H, F, B6, B6B, BCX, CYAN, MAG, AMB, WHT, GRY, RED, ICE, cl, ease, ease_back, avion_icono)

_base, _pie, _fin = T._base, T._pie, T._fin
_eb0 = ease_back
ease_back = lambda x: max(0.0, _eb0(x))   # sin valores negativos (-0.0) que rompan rectángulos

GOLFO = [(-100, 32.5), (-100, 26.0), (-97.4, 26.0), (-97.2, 27.8), (-96.4, 28.4), (-95.0, 29.2), (-93.8, 29.7), (-91.5, 29.5), (-89.6, 29.2),
         (-89.0, 30.3), (-87.6, 30.3), (-85.4, 29.7), (-84.0, 30.1), (-83.0, 29.1), (-82.7, 27.9), (-82.6, 27.4), (-82.0, 26.5), (-81.8, 26.0),
         (-81.3, 25.5), (-80.9, 25.1), (-80.4, 25.2), (-80.1, 25.8), (-80.0, 26.7), (-80.2, 27.5), (-80.6, 28.4), (-80.6, 28.9), (-81.2, 29.9),
         (-81.4, 30.7), (-81.3, 32.5)]
GRAN_BAHAMA = [(-79.0, 26.72), (-78.0, 26.78), (-77.9, 26.62), (-78.9, 26.52)]
ELEUTHERA = [(-76.7, 25.55), (-76.2, 25.45), (-76.1, 24.7), (-76.3, 24.75), (-76.5, 25.3)]
AUS = (-97.74, 30.2); CLEARWATER = (-82.8, 27.97); FMB = (-81.95, 26.45); WPB = (-80.05, 26.71); FREEPORT = (-78.7, 26.53)
ELEU = (-76.2, 25.2); IMPACTO = (-80.113, 26.633)
RUTA = [AUS, (-92, 28.8), (-84.0, 27.6), (-82.4, 26.6), FMB, (-81.6, 26.2), (-81.3, 26.15), (-80.75, 26.55), (-80.35, 26.85),
        (-80.12, 26.80), (-80.09, 26.70), IMPACTO]


def florida(img, u, D, p):
    """p: fase 'ruta' (Austin→Florida) | 'final' (zoom al giro y la caída) | 'aviso' (zona de tormenta a 25 millas)."""
    fase = p.get('fase', 'ruta')
    cap = [('costa', GOLFO, 0), ('isla', GRAN_BAHAMA, 0), ('isla', ELEUTHERA, 0),
           ('punto', AUS, 'AUSTIN', CYAN, 0.2), ('punto', ELEU, 'ELEUTHERA', CYAN, 0.3), ('punto', FREEPORT, 'FREEPORT', AMB, 0.4)]
    if fase == 'ruta':
        cap.append(('ruta', RUTA[:5], CYAN, 0.4, 3.6, '', False))
        cap.append(('avion', RUTA[:5], 0.4, 3.6))
        cap.append(('punto', FMB, 'FORT MYERS · 12:32', AMB, 3.4))
        cams = p.get('cams', [(0, -88, 28, 55), (3.6, -83, 27, 110)])
        tit = p.get('titulo', '1 NOV 2026 · AUSTIN - BAHAMAS')
    elif fase == 'aviso':
        cap.append(('ruta', RUTA[:5], CYAN, 0.0, 0.2, '', False))
        cap.append(('punto', FMB, '12:32 · «PRETTY NASTY»', RED, 0.3))
        cams = p.get('cams', [(0, -81.2, 26.4, 230)])
        tit = p.get('titulo', 'PRECIPITACIÓN MODERADA A EXTREMA · 100 MILLAS')
    else:
        cap.append(('ruta', RUTA[3:], MAG, 0.3, 4.0, '', False))
        cap.append(('avion', RUTA[3:], 0.3, 4.0))
        cap.append(('punto', WPB, 'WEST PALM BEACH', WHT, 0.2))
        cap.append(('punto', IMPACTO, 'GREENACRES · 12:49', RED, 4.0))
        cams = p.get('cams', [(0, -80.9, 26.5, 260), (4.0, -80.3, 26.7, 520)])
        tit = p.get('titulo', 'RUMBO NORESTE · GIRO A FREEPORT')
    out = J.carta(img, u, D, dict(cams=cams, capas=cap, titulo=tit))
    if fase == 'aviso':
        d = ImageDraw.Draw(out, 'RGBA'); random.seed(7)
        k = ease(cl((u - 0.5) / 1.5))
        cx, cy = W * 0.62, H * 0.42
        for col, n, rr in (((40, 170, 70), 50, 110), ((230, 210, 40), 34, 70), ((230, 50, 40), 22, 46), ((200, 40, 180), 8, 26)):
            for _ in range(n):
                x = cx + random.gauss(0, 240 * rr / 110); y = cy + random.gauss(0, 140 * rr / 110)
                r = rr * k
                d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=col + (110,))
    return out


def meteo(img, u, D, p):
    """Radar meteorológico con el jet que entra en la celda. p: texto (abajo)."""
    im = Image.new('RGB', (W, H), (6, 14, 12)); d = ImageDraw.Draw(im, 'RGBA')
    cx, cy = W / 2, 1100
    for r in range(200, 1200, 200):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(60, 160, 90, 120), width=3)
    a = u * 1.6
    d.line([(cx, cy), (cx + 1300 * math.cos(-math.pi / 2 + math.sin(a) * 0.9), cy + 1300 * math.sin(-math.pi / 2 + math.sin(a) * 0.9))],
           fill=(90, 230, 120, 160), width=4)
    random.seed(4)
    for col, n, rr in (((40, 170, 70), 60, 120), ((230, 210, 40), 40, 80), ((230, 50, 40), 28, 55), ((200, 40, 180), 10, 30)):
        for _ in range(n):
            x = 1150 + random.gauss(0, 230 * rr / 120) + 10 * math.sin(u + _); y = 560 + random.gauss(0, 150 * rr / 120)
            d.ellipse([x - rr, y - rr * 0.7, x + rr, y + rr * 0.7], fill=col + (150,))
    k = cl(u / max(D - 0.5, 1))
    px, py = 200 + 800 * k, 760 - 220 * k
    for i in range(0, int(800 * k), 40):
        d.ellipse([200 + i - 6, 760 - i * 0.275 - 6, 200 + i + 6, 760 - i * 0.275 + 6], fill=(255, 255, 255, 220))
    avion_icono(d, px, py, 56, math.atan2(-0.275, 1) + math.pi / 2, WHT)
    if p.get('texto'):
        d.text((W / 2, 110), p['texto'], font=F(BCX, 84), fill=WHT + (255,), anchor='mm')
    _pie(d, 'RECREACIÓN · ESQUEMA DE RADAR METEOROLÓGICO')
    return _fin(img, im, u, D)


def cola(img, u, D, p):
    """Cola de reactor ejecutivo en perfil; el timón de profundidad izquierdo se separa en t (s). p: separa, titulo, aletas (bool)"""
    im, d = _base()
    sep = p.get('separa', 1.2)
    sh = 6 * math.sin(u * 30) if u < sep + 0.6 else 0
    # fuselaje trasero
    d.polygon([(0, 520 + sh), (1100, 470 + sh), (1500, 430 + sh), (1520, 560 + sh), (1100, 640 + sh), (0, 660 + sh)], fill=(210, 214, 222, 255))
    # motor
    d.rounded_rectangle([700, 380 + sh, 1050, 470 + sh], 40, fill=(170, 176, 186, 255))
    # deriva (en T)
    d.polygon([(1240, 450 + sh), (1460, 440 + sh), (1620, 120 + sh), (1500, 120 + sh)], fill=(200, 206, 216, 255))
    # estabilizador horizontal arriba
    d.polygon([(1380, 110 + sh), (1700, 100 + sh), (1720, 160 + sh), (1370, 170 + sh)], fill=(186, 192, 204, 255))
    # timón de profundidad (se separa)
    if u < sep:
        d.polygon([(1700, 100 + sh), (1880, 104 + sh), (1880, 156 + sh), (1720, 160 + sh)], fill=CYAN + (255,))
        d.text((1790, 200 + sh), 'TIMÓN DE PROF.', font=F(B6B, 30), fill=CYAN + (255,), anchor='ma')
    else:
        k = (u - sep)
        x = 1790 + 90 * k; y = 130 + 330 * k * k; ang = k * 4
        pts = [(-90, -28), (90, -26), (90, 28), (-70, 30)]
        ca, sa = math.cos(ang), math.sin(ang)
        d.polygon([(x + a * ca - b * sa, y + a * sa + b * ca) for a, b in pts], fill=RED + (255,))
        d.line([(1700, 100), (1720, 160)], fill=RED + (255,), width=8)
    if p.get('aletas', True):
        d.polygon([(1250, 600 + sh), (1420, 560 + sh), (1380, 700 + sh)], fill=(AMB if p.get('marca_aletas') else (170, 176, 186)) + (255,))
    # flujo de aire rápido
    for i in range(14):
        y = 80 + i * 70
        x0 = (-u * 2600 + i * 337) % (W + 400) - 200
        d.line([(x0, y), (x0 + 220, y)], fill=(200, 220, 240, 70), width=3)
    if u > sep + 0.3:
        q = ease_back(cl((u - sep - 0.3) / 0.4))
        d.text((W / 2, 900), p.get('aviso', 'TIMÓN DE PROFUNDIDAD IZQUIERDO'), font=F(BCX, int(80 * q) + 1), fill=RED + (255,), anchor='mm')
    d.text((W / 2, 980) if False else (60, 60), p.get('titulo', '35.000 PIES'), font=F(BCX, 70), fill=WHT + (255,))
    _pie(d, 'RECREACIÓN · ESQUEMA, NO ES EL AVIÓN REAL')
    return _fin(img, im, u, D)


def caida(img, u, D, p):
    """Altitud frente a tiempo (12:47–12:49:42) con los hitos del preliminar. p: hasta (índice de hito)"""
    im, d = _base()
    x0, x1, y0, y1 = 220, 1760, 900, 160
    d.line([(x0, y0), (x1, y0)], fill=WHT + (255,), width=3); d.line([(x0, y0), (x0, y1)], fill=WHT + (255,), width=3)
    t0, t1 = 12 * 60 + 47, 12 * 60 + 49 + 42 / 60
    X = lambda m: x0 + (x1 - x0) * (m - t0) / (t1 - t0)
    Y = lambda ft: y0 - (y0 - y1) * ft / 37000
    for ft in (10000, 20000, 30000):
        d.line([(x0, Y(ft)), (x1, Y(ft))], fill=GRY + (60,), width=1)
        d.text((x0 - 12, Y(ft)), f'{ft // 1000}.000', font=F(B6, 24), fill=GRY + (255,), anchor='rm')
    hitos = [(12 * 60 + 47 + 9 / 60, 35000, '12:47:09 · HIELO Y TURBULENCIA', CYAN), (12 * 60 + 48, 35000, '12:48:00 · PIDEN FL370', CYAN),
             (12 * 60 + 48 + 29 / 60, None, '12:48:29 · MAYDAY', RED), (12 * 60 + 48 + 39 / 60, None, '12:48:39 · SOBREVELOCIDAD', RED),
             (12 * 60 + 49 + 3 / 60, None, '12:49:03 · ALABEO 60°', RED), (t1, 325, '12:49:42 · 325 FT · +50.000 FT/MIN', RED)]
    # curva esquemática (solo los extremos son datos; el perfil intermedio no está publicado)
    pts = []
    for i in range(101):
        m = t0 + (t1 - t0) * i / 100
        if m < 12 * 60 + 48 + 20 / 60:
            ft = 35000 + 300 * math.sin(i)
        else:
            f = (m - (12 * 60 + 48 + 20 / 60)) / (t1 - (12 * 60 + 48 + 20 / 60))
            ft = 35000 - (35000 - 325) * f ** 1.4
        pts.append((X(m), Y(ft)))
    k = cl(u / max(D - 0.8, 1))
    n = max(2, int(101 * k))
    d.line(pts[:n], fill=MAG + (255,), width=7)
    for i, (m, ft, lab, col) in enumerate(hitos):
        if (m - t0) / (t1 - t0) > k:
            continue
        x = X(m); d.line([(x, y0), (x, y1)], fill=col + (90,), width=2)
        if x > x1 - 520:
            d.text((x - 8, y1 + 30 + i * 46), lab, font=F(B6B, 28), fill=col + (255,), anchor='ra')
        else:
            d.text((x + 8, y1 + 30 + i * 46), lab, font=F(B6B, 28), fill=col + (255,))
    _pie(d, 'ESQUEMA · SOLO LOS HITOS SON DATOS DEL INFORME PRELIMINAR DE LA NTSB')
    return _fin(img, im, u, D)


def piezas(img, u, D, p):
    """Mapa esquemático: impacto y piezas lejanas (millas terrestres del preliminar)."""
    im, d = _base()
    cx, cy, esc = W * 0.62, H * 0.78, 150     # px por milla
    pts = [(1.3, 22.5, 'TIMÓN DE PROF. IZQ. (2 TROZOS) · 1,3 mi', AMB), (3.8, -22.5, 'TIMÓN DE PROF. IZQ. · 3,8 mi', AMB),
           (4.2, -45, 'ALETA VENTRAL DCHA. · 4,2 mi', AMB)]
    # trayectoria del final (curva)
    tr = [(cx + 600, cy - 760), (cx + 520, cy - 420), (cx + 330, cy - 120), (cx + 120, cy - 10), (cx, cy)]
    d.line(tr, fill=MAG + (200,), width=6)
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=RED + (255,))
    d.text((cx + 30, cy + 10), 'IMPACTO', font=F(BCX, 46), fill=RED + (255,))
    for i, (mi, rumbo, lab, col) in enumerate(pts):
        k = ease_back(cl((u - 0.6 - i * 0.9) / 0.4))
        if k <= 0:
            continue
        a = math.radians(rumbo)
        x = cx + mi * esc * math.sin(a) * 1.0; y = cy - mi * esc * math.cos(a) * 0.55
        d.line([(cx, cy), (x, y)], fill=col + (90,), width=2)
        d.ellipse([x - 14 * k, y - 14 * k, x + 14 * k, y + 14 * k], fill=col + (255,))
        d.text((x + 20, y - 18), lab, font=F(B6B, 30), fill=WHT + (255,), anchor='la' if x < W - 520 else 'ra')
    # norte
    d.polygon([(W - 120, 100), (W - 140, 160), (W - 100, 160)], fill=WHT + (255,)); d.text((W - 120, 175), 'N', font=F(B6B, 30), fill=WHT + (255,), anchor='ma')
    d.text((60, 60), p.get('titulo', 'PIEZAS LEJOS DEL IMPACTO'), font=F(BCX, 70), fill=WHT + (255,))
    _pie(d, 'ESQUEMA · DISTANCIAS DEL INFORME PRELIMINAR (MILLAS TERRESTRES) · DIRECCIONES APROXIMADAS')
    return _fin(img, im, u, D)


def grabadoras_lj(img, u, D, p):
    im, d = _base()
    # CVR presente (dañada) y FDR ausente
    k = ease_back(cl(u / 0.5))
    x, y = 520, 560
    d.rounded_rectangle([x - 230 * k, y - 170 * k, x + 230 * k, y + 170 * k], 26, fill=(240, 110, 20, 255), outline=(0, 0, 0, 255), width=8)
    d.text((x, y - 40), 'VOCES', font=F(BCX, 70), fill=(20, 20, 20, 255), anchor='mm')
    d.text((x, y + 40), '(CVR)', font=F(B6B, 40), fill=(20, 20, 20, 255), anchor='mm')
    if u > 1.0:
        for j in range(5):
            d.line([(x - 200 + j * 90, y - 150), (x - 160 + j * 90, y + 140)], fill=(40, 30, 20, 160), width=5)
        d.text((x, y + 250), 'DAÑADA · EN REPARACIÓN', font=F(BCX, 56), fill=AMB + (255,), anchor='mm')
    x = 1400
    for i in range(x - 230, x + 230, 46):
        d.line([(i, y - 170), (i + 24, y - 170)], fill=(200, 210, 220, 255), width=6); d.line([(i, y + 170), (i + 24, y + 170)], fill=(200, 210, 220, 255), width=6)
    for j in range(y - 170, y + 170, 46):
        d.line([(x - 230, j), (x - 230, j + 24)], fill=(200, 210, 220, 255), width=6); d.line([(x + 230, j), (x + 230, j + 24)], fill=(200, 210, 220, 255), width=6)
    d.text((x, y - 20), 'DATOS (FDR)', font=F(BCX, 60), fill=(200, 210, 220, 255), anchor='mm')
    if u > 1.6:
        q = ease_back(cl((u - 1.6) / 0.4))
        d.text((x, y + 250), 'NO ESTABA', font=F(BCX, int(80 * q) + 1), fill=RED + (255,), anchor='mm')
    d.text((W / 2, 110), p.get('titulo', 'LAS DOS GRABADORAS'), font=F(BCX, 84), fill=WHT + (255,), anchor='mm')
    _pie(d, 'ESQUEMA · NTSB, INFORME PRELIMINAR ERA27MA026')
    return _fin(img, im, u, D)


ANIM = dict(jl_florida=florida, jl_meteo=meteo, jl_cola=cola, jl_caida=caida, jl_piezas=piezas, jl_grabadoras=grabadoras_lj)
J.M.ANIM.update(ANIM)
J.M.CENTRALES |= set(ANIM)
V.LLENAS |= set(ANIM)
J.MotorJA.LLENAS = V.LLENAS
J.M.CONVIVEN |= {(a, b) for a in ANIM for b in V.ENCIMA}
