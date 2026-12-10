"""Motor de montaje por código para Código Mafia (PIL + ffmpeg).

Escenas (fondos) y eventos (rótulos/animaciones) se anclan a frases del guion,
así que al cambiar la voz todo se recoloca solo.
"""
import math, random, os, subprocess, hashlib
from functools import lru_cache
import numpy as np
from PIL import ImageOps, Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS = 1920, 1080, 30
FB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FK = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
FS = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
FM = '/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf'
YEL = (255, 210, 0); RED = (228, 32, 42); GRN = (70, 255, 130); WHT = (246, 246, 246); GRY = (170, 176, 186)
BG = (9, 11, 15)


@lru_cache(None)
def F(path, size):
    return ImageFont.truetype(path, int(size))


def ease(t):
    t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3


def ease_back(t):
    t = max(0.0, min(1.0, t)); c = 1.7
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def fade(u, D, a=0.22, b=0.22):
    return max(0.0, min(1.0, u / a if a else 1, (D - u) / b if b else 1))


_MEDIDA = ImageDraw.Draw(Image.new('RGB', (4, 4)))


def tw(txt, font):
    return _MEDIDA.textlength(txt, font=font)


def texto(d, txt, font, y, fill, x=None, stroke=6, sombra=True, ancho_max=None, anchor_x='c'):
    if ancho_max and tw(txt, font) > ancho_max:
        font = F(font.path, font.size * ancho_max / tw(txt, font))
    w = tw(txt, font)
    if x is None:
        x = (W - w) / 2
    elif anchor_x == 'r':
        x = x - w
    if sombra:
        d.text((x + 5, y + 7), txt, font=font, fill=(0, 0, 0, 150))
    d.text((x, y), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))
    return w


def capa():
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); return L, ImageDraw.Draw(L)


def pegar(img, L, alpha=1.0):
    if alpha < 1:
        a = L.getchannel('A').point(lambda v: int(v * alpha)); L.putalpha(a)
    img.paste(L, (0, 0), L)
    return img


# ---------------------------------------------------------------- imágenes
class Banco:
    """Fotos (carpeta/NOMBRE.jpg, o varias carpetas) y clips (carpeta_clips/NOMBRE/f_0001.jpg + fps.txt)."""
    def __init__(self, carpeta, escala=1.32, clips=None, extra=()):
        self.cs = [carpeta] + list(extra); self.cache = {}; self.escala = escala
        self.clips = clips; self.ccache = {}; self.cmeta = {}

    def es_clip(self, nombre):
        return bool(self.clips) and os.path.isdir(os.path.join(self.clips, str(nombre)))

    @staticmethod
    def _grado(im):
        im = ImageEnhance.Contrast(im).enhance(1.12)
        im = ImageEnhance.Color(im).enhance(0.88)
        im = ImageEnhance.Brightness(im).enhance(0.92)
        a = np.asarray(im).astype(np.int16)
        lum = a.mean(axis=2, keepdims=True)
        sombra = np.clip((110 - lum) / 110, 0, 1)
        a = a + (sombra * np.array([-6, 2, 10])).astype(np.int16)
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

    def get(self, nombre):
        if nombre not in self.cache:
            ruta = next((os.path.join(c, nombre + '.jpg') for c in self.cs if os.path.exists(os.path.join(c, nombre + '.jpg'))), None)
            if ruta is None:
                raise FileNotFoundError(nombre)
            im = Image.open(ruta).convert('RGB')
            sw, sh = int(W * self.escala), int(H * self.escala)
            im = ImageOps.fit(im, (sw, sh), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
            self.cache[nombre] = self._grado(im)
        return self.cache[nombre]

    def meta(self, nombre):
        if nombre not in self.cmeta:
            d = os.path.join(self.clips, nombre)
            fs = sorted(f for f in os.listdir(d) if f.endswith('.jpg'))
            fps = float(open(os.path.join(d, 'fps.txt')).read()) if os.path.exists(os.path.join(d, 'fps.txt')) else 15.0
            self.cmeta[nombre] = (d, fs, fps)
        return self.cmeta[nombre]

    def duracion_clip(self, nombre):
        d, fs, fps = self.meta(nombre); return len(fs) / fps

    def frame(self, nombre, u):
        d, fs, fps = self.meta(nombre)
        n = len(fs); k = int(u * fps)
        k = k % (2 * n - 2) if n > 1 else 0        # ida y vuelta si el plano es más largo que el clip
        k = k if k < n else 2 * n - 2 - k
        key = (nombre, k)
        if key not in self.ccache:
            if len(self.ccache) > 120:
                self.ccache.clear()
            im = Image.open(os.path.join(d, fs[k])).convert('RGB')
            self.ccache[key] = self._grado(ImageOps.fit(im, (int(W * 1.08), int(H * 1.08)), Image.BILINEAR))
        return self.ccache[key]


def asignar(planos, pool, hueco=90.0, max_usos=3, avisos=None, afines=None, comodin=()):
    """Rellena planos con 'tema' y sin imagen eligiendo del pool [{'id','temas':[...]}]:
    nunca la misma en planos seguidos, ≥ `hueco` s entre usos, ≤ `max_usos` usos; prefiere la menos usada.
    Si el tema se agota, antes de relajar las reglas prueba temas `afines` ({tema: [temas]}) y piezas `comodin`
    (temas genéricos que encajan casi en cualquier frase: noche, ciudad…)."""
    afines = afines or {}
    usos = {}; ultimo = {}
    for p in planos:
        if p.get('img'):
            usos[p['img']] = usos.get(p['img'], 0) + 1; ultimo[p['img']] = p['t1']
    prev = None
    for p in planos:
        if p.get('img') or not p.get('tema'):
            prev = p.get('img') or prev; continue
        temas = p['tema'] if isinstance(p['tema'], (list, tuple)) else [p['tema']]
        ext = set(temas) | {a for t in temas for a in afines.get(t, [])}
        niveles = [[a['id'] for a in pool if set(temas) & set(a['temas'])],
                   [a['id'] for a in pool if ext & set(a['temas'])],
                   [a['id'] for a in pool if (ext | set(comodin)) & set(a['temas'])]]
        niveles = [n for n in niveles if n] or [[a['id'] for a in pool]]

        def ok(i, gap, mx):
            return i != prev and p['t0'] - ultimo.get(i, -1e9) >= gap and usos.get(i, 0) < mx
        el = []
        for gap, mx in ((hueco, max_usos), (hueco / 2, max_usos + 1), (20, 99), (0, 999)):
            for nv, cand in enumerate(niveles):
                el = [i for i in cand if ok(i, gap, mx)]
                if el:
                    break
            if el:
                break
        if gap < hueco and avisos is not None:
            avisos.append(f"{p['t0']:.1f}s tema {temas}: faltan imágenes (hueco relajado a {gap:.0f}s)")
        el.sort(key=lambda i: (usos.get(i, 0), ultimo.get(i, -1e9)))
        i = el[0]; p['img'] = i; usos[i] = usos.get(i, 0) + 1; ultimo[i] = p['t1']; prev = i
    return usos


CENTRALES = {'contador', 'sello', 'rotulo', 'cita', 'numero', 'sellos', 'tarjetas', 'iconos', 'esquema', 'encuesta', 'linea_det',
             'cronologia', 'lista', 'trofeo', 'gameover', 'capitulo', 'acceso', 'terminal', 'mapa', 'llamada', 'suscribir', 'logo',
             'mapa2', 'flujo', 'carrusel', 'avance', 'mapa3', 'ficha', 'evidencias'}
CONVIVEN = {('mapa', 'cita'), ('mapa2', 'cita'), ('mapa3', 'cita')}

MOVS = ['in', 'det', 'izq', 'out', 'det', 'der', 'in2', 'sube']


def ken_burns(src, u, D, mov, foco=(0.5, 0.5), seed=0):
    sw, sh = src.size
    q = min(max(u / max(D, 0.01), 0.0), 1.0)
    k = ease(q) * 0.6 + q * 0.4
    zmax = sw / W
    if mov == 'in':
        z = 1.04 + 0.16 * k
    elif mov == 'in2':
        z = 1.10 + 0.20 * k
    elif mov == 'out':
        z = 1.24 - 0.17 * k
    elif mov == 'det':
        z = 1.30 + 0.10 * k
        r = random.Random(seed); foco = (r.uniform(0.3, 0.7), r.uniform(0.35, 0.65))
    else:
        z = 1.18
    z = max(min(z, zmax), 1.0)
    cw, ch = sw / z, sh / z
    fx, fy = foco
    cx = fx * sw; cy = fy * sh
    if mov == 'izq':
        cx = sw * (0.62 - 0.24 * k)
    elif mov == 'der':
        cx = sw * (0.38 + 0.24 * k)
    elif mov == 'sube':
        cy = sh * (0.60 - 0.20 * k)
    # leve deriva "cámara en mano"
    cx += math.sin(u * 0.9 + seed) * 6; cy += math.cos(u * 0.7 + seed) * 4
    x0 = min(max(cx - cw / 2, 0), sw - cw); y0 = min(max(cy - ch / 2, 0), sh - ch)
    return src.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))


def oscurecer(img, f):
    return Image.blend(img, Image.new('RGB', img.size, (0, 0, 0)), f)


