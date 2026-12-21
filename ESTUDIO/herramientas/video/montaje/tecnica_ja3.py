"""Jager Aviación · animaciones del MH370 (21/12/2026).

Incluye: radar civil y militar, cartas del sudeste asiático y del Índico, arcos del satélite, analogía del faro, efecto
Doppler, grabadoras, superficies de búsqueda, fondo marino con robot, y pulsos entre el avión y el satélite.

Contornos y arcos son ESQUEMAS hechos a mano (sin datos cartográficos): todo lleva el rótulo «ESQUEMA · NO A ESCALA».
Los arcos son ilustrativos y están centrados en el punto bajo el satélite (64,5° E).
"""
import math
from PIL import Image, ImageDraw
import estilo_ja as J
import vuelo_ja as V
import tecnica_ja as T
import tecnica_ja2 as T2
from estilo_ja import (W, H, F, B6, B6B, BCX, CYAN, MAG, AMB, WHT, GRY, RED, ICE, cl, ease, ease_back, avion_icono)

_base, _pie, _fin = T._base, T._pie, T._fin
_eb0 = ease_back
ease_back = lambda x: max(0.0, _eb0(x))   # sin valores negativos (-0.0) que rompan rectángulos

# ------------------------------------------------------------------ contornos esquemáticos (lon, lat)
ASIA_SE = [(92, 23), (92.5, 20.5), (94.3, 18.5), (94.3, 16.0), (95.5, 15.8), (97.5, 16.5), (97.7, 14.5), (98.5, 12.0), (98.6, 10.0),
           (98.3, 8.3), (99.2, 7.2), (100.2, 6.0), (100.4, 5.0), (100.6, 3.8), (101.0, 2.8), (102.5, 1.9), (103.5, 1.3), (104.2, 1.4),
           (103.8, 2.6), (103.4, 4.2), (103.0, 5.6), (102.2, 6.2), (101.5, 6.9), (100.5, 7.3), (100.2, 8.5), (99.8, 9.5), (99.2, 10.8),
           (99.5, 12.5), (100.0, 13.4), (100.9, 13.0), (101.5, 12.7), (102.5, 12.2), (103.0, 11.0), (104.5, 10.4), (105.0, 8.7),
           (106.7, 10.3), (107.9, 11.2), (109.2, 12.0), (109.3, 13.9), (108.8, 15.4), (107.3, 16.6), (106.0, 18.5), (106.6, 20.5),
           (108.0, 21.6), (112, 21.8), (112, 23)]
SUMATRA = [(95.3, 5.6), (97.5, 5.2), (98.7, 3.8), (100.4, 2.2), (101.5, 1.6), (103.5, 0.2), (104.5, -1.5), (106.0, -3.0), (105.9, -5.8),
           (104.5, -5.9), (102.3, -4.0), (100.3, -1.0), (98.8, 1.5), (97.3, 3.0), (95.9, 4.4)]
JAVA = [(105.2, -6.8), (106.5, -6.0), (108.5, -6.6), (110.5, -6.9), (112.6, -6.9), (114.5, -7.8), (112.5, -8.4), (110.0, -8.1),
        (108.0, -7.8), (106.0, -7.4)]
BORNEO = [(109.6, 1.8), (111.0, 2.6), (113.0, 3.2), (115.4, 5.0), (117.0, 7.0), (119.0, 5.2), (118.0, 1.0), (116.5, -1.5),
          (116.0, -3.5), (114.5, -3.6), (111.5, -3.0), (110.1, -1.5), (109.0, 0.0)]
SRI_LANKA = [(79.9, 6.0), (81.0, 6.0), (81.9, 7.5), (81.2, 8.9), (80.2, 9.8), (79.8, 8.0)]
INDIA = [(68, 24), (72.8, 21), (73.5, 16), (75.0, 12.0), (76.5, 8.5), (77.5, 8.1), (78.2, 9.0), (79.8, 10.3), (80.3, 13.0), (80.2, 15.8),
         (82.3, 17.0), (84.8, 19.3), (87.0, 21.5), (90, 22.5), (90, 24)]
