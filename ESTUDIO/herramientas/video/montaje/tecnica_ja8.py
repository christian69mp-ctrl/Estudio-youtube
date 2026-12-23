"""Jager Aviación · MOTOR 2 (23/12/2026, encargo de Muse: «montajes MEJORES hechos con código, a 0 créditos»).

Cuatro piezas nuevas, dibujadas con Skia (vectores con antialiasing, brillos y desenfoques reales) y OpenCV (2.5D):
  ja8_mapa       mapa real (Natural Earth 10m, dominio público) con cámara que vuela, ruta que se dibuja, avión que se
                 mueve con su rumbo y estela, pines con pulso y contadores (altitud, hora o lo que se pida) en un HUD.
  ja8_esquema    plano del avión (A320 visto desde arriba) que se dibuja solo, sistemas hidráulicos con flujo y la pieza
                 que falla iluminada con una llamada; la cámara entra hasta la pieza.
  ja8_cronologia línea de tiempo del informe: los hitos aparecen al ritmo de la voz y las cifras suben contando.
  ja8_parallax   2.5D sobre una foto libre: mapa de profundidad (túnel, suelo o máscara del objeto) y cámara que entra
                 con paralaje real (cada píxel se desplaza según su profundidad), más ondas de sonido opcionales.
Todas se registran como escenas a pantalla completa del motor de Jager (admiten encima ja_rotulo, vj_palabra,
ja_pregunta y ja_cifra) y terminan con grano y viñeta propios.

Firma común: f(img, u, D, p) con u = segundos desde el inicio del evento y D = duración.
"""
import math, os, functools
import numpy as np
import skia, cv2
from PIL import Image
import estilo_ja as J
import vuelo_ja as V
from estilo_ja import W, H, B6, B6B, BC, BCX, BCS, cl, ease, ease_back

_eb0 = ease_back
ease_back = lambda x: max(0.0, _eb0(x))
DATOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'datos', 'natural_earth_10m.npz')

# paleta (la de estilo_ja, en 0-255)
NAVY = (5, 12, 22); TIERRA = (40, 66, 90); CYAN = J.CYAN; AMB = J.AMB; WHT = J.WHT; GRY = J.GRY; RED = J.RED
VERDE = (60, 220, 120); AZUL = (70, 140, 255); AMAR = (255, 214, 40)


# ====================================================================== utilidades Skia
def C(rgb, a=255):
    return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(max(0, min(255, a))))


@functools.lru_cache(None)
def _tf(path):
    return skia.Typeface.MakeFromFile(path)


def fuente(path, size):
    f = skia.Font(_tf(path), size); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True)
    return f


def pintura(col, a=255, stroke=None, blur=None, cap=skia.Paint.kRound_Cap, efecto=None, shader=None):
    p = skia.Paint(AntiAlias=True, Color=C(col, a))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if efecto is not None:
        p.setPathEffect(efecto)
    if shader is not None:
        p.setShader(shader)
    return p


def texto(c, s, x, y, path, size, col, a=255, alinear='c', brillo=0, sombra=True, espaciado=0.0):
    f = fuente(path, size)
    if espaciado:
        s = s  # (Skia no tiene tracking directo; se deja el parámetro por compatibilidad)
    w = f.measureText(s)
    x0 = x - w / 2 if alinear == 'c' else (x - w if alinear == 'r' else x)
    if sombra:
        c.drawString(s, x0 + 3, y + 4, f, pintura((0, 0, 0), int(a * 0.7), blur=6))
    if brillo:
        c.drawString(s, x0, y, f, pintura(col, int(a * 0.8), blur=brillo))
    c.drawString(s, x0, y, f, pintura(col, a))
    return w


def ancho(s, path, size):
    return fuente(path, size).measureText(s)


def trazo_brillo(c, path, col, w, a=255, halo=14):
    """Línea con halo (dos pasadas: desenfocada ancha + nítida)."""
    c.drawPath(path, pintura(col, int(a * 0.55), stroke=w * 3.2, blur=halo))
    c.drawPath(path, pintura(col, a, stroke=w))


def poli(pts, cerrar=False):
    pa = skia.Path()
    if len(pts) < 2:
        return pa
    pa.moveTo(*pts[0])
    for q in pts[1:]:
        pa.lineTo(*q)
    if cerrar:
        pa.close()
    return pa


def recortar(path, k0, k1):
    """Devuelve la porción [k0, k1] (0-1) del trazo (para dibujar líneas que avanzan)."""
    k0, k1 = cl(k0), cl(k1)
    if k1 <= k0:
        return skia.Path()
    pm = skia.PathMeasure(path, False); out = skia.Path(); total = 0.0; tramos = []
    while True:
        tramos.append(pm.getLength())
        if not pm.nextContour():
            break
    total = sum(tramos) or 1.0
    pm = skia.PathMeasure(path, False); acum = 0.0
    a, b = k0 * total, k1 * total
    for L in tramos:
        s0, s1 = max(a - acum, 0), min(b - acum, L)
        if s1 > s0:
            pm.getSegment(s0, s1, out, True)
        acum += L
        if not pm.nextContour():
            break
    return out