def whip(a, b, k, dirx=1):
    """Transición barrido con desenfoque de movimiento. k: 0→1."""
    off = int(W * 0.35 * (1 - ease(k)))
    m = Image.blend(a, b, ease(k))
    m = m.resize((W // 24, H), Image.BILINEAR).resize((W, H), Image.BILINEAR)
    m = m.transform((W, H), Image.AFFINE, (1, 0, -dirx * off * (1 if k > 0.5 else -1) * 0.3, 0, 1, 0))
    nit = 1 - abs(k - 0.5) * 2
    return Image.blend(Image.blend(a, b, ease(k)), m, 0.85 * nit)


# ---------------------------------------------------------------- España
SP = [(-9.3, 43.0), (-8.2, 43.7), (-7.0, 43.6), (-5.8, 43.6), (-4.5, 43.4), (-3.0, 43.4), (-1.8, 43.4), (-1.5, 43.0), (0.0, 42.7), (1.4, 42.5), (3.2, 42.4), (3.2, 41.9), (2.0, 41.3), (0.9, 41.0), (0.2, 40.2), (-0.3, 39.5), (0.2, 38.8), (-0.5, 38.3), (-0.8, 37.6), (-1.6, 37.3), (-2.1, 36.7), (-3.5, 36.7), (-4.7, 36.5), (-5.6, 36.0), (-6.3, 36.6), (-7.4, 37.2), (-7.5, 38.0), (-7.0, 38.9), (-7.5, 39.6), (-7.0, 40.2), (-6.9, 41.0), (-8.2, 42.0), (-8.9, 42.1), (-9.3, 43.0)]


def proj(lon, lat, cx, cy, s):
    return (cx + (lon + 3.7) * s, cy - (lat - 40.2) * s * 1.25)


# ---------------------------------------------------------------- animaciones (eventos)
def silueta(d, x, y, s, col=(38, 42, 50)):
    d.ellipse([x - 42 * s, y - 120 * s, x + 42 * s, y - 36 * s], fill=col)
    d.rounded_rectangle([x - 85 * s, y - 25 * s, x + 85 * s, y + 90 * s], radius=int(60 * s), fill=col)


def sello(img, u, D, p):
    txt = p['texto']; col = p.get('color', RED); y = p.get('y', 560); rot = p.get('rot', -7)
    a = ease(u / 0.22); sc = 2.2 - 1.2 * a
    ft = F(FK, p.get('size', 130)); w = int(tw(txt, ft))
    bw, bh = w + 120, int(ft.size * 1.75)
    st = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle([8, 8, bw - 8, bh - 8], radius=26, outline=col + (255,), width=18)
    sd.text((60, bh / 2 - ft.size * 0.62), txt, font=ft, fill=col + (255,))
    # textura gastada
    rng = random.Random(7)
    for _ in range(260):
        xx, yy = rng.randint(0, bw), rng.randint(0, bh); sd.point((xx, yy), fill=(0, 0, 0, 0))
    st = st.rotate(rot, expand=True, resample=Image.BICUBIC)
    st = st.resize((max(1, int(st.width * sc)), max(1, int(st.height * sc))), Image.BILINEAR)
    al = fade(u, D, 0.01, 0.3)
    if al < 1:
        st.putalpha(st.getchannel('A').point(lambda v: int(v * al)))
    img.paste(st, (int(p.get('x', W / 2) - st.width / 2), int(y - st.height / 2)), st)
    return img


def rotulo(img, u, D, p):
    L, d = capa()
    y = p.get('y', 380); st = p.get('stagger', 0.45)
    for i, ln in enumerate(p['lineas']):
        txt, col = (ln, WHT) if isinstance(ln, str) else ln
        k = (u - i * st) / 0.28
        if k <= 0:
            continue
        s = p.get('size', 120) * (0.6 + 0.4 * ease_back(k))
        ft = F(FK, s)
        hh = p.get('size', 120) * 1.12
        texto(d, txt, ft, y + i * hh + (p.get('size', 120) - s) / 2, col, ancho_max=W - 200, stroke=7)
    return pegar(img, L, fade(u, D, 0.01, 0.25))


def mapa(img, u, D, p):
    d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle([0, 0, W, H], fill=(6, 9, 14, int(225 * fade(u, D, 0.3, 0.3))))
    s0 = p.get('s', 120); s = s0 * (1 + p.get('zoom', 0.5) * ease(u / 4.5))
    foco = p.get('foco', (-3.7, 40.4))
    cx, cy = W / 2, H / 2 + 30
    fxp, fyp = proj(foco[0], foco[1], 0, 0, s); fx0, fy0 = proj(foco[0], foco[1], 0, 0, s0)
    cx -= (fxp - fx0) * 0.9; cy -= (fyp - fy0) * 0.9
    pts = [proj(lo, la, cx, cy, s) for lo, la in SP]
    d.polygon(pts, fill=(22, 30, 40, 255))
    d.line(pts, fill=(110, 140, 165, 255), width=4)
    prev = None
    for i, (lo, la, lab) in enumerate(p['puntos']):
        ti = 0.4 + i * p.get('stagger', 0.9)
        if u < ti:
            continue
        ex, ey = proj(lo, la, cx, cy, s)
        if prev and p.get('lineas'):
            k = ease((u - ti) / 0.6)
            d.line([prev, (prev[0] + (ex - prev[0]) * k, prev[1] + (ey - prev[1]) * k)], fill=RED + (255,), width=6)
        for r0 in range(3):
            r = ((u - ti) * 70 + r0 * 45) % 135
            d.ellipse([ex - r, ey - r, ex + r, ey + r], outline=RED + (int(255 * (1 - r / 135)),), width=5)
        d.ellipse([ex - 15, ey - 15, ex + 15, ey + 15], fill=RED + (255,))
        if lab:
            texto(d, lab, F(FK, 58), ey - 40, WHT, x=ex + 34, stroke=5)
        prev = (ex, ey)
    if p.get('titulo') and u > p.get('t_titulo', 1.6):
        a = ease((u - p.get('t_titulo', 1.6)) / 0.4)
        texto(d, p['titulo'], F(FK, 104), int(70 - 50 * (1 - a)), YEL, ancho_max=W - 200)
    return img


def terminal(img, u, D, p):
    d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle([0, 0, W, H], fill=(4, 8, 6, int(215 * fade(u, D, 0.2, 0.3))))
    x0, y0 = 170, int(H / 2 - 50 * len(p['lineas']))
    d.rounded_rectangle([x0 - 50, y0 - 90, W - x0 + 50, y0 + 100 * len(p['lineas']) + 40], radius=18, outline=(40, 120, 70, 255), width=3, fill=(0, 0, 0, 170))
    for c, k in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([x0 - 20 + c * 36, y0 - 65, x0 + 2 + c * 36, y0 - 43], fill=k + (255,))
    t = 0.0
    for i, ln in enumerate(p['lineas']):
        n = int(max(0, u - t) * p.get('cps', 38))
        col = RED if ln.startswith('!') else GRN
        txt = ln.lstrip('!')
        d.text((x0, y0 + i * 100), txt[:n], font=F(FM, 64), fill=col + (255,))
        if 0 < n < len(txt) or (n >= len(txt) and i == len(p['lineas']) - 1):
            if int(u * 3) % 2 == 0:
                cxp = x0 + tw(txt[:n], F(FM, 64)) + 8
                d.rectangle([cxp, y0 + i * 100 + 8, cxp + 32, y0 + i * 100 + 72], fill=GRN + (255,))
        t += len(txt) / p.get('cps', 38) + 0.25
        if n < len(txt):
            break
    return img


def contador(img, u, D, p):
    L, d = capa()
    n = p['n'] * ease(u / p.get('dur', 1.4))
    s = f"{int(round(n)):,}".replace(',', '.') + p.get('sufijo', '')
    texto(d, s, F(FK, p.get('size', 300)), p.get('y', 230), p.get('color', YEL), stroke=10)
    if p.get('pie') and u > 0.5:
        texto(d, p['pie'], F(FK, 92), p.get('y', 230) + p.get('size', 300) * 1.12, WHT, ancho_max=W - 240)
    if p.get('pie2') and u > 1.2:
        texto(d, p['pie2'], F(FS, 50), p.get('y', 230) + p.get('size', 300) * 1.12 + 120, GRY, stroke=4)
    return pegar(img, L, fade(u, D, 0.15, 0.25))


def tarjetas(img, u, D, p):
    L, d = capa()
    items = p['items']; n = len(items); cw, ch = 440, 560; gap = 60
    x0 = (W - (n * cw + (n - 1) * gap)) / 2; y0 = 230
    for i, (rol, estado) in enumerate(items):
        ti = p['tiempos'][i] if 'tiempos' in p else i * p.get('stagger', 0.9)
        if u < ti:
            continue
        k = ease((u - ti) / 0.35)
        x = x0 + i * (cw + gap); y = y0 + 80 * (1 - k)
        tis = p.get('tiempos', [])
        activo = tis and i == max([j for j, tj in enumerate(tis) if tj <= u] or [0])
        if activo:
            y -= 18 * (0.5 + 0.5 * math.sin(u * 5))
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=24, fill=(16, 19, 25, int(235 * k)), outline=(YEL if activo else (80, 88, 100)) + (int(255 * k),), width=8 if activo else 3)
        silueta(d, x + cw / 2, y + 260, 1.35)
        d.text((x + cw / 2, y + 418), '?', font=F(FK, 70), fill=(90, 96, 108, 255), anchor='mm')
        texto(d, rol, F(FK, 64), y + 460, WHT, x=x + (cw - min(tw(rol, F(FK, 64)), cw - 40)) / 2, ancho_max=cw - 40, stroke=4)
        if u > ti + 0.45 and estado:
            sk = ease((u - ti - 0.45) / 0.18); sc = 1.8 - 0.8 * sk
            ft = F(FK, int(64 * sc)); w = tw(estado, ft)
            d.rounded_rectangle([x + cw / 2 - w / 2 - 22, y + 96 - 50 * sc, x + cw / 2 + w / 2 + 22, y + 96 + 50 * sc], radius=12, outline=RED + (255,), width=8)
            d.text((x + cw / 2, y + 96), estado, font=ft, fill=RED + (255,), anchor='mm')
    return pegar(img, L, fade(u, D, 0.01, 0.3))


def candado(img, u, D, p, abs_t=None):
    """Icono persistente de bucle abierto (esquina superior derecha)."""
    L, d = capa()
    k = ease(u / 0.5)
    abre = p.get('abre')  # tiempo relativo en el que se abre
    abierto = abre is not None and u >= abre
    x, y = W - 360, p.get('y', 50)
    pul = 1 + 0.06 * math.sin(u * 4) if not abierto else 1
    d.rounded_rectangle([x, y, x + 310, y + 96], radius=48, fill=(0, 0, 0, int(170 * k)), outline=(YEL if not abierto else GRN) + (int(255 * k),), width=4)
    lx, ly = x + 52, y + 50
    shift = -18 if abierto else 0
    d.arc([lx - 18, ly - 44 + shift, lx + 18, ly - 4 + shift], 180, 360, fill=WHT + (int(255 * k),), width=7)
    d.line([lx - 18, ly - 24 + shift, lx - 18, ly - 6], fill=WHT + (int(255 * k),), width=7)
    if not abierto:
        d.line([lx + 18, ly - 24, lx + 18, ly - 6], fill=WHT + (int(255 * k),), width=7)
    d.rounded_rectangle([lx - 28 * pul, ly - 8, lx + 28 * pul, ly + 32], radius=7, fill=(YEL if not abierto else GRN) + (int(255 * k),))
    txt = p.get('texto', 'PUERTO'); fz = F(FK, 48)
    if tw(txt, fz) > 200:
        fz = F(FK, 48 * 200 / tw(txt, fz))
    d.text((x + 100, y + 22 + (48 - fz.size) // 2), txt, font=fz, fill=WHT + (int(255 * k),))
    return pegar(img, L, fade(u, D, 0.01, 0.6))


def suscribir(img, u, D, p):
    L, d = capa()
    k = ease_back(u / 0.45)
    x = W - 640; y = H - 330 + 200 * (1 - k)
    clic = 1.3
    hecho = u > clic
    col = (60, 60, 64) if hecho else (204, 0, 0)
    d.rounded_rectangle([x, y, x + 470, y + 120], radius=60, fill=col + (255,))
    d.text((x + 235, y + 60), 'SUSCRITO' if hecho else 'SUSCRIBIRSE', font=F(FK, 52), fill=WHT + (255,), anchor='mm')
    # campana
    bx, by = x + 545, y + 60
    ang = math.sin((u - clic - 0.4) * 22) * 18 * max(0, 1 - (u - clic - 0.4) / 1.2) if u > clic + 0.4 else 0
    bell = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); bd = ImageDraw.Draw(bell)
    bd.ellipse([0, 0, 139, 139], fill=(30, 30, 34, 255))
    bd.pieslice([35, 28, 105, 110], 180, 360, fill=WHT + (255,)); bd.rectangle([35, 68, 105, 96], fill=WHT + (255,))
    bd.rectangle([27, 92, 113, 102], fill=WHT + (255,)); bd.ellipse([60, 102, 80, 118], fill=WHT + (255,))
    bell = bell.rotate(ang, resample=Image.BICUBIC)
    L.paste(bell, (int(bx - 70), int(y - 10)), bell)
    # cursor
    if 0.5 < u < clic + 0.9:
        cu = ease((u - 0.5) / 0.7)
        cx = x + 600 - 330 * cu; cy = y + 260 - 170 * cu
        if hecho:
            cx, cy = x + 270, y + 90
        pr = 0.8 if clic < u < clic + 0.12 else 1
        pts = [(cx, cy), (cx, cy + 62 * pr), (cx + 16 * pr, cy + 48 * pr), (cx + 30 * pr, cy + 76 * pr), (cx + 42 * pr, cy + 70 * pr), (cx + 28 * pr, cy + 43 * pr), (cx + 48 * pr, cy + 43 * pr)]
        d.polygon(pts, fill=WHT + (255,), outline=(0, 0, 0, 255))
    return pegar(img, L, fade(u, D, 0.01, 0.35))


def esquema(img, u, D, p):
    L, d = capa()
    d.rectangle([0, 0, W, H], fill=(5, 8, 14, 170))
    bx = [(260, 'JUZGADOS'), (W - 760, p.get('der', 'ADMINISTRACIONES'))]
    for i, (x, lab) in enumerate(bx):
        k = ease((u - i * 0.35) / 0.4)
        d.rounded_rectangle([x, 430, x + 500, 610], radius=22, fill=(18, 26, 38, int(240 * k)), outline=(90, 150, 220, int(255 * k)), width=4)
        d.text((x + 250, 520), lab, font=F(FK, 42), fill=WHT + (int(255 * k),), anchor='mm')
    if u > 0.8:
        for j in range(9):
            ph = ((u * 0.6 + j / 9) % 1)
            xx = 760 + ph * (W - 760 - 760); yy = 490 if j % 2 == 0 else 550
            if j % 2:
                xx = W - 760 - ph * (W - 1520)
            d.ellipse([xx - 9, yy - 9, xx + 9, yy + 9], fill=(120, 190, 255, 255))
    a = ease((u - 0.3) / 0.4)
    texto(d, p.get('titulo', 'PUNTO NEUTRO JUDICIAL'), F(FK, 96), 220 - 30 * (1 - a), YEL, ancho_max=W - 200)
    if u > 1.4 and p.get('pie'):
        texto(d, p['pie'], F(FS, 50), 720, GRY, stroke=4)
    if p.get('intruso') and u > p['intruso']:
        k = ease((u - p['intruso']) / 0.3)
        texto(d, '¡ACCESO!', F(FK, 90), 820 + 30 * (1 - k), RED)
    return pegar(img, L, fade(u, D, 0.2, 0.3))


def iconos(img, u, D, p):
    L, d = capa()
    d.rectangle([0, 0, W, H], fill=(5, 7, 10, 150))
    items = p.get('items', ['NOMBRE', 'DIRECCIÓN', 'DNI', 'TELÉFONO', 'BANCO'])
    n = len(items); cw = 300; gap = 40; x0 = (W - (n * cw + (n - 1) * gap)) / 2
    for i, it in enumerate(items):
        k = ease_back((u - i * p.get('stagger', 0.55)) / 0.35)
        if k <= 0:
            continue
        x = x0 + i * (cw + gap); y = 380
        d.rounded_rectangle([x, y + 40 * (1 - k), x + cw, y + 220 + 40 * (1 - k)], radius=20, fill=(20, 24, 32, 240), outline=(200, 205, 215, 255), width=3)
        # mini icono: tarjeta genérica
        d.rounded_rectangle([x + 95, y + 40, x + 205, y + 110], radius=8, outline=YEL + (255,), width=5)
        d.line([x + 110, y + 62, x + 190, y + 62], fill=YEL + (255,), width=5); d.line([x + 110, y + 84, x + 165, y + 84], fill=YEL + (255,), width=5)
        d.text((x + cw / 2, y + 168), it, font=F(FK, 40), fill=WHT + (255,), anchor='mm')
    img = pegar(img, L, fade(u, D, 0.15, 0.3))
    if p.get('sello') and u > p['sello']:
        img = sello(img, u - p['sello'], D - p['sello'], {'texto': p.get('sello_txt', 'SE VENDEN'), 'y': 760, 'size': 120})
    return img


def linea_det(img, u, D, p):
    L, d = capa()
    d.rectangle([0, 0, W, H], fill=(5, 7, 10, 160))
    hitos = p['hitos']; n = len(hitos)
    x0, x1, y = 180, W - 180, 560
    k = ease(u / 1.0)
    d.line([x0, y, x0 + (x1 - x0) * k, y], fill=(200, 205, 215, 255), width=6)
    for i, (a, b) in enumerate(hitos):
        ti = 0.4 + i * p.get('stagger', 0.55)
        if u < ti:
            continue
        kk = ease_back((u - ti) / 0.3)
        x = x0 + (x1 - x0) * (i + 0.5) / n
        r = 22 * kk
        d.ellipse([x - r, y - r, x + r, y + r], fill=RED + (255,))
        up = i % 2 == 0
        d.text((x, y - 70 if up else y + 70), a, font=F(FK, 54), fill=WHT + (255,), anchor='mm')
        d.text((x, y - 130 if up else y + 125), b, font=F(FS, 34), fill=GRY + (255,), anchor='mm')
    if p.get('titulo'):
        texto(d, p['titulo'], F(FK, 92), 170, YEL, ancho_max=W - 200)
    return pegar(img, L, fade(u, D, 0.2, 0.3))


def encuesta(img, u, D, p):
    L, d = capa()
    d.rectangle([0, 0, W, H], fill=(5, 7, 10, 175))
    texto(d, p.get('titulo', 'TU OPINIÓN'), F(FK, 80), 150, YEL, ancho_max=W - 200)
    for i, (le, tx) in enumerate(p['ops']):
        k = ease_back((u - 0.4 - i * 0.6) / 0.35)
        if k <= 0:
            continue
        y = 330 + i * 230; x = 220 + 120 * (1 - k)
        d.rounded_rectangle([x, y, W - 220, y + 190], radius=26, fill=(20, 24, 32, 245), outline=((80, 160, 255) if i == 0 else RED) + (255,), width=5)
        d.ellipse([x + 35, y + 40, x + 145, y + 150], fill=((80, 160, 255) if i == 0 else RED) + (255,))
        d.text((x + 90, y + 95), le, font=F(FK, 70), fill=WHT + (255,), anchor='mm')
        ft = F(FK, 56)
        if tw(tx, ft) > W - 220 - x - 230:
            ft = F(FK, 56 * (W - 220 - x - 230) / tw(tx, ft))
        d.text((x + 190, y + 95), tx, font=ft, fill=WHT + (255,), anchor='lm')
    if u > 1.8:
        texto(d, '👇 ' if False else 'DÉJAMELO EN LOS COMENTARIOS', F(FK, 60), 820, WHT)
    return pegar(img, L, fade(u, D, 0.2, 0.3))


def nombre(img, u, D, p):
    L, d = capa()
    k = ease(u / 0.4)
    x = 110 - 600 * (1 - k); y = H - 360
    w = max(tw(p['nombre'], F(FK, 66)), tw(p.get('cargo', ''), F(FS, 40))) + 80
    d.rectangle([x, y, x + 14, y + 170], fill=YEL + (255,))
    d.rectangle([x + 14, y, x + 14 + w, y + 100], fill=(10, 12, 16, 235))
    d.text((x + 50, y + 50), p['nombre'], font=F(FK, 66), fill=WHT + (255,), anchor='lm')
    if p.get('cargo'):
        d.rectangle([x + 14, y + 100, x + 14 + w, y + 170], fill=(YEL[0], YEL[1], YEL[2], 235))
        d.text((x + 50, y + 135), p['cargo'], font=F(FS, 40), fill=(10, 10, 10, 255), anchor='lm')
    return pegar(img, L, fade(u, D, 0.01, 0.3))


def numero(img, u, D, p):
    L, d = capa()
    d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(150 * fade(u, D, 0.1, 0.4))))
    lat = 1 + 0.05 * max(0, math.sin(u * 2 * math.pi * 1.1)) ** 8
    s = p.get('size', 460) * lat * (0.7 + 0.3 * ease_back(u / 0.3))
    texto(d, p['n'], F(FK, s), H / 2 - s * 0.62 - 60, p.get('color', RED), stroke=12)
    if p.get('pie') and u > 0.6:
        texto(d, p['pie'], F(FK, 84), H / 2 + 230, WHT, ancho_max=W - 240)
    return pegar(img, L, fade(u, D, 0.01, 0.3))