AUSTRALIA = [(113.0, -22.0), (113.6, -24.5), (114.2, -26.5), (115.0, -29.5), (115.0, -32.0), (115.7, -33.6), (116.0, -35.0),
             (118.0, -35.0), (120.0, -34.0), (124.0, -33.8), (126, -32.3), (129, -31.6), (131, -31.5), (134, -33), (136, -35),
             (138, -35.5), (140, -38), (145, -38.5), (150, -37.5), (153, -30), (153, -25), (150, -22), (146, -19), (145, -15),
             (142.5, -10.7), (141.5, -13), (141, -17), (139, -17.5), (136.5, -15), (136.7, -12.2), (132.5, -11.5), (130, -13),
             (129.5, -15), (126, -14), (123, -17), (121, -19.5), (117, -20.7), (114, -21.8)]
AFRICA = [(0, 14), (43.5, 12.5), (51.2, 11.8), (49, 8), (46.5, 4), (43, 0), (41, -2), (39.5, -4.5), (39.0, -7), (39.5, -10.5),
          (40.5, -14), (40.0, -16.5), (37, -18), (35.3, -21.5), (35.5, -24), (32.8, -26), (32.5, -28.5), (31, -30), (30, -31.5),
          (27, -33.6), (25, -34), (22, -34), (20, -34.8), (18.4, -34), (18, -30), (15, -27), (14, -20), (12, -14), (13, -9), (12, -5),
          (9, -1), (9, 4), (0, 5)]
MADAGASCAR = [(49.3, -12), (50.4, -15), (49.8, -17), (48.5, -20.5), (47.2, -25), (45.1, -25.5), (43.7, -23.5), (43.3, -21.5),
              (44.4, -19.8), (44, -17), (46, -15.8), (47.9, -13.6)]
COSTAS = [ASIA_SE, SUMATRA, JAVA, BORNEO, SRI_LANKA, INDIA, AUSTRALIA, AFRICA, MADAGASCAR]

KUL = (101.7, 2.75); IGARI = (103.6, 6.94); PENANG = (100.3, 5.3); MEKAR = (97.7, 6.6); PEK_DIR = (106.5, 12.0)
ULTIMO_RADAR = (96.8, 7.4)                   # ~370 km al NO de Penang (esquema)
SUBSAT = (64.5, 0.0)
REUNION = (55.5, -21.1); MAURICIO = (57.5, -20.2)
RESTOS = [(REUNION, 'REUNIÓN (2015) · MAURICIO'), ((35.3, -21.0), 'MOZAMBIQUE'), ((22.1, -34.2), 'SUDÁFRICA'), (MAURICIO, ''),
          ((39.6, -7.5), 'TANZANIA'), ((49.5, -16.5), 'MADAGASCAR')]


def circulo_geo(c, rad_deg, a0=0, a1=360, n=90):
    """Puntos de un círculo de radio angular rad_deg (grados de arco) alrededor de c=(lon, lat)."""
    lo, la = map(math.radians, c); r = math.radians(rad_deg); out = []
    for i in range(n + 1):
        b = math.radians(a0 + (a1 - a0) * i / n)
        lat = math.asin(math.sin(la) * math.cos(r) + math.cos(la) * math.sin(r) * math.cos(b))
        lon = lo + math.atan2(math.sin(b) * math.sin(r) * math.cos(la), math.cos(r) - math.sin(la) * math.sin(lat))
        out.append((math.degrees(lon), math.degrees(lat)))
    return out


ARCOS = [30.0, 32.3, 34.6, 36.9, 39.2, 41.5, 44.0]   # ilustrativos
ARCO_SECTOR = (95, 160)                              # sector del círculo que cae sobre el Índico oriental (rumbo desde el subsatélite)


def _costas(t=0):
    return [('costa', c, t) for c in COSTAS]


