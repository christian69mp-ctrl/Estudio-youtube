"""Piloto asteroide · v4. Efectos propios sobre imagen real:
- bolido(base, u, esc): RECREACIÓN del bólido compuesto sobre foto/clip real ('iss' = foto de la ISS de la península; 'suelo' = cielo de Madrid).
- medidas(base, u): las 4-5 medidas sobre el campo de estrellas real y la línea que se traza con ellas.
- mapa_tunguska(u): mapa con límites reales (Natural Earth, dominio público): superficie arrasada en Tunguska (2.150 km²) centrada en Madrid.
- capas(im): separa cielo y primer plano para el parallax 2,5D.
"""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
sm = lambda x: (lambda y: y * y * (3 - 2 * y))(max(0.0, min(1.0, x)))
cl = lambda x: max(0.0, min(1.0, x))


def _suma(base, capa):
    """Mezcla aditiva (float32 0-255) de una capa RGB sobre la imagen base."""
    a = np.asarray(base).astype(np.float32) + capa
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def _brillo(mask, cols):
    """mask: Image L a media resolución → capa aditiva a resolución completa con núcleo y halos."""
    m = np.asarray(mask).astype(np.float32) / 255
    g1 = np.asarray(mask.filter(ImageFilter.GaussianBlur(5))).astype(np.float32) / 255
    g2 = np.asarray(mask.filter(ImageFilter.GaussianBlur(22))).astype(np.float32) / 255
    c = m[..., None] * np.array(cols[0]) + g1[..., None] * np.array(cols[1]) + g2[..., None] * np.array(cols[2])
    return np.asarray(Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32)


def _bez(p0, p1, p2, t):
    return ((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1])


ESC = {  # trayectoria (inicio, control, estallido) en fracción de pantalla, momento del estallido
    'iss': dict(p=((0.02, 0.06), (0.28, 0.22), (0.53, 0.58)), ub=0.5, ancho=1.0, onda=True, humo=False),
    'suelo': dict(p=((-0.06, 0.10), (0.30, 0.16), (0.66, 0.30)), ub=0.55, ancho=2.2, onda=False, humo=True, dia=True),
    'previo': dict(p=((-0.04, 0.20), (0.32, 0.22), (0.64, 0.36)), ub=0.8, ancho=1.9, onda=False, humo=True, dia=True),
}