def acceso(img, u, D, p):
    L, d = capa()
    d.rectangle([0, 0, W, H], fill=(3, 6, 10, 200))
    x0, y0 = 460, 150
    d.rounded_rectangle([x0, y0, W - x0, y0 + 560], radius=20, fill=(10, 16, 26, 245), outline=(70, 130, 200, 255), width=3)
    d.text((W / 2, y0 + 70), p.get('titulo', 'INTRANET · PUERTO'), font=F(FK, 54), fill=WHT + (255,), anchor='mm')
    d.text((x0 + 70, y0 + 160), 'usuario', font=F(FS, 34), fill=GRY + (255,))
    d.rounded_rectangle([x0 + 70, y0 + 205, W - x0 - 70, y0 + 270], radius=8, outline=(80, 90, 110, 255), width=3)
    n = int(max(0, u - 0.4) * 14); usr = '••••••••••'[:n]
    d.text((x0 + 95, y0 + 220), usr, font=F(FM, 40), fill=WHT + (255,))
    d.text((x0 + 70, y0 + 300), 'contraseña', font=F(FS, 34), fill=GRY + (255,))
    d.rounded_rectangle([x0 + 70, y0 + 345, W - x0 - 70, y0 + 410], radius=8, outline=(80, 90, 110, 255), width=3)
    d.text((x0 + 95, y0 + 360), '••••••••••••'[:max(0, int((u - 1.2) * 14))], font=F(FM, 40), fill=WHT + (255,))
    if u > 2.3:
        k = min(1, (u - 2.3) / 1.2)
        d.rounded_rectangle([x0 + 70, y0 + 450, x0 + 70 + (W - 2 * x0 - 140) * k, y0 + 500], radius=8, fill=GRN + (255,) if k >= 1 else (70, 130, 200, 255))
        if k >= 1:
            d.text((W / 2, y0 + 475), 'ACCESO CONCEDIDO', font=F(FK, 36), fill=(0, 0, 0, 255), anchor='mm')
    texto(d, p.get('aviso', 'SOSPECHA POLICIAL · NO PROBADO'), F(FK, 46), y0 + 610, YEL, stroke=4)
    return pegar(img, L, fade(u, D, 0.2, 0.3))


def cronologia(img, u, D, p):
    L, d = capa()
    d.rectangle([0, 0, W, H], fill=(5, 7, 10, 190))
    items = p['items']; n = len(items)
    y0 = (H - n * 130) / 2 - 40
    d.line([300, y0, 300, y0 + n * 130 - 70], fill=(70, 76, 88, 255), width=4)
    for i, (a, b) in enumerate(items):
        ti = p['tiempos'][i] if 'tiempos' in p else i * 1.2
        if u < ti:
            continue
        k = ease((u - ti) / 0.3); y = y0 + i * 130
        col = RED if i == n - 1 else YEL
        d.ellipse([288, y - 12, 312, y + 12], fill=col + (255,))
        d.text((350 + 40 * (1 - k), y), a, font=F(FK, 60), fill=col + (int(255 * k),), anchor='lm')
        d.text((350 + 40 * (1 - k) + tw(a, F(FK, 60)) + 30, y), b, font=F(FS, 54), fill=WHT + (int(255 * k),), anchor='lm')
    return pegar(img, L, fade(u, D, 0.2, 0.3))


def capitulo(img, u, D, p):
    L, d = capa()
    k = ease(u / 0.35)
    d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(120 * fade(u, D, 0.25, 0.4))))
    texto(d, p['num'], F(FK, 70), 380 - 30 * (1 - k), YEL, stroke=5)
    texto(d, p['titulo'], F(FK, 130), 470, WHT, ancho_max=W - 200, stroke=8)
    lw = 600 * k
    d.rectangle([W / 2 - lw / 2, 650, W / 2 + lw / 2, 658], fill=RED + (255,))
    return pegar(img, L, fade(u, D, 0.01, 0.4))


def etiqueta(img, u, D, p):
    L, d = capa()
    k = ease(u / 0.3); txt = p['texto']; ft = F(FK, 34)
    w = tw(txt, ft) + 64; x = 60 - 30 * (1 - k); y = 56
    d.rounded_rectangle([x, y, x + w, y + 62], radius=31, fill=(0, 0, 0, 185), outline=(255, 255, 255, 90), width=2)
    d.ellipse([x + 22, y + 24, x + 36, y + 38], fill=(p.get('color') or RED) + (255,))
    d.text((x + 46, y + 31), txt, font=ft, fill=WHT + (255,), anchor='lm')
    return pegar(img, L, fade(u, D, 0.01, 0.3) * k)