def mapa(img, u, D, p):
    """Cartas del MH370. p: fase 'ruta'|'giro'|'sur'|'busqueda'|'restos'|'arcos', cams opcional, titulo."""
    fase = p.get('fase', 'ruta')
    cap = _costas()
    if fase in ('ruta', 'giro'):
        cap += [('punto', KUL, 'KUALA LUMPUR', CYAN, 0.2), ('punto', IGARI, 'IGARI', AMB, 0.5)]
        cap.append(('ruta', [KUL, IGARI, PEK_DIR], CYAN, 0.4, 2.2 if fase == 'ruta' else 0.6, 'HACIA PEKÍN', True, (30, -60)))
        if fase == 'giro':
            cap.append(('punto', PENANG, 'PENANG', WHT, 0.3))
            cap.append(('ruta', [IGARI, (102.8, 6.2), (101.5, 5.6), PENANG, MEKAR, ULTIMO_RADAR], MAG, 0.8, 3.6, 'LA VUELTA', False, (-40, 60)))
            cap.append(('punto', ULTIMO_RADAR, '02:22 · ÚLTIMO RADAR', RED, 4.0))
        cams = p.get('cams', [(0, 102.0, 6.0, 150)])
        tit = p.get('titulo', '8 MAR 2014 · MH370')
    elif fase == 'arcos':
        cap.append(('punto', SUBSAT, 'BAJO EL SATÉLITE', CYAN, 0.2))
        n = p.get('n', 7)
        for i, r in enumerate(ARCOS[:n]):
            col = RED if i == 6 else (AMB if i % 2 == 0 else (230, 190, 90))
            cap.append(('ruta', circulo_geo(SUBSAT, r, *ARCO_SECTOR, n=60), col, 0.4 + i * 0.45, 0.9 + i * 0.45,
                        f'ARCO {i + 1}' if i in (0, 6) else '', False, (20, -40)))
        if p.get('sur'):
            ruta = [ULTIMO_RADAR, (95.5, 2.0), (95.0, -8.0), (94.0, -20.0), (93.0, -30.0), circulo_geo(SUBSAT, ARCOS[6], 147, 147, 1)[0]]
            cap.append(('avion', ruta, 3.6, 6.6))
            cap.append(('ruta', ruta, MAG, 3.6, 6.6, 'CORREDOR SUR', True, (60, 260)))
        cams = p.get('cams', [(0, 85, -12, 26)])
        tit = p.get('titulo', 'SIETE SALUDOS · SIETE ARCOS')
    elif fase == 'busqueda':
        zonas = [((103, 8), 'GOLFO DE TAILANDIA'), ((99, 3), 'MALACA'), ((94, 10), 'ANDAMÁN'), ((95, -30), 'SUR DEL ÍNDICO')]
        for i, (ll, lab) in enumerate(zonas):
            cap.append(('punto', ll, lab, RED if i == 3 else AMB, 0.3 + i * 0.9))
        cap.append(('ruta', circulo_geo(SUBSAT, ARCOS[6], *ARCO_SECTOR, n=60), RED, 3.0, 3.8, '', False))
        cams = p.get('cams', [(0, 98, -12, 22)])
        tit = p.get('titulo', 'BUSCAR EN EL SITIO EQUIVOCADO')
    elif fase == 'restos':
        cap.append(('ruta', circulo_geo(SUBSAT, ARCOS[6], *ARCO_SECTOR, n=60), RED, 0.0, 0.3, '', False))
        for i, (ll, lab) in enumerate(RESTOS):
            cap.append(('ruta', [(92, -35), ((92 + ll[0]) / 2, (-35 + ll[1]) / 2 - 4), ll], (120, 170, 220), 0.3 + i * 0.6, 1.3 + i * 0.6, '', True))
            cap.append(('punto', ll, lab, AMB if i else CYAN, 1.2 + i * 0.6))
        cams = p.get('cams', [(0, 62, -20, 24)])
        tit = p.get('titulo', 'LO QUE TRAJO EL MAR')
    else:
        cams = [(0, 90, -10, 30)]; tit = ''
    return J.carta(img, u, D, dict(cams=cams, capas=cap, titulo=tit))


