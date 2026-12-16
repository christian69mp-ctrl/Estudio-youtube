"""La Ruleta Caliente · verticales 02–07 (16/12/2026). Mismo estilo que el 01 (negro, carmesí, «fuego», ruleta neón).

Siempre apto para plataformas: sin personas, sin nada sexual, «+18» visible y cierre con la web.
No se afirma nada que no conste (precio, funciones concretas de la web): solo «videochat 1 a 1», «al azar», «+18».
Uso: python3 montar.py [02 03 ...]   (sin argumentos: todos)  →  SALIDA/ruleta_NN_*.mp4
     python3 montar.py fotos 03 1.0 5.0 ...
"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/montaje'))
sys.path.insert(0, os.path.join(AQUI, '../../2026-12-16_vertical-01-gira-la-ruleta/MONTAJE'))
import vertical as V
import audio as A
import montar as R1          # estilo de la marca (vertical 01): fondo, rueda, flecha, badge, final, colores

SAL = os.path.join(AQUI, 'SALIDA'); os.makedirs(SAL, exist_ok=True)
W, H, FPS = V.W, V.H, V.FPS
FUEGO, FB, NEGRO, CARMESI = R1.FUEGO, R1.FB, R1.NEGRO, R1.CARMESI

# ---------------------------------------------------------------- piezas
_cache = {}


def rueda_textos(textos):
    """Ruleta con una etiqueta por casilla (texto radial)."""
    k = tuple(textos)
    if k in _cache:
        return _cache[k]
    S = 900; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = S / 2; R = S / 2 - 40; n = len(textos)
    for i in range(n):
        a0 = i * 360 / n - 90 - 180 / n; a1 = a0 + 360 / n
        d.pieslice([c - R, c - R, c + R, c + R], a0, a1, fill=CARMESI if i % 2 == 0 else (30, 8, 14), outline=(255, 190, 80), width=3)
    glow = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([c - R - 14, c - R - 14, c + R + 14, c + R + 14], outline=(255, 80, 60, 255), width=22)
    im = Image.alpha_composite(glow.filter(ImageFilter.GaussianBlur(16)), im)
    for i, t in enumerate(textos):
        am = i * 360 / n - 90
        capa = V.capa_texto(t, V.fuente(FB, 46))
        capa = capa.rotate(-am, expand=True, resample=Image.BICUBIC)
        x, y = c + R * 0.62 * math.cos(math.radians(am)), c + R * 0.62 * math.sin(math.radians(am))
        im.alpha_composite(capa, (int(x - capa.width / 2), int(y - capa.height / 2)))
    d = ImageDraw.Draw(im)
    d.ellipse([c - R - 8, c - R - 8, c + R + 8, c + R + 8], outline=(255, 200, 120), width=8)
    d.ellipse([c - 110, c - 110, c + 110, c + 110], fill=NEGRO, outline=(255, 200, 120), width=6)
    _cache[k] = im
    return im


def tarjeta(num, texto, ancho=900):
    """Tarjeta numerada (consejo / paso)."""
    f = V.fuente(FB, 74)
    lineas = texto.split('\n')
    alto = 120 + 90 * len(lineas)
    im = Image.new('RGBA', (ancho, alto + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 10, ancho, alto + 10], radius=34, fill=(26, 8, 14, 235), outline=(255, 150, 60), width=5)
    V.pegar(im, V.capa_texto(num, V.fuente(FB, 120), gradiente=FUEGO), 110, 10 + alto / 2)
    for k, l in enumerate(lineas):
        capa = V.capa_texto(l, f)
        im.alpha_composite(capa, (210, int(10 + (alto - 90 * len(lineas)) / 2 + k * 90 - 8)))
    return im


# ---------------------------------------------------------------- episodios
# Cada escena: (t0, t1, tipo, datos). Tipos: lineas · tarjetas · rueda · badge · final
EP = {
    '02': dict(slug='reglas', dur=17.5, escenas=[
        (0.15, 2.6, 'lineas', ['3 REGLAS', 'DE ORO DEL', 'VIDEOCHAT']),
        (2.6, 12.4, 'tarjetas', [('1', 'No des datos\npersonales'), ('2', 'Respeto\nsiempre'), ('3', '¿No te gusta?\nGira otra vez')]),
        (12.4, 14.2, 'badge', None),
        (14.2, 17.5, 'final', None)]),
    '03': dict(slug='romper-el-hielo', dur=17.5, escenas=[
        (0.15, 2.6, 'lineas', ['¿NO SABES', 'QUÉ DECIR?', 'COPIA ESTO']),
        (2.6, 12.4, 'tarjetas', [('1', '«¿De dónde me\nhablas?»'), ('2', '«Cuéntame algo\nque no sepa nadie»'), ('3', '«¿Café o\ncerveza?»')]),
        (12.4, 14.2, 'badge', None),
        (14.2, 17.5, 'final', None)]),
    '04': dict(slug='como-funciona', dur=16.5, escenas=[
        (0.15, 2.4, 'lineas', ['ASÍ FUNCIONA', 'EN 3 PASOS']),
        (2.4, 11.4, 'tarjetas', [('1', 'Entra en\nla web'), ('2', 'Gira la\nruleta'), ('3', 'Habla 1 a 1\ncon alguien nuevo')]),
        (11.4, 13.2, 'badge', None),
        (13.2, 16.5, 'final', None)]),
    '05': dict(slug='que-te-toca', dur=16.0, escenas=[
        (0.15, 2.4, 'lineas', ['¿QUÉ TE', 'TOCA HOY?']),
        (2.4, 9.6, 'rueda', dict(textos=['RISAS', 'BUENA CHARLA', 'ALGUIEN NUEVO', '¿QUIÉN SABE?', 'RISAS', 'BUENA CHARLA', 'ALGUIEN NUEVO', '¿QUIÉN SABE?'], para=2)),
        (9.6, 12.0, 'lineas', ['COMENTA', 'QUÉ TE HA', 'SALIDO']),
        (12.0, 13.2, 'badge', None),
        (13.2, 16.0, 'final', None)]),
    '06': dict(slug='plan-viernes', dur=15.5, escenas=[
        (0.15, 2.6, 'lineas', ['VIERNES', 'NOCHE.', '¿PLAN?']),
        (2.6, 5.4, 'lineas', ['¿SOFÁ', 'Y SERIE', 'OTRA VEZ?']),
        (5.4, 9.0, 'rueda', dict(textos=['GIRA', 'GIRA', 'GIRA', 'GIRA', 'GIRA', 'GIRA'], para=0)),
        (9.0, 11.2, 'lineas', ['CONOCE A', 'ALGUIEN NUEVO']),
        (11.2, 12.6, 'badge', None),
        (12.6, 15.5, 'final', None)]),
    '07': dict(slug='al-azar', dur=16.0, escenas=[
        (0.15, 2.5, 'lineas', ['SIN PERFILES', 'SIN DESLIZAR']),
        (2.5, 4.8, 'lineas', ['SOLO', 'GIRAR', 'Y HABLAR']),
        (4.8, 9.6, 'rueda', dict(textos=['HOLA', '¿QUÉ TAL?', 'HOLA', '¿QUÉ TAL?', 'HOLA', '¿QUÉ TAL?'], para=1)),
        (9.6, 11.8, 'lineas', ['1 A 1', 'AL AZAR']),
        (11.8, 13.2, 'badge', None),
        (13.2, 16.0, 'final', None)]),
}


def angulo(x, n, para, vueltas=5):
    """Ángulo de giro (frena en la casilla «para», que queda bajo la flecha)."""
    total = 360 * vueltas + (360 - para * 360 / n) % 360
    return total * V.ease_out(x) ** 0.85


def frame(ep, t):
    im = R1.fondo(t)
    for t0, t1, tipo, dat in ep['escenas']:
        if not (t0 <= t < t1 + (0.0 if tipo != 'final' else 1)):
            continue
        if tipo == 'lineas':
            R1.texto_lineas(im, dat, t, t0, t1, cy=780 - 85 * (len(dat) - 2), tam=150)
        elif tipo == 'tarjetas':
            seg = (t1 - t0) / len(dat)
            for k, (n, txt) in enumerate(dat):
                a = t0 + k * seg
                p = V.prog(t, a, a + 0.35)
                if p <= 0:
                    continue
                sal = V.prog(t, t1 - 0.3, t1)
                V.pegar(im, tarjeta(n, txt), W / 2 - 900 * (1 - V.ease_out(p)) * (1 if k % 2 else -1), 620 + k * 330, alfa=(1 - sal) * min(1, p * 2))
        elif tipo == 'rueda':
            n = len(dat['textos']); dg = t1 - t0
            p = V.prog(t, t0, t0 + 0.5); sal = V.prog(t, t1 - 0.3, t1)
            x = V.prog(t, t0 + 0.6, t1 - 1.2)
            V.pegar(im, rueda_textos(dat['textos']), W / 2, 980, escala=V.back_out(p) * (1 - 0.2 * sal), rot=-angulo(x, n, dat['para']), alfa=1 - sal)
            V.pegar(im, V.capa_texto('RC', V.fuente(FB, 140), gradiente=FUEGO), W / 2, 980, escala=V.back_out(p), alfa=1 - sal)
            V.pegar(im, R1.flecha(), W / 2, 980 - 460 * V.back_out(p), escala=V.back_out(p), alfa=1 - sal)
            ts = t1 - 1.2
            if ts <= t < ts + 0.4:
                a = 1 - V.prog(t, ts, ts + 0.4)
                im = Image.alpha_composite(im, Image.new('RGBA', (W, H), (255, 220, 150, int(80 * a))))
        elif tipo == 'badge':
            R1.badge18(im, t, t0)
        elif tipo == 'final':
            R1.final(im, t, t0)
    return im


def audio(ep, ruta):
    dur = ep['dur']; N = int(dur * A.SR); mus = np.zeros((N, 2))
    bpm = 112; beat = 60 / bpm
    for k in range(int(dur / beat)):
        tk = k * beat
        A.poner(mus, tk, A.bombo(0.5, 120, 45, 0.2), 0.5)
        A.poner(mus, tk + beat / 2, A.ruido(0.05, 6000, 14000, 0.02), 0.15)
        nota = [45, 45, 48, 43][(k // 4) % 4]
        A.poner(mus, tk + beat / 2, A.tono(A.hz(nota), beat * 0.45, (1, .6, .3), tau=0.18), 0.22)
    for k in range(int(dur / (beat * 8)) + 1):
        for m in ([57, 60, 64] if k % 2 == 0 else [55, 59, 62]):
            A.poner(mus, k * beat * 8, A.tono(A.hz(m), beat * 8, (1, .3), tau=4, a=0.8), 0.05)
    fx = np.zeros((N, 2))
    for t0, t1, tipo, dat in ep['escenas']:
        if tipo == 'lineas':
            for k in range(len(dat)):
                A.poner(fx, t0 + 0.18 * k, A.pop(), 0.5)
        elif tipo == 'tarjetas':
            seg = (t1 - t0) / len(dat)
            for k in range(len(dat)):
                A.poner(fx, t0 + k * seg, A.whoosh(0.35), 0.45); A.poner(fx, t0 + k * seg + 0.3, A.pop(), 0.4)
        elif tipo == 'rueda':
            n = len(dat['textos']); ult = 0
            A.poner(fx, t0, A.whoosh(0.5), 0.6)
            for i in range(int((t0 + 0.6) * 1000), int((t1 - 1.2) * 1000), 4):
                tt = i / 1000; x = V.prog(tt, t0 + 0.6, t1 - 1.2)
                c = int(angulo(x, n, dat['para']) // (360 / n))
                if c != ult:
                    A.poner(fx, tt, A.clic(), 0.55); ult = c
            A.poner(fx, t1 - 2.8, A.riser(1.6), 0.4)
            A.poner(fx, t1 - 1.2, A.golpe(), 0.6); A.poner(fx, t1 - 1.2, A.campana(), 0.7)
        elif tipo == 'badge':
            A.poner(fx, t0, A.golpe(0.6), 0.6)
        elif tipo == 'final':
            A.poner(fx, t0, A.whoosh(0.6), 0.6); A.poner(fx, t0, A.campana(), 0.6)
    mezcla = A.reverb(mus, 1.6, 0.18) + fx
    f = int(0.6 * A.SR); mezcla[-f:] *= np.linspace(1, 0, f)[:, None]
    mezcla *= 0.85 / max(1e-6, np.abs(mezcla).max())
    A.guardar(ruta, mezcla)


def render(num):
    ep = EP[num]
    vid = os.path.join(SAL, f'mudo_{num}.mp4')
    w = V.Escritor(vid, crf=26)
    for i in range(int(ep['dur'] * FPS)):
        w.frame(frame(ep, i / FPS))
    w.cerrar()
    aud = os.path.join(SAL, f'audio_{num}.wav'); audio(ep, aud)
    sal = os.path.join(SAL, f"ruleta_{num}_{ep['slug']}.mp4")
    mb = V.unir(vid, aud, sal)
    os.remove(vid); os.remove(aud)
    print(f'{num} ok · {mb:.1f} MB · {ep["dur"]} s', flush=True)


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'fotos':
        ep = EP[sys.argv[2]]
        for s in sys.argv[3:]:
            frame(ep, float(s)).convert('RGB').save(os.path.join(SAL, f'foto_{sys.argv[2]}_{float(s):05.2f}.jpg'), quality=85)
        sys.exit()
    for num in (sys.argv[1:] or sorted(EP)):
        render(num)