def recreacion(img, u, D, p):
    L, d = capa()
    txt = p.get('texto', 'RECREACIÓN'); ft = F(FS, 26)
    w = tw(txt, ft)
    d.text((W - 60 - w, H - 60), txt, font=ft, fill=(255, 255, 255, 150))
    return pegar(img, L, fade(u, D, 0.2, 0.2))


def pantalla_final(img, u, D, p):
    L, d = capa()
    d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(160 * ease(u / 0.8))))
    a = int(255 * ease(u / 0.8))
    # huecos para elementos de pantalla final (vídeo izquierda, suscribir derecha)
    d.rounded_rectangle([170, 330, 170 + 900, 330 + 506], radius=18, outline=(255, 255, 255, int(a * 0.6)), width=4)
    d.ellipse([1300, 380, 1300 + 400, 380 + 400], outline=(255, 255, 255, int(a * 0.6)), width=4)
    d.text((170 + 450, 270), 'SIGUIENTE CASO', font=F(FK, 60), fill=YEL + (a,), anchor='mm')
    d.text((1500, 850), 'SUSCRÍBETE', font=F(FK, 54), fill=WHT + (a,), anchor='mm')
    return pegar(img, L)


def cita(img, u, D, p):
    L, d = capa()
    d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(110 * fade(u, D, 0.15, 0.3))))
    y = p.get('y', 420)
    for i, ln in enumerate(p['lineas']):
        txt, col = (ln, WHT) if isinstance(ln, str) else ln
        k = ease_back((u - i * 0.25) / 0.3)
        if k <= 0:
            continue
        texto(d, txt, F(FK, p.get('size', 110) * (0.75 + 0.25 * k)), y + i * p.get('size', 110) * 1.15, col, ancho_max=W - 200, stroke=7)
    return pegar(img, L, fade(u, D, 0.01, 0.25))



# ---------------------------------------------------------------- nuevas animaciones (v2)
_LOGOS = {}


def logo(img, u, D, p):
    if p['ruta'] not in _LOGOS:
        _LOGOS[p['ruta']] = Image.open(p['ruta']).convert('RGBA')
    lg = _LOGOS[p['ruta']]
    d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(170 * fade(u, D, 0.15, 0.35))))
    k = ease_back(u / 0.4); sc = 2.4 - 1.4 * k if u < 0.4 else 1 + 0.02 * math.sin(u * 3)
    sz = int(470 * sc)
    l2 = lg.resize((sz, sz), Image.BILINEAR)
    cx, cy = W // 2, 430
    # aro giratorio
    L, dl = capa()
    for i in range(3):
        r = 280 + i * 22 + 10 * math.sin(u * 4 + i)
        a0 = (u * 120 * (1 if i % 2 else -1) + i * 60) % 360
        dl.arc([cx - r, cy - r, cx + r, cy + r], a0, a0 + 230, fill=(RED if i == 1 else YEL) + (200,), width=6)
    img = pegar(img, L, fade(u, D, 0.2, 0.35))
    if u < 0.35:   # glitch RGB
        off = int(30 * (1 - u / 0.35))
        r, g, b, a = l2.split()
        l2 = Image.merge('RGBA', (r.transform(l2.size, Image.AFFINE, (1, 0, off, 0, 1, 0)), g, b.transform(l2.size, Image.AFFINE, (1, 0, -off, 0, 1, 0)), a))
    al = fade(u, D, 0.01, 0.35)
    if al < 1:
        l2.putalpha(l2.getchannel('A').point(lambda v: int(v * al)))
    img.paste(l2, (cx - sz // 2, cy - sz // 2), l2)
    L, dl = capa()
    if u > 0.3:
        kk = ease((u - 0.3) / 0.35)
        texto(dl, 'CÓDIGO MAFIA', F(FK, 130), 760 + 40 * (1 - kk), WHT, stroke=8)
        lw = 700 * kk
        dl.rectangle([W / 2 - lw / 2, 920, W / 2 + lw / 2, 928], fill=RED + (255,))
    return pegar(img, L, al)


def sellos(img, u, D, p):
    for i, (txt, x, y, rot) in enumerate(p['items']):
        ti = i * p.get('stagger', 0.4)
        if u >= ti:
            img = sello(img, u - ti, D - ti, {'texto': txt, 'x': x, 'y': y, 'rot': rot, 'size': p.get('size', 110), 'color': p.get('color', RED)})
    return img


def lista(img, u, D, p):
    L, d = capa()
    d.rectangle([0, 0, W, H], fill=(5, 7, 10, 170))
    if p.get('titulo'):
        texto(d, p['titulo'], F(FK, 80), 150, YEL, ancho_max=W - 200)
    for i, (txt, ok) in enumerate(p['items']):
        ti = p['tiempos'][i] if 'tiempos' in p else i * 0.6
        if u < ti:
            continue
        k = ease_back((u - ti) / 0.3); y = 330 + i * 140; x = 520 - 80 * (1 - k)
        d.rounded_rectangle([x, y, x + 90, y + 90], radius=16, outline=WHT + (255,), width=5)
        if ok:
            d.line([(x + 18, y + 48), (x + 40, y + 70), (x + 76, y + 20)], fill=GRN + (255,), width=12)
        else:
            d.line([(x + 18, y + 18), (x + 72, y + 72)], fill=RED + (255,), width=12); d.line([(x + 72, y + 18), (x + 18, y + 72)], fill=RED + (255,), width=12)
        d.text((x + 130, y + 45), txt, font=F(FK, 64), fill=(WHT if ok else RED) + (255,), anchor='lm')
    return pegar(img, L, fade(u, D, 0.2, 0.3))


def trofeo(img, u, D, p):
    L, d = capa()
    d.rectangle([0, 0, W, H], fill=(0, 0, 0, 120))
    k = ease_back(u / 0.45); cx = W / 2; cy = 400 + 60 * (1 - k)
    oro = (235, 185, 40, 255); osc = (170, 120, 20, 255)
    s = 1.0 + 0.03 * math.sin(u * 5)
    d.pieslice([cx - 150 * s, cy - 230 * s, cx + 150 * s, cy + 70 * s], 0, 180, fill=oro)
    d.rectangle([cx - 150 * s, cy - 230 * s, cx + 150 * s, cy - 80 * s], fill=oro)
    d.arc([cx - 230 * s, cy - 200 * s, cx - 110 * s, cy - 40 * s], 90, 270, fill=oro, width=22)
    d.arc([cx + 110 * s, cy - 200 * s, cx + 230 * s, cy - 40 * s], 270, 90, fill=oro, width=22)
    d.rectangle([cx - 30 * s, cy + 60 * s, cx + 30 * s, cy + 140 * s], fill=osc)
    d.rectangle([cx - 120 * s, cy + 140 * s, cx + 120 * s, cy + 190 * s], fill=oro)
    for i in range(8):   # destellos
        ang = u * 1.5 + i * math.pi / 4; r = 300 + 20 * math.sin(u * 6 + i)
        x, y = cx + r * math.cos(ang), cy - 60 + r * math.sin(ang) * 0.6
        a = int(255 * abs(math.sin(u * 4 + i)))
        d.line([(x - 14, y), (x + 14, y)], fill=(255, 240, 150, a), width=4); d.line([(x, y - 14), (x, y + 14)], fill=(255, 240, 150, a), width=4)
    if u > 0.4:
        for i, ln in enumerate(p['lineas']):
            txt, col = (ln, WHT) if isinstance(ln, str) else ln
            texto(d, txt, F(FK, 86), 650 + i * 100, col, ancho_max=W - 200)
    return pegar(img, L, fade(u, D, 0.01, 0.3))


def gameover(img, u, D, p):
    L, d = capa()
    d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(200 * fade(u, D, 0.05, 0.3))))
    if int(u * 4) % 2 == 0 or u > 1.2:
        ft = F(FM, 210); txt = p.get('texto', 'GAME OVER')
        w = tw(txt, ft)
        d.text(((W - w) / 2 + 12, 330 + 12), txt, font=ft, fill=(80, 0, 0, 255))
        d.text(((W - w) / 2, 330), txt, font=ft, fill=RED + (255,))
    if u > 0.7 and p.get('pie'):
        texto(d, p['pie'], F(FM, 60), 640, WHT, stroke=0, sombra=False)
    return pegar(img, L)


def llamada(img, u, D, p):
    L, d = capa()
    k = ease_back(u / 0.22)
    txt = p['texto']; ft = F(FK, int(78 * (0.6 + 0.4 * k)))
    w = tw(txt, ft); lado = p.get('lado', 0)
    x = 150 if lado == 0 else W - 150 - w; y = p.get('y', 230)
    rot = Image.new('RGBA', (int(w + 80), 140), (0, 0, 0, 0)); rd = ImageDraw.Draw(rot)
    rd.rectangle([0, 10, w + 80, 130], fill=(YEL if p.get('color') != 'rojo' else RED) + (240,))
    rd.text((40, 70), txt, font=ft, fill=(10, 10, 10, 255) if p.get('color') != 'rojo' else WHT + (255,), anchor='lm')
    rot = rot.rotate(-4 if lado == 0 else 4, expand=True, resample=Image.BICUBIC)
    L.paste(rot, (int(x - 40), int(y)), rot)
    return pegar(img, L, fade(u, D, 0.01, 0.2))


# ---------------------------------------------------------------- ambiente animado por tipo de imagen
AMB = {'G1': 'policia', 'G16': 'policia', 'G3': 'fluor', 'G5': 'fluor', 'G13': 'fluor', 'G14': 'fluor', 'G15': 'fluor', 'G18': 'fluor',
       'G2': 'digital', 'G6': 'digital', 'G7': 'digital', 'G12': 'digital', 'G4': 'puerto', 'G17': 'puerto'}
_CACHE_AMB = {}


def _codigo_tira():
    if 'codigo' not in _CACHE_AMB:
        rng = random.Random(5); ft = F(FM, 26)
        tira = Image.new('RGBA', (W, H * 2), (0, 0, 0, 0)); dd = ImageDraw.Draw(tira)
        for c in range(0, W, 46):
            if rng.random() < 0.45:
                continue
            y0 = rng.randint(0, H * 2)
            for j in range(rng.randint(8, 30)):
                ch = rng.choice('01ABCDEF<>/#$%')
                a = max(20, 140 - j * 6)
                dd.text((c, (y0 + j * 30) % (H * 2)), ch, font=ft, fill=(80, 255, 140, a))
        _CACHE_AMB['codigo'] = tira
    return _CACHE_AMB['codigo']