# ------------------------------------------------------------------ radar
def radar(img, u, D, p):
    """p: modo 'civil'|'militar'; apaga=t (la etiqueta desaparece en t); giro=bool (el eco da la vuelta); hora"""
    im, d = _base()
    modo = p.get('modo', 'civil')
    col = (90, 230, 120) if modo == 'civil' else AMB
    d.rectangle([0, 0, W, H], fill=(4, 14, 10, 255) if modo == 'civil' else (16, 12, 4, 255))
    cx, cy, R = W / 2, H / 2 + 40, 470
    for r in (R, R * 0.66, R * 0.33):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col + (110,), width=2)
    d.line([(cx - R, cy), (cx + R, cy)], fill=col + (60,), width=1); d.line([(cx, cy - R), (cx, cy + R)], fill=col + (60,), width=1)
    a = u * 2.4
    for j in range(40):
        aa = a - j * 0.02
        d.line([(cx, cy), (cx + R * math.cos(aa), cy + R * math.sin(aa))], fill=col + (int(120 * (1 - j / 40)),), width=4)
    # eco
    if p.get('giro'):
        k = cl(u / max(D - 0.5, 1))
        th = math.pi * 1.1 * ease(k)
        ex, ey = cx + 140 + 160 * math.cos(math.pi / 2 - th) - 160, cy - 60 - 160 * math.sin(math.pi / 2 - th) + 160
    else:
        ex, ey = cx + 180 + u * 6, cy - 120 - u * 8
    apaga = p.get('apaga')
    vis = apaga is None or u < apaga or (u < apaga + 0.6 and int(u * 8) % 2 == 0)
    eco_vis = modo == 'militar' or vis
    if eco_vis:
        d.ellipse([ex - 12, ey - 12, ex + 12, ey + 12], fill=col + (255,))
    if vis and modo == 'civil':
        d.line([(ex + 12, ey - 12), (ex + 60, ey - 60)], fill=col + (255,), width=2)
        d.text((ex + 66, ey - 110), 'MH370', font=F(B6B, 40), fill=col + (255,))
        d.text((ex + 66, ey - 66), 'FL350', font=F(B6, 30), fill=col + (220,))
    if modo == 'militar':
        d.text((ex + 30, ey - 60), 'ECO SIN IDENTIFICAR', font=F(B6B, 30), fill=col + (230,))
    if apaga is not None and u > apaga + 0.6:
        q = ease_back(cl((u - apaga - 0.6) / 0.4))
        d.text((W / 2, 120), p.get('aviso', 'TRANSPONDEDOR: SIN RESPUESTA'), font=F(BCX, int(84 * q) + 1), fill=RED + (255,), anchor='mm')
    d.text((60, 50), p.get('hora', '01:21'), font=F(BCX, 70), fill=col + (255,))
    d.text((W - 60, 50), 'RADAR CIVIL' if modo == 'civil' else 'RADAR MILITAR', font=F(B6B, 34), fill=col + (255,), anchor='ra')
    _pie(d, 'RECREACIÓN · NO ES LA PANTALLA REAL')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ pulsos satélite ↔ avión
def pulsos(img, u, D, p):
    im, d = _base()
    sx, sy = W / 2, 170
    d.rectangle([sx - 40, sy - 30, sx + 40, sy + 30], fill=(200, 200, 210, 255))
    d.rectangle([sx - 170, sy - 18, sx - 50, sy + 18], fill=(40, 80, 160, 255)); d.rectangle([sx + 50, sy - 18, sx + 170, sy + 18], fill=(40, 80, 160, 255))
    d.text((sx, sy - 80), 'SATÉLITE', font=F(B6B, 32), fill=WHT + (255,), anchor='mm')
    # tierra curva
    d.ellipse([-600, 760, W + 600, 2600], fill=(14, 40, 70, 255), outline=(80, 140, 200, 255), width=3)
    ax = W / 2 + 500 * math.sin(u * 0.3); ay = 700
    avion_icono(d, ax, ay, 40, math.pi / 2, WHT)
    per = p.get('periodo', 1.6); n = int(u / per)
    f = (u % per) / per
    if f < 0.5:
        q = f / 0.5; x, y = sx + (ax - sx) * q, sy + (ay - sy) * q; c = CYAN; lab = '¿SIGUES AHÍ?'
    else:
        q = (f - 0.5) / 0.5; x, y = ax + (sx - ax) * q, ay + (sy - ay) * q; c = AMB; lab = 'SÍ'
    d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=c + (255,))
    d.text((x + 30, y), lab, font=F(B6B, 34), fill=c + (255,), anchor='lm')
    d.text((W - 80, 300), f'CONEXIONES: {n + 1}', font=F(BCX, 60), fill=WHT + (255,), anchor='rm')
    if p.get('sin_posicion') and u > 1.5:
        q = ease_back(cl((u - 1.5) / 0.4))
        d.text((W / 2, 960), 'NO DICE DÓNDE ESTÁ', font=F(BCX, int(100 * q) + 1), fill=RED + (255,), anchor='mm')
    _pie(d)
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ faro en la niebla
def faro(img, u, D, p):
    im, d = _base()
    d.rectangle([0, 0, W, H], fill=(16, 22, 32, 255))
    fx, fy = 380, 640
    d.polygon([(fx - 40, fy + 200), (fx + 40, fy + 200), (fx + 22, fy - 120), (fx - 22, fy - 120)], fill=(220, 220, 225, 255))
    for i in range(4):
        d.rectangle([fx - 30 + i * 2, fy - 60 + i * 60, fx + 30 - i * 2, fy - 40 + i * 60], fill=RED + (255,))
    on = int(u * 2) % 2 == 0
    d.ellipse([fx - 30, fy - 170, fx + 30, fy - 110], fill=(AMB if on else (120, 100, 40)) + (255,))
    # círculos de distancia
    R = 640
    k = ease(cl((u - 0.8) / 1.5))
    d.arc([fx - R * k, fy - R * k, fx + R * k, fy + R * k], -60, 60, fill=CYAN + (255,), width=6)
    if u > 2.4:
        d.text((fx + R * 0.80, fy + R * 0.45), 'A 640 m', font=F(BCX, 60), fill=CYAN + (255,))
    # barco: posible en cualquier punto del arco
    for j, ang in enumerate((-40, -10, 25)):
        if u > 2.6 + j * 0.3:
            bx, by = fx + R * math.cos(math.radians(ang)), fy + R * math.sin(math.radians(ang))
            d.polygon([(bx - 40, by), (bx + 40, by), (bx + 26, by + 26), (bx - 26, by + 26)], fill=(WHT if j == 1 else GRY) + (255,))
            d.text((bx, by - 30), '?', font=F(BCX, 50), fill=AMB + (255,), anchor='mm')
    # niebla
    for i in range(6):
        y = 120 + i * 160 + 20 * math.sin(u + i)
        d.rectangle([0, y, W, y + 60], fill=(200, 210, 220, 22))
    d.text((W / 2, 70), p.get('titulo', 'SOLO LA DISTANCIA, NO LA DIRECCIÓN'), font=F(BCX, 72), fill=WHT + (255,), anchor='mm')
    _pie(d, 'ANALOGÍA')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ Doppler
