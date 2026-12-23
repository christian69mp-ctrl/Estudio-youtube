"""Motor v2 (Código Mafia, 23/12/2026): cuatro animaciones nuevas, 0 créditos.

Se importa DESPUÉS de motor y registra sus tipos en motor.ANIM, así que los vídeos
anteriores no cambian. Uso en escenas.py:  import motor_v2 as V2
  ev = dict(tipo='mapa_es', en='frase…', hasta='…', p=V2.ruta(...))
  ev = dict(tipo='tablero', ...), dict(tipo='documento', ...), dict(tipo='cifra', ...)

  mapa_es   · Mapa de España con costa real, cámara por zonas con nombre (ESPAÑA, GALICIA,
              ESTRECHO, COSTA_SOL…), puertos con icono y rutas con estela luminosa y flujo.
  tablero   · Tablero de investigación: polaroids (fotos SIN caras o siluetas), chinchetas,
              hilos rojos que se tienden entre ellas y nombres que se escriben.
  documento · Documento («SENTENCIA», «ATESTADO»): cabecera, renglones grises (no se inventa
              texto) y la frase citada, que se subraya con rotulador a medida que se lee.
  cifra     · Cifra contada con rodillo de dígitos (cuentakilómetros), unidad y pie.
"""
import math, random, os
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageEnhance
import motor as M
from motor import W, H, F, FK, FB, FS, FM, YEL, RED, WHT, GRY, ease, ease_back, fade, tw, texto, capa, pegar

# ------------------------------------------------------------------ geografía
LUGARES = {
    'Madrid': (-3.70, 40.42), 'Algeciras': (-5.44, 36.13), 'Valencia': (-0.32, 39.45), 'Barcelona': (2.17, 41.37),
    'Vigo': (-8.72, 42.24), 'Vilagarcía': (-8.77, 42.60), 'Cambados': (-8.81, 42.51), 'Pontevedra': (-8.64, 42.43),
    'A Coruña': (-8.41, 43.36), 'Marín': (-8.70, 42.39), 'Ría de Arousa': (-8.90, 42.55), 'Ferrol': (-8.23, 43.48),
    'Marbella': (-4.88, 36.51), 'Málaga': (-4.42, 36.72), 'Estepona': (-5.15, 36.43), 'Fuengirola': (-4.62, 36.54),
    'Ceuta': (-5.32, 35.89), 'Tánger': (-5.81, 35.77), 'Huelva': (-6.95, 37.26), 'Sanlúcar': (-6.35, 36.78),
    'Sevilla': (-5.98, 37.39), 'Cádiz': (-6.29, 36.53), 'La Línea': (-5.35, 36.16), 'Barbate': (-5.92, 36.19),
    'Bilbao': (-2.93, 43.26), 'Gijón': (-5.66, 43.54), 'Almería': (-2.46, 36.84), 'Cartagena': (-0.98, 37.60),
    'Palma': (2.65, 39.57), 'Tarragona': (1.25, 41.12), 'Alicante': (-0.48, 38.35), 'Lisboa': (-9.14, 38.72),
    'Oporto': (-8.61, 41.15),
}
# cámaras: (lon, lat, ancho en grados)
ZONAS = {
    'ESPAÑA': (-3.6, 39.9, 13.5), 'GALICIA': (-8.4, 42.55, 2.7), 'RIAS': (-8.75, 42.45, 1.05),
    'ESTRECHO': (-5.45, 35.98, 1.6), 'COSTA_SOL': (-4.95, 36.38, 2.1), 'VALENCIA': (-0.45, 39.45, 1.6),
    'GUADALQUIVIR': (-6.25, 37.0, 1.7), 'SUR': (-5.2, 36.9, 4.6), 'MEDITERRANEO': (0.3, 39.3, 7.5),
}


def lugar(x):
    return LUGARES[x] if isinstance(x, str) else x


def cam(*pasos):
    """cam((0,'ESPAÑA'), (2.5,'GALICIA')) → fotogramas clave de mapa3 [(t, lon, lat, ancho)]."""
    out = []
    for t, z in pasos:
        lo, la, an = ZONAS[z] if isinstance(z, str) else z
        out.append((t, lo, la, an))
    return out