def _niebla():
    if 'niebla' not in _CACHE_AMB:
        rng = np.random.default_rng(9)
        n = rng.random((27, 48)).astype(np.float32)
        im = Image.fromarray((n * 255).astype(np.uint8), 'L').resize((W * 2, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(40))
        a = im.point(lambda v: int(max(0, v - 90) * 0.55))
        fog = Image.new('RGBA', (W * 2, H), (200, 210, 225, 0)); fog.putalpha(a)
        _CACHE_AMB['niebla'] = fog
    return _CACHE_AMB['niebla']


def _particulas():
    if 'part' not in _CACHE_AMB:
        rng = random.Random(4)
        _CACHE_AMB['part'] = [(rng.random(), rng.random(), rng.uniform(0.01, 0.04), rng.uniform(1.5, 4), rng.random() * 6) for _ in range(55)]
    return _CACHE_AMB['part']


def ambiente(im, t, nombre):
    tipo = AMB.get(nombre)
    if tipo == 'policia':
        if 'pol' not in _CACHE_AMB:
            x = np.linspace(0, 1, W, dtype=np.float32)[None, :].repeat(H, 0)
            _CACHE_AMB['pol'] = (np.clip(1 - x * 1.6, 0, 1) ** 1.5, np.clip(x * 1.6 - 0.6, 0, 1) ** 1.5)
        f = (math.sin(t * 7) + 1) / 2; az, ro = _CACHE_AMB['pol']
        a = np.asarray(im).astype(np.float32)
        a += (az * 0.22 * f)[..., None] * (np.array([30, 80, 255], np.float32) - a) * 0.9
        a += (ro * 0.20 * (1 - f))[..., None] * (np.array([255, 30, 40], np.float32) - a) * 0.9
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    elif tipo == 'fluor':
        h = (int(t * 14) * 2654435761) % 1000 / 1000
        if h < 0.05:
            im = oscurecer(im, 0.35)
        elif h < 0.09:
            im = oscurecer(im, 0.15)
    elif tipo == 'digital':
        tira = _codigo_tira(); y = int(t * 90) % H
        im.paste(tira.crop((0, y, W, y + H)), (0, 0), tira.crop((0, y, W, y + H)))
        d = ImageDraw.Draw(im, 'RGBA'); yb = int((t * 260) % (H + 200)) - 100
        d.rectangle([0, yb, W, yb + 6], fill=(120, 255, 170, 40))
    elif tipo == 'puerto':
        fog = _niebla(); x = int(t * 25) % W
        im.paste(fog.crop((x, 0, x + W, H)), (0, 0), fog.crop((x, 0, x + W, H)))
    # polvo en suspensión (todas)
    d = ImageDraw.Draw(im, 'RGBA')
    for (px, py, v, r, ph) in _particulas():
        x = (px * W + math.sin(t * 0.3 + ph) * 40) % W; y = (py * H - t * v * H) % H
        a = int(70 + 60 * math.sin(t + ph))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, max(0, a)))
    return im


# ---------------------------------------------------------------- transiciones variadas
def tr_glitch(a, b, k):
    base = b if k > 0.5 else a
    amt = 1 - abs(k - 0.5) * 2
    out = base.copy(); rng = random.Random(int(k * 1000))
    for _ in range(int(18 * amt)):
        y = rng.randint(0, H - 60); hh = rng.randint(6, 60); dx = rng.randint(-120, 120)
        out.paste(base.crop((0, y, W, y + hh)), (dx, y))
    r, g, bb = out.split()
    r = r.transform(out.size, Image.AFFINE, (1, 0, int(20 * amt), 0, 1, 0))
    bb = bb.transform(out.size, Image.AFFINE, (1, 0, -int(20 * amt), 0, 1, 0))
    return Image.merge('RGB', (r, g, bb))


def tr_zoom(a, b, k):
    z = 1 + 0.35 * ease(k); cw, ch = W / z, H / z
    a2 = a.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
    z2 = 1.18 - 0.18 * ease(k); cw, ch = W / z2, H / z2
    b2 = b.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
    return Image.blend(a2, b2, ease(k))


def tr_flash(a, b, k):
    m = Image.blend(a, b, 1.0 if k > 0.5 else 0.0)
    return Image.blend(m, Image.new('RGB', (W, H), (255, 255, 255)), max(0, 1 - abs(k - 0.5) * 2) * 0.85)


# ---------------------------------------------------------------- animaciones v2 (vídeo Vulchan, 06/12/2026)
def _flecha(d, a, b, col, w=6, k=1.0, punta=18):
    """Línea de a→b dibujada hasta la fracción k, con punta."""
    x = a[0] + (b[0] - a[0]) * k; y = a[1] + (b[1] - a[1]) * k
    d.line([a, (x, y)], fill=col, width=w)
    if k > 0.05:
        ang = math.atan2(b[1] - a[1], b[0] - a[0])
        p1 = (x - punta * math.cos(ang - 0.45), y - punta * math.sin(ang - 0.45))
        p2 = (x - punta * math.cos(ang + 0.45), y - punta * math.sin(ang + 0.45))
        d.polygon([(x, y), p1, p2], fill=col)


def mapa2(img, u, D, p):
    """Mapa con cámara animada: arranca en España entera y viaja/acerca al foco; rutas que se dibujan con punto
    viajero; puntos que aparecen con rebote; flechas hacia el exterior con partículas.
    p: puntos [(lon, lat, etiqueta)], foco (lon,lat), zoom (multiplicador final), rutas [(i, j)], externos [(i, ang_grados, etiqueta)],
       titulo, t_titulo, stagger, cam (s de viaje)."""
    L, d = capa()
    al = fade(u, D, 0.35, 0.35)
    d.rectangle([0, 0, W, H], fill=(6, 9, 14, int(232 * al)))
    # retícula sutil
    for gx in range(0, W, 80):
        d.line([(gx, 0), (gx, H)], fill=(40, 60, 80, int(40 * al)), width=1)
    for gy in range(0, H, 80):
        d.line([(0, gy), (W, gy)], fill=(40, 60, 80, int(40 * al)), width=1)
    cam = ease(u / p.get('cam', 3.0))
    s0 = p.get('s', 62); s = s0 * (1 + (p.get('zoom', 2.0) - 1) * cam)
    fo = p.get('foco', (-3.7, 40.2))
    lon_c = -3.7 + (fo[0] + 3.7) * cam; lat_c = 40.2 + (fo[1] - 40.2) * cam
    cx = W / 2 - (lon_c + 3.7) * s; cy = H / 2 + 40 + (lat_c - 40.2) * s * 1.25
    pts = [proj(lo, la, cx, cy, s) for lo, la in SP]
    d.polygon(pts, fill=(24, 33, 44, int(255 * al)))
    d.line(pts, fill=(120, 155, 185, int(255 * al)), width=4)
    P = [proj(lo, la, cx, cy, s) for lo, la, _ in p['puntos']]
    st = p.get('stagger', 0.7); t0p = p.get('t_puntos', 0.6)
    for (i, j) in p.get('rutas', []):
        ti = t0p + max(i, j) * st + 0.2
        if u > ti:
            k = ease((u - ti) / 0.9)
            for q in range(24):          # trazo discontinuo
                a0, a1 = q / 24, (q + 0.55) / 24
                if a0 > k:
                    break
                a1 = min(a1, k)
                pa = (P[i][0] + (P[j][0] - P[i][0]) * a0, P[i][1] + (P[j][1] - P[i][1]) * a0)
                pb = (P[i][0] + (P[j][0] - P[i][0]) * a1, P[i][1] + (P[j][1] - P[i][1]) * a1)
                d.line([pa, pb], fill=YEL + (int(255 * al),), width=6)
            v = (u - ti) * 0.6 % 1
            if k >= 1:
                bx = P[i][0] + (P[j][0] - P[i][0]) * v; by = P[i][1] + (P[j][1] - P[i][1]) * v
                d.ellipse([bx - 11, by - 11, bx + 11, by + 11], fill=WHT + (int(255 * al),))
    for (i, ang, lab) in p.get('externos', []):
        ti = t0p + i * st + 0.4
        if u > ti:
            k = ease((u - ti) / 0.7); a = math.radians(ang)
            lg = p.get('largo', 560)
            fin = (P[i][0] + math.cos(a) * lg, P[i][1] - math.sin(a) * lg)
            _flecha(d, P[i], fin, RED + (int(255 * al),), w=7, k=k, punta=24)
            for m in range(3):
                v = ((u - ti) * 0.5 + m / 3) % 1
                bx = P[i][0] + (fin[0] - P[i][0]) * v * k; by = P[i][1] + (fin[1] - P[i][1]) * v * k
                d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=YEL + (int(255 * al),))
            if k > 0.6:
                fz = F(FK, 56); lx = min(fin[0] + 24, W - 40 - tw(lab, fz))
                texto(d, lab, fz, int(fin[1] - 34), WHT, x=int(lx), stroke=5)
    for i, (lo, la, lab) in enumerate(p['puntos']):
        ti = t0p + i * st
        if u < ti:
            continue
        ex, ey = P[i]; b = ease_back((u - ti) / 0.45)
        for r0 in range(3):
            r = ((u - ti) * 70 + r0 * 45) % 135
            d.ellipse([ex - r, ey - r, ex + r, ey + r], outline=RED + (int(255 * (1 - r / 135) * al),), width=5)
        rr = 16 * b
        d.ellipse([ex - rr, ey - rr, ex + rr, ey + rr], fill=RED + (int(255 * al),), outline=WHT + (int(255 * al),), width=3)
        if lab:
            fz = F(FK, int(56 * min(1, b)))
            if fz.size > 8:
                texto(d, lab, fz, int(ey - 44), WHT, x=int(ex + 30), stroke=5)
    if p.get('titulo') and u > p.get('t_titulo', 0.3):
        a = ease((u - p.get('t_titulo', 0.3)) / 0.4)
        texto(d, p['titulo'], F(FK, 100), int(60 - 40 * (1 - a)), YEL, ancho_max=W - 820)
    return pegar(img, L, 1.0)


def _icono(d, kind, x, y, r, col):
    """Iconos simples: persona, surtidor, edificio, banco, fantasma, euro."""
    if kind == 'persona':
        d.ellipse([x - r * .35, y - r * .9, x + r * .35, y - r * .2], fill=col)
        d.rounded_rectangle([x - r * .65, y - r * .1, x + r * .65, y + r * .8], radius=int(r * .4), fill=col)
    elif kind == 'surtidor':
        d.rounded_rectangle([x - r * .5, y - r * .8, x + r * .3, y + r * .8], radius=int(r * .12), fill=col)
        d.rectangle([x - r * .35, y - r * .6, x + r * .15, y - r * .2], fill=(20, 26, 34))
        d.line([(x + r * .3, y - r * .3), (x + r * .7, y - r * .1), (x + r * .7, y + r * .5)], fill=col, width=max(3, int(r * .12)))
    elif kind == 'edificio':
        d.rectangle([x - r * .7, y - r * .5, x + r * .7, y + r * .8], fill=col)
        d.polygon([(x - r * .85, y - r * .5), (x, y - r * .95), (x + r * .85, y - r * .5)], fill=col)
        for c in (-.45, -.15, .15, .45):
            d.rectangle([x + r * c - r * .07, y - r * .35, x + r * c + r * .07, y + r * .65], fill=(20, 26, 34))
    elif kind == 'fantasma':
        d.pieslice([x - r * .7, y - r * .9, x + r * .7, y + r * .5], 180, 360, fill=col)
        d.rectangle([x - r * .7, y - r * .2, x + r * .7, y + r * .5], fill=col)
        for c in (-.47, 0, .47):
            d.polygon([(x + r * c - r * .23, y + r * .5), (x + r * c, y + r * .85), (x + r * c + r * .23, y + r * .5)], fill=col)
        for c in (-.25, .25):
            d.ellipse([x + r * c - r * .12, y - r * .45, x + r * c + r * .12, y - r * .2], fill=(20, 26, 34))
    elif kind == 'empresa':
        d.rectangle([x - r * .6, y - r * .9, x + r * .6, y + r * .8], fill=col)
        for fy in (-.7, -.35, 0, .35):
            for fx in (-.3, .3):
                d.rectangle([x + r * fx - r * .12, y + r * fy, x + r * fx + r * .12, y + r * fy + r * .2], fill=(20, 26, 34))