def bolido(base, u, esc):
    e = ESC[esc]; p0, p1, p2 = e['p']; ub = e['ub']; hw, hh = W // 2, H // 2
    ut = cl(u / ub); cabeza = _bez(p0, p1, p2, sm(ut) * 0.6 + ut * 0.4)
    capa = np.zeros((H, W, 3), np.float32); img = base
    # estela de humo (persistente, se ensancha y se disipa)
    if e['humo'] and ut > 0.05:
        hm = Image.new('L', (hw, hh)); d = ImageDraw.Draw(hm); n = 40; t1 = sm(ut) * 0.6 + ut * 0.4
        edad = max(0.0, u - ub)
        for i in range(n):
            a, b = _bez(p0, p1, p2, t1 * i / n), _bez(p0, p1, p2, t1 * (i + 1) / n)
            d.line([(a[0] * hw, a[1] * hh), (b[0] * hw, b[1] * hh)], fill=int(170 * (0.3 + 0.7 * i / n) * (1 - 0.5 * cl(edad / 0.45))), width=int(3 + 5 * e['ancho'] + 30 * edad))
        hm = hm.filter(ImageFilter.GaussianBlur(4 + 14 * edad))
        al = np.asarray(hm.resize((W, H), Image.BILINEAR)).astype(np.float32)[..., None] / 255 * 0.75
        img = Image.fromarray(np.clip(np.asarray(img).astype(np.float32) * (1 - al) + np.array([118, 112, 108]) * al, 0, 255).astype(np.uint8))
    # cabeza incandescente + estela caliente
    if u < ub + 0.02:
        m = Image.new('L', (hw, hh)); d = ImageDraw.Draw(m); n = 30; t1 = sm(ut) * 0.6 + ut * 0.4; lg = 0.22 + 0.1 * ut
        for i in range(n):
            ta, tb = max(0, t1 - lg * (1 - i / n)), max(0, t1 - lg * (1 - (i + 1) / n))
            a, b = _bez(p0, p1, p2, ta), _bez(p0, p1, p2, tb)
            d.line([(a[0] * hw, a[1] * hh), (b[0] * hw, b[1] * hh)], fill=int(255 * (i / n) ** 1.5), width=max(1, int((1 + 5 * i / n) * e['ancho'] * (0.7 + 0.6 * ut))))
        r = (4 + 7 * ut) * e['ancho']; d.ellipse([cabeza[0] * hw - r, cabeza[1] * hh - r, cabeza[0] * hw + r, cabeza[1] * hh + r], fill=255)
        cab = _brillo(m, ((255, 255, 250), (330, 250, 170), (300, 150, 60))) * (0.85 + 0.15 * math.sin(u * 90))
        if e.get('dia'):   # de día la luz aditiva se pierde en el cielo claro: se pinta encima con su color (núcleo blanco, halo naranja)
            a = np.clip(cab.mean(-1, keepdims=True) / 170, 0, 1) ** 0.7
            col = np.clip(cab / np.maximum(cab.max(-1, keepdims=True), 1) * np.array([255, 235, 205]), 0, 255)
            col = col * 0.5 + np.array([255, 150, 60]) * 0.5 * (1 - np.clip(cab.mean(-1, keepdims=True) / 400, 0, 1)) + 255 * 0.5 * np.clip(cab.mean(-1, keepdims=True) / 400, 0, 1)
            img = Image.fromarray(np.clip(np.asarray(img).astype(np.float32) * (1 - a) + col * a, 0, 255).astype(np.uint8))
        else: capa += cab
    # destello (el bólido estalla): fogonazo global + segundo sol que se apaga
    uf = (u - ub) / 0.06
    if uf > -0.3:
        a = math.exp(-max(0, uf) * 0.9) * cl((uf + 0.3) / 0.3)
        y, x = np.ogrid[0:H, 0:W]; dd = np.sqrt((x - p2[0] * W) ** 2 + (y - p2[1] * H) ** 2) / W
        capa += (np.exp(-dd * 2.2) * 255 * 1.6 * a + 255 * 0.55 * a * a)[..., None] * np.array([1.0, 0.97, 0.9])
        sol = math.exp(-max(0, uf) * 0.18) * cl((uf + 0.3) / 0.3)
        if e.get('dia'):   # segundo sol visible de día: disco blanco y halo cálido pintados encima, no sumados
            al = np.clip(np.exp(-(dd / 0.022) ** 2) * 1.2 + np.exp(-dd * 7) * 0.55, 0, 1)[..., None] * min(1.0, sol * 1.3)
            col = np.array([255, 250, 238]) * np.exp(-(dd / 0.03) ** 2)[..., None] + np.array([255, 196, 120]) * (1 - np.exp(-(dd / 0.03) ** 2))[..., None]
            img = Image.fromarray(np.clip(np.asarray(img).astype(np.float32) * (1 - al) + col * al, 0, 255).astype(np.uint8))
        else: capa += (np.exp(-(dd / 0.03) ** 2) * 255 * 1.4 * sol + np.exp(-dd * 9) * 160 * sol)[..., None] * np.array([1.0, 0.95, 0.85])
    # onda expansiva (vista desde la órbita: elipse aplanada que se abre sobre el terreno)
    if e['onda'] and u > ub + 0.05:
        uo = cl((u - ub - 0.05) / (1 - ub - 0.05)); m = Image.new('L', (hw, hh)); d = ImageDraw.Draw(m)
        rx, ry = (0.02 + 0.33 * sm(uo)) * hw, (0.02 + 0.33 * sm(uo)) * hw * 0.38; cx, cy = p2[0] * hw, p2[1] * hh
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=int(255 * (1 - uo)), width=max(2, int(6 * (1 - uo)) + 1))
        capa += _brillo(m, ((220, 235, 255), (150, 180, 255), (90, 120, 220)))
    return _suma(img, capa)


def medidas(base, u):
    """Cinco detecciones reales del punto (círculos) y la línea que se traza con ellas."""
    pts = [(0.30 + 0.085 * i, 0.60 - 0.045 * i) for i in range(5)]
    im = base.convert('RGBA'); ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov)
    for i, (x, y) in enumerate(pts):
        a = cl((u - 0.08 * i) / 0.08)
        if a <= 0: continue
        r = 30 + 20 * (1 - a); d.ellipse([x * W - r, y * H - r, x * W + r, y * H + r], outline=(255, 70, 60, int(255 * a)), width=5)
        d.ellipse([x * W - 5, y * H - 5, x * W + 5, y * H + 5], fill=(255, 255, 255, int(255 * a)))
    ul = cl((u - 0.48) / 0.35)
    if ul > 0:
        (x0, y0), (x1, y1) = pts[0], pts[-1]; dx, dy = x1 - x0, y1 - y0; L = 2.2 * ul
        d.line([((x0 - 0.15 * dx) * W, (y0 - 0.15 * dy) * H), ((x0 + dx * L) * W, (y0 + dy * L) * H)], fill=(255, 212, 0, 235), width=6)
    gl = ov.filter(ImageFilter.GaussianBlur(6)); im.alpha_composite(gl); im.alpha_composite(ov)
    return im.convert('RGB')