def punto_en(path, k):
    pm = skia.PathMeasure(path, False); L = pm.getLength()
    r = pm.getPosTan(max(0.0, min(L, k * L)))
    if not r:
        return (0, 0), (1, 0)
    pos, tan = r
    return (pos.x(), pos.y()), (tan.x(), tan.y())


def superficie():
    return skia.Surface(W, H)


_GRANO = None


def acabado(surf, u, grano=0.018, vineta=0.55):
    """Superficie Skia -> PIL RGB con viñeta y grano animado (película)."""
    global _GRANO
    arr = surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3].astype(np.float32)
    if _GRANO is None:
        rng = np.random.default_rng(7)
        _GRANO = [rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        acabado.vig = np.clip(1 - 0.5 * np.maximum(r - 0.55, 0) ** 1.6, 0.25, 1)[..., None]
    if vineta:
        arr *= (1 - vineta + vineta * acabado.vig)
    if grano:
        g = cv2.resize(_GRANO[int(u * 24) % 6], (W, H), interpolation=cv2.INTER_LINEAR)
        arr += g[..., None] * 255 * grano
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGB')


def fundido(img, im, u, D, a=0.0, b=0.0):
    """Por defecto, corte limpio: un fundido contra el plano de archivo de debajo ensucia la imagen."""
    if not a and not b:
        return im
    k = J.fade(u, D, a, b)
    return Image.blend(img.convert('RGB'), im, k) if k < 1 else im


def numero(v, dec=0):
    s = f'{v:,.{dec}f}'
    return s.replace(',', 'X').replace('.', ',').replace('X', '.')


def panel(c, x0, y0, x1, y1, a=170, borde=CYAN, r=18):
    rr = skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r)
    c.drawRRect(rr, pintura((0, 0, 0), 120, blur=18))
    c.drawRRect(rr, pintura((10, 20, 32), a))
    c.drawRRect(rr, pintura(borde, 110, stroke=2))


def pie(c, s):
    texto(c, s, W - 40, H - 36, B6, 21, GRY, 220, alinear='r', sombra=False)


def kf(keys, k):
    """Interpola una lista de fotogramas clave [(t, valor...), ...] con t en 0-1 (suavizado)."""
    if k <= keys[0][0]:
        return keys[0][1:]
    for a, b in zip(keys, keys[1:]):
        if k <= b[0]:
            q = (k - a[0]) / max(b[0] - a[0], 1e-6); q = q * q * (3 - 2 * q)
            return tuple(x + (y - x) * q for x, y in zip(a[1:], b[1:]))
    return keys[-1][1:]


# ====================================================================== 1 · MAPA REAL
@functools.lru_cache(None)
def _geo():
    z = np.load(DATOS)
    out = {}
    for n in ('land', 'islas', 'lagos', 'estados', 'fronteras'):
        pts, idx = z[n + '_pts'], z[n + '_idx']
        rings = [pts[idx[i]:idx[i + 1]] for i in range(len(idx) - 1)]
        bb = np.array([[r[:, 0].min(), r[:, 1].min(), r[:, 0].max(), r[:, 1].max()] for r in rings], np.float32)
        out[n] = (rings, bb)
    return out


def _proy(cam):
    lon0, lat0, ancho_deg = cam
    s = W / ancho_deg; cs = math.cos(math.radians(lat0))
    def f(lon, lat):
        return (W / 2 + (np.asarray(lon) - lon0) * cs * s, H / 2 - (np.asarray(lat) - lat0) * s)
    vis = (lon0 - ancho_deg / cs * 0.62, lat0 - ancho_deg * 0.62 * H / W - 1, lon0 + ancho_deg / cs * 0.62, lat0 + ancho_deg * 0.62 * H / W + 1)
    return f, vis


