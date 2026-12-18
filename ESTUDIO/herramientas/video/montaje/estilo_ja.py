"""Estilo de montaje de Jager Aviación: «expediente de vuelo» (D-ESTUDIO-020, CANALES/jager-aviacion/ESTILO.md).

Usa el motor común (planos, reparto anti-repetición, sincronía, render) pero con identidad propia:
paleta azul noche / cian / magenta / ámbar, tipografías B612 y Barlow Condensed, cartas aeronáuticas,
telemetría, caja negra (bucle abierto), barra de progreso de vuelo, fichas de informe y transiciones
por nubes, giro de horizonte y fundido a blanco. Ningún recurso de Código Mafia (sellos, candado, terminal,
whip, flash, Inter) se usa aquí.
"""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
import motor as M

W, H, FPS = M.W, M.H, M.FPS
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fuentes')
B6 = os.path.join(FD, 'B612-Regular.ttf'); B6B = os.path.join(FD, 'B612-Bold.ttf')
BC = os.path.join(FD, 'BarlowCondensed-Bold.ttf'); BCX = os.path.join(FD, 'BarlowCondensed-ExtraBold.ttf')
BCS = os.path.join(FD, 'BarlowCondensed-SemiBold.ttf')

NAVY = (11, 27, 43); NAVY2 = (17, 38, 60); GRID = (26, 50, 76)
CYAN = (63, 208, 255); MAG = (255, 63, 210); AMB = (255, 176, 0); WHT = (236, 243, 249)
GRY = (128, 148, 168); RED = (255, 64, 64); ORANGE = (255, 122, 24); ICE = (196, 214, 230)

_FC = {}


def F(path, size):
    k = (path, int(size))
    if k not in _FC:
        _FC[k] = ImageFont.truetype(path, int(size))
    return _FC[k]


ease = M.ease; ease_back = M.ease_back; fade = M.fade


def cl(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def capa():
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); return L, ImageDraw.Draw(L)


def pegar(img, L, alpha=1.0):
    if alpha <= 0:
        return img
    if alpha < 1:
        L.putalpha(L.getchannel('A').point(lambda v: int(v * alpha)))
    img = img.convert('RGB') if img.mode != 'RGB' else img
    img.paste(L, (0, 0), L)
    return img


def tw(txt, ft):
    return ft.getlength(txt)


def txt(d, s, ft, x, y, col, a=255, anchor='la', sombra=True):
    if sombra:
        d.text((x + 3, y + 4), s, font=ft, fill=(0, 0, 0, int(a * 0.55)), anchor=anchor)
    d.text((x, y), s, font=ft, fill=col + (int(a),), anchor=anchor)


def escribir(s, u, cps=38):
    """Texto que se escribe como en un terminal de datos (no el de CM: sin cursor verde)."""
    return s[:max(0, int(u * cps))]


def tri(d, x, y, r, col, w=3, fill=None):
    pts = [(x, y - r), (x + r * 0.87, y + r * 0.5), (x - r * 0.87, y + r * 0.5)]
    d.polygon(pts, outline=col, width=w, fill=fill)


def esquinas(d, x0, y0, x1, y1, col, a=255, l=46, w=4):
    for (x, y, sx, sy) in [(x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)]:
        d.line([(x, y), (x + l * sx, y)], fill=col + (a,), width=w); d.line([(x, y), (x, y + l * sy)], fill=col + (a,), width=w)


def panel(d, x0, y0, x1, y1, a=200, borde=CYAN):
    d.rectangle([x0, y0, x1, y1], fill=NAVY + (a,))
    d.line([(x0, y0), (x1, y0)], fill=borde + (230,), width=3)


def avion_icono(d, x, y, s, ang, col=WHT, a=255):
    """Silueta de avión vista desde arriba (genérica, sin librea)."""
    pts = [(0, -1.0), (0.09, -0.75), (0.09, -0.2), (0.85, 0.15), (0.85, 0.28), (0.09, 0.12), (0.07, 0.6), (0.32, 0.8), (0.32, 0.9),
           (0, 0.82), (-0.32, 0.9), (-0.32, 0.8), (-0.07, 0.6), (-0.09, 0.12), (-0.85, 0.28), (-0.85, 0.15), (-0.09, -0.2), (-0.09, -0.75)]
    c, sn = math.cos(ang), math.sin(ang)
    P = [(x + s * (px * c - py * sn), y + s * (px * sn + py * c)) for px, py in pts]
    d.polygon(P, fill=col + (a,))


def dc10_perfil(d, x, y, s, col=WHT, a=255, linea=None):
    """Perfil lateral esquemático de un trirreactor de fuselaje ancho (motor de cola en la deriva)."""
    f = lambda px, py: (x + px * s, y + py * s)
    d.rounded_rectangle([f(-1.0, -0.09), f(0.86, 0.09)], radius=int(0.09 * s), fill=col + (a,))
    d.polygon([f(0.86, -0.09), f(1.0, -0.02), f(0.98, 0.04), f(0.86, 0.09)], fill=col + (a,))          # morro
    d.polygon([f(-0.78, -0.09), f(-0.98, -0.52), f(-0.86, -0.52), f(-0.6, -0.09)], fill=col + (a,))      # deriva
    d.rounded_rectangle([f(-0.98, -0.40), f(-0.66, -0.29)], radius=int(0.04 * s), fill=col + (a,))       # motor de cola
    d.polygon([f(-0.2, 0.03), f(-0.5, 0.25), f(-0.38, 0.25), f(0.12, 0.05)], fill=col + (int(a * 0.85),))  # ala
    d.rounded_rectangle([f(-0.2, 0.12), f(0.05, 0.21)], radius=int(0.04 * s), fill=col + (a,))           # motor ala
    d.polygon([f(-0.84, 0.0), f(-1.02, 0.12), f(-0.94, 0.12), f(-0.72, 0.02)], fill=col + (a,))          # estabilizador
    for k in range(18):
        wx = 0.7 - k * 0.085
        d.ellipse([f(wx, -0.03), f(wx + 0.03, 0.0)], fill=NAVY + (a,))


# ------------------------------------------------------------------ banco con gradación propia (fría, limpia)
class BancoJA(M.Banco):
    @staticmethod
    def _grado(im):
        im = ImageEnhance.Contrast(im).enhance(1.06)
        im = ImageEnhance.Color(im).enhance(0.78)
        a = np.asarray(im).astype(np.int16)
        lum = a.mean(axis=2, keepdims=True)
        sombra = np.clip((120 - lum) / 120, 0, 1); luz = np.clip((lum - 150) / 105, 0, 1)
        a = a + (sombra * np.array([-8, 2, 14])).astype(np.int16) + (luz * np.array([-4, 2, 6])).astype(np.int16)
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


# ------------------------------------------------------------------ proyección de mapas
class Proy:
    def __init__(self, lon0, lat0, s, cx=W / 2, cy=H / 2):
        self.lon0, self.lat0, self.s, self.cx, self.cy = lon0, lat0, s, cx, cy
        self.k = math.cos(math.radians(lat0))

    def __call__(self, lon, lat):
        return (self.cx + (lon - self.lon0) * self.k * self.s, self.cy - (lat - self.lat0) * self.s)


def interp_cam(cams, u):
    """cams: [(t, lon, lat, s)] → cámara en u (con suavizado)."""
    if u <= cams[0][0]:
        return cams[0][1:]
    for (t0, *a), (t1, *b) in zip(cams, cams[1:]):
        if u < t1:
            k = ease((u - t0) / max(t1 - t0, 1e-3))
            lon = a[0] + (b[0] - a[0]) * k; lat = a[1] + (b[1] - a[1]) * k
            s = math.exp(math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * k)
            return lon, lat, s
    return cams[-1][1:]