def doppler(img, u, D, p):
    im, d = _base()
    x0 = 300 + u * 220
    for i in range(40):
        te = i * 0.25
        if te > u:
            break
        age = u - te
        cxx = 300 + 220 * te
        r = age * 300
        d.ellipse([cxx - r, H / 2 - r, cxx + r, H / 2 + r], outline=CYAN + (max(0, 200 - i * 12),), width=3)
    avion_icono(d, x0, H / 2, 46, math.pi / 2, WHT)
    d.text((W - 120, H / 2 - 260), 'SE ACERCA:\nONDAS JUNTAS', font=F(B6B, 36), fill=AMB + (255,), anchor='rm', align='right')
    d.text((120, H / 2 - 260), 'SE ALEJA:\nONDAS SEPARADAS', font=F(B6B, 36), fill=MAG + (255,), anchor='lm')
    if p.get('sur') and u > 2.0:
        q = ease(cl((u - 2.0) / 0.5))
        d.rounded_rectangle([W / 2 - 420, H - 270, W / 2 - 40, H - 150], 16, fill=(30, 20, 20, 255), outline=RED + (255,), width=4)
        d.text((W / 2 - 230, H - 210), 'NORTE ✗'.replace('✗', 'X'), font=F(BCX, 70), fill=RED + (int(255 * q),), anchor='mm')
        d.rounded_rectangle([W / 2 + 40, H - 270, W / 2 + 420, H - 150], 16, fill=(16, 30, 24, 255), outline=(90, 220, 140, 255), width=4)
        d.text((W / 2 + 230, H - 210), 'SUR', font=F(BCX, 70), fill=(90, 220, 140, int(255 * q)), anchor='mm')
    d.text((W / 2, 90), p.get('titulo', 'LA SEGUNDA PISTA: LA FRECUENCIA'), font=F(BCX, 80), fill=WHT + (255,), anchor='mm')
    _pie(d, 'ESQUEMA DEL EFECTO DOPPLER')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ grabadoras
def grabadoras(img, u, D, p):
    im, d = _base()
    for i, (lab, horas, col) in enumerate((('DATOS (FDR)', 25, CYAN), ('VOCES (CVR)', 2, AMB))):
        y = 360 + i * 300
        d.rounded_rectangle([160, y - 70, 520, y + 70], 16, fill=(230, 110, 30, 255))
        d.text((340, y), lab, font=F(BCX, 50), fill=(20, 20, 20, 255), anchor='mm')
        x0, x1 = 600, 1760
        d.rectangle([x0, y - 30, x1, y + 30], outline=GRY + (255,), width=3)
        k = ease(cl((u - 0.4 - i * 0.6) / 1.2))
        fr = horas / 25
        d.rectangle([x1 - (x1 - x0) * fr * k, y - 24, x1, y + 24], fill=col + (255,))
        d.text((x1, y + 70), f'{horas} H', font=F(BCX, 56), fill=col + (int(255 * k),), anchor='rm')
    # marca del giro y del final
    d.line([(1435, 220), (1435, 860)], fill=MAG + (200,), width=4); d.text((1435, 200), 'GIRO 01:21', font=F(B6B, 30), fill=MAG + (255,), anchor='mm')
    d.line([(1760, 220), (1760, 860)], fill=RED + (200,), width=4); d.text((1760, 200), 'FINAL 08:19', font=F(B6B, 30), fill=RED + (255,), anchor='rm')
    if u > 2.6:
        q = ease(cl((u - 2.6) / 0.4))
        d.text((W / 2, 980), 'LAS VOCES DEL GIRO SE HABRÍAN BORRADO', font=F(BCX, 64), fill=AMB + (int(255 * q),), anchor='mm')
    _pie(d, 'ESQUEMA · NO A ESCALA')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ superficies de búsqueda