_prov = {}


def mapa_tunguska(u, ruta_prov):
    """Mapa con límites reales: zoom de España a la Comunidad de Madrid; aparece la superficie arrasada en Tunguska (2.150 km², área equivalente) centrada en Madrid."""
    if 'p' not in _prov: _prov['p'] = json.load(open(ruta_prov))
    P = _prov['p']; lat0, lon0 = lerp(40.0, 40.42, sm(u / 0.45)), lerp(-3.7, -3.70, sm(u / 0.45))
    esc = lerp(95, 560, sm(u / 0.45)); kx = math.cos(math.radians(lat0))
    pr = lambda lon, lat: (W / 2 + (lon - lon0) * esc * kx, H / 2 - (lat - lat0) * esc)
    im = Image.new('RGB', (W, H), (7, 11, 22)); d = ImageDraw.Draw(im, 'RGBA')
    for g in range(-12, 8):
        x, _ = pr(g, lat0); d.line([(x, 0), (x, H)], fill=(255, 255, 255, 10))
    for g in range(34, 46):
        _, y = pr(lon0, g); d.line([(0, y), (W, y)], fill=(255, 255, 255, 10))
    for p in P:
        mad = p['n'] == 'Madrid' and p['pais'] == 'Spain'
        for pl in p['polys']:
            xy = [pr(x, y) for x, y in pl]
            if len(xy) < 3: continue
            if mad: d.polygon(xy, fill=(255, 176, 32, 40))
            d.line(xy + [xy[0]], fill=(255, 190, 60, 255) if mad else ((90, 105, 135, 255) if p['pais'] == 'Spain' else (60, 70, 95, 255)), width=4 if mad else 2)
    cx, cy = pr(-3.7038, 40.4168)
    ua = cl((u - 0.5) / 0.3)
    if ua > 0:
        r = math.sqrt(2150 / math.pi) / 111.2 * esc * sm(ua)       # radio del círculo de 2.150 km² (en grados de latitud → píxeles)
        gl = Image.new('RGBA', (W, H)); g = ImageDraw.Draw(gl); g.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 60, 40, 90), outline=(255, 110, 90, 255), width=5)
        im = im.convert('RGBA'); im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(10))); im.alpha_composite(gl); im = im.convert('RGB'); d = ImageDraw.Draw(im, 'RGBA')
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(255, 255, 255, 255))
    return im, (cx, cy)


def lerp(a, b, t): return a + (b - a) * t


def capas(im):
    """Separa primer plano (lo que toca el borde inferior y no es cielo) del fondo, para el parallax 2,5D. Devuelve (fondo, primer_plano, máscara L)."""
    a = np.asarray(im).astype(np.float32); h, w, _ = a.shape
    cielo = np.median(a[: int(h * 0.12)].reshape(-1, 3), axis=0)
    dist = np.sqrt(((a - cielo) ** 2).sum(-1)); lum = a.mean(-1)
    if cielo.mean() < 90: fg = lum < max(18, cielo.mean() * 0.45)                 # noche: siluetas oscuras contra el cielo
    else: fg = dist > 55                                                           # día: todo lo que no es cielo
    fgs = np.asarray(Image.fromarray((fg * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5))) > 110
    cont = np.cumprod(fgs[::-1], axis=0)[::-1].astype(bool)                       # pegado al borde inferior, por columnas
    cont[int(h * 0.97):] = True
    m = Image.fromarray((cont * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(2))
    # fondo: rellena el hueco del primer plano estirando la última fila de cielo de cada columna y desenfocando
    top = np.argmax(cont, axis=0); fondo = a.copy()
    for x in range(w):
        y0 = top[x]
        if cont[:, x].any() and y0 > 3: fondo[y0 - 2:, x] = a[max(0, y0 - 6), x]
    fb = Image.fromarray(fondo.astype(np.uint8)).filter(ImageFilter.GaussianBlur(9))
    mm = np.asarray(m.filter(ImageFilter.MaxFilter(9))).astype(np.float32)[..., None] / 255
    fondo = (np.asarray(fb).astype(np.float32) * mm + a * (1 - mm)).astype(np.uint8)
    return Image.fromarray(fondo), im, m