# contornos esquemáticos (no a escala de detalle: los mapas llevan el rótulo «ESQUEMA»)
NZ_N = [(172.7, -34.4), (173.9, -35.1), (174.6, -36.2), (175.9, -36.8), (175.9, -37.6), (177.9, -37.6), (178.5, -37.7), (177.9, -39.1),
        (176.9, -39.6), (176.2, -40.9), (175.2, -41.6), (174.6, -41.3), (175.2, -40.3), (174.0, -39.5), (173.8, -39.1), (174.6, -38.6),
        (174.7, -37.3), (174.3, -36.6), (173.3, -35.1)]
NZ_S = [(172.7, -40.5), (174.3, -41.0), (174.2, -41.8), (173.0, -43.0), (172.8, -43.8), (171.3, -44.3), (170.8, -45.9), (169.0, -46.6),
        (166.5, -46.1), (166.7, -45.2), (168.4, -44.0), (170.6, -42.8), (171.5, -41.7), (172.1, -40.8)]
ANT = [(150, -68.5), (158, -69.3), (163, -70.6), (167, -71.8), (170.3, -72.0), (170.2, -73.5), (167.0, -74.5), (165.0, -75.5), (163.3, -76.6),
       (163.6, -77.6), (164.4, -78.0), (166.5, -78.4), (172, -78.5), (180, -78.3), (190, -78.5), (200, -78.6), (205, -77.0), (210, -75.0),
       (210, -90), (150, -90)]
ROSS = [(165.9, -77.55), (166.25, -77.27), (167.4, -77.17), (168.8, -77.22), (169.5, -77.47), (168.6, -77.68), (167.3, -77.74),
        (166.8, -77.88), (166.45, -77.86), (166.2, -77.7)]
VICTORIA = [(160.5, -76.0), (162.6, -76.4), (163.2, -77.0), (163.6, -77.5), (164.2, -77.9), (164.6, -78.2), (160.5, -78.2)]
EREBUS = (167.17, -77.53); MCMURDO = (166.67, -77.85); SCOTT = (166.77, -77.85); IMPACTO = (167.45, -77.42)
AUCKLAND = (174.76, -36.85); CHRISTCHURCH = (172.64, -43.53)
# rutas finales (esquema): la de la reunión baja por el estrecho, ~40 km al oeste del Erebus; la cargada pasa por encima
NORTE = (169.0, -75.6)
RUTA_REUNION = [NORTE, (165.3, -77.5), (164.9, -77.9)]
RUTA_CARGADA = [NORTE, EREBUS, MCMURDO]


def carta(img, u, D, p):
    """Carta aeronáutica animada. p: cams, capas=[...], titulo, esquema=True.
    capas: ('costa', pts, t) · ('isla', pts, t) · ('ruta', pts, color, t0, t1, etiqueta, dashed) ·
           ('punto', lonlat, etiqueta, color, t) · ('volcan', lonlat, etiqueta, t) · ('avion', pts, t0, t1) ·
           ('cota', a, b, texto, t) · ('base', lonlat, etiqueta, t)"""
    base = Image.new('RGB', (W, H), NAVY)
    if p.get('sobre'):          # carta translúcida sobre la imagen de fondo
        base = Image.blend(img, base, 0.86)
    d = ImageDraw.Draw(base, 'RGBA')
    lon, lat, s = interp_cam(p['cams'], u)
    P = Proy(lon, lat, s)
    # retícula de coordenadas
    paso_lat = 0.25 if s > 900 else (1 if s > 140 else 5)
    paso_lon = paso_lat * 4 if s > 900 else paso_lat * 2
    lat_a = math.floor((lat - H / s) / paso_lat) * paso_lat
    while lat_a < lat + H / s:
        y = P(lon, lat_a)[1]; d.line([(0, y), (W, y)], fill=GRID + (255,), width=1)
        g = int(abs(lat_a)); mi = int(round((abs(lat_a) - g) * 60))
        d.text((10, y + 4), f"{g}°{mi:02d}'{'S' if lat_a < 0 else 'N'}", font=F(B6, 20), fill=GRY + (200,))
        lat_a += paso_lat
    lon_a = math.floor((lon - W / (s * P.k)) / paso_lon) * paso_lon
    while lon_a < lon + W / (s * P.k):
        x = P(lon_a, lat)[0]; d.line([(x, 0), (x, H)], fill=GRID + (255,), width=1)
        ll = lon_a if lon_a <= 180 else lon_a - 360
        d.text((x + 6, 8), f"{abs(ll):g}°{'E' if ll >= 0 else 'W'}", font=F(B6, 20), fill=GRY + (200,))
        lon_a += paso_lon
    for c in p['capas']:
        tipo = c[0]
        if tipo in ('costa', 'isla'):
            k = cl((u - c[2]) / 0.6)
            if k > 0:
                d.polygon([P(*q) for q in c[1]], fill=NAVY2 + (int(255 * k),), outline=(110, 150, 190, int(255 * k)))
    for c in p['capas']:
        tipo = c[0]
        if tipo == 'ruta':
            _, pts, col, t0, t1, etiq, dashed = c[:7]
            k = cl((u - t0) / max(t1 - t0, 0.01))
            if k <= 0:
                continue
            seg = [P(*q) for q in pts]
            L = [math.dist(a, b) for a, b in zip(seg, seg[1:])]; tot = sum(L) * ease(k)
            acc = 0
            for (a, b), l in zip(zip(seg, seg[1:]), L):
                if acc >= tot:
                    break
                f = min(1, (tot - acc) / max(l, 1e-3)); bb = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
                if dashed:
                    n = max(1, int(math.dist(a, bb) / 22))
                    for i in range(n):
                        if i % 2 == 0:
                            q0 = (a[0] + (bb[0] - a[0]) * i / n, a[1] + (bb[1] - a[1]) * i / n)
                            q1 = (a[0] + (bb[0] - a[0]) * (i + 1) / n, a[1] + (bb[1] - a[1]) * (i + 1) / n)
                            d.line([q0, q1], fill=col + (255,), width=7)
                else:
                    d.line([a, bb], fill=col + (255,), width=7)
                acc += l
            if len(seg) <= 12:
                for q in seg[1:-1]:
                    tri(d, q[0], q[1], 16, col)
            if etiq and k > 0.3:
                dx, dy = c[7] if len(c) > 7 else (30, -70)
                lx, ly = seg[1][0] + dx, seg[1][1] + dy
                a_ = int(255 * cl((k - 0.3) / 0.3))
                for i, ln in enumerate(etiq.split('\n')):
                    d.text((lx, ly + i * 34), ln, font=F(B6B if i == 0 else B6, 28 if i == 0 else 24), fill=col + (a_,))
        elif tipo == 'punto':
            _, ll, etiq, col, t0 = c; k = ease_back(cl((u - t0) / 0.35))
            if k > 0:
                x, y = P(*ll); r = 10 * k
                d.ellipse([x - r, y - r, x + r, y + r], fill=col + (255,))
                d.ellipse([x - r * 2.2, y - r * 2.2, x + r * 2.2, y + r * 2.2], outline=col + (int(120 * k),), width=2)
                d.text((x + 22, y - 16), etiq, font=F(B6B, 28), fill=WHT + (int(255 * cl((u - t0) / 0.4)),))
        elif tipo == 'base':
            _, ll, etiq, t0 = c; k = cl((u - t0) / 0.4)
            if k > 0:
                x, y = P(*ll)
                d.rectangle([x - 9, y - 9, x + 9, y + 9], outline=CYAN + (int(255 * k),), width=3)
                d.text((x - 16, y + 14), etiq, font=F(B6, 24), fill=CYAN + (int(255 * k),), anchor='ra')
        elif tipo == 'volcan':
            _, ll, etiq, t0 = c; k = cl((u - t0) / 0.5)
            if k > 0:
                x, y = P(*ll)
                for i, r in enumerate((80, 54, 30)):
                    rr = r * (s / 1500) ** 0.5
                    d.ellipse([x - rr, y - rr * 0.72, x + rr, y + rr * 0.72], outline=(170, 190, 210, int(110 * k)), width=2)
                pul = 1 + 0.08 * math.sin(u * 5)
                d.polygon([(x, y - 24 * pul), (x + 22 * pul, y + 15), (x - 22 * pul, y + 15)], fill=RED + (int(255 * k),))
                if etiq:
                    d.text((x + 34, y - 52), etiq[0], font=F(B6B, 32), fill=WHT + (int(255 * k),))
                    if len(etiq) > 1:
                        d.text((x + 34, y - 14), etiq[1], font=F(B6, 26), fill=GRY + (int(255 * k),))
        elif tipo == 'avion':
            _, pts, t0, t1 = c[:4]
            if u >= t0:
                k = cl((u - t0) / max(t1 - t0, 0.01))
                seg = [P(*q) for q in pts]
                L = [math.dist(a, b) for a, b in zip(seg, seg[1:])]; tot = sum(L) * k; acc = 0
                pos, ang = seg[0], 0
                for (a, b), l in zip(zip(seg, seg[1:]), L):
                    if acc + l >= tot:
                        f = (tot - acc) / max(l, 1e-3); pos = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
                        ang = math.atan2(b[1] - a[1], b[0] - a[0]) + math.pi / 2; break
                    acc += l
                    pos, ang = b, math.atan2(b[1] - a[1], b[0] - a[0]) + math.pi / 2
                for j in range(1, 14):          # estela de partículas
                    q = cl(k - j * 0.012)
                    tt = sum(L) * q; ac = 0; pp = seg[0]
                    for (a, b), l in zip(zip(seg, seg[1:]), L):
                        if ac + l >= tt:
                            f = (tt - ac) / max(l, 1e-3); pp = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); break
                        ac += l
                    r = 6 - j * 0.35
                    d.ellipse([pp[0] - r, pp[1] - r, pp[0] + r, pp[1] + r], fill=WHT + (int(180 - j * 12),))
                avion_icono(d, pos[0], pos[1], 30, ang)
        elif tipo == 'cota':
            _, a, b, texto, t0 = c; k = cl((u - t0) / 0.5)
            if k > 0:
                A, B = P(*a), P(*b); Bk = (A[0] + (B[0] - A[0]) * ease(k), A[1] + (B[1] - A[1]) * ease(k))
                d.line([A, Bk], fill=AMB + (255,), width=4)
                for q in (A, Bk):
                    d.line([(q[0], q[1] - 16), (q[0], q[1] + 16)], fill=AMB + (255,), width=4)
                d.text(((A[0] + Bk[0]) / 2, A[1] + 26), texto, font=F(BCX, 70), fill=AMB + (int(255 * k),), anchor='ma')
        elif tipo == 'texto':
            _, xy, s_, col, t0, size = c; k = cl((u - t0) / 0.4)
            if k > 0:
                d.text(xy, s_, font=F(B6B, size), fill=col + (int(255 * k),))
    if p.get('titulo'):
        tt = p['titulo']; ft = F(BCX, 58)
        d.rectangle([60, H - 140, 60 + tw(tt, ft) + 60, H - 60], fill=NAVY + (220,))
        d.line([(60, H - 140), (60 + tw(tt, ft) + 60, H - 140)], fill=CYAN + (255,), width=3)
        d.text((90, H - 132), tt, font=ft, fill=WHT + (255,))
    if p.get('esquema', True):
        d.text((W - 40, H - 40), 'ESQUEMA · NO A ESCALA', font=F(B6, 22), fill=GRY + (220,), anchor='rd')
    a = fade(u, D, 0.35, 0.35)
    return Image.blend(img, base, a) if a < 1 else base