def superficies(img, u, D, p):
    im, d = _base()
    items = p.get('items', [('2014–2017 · AUSTRALIA', 120000, CYAN), ('2018 · OCEAN INFINITY', 112000, AMB), ('2026 · ZONA NUEVA', 15000, RED)])
    base = 1.75   # px por km² en raíz
    x = 160
    for i, (lab, km, col) in enumerate(items):
        k = ease_back(cl((u - 0.3 - i * 0.8) / 0.5))
        lado = max(math.sqrt(km) * base * k, 1)
        y1 = 860
        d.rectangle([x, y1 - lado, x + lado, y1], fill=col + (70,), outline=col + (255,), width=5)
        if k > 0.5:
            d.text((x + lado / 2, y1 + 50), f'{km:,} km²'.replace(',', '.'), font=F(BCX, 56), fill=col + (255,), anchor='mm')
            d.text((x + lado / 2, y1 + 110), lab, font=F(B6B, 26), fill=WHT + (255,), anchor='mm')
        x += math.sqrt(km) * base + 120
    if p.get('nota') and u > 2.8:
        q = ease(cl((u - 2.8) / 0.4))
        d.text((W / 2, 110), p['nota'], font=F(BCX, 70), fill=WHT + (int(255 * q),), anchor='mm')
    _pie(d, 'ESQUEMA · ÁREAS PROPORCIONALES')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ fondo marino con robot de sonar
def fondo(img, u, D, p):
    im, d = _base()
    d.rectangle([0, 0, W, H], fill=(6, 18, 34, 255))
    d.rectangle([0, 0, W, 90], fill=(30, 70, 120, 255))
    pts = [(x, 760 + 140 * math.sin(x / 170) + 90 * math.sin(x / 63 + 1) + 60 * math.sin(x / 31)) for x in range(0, W + 20, 20)]
    d.polygon(pts + [(W, H), (0, H)], fill=(40, 46, 56, 255))
    d.line(pts, fill=(120, 130, 150, 255), width=3)
    rx = (u * 240) % (W + 400) - 200; ry = 520
    d.rounded_rectangle([rx - 90, ry - 26, rx + 90, ry + 26], 26, fill=(240, 200, 40, 255))
    d.polygon([(rx - 30, ry + 26), (rx - 120, ry + 300), (rx + 60, ry + 300), (rx + 30, ry + 26)], fill=CYAN + (40,))
    d.text((W - 60, 130), p.get('prof', 'PROFUNDIDAD: VARIOS KM'), font=F(B6B, 34), fill=WHT + (255,), anchor='ra')
    if p.get('avion'):
        s = 0.9 - 0.85 * ease(cl(u / 3.0))
        V.pegar_rot(im, V.bimotor_sprite(900, librea=(20, 40, 120), cola=(200, 30, 40)), W * 0.62, 700, 0.15, max(s, 0.05))
        d.text((W * 0.62, 600), '777 · 63 m', font=F(B6B, 30), fill=WHT + (255,), anchor='mm')
    d.text((W / 2, 50), p.get('titulo', 'BUSCAR EN EL FONDO'), font=F(BCX, 64), fill=WHT + (255,), anchor='mm')
    _pie(d, 'ESQUEMA · NO A ESCALA')
    return _fin(img, im, u, D)


ANIM = dict(jm_mapa=mapa, jm_radar=radar, jm_pulsos=pulsos, jm_faro=faro, jm_doppler=doppler, jm_grabadoras=grabadoras,
            jm_superficies=superficies, jm_fondo=fondo)
J.M.ANIM.update(ANIM)
J.M.CENTRALES |= set(ANIM)
V.LLENAS |= set(ANIM)
J.MotorJA.LLENAS = V.LLENAS
J.M.CONVIVEN |= {(a, b) for a in ANIM for b in V.ENCIMA}