def ruta(cam_pasos, puertos=(), rutas=(), titulo=None, sub=None, zonas=(), t_titulo=0.3, titulo_abajo=False, titulo_der=False):
    """Atajo para mapa_es con nombres: puertos [(nombre, t)], rutas [(origen, destino, t, dur, etiqueta)]."""
    p = dict(cam=cam(*cam_pasos), titulo=titulo, sub=sub, t_titulo=t_titulo, titulo_abajo=titulo_abajo, titulo_der=titulo_der)
    p['puertos'] = [(n, lugar(n), t) + tuple(extra) for (n, t, *extra) in puertos]
    p['rutas'] = []
    for r in rutas:
        a, b, t = r[0], r[1], r[2]
        p['rutas'].append(dict(a=lugar(a), b=lugar(b), t=t, dur=r[3] if len(r) > 3 else 1.8,
                               etiqueta=r[4] if len(r) > 4 else None, curva=r[5] if len(r) > 5 else 0.22))
    p['zonas'] = [(lugar(n)[0], lugar(n)[1], km, lab, t) for (n, km, lab, t) in zonas]
    return p


def _ancla(d, x, y, s, col):
    """Icono de puerto (ancla) dibujado a mano."""
    w = max(2, int(4 * s))
    d.ellipse([x - 7 * s, y - 26 * s, x + 7 * s, y - 12 * s], outline=col, width=w)
    d.line([(x, y - 12 * s), (x, y + 22 * s)], fill=col, width=w)
    d.line([(x - 12 * s, y - 4 * s), (x + 12 * s, y - 4 * s)], fill=col, width=w)
    d.arc([x - 22 * s, y - 4 * s, x + 22 * s, y + 26 * s], 20, 160, fill=col, width=w)


def mapa_es(img, u, D, p):
    """mapa3 de base (costa real, cámara suave) + estela luminosa en rutas, flujo de puntos y puertos con ancla."""
    base = dict(p); base['rutas'] = []; base['puntos'] = p.get('puntos', [])
    img = M.mapa3(img, u, D, base)
    G = M._geo(); al = fade(u, D, 0.35, 0.35)
    lonc, latc, ancho = M._cam(u, p['cam'])
    sx = W / ancho; sy = sx / max(0.3, math.cos(math.radians(latc)))
    P = lambda lo, la: (W / 2 + (lo - lonc) * sx, H / 2 + 30 - (la - latc) * sy)
    L, d = capa(); G2 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(G2)
    for rt in p.get('rutas', []):
        if u < rt['t']:
            continue
        a = P(*rt['a']); b = P(*rt['b']); col = rt.get('col', RED)
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; dx, dy = b[0] - a[0], b[1] - a[1]
        c = (mx - dy * rt.get('curva', 0.22), my + dx * rt.get('curva', 0.22))
        k = ease((u - rt['t']) / rt.get('dur', 1.8)); n = 80
        pts = [M._bez(a, b, c, q / n * k) for q in range(n + 1)]
        g.line(pts, fill=col + (int(150 * al),), width=26)                 # halo (se desenfoca)
        d.line(pts, fill=col + (int(255 * al),), width=8)
        d.line(pts, fill=(255, 235, 220, int(200 * al)), width=2)
        hx, hy = pts[-1]
        for r0 in range(2):
            r = ((u - rt['t']) * 60 + r0 * 30) % 60
            d.ellipse([hx - r, hy - r, hx + r, hy + r], outline=WHT + (int(200 * (1 - r / 60) * al),), width=3)
        d.ellipse([hx - 11, hy - 11, hx + 11, hy + 11], fill=WHT + (int(255 * al),), outline=col + (int(255 * al),), width=4)
        if k >= 1:                                                     # flujo continuo: la «mercancía» sigue llegando
            for m in range(6):
                v = ((u - rt['t'] - rt.get('dur', 1.8)) * 0.45 + m / 6) % 1
                bx, by = M._bez(a, b, c, v)
                d.ellipse([bx - 6, by - 6, bx + 6, by + 6], fill=YEL + (int(255 * al),))
        if rt.get('etiqueta') and k > 0.55:
            ex, ey = M._bez(a, b, c, 0.5); fz = F(FK, 48)
            d.rounded_rectangle([ex - tw(rt['etiqueta'], fz) / 2 - 16, ey - 96, ex + tw(rt['etiqueta'], fz) / 2 + 16, ey - 34], radius=10, fill=(8, 10, 14, int(210 * al)))
            d.text((ex, ey - 65), rt['etiqueta'], font=fz, fill=YEL + (int(255 * al),), anchor='mm')
    for pt in p.get('puertos', []):
        nombre, (lo, la), t = pt[0], pt[1], pt[2]; izq = len(pt) > 3 and pt[3]
        if u < t:
            continue
        x, y = P(lo, la); b = ease_back((u - t) / 0.4)
        r = 30 * b
        g.ellipse([x - r - 10, y - r - 10, x + r + 10, y + r + 10], fill=YEL + (int(120 * al),))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(10, 12, 16, int(240 * al)), outline=YEL + (int(255 * al),), width=4)
        if b > 0.5:
            _ancla(d, x, y + 2, 0.75 * min(1, b), YEL + (int(255 * al),))
        if b > 0.3:
            fz = F(FK, 50); wl = tw(nombre, fz)
            x0 = x - 44 - wl if (izq or x + 44 + wl > W - 40) else x + 44
            k2 = min(1, (u - t - 0.15) / 0.35); txt = nombre[:max(0, int(len(nombre) * k2))]
            d.rounded_rectangle([x0 - 14, y - 34, x0 + wl + 14, y + 34], radius=10, fill=(8, 10, 14, int(215 * al)))
            d.text((x0, y), txt, font=fz, fill=WHT + (int(255 * al),), anchor='lm')
    img = img.convert('RGBA')
    img.alpha_composite(G2.filter(ImageFilter.GaussianBlur(12)))
    img.alpha_composite(L)
    return img.convert('RGB')