# ------------------------------------------------------------------ telemetría / datos
def telemetria(img, u, D, p):
    """Panel de datos de vuelo. p: campos=[(etiqueta, valor)], x, y, cuenta=(texto, t_desde, s0) opcional, visor=True"""
    L, d = capa(); a = fade(u, D, 0.2, 0.3)
    if p.get('visor', True):
        esquinas(d, 70, 70, W - 70, H - 70, CYAN, 220)
    x, y = p.get('x', 110), p.get('y', 120)
    campos = p.get('campos', [])
    if campos:
        hgt = 40 + 112 * len(campos)
        panel(d, x, y, x + 470, y + hgt, 185)
        for i, (et, va) in enumerate(campos):
            ti = 0.15 + i * 0.25
            if u < ti:
                continue
            d.text((x + 30, y + 22 + i * 112), et, font=F(B6, 28), fill=GRY + (255,))
            d.text((x + 30, y + 56 + i * 112), escribir(va, u - ti, 30), font=F(B6B, 56), fill=WHT + (255,))
    if p.get('cuenta'):
        et, s0 = p['cuenta']
        rest = max(0.0, s0 - u)
        panel(d, W - 570, 120, W - 110, 300, 185, RED)
        d.text((W - 540, 140), et, font=F(B6B, 30), fill=AMB + (255,))
        parp = 255 if (int(u * 4) % 2 == 0 or rest > 2) else 140
        d.text((W - 540, 182), f"T−00:{int(math.ceil(rest)):02d}", font=F(B6B, 84), fill=RED + (parp,))
    if p.get('fecha'):
        ft = F(B6B, 40); wf = tw(p['fecha'], ft)
        d.rectangle([90, H - 166, 130 + wf, H - 96], fill=NAVY + (200,))
        d.text((110, H - 150), p['fecha'], font=ft, fill=CYAN + (255,))
    return pegar(img, L, a)


def altimetro(img, u, D, p):
    """Cinta de altímetro que baja de a a b (unidades del texto). p: a, b, unidad, etiqueta"""
    L, d = capa(); a = fade(u, D, 0.2, 0.3)
    k = ease(cl(u / max(p.get('dur_baja', D * 0.75), 0.1)))
    v = p['a'] + (p['b'] - p['a']) * k
    x0, y0, x1, y1 = W - 420, 180, W - 160, H - 180
    panel(d, x0, y0, x1, y1, 200)
    cy = (y0 + y1) / 2; esc = p.get('escala', 0.12)
    paso = p.get('paso', 500)
    base = math.floor(v / paso) * paso
    for i in range(-6, 7):
        val = base + i * paso
        yy = cy - (val - v) * esc
        if y0 + 10 < yy < y1 - 10 and val >= 0:
            d.line([(x0 + 20, yy), (x0 + 60, yy)], fill=GRY + (255,), width=3)
            d.text((x0 + 80, yy), f"{int(val):,}".replace(',', '.'), font=F(B6, 30), fill=GRY + (255,), anchor='lm')
    d.rectangle([x0 - 10, cy - 46, x1 + 10, cy + 46], fill=(0, 0, 0, 230), outline=AMB + (255,), width=3)
    d.text(((x0 + x1) / 2, cy), f"≈ {int(round(v / 10) * 10):,} {p.get('unidad', 'M')}".replace(',', '.'), font=F(B6B, 44), fill=AMB + (255,), anchor='mm')
    d.text(((x0 + x1) / 2, y0 - 40), p.get('etiqueta', 'ALTITUD'), font=F(B6B, 30), fill=CYAN + (255,), anchor='mm')
    return pegar(img, L, a)


