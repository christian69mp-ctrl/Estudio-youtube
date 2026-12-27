"""Rótulos propios del piloto «Murió por defender» (estilo HP: papel, tinta, lacre; sin amarillo ni sellos de caucho).
hp_mapa (Natural Earth 1:10 m, dominio público) · hp_negro · hp_siluetas · hp_curva · hp_tachas · hp_iconos · hp_mesa_carpetas."""
import os, math
import numpy as np
from PIL import Image, ImageDraw
import motor as M
import estilo_hp as S
import motor2_hp as M2

W, H = S.W, S.H
NE = os.path.join(os.path.dirname(os.path.abspath(S.__file__)), 'datos', 'natural_earth_10m.npz')
_NE = {}


def _anillos(clave):
    if clave not in _NE:
        z = np.load(NE); pts = z[clave + '_pts']; idx = list(z[clave + '_idx']) + [len(pts)]
        rs = [pts[idx[i]:idx[i + 1]] for i in range(len(idx) - 1)]
        bb = np.array([[r[:, 0].min(), r[:, 1].min(), r[:, 0].max(), r[:, 1].max()] if len(r) else [0, 0, 0, 0] for r in rs])
        _NE[clave] = (rs, bb)
    return _NE[clave]


def _vista(v0, v1, k):
    """Interpola dos cajas (lon0, lat0, lon1, lat1) en escala logarítmica."""
    c0 = ((v0[0] + v0[2]) / 2, (v0[1] + v0[3]) / 2); c1 = ((v1[0] + v1[2]) / 2, (v1[1] + v1[3]) / 2)
    s0 = max(v0[2] - v0[0], (v0[3] - v0[1]) * 1.6); s1 = max(v1[2] - v1[0], (v1[3] - v1[1]) * 1.6)
    s = math.exp(math.log(s0) + (math.log(s1) - math.log(s0)) * k)
    return c0[0] + (c1[0] - c0[0]) * k, c0[1] + (c1[1] - c0[1]) * k, s