def _capa_geo(nombre, f, vis, cerrar=True, paso=1.2):
    rings, bb = _geo()[nombre]
    sel = np.where((bb[:, 2] >= vis[0]) & (bb[:, 0] <= vis[2]) & (bb[:, 3] >= vis[1]) & (bb[:, 1] <= vis[3]))[0]
    pa = skia.Path(); pa.setFillType(skia.PathFillType.kEvenOdd)
    for i in sel:
        r = rings[i]
        x, y = f(r[:, 0], r[:, 1])
        if (x.max() - x.min()) < 1.5 and (y.max() - y.min()) < 1.5:
            continue
        # quita puntos a menos de 'paso' px del anterior (velocidad sin perder detalle)
        d = np.hypot(np.diff(x), np.diff(y)); keep = np.concatenate([[True], np.cumsum(d) // paso != np.concatenate([[-1], (np.cumsum(d) // paso)[:-1]])])
        x, y = x[keep], y[keep]
        if len(x) < 2:
            continue
        pts = [skia.Point(float(a), float(b)) for a, b in zip(x, y)]
        pa.addPoly(pts, cerrar)
    return pa


def gran_circulo(a, b, n=120):
    (lo1, la1), (lo2, la2) = [(math.radians(x), math.radians(y)) for x, y in (a, b)]
    v1 = np.array([math.cos(la1) * math.cos(lo1), math.cos(la1) * math.sin(lo1), math.sin(la1)])
    v2 = np.array([math.cos(la2) * math.cos(lo2), math.cos(la2) * math.sin(lo2), math.sin(la2)])
    om = math.acos(max(-1, min(1, float(v1 @ v2)))); out = []
    for t in np.linspace(0, 1, n):
        v = (math.sin((1 - t) * om) * v1 + math.sin(t * om) * v2) / math.sin(om)
        out.append((math.degrees(math.atan2(v[1], v[0])), math.degrees(math.asin(v[2]))))
    return out


def _icono_avion(c, x, y, ang, esc, col=WHT, brillo=True):
    """Silueta de reactor vista desde arriba (morro hacia +x antes de rotar)."""
    pa = poli([(26, 0), (22, -2.2), (6, -2.6), (2, -18), (-3, -18), (-2, -2.6), (-15, -2.2), (-18, -8), (-21, -8), (-20, -1.6), (-23, -1.2),
               (-23, 1.2), (-20, 1.6), (-21, 8), (-18, 8), (-15, 2.2), (-2, 2.6), (-3, 18), (2, 18), (6, 2.6), (22, 2.2)], True)
    c.save(); c.translate(x, y); c.rotate(math.degrees(ang)); c.scale(esc, esc)
    if brillo:
        c.drawPath(pa, pintura(CYAN, 150, blur=10))
    c.drawPath(pa, pintura((0, 0, 0), 120, blur=4))
    c.drawPath(pa, pintura(col))
    c.restore()


def mapa(img, u, D, p):
    """p: cam=[(t, lon, lat, ancho_grados), ...] · ruta=[(lon, lat), ...] o (origen, destino) · avion=[(t, k_ruta), ...]
    puntos=[dict(lonlat, codigo, nombre)] · hud=dict(alt=(a0, a1), alt_t=(t0, t1), etiqueta, hora=('HH:MM', minutos), datos)
    titulo, pie, estados (líneas de provincias/estados), ruta_prevista (texto)."""
    k = cl(u / max(D, 0.1))
    cam = kf(p['cam'], k)
    f, vis = _proy(cam)
    s = superficie(); c = s.getCanvas()
    # mar: degradado radial y retícula de meridianos/paralelos
    c.drawPaint(pintura(NAVY, shader=skia.GradientShader.MakeRadial((W * 0.5, H * 0.45), W * 0.8, [C((10, 22, 38)), C((3, 7, 14))])))
    paso = 10 if cam[2] > 40 else (5 if cam[2] > 12 else (1 if cam[2] > 2.5 else 0.25))
    gp = pintura(CYAN, 26, stroke=1.2)
    for lo in np.arange(math.floor(vis[0] / paso) * paso, vis[2] + paso, paso):
        x, _ = f(lo, 0); c.drawLine(float(x), 0, float(x), H, gp)
    for la in np.arange(math.floor(vis[1] / paso) * paso, vis[3] + paso, paso):
        _, y = f(0, la); c.drawLine(0, float(y), W, float(y), gp)
    # tierra: relleno con degradado, costa con halo
    tierra = _capa_geo('land', f, vis); tierra.addPath(_capa_geo('islas', f, vis))
    c.drawPath(tierra, pintura(CYAN, 70, stroke=10, blur=14))
    c.drawPath(tierra, pintura(TIERRA, shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [C((52, 84, 110)), C((34, 58, 80))])))
    c.drawPath(_capa_geo('lagos', f, vis), pintura(NAVY))
    if p.get('estados', True) and cam[2] < 60:
        c.drawPath(_capa_geo('estados', f, vis, cerrar=False), pintura(GRY, 70, stroke=1.2, efecto=skia.DashPathEffect.Make([6, 6], 0)))
    c.drawPath(_capa_geo('fronteras', f, vis, cerrar=False), pintura(GRY, 130, stroke=1.8))
    c.drawPath(tierra, pintura(CYAN, 160, stroke=1.6))
    # ruta
    ruta = p.get('ruta')
    if ruta and len(ruta) == 2 and isinstance(ruta[0][0], (int, float)) and len(ruta) == 2 and p.get('gc', True):
        ruta = gran_circulo(ruta[0], ruta[1])
    rp = None
    if ruta:
        xs, ys = f([q[0] for q in ruta], [q[1] for q in ruta]); rp = poli(list(zip(xs.tolist(), ys.tolist())))
        k_dib = ease(cl((u - 0.15) / max(p.get('t_ruta', 1.2), 0.1)))
        c.drawPath(recortar(rp, 0, k_dib), pintura(AMB, 170, stroke=3, efecto=skia.DashPathEffect.Make([14, 10], -u * 40)))
        if p.get('ruta_prevista') and k_dib > 0.6:
            (mx, my), _ = punto_en(rp, 0.55)
            texto(c, p['ruta_prevista'], mx, my - 26, B6B, 24, AMB, int(255 * cl((k_dib - 0.6) / 0.3)))
    # puntos (aeropuertos) con pulso
    for i, q in enumerate(p.get('puntos', [])):
        x, y = f(*q['lonlat']); x, y = float(x), float(y)
        a = ease(cl((u - 0.2 - 0.25 * i) / 0.4))
        for j in range(2):
            ph = ((u * 0.8 + j * 0.5) % 1.0)
            c.drawCircle(x, y, 10 + 46 * ph, pintura(q.get('color', CYAN), int(200 * (1 - ph) * a), stroke=2.5))
        c.drawCircle(x, y, 9, pintura(q.get('color', CYAN), int(255 * a), blur=6)); c.drawCircle(x, y, 6, pintura(WHT, int(255 * a)))
        texto(c, q['codigo'], x + 22, y - 14, BCX, 46, WHT, int(255 * a), alinear='l')
        if q.get('nombre'):
            texto(c, q['nombre'], x + 24, y + 20, B6B, 22, GRY, int(255 * a), alinear='l', sombra=False)
    # avión con estela y rumbo
    if rp is not None and p.get('avion'):
        ka = kf(p['avion'], k)[0]
        (x, y), (tx, ty) = punto_en(rp, ka)
        c.drawPath(recortar(rp, max(0, ka - 0.08), ka), pintura(WHT, 200, stroke=4, blur=2))
        _icono_avion(c, x, y, math.atan2(ty, tx), p.get('esc_avion', 1.5))
    dibujar_hud(c, u, k, p.get('hud'))
    if p.get('titulo'):
        q = ease_back(cl((u - 0.15) / 0.45))
        texto(c, p['titulo'], W / 2, 120, BCX, 92 * (0.8 + 0.2 * q), WHT, int(255 * cl(q)), brillo=10)
    pie(c, p.get('pie', 'MAPA: NATURAL EARTH · RECREACIÓN · RUTA ORIENTATIVA'))
    return fundido(img, acabado(s, u), u, D)


def dibujar_hud(c, u, k, hud):
    """Paneles de contadores (altitud, hora local) y la línea de datos; k = progreso 0-1 de la escena."""
    if hud:
        a = ease(cl((u - 0.1) / 0.4)) * 255
        filas = []
        if 'alt' in hud:
            t0, t1 = hud.get('alt_t', (0.0, 1.0)); q = ease(cl((k - t0) / max(t1 - t0, 1e-3)))
            filas.append(('ALTITUD', numero(hud['alt'][0] + (hud['alt'][1] - hud['alt'][0]) * q) + ' FT', hud.get('etiqueta_alt', '')))
        if 'hora' in hud:
            hh, mm = map(int, hud['hora'][0].split(':')); t0, t1 = hud.get('hora_t', (0.0, 1.0)); q = cl((k - t0) / max(t1 - t0, 1e-3))
            tot = hh * 60 + mm + hud['hora'][1] * q
            filas.append(('HORA LOCAL', f'{int(tot // 60) % 24:02d}:{int(tot % 60):02d}', hud.get('etiqueta_hora', '')))
        for i, (lab, val, sub) in enumerate(filas):
            y0 = 60 + i * 150
            panel(c, 60, y0, 470, y0 + 128, a=int(a * 0.7))
            texto(c, lab, 86, y0 + 36, B6B, 22, GRY, int(a), alinear='l', sombra=False)
            texto(c, val, 86, y0 + 96, BCX, 64, WHT, int(a), alinear='l', brillo=8)
            if sub:
                texto(c, sub, 86, y0 + 120, B6, 15, AMB, int(a), alinear='l', sombra=False)
        if hud.get('datos'):
            y0 = H - 130
            panel(c, 60, y0, 60 + ancho(hud['datos'], B6B, 26) + 52, y0 + 66, a=int(a * 0.7), borde=AMB)
            texto(c, hud['datos'], 86, y0 + 43, B6B, 26, WHT, int(a), alinear='l', sombra=False)


# ====================================================================== 2 · ESQUEMA DEL AVIÓN (A320, vista superior, metros)
A320 = dict(
    fuselaje=[(18.8, 0), (18.2, 0.9), (16.8, 1.7), (14.5, 1.98), (-10, 1.98), (-15.5, 1.3), (-18.8, 0.35), (-18.8, -0.35), (-15.5, -1.3),
              (-10, -1.98), (14.5, -1.98), (16.8, -1.7), (18.2, -0.9)],
    ala_d=[(3.6, 1.9), (-8.6, 17.4), (-10.4, 17.9), (-11.4, 17.6), (-6.2, 6.0), (-4.4, 1.9)],
    motor_d=[(6.8, 5.0), (6.8, 6.5), (1.6, 6.5), (1.1, 5.75), (1.6, 5.0)],
    cola_d=[(-13.4, 1.4), (-17.0, 6.2), (-18.3, 6.2), (-17.4, 1.0)],
    deriva=[(-12.5, 0.12), (-18.6, 0.12), (-18.6, -0.12), (-12.5, -0.12)],
)
PIEZAS = {   # posición aproximada en el esquema (no a escala); el texto va en el informe de cada vídeo
    'ptu': dict(pos=(-2.2, 0.0), nombre='PTU', sub='UNIDAD DE TRANSFERENCIA DE POTENCIA · BAHÍA DEL TREN'),
    'compuerta_tren_d': dict(pos=(-2.6, 2.6), nombre='COMPUERTA DEL TREN', sub='LATIGUILLO DE RETRACCIÓN'),
    'flaps': dict(pos=(-6.5, 6.5), nombre='FLAPS', sub='BLOQUEADOS EN 1'),
    'techo': dict(pos=(9.0, 0.0), zona=(13.6, 4.6), nombre='TECHO', sub='≈ 5,5 M DE FUSELAJE (18 FT)'),
}


def _espejo(pts):
    return [(x, -y) for x, y in pts]


def esquema(img, u, D, p):
    """p: pieza ('ptu' u otra de PIEZAS, o dict), sistemas (True: verde/azul/amarillo), falla ('verde'...), zoom=(z0, z1),
    titulo, cita (texto bajo la llamada), pie."""
    k = cl(u / max(D, 0.1))
    s = superficie(); c = s.getCanvas()
    c.drawPaint(pintura(NAVY, shader=skia.GradientShader.MakeRadial((W * 0.5, H * 0.5), W * 0.75, [C((14, 34, 58)), C((4, 10, 18))])))
    for x in range(0, W, 48):   # retícula de plano
        c.drawLine(x, 0, x, H, pintura(CYAN, 18 if x % 240 else 40, stroke=1))
    for y in range(0, H, 48):
        c.drawLine(0, y, W, y, pintura(CYAN, 18 if y % 240 else 40, stroke=1))
    pz = p.get('pieza', 'ptu'); pz = PIEZAS[pz] if isinstance(pz, str) else pz
    z0, z1 = p.get('zoom', (1.0, 3.2))
    kz = ease(cl((k - 0.30) / 0.6))
    z = z0 + (z1 - z0) * kz
    esc = 25 * z
    fx, fy = pz['pos']
    rot = math.radians(-90 + 8 * math.sin(u * 0.4) * (1 - kz))   # morro hacia arriba, leve balanceo al principio
    FX, FY = fx * math.cos(rot) - fy * math.sin(rot), fx * math.sin(rot) + fy * math.cos(rot)
    cx = W / 2 - FX * esc * kz * 0.95
    cy = H / 2 + 40 - FY * esc * kz * 0.95
    def T(pts):
        out = []
        for x, y in pts:
            X, Y = x * math.cos(rot) - y * math.sin(rot), x * math.sin(rot) + y * math.cos(rot)
            out.append((cx + X * esc, cy + Y * esc))
        return out
    kd = ease(cl(u / 1.1))   # el plano se dibuja solo
    piezas = [A320['fuselaje'], A320['ala_d'], _espejo(A320['ala_d']), A320['motor_d'], _espejo(A320['motor_d']),
              A320['cola_d'], _espejo(A320['cola_d']), A320['deriva']]
    for pts in piezas:
        pa = poli(T(pts), True)
        c.drawPath(pa, pintura((20, 48, 78), int(160 * kd)))
        trazo_brillo(c, recortar(pa, 0, kd), CYAN, 2.6, 230, halo=10)
    # ventanillas
    for i in range(30):
        x = 13.0 - i * 0.78
        for sgn in (1, -1):
            (X, Y), = T([(x, 1.55 * sgn)])
            c.drawCircle(X, Y, 1.6 * z, pintura(CYAN, int(120 * kd)))
    # sistemas hidráulicos (esquema)
    if p.get('sistemas', True):
        sist = {'verde': (VERDE, [(6, 0.6), (-2.2, 0.6), (-2.2, 4.0), (-5.0, 8.5)], [(-2.2, 0.6), (-2.2, -4.0), (-5.0, -8.5)]),
                'azul': (AZUL, [(10, -0.2), (0.5, -0.2), (-1.0, 6.0), (-6.0, 14.0)], [(0.5, -0.2), (-1.0, -6.0), (-6.0, -14.0)]),
                'amarillo': (AMAR, [(-12, -0.6), (-2.2, -0.6)], [(-2.2, -0.6), (-2.6, 5.0), (-6.5, 11.0)])}
        for nom, (col, a_, b_) in sist.items():
            muerto = nom in (p.get('falla') or ())
            for pts in (a_, b_):
                pa = poli(T(pts))
                kk = ease(cl((u - 0.6) / 1.0))
                if muerto:
                    c.drawPath(recortar(pa, 0, kk), pintura(col, 90, stroke=4, efecto=skia.DashPathEffect.Make([4, 12], 0)))
                else:
                    trazo_brillo(c, recortar(pa, 0, kk), col, 3.4, 220, halo=8)
                    c.drawPath(recortar(pa, 0, kk), pintura(WHT, 200, stroke=3.4, efecto=skia.DashPathEffect.Make([3, 26], -u * 120)))
        if p.get('leyenda', True):
            for i, (nom, (col, _, _)) in enumerate(sist.items()):
                a = int(255 * ease(cl((u - 0.9 - 0.15 * i) / 0.3)))
                y = 250 + i * 48
                c.drawCircle(W - 330, y - 8, 9, pintura(col, a, blur=4)); c.drawCircle(W - 330, y - 8, 7, pintura(col, a))
                tt = nom.upper() + ('  · SIN PRESIÓN' if nom in (p.get('falla') or ()) else '')
                texto(c, tt, W - 310, y, B6B, 24, WHT if nom not in (p.get('falla') or ()) else RED, a, alinear='l', sombra=False)
    # pieza que falla: pulso rojo + llamada
    (px, py), = T([pz['pos']])
    ka = ease(cl((u - 0.9) / 0.5))
    if ka > 0 and pz.get('zona'):     # zona de fuselaje (p. ej., el techo que se desprende)
        x0z, x1z = pz['zona']; kz2 = ease(cl((u - 0.9) / 0.6))
        xe = x0z + (x1z - x0z) * kz2
        zon = poli(T([(x0z, 1.98), (xe, 1.98), (xe, -1.98), (x0z, -1.98)]), True)
        pulz = 0.5 + 0.5 * math.sin(u * 7)
        c.drawPath(zon, pintura(RED, int(110 + 60 * pulz), blur=18))
        c.drawPath(zon, pintura(RED, int(120 + 60 * pulz)))
        c.drawPath(zon, pintura(WHT, 230, stroke=2.5, efecto=skia.DashPathEffect.Make([10, 8], -u * 30)))
    if ka > 0:
        pul = 0.5 + 0.5 * math.sin(u * 9)
        for j in range(0 if pz.get('zona') else 3):
            ph = (u * 1.1 + j / 3) % 1
            c.drawCircle(px, py, (16 + 120 * ph) * (0.6 + 0.4 * z / max(z1, 1)), pintura(RED, int(220 * (1 - ph) * ka), stroke=3))
        if not pz.get('zona'):
            c.drawCircle(px, py, 30 * ka, pintura(RED, int(200 * pul), blur=22))
            c.drawRect(skia.Rect(px - 15, py - 11, px + 15, py + 11), pintura(RED, int(255 * ka)))
            c.drawRect(skia.Rect(px - 15, py - 11, px + 15, py + 11), pintura(WHT, int(255 * ka), stroke=2))
        lx, ly = px + 120, py - 150
        if lx + 700 > W:
            lx = px - 120 - 640
        kl = ease(cl((u - 1.15) / 0.4))
        lin = poli([(px + 18, py - 14), (px + 80 if lx > px else px - 80, ly + 40), (lx + (0 if lx > px else 640), ly + 40)])
        trazo_brillo(c, recortar(lin, 0, kl), RED, 3, 255, halo=8)
        if kl > 0.6:
            a = int(255 * cl((kl - 0.6) / 0.4))
            xx = lx if lx > px else lx + 640
            al = 'l' if lx > px else 'r'
            texto(c, pz['nombre'], xx, ly + 22, BCX, 88, WHT, a, alinear=al, brillo=10)
            texto(c, pz['sub'], xx, ly + 78, B6B, 24, AMB, a, alinear=al)
            if p.get('cita'):
                texto(c, p['cita'], xx, ly + 122, B6, 24, WHT, a, alinear=al)
    if p.get('titulo'):
        a = int(255 * ease(cl((u - 0.1) / 0.4)))
        texto(c, p['titulo'], 70, 110, BCX, 60, WHT, a, alinear='l', brillo=8)
        c.drawRect(skia.Rect(70, 128, 70 + 220 * ease(cl((u - 0.2) / 0.5)), 134), pintura(AMB, a))
    pie(c, p.get('pie', 'ESQUEMA · AIRBUS A320 · NO A ESCALA'))
    return fundido(img, acabado(s, u), u, D)


# ====================================================================== 3 · CRONOLOGÍA DEL INFORME
def cronologia(img, u, D, p):
    """p: hitos=[dict(t=seg desde el inicio, fecha/arriba, titulo, cifra=(valor, unidad, decimales), color)], titulo, fuente."""
    s = superficie(); c = s.getCanvas()
    c.drawPaint(pintura(NAVY, shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [C((12, 26, 44)), C((4, 9, 16))])))
    for i in range(40):   # partículas lentas de fondo
        x = (i * 211 + u * (12 + i % 5 * 6)) % W; y = (i * 97) % H
        c.drawCircle(x, y, 1.5 + (i % 3), pintura(CYAN, 40))
    hs = p['hitos']; gap = p.get('separacion', 560)
    # cámara: sigue al último hito aparecido
    vis = [i for i, h in enumerate(hs) if u >= h['t']] or [0]
    obj = vis[-1]
    # posición suavizada (interpola entre hitos según el tiempo)
    def foco(t):
        idx = 0
        for i, h in enumerate(hs):
            if t >= h['t']:
                idx = i
        if idx + 1 < len(hs):
            q = cl((t - hs[idx + 1]['t'] + 0.55) / 0.55)
            q = q * q * (3 - 2 * q)
            return idx + q
        return idx
    fz = foco(u)
    x_of = W * 0.62 - fz * gap - 18 * u      # deriva lenta: nunca quieta
    yl = H * 0.56
    # línea base completa (tenue) y la recorrida (brillante)
    x_ini = x_of - 300; x_fin = x_of + (len(hs) - 1) * gap + 300
    c.drawLine(x_ini, yl, x_fin, yl, pintura(GRY, 70, stroke=3))
    xr = x_of + fz * gap
    trazo_brillo(c, poli([(x_ini, yl), (xr, yl)]), AMB, 4, 255, halo=10)
    for i, h in enumerate(hs):
        x = x_of + i * gap
        a = ease_back(cl((u - h['t']) / 0.45)); al = int(255 * cl((u - h['t']) / 0.3))
        col = h.get('color', AMB)
        if al <= 0:
            c.drawCircle(x, yl, 9, pintura(GRY, 120, stroke=2)); continue
        c.drawCircle(x, yl, 26 * a, pintura(col, 120, blur=14))
        c.drawCircle(x, yl, 14 * a, pintura(col, al)); c.drawCircle(x, yl, 14 * a, pintura(WHT, al, stroke=2.5))
        # eslabón de cadena entre hitos
        if i > 0 and p.get('cadena', True):
            xm = x - gap / 2
            rr = skia.RRect.MakeRectXY(skia.Rect(xm - 34, yl - 15, xm + 34, yl + 15), 15, 15)
            c.drawRRect(rr, pintura(col, int(al * 0.9), stroke=5))
        arriba = (i % 2 == 0)
        yy = yl - 70 if arriba else yl + 70
        c.drawLine(x, yl + (-16 if arriba else 16), x, yy + (10 if arriba else -10), pintura(col, al, stroke=2))
        if h.get('arriba'):
            texto(c, h['arriba'], x, (yy - 150) if arriba else (yy + 40), B6B, 24, GRY, al, sombra=False)
        ytit = (yy - 102) if arriba else (yy + 92)
        texto(c, h['titulo'], x, ytit, BCX, h.get('size', 44), WHT, al, brillo=6)
        if h.get('cifra'):
            v, unidad, dec = (list(h['cifra']) + [0])[:3] if len(h['cifra']) == 2 else h['cifra']
            kq = ease(cl((u - h['t'] - 0.15) / h.get('cuenta', 0.9)))
            val = numero(v * kq, dec) + (' ' + unidad if unidad else '')
            if h.get('formato') == 'anio':    # años: sin separador de miles y contando desde 'desde'
                d0 = h.get('desde', v - 40); val = str(int(round(d0 + (v - d0) * kq)))
            if h.get('formato') == 'hm':
                mins = v * kq; val = f'{int(mins // 60)} H {int(mins % 60):02d} MIN'
            ycf = (yy - 30) if arriba else (yy + 160)
            texto(c, val, x, ycf, BCX, 74, col, al, brillo=14)
    if p.get('titulo'):
        a = int(255 * ease(cl((u - 0.05) / 0.4)))
        texto(c, p['titulo'], 70, 104, BCX, 58, WHT, a, alinear='l', brillo=8)
        c.drawRect(skia.Rect(70, 122, 70 + 240 * ease(cl((u - 0.15) / 0.5)), 128), pintura(AMB, a))
    pie(c, p.get('fuente', 'CRONOLOGÍA SEGÚN EL INFORME OFICIAL'))
    return fundido(img, acabado(s, u), u, D)