# ------------------------------------------------------------------ caja negra (bucle abierto) y progreso de vuelo
def cajanegra(img, u, D, p):
    """Icono naranja de la grabadora con la pregunta abierta; se abre en p['abre'] (s desde el inicio)."""
    L, d = capa()
    k = ease_back(cl(u / 0.45)); abre = p.get('abre', 1e9)
    x = W - 470 + 60 * (1 - k); y = 66
    ab = cl((u - abre) / 0.5)
    alpha = fade(u, D, 0.01, 0.6)
    d.rounded_rectangle([x, y, x + 410, y + 112], 14, fill=ORANGE + (245,))
    d.rectangle([x + 16, y + 16, x + 96, y + 96], fill=(28, 18, 8, 255))
    if ab > 0:   # tapa que se levanta y destello cian: bucle cerrado
        d.rectangle([x + 16, y + 16 - 40 * ab, x + 96, y + 30 - 40 * ab], fill=ORANGE + (255,))
        d.ellipse([x + 40, y + 40, x + 72, y + 72], fill=CYAN + (int(255 * ab),))
    else:
        d.text((x + 56, y + 56), 'FDR', font=F(B6B, 24), fill=ORANGE + (255,), anchor='mm')
    l1, l2 = p.get('texto', ('¿QUIÉN TENÍA', 'RAZÓN?'))
    if ab > 0.5:
        l1, l2 = p.get('resuelto', ('CAJA', 'ABIERTA'))
    d.text((x + 118, y + 22), l1, font=F(BC, 38), fill=(22, 12, 4, 255))
    d.text((x + 118, y + 60), l2, font=F(BCX, 42), fill=(22, 12, 4, 255))
    return pegar(img, L, alpha)


def progreso(img, u, D, p):
    """Barra de progreso de vuelo: avión que avanza por puntos de ruta de cinco letras. p: caps, actual"""
    L, d = capa(); a = fade(u, D, 0.3, 0.5)
    caps = p['caps']; act = p['actual']; n = len(caps)
    y = H - 92; x0, x1 = 170, W - 170
    d.rectangle([x0 - 60, y - 46, x1 + 60, y + 66], fill=NAVY + (190,))
    d.line([(x0, y), (x1, y)], fill=GRID + (255,), width=4)
    pos = lambda i: x0 + (x1 - x0) * i / max(n - 1, 1)
    k = ease(cl(u / 1.2))
    xa = pos(max(act - 1, 0)) + (pos(act) - pos(max(act - 1, 0))) * k
    d.line([(x0, y), (xa, y)], fill=MAG + (255,), width=6)
    for i, c in enumerate(caps):
        col = CYAN if i <= act else (70, 100, 130)
        tri(d, pos(i), y, 13, col, fill=(NAVY + (255,)) if i > act else None)
        d.text((pos(i), y + 34), c, font=F(B6B if i == act else B6, 24), fill=col + (255,), anchor='mm')
    avion_icono(d, xa, y, 22, math.pi / 2)
    return pegar(img, L, a)


def capitulo(img, u, D, p):
    L, d = capa(); a = fade(u, D, 0.01, 0.4)
    d.rectangle([0, 0, W, H], fill=(6, 16, 28, int(150 * fade(u, D, 0.2, 0.4))))
    k = ease(cl(u / 0.4))
    # horizonte artificial que se nivela
    ang = (1 - k) * 0.25; cx, cy = W / 2, 640
    dx, dy = 520 * math.cos(ang), 520 * math.sin(ang)
    d.line([(cx - dx, cy + dy), (cx + dx, cy - dy)], fill=CYAN + (220,), width=3)
    d.text((W / 2, 420 - 20 * (1 - k)), p['titulo'], font=F(BCX, 150), fill=WHT + (255,), anchor='mm')
    d.text((W / 2, 545), p['sub'], font=F(B6B, 40), fill=CYAN + (int(255 * k),), anchor='mm')
    return pegar(img, L, a)


# ------------------------------------------------------------------ rótulos, cifras, citas, preguntas
def rotulo(img, u, D, p):
    """Líneas de texto centradas (Barlow). p: lineas=[str|(str,color)], y, size, stagger, fondo"""
    L, d = capa(); a = fade(u, D, 0.01, 0.3)
    if p.get('fondo', True):
        d.rectangle([0, 0, W, H], fill=(6, 16, 28, int(120 * fade(u, D, 0.15, 0.3))))
    y = p.get('y', 380); size = p.get('size', 120)
    for i, ln in enumerate(p['lineas']):
        s, col = (ln, WHT) if isinstance(ln, str) else ln
        ti = i * p.get('stagger', 0.3)
        k = ease(cl((u - ti) / 0.35))
        if k <= 0:
            continue
        ft = F(BCX, size)
        if tw(s, ft) > W - 200:
            ft = F(BCX, size * (W - 200) / tw(s, ft))
        txt(d, s, ft, W / 2, y + i * size * 1.05 + 30 * (1 - k), col, 255 * k, anchor='ma')
    return pegar(img, L, a)


def cifra(img, u, D, p):
    """Número grande que cuenta hasta n con etiqueta B612. p: n, prefijo, sufijo, pie, dur"""
    L, d = capa(); a = fade(u, D, 0.01, 0.3)
    d.rectangle([0, 0, W, H], fill=(6, 16, 28, int(130 * fade(u, D, 0.15, 0.3))))
    k = ease(cl(u / p.get('dur', 0.8)))
    n = p['n']; v = int(round(n * k))
    s = f"{p.get('prefijo', '')}{v:,}{p.get('sufijo', '')}".replace(',', '.')
    txt(d, s, F(BCX, p.get('size', 280)), W / 2, 300, p.get('color', WHT), anchor='ma')
    if p.get('pie'):
        d.text((W / 2, 640), p['pie'], font=F(B6B, 44), fill=CYAN + (255,), anchor='mm')
    return pegar(img, L, a)


def cita(img, u, D, p):
    L, d = capa(); a = fade(u, D, 0.01, 0.4)
    d.rectangle([0, 0, W, H], fill=(4, 10, 18, int(235 * fade(u, D, 0.3, 0.4))))
    k = ease(cl(u / 0.5))
    d.text((W / 2, 300), '“', font=F(BCX, 260), fill=CYAN + (int(200 * k),), anchor='mm')
    y = p.get('y', 450)
    for i, ln in enumerate(p['lineas']):
        ki = ease(cl((u - 0.3 - i * 0.45) / 0.5))
        if ki > 0:
            txt(d, ln, F(BCX, p.get('size', 110)), W / 2, y + i * p.get('size', 110) * 1.1, WHT, 255 * ki, anchor='ma')
    if p.get('autor'):
        d.text((W / 2, y + len(p['lineas']) * p.get('size', 110) * 1.1 + 40), p['autor'], font=F(B6, 34),
               fill=GRY + (int(255 * cl((u - 1.2) / 0.5)),), anchor='ma')
    return pegar(img, L, a)


def pregunta(img, u, D, p):
    L, d = capa(); a = fade(u, D, 0.01, 0.3)
    d.rectangle([0, 0, W, H], fill=(6, 16, 28, int(150 * fade(u, D, 0.15, 0.3))))
    k = ease_back(cl(u / 0.45))
    ft = F(BCX, 170 * (0.8 + 0.2 * k))
    txt(d, p['texto'], ft, W / 2, 400, WHT, 255 * cl(u / 0.3), anchor='ma')
    d.line([(W / 2 - 300 * k, 610), (W / 2 + 300 * k, 610)], fill=AMB + (255,), width=6)
    return pegar(img, L, a)


def etiqueta(img, u, D, p):
    """Etiqueta superior izquierda tipo NOTAM. p: texto, color"""
    L, d = capa(); k = ease(cl(u / 0.3)); s = p['texto']; ft = F(B6B, 30)
    w = tw(s, ft) + 70; x = 60 - 30 * (1 - k); y = 60
    d.rectangle([x, y, x + w, y + 58], fill=NAVY + (215,))
    d.rectangle([x, y, x + 10, y + 58], fill=(p.get('color') or AMB) + (255,))
    d.text((x + 34, y + 29), s, font=ft, fill=WHT + (255,), anchor='lm')
    return pegar(img, L, fade(u, D, 0.01, 0.3) * k)


def recreacion(img, u, D, p):
    L, d = capa(); s = p.get('texto', 'RECREACIÓN · IMAGEN GENERADA')
    d.text((60, H - 56), s, font=F(B6, 26), fill=CYAN + (200,), anchor='ls')
    return pegar(img, L, fade(u, D, 0.2, 0.2))


