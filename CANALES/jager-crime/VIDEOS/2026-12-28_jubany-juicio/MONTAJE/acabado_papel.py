"""Segunda pasada de las animaciones de Jubany (Operaciones 28/12): que no parezcan plantilla.
Todo generado aquí (0 créditos, sin material de terceros):
  · papel propio de alta resolución: fibras, grano de pasta, manchas de humedad y foxing; la tinta se MULTIPLICA sobre él
    (absorbe la textura) y sangra un poco por los bordes
  · temblor de pluma: la tinta se desplaza con un campo de ruido suave que «hierve» cada 3 fotogramas (dibujo a mano)
  · la hoja descansa sobre una mesa oscura con sombra real y leve giro; parallax: mesa y hoja se mueven a distinta velocidad
  · cámara que empuja hacia el foco a lo largo del plano
  · luz cálida de flexo que barre el papel de izquierda a derecha; viñeta y grano
Uso: from acabado_papel import con_acabado; f2 = con_acabado(f, seed); f2(img, u, D, p) devuelve el fotograma terminado."""
import math
import numpy as np
from PIL import Image, ImageFilter
W, H = 1920, 1080
_C = {}

def _ruido(w, h, escala, seed, oct=4):
    r = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(oct):
        s = max(2, int(escala / 2 ** o)); g = r.normal(0, 1, (h // s + 2, w // s + 2)).astype(np.float32)
        g = np.asarray(Image.fromarray(g).resize((w, h), Image.BICUBIC)); out += g * amp; tot += amp; amp *= 0.5
    return out / tot

def papel(seed=11):
    k = ('papel', seed)
    if k in _C: return _C[k]
    r = np.random.default_rng(seed)
    base = np.array([232, 220, 197], np.float32)
    pasta = _ruido(W, H, 220, seed) * 9 + _ruido(W, H, 18, seed + 1, 2) * 5
    fib = np.zeros((H, W), np.float32)                                   # fibras: trazos cortos y finos
    from PIL import ImageDraw
    fi = Image.new('L', (W, H), 0); d = ImageDraw.Draw(fi)
    for _ in range(2600):
        x, y = r.uniform(0, W), r.uniform(0, H); a = r.uniform(0, math.pi); l = r.uniform(8, 34)
        d.line([(x, y), (x + l * math.cos(a), y + l * math.sin(a))], fill=int(r.uniform(30, 90)), width=1)
    fib = np.asarray(fi.filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) / 255
    hum = np.clip(_ruido(W, H, 520, seed + 2, 3) - 0.75, 0, None) * 22     # manchas de humedad
    fox = np.zeros((H, W), np.float32)                                    # foxing: puntitos óxido
    for _ in range(70):
        x, y, rr = int(r.uniform(0, W)), int(r.uniform(0, H)), r.uniform(2, 9)
        yy, xx = np.ogrid[max(0, y - 20):min(H, y + 20), max(0, x - 20):min(W, x + 20)]
        fox[max(0, y - 20):min(H, y + 20), max(0, x - 20):min(W, x + 20)] += np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * rr ** 2)) * r.uniform(10, 30)
    img = base[None, None, :] + pasta[..., None] - fib[..., None] * 14 - hum[..., None] * np.array([0.6, 0.9, 1.4]) - fox[..., None] * np.array([0.5, 0.9, 1.3])
    yy, xx = np.mgrid[0:H, 0:W]; borde = 1 - 0.22 * (np.maximum(np.abs(xx / W - 0.5), np.abs(yy / H - 0.5)) * 2) ** 4
    _C[k] = np.clip(img * borde[..., None], 0, 255).astype(np.float32); return _C[k]

def mesa(seed=12):
    k = ('mesa', seed)
    if k in _C: return _C[k]
    vet = _ruido(W, H, 60, seed, 3); vet2 = np.sin(np.linspace(0, 60, W)[None, :] + _ruido(W, H, 300, seed + 1, 2) * 6) * 0.5
    v = 0.5 + 0.25 * vet + 0.25 * vet2
    img = np.stack([30 + 26 * v, 20 + 16 * v, 15 + 10 * v], -1)
    _C[k] = img.astype(np.float32); return _C[k]

def _desplazar(a, campo_x, campo_y):
    h, w = a.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]
    xs = np.clip(xx + campo_x, 0, w - 1).astype(np.int32); ys = np.clip(yy + campo_y, 0, h - 1).astype(np.int32)
    return a[ys, xs]

def _campo(seed, amp):
    k = ('campo', seed, amp)
    if k not in _C: _C[k] = (_ruido(W, H, 90, seed, 2) * amp, _ruido(W, H, 90, seed + 50, 2) * amp)
    return _C[k]