def flujo(img, u, D, p):
    """Diagrama animado de flujo de dinero entre nodos.
    p: nodos [(etiqueta, icono)], pasos [(i, j, ficha, t)], fantasma (índice, t) → el nodo se desvanece y deja '?',
       vacio (índice, t, texto) → sello sobre el nodo, titulo."""
    L, d = capa()
    al = fade(u, D, 0.3, 0.35)
    d.rectangle([0, 0, W, H], fill=(6, 9, 14, int(210 * al)))
    n = len(p['nodos']); xs = [W * (i + 1) / (n + 1) for i in range(n)]; y = H / 2 + 40; r = 92
    fan = p.get('fantasma'); vac = p.get('vacio')
    for i, (lab, ico) in enumerate(p['nodos']):
        ti = 0.2 + i * 0.25
        if u < ti:
            continue
        b = ease_back((u - ti) / 0.4); a = al
        if fan and i == fan[0] and u > fan[1]:
            a = al * max(0.12, 1 - (u - fan[1]) / 0.8)
        x = xs[i]; rr = r * b
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(26, 34, 46, int(255 * a)), outline=(YEL if ico != 'fantasma' else GRY) + (int(255 * a),), width=5)
        _icono(d, ico, x, y, rr * .62, WHT + (int(255 * a),))
        texto(d, lab, F(FK, 46), int(y + r + 26), WHT if a > 0.5 else GRY, x=int(x - tw(lab, F(FK, 46)) / 2), stroke=4)
        if fan and i == fan[0] and u > fan[1] + 0.5:
            texto(d, '?', F(FK, 150), int(y - 95), RED, x=int(x - 40), stroke=6)
    for (i, j, ficha, t) in p['pasos']:
        if u < t:
            continue
        k = ease((u - t) / 1.0)
        a0 = (xs[i] + r * 1.05, y); a1 = (xs[j] - r * 1.05, y)
        _flecha(d, a0, a1, (120, 155, 185, int(255 * al)), w=6, k=1.0 if u > t + 1 else k, punta=20)
        if u < t + 1.4:
            bx = a0[0] + (a1[0] - a0[0]) * k; by = y - 150 - 40 * math.sin(math.pi * k)
            d.ellipse([bx - 50, by - 50, bx + 50, by + 50], fill=YEL + (int(255 * al),), outline=(0, 0, 0, int(255 * al)), width=4)
            fz = F(FK, 34)
            d.text((bx - tw(ficha, fz) / 2, by - 21), ficha, font=fz, fill=(0, 0, 0, int(255 * al)))
    if vac and u > vac[1]:
        k = ease_back((u - vac[1]) / 0.35); x = xs[vac[0]]
        fz = F(FK, int(64 * k))
        if fz.size > 8:
            w = tw(vac[2], fz)
            d.rounded_rectangle([x - w / 2 - 22, y - r - 120, x + w / 2 + 22, y - r - 30], radius=14, outline=RED + (255,), width=6)
            d.text((x - w / 2, y - r - 115), vac[2], font=fz, fill=RED + (255,))
    if p.get('titulo'):
        texto(d, p['titulo'], F(FK, 80), 70, YEL, ancho_max=W - 820)
    return pegar(img, L, 1.0)


def carrusel(img, u, D, p):
    """Tiovivo del fraude: países en círculo y una ficha de IVA que da vueltas sumando en cada parada.
    p: paises [..], titulo, ficha, contador_pie."""
    L, d = capa()
    al = fade(u, D, 0.3, 0.35)
    d.rectangle([0, 0, W, H], fill=(6, 9, 14, int(215 * al)))
    pa = p['paises']; n = len(pa); cx, cy, R = W / 2, H / 2 + 60, 330
    giro = u * 0.9
    for i, nom in enumerate(pa):
        ti = 0.15 * i
        if u < ti:
            continue
        b = ease_back((u - ti) / 0.4); ang = -math.pi / 2 + 2 * math.pi * i / n
        x = cx + R * math.cos(ang); y = cy + R * 0.55 * math.sin(ang)
        rr = 70 * b
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(26, 34, 46, int(255 * al)), outline=YEL + (int(255 * al),), width=5)
        fz = F(FK, 34)
        if b > 0.5:
            d.text((x - tw(nom, fz) / 2, y - 20), nom, font=fz, fill=WHT + (int(255 * al),))
    d.ellipse([cx - R, cy - R * 0.55, cx + R, cy + R * 0.55], outline=(120, 155, 185, int(140 * al)), width=3)
    if u > 0.6:
        ang = -math.pi / 2 + giro * 2 * math.pi / 3
        x = cx + R * math.cos(ang); y = cy + R * 0.55 * math.sin(ang)
        d.ellipse([x - 38, y - 38, x + 38, y + 38], fill=YEL + (int(255 * al),), outline=(0, 0, 0, int(255 * al)), width=4)
        fz = F(FK, 28); f = p.get('ficha', 'IVA')
        d.text((x - tw(f, fz) / 2, y - 17), f, font=fz, fill=(0, 0, 0, int(255 * al)))
        vueltas = int(max(0, (u - 0.6)) * 0.9 * n / 3)
        txt = f"+{vueltas} × IVA"
        texto(d, txt, F(FK, 90), int(cy - 50), RED, stroke=6)
    if p.get('titulo'):
        texto(d, p['titulo'], F(FK, 84), 60, YEL, ancho_max=W - 820)
    return pegar(img, L, 1.0)


def progreso(img, u, D, p):
    """Barra de capítulos (abajo): muestra en qué capítulo estamos y cuánto queda. p: caps [..], actual (índice)."""
    L, d = capa()
    al = fade(u, D, 0.3, 0.5)
    caps = p['caps']; n = len(caps); x0, x1, y = 120, W - 120, H - 70; gap = 8
    w = (x1 - x0 - gap * (n - 1)) / n
    for i, c in enumerate(caps):
        xa = x0 + i * (w + gap)
        col = YEL if i == p['actual'] else ((200, 200, 200) if i < p['actual'] else (70, 78, 90))
        d.rounded_rectangle([xa, y, xa + w, y + 12], radius=6, fill=col + (int(235 * al),))
        if i == p['actual']:
            fz = F(FB, 30)
            d.text((xa + w / 2 - tw(c, fz) / 2, y - 44), c, font=fz, fill=WHT + (int(255 * al),), stroke_width=3, stroke_fill=(0, 0, 0, int(255 * al)))
    return pegar(img, L, 1.0)


def avance(img, u, D, p):
    """«En este vídeo»: lista rápida de lo que viene (retención). p: items [..], titulo, stagger."""
    L, d = capa()
    al = fade(u, D, 0.25, 0.35)
    st = p.get('stagger', 0.55)
    texto(d, p.get('titulo', 'EN ESTE VÍDEO'), F(FK, 60), 150, YEL)
    for i, it in enumerate(p['items']):
        ti = 0.2 + i * st
        if u < ti:
            continue
        k = ease((u - ti) / 0.35); y = 260 + i * 120
        x = 260 - 120 * (1 - k)
        d.rounded_rectangle([x, y, W - 260, y + 96], radius=16, fill=(0, 0, 0, int(185 * al * k)), outline=YEL + (int(220 * al * k),), width=3)
        d.text((x + 34, y + 22), f'{i + 1}', font=F(FK, 50), fill=YEL + (int(255 * al * k),))
        d.text((x + 100, y + 24), it, font=F(FK, 46), fill=WHT + (int(255 * al * k),))
    return pegar(img, L, 1.0)



# ---------------------------------------------------------------- mapa con costa real (Natural Earth) y ficha policial
_GEO = {}


def _geo():
    if not _GEO:
        import json as _j
        d = _j.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'datos', 'geo_iberia_atlantico.json')))
        for k in ('iberia_tierra', 'iberia_fronteras', 'atlantico_tierra'):
            _GEO[k] = [(np.array(pl, dtype=np.float64), (min(q[0] for q in pl), min(q[1] for q in pl), max(q[0] for q in pl), max(q[1] for q in pl))) for pl in d[k]]
    return _GEO


def _cam(u, keys):
    """keys: [(t, lon, lat, ancho_grados)] → interpolación suave entre fotogramas clave."""
    if u <= keys[0][0]:
        return keys[0][1:]
    for a, b in zip(keys, keys[1:]):
        if u <= b[0]:
            k = ease((u - a[0]) / max(1e-6, b[0] - a[0]))
            la = math.log(a[3]) + (math.log(b[3]) - math.log(a[3])) * k     # zoom logarítmico (sin tirones)
            return (a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k, math.exp(la))
    return keys[-1][1:]