# ------------------------------------------------------------------ informes y fichas
def informe(img, u, D, p):
    """Ficha de informe. p: cabecera, filas=[str], conclusion, nota, x"""
    L, d = capa(); a = fade(u, D, 0.3, 0.4)
    d.rectangle([0, 0, W, H], fill=(6, 16, 28, int(170 * a)))
    k = ease(cl(u / 0.45))
    px, py, pw, ph = p.get('x', 360), 120 + 60 * (1 - k), p.get('w', 1200), 840
    d.rectangle([px, py, px + pw, py + ph], fill=(236, 238, 241, 255))
    d.rectangle([px, py, px + pw, py + 108], fill=(30, 50, 72, 255))
    d.text((px + 50, py + 54), p['cabecera'], font=F(B6B, 40), fill=WHT + (255,), anchor='lm')
    for i, fl in enumerate(p.get('filas', [])):
        ti = 0.3 + i * 0.22
        if u > ti:
            d.text((px + 60, py + 150 + i * 62), escribir(fl, u - ti, 50), font=F(B6, 36), fill=(40, 52, 64, 255))
    tc = p.get('t_conc', 0.4 + len(p.get('filas', [])) * 0.22 + 0.3)
    if p.get('conclusion') and u > tc:
        y = py + 170 + len(p.get('filas', [])) * 62 + 30
        d.text((px + 60, y), 'Conclusión:', font=F(B6, 34), fill=(90, 100, 110, 255))
        lineas = p['conclusion'] if isinstance(p['conclusion'], list) else [p['conclusion']]
        for j, ln in enumerate(lineas):
            d.text((px + 60, y + 60 + j * 80), ln, font=F(B6B, 64), fill=(18, 28, 38, 255))
        ks = ease(cl((u - tc - 0.4) / 0.6))
        wl = max(tw(ln, F(B6B, 64)) for ln in lineas)
        yl = y + 60 + len(lineas) * 80 + 6
        d.rectangle([px + 56, yl, px + 56 + wl * ks, yl + 10], fill=CYAN + (255,))
    if p.get('nota'):
        d.text((px + 60, py + ph - 60), p['nota'], font=F(B6, 26), fill=(110, 120, 130, 255))
    return pegar(img, L, a)


def dos_informes(img, u, D, p):
    """Dos fichas enfrentadas (intro). p: a=(cab, linea), b=(cab, linea)"""
    L, d = capa(); a = fade(u, D, 0.3, 0.4)
    d.rectangle([0, 0, W, H], fill=(6, 16, 28, int(170 * a)))
    for i, (cab, ln) in enumerate((p['a'], p['b'])):
        k = ease(cl((u - i * 0.5) / 0.45))
        if k <= 0:
            continue
        x = 170 + i * 840; y = 230 + 50 * (1 - k)
        d.rectangle([x, y, x + 740, y + 560], fill=(236, 238, 241, int(255 * k)))
        d.rectangle([x, y, x + 740, y + 96], fill=(30, 50, 72, int(255 * k)))
        d.text((x + 370, y + 48), cab, font=F(B6B, 38), fill=WHT + (int(255 * k),), anchor='mm')
        d.text((x + 370, y + 300), ln, font=F(BCX, 92), fill=((18, 28, 38) if i == 0 else (150, 20, 20)) + (int(255 * k),), anchor='mm')
    kv = ease_back(cl((u - 1.1) / 0.4))
    if kv > 0:
        d.ellipse([W / 2 - 60 * kv, 510 - 60 * kv, W / 2 + 60 * kv, 510 + 60 * kv], fill=AMB + (255,))
        d.text((W / 2, 510), 'VS', font=F(BCX, 64), fill=NAVY + (255,), anchor='mm')
    return pegar(img, L, a)


def ficha_avion(img, u, D, p):
    """Ficha técnica del avión con perfil esquemático. p: filas=[(etiqueta, valor)], titulo"""
    L, d = capa(); a = fade(u, D, 0.3, 0.4)
    d.rectangle([0, 0, W, H], fill=(6, 16, 28, int(205 * a)))
    k = ease(cl(u / 0.6))
    import vuelo_ja as _V
    spr = _V.avion_sprite(980) if p.get('sprite', 'dc10') == 'dc10' else _V.bimotor_sprite(980, *_V.LIBREAS[p['sprite']])
    if k < 1:
        spr = spr.copy(); spr.putalpha(spr.getchannel('A').point(lambda v: int(v * k)))
    L.alpha_composite(spr, (int(140 - 200 * (1 - k)), 300))
    d.line([(150, 720), (1130, 720)], fill=CYAN + (180,), width=2)
    d.text((140, 170), p.get('titulo', ''), font=F(BCX, 80), fill=WHT + (255,))
    for i, (et, va) in enumerate(p['filas']):
        ti = 0.4 + i * 0.3
        if u > ti:
            y = 260 + i * 120
            d.text((1260, y), et, font=F(B6, 28), fill=GRY + (255,))
            d.text((1260, y + 34), escribir(va, u - ti, 40), font=F(B6B, 50), fill=WHT + (255,))
    d.text((140, H - 90), 'PERFIL ESQUEMÁTICO', font=F(B6, 22), fill=GRY + (220,))
    return pegar(img, L, a)


# ------------------------------------------------------------------ esquemas animados de la explicación técnica
def dos_rutas(img, u, D, p):
    """Pantalla dividida: la ruta que conocen los pilotos y la que lleva el avión."""
    base = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(base, 'RGBA')
    for i, (tit, col, ruta, sub) in enumerate([('LO QUE SABEN LOS PILOTOS', CYAN, RUTA_REUNION, 'por el estrecho'),
                                               ('LO QUE LLEVA EL AVIÓN', MAG, RUTA_CARGADA, 'sobre el Erebus')]):
        ox = i * W / 2
        P = Proy(166.6, -77.45, 520, ox + W / 4, H / 2 + 60)
        for x in range(int(ox), int(ox + W / 2), 80):
            d.line([(x, 0), (x, H)], fill=GRID + (255,), width=1)
        for y in range(0, H, 80):
            d.line([(ox, y), (ox + W / 2, y)], fill=GRID + (255,), width=1)
        d.polygon([P(*q) for q in VICTORIA], fill=NAVY2 + (255,), outline=(110, 150, 190, 255))
        d.polygon([P(*q) for q in ROSS], fill=NAVY2 + (255,), outline=(110, 150, 190, 255))
        x, y = P(*EREBUS); d.polygon([(x, y - 18), (x + 16, y + 11), (x - 16, y + 11)], fill=RED + (255,))
        k = ease(cl((u - 0.3 - i * 0.6) / 1.4))
        seg = [P(*q) for q in ruta]
        Ls = [math.dist(a, b) for a, b in zip(seg, seg[1:])]; tot = sum(Ls) * k; acc = 0
        for (a, b), l in zip(zip(seg, seg[1:]), Ls):
            if acc >= tot:
                break
            f = min(1, (tot - acc) / l); d.line([a, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], fill=col + (255,), width=7); acc += l
        d.text((ox + W / 4, 70), tit, font=F(B6B, 36), fill=col + (255,), anchor='mm')
        d.text((ox + W / 4, 116), 'VUELO 901 · ' + sub, font=F(B6, 28), fill=WHT + (230,), anchor='mm')
    d.line([(W / 2, 0), (W / 2, H)], fill=WHT + (160,), width=3)
    d.text((W - 40, H - 40), 'ESQUEMA · NO A ESCALA', font=F(B6, 22), fill=GRY + (220,), anchor='rd')
    a = fade(u, D, 0.35, 0.35)
    return Image.blend(img, base, a) if a < 1 else base