# ====================================================================== 4 · PARALLAX 2.5D SOBRE FOTO
@functools.lru_cache(8)
def _foto(path, modo, vp, rect):
    im = cv2.imread(path, cv2.IMREAD_COLOR)
    im = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
    Wf, Hf = int(W * 1.12), int(H * 1.12)
    h0, w0 = im.shape[:2]; sc = max(Wf / w0, Hf / h0)
    im = cv2.resize(im, (int(w0 * sc + 0.5), int(h0 * sc + 0.5)), interpolation=cv2.INTER_LANCZOS4)
    y0 = (im.shape[0] - Hf) // 2; x0 = (im.shape[1] - Wf) // 2
    im = im[y0:y0 + Hf, x0:x0 + Wf]
    # nitidez suave para compensar el reescalado
    bl = cv2.GaussianBlur(im, (0, 0), 1.2); im = cv2.addWeighted(im, 1.35, bl, -0.35, 0)
    yy, xx = np.mgrid[0:Hf, 0:Wf].astype(np.float32)
    if modo == 'tunel':        # pasillo/cabina: lejos en el punto de fuga, cerca en los bordes
        vx, vy = vp[0] * Wf, vp[1] * Hf
        r = np.sqrt(((xx - vx) / Wf) ** 2 + ((yy - vy) / Hf) ** 2)
        dep = np.clip(r / r.max(), 0, 1) ** 0.8
    elif modo == 'suelo':      # paisaje: abajo cerca, arriba lejos
        dep = np.clip((yy / Hf - vp[1]) / (1 - vp[1]), 0, 1) ** 1.3
    else:                      # máscara del objeto (GrabCut) sobre fondo lejano
        mask = np.zeros(im.shape[:2], np.uint8)
        x, y, w, h = int(rect[0] * Wf), int(rect[1] * Hf), int(rect[2] * Wf), int(rect[3] * Hf)
        bgd = np.zeros((1, 65), np.float64); fgd = np.zeros((1, 65), np.float64)
        cv2.grabCut(im, mask, (x, y, w, h), bgd, fgd, 4, cv2.GC_INIT_WITH_RECT)
        fg = np.where((mask == 1) | (mask == 3), 1.0, 0.0).astype(np.float32)
        dep = cv2.GaussianBlur(fg, (0, 0), 6) * 0.9 + 0.1 * (yy / Hf)
    dep = cv2.GaussianBlur(dep.astype(np.float32), (0, 0), 25)
    # luminancia para dar relieve fino (más claro = un poco más cerca), muy suave
    lum = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255, (0, 0), 8)
    dep = np.clip(dep + 0.06 * (lum - lum.mean()), 0, 1).astype(np.float32)
    return im, dep, xx, yy