def _bez(a, b, c, t):
    return ((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * c[0] + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * c[1] + t * t * b[1])


def mapa3(img, u, D, p):
    """Mapa con costa real y cámara por fotogramas clave (de España entera a una ría, o del Caribe a Galicia).
    p: cam [(t, lon, lat, ancho_grados)], capa 'iberia'|'atlantico', titulo, sub,
       textos [(lon, lat, texto, t, tamaño, color)], puntos [(lon, lat, etiqueta, t)], zonas [(lon, lat, radio_km, etiqueta, t)],
       rutas [dict(a=(lon,lat), b=(lon,lat), t=, dur=, curva=0.25, etiqueta=, col=)]"""
    G = _geo(); L, d = capa(); al = fade(u, D, 0.35, 0.35)
    lonc, latc, ancho = _cam(u, p['cam'])
    sx = W / ancho; sy = sx / max(0.3, math.cos(math.radians(latc)))
    P = lambda lo, la: (W / 2 + (lo - lonc) * sx, H / 2 + 30 - (la - latc) * sy)
    # mar con degradado y retícula de meridianos/paralelos
    d.rectangle([0, 0, W, H], fill=(4, 9, 17, int(248 * al)))
    paso = next(v for v in (0.1, 0.25, 0.5, 1, 2, 5, 10, 20) if v * sx >= 110)
    lo0 = math.floor((lonc - ancho) / paso) * paso
    for i in range(int(2 * ancho / paso) + 2):
        x = P(lo0 + i * paso, 0)[0]
        d.line([(x, 0), (x, H)], fill=(40, 80, 120, int(38 * al)), width=1)
    alto = H / sy; la0 = math.floor((latc - alto) / paso) * paso
    for i in range(int(2 * alto / paso) + 2):
        y = P(0, la0 + i * paso)[1]
        d.line([(0, y), (W, y)], fill=(40, 80, 120, int(38 * al)), width=1)
    vis = (lonc - ancho * 0.7, latc - alto * 0.7, lonc + ancho * 0.7, latc + alto * 0.7)
    tierra = G['atlantico_tierra'] if p.get('capa') == 'atlantico' else G['iberia_tierra']
    for arr, bb in tierra:
        if bb[2] < vis[0] or bb[0] > vis[2] or bb[3] < vis[1] or bb[1] > vis[3]:
            continue
        xs = W / 2 + (arr[:, 0] - lonc) * sx; ys = H / 2 + 30 - (arr[:, 1] - latc) * sy
        pts = list(zip(xs.tolist(), ys.tolist()))
        if len(pts) > 2:
            d.polygon(pts, fill=(44, 58, 74, int(255 * al)))
            d.line(pts, fill=(70, 130, 180, int(90 * al)), width=9)
            d.line(pts, fill=(150, 195, 230, int(255 * al)), width=3)
    if p.get('capa') != 'atlantico':
        for arr, bb in G['iberia_fronteras']:
            if bb[2] < vis[0] or bb[0] > vis[2] or bb[3] < vis[1] or bb[1] > vis[3]:
                continue
            pts = [P(x, y) for x, y in arr.tolist()]
            for q in range(0, len(pts) - 1, 2):
                d.line([pts[q], pts[q + 1]], fill=(200, 200, 210, int(150 * al)), width=3)
    for (lo, la, txt, t, sz, col) in p.get('textos', []):
        if u > t:
            a = ease((u - t) / 0.5); x, y = P(lo, la)
            d.text((x, y), txt, font=F(FB, sz), fill=col + (int(200 * a * al),), anchor='mm')
    for (lo, la, rkm, lab, t) in p.get('zonas', []):
        if u > t:
            k = ease_back((u - t) / 0.6); x, y = P(lo, la); r = rkm / 111.0 * sy * k
            d.ellipse([x - r, y - r, x + r, y + r], fill=YEL + (int(40 * al),), outline=YEL + (int(230 * al),), width=5)
            if lab and k > 0.5:
                texto(d, lab, F(FK, 50), int(y - r - 70), YEL, x=int(x - tw(lab, F(FK, 50)) / 2), stroke=5)
    for rt in p.get('rutas', []):
        if u < rt['t']:
            continue
        a = P(*rt['a']); b = P(*rt['b']); col = rt.get('col', RED)
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; dx, dy = b[0] - a[0], b[1] - a[1]
        c = (mx - dy * rt.get('curva', 0.25), my + dx * rt.get('curva', 0.25))
        k = ease((u - rt['t']) / rt.get('dur', 2.0)); n = 60
        for q in range(n):
            t0, t1 = q / n, (q + 0.6) / n
            if t0 > k:
                break
            d.line([_bez(a, b, c, t0), _bez(a, b, c, min(t1, k))], fill=col + (int(255 * al),), width=7)
        hx, hy = _bez(a, b, c, k)
        d.ellipse([hx - 13, hy - 13, hx + 13, hy + 13], fill=WHT + (int(255 * al),), outline=col + (int(255 * al),), width=4)
        if k >= 1:
            for m in range(4):
                v = ((u - rt['t'] - rt.get('dur', 2.0)) * 0.35 + m / 4) % 1
                bx, by = _bez(a, b, c, v)
                d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=YEL + (int(255 * al),))
        if rt.get('etiqueta') and k > 0.5:
            ex, ey = _bez(a, b, c, 0.5)
            texto(d, rt['etiqueta'], F(FK, 52), int(ey - 80), WHT, x=int(ex - tw(rt['etiqueta'], F(FK, 52)) / 2), stroke=5)
    for pt in p.get('puntos', []):
        lo, la, lab, t = pt[:4]; izq = len(pt) > 4 and pt[4]
        if u < t:
            continue
        ex, ey = P(lo, la); b = ease_back((u - t) / 0.45)
        for r0 in range(3):
            r = ((u - t) * 70 + r0 * 45) % 135
            d.ellipse([ex - r, ey - r, ex + r, ey + r], outline=RED + (int(255 * (1 - r / 135) * al),), width=5)
        rr = 16 * b
        d.ellipse([ex - rr, ey - rr, ex + rr, ey + rr], fill=RED + (int(255 * al),), outline=WHT + (int(255 * al),), width=3)
        if lab and b > 0.3:
            fz = F(FK, 54); x0 = ex + 30
            if izq or x0 + tw(lab, fz) > W - 40:
                x0 = ex - 30 - tw(lab, fz)
            d.rounded_rectangle([x0 - 14, ey - 78, x0 + tw(lab, fz) + 14, ey - 8], radius=10, fill=(8, 10, 14, int(200 * al)))
            texto(d, lab, fz, int(ey - 76), WHT, x=int(x0), stroke=0, sombra=False, anchor_x='l')
    if p.get('titulo') and u > p.get('t_titulo', 0.3):
        a = ease((u - p.get('t_titulo', 0.3)) / 0.4)
        yt = p.get('titulo_y', H - 260 if p.get('titulo_abajo') else 50)
        xd = dict(x=W - 80, anchor_x='r') if p.get('titulo_der') else {}
        texto(d, p['titulo'], F(FK, 96), int(yt - 40 * (1 - a)), YEL, ancho_max=W - 200 if xd else W - 820, **xd)
        if p.get('sub'):
            texto(d, p['sub'], F(FB, 46), int(yt + 120 - 40 * (1 - a)), WHT, ancho_max=W - 200 if xd else W - 820, **xd)
    # escala aproximada en km
    km = next(v for v in (1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000) if v / 111.0 * sy >= 140)
    lpx = km / 111.0 * sy
    d.line([(W - 80 - lpx, H - 70), (W - 80, H - 70)], fill=WHT + (int(220 * al),), width=5)
    d.text((W - 80 - lpx / 2, H - 100), f'{km} km', font=F(FS, 34), fill=WHT + (int(220 * al),), anchor='mm')
    return pegar(img, L, 1.0)