def inercial(img, u, D, p):
    """Navegación inercial: giróscopos y acelerómetros suman cada movimiento → posición calculada sobre «raíles»."""
    L, d = capa(); a = fade(u, D, 0.3, 0.4)
    d.rectangle([0, 0, W, H], fill=NAVY + (int(235 * a),))
    cx, cy = 520, 520
    for i, r in enumerate((190, 140, 90)):          # giróscopo
        ang = u * (1.4 + i * 0.7) * (1 if i % 2 else -1)
        bw = abs(math.cos(ang)) * r
        d.ellipse([cx - bw, cy - r, cx + bw, cy + r], outline=CYAN + (230,), width=4)
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=AMB + (255,))
    d.text((cx, cy + 250), 'GIRÓSCOPOS + ACELERÓMETROS', font=F(B6B, 30), fill=WHT + (255,), anchor='mm')
    # posición que se va sumando
    x0, y0 = 1000, 820
    pts = [(x0 + i * 26, y0 - i * 20 - 30 * math.sin(i * 0.25)) for i in range(32)]
    n = int(cl(u / max(D * 0.7, 0.1)) * len(pts))
    for i, q in enumerate(pts[:n]):
        d.ellipse([q[0] - 5, q[1] - 5, q[0] + 5, q[1] + 5], fill=MAG + (255,))
    if n > 1:
        d.line(pts[:n], fill=MAG + (200,), width=3)
        q = pts[n - 1]; avion_icono(d, q[0], q[1], 34, math.atan2(pts[min(n, len(pts) - 1)][1] - q[1] + 1e-3, 26) + math.pi / 2)
    d.text((1400, 230), 'POSICIÓN CALCULADA', font=F(B6B, 34), fill=MAG + (255,), anchor='mm')
    d.text((1400, 280), 'sin mirar al suelo', font=F(B6, 30), fill=GRY + (255,), anchor='mm')
    return pegar(img, L, a)


def whiteout(img, u, D, p):
    """Dos paneles: sol directo (sombras, relieve) frente a cielo cubierto (luz difusa, la ladera desaparece)."""
    base = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(base, 'RGBA')
    for i in range(2):
        ox = 80 + i * 900; oy = 170; pw, ph = 860, 700
        k = cl((u - 0.2 - i * 1.6) / 2.0)
        if i == 0:
            d.rectangle([ox, oy, ox + pw, oy + ph * 0.55], fill=(120, 170, 220, 255))
            d.ellipse([ox + 640, oy + 50, ox + 740, oy + 150], fill=(255, 236, 170, 255))
            for j in range(6):
                d.line([(ox + 690, oy + 100), (ox + 300 + j * 50, oy + 380)], fill=(255, 236, 170, 120), width=2)
        else:
            d.rectangle([ox, oy, ox + pw, oy + ph * 0.55], fill=(205, 210, 216, 255))
            for j in range(9):
                xx = ox + 60 + j * 95; d.line([(xx, oy + 20), (xx + 30 * math.sin(j), oy + 360)], fill=(255, 255, 255, 60), width=2)
        d.rectangle([ox, oy + ph * 0.55, ox + pw, oy + ph], fill=(232, 236, 240, 255))
        # montaña: en el panel 2 el sombreado se va borrando con k
        cima = (ox + 430, oy + 160); izq = (ox + 60, oy + ph * 0.72); der = (ox + 820, oy + ph * 0.72)
        sombra = (110, 125, 145) if i == 0 else tuple(int(110 + (230 - 110) * ease(k)) for _ in range(3))
        d.polygon([cima, izq, (ox + 430, oy + ph * 0.72)], fill=(244, 246, 248, 255))
        d.polygon([cima, (ox + 430, oy + ph * 0.72), der], fill=sombra + (255,))
        if i == 1:
            borde = int(255 * (1 - ease(k)))
            d.line([izq, cima, der], fill=(150, 160, 175, borde), width=3)
            d.rectangle([ox, oy, ox + pw, oy + ph], fill=(236, 239, 242, int(150 * ease(k))))
        d.rectangle([ox, oy, ox + pw, oy + ph], outline=CYAN + (255,), width=3)
        d.text((ox + pw / 2, oy - 50), ('SOL DIRECTO · HAY SOMBRAS' if i == 0 else 'CIELO CUBIERTO · LUZ DIFUSA'), font=F(B6B, 34),
               fill=(WHT if i == 0 else AMB) + (255,), anchor='mm')
    d.text((W / 2, H - 80), 'Sin sombras, el ojo no distingue la pendiente', font=F(BC, 48), fill=WHT + (255,), anchor='mm')
    a = fade(u, D, 0.35, 0.35)
    return Image.blend(img, base, a) if a < 1 else base


def pov_whiteout(img, u, D, p):
    """Lo que se ve desde la cabina: la silueta del Erebus se borra hasta parecer un horizonte lejano."""
    base = Image.new('RGB', (W, H), (226, 230, 235)); d = ImageDraw.Draw(base, 'RGBA')
    k = ease(cl(u / max(D * 0.8, 0.1)))
    # techo de nubes
    for j in range(40):
        y = j * 12; d.line([(0, y), (W, y)], fill=(200, 205, 212, int(80 * (1 - j / 40))), width=12)
    gris = int(150 + 76 * k)
    d.polygon([(0, 760), (520, 330), (960, 250), (1400, 330), (W, 700), (W, H), (0, H)], fill=(gris, gris + 3, gris + 8, 255))
    d.line([(0, 560), (W, 560)], fill=(175, 182, 190, int(200 * k)), width=2)
    # marco de parabrisas de cabina (genérico)
    d.polygon([(0, 0), (W, 0), (W, 160), (1500, 120), (420, 120), (0, 160)], fill=(18, 22, 28, 255))
    d.polygon([(0, H), (W, H), (W, 900), (1500, 960), (420, 960), (0, 900)], fill=(18, 22, 28, 255))
    d.line([(960, 120), (960, 960)], fill=(18, 22, 28, 255), width=26)
    lab = 'LO QUE ESPERABAN: HIELO PLANO' if k > 0.6 else 'LADERA DEL EREBUS'
    d.text((W / 2, 1010), lab, font=F(B6B, 34), fill=(AMB if k > 0.6 else WHT) + (255,), anchor='mm')
    a = fade(u, D, 0.35, 0.35)
    out = Image.blend(img, base, a) if a < 1 else base
    return recreacion(out, u, D, {'texto': 'ESQUEMA · RECREACIÓN'})


def radioalt(img, u, D, p):
    """La alarma de la época mira hacia abajo: el haz no ve la ladera hasta que el suelo sube debajo."""
    base = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(base, 'RGBA')
    k = cl(u / max(D * 0.85, 0.1))
    xs = np.linspace(0, W, 200)
    xl = 1150    # pie de la ladera
    suelo = [(x, 860 if x < xl else 860 - (x - xl) * 0.95) for x in xs]
    d.polygon(suelo + [(W, H), (0, H)], fill=(205, 215, 228, 255))
    ax = 200 + 1100 * k; ay = 520
    alerta = ax > xl - 260
    d.polygon([(ax - 18, ay + 24), (ax + 18, ay + 24), (ax + 140, 860 if ax < xl else 860 - (ax - xl) * 0.95), (ax - 140, 860 if ax < xl else 860 - (ax - xl) * 0.95)],
              fill=((RED if alerta else CYAN) + (70,)))
    dc10_perfil(d, ax, ay, 170, WHT, 255)
    d.text((W / 2, 120), 'LA ALARMA DE 1979 MIRABA HACIA ABAJO', font=F(B6B, 42), fill=WHT + (255,), anchor='mm')
    if alerta:
        parp = 255 if int(u * 5) % 2 == 0 else 120
        d.rectangle([W - 620, 200, W - 120, 300], fill=(0, 0, 0, 220), outline=RED + (255,), width=4)
        d.text((W - 370, 250), 'ALERTA DE TERRENO', font=F(B6B, 44), fill=RED + (parp,), anchor='mm')
    d.text((W - 40, H - 40), 'ESQUEMA · NO A ESCALA', font=F(B6, 22), fill=GRY + (220,), anchor='rd')
    a = fade(u, D, 0.35, 0.35)
    return Image.blend(img, base, a) if a < 1 else base