def mapa(img, u, D, p):
    """p: vistas=[caja0, caja1], pins=[(lon, lat, texto)], titulo, linea (une los pins en orden)."""
    vs = p['vistas']; k = M.ease(S.cl(u / max(D * 0.62, 0.4)))
    cx, cy, span = _vista(vs[0], vs[-1], k); cosl = math.cos(math.radians(cy))
    esc = W / (span * cosl)
    P = lambda lon, lat: (W / 2 + (lon - cx) * cosl * esc, H / 2 - (lat - cy) * esc)
    hoja = S.textura_papel(W, H, (168, 156, 134), 71).convert('RGB'); d = ImageDraw.Draw(hoja)
    lon0 = cx - W / 2 / (cosl * esc); lon1 = cx + W / 2 / (cosl * esc); lat0 = cy - H / 2 / esc; lat1 = cy + H / 2 / esc
    for clave, relleno, w in (('land', S.PAPEL, 4), ('islas', S.PAPEL, 3)):
        rs, bb = _anillos(clave)
        sel = np.where((bb[:, 2] >= lon0) & (bb[:, 0] <= lon1) & (bb[:, 3] >= lat0) & (bb[:, 1] <= lat1))[0]
        for i in sel:
            r = rs[i]
            if len(r) < 3:
                continue
            m = (lon1 - lon0) * 0.3
            c = np.column_stack([np.clip(r[:, 0], lon0 - m, lon1 + m), np.clip(r[:, 1], lat0 - m, lat1 + m)])
            dif = np.any(np.abs(np.diff(c, axis=0)) > 1e-9, axis=1); c = np.vstack([c[:1], c[1:][dif]])
            if len(c) < 3:
                continue
            paso = max(1, int(len(c) / 6000))
            xy = [P(a, b) for a, b in c[::paso]]
            d.polygon(xy, fill=relleno, outline=S.TINTA, width=w)
    rs, bb = _anillos('fronteras')
    sel = np.where((bb[:, 2] >= lon0) & (bb[:, 0] <= lon1) & (bb[:, 3] >= lat0) & (bb[:, 1] <= lat1))[0]
    for i in sel:
        r = rs[i]
        if len(r) > 1:
            d.line([P(a, b) for a, b in r[::max(1, len(r) // 2000)]], fill=S.GRIS, width=2)
    L, dl = S.capa()
    pins = p.get('pins', [])
    if p.get('linea') and len(pins) > 1:
        kl = S.cl((u - D * 0.55) / 0.8)
        for (a1, b1, _), (a2, b2, _) in zip(pins, pins[1:]):
            x1, y1 = P(a1, b1); x2, y2 = P(a2, b2)
            dl.line([(x1, y1), (x1 + (x2 - x1) * kl, y1 + (y2 - y1) * kl)], fill=S.LACRE_V + (255,), width=6)
    for j, (lo, la, txt) in enumerate(pins):
        kp = M.ease_back(S.cl((u - D * 0.45 - j * 0.35) / 0.35))
        if kp <= 0:
            continue
        x, y = P(lo, la); r = 16 * kp
        dl.ellipse([x - r, y - r, x + r, y + r], fill=S.LACRE + (255,), outline=S.CARBON + (255,), width=3)
        ft = S.F(S.ELI, 40); tw_ = S.tw(txt, ft)
        tx = x + 28 if x + 28 + tw_ < W - 40 else x - 28 - tw_
        dl.rectangle([tx - 10, y - 30, tx + tw_ + 10, y + 26], fill=S.HUESO + (int(230 * kp),))
        dl.text((tx, y - 24), txt, font=ft, fill=S.TINTA + (int(255 * kp),))
    if p.get('titulo'):
        dl.text((110, 80), p['titulo'], font=S.F(S.CPB, 46), fill=S.TINTA + (255,))
        dl.line([(110, 140), (110 + S.tw(p['titulo'], S.F(S.CPB, 46)) * S.cl(u / 0.6), 140)], fill=S.LACRE_V + (255,), width=5)
    out = S.pegar(hoja, L)
    a = S.fade(u, D, 0.01, 0.3)
    return out if a >= 1 else Image.blend(img.convert('RGB'), out, a)


def negro(img, u, D, p):
    out = Image.new('RGB', (W, H), (8, 7, 6))
    if p.get('texto'):
        d = ImageDraw.Draw(out); k = M.ease(S.cl((u - 0.15) / 0.5))
        ft = S.ajustar(p['texto'], S.GAR, p.get('size', 150), W - 300); col = p.get('color', S.HUESO)
        d.text((W / 2, H / 2 + 14 * (1 - k)), p['texto'], font=ft, fill=tuple(int(c * k) for c in col), anchor='mm')
    a = S.fade(u, D, 0.01, 0.25)
    return out if a >= 1 else Image.blend(img.convert('RGB'), out, a)


def _hoja():
    return S.textura_papel(W, H, S.PAPEL, 83).convert('RGB')


def siluetas(img, u, D, p):
    """p: n, k (cuántas se encienden en lacre), grupo (encendidas juntas, en el centro), pie."""
    out = _hoja(); d = ImageDraw.Draw(out); n = p.get('n', 10); kk = p.get('k', 9)
    sep = 150; x0 = W / 2 - sep * (n - 1) / 2; y0 = 470
    on = list(range(n))[:kk] if not p.get('grupo') else list(range((n - kk) // 2, (n - kk) // 2 + kk))
    for i in range(n):
        x = x0 + i * sep; ki = M.ease_back(S.cl((u - 0.1 - i * 0.07) / 0.3))
        if ki <= 0:
            continue
        lit = i in on and u > 0.9 + on.index(i) * 0.12
        col = S.LACRE if lit else S.PAPEL2
        dy = 20 * (1 - ki)
        d.ellipse([x - 30, y0 - 150 + dy, x + 30, y0 - 90 + dy], fill=col, outline=S.TINTA, width=4)
        d.rounded_rectangle([x - 48, y0 - 80 + dy, x + 48, y0 + 120 + dy], 30, fill=col, outline=S.TINTA, width=4)
    if p.get('pie'):
        kp = S.cl((u - 1.6) / 0.5); ft = S.ajustar(p['pie'], S.CPB, 50, W - 200)
        d.text((W / 2, 740), p['pie'], font=ft, fill=tuple(int(c * kp + 232 * (1 - kp)) for c in S.TINTA), anchor='ma')
    a = S.fade(u, D, 0.01, 0.3)
    return out if a >= 1 else Image.blend(img.convert('RGB'), out, a)


def curva(img, u, D, p):
    """Esquema cualitativo (sin cifras): sube=False → a más testigos menos ayuda; sube=True → al revés."""
    out = _hoja(); d = ImageDraw.Draw(out)
    x0, y0, x1, y1 = 330, 260, 1590, 860
    d.line([(x0, y1), (x1, y1)], fill=S.TINTA, width=5); d.line([(x0, y1), (x0, y0)], fill=S.TINTA, width=5)
    d.text((x1, y1 + 24), p.get('eje_x', ''), font=S.F(S.ELI, 40), fill=S.TINTA, anchor='ra')
    d.text((x0 - 20, y0), p.get('eje_y', ''), font=S.F(S.ELI, 40), fill=S.TINTA, anchor='ra')
    k = M.ease(S.cl((u - 0.3) / 1.6)); n = 80; pts = []
    for i in range(int(n * k) + 1):
        f = i / n; v = 1 - (1 - math.exp(-3 * f)) / (1 - math.exp(-3)) if not p.get('sube') else (1 - math.exp(-3 * f)) / (1 - math.exp(-3))
        pts.append((x0 + 40 + f * (x1 - x0 - 80), y1 - 60 - v * (y1 - y0 - 120)))
    if len(pts) > 1:
        d.line(pts, fill=S.LACRE_V, width=10)
    d.text((W / 2, 110), p.get('titulo', ''), font=S.ajustar(p.get('titulo', ''), S.GAR, 90, W - 200), fill=S.TINTA, anchor='ma')
    a = S.fade(u, D, 0.01, 0.3)
    return out if a >= 1 else Image.blend(img.convert('RGB'), out, a)


def tachas(img, u, D, p):
    out = _hoja(); d = ImageDraw.Draw(out); its = p['items']; n = len(its)
    for i, s in enumerate(its):
        y = 260 + i * 220; ki = S.cl((u - 0.2 - i * 0.5) / 0.3)
        if ki <= 0:
            continue
        d.rectangle([420, y, 540, y + 120], outline=S.TINTA, width=6)
        d.text((600, y + 60), s, font=S.F(S.GAR, 96), fill=S.TINTA, anchor='lm')
        kx = S.cl((u - 0.5 - i * 0.5) / 0.25)
        if kx > 0:
            d.line([(430, y + 10), (430 + 100 * kx, y + 10 + 100 * kx)], fill=S.LACRE_V, width=14)
            d.line([(530, y + 10), (530 - 100 * kx, y + 10 + 100 * kx)], fill=S.LACRE_V, width=14)
    d.text((W / 2, 120), 'NINGUNO DE LOS DOS', font=S.F(S.CPB, 52), fill=S.TINTA, anchor='ma')
    a = S.fade(u, D, 0.01, 0.3)
    return out if a >= 1 else Image.blend(img.convert('RGB'), out, a)


def iconos(img, u, D, p):
    out = _hoja(); d = ImageDraw.Draw(out); its = p['items']; n = len(its); cw = 520
    for i, s in enumerate(its):
        ki = M.ease_back(S.cl((u - 0.2 - i * 0.6) / 0.35))
        if ki <= 0:
            continue
        x = W / 2 + (i - (n - 1) / 2) * (cw + 50); y = 540 + 30 * (1 - ki)
        d.rounded_rectangle([x - cw / 2, y - 230, x + cw / 2, y + 230], 18, fill=S.HUESO, outline=S.TINTA, width=5)
        d.text((x, y - 120), str(i + 1), font=S.F(S.GAR, 150), fill=S.LACRE, anchor='mm')
        for j, ln in enumerate(S._partir(s, S.F(S.GARB, 62), cw - 60)):
            d.text((x, y + 30 + j * 70), ln, font=S.F(S.GARB, 62), fill=S.TINTA, anchor='ma')
    d.text((W / 2, 110), 'LO QUE HACE LA GENTE, SEGÚN EL ESTUDIO', font=S.F(S.CPB, 48), fill=S.TINTA, anchor='ma')
    a = S.fade(u, D, 0.01, 0.3)
    return out if a >= 1 else Image.blend(img.convert('RGB'), out, a)


def carpetas(img, u, D, p):
    out = Image.new('RGB', (W, H), S.CARBON); d = ImageDraw.Draw(out)
    madera = S.textura_papel(W, H, (70, 52, 38), 91).convert('RGB'); out.paste(madera)
    d = ImageDraw.Draw(out); cs = p['carpetas']; n = len(cs)
    for i, s in enumerate(cs):
        ki = M.ease(S.cl((u - 0.2 - i * 0.45) / 0.35))
        if ki <= 0:
            continue
        x = W / 2 + (i - (n - 1) / 2) * 560; y = 560 - 120 * (1 - ki)
        car = S.textura_papel(480, 620, (196, 170, 120), 30 + i).convert('RGBA')
        dc = ImageDraw.Draw(car); dc.rectangle([0, 0, 479, 619], outline=S.TINTA, width=4)
        dc.text((240, 140), s.split(' · ')[0], font=S.ajustar(s.split(' · ')[0], S.GAR, 66, 420), fill=S.TINTA, anchor='mm')   # v6: «MAJADAHONDA» entero
        dc.text((240, 220), s.split(' · ')[-1], font=S.F(S.CPB, 54), fill=S.TINTA, anchor='mm')
        car = car.rotate((i - 1) * 3, expand=True, resample=Image.BICUBIC)
        out.paste(car, (int(x - car.width / 2), int(y - car.height / 2)), car)
        ks = M.ease_back(S.cl((u - 0.6 - i * 0.45) / 0.3))
        if ks > 0:
            r = 70 * ks; cy = y + 150
            d.ellipse([x - r, cy - r, x + r, cy + r], fill=S.LACRE, outline=(110, 20, 20), width=6)
            d.text((x, cy), 'HP', font=S.F(S.GAR, int(60 * ks) + 1), fill=S.HUESO, anchor='mm')
    if p.get('titulo'):
        d.text((W / 2, 90), p['titulo'], font=S.F(S.GAR, 96), fill=S.HUESO, anchor='ma')
    a = S.fade(u, D, 0.01, 0.3)
    return out if a >= 1 else Image.blend(img.convert('RGB'), out, a)


M.ANIM.update(hp_mapa=mapa, hp_negro=negro, hp_siluetas=siluetas, hp_curva=curva, hp_tachas=tachas, hp_iconos=iconos, hp_mesa_carpetas=carpetas)
M.CENTRALES |= {'hp_mapa', 'hp_negro', 'hp_siluetas', 'hp_curva', 'hp_tachas', 'hp_iconos', 'hp_mesa_carpetas'}
M2.QUIETOS |= {'hp_siluetas', 'hp_curva', 'hp_tachas', 'hp_iconos', 'hp_mesa_carpetas', 'hp_mapa'}


# ------------------------------------------------------------------ v2: documentos reales y mapas de calle (OSM)
from PIL import ImageFilter, ImageEnhance
import json as _js
MAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'MATERIAL')
_IMG = {}


def _img(ruta):
    if ruta not in _IMG:
        _IMG[ruta] = Image.open(ruta).convert('RGB')
    return _IMG[ruta]


def documento(img, u, D, p):
    """Captura REAL de un documento (página escaneada o web): inclinada 2-3°, sombra, foco en las líneas clave (resto a −55 %),
    subrayado de lacre que se dibuja y empuje de cámara. p: ruta, rects=[[x,y,w,h] en px de la imagen], ancho (px de la imagen que
    caben en pantalla), fuente (pie), giro, t_sub."""
    src = _img(p['ruta']); rs = p['rects']
    cx = sum(r[0] + r[2] / 2 for r in rs) / len(rs); cy = sum(r[1] + r[3] / 2 for r in rs) / len(rs)
    k = M.ease(S.cl(u / max(D, 0.5))); anch = p.get('ancho', 1500) / (1 + 0.07 * k)
    alto = anch * H / W * 0.86
    x0 = max(0, min(src.width - anch, cx - anch / 2)); y0 = max(0, min(src.height - alto, cy - alto / 2))
    caja = (int(x0), int(y0), int(x0 + anch), int(y0 + alto))
    pag = src.crop(caja)
    esc = (W * 0.86) / pag.width; pag = pag.resize((int(pag.width * esc), int(pag.height * esc)), Image.LANCZOS)
    ks = S.cl((u - 0.25) / 0.35)
    if ks > 0:                                      # foco: lo que no es la frase se oscurece y se desenfoca
        m = Image.new('L', pag.size, 0); dm = ImageDraw.Draw(m)
        for r in rs:
            dm.rectangle([(r[0] - x0) * esc - 14, (r[1] - y0) * esc - 10, (r[0] + r[2] - x0) * esc + 14, (r[1] + r[3] - y0) * esc + 10], fill=255)
        m = m.filter(ImageFilter.GaussianBlur(8))
        osc = ImageEnhance.Brightness(pag.filter(ImageFilter.GaussianBlur(1.4))).enhance(1 - 0.55 * ks)
        pag = Image.composite(pag, osc, m)
    dp = ImageDraw.Draw(pag); kl = S.cl((u - p.get('t_sub', 0.7)) / 0.45)
    if kl > 0:
        tot = sum(r[2] for r in rs); hecho = tot * kl
        for r in rs:
            l = min(r[2], max(0, hecho)); hecho -= r[2]
            if l > 0:
                y = (r[1] + r[3] - y0) * esc + 6
                dp.line([((r[0] - x0) * esc, y), ((r[0] - x0 + l) * esc, y)], fill=S.LACRE_V, width=max(4, int(5 * esc)))
    pag = S.BancoHP._grado(pag)
    fondo = S.textura_papel(W, H, (58, 44, 34), 97).convert('RGB')
    sombra = Image.new('L', (pag.width + 80, pag.height + 80), 0); ImageDraw.Draw(sombra).rectangle([40, 40, pag.width + 40, pag.height + 40], fill=170)
    sombra = sombra.filter(ImageFilter.GaussianBlur(18))
    g = p.get('giro', 2.2) * (1 - 0.4 * k)
    pr = pag.convert('RGBA').rotate(g, expand=True, resample=Image.BICUBIC); sr = sombra.rotate(g, expand=True)
    ox = (W - pr.width) // 2; oy = (H - pr.height) // 2 - 10
    fondo.paste((0, 0, 0), (ox - 20 + 18, oy - 20 + 24), sr.resize((pr.width + 40, pr.height + 40)))
    fondo.paste(pr, (ox, oy), pr)
    d = ImageDraw.Draw(fondo)
    d.rectangle([60, H - 92, 60 + S.tw(p['fuente'], S.F(S.CPB, 30)) + 40, H - 40], fill=S.HUESO)
    d.text((80, H - 66), p['fuente'], font=S.F(S.CPB, 30), fill=S.TINTA, anchor='lm')
    a = S.fade(u, D, 0.01, 0.2)
    return fondo if a >= 1 else Image.blend(img.convert('RGB'), fondo, a)


def calle(img, u, D, p):
    """Mapa de calle REAL (OpenStreetMap) con zoom continuo entre mosaicos y pin de lacre. p: base ('valencia'), zs=[z0, z1],
    zooms (disponibles), pin (texto), titulo."""
    Z = p['zs'][0] + (p['zs'][1] - p['zs'][0]) * M.ease(S.cl(u / max(D * 0.75, 0.5)))
    zm = max(z for z in p['zooms'] if z <= Z + 1e-6); s = 2 ** (Z - zm)
    meta = _js.load(open(os.path.join(MAT, 'osm', f"{p['base']}_z{zm}.json"))); mos = _img(os.path.join(MAT, 'osm', f"{p['base']}_z{zm}.png"))
    cw, ch = W / s, H / s; px, py = meta['px']
    x0 = max(0, min(mos.width - cw, px - cw / 2)); y0 = max(0, min(mos.height - ch, py - ch / 2))
    im = mos.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS if s < 1.5 else Image.BICUBIC)
    im = S.BancoHP._grado(ImageEnhance.Contrast(im).enhance(1.15))
    L, d = S.capa(); X = (px - x0) * s; Y = (py - y0) * s
    kp = M.ease_back(S.cl((u - D * 0.55) / 0.35))
    if kp > 0:
        r = 22 * kp; pul = 1 + 0.25 * math.sin(u * 6)
        d.ellipse([X - r * 2.2 * pul, Y - r * 2.2 * pul, X + r * 2.2 * pul, Y + r * 2.2 * pul], outline=S.LACRE_V + (200,), width=5)
        d.ellipse([X - r, Y - r, X + r, Y + r], fill=S.LACRE + (255,), outline=S.CARBON + (255,), width=3)
        ft = S.F(S.ELI, 40); t = p.get('pin', ''); tw_ = S.tw(t, ft)
        d.rectangle([X + 40, Y - 34, X + 60 + tw_, Y + 28], fill=S.HUESO + (int(235 * kp),)); d.text((X + 50, Y - 28), t, font=ft, fill=S.TINTA + (255,))
    if p.get('titulo'):
        ft = S.F(S.CPB, 44); d.rectangle([90, 70, 130 + S.tw(p['titulo'], ft), 140], fill=S.HUESO + (235,)); d.text((110, 80), p['titulo'], font=ft, fill=S.TINTA + (255,))
    d.text((W - 50, H - 36), '© OpenStreetMap contributors', font=S.F(S.CPB, 24), fill=S.HUESO + (230,), anchor='rs')
    out = S.pegar(im, L)
    a = S.fade(u, D, 0.01, 0.25)
    return out if a >= 1 else Image.blend(img.convert('RGB'), out, a)


M.ANIM.update(hp_documento=documento, hp_calle=calle)
M.CENTRALES |= {'hp_documento', 'hp_calle'}


# ------------------------------------------------------------------ v4: tarjeta final de créditos (regla de créditos, 3-5 s)
def creditos(img, u, D, p):
    out = Image.new('RGB', (W, H), S.CARBON); d = ImageDraw.Draw(out)
    k = M.ease(S.cl(u / 0.5))
    col = lambda c: tuple(int(x * k) for x in c)
    d.text((W / 2, 250), 'CRÉDITOS', font=S.F(S.GAR, 84), fill=col(S.HUESO), anchor='mm')
    d.line([(W / 2 - 160, 312), (W / 2 + 160, 312)], fill=col(S.LACRE_V), width=3)
    y = 400
    for tit, txt in p['lineas']:
        d.text((W / 2, y), tit, font=S.F(S.GARB, 34), fill=col(S.LACRE_V), anchor='mm')
        d.text((W / 2, y + 46), txt, font=S.F(S.GARB, 40), fill=col(S.HUESO), anchor='mm'); y += 128
    a = S.fade(u, D, 0.3, 0.4)
    return out if a >= 1 else Image.blend(img.convert('RGB'), out, a)


M.ANIM.update(hp_creditos=creditos)
M.CENTRALES |= {'hp_creditos'}


# ------------------------------------------------------------------ v5: norma de marca (logo visible como marca)
LOGO_PLANO = os.path.join(os.path.dirname(os.path.abspath(S.__file__)), 'hp3d', 'logo_hp.jpg')
_LC = {}


def logo_circ(px, aro=True):
    """Avatar del canal recortado en círculo con aro de lacre (mismo diseño en stinger, pantalla final y marca de agua)."""
    k = (px, aro)
    if k not in _LC:
        s = px * 4; im = Image.open(LOGO_PLANO).convert('RGB').resize((s, s), Image.LANCZOS)
        m = Image.new('L', (s, s), 0); ImageDraw.Draw(m).ellipse([0, 0, s - 1, s - 1], fill=255)
        out = Image.new('RGBA', (s, s), (0, 0, 0, 0)); out.paste(im, (0, 0), m)
        if aro:
            ImageDraw.Draw(out).ellipse([2, 2, s - 3, s - 3], outline=S.LACRE_V + (255,), width=max(6, s // 28))
        _LC[k] = out.resize((px, px), Image.LANCZOS)
    return _LC[k]


def stinger(img, u, D, p):
    """Stinger de logo (0,6-0,8 s) al entrar cada cartela: el sello aparece con rebote y se desvanece."""
    out = img.convert('RGB').copy()
    k = M.ease_back(S.cl(u / 0.28)); a = S.fade(u, D, 0.06, 0.22)
    px = int(420 * (0.75 + 0.25 * k)); lg = logo_circ(420).resize((px, px), Image.LANCZOS)
    fondo = Image.blend(out, Image.new('RGB', (W, H), S.CARBON), 0.75 * a)
    capa = Image.new('RGBA', (W, H), (0, 0, 0, 0)); capa.paste(lg, ((W - px) // 2, (H - px) // 2), lg)
    al = capa.split()[3].point(lambda v: int(v * a)); capa.putalpha(al)
    fondo.paste(capa, (0, 0), capa)
    return fondo


M.ANIM.update(hp_stinger=stinger)
M.CENTRALES |= {'hp_stinger'}