def ficha(img, u, D, p):
    """Ficha/expediente que entra por la derecha; los campos se escriben uno a uno y acaba con un sello.
    p: titulo, campos [(clave, valor)], sello, stagger, t_sello"""
    L, d = capa(); al = fade(u, D, 0.01, 0.35)
    k = ease(u / 0.45); w, h = 900, 120 + 92 * len(p['campos']) + 40
    x = W - 70 - w + int((1 - k) * (w + 120)); y = (H - h) // 2 + 20
    d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(110 * al)))
    d.rounded_rectangle([x + 14, y + 16, x + w + 14, y + h + 16], radius=14, fill=(0, 0, 0, int(140 * al)))
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=(236, 230, 214, int(250 * al)))
    d.rectangle([x, y, x + w, y + 96], fill=RED + (int(255 * al),))
    d.text((x + 36, y + 48), p.get('titulo', 'EXPEDIENTE'), font=F(FK, 52), fill=WHT + (int(255 * al),), anchor='lm')
    st = p.get('stagger', 0.55)
    for i, (cl, va) in enumerate(p['campos']):
        ti = 0.5 + i * st
        if u < ti:
            continue
        yy = y + 130 + i * 92
        d.text((x + 36, yy), cl.upper(), font=F(FS, 28), fill=(110, 100, 90, int(255 * al)))
        n = int(len(va) * min(1, (u - ti) / 0.45))
        d.text((x + 36, yy + 32), va[:n], font=F(FM, 40), fill=(20, 20, 24, int(255 * al)))
        d.line([(x + 36, yy + 84), (x + w - 36, yy + 84)], fill=(190, 180, 165, int(255 * al)), width=2)
    ts = p.get('t_sello', 0.5 + len(p['campos']) * st + 0.3)
    if p.get('sello') and u > ts:
        b = ease_back((u - ts) / 0.35); fz = F(FK, 62); fz = F(FK, int(62 * min(1, 600 / tw(p['sello'], fz))))
        sw = int(tw(p['sello'], fz) + 80)
        S = Image.new('RGBA', (sw, 130), (0, 0, 0, 0)); sd = ImageDraw.Draw(S)
        sd.rounded_rectangle([6, 6, sw - 6, 124], radius=16, outline=RED + (235,), width=8)
        sd.text((sw / 2, 65), p['sello'], font=fz, fill=RED + (235,), anchor='mm')
        S = S.rotate(-7, expand=True, resample=Image.BICUBIC)
        sc = 2 - min(1, b); S = S.resize((int(S.width * sc), int(S.height * sc)), Image.BICUBIC)
        L.paste(S, (x + w - S.width + 40, y + h - S.height // 2 + 10), S)
    return pegar(img, L, 1.0)




def evidencias(img, u, D, p):
    """Mesa de pruebas: tarjetas numeradas (marcadores amarillos de evidencia) que caen una a una sobre un fondo oscuro.
    p: titulo, items [(texto, subtexto)], tiempos (rel.), cols"""
    L, d = capa(); al = fade(u, D, 0.3, 0.35)
    d.rectangle([0, 0, W, H], fill=(8, 10, 14, int(225 * al)))
    for gy in range(0, H, 60):
        d.line([(0, gy), (W, gy)], fill=(40, 46, 56, int(60 * al)), width=1)
    its = p['items']; n = len(its); cols = p.get('cols', min(3, n)); rows = (n + cols - 1) // cols
    gx, gy = 40, 50; cw = int(min(520, (W - 160 - (cols - 1) * gx) / cols)); ch = 250 if cw >= 400 else 210
    x0 = (W - (cols * cw + (cols - 1) * gx)) // 2; y0 = 250 + (H - 250 - (rows * ch + (rows - 1) * gy)) // 2
    ts = p.get('tiempos') or [0.4 + i * 0.7 for i in range(n)]
    for i, (tx, sub) in enumerate(its):
        if u < ts[i]:
            continue
        k = ease_back(min(1, (u - ts[i]) / 0.4)); r, c = divmod(i, cols)
        x = x0 + c * (cw + gx); y = y0 + r * (ch + gy) - int(60 * (1 - k))
        d.rounded_rectangle([x + 10, y + 12, x + cw + 10, y + ch + 12], radius=16, fill=(0, 0, 0, int(150 * al)))
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=16, fill=(28, 32, 40, int(245 * al)), outline=(80, 88, 100, int(255 * al)), width=3)
        # marcador de evidencia (triángulo amarillo con número)
        mx, my = x + 70, y + 70
        d.polygon([(mx - 44, my + 34), (mx + 44, my + 34), (mx, my - 44)], fill=YEL + (int(255 * al),))
        d.text((mx, my + 8), str(i + 1), font=F(FK, 46), fill=(10, 10, 10, int(255 * al)), anchor='mm')
        fz = F(FK, 54); fz = F(FK, int(54 * min(1, (cw - 160) / max(1, tw(tx, fz)))))
        d.text((x + 140, y + 60), tx, font=fz, fill=WHT + (int(255 * al),), anchor='lm')
        if sub:
            fs = F(FS, 34); fs = F(FS, int(34 * min(1, (cw - 60) / max(1, tw(sub, fs)))))
            d.text((x + 30, y + 170), sub, font=fs, fill=GRY + (int(255 * al),), anchor='lm')
    if p.get('titulo'):
        a = ease(u / 0.4)
        texto(d, p['titulo'], F(FK, 92), int(70 - 40 * (1 - a)), YEL, ancho_max=W - 820)
    return pegar(img, L, 1.0)


ANIM = dict(sello=sello, rotulo=rotulo, mapa=mapa, terminal=terminal, contador=contador, tarjetas=tarjetas,
            candado=candado, suscribir=suscribir, esquema=esquema, iconos=iconos, linea_det=linea_det,
            encuesta=encuesta, nombre=nombre, numero=numero, acceso=acceso, cronologia=cronologia,
            capitulo=capitulo, etiqueta=etiqueta, recreacion=recreacion, pantalla_final=pantalla_final, cita=cita,
            logo=logo, sellos=sellos, lista=lista, trofeo=trofeo, gameover=gameover, llamada=llamada,
            mapa2=mapa2, flujo=flujo, carrusel=carrusel, progreso=progreso, avance=avance, mapa3=mapa3, ficha=ficha, evidencias=evidencias,
            sfx=lambda img, u, D, p: img)

# eventos que provocan zoom de impacto / destello
IMPACTO = {'sello', 'numero', 'contador', 'logo', 'gameover'}
SIN_SUB = {'rotulo', 'cita', 'contador', 'numero', 'capitulo', 'encuesta', 'pantalla_final'}


# ---------------------------------------------------------------- subtítulos
def _norm(w):
    import re
    return re.sub(r'[^\wáéíóúñü]', '', w.lower())


def trozos(linea, max_pal=3):
    out = []
    for f in linea.fs:
        cur = []
        for (w, s, e) in f['palabras']:
            cur.append((w, s, e))
            if len(cur) >= max_pal or w[-1] in ',.:;?!…':
                out.append(cur); cur = []
        if cur:
            out.append(cur)
    return out


def dibujar_sub(img, t, trz, claves):
    # búsqueda del trozo activo
    act = None
    for i, tr in enumerate(trz):
        s, e = tr[0][1], tr[-1][2]
        nxt = trz[i + 1][0][1] if i + 1 < len(trz) else e + 0.5
        if s <= t < min(e + 0.35, nxt):
            act = tr; break
    if not act:
        return img
    d = ImageDraw.Draw(img)
    u = t - act[0][1]; k = ease_back(u / 0.14)
    ft = F(FK, 68 * (0.85 + 0.15 * k))
    palabras = [w.strip(',.:;') for (w, s, e) in act]
    tot = sum(tw(w + ' ', ft) for w in palabras) - tw(' ', ft)
    x = (W - tot) / 2; y = H - 205
    for w in palabras:
        col = YEL if _norm(w) in claves or any(c.isdigit() for c in w) else WHT
        d.text((x + 4, y + 6), w.upper(), font=ft, fill=(0, 0, 0))
        d.text((x, y), w.upper(), font=ft, fill=col, stroke_width=7, stroke_fill=(0, 0, 0))
        x += tw(w.upper() + ' ', ft)
    return img


# ---------------------------------------------------------------- motor
class Motor:
    def __init__(self, linea, banco, escenas, eventos, claves=(), golpes=(), duracion=None, subtitulos=False, llamadas=None, pool=None,
                 max_plano=None, hueco=90.0, max_usos=3, afines=None, comodin=()):
        self.L = linea; self.B = banco; self.subtitulos = subtitulos
        self.claves = {_norm(c) for c in claves}
        self.trz = trozos(linea)
        self.dur = duracion or (linea.fin + 21)
        # escenas → planos
        esc = []
        for e in escenas:
            t0 = e['t'] if 't' in e else linea.t(e['en'], e.get('desde', 0))
            esc.append(dict(e, t0=t0))
        esc.sort(key=lambda e: e['t0'])
        for i, e in enumerate(esc):
            e['t1'] = esc[i + 1]['t0'] if i + 1 < len(esc) else self.dur
        self.planos = []
        for i, e in enumerate(esc):
            D = e['t1'] - e['t0']
            imgs = e.get('img') or []
            if isinstance(imgs, str):
                imgs = [imgs]
            n = max(1, round(D / e.get('plano', 2.6))) if (imgs or e.get('tema')) else 1
            if max_plano:                       # garantía: ningún plano más largo que max_plano (p. ej. 2 s)
                n = max(n, math.ceil(D / max_plano))
            h = int(hashlib.md5(str(e['t0']).encode()).hexdigest(), 16)
            mixto = bool(imgs and e.get('tema'))      # img fija en el primer plano y el resto del tema
            for j in range(n):
                a = e['t0'] + D * j / n; b = e['t0'] + D * (j + 1) / n
                mov = e.get('mov') if (e.get('mov') and j == 0) else MOVS[(h + j) % len(MOVS)]
                img = (imgs[0] if j == 0 else None) if mixto else (imgs[j % len(imgs)] if imgs else None)
                self.planos.append(dict(t0=a, t1=b, img=img, mov=mov,
                                        foco=e.get('foco', (0.5, 0.5)) if j == 0 or not mixto else (0.5, 0.5), oscuro=e.get('oscuro', 0.0),
                                        corte=(j == 0), seed=h % 100 + j, rec=e.get('rec') if (j == 0 or not mixto) else None,
                                        tema=e.get('tema') if img is None else None,
                                        tr=self._tr(i, j, img, e), i=i, j=j, j_tr=not e.get('tr')))
        # cortes internos de cada escena pegados al inicio de la palabra más cercana (±0,6 s): el corte cae con la voz
        inicios = [w[1] for w in linea.words]
        if inicios:
            import bisect
            for k in range(1, len(self.planos)):
                p = self.planos[k]
                if p['j'] == 0:
                    continue
                i0 = bisect.bisect_left(inicios, p['t0'])
                cand = [inicios[x] for x in (i0 - 1, i0) if 0 <= x < len(inicios)]
                mejor = min(cand, key=lambda x: abs(x - p['t0']))
                lim = max_plano or 1e9
                if (abs(mejor - p['t0']) <= 0.6 and self.planos[k - 1]['t0'] + 0.8 < mejor < p['t1'] - 0.8
                        and mejor - self.planos[k - 1]['t0'] <= lim and p['t1'] - mejor <= lim):
                    p['t0'] = mejor; self.planos[k - 1]['t1'] = mejor
        self.avisos = []
        if pool:
            self.usos = asignar(self.planos, pool, hueco=hueco, max_usos=max_usos, avisos=self.avisos, afines=afines, comodin=comodin)
            rec = {a['id']: a.get('rec') for a in pool}
            for p in self.planos:
                if p['tema'] is not None:
                    p['rec'] = p['rec'] or rec.get(p['img'])   # imagen generada → rótulo de recreación
                    if p['j_tr']:
                        p['tr'] = self._tr(p['i'], p['j'], p['img'], {})
        # eventos
        self.ev = []
        for ev in eventos:
            t0 = ev['t'] if 't' in ev else linea.t(ev['en'], ev.get('desde', 0)) + ev.get('off', 0)
            t1 = linea.t(ev['hasta'], t0) if 'hasta' in ev else t0 + ev.get('dur', 3.0)
            self.ev.append(dict(ev, t0=t0, t1=t1))
        if llamadas:
            ult = -99; lado = 0
            for (w, s0, e0, _) in linea.words:
                key = _norm(w)
                if key in llamadas and s0 - ult > 5.0:
                    if any(ev['t0'] - 1.0 < s0 < ev['t1'] + 0.5 for ev in self.ev if ev['tipo'] not in ('candado', 'etiqueta')):
                        continue
                    self.ev.append(dict(tipo='llamada', t0=s0, t1=s0 + 1.5, p={'texto': llamadas[key], 'lado': lado, 'y': 200 if lado == 0 else 260}))
                    ult = s0; lado = 1 - lado
        # dos gráficos centrales a la vez se tapan: el anterior se corta cuando entra el siguiente
        # (excepto los pensados para convivir: mapa + cita inferior)
        cen = sorted([e for e in self.ev if e['tipo'] in CENTRALES], key=lambda e: e['t0'])
        for a, b in zip(cen, cen[1:]):
            if b['t0'] < a['t1'] and (a['tipo'], b['tipo']) not in CONVIVEN:
                a['t1'] = max(a['t0'] + 0.3, b['t0'])
        for p in self.planos:
            if p['rec']:
                self.ev.append(dict(tipo='recreacion', t0=p['t0'], t1=p['t1'], p={'texto': p['rec']}))
        self.ev.sort(key=lambda e: (e.get('z', 0), e['t0']))
        self.golpes = sorted(list(golpes) + [e['t0'] for e in self.ev if e['tipo'] in IMPACTO])
        vy, vx = np.ogrid[0:H, 0:W]
        r = np.sqrt(((vx - W / 2) / (W / 2)) ** 2 + ((vy - H / 2) / (H / 2)) ** 2)
        self.vig = np.clip(1 - 0.42 * np.clip(r - 0.55, 0, None) ** 1.6, 0, 1)[..., None].astype(np.float32)
        rng = np.random.default_rng(3)
        self.grano = [rng.normal(0, 2.2, (H, W, 1)).astype(np.float32) for _ in range(6)]

    def _tr(self, i, j, img, e):
        if j > 0:
            return ['corte', 'mezcla', 'zoom', 'corte'][(i + j) % 4]
        if e.get('tr'):
            return e['tr']
        if AMB.get(img) == 'digital':
            return 'glitch'
        return ['whip', 'zoom', 'flash', 'whip', 'glitch', 'corte'][i % 6]

    def _plano_img(self, p, t):
        if p['img'] is None:
            return Image.new('RGB', (W, H), BG)
        if self.B.es_clip(p['img']):
            src = self.B.frame(p['img'], t - p['t0'] + p['seed'] * 0.37 % max(self.B.duracion_clip(p['img']) - (p['t1'] - p['t0']), 0.01))
            im = ken_burns(src, t - p['t0'], p['t1'] - p['t0'], 'in' if p['seed'] % 2 else 'out', (0.5, 0.5), p['seed'])
        else:
            im = ken_burns(self.B.get(p['img']), t - p['t0'], p['t1'] - p['t0'], p['mov'], p['foco'], p['seed'])
        im = ambiente(im, t, p['img'])
        if p['oscuro']:
            im = oscurecer(im, p['oscuro'])
        return im

    def fondo(self, t):
        idx = 0
        for i, p in enumerate(self.planos):
            if p['t0'] <= t < p['t1']:
                idx = i; break
        else:
            idx = len(self.planos) - 1
        p = self.planos[idx]; im = self._plano_img(p, t)
        tipo = p.get('tr', 'mezcla')
        TR = {'whip': 0.24, 'glitch': 0.2, 'zoom': 0.3, 'flash': 0.16, 'corte': 0.0, 'mezcla': 0.3}[tipo]
        if idx > 0 and TR and t - p['t0'] < TR:
            q = self.planos[idx - 1]; prev = self._plano_img(q, t)
            k = (t - p['t0']) / TR
            if tipo == 'whip':
                im = whip(prev, im, k, 1 if idx % 2 else -1)
            elif tipo == 'glitch':
                im = tr_glitch(prev, im, k)
            elif tipo == 'zoom':
                im = tr_zoom(prev, im, k)
            elif tipo == 'flash':
                im = tr_flash(prev, im, k)
            else:
                im = Image.blend(prev, im, ease(k))
        return im

    def frame(self, t):
        img = self.fondo(t)
        for ev in self.ev:
            if ev['t0'] <= t < ev['t1'] and ev['tipo'] not in ('candado',):
                img = ANIM[ev['tipo']](img, t - ev['t0'], ev['t1'] - ev['t0'], ev.get('p', {}))
        # zoom de impacto + temblor
        z = 1.0; sx = sy = 0
        for g in self.golpes:
            dt = t - g
            if 0 <= dt < 0.7:
                z = max(z, 1 + 0.07 * (min(1, dt / 0.06)) * math.exp(-dt / 0.22))
                if dt < 0.3:
                    amp = 14 * (1 - dt / 0.3); sx = int(math.sin(dt * 90) * amp); sy = int(math.cos(dt * 70) * amp)
        if z > 1.001 or sx or sy:
            cw, ch = W / z, H / z
            x0 = min(max((W - cw) / 2 + sx, 0), W - cw); y0 = min(max((H - ch) / 2 + sy, 0), H - ch)
            if z <= 1.001:
                z = 1.03; cw, ch = W / z, H / z
                x0 = min(max((W - cw) / 2 + sx, 0), W - cw); y0 = min(max((H - ch) / 2 + sy, 0), H - ch)
            img = img.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
        for ev in self.ev:
            if ev['tipo'] == 'candado' and ev['t0'] <= t < ev['t1']:
                img = candado(img, t - ev['t0'], ev['t1'] - ev['t0'], ev.get('p', {}))
        if self.subtitulos and not any(ev['t0'] <= t < ev['t1'] for ev in self.ev if ev['tipo'] in SIN_SUB):
            img = dibujar_sub(img, t, self.trz, self.claves)
        a = np.asarray(img).astype(np.float32)
        a = a * self.vig + self.grano[int(t * 4) % 6]
        # destello en golpes
        for g in self.golpes:
            if 0 <= t - g < 0.12:
                a = a + 90 * (1 - (t - g) / 0.12)
        if t < 0.35:   # arranque desde negro (la primera frase entra con golpe)
            a = a * (t / 0.35)
        return np.clip(a, 0, 255).astype(np.uint8)

    def render(self, salida, t0=0.0, t1=None, crf=20, preset='veryfast'):
        t1 = t1 if t1 is not None else self.dur
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
               '-i', '-', '-c:v', 'libx264', '-preset', preset, '-crf', str(crf), '-pix_fmt', 'yuv420p', salida]
        pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        n0, n1 = int(round(t0 * FPS)), int(round(t1 * FPS))
        for n in range(n0, n1):
            pr.stdin.write(self.frame(n / FPS).tobytes())
        pr.stdin.close(); pr.wait()
        return salida