def espiral(img, u, D, p):
    """Descenso en espiral por un claro entre las nubes (vista lateral esquemática)."""
    base = Image.new('RGB', (W, H), (70, 96, 124)); d = ImageDraw.Draw(base, 'RGBA')
    d.rectangle([0, 0, W, 380], fill=(150, 170, 192, 255))
    for j in range(14):
        x = j * 150
        if 780 < x < 1140:
            continue
        d.ellipse([x - 90, 300, x + 160, 470], fill=(214, 220, 228, 255))
    d.rectangle([0, 900, W, H], fill=(232, 236, 240, 255))
    k = ease(cl(u / max(D * 0.85, 0.1)))
    pts = []
    for i in range(int(k * 300) + 1):
        q = i / 300; ang = q * 4 * math.pi
        pts.append((960 + 240 * math.cos(ang), 140 + 650 * q + 30 * math.sin(ang)))
    if len(pts) > 1:
        d.line(pts, fill=AMB + (230,), width=5)
        x, y = pts[-1]; d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=WHT + (255,))
    d.text((1400, 200), 'TECHO DE NUBES', font=F(B6B, 34), fill=NAVY + (255,))
    d.text((1400, 820), 'POR DEBAJO: BUENA VISIBILIDAD', font=F(B6B, 34), fill=WHT + (255,))
    d.text((W - 40, H - 40), 'ESQUEMA · NO A ESCALA', font=F(B6, 22), fill=NAVY + (220,), anchor='rd')
    a = fade(u, D, 0.35, 0.35)
    return Image.blend(img, base, a) if a < 1 else base


def reloj(img, u, D, p):
    """Madrugada → despegue: ordenador de tierra → datos cargados → cabina."""
    L, d = capa(); a = fade(u, D, 0.3, 0.4)
    d.rectangle([0, 0, W, H], fill=NAVY + (int(225 * a),))
    pasos = p.get('pasos', [('MADRUGADA', 'ordenador de tierra'), ('ANTES DE SALIR', 'datos cargados en el avión'), ('DESPEGUE', 'nadie avisa a la cabina')])
    for i, (t1, t2) in enumerate(pasos):
        k = ease_back(cl((u - 0.3 - i * 0.9) / 0.4))
        if k <= 0:
            continue
        x = 330 + i * 630; y = 470
        d.ellipse([x - 120 * k, y - 120 * k, x + 120 * k, y + 120 * k], outline=(CYAN if i < 2 else RED) + (255,), width=6)
        d.text((x, y), str(i + 1), font=F(BCX, 120), fill=WHT + (255,), anchor='mm')
        d.text((x, y + 190), t1, font=F(B6B, 36), fill=WHT + (255,), anchor='mm')
        d.text((x, y + 240), t2, font=F(B6, 30), fill=GRY + (255,), anchor='mm')
        if i:
            d.line([(x - 630 + 140, y), (x - 140, y)], fill=MAG + (int(255 * k),), width=5)
    return pegar(img, L, a)


def balanza(img, u, D, p):
    """Balanza: un platillo cae (anulado), el otro se mantiene. p: izq, der, cae ('izq')"""
    L, d = capa(); a = fade(u, D, 0.3, 0.4)
    d.rectangle([0, 0, W, H], fill=NAVY + (int(220 * a),))
    k = ease(cl((u - 0.8) / 0.8)); ang = 0.18 * k * (1 if p.get('cae', 'izq') == 'izq' else -1)
    cx, cy = W / 2, 330
    d.polygon([(cx - 30, 880), (cx + 30, 880), (cx + 8, cy), (cx - 8, cy)], fill=ICE + (255,))
    dx, dy = 520 * math.cos(ang), 520 * math.sin(ang)
    A = (cx - dx, cy + dy); B = (cx + dx, cy - dy)
    d.line([A, B], fill=ICE + (255,), width=10)
    for q, lab, tach in ((A, p['izq'], p.get('cae', 'izq') == 'izq'), (B, p['der'], p.get('cae', 'izq') != 'izq')):
        d.line([q, (q[0], q[1] + 180)], fill=ICE + (200,), width=3)
        d.rectangle([q[0] - 230, q[1] + 180, q[0] + 230, q[1] + 300], fill=(NAVY2 + (255,)), outline=CYAN + (255,), width=3)
        lineas = lab.split('\n')
        for j, ln in enumerate(lineas):
            d.text((q[0], q[1] + 215 + j * 44), ln, font=F(B6B, 34), fill=WHT + (255,), anchor='mm')
        if tach and k > 0.5:
            kk = cl((k - 0.5) * 2)
            d.line([(q[0] - 220, q[1] + 290), (q[0] - 220 + 440 * kk, q[1] + 190)], fill=RED + (255,), width=8)
    if p.get('titulo'):
        d.text((W / 2, 120), p['titulo'], font=F(B6B, 40), fill=CYAN + (255,), anchor='mm')
    return pegar(img, L, a)


def suscribir(img, u, D, p):
    L, d = capa(); a = fade(u, D, 0.01, 0.4)
    k = ease_back(cl(u / 0.4)); hecho = u > 1.5
    x, y = W / 2 - 260, H - 270 + 60 * (1 - k)
    d.rounded_rectangle([x, y, x + 520, y + 110], 55, fill=((NAVY2 if hecho else CYAN) + (245,)), outline=CYAN + (255,), width=3)
    avion_icono(d, x + 70, y + 55, 30, math.pi / 2 if not hecho else math.pi / 4, NAVY if not hecho else CYAN)
    d.text((x + 290, y + 55), 'SUSCRITO' if hecho else 'SUSCRIBIRSE', font=F(BCX, 56), fill=(CYAN if hecho else NAVY) + (255,), anchor='mm')
    return pegar(img, L, a)


def pantalla_final(img, u, D, p):
    """«PRÓXIMO VUELO»: tarjeta de embarque con el hueco del vídeo a la izquierda y suscripción a la derecha."""
    L, d = capa(); k = ease(cl(u / 0.8)); a = int(255 * k)
    d.rectangle([0, 0, W, H], fill=NAVY + (int(200 * k),))
    d.rounded_rectangle([140, 300, 140 + 960, 300 + 540], 16, fill=(236, 238, 241, int(40 * k)), outline=WHT + (int(a * 0.8),), width=4)
    d.text((140, 220), 'PRÓXIMO VUELO', font=F(BCX, 80), fill=WHT + (a,))
    d.text((140 + 960, 255), p.get('destino', 'JAL 123 · 1985'), font=F(B6B, 36), fill=CYAN + (a,), anchor='rm')
    for i in range(0, 960, 28):      # troquel de tarjeta de embarque
        d.line([(140 + i, 870), (140 + i + 14, 870)], fill=WHT + (int(a * 0.6),), width=3)
    d.ellipse([1330, 360, 1330 + 400, 360 + 400], outline=WHT + (int(a * 0.8),), width=4)
    d.text((1530, 820), 'SUSCRÍBETE', font=F(BCX, 56), fill=WHT + (a,), anchor='mm')
    return pegar(img, L)


# ------------------------------------------------------------------ transiciones propias
_NUBE = None


