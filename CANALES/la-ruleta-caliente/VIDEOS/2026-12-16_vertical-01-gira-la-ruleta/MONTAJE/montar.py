"""La Ruleta Caliente · vertical 01 «Gira la ruleta» (prueba de subida, 16/12/2026).

Promoción de marca apta para plataformas: sin desnudos, sin insinuaciones, sin personas; «+18» visible.
Estilo propio de la marca: negro, carmesí y degradado «fuego» (amarillo → naranja → rojo); ruleta neón.
Uso: python3 montar.py   → SALIDA/ruleta_01_gira.mp4 (+ portada.jpg)
"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/montaje'))
import vertical as V
import audio as A

SAL = os.path.join(AQUI, 'SALIDA'); os.makedirs(SAL, exist_ok=True)
W, H, FPS = V.W, V.H, V.FPS
DUR = 16.0
FUEGO = [(255, 214, 64), (236, 40, 50)]
CARMESI = (196, 18, 48)
NEGRO = (14, 4, 8)
FB = 'BarlowCondensed-ExtraBold.ttf'

# Guion visual (segundos)
T_ROT_IN, T_GIRO0, T_GIRO1 = 2.4, 3.0, 8.0
FRASES = [  # (t0, t1, líneas)
    (0.15, 2.5, ['¿SIEMPRE HABLAS', 'CON LOS DE', 'SIEMPRE?']),
    (8.3, 10.9, ['VIDEOCHAT', '1 A 1']),
    (10.9, 13.2, ['CON ALGUIEN', 'NUEVO', 'AL AZAR']),
]


def fondo(t):
    """Negro con brillo carmesí que respira, y partículas tipo brasa."""
    y, x = np.mgrid[0:H:4, 0:W:4]
    cx, cy = W / 2, H * 0.48
    r = np.hypot(x - cx, (y - cy) * 0.8) / 900
    pul = 0.75 + 0.25 * math.sin(t * 2 * math.pi / 2.0)
    g = np.clip(1 - r, 0, 1) ** 2 * pul
    img = np.zeros(g.shape + (3,))
    for c in range(3):
        img[..., c] = NEGRO[c] + (CARMESI[c] - NEGRO[c]) * g * 0.55
    im = Image.fromarray(img.astype(np.uint8)).resize((W, H), Image.BILINEAR).convert('RGBA')
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(3)
    for i in range(46):
        x0 = rng.uniform(0, W); v = rng.uniform(40, 120); f = rng.uniform(0, 10)
        yy = H - ((t + f) * v) % (H + 200)
        xx = x0 + 18 * math.sin((t + f) * 1.3)
        s = rng.uniform(2, 5)
        a = int(140 * (0.5 + 0.5 * math.sin(t * 3 + f)))
        d.ellipse([xx - s, yy - s, xx + s, yy + s], fill=(255, 140 + int(rng.uniform(0, 80)), 40, a))
    return im


_rueda = None


def rueda():
    """Ruleta de 12 casillas (carmesí / negro), aro neón y centro con las iniciales."""
    global _rueda
    if _rueda is not None:
        return _rueda
    S = 900; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = S / 2; R = S / 2 - 40
    n = 12
    for i in range(n):
        a0 = i * 360 / n - 90; a1 = a0 + 360 / n
        d.pieslice([c - R, c - R, c + R, c + R], a0, a1, fill=CARMESI if i % 2 == 0 else (30, 8, 14), outline=(255, 190, 80), width=3)
        am = math.radians((a0 + a1) / 2)
        x, y = c + R * 0.78 * math.cos(am), c + R * 0.78 * math.sin(am)
        d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=(255, 214, 64))
    glow = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([c - R - 14, c - R - 14, c + R + 14, c + R + 14], outline=(255, 80, 60, 255), width=22)
    im = Image.alpha_composite(glow.filter(ImageFilter.GaussianBlur(16)), im)
    d = ImageDraw.Draw(im)
    d.ellipse([c - R - 8, c - R - 8, c + R + 8, c + R + 8], outline=(255, 200, 120), width=8)
    d.ellipse([c - 120, c - 120, c + 120, c + 120], fill=NEGRO, outline=(255, 200, 120), width=6)
    _rueda = im
    return im


def flecha():
    im = Image.new('RGBA', (120, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(10, 10), (110, 10), (60, 130)], fill=(255, 214, 64), outline=(255, 255, 255))
    return im


def angulo(t):
    """Giro con frenada: 5 vueltas y media que se detienen en T_GIRO1."""
    total = 360 * 5 + 195
    if t < T_GIRO0:
        return 0.0
    x = V.prog(t, T_GIRO0, T_GIRO1)
    return total * V.ease_out(x) ** 0.85


def texto_lineas(base, lineas, t, t0, t1, cy=470, tam=150):
    f = V.fuente(FB, tam)
    for k, l in enumerate(lineas):
        tk = t0 + 0.18 * k
        p = V.prog(t, tk, tk + 0.35)
        if p <= 0:
            continue
        salida = V.prog(t, t1 - 0.25, t1)
        capa = V.capa_texto(l, f, gradiente=FUEGO if k == len(lineas) - 1 else None, borde=6, color_borde=(0, 0, 0), sombra=10)
        V.pegar(base, capa, W / 2, cy + k * (tam * 1.02), escala=V.back_out(p) * (1 - 0.3 * salida), alfa=1 - salida)


def badge18(base, t, t0):
    p = V.prog(t, t0, t0 + 0.45)
    if p <= 0:
        return
    S = 420; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([20, 20, S - 20, S - 20], fill=(20, 6, 10), outline=(255, 214, 64), width=16)
    V.pegar(im, V.capa_texto('+18', V.fuente(FB, 190), gradiente=FUEGO), S / 2, S / 2 - 10)
    V.pegar(base, im, W / 2, 1000, escala=V.back_out(p))
    V.pegar(base, V.capa_texto('SOLO MAYORES DE EDAD', V.fuente(FB, 84), borde=5, sombra=8), W / 2, 1300, alfa=p)


def final(base, t, t0):
    p = V.prog(t, t0, t0 + 0.5)
    if p <= 0:
        return
    f1 = V.fuente(FB, 200); f2 = V.fuente(FB, 92)
    V.pegar(base, V.capa_texto('LA RULETA', f1, borde=8, sombra=12), W / 2, 760, escala=V.back_out(p))
    V.pegar(base, V.capa_texto('CALIENTE', f1, gradiente=FUEGO, borde=8, sombra=12), W / 2, 960, escala=V.back_out(V.prog(t, t0 + 0.15, t0 + 0.65)))
    q = V.prog(t, t0 + 0.6, t0 + 1.0)
    V.pegar(base, V.capa_texto('laruletacaliente.com', f2, borde=5, sombra=8), W / 2, 1180, alfa=q)
    V.pegar(base, V.capa_texto('+18', V.fuente(FB, 80), gradiente=FUEGO, borde=4), W / 2, 1320, alfa=q)


def frame(t):
    im = fondo(t)
    # ruleta: entra en T_ROT_IN, gira, se queda hasta 8,3 y sale hacia arriba pequeña
    if T_ROT_IN <= t < 8.6:
        p = V.prog(t, T_ROT_IN, T_ROT_IN + 0.5)
        sal = V.prog(t, 8.0, 8.6)
        cy = 980 - 300 * V.ease_in_out(sal)
        esc = V.back_out(p) * (1 - 0.55 * V.ease_in_out(sal))
        V.pegar(im, rueda(), W / 2, cy, escala=esc, rot=-angulo(t), alfa=1 - sal)
        V.pegar(im, V.capa_texto('RC', V.fuente(FB, 150), gradiente=FUEGO), W / 2, cy, escala=esc, alfa=1 - sal)
        if p > 0.5:
            V.pegar(im, flecha(), W / 2, cy - 460 * esc, escala=esc, alfa=1 - sal)
        if t < 3.4:
            V.pegar(im, V.capa_texto('GIRA LA RULETA', V.fuente(FB, 130), gradiente=FUEGO, borde=6, sombra=10),
                    W / 2, 330, escala=V.back_out(V.prog(t, 2.5, 2.85)), alfa=1 - V.prog(t, 3.1, 3.4))
        if 7.9 <= t < 8.4:   # destello al parar
            a = 1 - V.prog(t, 7.95, 8.4)
            fl = Image.new('RGBA', (W, H), (255, 220, 150, int(90 * a)))
            im = Image.alpha_composite(im, fl)
    for t0, t1, ls in FRASES:
        if t0 <= t < t1:
            texto_lineas(im, ls, t, t0, t1, cy=760 if t0 > 5 else 640, tam=170 if t0 > 5 else 128)
    if 13.2 <= t < 15.0:
        badge18(im, t, 13.2)
    if t >= 14.6:
        final(im, t, 14.6)
    return im


def audio():
    N = int(DUR * A.SR); mus = np.zeros((N, 2))
    bpm = 112; beat = 60 / bpm
    # base: bombo + bajo pulsante en la menor, entra fuerte al parar la ruleta
    for k in range(int(DUR / beat)):
        tk = k * beat
        gan = 0.35 if tk < T_GIRO1 else 0.7
        A.poner(mus, tk, A.bombo(0.5, 120, 45, 0.2), gan)
        A.poner(mus, tk + beat / 2, A.ruido(0.05, 6000, 14000, 0.02), 0.18 * (1 if tk >= 2.4 else 0.4))
        nota = [45, 45, 48, 43][(k // 4) % 4]
        A.poner(mus, tk + beat / 2, A.tono(A.hz(nota), beat * 0.45, (1, .6, .3), tau=0.18), 0.22)
    # pad suave
    for k in range(int(DUR / (beat * 8)) + 1):
        tk = k * beat * 8
        for m in ([57, 60, 64] if k % 2 == 0 else [55, 59, 62]):
            A.poner(mus, tk, A.tono(A.hz(m), beat * 8, (1, .3), tau=4, a=0.8), 0.05)
    fx = np.zeros((N, 2))
    # tics de la ruleta: uno por casilla que pasa por la flecha
    ult = 0
    for i in range(int(T_GIRO0 * 1000), int(T_GIRO1 * 1000), 4):
        t = i / 1000; c = int(angulo(t) // 30)
        if c != ult:
            A.poner(fx, t, A.clic(), 0.55); ult = c
    A.poner(fx, T_ROT_IN, A.whoosh(0.5), 0.6)
    A.poner(fx, T_GIRO1 - 1.6, A.riser(1.6), 0.5)
    A.poner(fx, T_GIRO1, A.golpe(), 0.7)
    A.poner(fx, T_GIRO1, A.campana(), 0.8)
    for t0, _, ls in FRASES:
        for k in range(len(ls)):
            A.poner(fx, t0 + 0.18 * k, A.pop(), 0.5)
    A.poner(fx, 13.2, A.golpe(0.6), 0.6)
    A.poner(fx, 14.6, A.whoosh(0.6), 0.6)
    A.poner(fx, 14.6, A.campana(), 0.6)
    mezcla = A.reverb(mus, 1.6, 0.18) + fx
    f = int(0.6 * A.SR); mezcla[-f:] *= np.linspace(1, 0, f)[:, None]
    mezcla *= 0.85 / max(1e-6, np.abs(mezcla).max())
    ruta = os.path.join(SAL, 'audio.wav'); A.guardar(ruta, mezcla)
    return ruta


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'fotos':
        for s in sys.argv[2:]:
            frame(float(s)).convert('RGB').save(os.path.join(SAL, f'foto_{float(s):05.2f}.jpg'), quality=85)
        sys.exit()
    vid = os.path.join(SAL, 'mudo.mp4')
    w = V.Escritor(vid, crf=26)
    for i in range(int(DUR * FPS)):
        w.frame(frame(i / FPS))
    w.cerrar()
    mb = V.unir(vid, audio(), os.path.join(SAL, 'ruleta_01_gira.mp4'))
    frame(15.6).convert('RGB').save(os.path.join(SAL, 'ruleta_01_portada.jpg'), quality=90)
    print(f'ok · {mb:.1f} MB')