# ------------------------------------------------------------------ tablero
@lru_cache(None)
def _corcho():
    rng = np.random.default_rng(11)
    base = np.array([58, 40, 26], np.float32)
    n = rng.normal(0, 1, (H // 4, W // 4, 1)).astype(np.float32)
    n = np.asarray(Image.fromarray(np.uint8(np.clip(n * 40 + 128, 0, 255))[..., 0]).resize((W, H), Image.BICUBIC)).astype(np.float32)[..., None]
    fino = rng.normal(0, 9, (H, W, 1)).astype(np.float32)
    a = base + (n - 128) * 0.35 + fino
    vy, vx = np.ogrid[0:H, 0:W]
    r = np.sqrt(((vx - W / 2) / (W / 2)) ** 2 + ((vy - H / 2) / (H / 2)) ** 2)
    a = a * np.clip(1.05 - 0.45 * r, 0.45, 1)[..., None]
    return Image.fromarray(np.uint8(np.clip(a, 0, 255)))


@lru_cache(64)
def _foto(ruta, w, h):
    im = Image.open(ruta).convert('RGB')
    im = ImageOps.fit(im, (w, h), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(0.35); im = ImageEnhance.Contrast(im).enhance(1.15)
    return im


def _polaroid(it, s=1.0):
    w, h = int(300 * s), int(360 * s); ph = int(250 * s)
    P = Image.new('RGBA', (w + 30, h + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(P)
    d.rectangle([18, 20, w + 18, h + 20], fill=(0, 0, 0, 110))
    d.rectangle([0, 0, w, h], fill=(238, 234, 224, 255))
    if it.get('foto') and os.path.exists(it['foto']):
        P.paste(_foto(it['foto'], w - 30, ph), (15, 15))
    else:                                                   # silueta: nunca una cara real
        d.rectangle([15, 15, w - 15, 15 + ph], fill=(34, 38, 46, 255))
        M.silueta(d, w / 2, 15 + ph * 0.62, s * 1.15, col=(78, 84, 96))
        d.text((w / 2, 15 + ph - 22 * s), '?', font=F(FK, int(40 * s)), fill=(150, 156, 168), anchor='mm')
    return P


def tablero(img, u, D, p):
    """p: titulo, items [dict(nombre, sub, foto=ruta|None, x, y (0-1), t, rot)], hilos [(i, j, t)], zoom (1.0-1.15)."""
    al = fade(u, D, 0.3, 0.35)
    C = _corcho().copy().convert('RGBA'); d = ImageDraw.Draw(C)
    its = p['items']; pos = []
    for it in its:
        pos.append((it['x'] * W, it['y'] * H))
    # hilos debajo de las fotos (salen de la chincheta)
    HL = Image.new('RGBA', (W, H), (0, 0, 0, 0)); hd = ImageDraw.Draw(HL)
    for (i, j, t) in p.get('hilos', []):
        if u < t:
            continue
        k = ease((u - t) / 0.7)
        (ax, ay), (bx, by) = pos[i], pos[j]; ay -= 160; by -= 160
        n = 40; pts = []
        for q in range(n + 1):
            v = q / n * k
            x = ax + (bx - ax) * v; y = ay + (by - ay) * v + math.sin(math.pi * v) * 38 * (1 - abs(0.5 - v) * 0.4)
            pts.append((x, y))
        hd.line(pts, fill=(0, 0, 0, 120), width=6)
        hd.line([(x, y - 3) for x, y in pts], fill=(200, 22, 30, 255), width=4)
    for i, it in enumerate(its):
        t = it.get('t', 0.3 + i * 0.6)
        if u < t:
            continue
        k = ease_back(min(1, (u - t) / 0.45))
        P = _polaroid(it, it.get('s', 1.0)).rotate(it.get('rot', (-4, 3, -2, 5, -3)[i % 5]), expand=True, resample=Image.BICUBIC)
        sc = 1.25 - 0.25 * k
        P = P.resize((int(P.width * sc), int(P.height * sc)), Image.BILINEAR)
        if k < 1:
            P.putalpha(P.getchannel('A').point(lambda v: int(v * min(1, k * 1.5))))
        x, y = pos[i]
        C.alpha_composite(P, (int(x - P.width / 2), int(y - P.height / 2)))
        nm = it.get('nombre', '')
        if nm:
            n = int(len(nm) * min(1, max(0, (u - t - 0.35) / 0.5)))
            fz = F(FM, 34); d.text((x, y + 128), nm[:n], font=fz, fill=(25, 25, 28), anchor='mm')
            if it.get('sub') and u > t + 0.9:
                d.text((x, y + 166), it['sub'], font=F(FS, 26), fill=(240, 226, 200), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
    C.alpha_composite(HL)
    for i, it in enumerate(its):                            # chinchetas encima de todo
        if u >= it.get('t', 0.3 + i * 0.6):
            x, y = pos[i]; y -= 160
            d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(205, 28, 36), outline=(90, 6, 10), width=3)
            d.ellipse([x - 5, y - 7, x + 1, y - 1], fill=(255, 150, 150))
    if p.get('titulo'):
        a = ease(u / 0.4); fz = F(FK, 76)
        wt = tw(p['titulo'], fz)
        d.rectangle([60, 46 - 30 * (1 - a), 60 + wt + 60, 150 - 30 * (1 - a)], fill=(12, 12, 14, 235))
        d.text((90, 98 - 30 * (1 - a)), p['titulo'], font=fz, fill=YEL, anchor='lm')
    # cámara: acercamiento lento
    z = 1 + (p.get('zoom', 1.08) - 1) * ease(u / max(D, 0.1))
    cx, cy = p.get('foco', (0.5, 0.5)); cw, ch = W / z, H / z
    x0 = min(max(cx * W - cw / 2, 0), W - cw); y0 = min(max(cy * H - ch / 2, 0), H - ch)
    C = C.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
    if al < 1:
        return Image.blend(img.convert('RGB'), C.convert('RGB'), al)
    return C.convert('RGB')


# ------------------------------------------------------------------ documento
def documento(img, u, D, p):
    """p: tipo ('SENTENCIA'), ref ('Audiencia Nacional · 1994'), frase (cita literal con fuente), fuente,
    t_lec (s desde el inicio en que empieza a leerse), dur_lec, renglones (n), pos_frase (renglón)."""
    al = fade(u, D, 0.01, 0.35)
    L, d = capa()
    d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(150 * al)))
    k = ease(u / 0.5)
    w, h = 1180, 900; x = (W - w) // 2; y = 90 + int((1 - k) * 600)
    rot = -1.5 * (1 - k)
    Pp = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0)); pd = ImageDraw.Draw(Pp)
    pd.rectangle([22, 26, w + 22, h + 26], fill=(0, 0, 0, 120))
    pd.rectangle([0, 0, w, h], fill=(242, 238, 226, 255))
    rng = random.Random(5)
    for _ in range(1800):                                   # textura de papel
        xx, yy = rng.randint(0, w - 1), rng.randint(0, h - 1)
        pd.point((xx, yy), fill=(215, 208, 190, 255))
    pd.text((70, 70), p.get('tipo', 'SENTENCIA'), font=F(FK, 78), fill=(20, 20, 24))
    if p.get('ref'):
        pd.text((72, 170), p['ref'], font=F(FS, 34), fill=(90, 84, 76))
    pd.line([(70, 230), (w - 70, 230)], fill=(30, 30, 34), width=4)
    n = p.get('renglones', 9); pf = p.get('pos_frase', 4); yy = 280
    frase = p['frase']; fz = F(FM, 38)
    # partir la frase en líneas que quepan
    lin, cur = [], ''
    for pal in frase.split():
        if tw(cur + ' ' + pal, fz) > w - 160 and cur:
            lin.append(cur); cur = pal
        else:
            cur = (cur + ' ' + pal).strip()
    lin.append(cur)
    t_lec, dur = p.get('t_lec', 0.9), p.get('dur_lec', 3.0)
    lk = max(0.0, min(1.0, (u - t_lec) / dur))
    total = sum(tw(l_, fz) for l_ in lin); hecho = lk * total
    rr = random.Random(9); q = 0
    while q < n:
        if q == pf:
            for l_ in lin:
                wl = tw(l_, fz); parte = max(0, min(wl, hecho)); hecho -= wl
                if parte > 0:                                          # rotulador amarillo + subrayado rojo
                    pd.rectangle([74, yy - 6, 80 + parte, yy + 46], fill=(255, 222, 60, 255))
                    pd.line([(78, yy + 50), (80 + parte, yy + 50)], fill=(200, 24, 30), width=5)
                pd.text((80, yy), l_, font=fz, fill=(14, 14, 16))
                yy += 64
        else:
            lw = rr.randint(int((w - 160) * 0.55), w - 160)
            pd.rounded_rectangle([80, yy + 12, 80 + lw, yy + 30], radius=8, fill=(196, 190, 176))
            yy += 56
        q += 1
    if p.get('fuente'):
        pd.text((70, h - 60), 'Reconstrucción gráfica · ' + p['fuente'], font=F(FS, 26), fill=(120, 112, 100))
    if rot:
        Pp = Pp.rotate(rot, expand=True, resample=Image.BICUBIC)
    L.alpha_composite(Pp, (x, y))
    return pegar(img, L, al)


# ------------------------------------------------------------------ cifra
def cifra(img, u, D, p):
    """Cifra contada (dígitos de ancho fijo, sin baile) con golpe de escala al llegar. p: n, dur, sufijo, prefijo, pie, pie2, color, y, size."""
    al = fade(u, D, 0.15, 0.3)
    L, d = capa()
    d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(165 * al)))
    n = p['n']; dur = p.get('dur', 1.6); k = ease(min(1, u / dur)); v = int(round(n * k))
    pun = 1 + 0.12 * math.exp(-max(0, u - dur) / 0.12) if u >= dur else 1.0
    size = p.get('size', 300) * pun; fz = F(FK, size); col = p.get('color', YEL)
    fmt = (lambda x: f"{x:,}".replace(',', '.')) if p.get('sep', True) else str
    if p.get('desde') is not None:
        v = int(round(p['desde'] + (n - p['desde']) * k))
    s = p.get('prefijo', '') + fmt(v); full = p.get('prefijo', '') + fmt(n)
    cw = max(tw(c, fz) for c in '0123456789')
    anch = lambda t: sum(cw if c.isdigit() else tw(c, fz) for c in t)
    suf = p.get('sufijo', ''); fs2 = F(FK, size * 0.5)
    tot = anch(full) + (tw(suf, fs2) + 18 if suf else 0)
    x = (W - tot) / 2 + (anch(full) - anch(s)); yc = p.get('y', 250) + p.get('size', 300) * 0.62
    for c in s:
        wc = cw if c.isdigit() else tw(c, fz)
        d.text((x + wc / 2, yc), c, font=fz, fill=col + (255,), anchor='mm', stroke_width=10, stroke_fill=(0, 0, 0))
        x += wc
    if suf:
        d.text((x + 18, yc + size * 0.12), suf, font=fs2, fill=WHT + (255,), anchor='lm', stroke_width=8, stroke_fill=(0, 0, 0))
    yb = p.get('y', 250) + p.get('size', 300) * 1.32
    d.rounded_rectangle([W / 2 - 420, yb, W / 2 - 420 + 840 * k, yb + 14], radius=7, fill=col + (255,))
    if p.get('pie') and u > 0.5:
        texto(d, p['pie'], F(FK, 88), int(yb + 50), WHT, ancho_max=W - 240)
    if p.get('pie2') and u > 1.1:
        texto(d, p['pie2'], F(FS, 48), int(yb + 165), GRY, stroke=4, ancho_max=W - 240)
    return pegar(img, L, al)


M.ANIM.update(mapa_es=mapa_es, tablero=tablero, documento=documento, cifra=cifra)
M.CENTRALES |= {'mapa_es', 'tablero', 'documento', 'cifra'}
M.SIN_SUB |= {'tablero', 'documento', 'cifra'}
M.IMPACTO |= set()