def _mascara_nube():
    global _NUBE
    if _NUBE is None:
        r = np.random.default_rng(7)
        m = np.zeros((H // 8, W // 8), np.float32)
        for esc, peso in ((4, 0.5), (8, 0.3), (16, 0.2)):
            n = r.random((H // 8 // esc + 2, W // 8 // esc + 2)).astype(np.float32)
            im = Image.fromarray((n * 255).astype(np.uint8)).resize((W // 8, H // 8), Image.BICUBIC)
            m += np.asarray(im).astype(np.float32) / 255 * peso
        m = (m - m.min()) / (m.max() - m.min())
        _NUBE = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    return _NUBE


def tr_nubes(a, b, k):
    """Paso a través de nubes: la imagen nueva aparece por los huecos de una capa de nubes que se disuelve."""
    m = _mascara_nube()
    um = ease(k) * 1.4 - 0.2
    alpha = np.clip((um - m) / 0.18 + 0.5, 0, 1)[..., None]
    A = np.asarray(a).astype(np.float32); B = np.asarray(b).astype(np.float32)
    blanco = np.clip(1 - np.abs(alpha - 0.5) * 2, 0, 1) * 0.55
    out = A * (1 - alpha) + B * alpha
    out = out * (1 - blanco) + 245 * blanco
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def tr_horizonte(a, b, k):
    """Giro de horizonte: la imagen saliente se inclina como al alabear y se funde con la nueva."""
    ang = 8 * ease(k)
    a2 = a.rotate(ang, resample=Image.BILINEAR, expand=False).resize((int(W * 1.12), int(H * 1.12)), Image.BILINEAR).crop(
        (int(W * 0.06), int(H * 0.06), int(W * 0.06) + W, int(H * 0.06) + H))
    b2 = b.rotate(-8 * (1 - ease(k)), resample=Image.BILINEAR).resize((int(W * 1.12), int(H * 1.12)), Image.BILINEAR).crop(
        (int(W * 0.06), int(H * 0.06), int(W * 0.06) + W, int(H * 0.06) + H))
    return Image.blend(a2, b2, ease(k))


def tr_blanco(a, b, k):
    """Fundido por blanco (whiteout)."""
    w = Image.new('RGB', (W, H), (240, 243, 246))
    return Image.blend(a, w, ease(k * 2)) if k < 0.5 else Image.blend(w, b, ease((k - 0.5) * 2))


TR_DUR = {'nubes': 0.5, 'horizonte': 0.35, 'blanco': 0.6, 'mezcla': 0.3, 'corte': 0.0}
TR_FUNCS = {'nubes': tr_nubes, 'horizonte': tr_horizonte, 'blanco': tr_blanco}


# ------------------------------------------------------------------ motor con identidad propia
class MotorJA(M.Motor):
    LLENAS = set()      # escenas a pantalla completa (las registra vuelo_ja): el fondo que tapan no gasta material

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        pool = k.get('pool')
        if pool and self.LLENAS:
            llenas = [e for e in self.ev if e['tipo'] in self.LLENAS]
            tapado = lambda p: any(e['t0'] <= p['t0'] + 0.05 and p['t1'] - 0.05 <= e['t1'] for e in llenas)
            temas = {}
            for p in self.planos:
                if p.get('tema') is None and p.get('img') and not any(p['img'] == x['id'] for x in pool):
                    continue          # imagen fija de la escena
                if p.get('tema') is not None or any(p.get('img') == x['id'] for x in pool):
                    temas[id(p)] = p.get('tema') or [t for x in pool if x['id'] == p['img'] for t in x['temas']][:2]
            for p in self.planos:
                if id(p) in temas:
                    p['tema'] = temas[id(p)]; p['img'] = None
                    if tapado(p):
                        p['tema'] = None; p['tapado'] = True
            self.avisos = []
            self.usos = M.asignar(self.planos, pool, hueco=k.get('hueco', 90.0), max_usos=k.get('max_usos', 3), avisos=self.avisos,
                                  afines=k.get('afines'), comodin=k.get('comodin', ()))

    def _tr(self, i, j, img, e):
        if j > 0:
            return ['corte', 'mezcla', 'corte', 'corte'][(i + j) % 4]
        if e.get('tr'):
            return e['tr']
        return ['nubes', 'corte', 'horizonte', 'mezcla', 'corte'][i % 5]

    def _plano_img(self, p, t):
        if p['img'] is None:
            return Image.new('RGB', (W, H), NAVY)
        if self.B.es_clip(p['img']):
            src = self.B.frame(p['img'], t - p['t0'] + p['seed'] * 0.37 % max(self.B.duracion_clip(p['img']) - (p['t1'] - p['t0']), 0.01))
            im = M.ken_burns(src, t - p['t0'], p['t1'] - p['t0'], 'in' if p['seed'] % 2 else 'out', (0.5, 0.5), p['seed'])
        else:
            im = M.ken_burns(self.B.get(p['img']), t - p['t0'], p['t1'] - p['t0'], p['mov'], p['foco'], p['seed'])
        if p['oscuro']:
            im = M.oscurecer(im, p['oscuro'])
        return im

    def fondo(self, t):
        idx = len(self.planos) - 1
        for i, p in enumerate(self.planos):
            if p['t0'] <= t < p['t1']:
                idx = i; break
        p = self.planos[idx]; im = self._plano_img(p, t)
        tipo = p.get('tr', 'mezcla'); TR = TR_DUR.get(tipo, 0.3)
        if idx > 0 and TR and t - p['t0'] < TR:
            prev = self._plano_img(self.planos[idx - 1], t); k = (t - p['t0']) / TR
            im = TR_FUNCS.get(tipo, lambda a, b, k: Image.blend(a, b, ease(k)))(prev, im, k)
        return im

    def frame(self, t):
        img = self.fondo(t)
        for ev in self.ev:
            if ev['t0'] <= t < ev['t1'] and ev['tipo'] not in ('cajanegra', 'progreso'):
                img = M.ANIM[ev['tipo']](img, t - ev['t0'], ev['t1'] - ev['t0'], ev.get('p', {}))
        # golpe de turbulencia: sacudida corta, sin destello (el destello blanco es de CM)
        sx = sy = 0
        for g in self.golpes:
            dt = t - g
            if 0 <= dt < 0.35:
                amp = 9 * (1 - dt / 0.35); sx = int(math.sin(dt * 70) * amp); sy = int(math.cos(dt * 55) * amp * 0.6)
        if sx or sy:
            z = 1.02; cw, ch = W / z, H / z
            x0 = min(max((W - cw) / 2 + sx, 0), W - cw); y0 = min(max((H - ch) / 2 + sy, 0), H - ch)
            img = img.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
        central = any(e['t0'] - 0.2 <= t < e['t1'] + 0.2 for e in self.ev if e['tipo'] in M.CENTRALES)
        for ev in self.ev:
            if ev['tipo'] in ('cajanegra', 'progreso') and ev['t0'] <= t < ev['t1']:
                if ev['tipo'] == 'cajanegra' and central and not (0 <= t - ev['t0'] - ev['p'].get('abre', 1e9) < 3.0):
                    continue
                img = M.ANIM[ev['tipo']](img, t - ev['t0'], ev['t1'] - ev['t0'], ev.get('p', {}))
        a = np.asarray(img).astype(np.float32)
        a = a * self.vig + self.grano[int(t * 4) % 6] * 0.6
        if t < 0.4:
            a = a * (t / 0.4)
        return np.clip(a, 0, 255).astype(np.uint8)


# registro de animaciones propias (prefijo ja_) en el motor común; la recreación se sustituye por la versión JA
_ANIM_JA = dict(ja_carta=carta, ja_telemetria=telemetria, ja_altimetro=altimetro, cajanegra=cajanegra, progreso=progreso,
                ja_capitulo=capitulo, ja_rotulo=rotulo, ja_cifra=cifra, ja_cita=cita, ja_pregunta=pregunta, ja_etiqueta=etiqueta,
                ja_informe=informe, ja_dos_informes=dos_informes, ja_ficha_avion=ficha_avion, ja_dos_rutas=dos_rutas,
                ja_inercial=inercial, ja_whiteout=whiteout, ja_pov=pov_whiteout, ja_radioalt=radioalt, ja_espiral=espiral,
                ja_reloj=reloj, ja_balanza=balanza, ja_suscribir=suscribir, ja_final=pantalla_final)
M.ANIM.update(_ANIM_JA)
M.ANIM['recreacion'] = recreacion
M.CENTRALES |= {k for k in _ANIM_JA if k not in ('cajanegra', 'progreso', 'ja_etiqueta', 'ja_telemetria', 'ja_altimetro')}