def parallax(img, u, D, p):
    """p: foto (ruta), modo ('tunel' | 'suelo' | 'mascara'), vp=(fx, fy) punto de fuga, rect=(x, y, w, h) en fracciones para
    'mascara', entra=(z0, z1) empuje de cámara, desp=(dx, dy) en px del paralaje lateral, ondas=dict(pos=(fx, fy), color),
    tinte=(r, g, b, a), pie."""
    im, dep, xx, yy = _foto(p['foto'], p.get('modo', 'tunel'), tuple(p.get('vp', (0.5, 0.5))), tuple(p.get('rect', (0.2, 0.2, 0.6, 0.6))))
    k = ease(cl(u / max(D, 0.1))) * 0.85 + 0.15 * cl(u / max(D, 0.1))
    Hf, Wf = im.shape[:2]
    z0, z1 = p.get('entra', (1.0, 1.18)); dx, dy = p.get('desp', (-50, -10))
    zoom = z0 + (z1 - z0) * k
    vx, vy = p.get('vp', (0.5, 0.5)); vx *= Wf; vy *= Hf
    # destino (pantalla) -> origen (foto): lo cercano escala y se desplaza más que lo lejano
    gx = (np.arange(W, dtype=np.float32) + (Wf - W) / 2)[None, :].repeat(H, 0)
    gy = (np.arange(H, dtype=np.float32) + (Hf - H) / 2)[:, None].repeat(W, 1)
    dd = cv2.resize(dep, (W, H)) if False else dep[(Hf - H) // 2:(Hf - H) // 2 + H, (Wf - W) // 2:(Wf - W) // 2 + W]
    s = 1 + (zoom - 1) * (0.35 + 1.25 * dd)
    mx = vx + (gx - vx) / s - dx * (k - 0.5) * dd
    my = vy + (gy - vy) / s - dy * (k - 0.5) * dd
    fr = cv2.remap(im, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    # gradación: contraste y tono frío del canal
    fr = fr.astype(np.float32)
    fr = (fr - 128) * 1.08 + 128
    fr[..., 2] *= 1.04; fr[..., 0] *= 0.97
    if p.get('tinte'):
        r, g, b, a = p['tinte']; fr = fr * (1 - a) + np.array([r, g, b], np.float32) * a
    s2 = superficie(); c = s2.getCanvas()
    c.drawImage(skia.Image.fromarray(np.ascontiguousarray(np.dstack([np.clip(fr, 0, 255).astype(np.uint8), np.full((H, W), 255, np.uint8)])),
                                     colorType=skia.kRGBA_8888_ColorType), 0, 0)
    # haz de luz que cruza
    lx = -600 + (W + 1200) * cl(u / max(D, 0.1))
    c.drawRect(skia.Rect(lx - 160, 0, lx + 160, H), pintura(WHT, 22, blur=80))
    on = p.get('ondas')
    if on:
        ox, oy = on['pos'][0] * W, on['pos'][1] * H; col = on.get('color', AMB)
        ta = on.get('t0', 0.0)
        if u >= ta:
            for j in range(4):
                ph = ((u - ta) * on.get('vel', 1.3) + j / 4) % 1
                rr = skia.Rect(ox - 60 - 520 * ph, oy - 18 - 150 * ph, ox + 60 + 520 * ph, oy + 18 + 150 * ph)
                c.drawOval(rr, pintura(col, int(230 * (1 - ph) ** 1.4), stroke=4 * (1 - ph) + 1))
            c.drawOval(skia.Rect(ox - 120, oy - 30, ox + 120, oy + 30), pintura(col, int(150 + 80 * math.sin(u * 12)), blur=26))
            if on.get('texto'):
                texto(c, on['texto'], ox, oy - 70, BCX, 44, col, int(255 * cl((u - ta) / 0.4)), brillo=8)
    pie(c, p.get('pie', 'FOTO: PIXABAY · ILUSTRATIVA'))
    return fundido(img, acabado(s2, u, grano=0.015, vineta=0.6), u, D)


ANIM = dict(ja8_mapa=mapa, ja8_esquema=esquema, ja8_cronologia=cronologia, ja8_parallax=parallax)
J.M.ANIM.update(ANIM)
J.M.CENTRALES |= set(ANIM)
V.LLENAS |= set(ANIM)
J.MotorJA.LLENAS = V.LLENAS
J.M.CONVIVEN |= {(a, b) for a in ANIM for b in V.ENCIMA}
