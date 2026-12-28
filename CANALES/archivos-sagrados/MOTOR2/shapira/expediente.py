"""Elementos visuales propios del formato «expediente reabierto» (Shapira).
Todo dibujado por el canal: carpetas, papel, sellos, fundido suave y tres esquemas rotulados RECREACIÓN.
Ningún esquema imita un documento real: las «letras» son trazos abstractos, no escritura hebrea ni la letra de Shapira."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

W, H = 1920, 1080
S = '/tmp/claude-0/s/239389360154/scratchpad'
FT = f'{S}/fonts/Cinzel.ttf'; FS = f'{S}/fonts/CormorantGaramond.ttf'
FG = '/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/EBGaramond-Bold.ttf'
FB = '/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/BarlowCondensed-Bold.ttf'
TINTA = (44, 30, 18); ROJO = (158, 90, 22)   # 28/12: anotaciones en ámbar oscuro (sin rojo de sello); AMB = (242, 196, 109); PERG = (243, 230, 200)
_F = {}
def F(p, s):
    if (p, s) not in _F: _F[(p, s)] = ImageFont.truetype(p, s)
    return _F[(p, s)]
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def eout(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def _ruido(h, w, sem, esc):
    r = np.random.default_rng(sem).random((max(2, h // esc), max(2, w // esc)))
    return np.asarray(Image.fromarray((r * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255


_C = {}
def papel_grande():
    """hoja de papel de archivo (crema, fibras, bordes tostados) a 1,25× para encuadrar distinto en cada uso"""
    if 'p' not in _C:
        BW, BH = int(W * 1.25), int(H * 1.25)
        n = _ruido(BH, BW, 21, 5); g = _ruido(BH, BW, 22, 60); fib = _ruido(BH, BW, 23, 2) - 0.5
        base = np.stack([232 + 14 * n - 18 * g + 6 * fib, 220 + 12 * n - 20 * g + 6 * fib, 192 + 10 * n - 24 * g + 5 * fib], -1)
        im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
        v = Image.new('L', (BW, BH), 0); ImageDraw.Draw(v).rectangle((90, 90, BW - 90, BH - 90), fill=255); v = v.filter(ImageFilter.GaussianBlur(140))
        _C['p'] = Image.composite(im, Image.new('RGB', (BW, BH), (150, 112, 66)), v)
    return _C['p']


def papel(sem=0):
    p = papel_grande(); r = random.Random(sem); x = r.randint(0, p.width - W); y = r.randint(0, p.height - H)
    return p.crop((x, y, x + W, y + H))


def oscuro():
    if 'o' not in _C:
        n = _ruido(H, W, 31, 6); g = _ruido(H, W, 32, 90)
        b = np.stack([26 + 16 * n + 10 * g, 19 + 12 * n + 8 * g, 12 + 8 * n + 5 * g], -1)
        im = Image.fromarray(np.clip(b, 0, 255).astype(np.uint8))
        v = Image.new('L', (W, H), 0); ImageDraw.Draw(v).ellipse((-W * .15, -H * .3, W * 1.15, H * 1.3), fill=255)
        _C['o'] = Image.composite(im, Image.new('RGB', (W, H), (6, 4, 2)), v.filter(ImageFilter.GaussianBlur(200)))
    return _C['o']


# ------------------------------------------------------------------ sello
_SELLO = {}
def _capa_sello(txt):
    if txt in _SELLO: return _SELLO[txt]
    f = F(FG, 124 if len(txt) < 12 else (100 if len(txt) < 20 else 84))
    tw = int(ImageDraw.Draw(Image.new('L', (1, 1))).textlength(txt, font=f)); pw, ph = tw + 150, 230
    m = Image.new('L', (pw, ph), 0); d = ImageDraw.Draw(m)
    d.rounded_rectangle((8, 8, pw - 8, ph - 8), 18, outline=255, width=12); d.rounded_rectangle((30, 30, pw - 30, ph - 30), 10, outline=255, width=4)
    d.text((pw / 2, ph / 2 + 4), txt, font=f, fill=255, anchor='mm')
    gr = _ruido(ph, pw, len(txt) * 7 + 3, 3); gr2 = _ruido(ph, pw, len(txt) + 9, 40)   # tinta irregular: poros y zonas con menos tinta
    a = np.asarray(m).astype(np.float32) * np.clip(1.25 - 0.55 * gr - 0.45 * gr2, 0, 1) * (gr > 0.12)
    m = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    capa = Image.new('RGBA', (pw, ph), ROJO + (0,)); capa.putalpha(m)
    capa = capa.rotate(7, expand=True, resample=Image.BICUBIC); _SELLO[txt] = capa; return capa


def sello(im, txt, t, cy=None, respaldo=False):
    """28/12 (separación de canales): ya no es un sello rojo. Cartela de museo: tarjeta crema, filete de tinta, letra clásica.
    Sobre una foto (respaldo) va abajo a la izquierda, como la cartela de una vitrina; sobre el pergamino, centrada y grande."""
    a = eout((t - 0.1) / 0.35)
    if a <= 0: return im
    grande = not respaldo
    f = F(FG, (110 if len(txt) < 14 else 88) if grande else (64 if len(txt) < 18 else 52))
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); tw = d0.textlength(txt, font=f)
    pw, ph = int(tw + (180 if grande else 110)), (230 if grande else 150)
    x0 = (W - pw) // 2 if grande else 110; y0 = ((cy or H // 2 - 30) - ph // 2) if grande else H - 150 - ph
    y0 += int((1 - a) * 12)
    im = im.convert('RGBA')
    sh = Image.new('L', im.size, 0); ImageDraw.Draw(sh).rectangle((x0 + 10, y0 + 14, x0 + pw + 10, y0 + ph + 14), fill=int(150 * a)); im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(16)))
    capa = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    d.rectangle((x0, y0, x0 + pw, y0 + ph), fill=(242, 233, 212, int(250 * a)), outline=(62, 44, 26, int(255 * a)), width=3)
    d.rectangle((x0 + 12, y0 + 12, x0 + pw - 12, y0 + ph - 12), outline=(120, 92, 56, int(200 * a)), width=1)
    d.text((x0 + pw / 2, y0 + ph / 2 - (8 if grande else 6)), txt, font=f, fill=TINTA + (int(255 * a),), anchor='mm')
    ln = int((pw / 2 - 70) * eout((t - 0.3) / 0.5)); yl = y0 + ph - (44 if grande else 30)
    d.line((x0 + pw / 2 - ln, yl, x0 + pw / 2 + ln, yl), fill=(170, 120, 52, int(230 * a)), width=2)
    im.alpha_composite(capa)
    return im.convert('RGB')


# ------------------------------------------------------------------ luz de vela que se mueve (biblia §3.5)
_G = {}
def vela(im, t, sem=0, fuerza=0.25):
    """gradiente radial cálido que barre el plano despacio, en modo screen (~25 %), con parpadeo de 3-7 Hz de poca amplitud"""
    if 'g' not in _G:
        yy, xx = np.mgrid[0:2 * H, 0:2 * W].astype(np.float32); r = np.hypot(xx - W, yy - H) / (0.42 * W)
        _G['g'] = np.exp(-r * r).astype(np.float32)
    cx = W * (0.5 + 0.24 * math.sin(0.33 * t + sem * 1.3)); cy = H * (0.46 + 0.12 * math.sin(0.26 * t + sem * 0.7))
    x0, y0 = int(W - cx), int(H - cy); m = _G['g'][y0:y0 + H, x0:x0 + W]
    fl = 1 + 0.10 * math.sin(2 * math.pi * 4.1 * t + sem) + 0.06 * math.sin(2 * math.pi * 6.3 * t + 1 + sem) + 0.04 * math.sin(2 * math.pi * 3.2 * t + 2)
    x = np.asarray(im.convert('RGB')).astype(np.float32) / 255
    c = np.array([1.0, 0.70, 0.38], np.float32)
    out = 1 - (1 - x) * (1 - (fuerza * fl * m)[..., None] * c)
    out = out * (0.86 + 0.14 * m[..., None])   # los bordes, algo más oscuros: el centro de interés ≥ 20 % más claro
    return Image.fromarray(np.clip(out * 255, 0, 255).astype(np.uint8))


def pergamino(sem=0):
    """pergamino del «archivo iluminado»: la hoja en el centro y la penumbra alrededor"""
    k = ('perg', sem)
    if k not in _C:
        p = papel(sem); v = Image.new('L', (W, H), 0); ImageDraw.Draw(v).ellipse((-W * 0.12, -H * 0.25, W * 1.12, H * 1.25), fill=255)
        _C[k] = Image.composite(p, Image.blend(p, Image.new('RGB', (W, H), (22, 14, 7)), 0.82), v.filter(ImageFilter.GaussianBlur(170)))
    return _C[k]


# ------------------------------------------------------------------ tarjeta de capítulo (EXP:): pergamino a la luz de la vela, sin carpeta
def carpeta(titulo, t, dur):
    """«PRUEBA 3 · EL VEREDICTO DE 1883» → antetítulo + título sobre pergamino, con filete y rombo ámbar. Sin pestaña ni la palabra EXPEDIENTE."""
    im = pergamino(sum(map(ord, titulo)) % 50).copy().convert('RGBA'); a = eout(t / 0.5)
    pre, tit = (titulo.split(' · ', 1) + [''])[:2] if ' · ' in titulo else ('', titulo)
    capa = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(capa); dy = int((1 - a) * 16)
    if pre:
        fp = F(FT, 66); d.text((W / 2, 360 + dy), pre, font=fp, fill=(124, 84, 38, int(255 * a)), anchor='mm')
    ft = 134 if len(tit) < 16 else (112 if len(tit) < 24 else 90)
    d.text((W / 2, (520 if pre else 470) + dy), tit, font=F(FG, ft), fill=TINTA + (int(255 * a),), anchor='mm')
    k = eout((t - 0.35) / 0.6); ln = int(520 * k); yl = (650 if pre else 600) + dy
    d.line((W / 2 - ln, yl, W / 2 - 22, yl), fill=(176, 124, 52, int(230 * k)), width=3); d.line((W / 2 + 22, yl, W / 2 + ln, yl), fill=(176, 124, 52, int(230 * k)), width=3)
    d.polygon([(W / 2, yl - 14), (W / 2 + 14, yl), (W / 2, yl + 14), (W / 2 - 14, yl)], fill=(176, 124, 52, int(240 * k)))
    d.text((W / 2, yl + 70), 'ARCHIVOS SAGRADOS · EL CASO SHAPIRA', font=F(FS, 40), fill=(96, 66, 34, int(220 * k)), anchor='mm')
    im.alpha_composite(capa)
    return vela(im.convert('RGB'), t, sem=len(titulo))


# ------------------------------------------------------------------ pergamino con texto o cartela (EXP_PAPEL): sin clip ni renglones
def hoja(txt, t, dur, sem=0):
    im = pergamino(sem % 50).copy()
    if not txt: return vela(im, t, sem)
    if txt.startswith('SELLO:'): return vela(sello(im, txt[6:], t), t, sem)
    nota = ''
    if '|' in txt: txt, nota = txt.split('|', 1)
    a = eout(t / 0.35); d = ImageDraw.Draw(im, 'RGBA')
    if nota: d.text((W / 2, H / 2 + 160), nota, font=F(FS, 56), fill=(120, 78, 32, int(255 * a)), anchor='mm')
    peq = txt[0].islower()
    f = F(FS, 104) if peq else F(FT, 200 if len(txt) < 12 else (128 if len(txt) < 20 else 96))
    y = H / 2 - 30 + (1 - a) * 14
    d.text((W / 2, y), txt, font=f, fill=(TINTA if not peq else (110, 70, 30)) + (int(255 * a),), anchor='mm')
    if not peq:
        tw = d.textlength(txt, font=f); ln = int(tw / 2 * eout((t - 0.25) / 0.4)); d.line((W / 2 - ln, y + 100, W / 2 + ln, y + 100), fill=(176, 124, 52, int(220 * a)), width=4)
    return vela(im, t, sem)


# ------------------------------------------------------------------ fundido suave (NEGRO_SUAVE)
def negro_suave(txt, t, dur):
    im = oscuro().copy(); im = Image.blend(im, Image.new('RGB', (W, H), (4, 3, 2)), 0.55)
    if txt:
        a = ease((t - 0.4) / 0.8) * min(1, (dur - t) / 0.5); d = ImageDraw.Draw(im, 'RGBA')
        d.text((W / 2, H / 2), txt, font=F(FS, 72), fill=(214, 200, 176, int(230 * max(0, a))), anchor='mm')
    return im


# ------------------------------------------------------------------ ficha sin foto (sustituto del retrato)
def ficha_silueta():
    im = papel(5).copy(); d = ImageDraw.Draw(im, 'RGBA')
    d.rounded_rectangle((300, 200, 1620, 880), 16, fill=(236, 222, 190, 255), outline=(120, 86, 46, 255), width=4)
    d.rectangle((370, 280, 770, 800), fill=(210, 196, 168, 255), outline=(120, 86, 46, 255), width=3)
    d.ellipse((490, 360, 650, 520), fill=(160, 140, 112, 255)); d.pieslice((420, 540, 720, 840), 180, 360, fill=(160, 140, 112, 255))
    d.text((570, 770), 'SIN FOTO', font=F(FS, 40), fill=(92, 60, 28, 255), anchor='mm')
    d.text((840, 330), 'MOSES WILHELM SHAPIRA', font=F(FT, 58), fill=TINTA + (255,), anchor='lm')
    for i, l in enumerate(('1830 – 1884', 'anticuario · Jerusalén', 'calle de los Cristianos')):
        d.text((840, 450 + i * 90), l, font=F(FG, 56), fill=(70, 46, 24, 255), anchor='lm')
    return im


# ------------------------------------------------------------------ esquemas (RECREACIÓN)
def _rotulo(d, txt='RECREACIÓN'):
    d.text((W - 40, 40), txt, font=F(FS, 36), fill=(92, 60, 28, 210), anchor='ra')


def _cuero(w, h, sem):
    n = _ruido(h, w, sem, 3); g = _ruido(h, w, sem + 1, 30)
    a = np.stack([58 + 30 * n + 20 * g, 40 + 22 * n + 14 * g, 24 + 14 * n + 8 * g], -1)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); r = random.Random(sem)
    for _ in range(9):   # arrugas
        y = r.randint(0, h); d.line((0, y, w, y + r.randint(-30, 30)), fill=(30, 20, 12), width=2)
    return im


def esq_tira(t, dur):
    """una tira de 9 × 18 cm a escala con reglas en centímetros (sin letras: no imita el texto)"""
    im = papel(3).copy(); d = ImageDraw.Draw(im, 'RGBA'); PX = 30; tw, th = 9 * PX, 18 * PX
    x0, y0 = (W - tw) // 2 + 40, 300
    a = eout(t / 0.4)
    tira = _cuero(tw, th, 7).convert('RGBA'); m = Image.new('L', (tw, th), 0); ImageDraw.Draw(m).polygon([(4, 0), (tw - 6, 6), (tw, th - 4), (0, th)], fill=int(255 * a)); tira.putalpha(m)
    sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rectangle((x0 + 14, y0 + 18, x0 + tw + 14, y0 + th + 18), fill=int(140 * a)); im.paste((40, 25, 10), (0, 0), sh.filter(ImageFilter.GaussianBlur(16)))
    im = im.convert('RGBA'); im.alpha_composite(tira, (x0, y0)); d = ImageDraw.Draw(im, 'RGBA')
    k = eout((t - 0.4) / 0.9)
    rx = x0 - 70; d.line((rx, y0, rx, y0 + th * k), fill=TINTA + (255,), width=4)       # regla vertical
    for c in range(0, 19):
        if c * PX <= th * k: d.line((rx - (22 if c % 5 == 0 else 12), y0 + c * PX, rx, y0 + c * PX), fill=TINTA + (255,), width=3)
    if k > 0.98: d.text((rx - 30, y0 + th / 2), '18 cm', font=F(FT, 48), fill=ROJO + (255,), anchor='rm')
    ry = y0 + th + 50; d.line((x0, ry, x0 + tw * k, ry), fill=TINTA + (255,), width=4)       # regla horizontal
    for c in range(0, 10):
        if c * PX <= tw * k: d.line((x0 + c * PX, ry, x0 + c * PX, ry + (22 if c % 5 == 0 else 12)), fill=TINTA + (255,), width=3)
    if k > 0.98: d.text((x0 + tw / 2, ry + 36), '9 cm', font=F(FT, 48), fill=ROJO + (255,), anchor='mt')
    _rotulo(d, 'RECREACIÓN · tamaño aproximado')
    return im.convert('RGB')


def esq_margen(t, dur, modo=1):
    """rollo de la Torá esquemático. modo 1: la teoría de Clermont-Ganneau (cortar el margen inferior);
    modo 2 (2022): el margen, más estrecho que una tira → la teoría no encaja. Esquema sin escala real."""
    im = papel(9).copy().convert('RGBA'); d = ImageDraw.Draw(im, 'RGBA')
    sx0, sx1, sy0, sy1 = 420, 1500, 270, 840; mb = 70   # hoja y margen inferior
    d.rectangle((sx0, sy0, sx1, sy1), fill=(222, 196, 150, 255), outline=(120, 86, 46, 255), width=3)
    for x in (sx0 - 40, sx1 + 40):   # rodillos
        d.rounded_rectangle((x - 34, sy0 - 70, x + 34, sy1 + 70), 30, fill=(110, 70, 36, 255), outline=(60, 36, 16, 255), width=4)
    r = random.Random(4)
    for col in range(3):   # columnas de «texto»: trazos abstractos
        cx0 = sx0 + 70 + col * 340
        for i in range(13):
            y = sy0 + 50 + i * 36; d.line((cx0, y, cx0 + r.randint(220, 280), y), fill=(80, 56, 34, 200), width=7)
    if modo == 1:
        k = eout(t / 1.0)
        for x in range(sx0, int(sx0 + (sx1 - sx0) * k), 34): d.line((x, sy1 - mb, x + 18, sy1 - mb), fill=ROJO + (255,), width=5)
        if t > 1.1:   # la franja cortada se separa
            u = eout((t - 1.1) / 0.8); dy = int(90 * u)
            d.rectangle((sx0, sy1 - mb, sx1, sy1), fill=(236, 224, 196, 255))
            d.rectangle((sx0 + 20, sy1 - mb + dy + 40, sx1 - 20, sy1 + dy + 40), fill=(212, 184, 140, 255), outline=ROJO + (255,), width=4)
            d.text((W / 2, sy1 + dy + 90), '¿el cuero de las tiras?', font=F(FS, 52), fill=ROJO + (int(255 * u),), anchor='mt')
        else:
            d.text((W / 2, sy1 + 40), 'margen inferior', font=F(FS, 48), fill=ROJO + (int(255 * k),), anchor='mt')
    else:
        d.rectangle((sx0, sy1 - mb, sx1, sy1), fill=(240, 120, 90, 90))
        u = eout(t / 0.6); tx = sx1 + 140; th = int(mb * 2.2)   # una tira, más alta que el margen
        d.rectangle((tx, sy1 - th, tx + 90, sy1), fill=(70, 48, 28, int(255 * u)), outline=TINTA + (int(255 * u),), width=3)
        d.line((sx0 - 120, sy1 - mb, tx + 160, sy1 - mb), fill=ROJO + (int(220 * u),), width=3)
        d.text((tx + 45, sy1 - th - 20), 'tira', font=F(FS, 46), fill=TINTA + (int(255 * u),), anchor='mb')
        d.text((sx0 + 20, sy1 + 30), 'margen', font=F(FS, 46), fill=ROJO + (int(255 * u),), anchor='lt')
        k = eout((t - 0.9) / 0.5)
        if k > 0: d.text((W / 2, 1000), 'DEMASIADO ESTRECHO', font=F(FT, 84), fill=ROJO + (int(255 * k),), anchor='mm')
    _rotulo(d, 'RECREACIÓN · esquema sin escala')
    return im.convert('RGB')


def esq_notas(t, dur, sem=0):
    """cuaderno con renglones de trazos abstractos, tachones y correcciones encima (no es el original ni su letra)"""
    BW, BH = int(W * 1.2), int(H * 1.2)
    key = ('notas', sem)
    if key not in _C:
        r = random.Random(100 + sem); pg = Image.new('RGBA', (BW, BH), (0, 0, 0, 0)); d = ImageDraw.Draw(pg)
        base = papel_grande().resize((BW, BH)).convert('RGBA'); pg.alpha_composite(base)
        for y in range(160, BH - 80, 64): d.line((120, y, BW - 120, y), fill=(120, 150, 190, 150), width=2)
        d.line((300, 60, 300, BH - 60), fill=(190, 80, 70, 160), width=3)
        trazos = []
        for y in range(160, BH - 120, 64):
            x = 330
            while x < BW - 260:
                lw = r.randint(70, 220); pts = []
                for k in range(0, lw, 6): pts.append((x + k, y - 14 - 10 * math.sin(k * 0.35 + r.random() * 2) * r.uniform(0.4, 1)))
                trazos.append((pts, r.random() < 0.16)); x += lw + r.randint(24, 46)
        _C[key] = (pg, trazos)
    pg, trazos = _C[key]; im = pg.copy(); d = ImageDraw.Draw(im)
    n = len(trazos); vis = int(n * min(1, 0.55 + t / max(0.5, dur) * 0.6))
    for i, (pts, tach) in enumerate(trazos[:vis]):
        d.line(pts, fill=(36, 30, 44, 235), width=4)
        if tach and i < vis - 6:
            d.line((pts[0][0] - 6, pts[0][1] + 2, pts[-1][0] + 6, pts[-1][1] - 2), fill=(36, 30, 44, 255), width=5)
            q = [(p[0], p[1] - 34) for p in pts[::2]]; d.line(q, fill=(36, 30, 44, 200), width=3)   # corrección encima
    z = 1.0 + 0.06 * ease(t / max(0.5, dur)); r = random.Random(sem); cx, cy = r.uniform(0.35, 0.65), r.uniform(0.35, 0.6)
    cw, ch = W * 1.15 / z, H * 1.15 / z; x0 = min(max(0, cx * BW - cw / 2), BW - cw); y0 = min(max(0, cy * BH - ch / 2), BH - ch)
    out = im.convert('RGB').resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch)).rotate(-1.5, resample=Image.BICUBIC, fillcolor=(150, 112, 66))
    _rotulo(ImageDraw.Draw(out, 'RGBA'), 'RECREACIÓN · no es el original')
    return out


def esq_cuero(t, dur):
    """primer plano dibujado de cuero oscuro con brillo de asfalto y ceniza gris que cae (no es una foto de las tiras)"""
    if 'cuero' not in _C:
        BW, BH = int(W * 1.15), int(H * 1.15); c = _cuero(BW, BH, 77).convert('RGB')
        g = _ruido(BH, BW, 78, 14); brillo = Image.fromarray((np.clip((g - 0.62) * 3, 0, 1) * 120).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))
        c.paste((120, 104, 80), (0, 0), brillo); _C['cuero'] = c
    c = _C['cuero']; z = 1.0 + 0.08 * ease(t / dur); cw, ch = W * 1.15 / z, H * 1.15 / z
    im = c.resize((W, H), Image.BILINEAR, box=((c.width - cw) / 2, (c.height - ch) / 2, (c.width + cw) / 2, (c.height + ch) / 2)).convert('RGBA')
    d = ImageDraw.Draw(im); r = random.Random(9)
    for _ in range(140):   # ceniza gris
        x = r.uniform(0, W); y0 = r.uniform(-H, H); v = r.uniform(40, 120); y = (y0 + v * t) % H; s = r.uniform(1.5, 4)
        d.ellipse((x - s, y - s, x + s, y + s), fill=(170, 166, 160, int(r.uniform(90, 200))))
    _rotulo(d)
    return im.convert('RGB')


def esq_rollo(t, dur, sem=0):
    """rollo genérico dibujado (dos varillas y columnas de trazos abstractos) con luz cálida; no es ningún manuscrito real"""
    key = ('rollo', sem)
    if key not in _C:
        BW, BH = int(W * 1.2), int(H * 1.2); im = oscuro().resize((BW, BH)).convert('RGBA'); d = ImageDraw.Draw(im); r = random.Random(sem + 50)
        x0, x1, y0, y1 = 300, BW - 300, 330, BH - 330
        n = _ruido(y1 - y0, x1 - x0, sem + 3, 6); hj = np.stack([214 + 20 * n, 186 + 18 * n, 136 + 14 * n], -1)
        im.paste(Image.fromarray(np.clip(hj, 0, 255).astype(np.uint8)), (x0, y0))
        for col in range((x1 - x0 - 80) // 300):
            cx = x0 + 60 + col * 300
            for i in range((y1 - y0 - 80) // 34):
                y = y0 + 50 + i * 34; d.line((cx, y, cx + r.randint(200, 250), y), fill=(70, 46, 26, 210), width=6)
        for x in (x0 - 40, x1 + 40):
            d.rounded_rectangle((x - 46, y0 - 90, x + 46, y1 + 90), 40, fill=(102, 64, 32, 255), outline=(50, 30, 14, 255), width=5)
        luz = Image.new('L', (BW, BH), 0); ImageDraw.Draw(luz).ellipse((BW * .2, BH * .05, BW * .8, BH * .95), fill=255)
        im = Image.composite(im, Image.new('RGBA', (BW, BH), (10, 7, 4, 255)), luz.filter(ImageFilter.GaussianBlur(220)).point(lambda v: 60 + int(v * 0.76)))
        _C[key] = im.convert('RGB')
    c = _C[key]; z = 1.0 + 0.10 * ease(t / dur); r = random.Random(sem); cx = r.uniform(0.4, 0.6)
    cw, ch = W * 1.2 / z, H * 1.2 / z; x0 = min(max(0, cx * c.width - cw / 2), c.width - cw); y0 = (c.height - ch) / 2
    out = c.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch)); _rotulo(ImageDraw.Draw(out, 'RGBA'))
    return out


def _textura_real():
    """cuero de las fotos de la tira (fragmento E, reprod. I. Dershowitz, CC BY 4.0): solo como textura de la reconstrucción"""
    if 'tex' not in _C:
        im = Image.open('/tmp/claude-0/s/239389360154/scratchpad/shap/img/foto_tira2.jpg').convert('RGB')
        w, h = im.size; g = im.crop((int(w * 0.12), int(h * 0.2), int(w * 0.88), int(h * 0.8))).convert('L'); from PIL import ImageOps; _C['tex'] = ImageOps.colorize(g, (24, 14, 6), (176, 140, 98))
    return _C['tex']


def esq_tiras15(t, dur, sem=0, desaparecer=False):
    """RECONSTRUCCIÓN de las 15 tiras: piezas de 9 × 18 cm con la textura de la foto real, luz rasante y cámara que se inclina"""
    tex = _textura_real(); BW, BH = int(W * 1.25), int(H * 1.25)
    key = ('t15', sem)
    if desaparecer or key not in _C:
        base = papel_grande().resize((BW, BH)).convert('RGBA'); r = random.Random(sem + 9)
        for i in range(15):
            c, f = i % 8, i // 8; x = 400 + c * 205 + (100 if f else 0) + r.randint(-10, 10); y = 250 + f * 470 + r.randint(-14, 14)
            tx = r.randint(0, max(1, tex.width - 200)); pz = tex.crop((tx, 0, tx + 200, min(tex.height, 400))).resize((165, 330))
            pz = pz.convert('RGBA'); mk = Image.new('L', pz.size, 0); dd = ImageDraw.Draw(mk)
            dd.polygon([(r.randint(0, 8), r.randint(0, 10)), (165 - r.randint(0, 8), r.randint(0, 10)), (165 - r.randint(0, 6), 330 - r.randint(0, 10)), (r.randint(0, 6), 330 - r.randint(0, 10))], fill=255)
            pz.putalpha(mk.filter(ImageFilter.GaussianBlur(1.2))); pz = pz.rotate(r.uniform(-5, 5), expand=True, resample=Image.BICUBIC)
            sh = Image.new('RGBA', pz.size, (25, 14, 6, 0)); sh.putalpha(pz.getchannel('A').point(lambda v: int(v * 0.55)).filter(ImageFilter.GaussianBlur(10)))
            if desaparecer:   # las tiras se desvanecen una a una
                al = 1 - ease((t - 0.3 - i * (max(0.5, dur - 1.1) / 15)) / 0.4)
                if al <= 0: continue
                pz.putalpha(pz.getchannel('A').point(lambda v, al=al: int(v * al))); sh.putalpha(sh.getchannel('A').point(lambda v, al=al: int(v * al)))
            base.alpha_composite(sh, (x + 12, y + 16)); base.alpha_composite(pz, (x, y))
            ImageDraw.Draw(base).text((x + pz.width / 2, y + pz.height + 30), str(i + 1), font=F(FG, 44), fill=TINTA + (255,), anchor='mm')
        luz = Image.new('L', (BW, BH), 0); ImageDraw.Draw(luz).ellipse((-BW * 0.3, -BH * 0.5, BW * 0.9, BH * 0.9), fill=255)
        base = Image.composite(base, Image.blend(base, Image.new('RGBA', (BW, BH), (20, 12, 6, 255)), 0.55), luz.filter(ImageFilter.GaussianBlur(260)))
        if desaparecer: im = base.convert('RGB')
        else: _C[key] = base.convert('RGB')
    if not desaparecer: im = _C[key]
    u = ease(t / max(0.5, dur))
    # cámara: inclinación en perspectiva que se endereza + acercamiento lento
    k = 0.05 * (1 - u); z = 1.0 + 0.08 * u; cw, ch = BW / 1.25 / z, BH / 1.25 / z; x0 = (BW - cw) / 2 + 40 * (1 - u); y0 = (BH - ch) / 2
    src = (x0 + cw * k, y0, x0, y0 + ch, x0 + cw, y0 + ch, x0 + cw * (1 - k), y0)
    out = im.transform((W, H), Image.QUAD, src, Image.BICUBIC)
    _rotulo(ImageDraw.Draw(out, 'RGBA'), 'RECONSTRUCCIÓN · tamaño y número según las fuentes de 1883')
    return out


def ficha_papel(tit, lineas, pie, etiqueta, t, sem=0):
    """resumen sobre papel con tinta (variante de la ficha oscura). Lleva su etiqueta visible: no imita un documento real"""
    im = papel(sem).convert('RGBA'); a = eout(t / 0.35); d = ImageDraw.Draw(im, 'RGBA')
    ew = d.textlength(etiqueta, font=F(FT, 38)) + 44
    d.rounded_rectangle((150, 120, 150 + ew, 176), 10, fill=(110, 76, 38, int(230 * a))); d.text((172, 148), etiqueta, font=F(FT, 38), fill=(250, 240, 220, int(255 * a)), anchor='lm')
    ft = 60
    while ft > 40 and d.textlength(tit, font=F(FT, ft)) > W - 340: ft -= 2
    d.text((150, 250), tit, font=F(FT, ft), fill=(96, 60, 24, int(255 * a)), anchor='lm')
    d.line((150, 300, W - 150, 300), fill=(120, 86, 46, int(200 * a)), width=3)
    vis = min(len(lineas), 1 + int(t / 0.9))
    for i, l in enumerate(lineas[:vis]):
        al = eout((t - i * 0.9) / 0.4); d.text((150, 420 + i * 120), l, font=F(FG, 82), fill=TINTA + (int(255 * al * a),), anchor='lm')
    d.text((150, H - 110), pie, font=F(FS, 44), fill=(92, 60, 28, int(235 * a)), anchor='lm')
    return im.convert('RGB')


# ------------------------------------------------------------------ estela de Mesha (dibujo propio, sin copiar el texto real)
_PIEZAS = [[(0, 0), (.45, 0), (.38, .3), (0, .26)], [(.45, 0), (1, 0), (1, .22), (.62, .34), (.38, .3)], [(0, .26), (.38, .3), (.33, .58), (0, .62)],
           [(.38, .3), (.62, .34), (.7, .6), (.33, .58)], [(.62, .34), (1, .22), (1, .64), (.7, .6)], [(0, .62), (.33, .58), (.42, 1), (0, 1)],
           [(.33, .58), (.7, .6), (.74, 1), (.42, 1)], [(.7, .6), (1, .64), (1, 1), (.74, 1)]]
def _estela(w, h):
    if ('est', w) in _C: return _C[('est', w)]
    n = _ruido(h, w, 61, 3); a = np.stack([52 + 26 * n, 50 + 24 * n, 54 + 24 * n, np.full_like(n, 255)], -1)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA'); m = Image.new('L', (w, h), 0); dm = ImageDraw.Draw(m)
    dm.rectangle((0, w // 2, w, h), fill=255); dm.ellipse((0, 0, w, w), fill=255); im.putalpha(m)
    d = ImageDraw.Draw(im); r = random.Random(62)
    for i in range(int((h - w * 0.35) // 24)):   # renglones de trazos abstractos (no reproducen la inscripción)
        y = int(w * 0.3) + i * 24; x = 26
        while x < w - 40:
            lw = r.randint(8, 22); d.line((x, y, x + lw, y + r.randint(-6, 6)), fill=(150, 146, 140, 255), width=3); x += lw + r.randint(6, 12)
    _C[('est', w)] = im; return im


def esq_estela(t, dur, modo='calco'):
    """modo calco: un papel húmedo cubre la piedra; rota: la piedra se parte en pedazos; rec: pedazos recolocados con el hueco rellenado"""
    im = papel(70).convert('RGBA'); w, h = 520, 860; x0, y0 = (W - w) // 2, 120; est = _estela(w, h); u = ease(t / max(0.5, dur * 0.8))
    if modo == 'calco':
        im.alpha_composite(est, (x0, y0)); k = eout(t / 1.2); hh = int(h * k)
        if hh > 2:
            pap = Image.new('RGBA', (w + 60, hh), (236, 228, 208, 235)); im.alpha_composite(pap, (x0 - 30, y0 - 10))
            rel = est.crop((0, 0, w, min(h, hh))).getchannel('R').point(lambda v: 255 if v > 120 else 0)   # las letras quedan marcadas en el papel
            im.paste((120, 110, 96), (x0, y0), rel)
        d = ImageDraw.Draw(im); d.text((W / 2, y0 + h + 40), 'calco: papel húmedo apretado contra las letras', font=F(FS, 46), fill=(92, 60, 28, 255), anchor='mt')
    else:
        rota = modo == 'rota'; rng = random.Random(63)
        if not rota:   # yeso del hueco: la silueta entera en tono claro debajo de los pedazos
            sil = Image.new('RGBA', (w, h), (214, 202, 178, 255)); sil.putalpha(est.getchannel('A')); im.alpha_composite(sil, (x0, y0))
        for i, pg in enumerate(_PIEZAS):
            if not rota and i in (1, 4, 6): continue   # dos pedazos que faltan: el texto se completa con el calco
            mk = Image.new('L', (w, h), 0); ImageDraw.Draw(mk).polygon([(px * w, py * h) for px, py in pg], fill=255)
            pz = est.copy(); pz.putalpha(ImageChops.multiply(est.getchannel('A'), mk))
            cx = sum(px for px, _ in pg) / len(pg) - 0.5; cy = sum(py for _, py in pg) / len(pg) - 0.5
            k = u if rota else 0.0; dx, dy = int(cx * 260 * k), int(cy * 110 * k - 30 * k)
            ang = rng.uniform(-14, 14) * k
            if abs(ang) > 0.1: pz = pz.rotate(ang, resample=Image.BICUBIC)
            im.alpha_composite(pz, (x0 + dx, y0 + dy))
        d = ImageDraw.Draw(im)
        if not rota: d.text((W / 2, y0 + h + 40), 'pedazos recuperados + el calco completan el texto', font=F(FS, 46), fill=(92, 60, 28, 255), anchor='mt')
    _rotulo(ImageDraw.Draw(im, 'RGBA'))
    return im.convert('RGB')