def terminar(plano_rgb, u, D, seed=0, foco=(0.5, 0.55), empuje=0.06):
    """plano_rgb: el dibujo sobre papel liso PAPEL (232,220,197). Devuelve PIL RGB terminado."""
    a = np.asarray(plano_rgb.convert('RGB')).astype(np.float32)
    PAP = np.array([232, 220, 197], np.float32)
    # 1) temblor de pluma que «hierve» cada 3 fotogramas
    hv = int(u * 30) // 3 % 3
    cx, cy = _campo(seed * 10 + hv, 2.2)
    a = _desplazar(a, cx, cy)
    # 2) tinta multiplicada sobre papel propio + sangrado
    rel = np.clip(a / PAP, 0, 1.25)
    rel_bl = np.asarray(Image.fromarray(np.clip(rel * 200, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1))).astype(np.float32) / 200
    rel = np.minimum(rel, rel_bl * 0.35 + rel * 0.65)
    hoja = papel(11 + seed % 3) * rel
    # 3) luz de flexo que barre
    t = u / max(D, 0.1); lx = W * (0.25 + 0.5 * t); ly = H * 0.35
    yy, xx = np.mgrid[0:H, 0:W]
    luz = np.exp(-(((xx - lx) / (W * 0.55)) ** 2 + ((yy - ly) / (H * 0.75)) ** 2))
    hoja = hoja * (0.80 + 0.30 * luz[..., None] * np.array([1.06, 1.0, 0.86]))
    # 4) hoja sobre la mesa con sombra, giro y parallax; cámara que empuja
    z = 1 + empuje * (0.5 - 0.5 * math.cos(math.pi * min(1, u / max(D, 0.1))))
    hoja_im = Image.fromarray(np.clip(hoja, 0, 255).astype(np.uint8))
    esc = 0.93 * z; ang = -0.9 + 0.5 * t
    hw, hh = int(W * esc), int(H * esc)
    hoja_im = hoja_im.resize((hw, hh), Image.BILINEAR).rotate(ang, Image.BICUBIC, expand=True, fillcolor=None)
    m = Image.new('L', hoja_im.size, 0); m.paste(255, (0, 0, *hoja_im.size))
    m = Image.new('L', (hw, hh), 255).rotate(ang, Image.BICUBIC, expand=True)
    zm = 1 + empuje * 0.4 * (z - 1) / max(empuje, 1e-6)
    fondo = Image.fromarray(np.clip(mesa() * (0.75 + 0.45 * luz[..., None]), 0, 255).astype(np.uint8))
    fondo = fondo.resize((int(W * zm), int(H * zm)), Image.BILINEAR).crop((int((W * zm - W) * foco[0]), int((H * zm - H) * foco[1]), int((W * zm - W) * foco[0]) + W, int((H * zm - H) * foco[1]) + H))
    ox = int((W - hoja_im.size[0]) * foco[0] + (0.5 - foco[0]) * (z - 1) * W * 0.6); oy = int((H - hoja_im.size[1]) * foco[1] + (0.5 - foco[1]) * (z - 1) * H * 0.6)
    sombra = Image.new('L', (W, H), 0); sombra.paste(m, (ox + 18, oy + 26), m); sombra = sombra.filter(ImageFilter.GaussianBlur(22))
    fondo = Image.composite(Image.new('RGB', (W, H), (6, 4, 3)), fondo, sombra.point(lambda v: int(v * 0.75)))
    fondo.paste(hoja_im, (ox, oy), m)
    out = np.asarray(fondo).astype(np.float32)
    # 5) viñeta + grano
    vig = 1 - 0.38 * (((xx / W - 0.5) * 1.6) ** 2 + ((yy / H - 0.5) * 1.8) ** 2)
    out = out * np.clip(vig, 0.45, 1)[..., None] + np.random.default_rng(int(u * 30) + seed).normal(0, 5, (H, W, 1))
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

def con_acabado(f, seed=0, foco=(0.5, 0.55), empuje=0.06):
    import anim_jubany as A
    def g(img, u, D, p):
        viejo = A._fondo
        A._fondo = lambda L, seed=0, tono=None: L.paste(Image.new('RGBA', (W, H), (232, 220, 197, 255)), (0, 0))
        try:
            base = Image.new('RGB', (W, H), (232, 220, 197)); plano = f(base, u, D, p)
        finally:
            A._fondo = viejo
        return terminar(plano, u, D, seed, p.get('foco', foco), p.get('empuje', empuje))
    return g
