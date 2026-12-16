"""Jager Aviación · vertical 01 (prueba de subida, 16/12/2026): gancho de Erebus (0–43,4 s) en 9:16.

Entrada: MONTAJE/SALIDA/erebus_montaje.mp4 renderizado solo hasta 43,4 s (ver PRODUCCION.md).
Composición: fondo con el propio plano desenfocado; vídeo 16:9 a lo ancho; título arriba; subtítulos palabra a palabra
abajo (tiempos de Whisper, MONTAJE/linea_tiempo.json); cierre de 3,6 s con la pregunta abierta.
Estilo Jager Aviación (D-ESTUDIO-020): B612 (letra de cabina), blanco y azul hielo, ámbar para la palabra activa.
"""
import os, sys, json, subprocess
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
AQUI = os.path.dirname(os.path.abspath(__file__))
VID = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(VID, '../../../../ESTUDIO/herramientas/video/montaje'))
import vertical as V

W, H, FPS = V.W, V.H, V.FPS
SRC = os.path.join(VID, 'MONTAJE', 'SALIDA', 'erebus_montaje.mp4')
SAL = os.path.join(AQUI, 'SALIDA'); os.makedirs(SAL, exist_ok=True)
T_FIN = 43.4            # «La otra acusó a la aerolínea de mentir.» termina en 42,75
CIERRE = 3.6
DUR = T_FIN + CIERRE
HIELO = (150, 210, 255)
AMBAR = (255, 190, 60)
FB = 'B612-Bold.ttf'
VY = 640                # borde superior del vídeo 16:9 (1080x608)

palabras = [(p[0], p[1], p[2]) for f in json.load(open(os.path.join(VID, 'MONTAJE', 'linea_tiempo.json')))
            for p in f['palabras'] if p[1] < T_FIN]


def bloques(ws, maxc=22):
    """Agrupa palabras en líneas cortas (máx. ~22 caracteres), cortando también en fin de frase."""
    out, cur = [], []
    for w in ws:
        if cur and (len(' '.join(x[0] for x in cur + [w])) > maxc or cur[-1][0][-1] in '.:?!'):
            out.append(cur); cur = []
        cur.append(w)
    if cur:
        out.append(cur)
    return out


BLQ = bloques(palabras)
F_SUB = V.fuente(FB, 64)
F_TIT = V.fuente(FB, 70)


def leer_frames():
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', SRC, '-t', str(T_FIN), '-vf', f'fps={FPS},scale=1080:608',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    n = 1080 * 608 * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield Image.frombytes('RGB', (1080, 608), b)


def titulo(base, t):
    a = V.capa_texto('¿POR QUÉ NO VIERON', F_TIT, borde=5, sombra=8)
    b = V.capa_texto('UN VOLCÁN DE 3.794 m?', F_TIT, relleno=HIELO, borde=5, sombra=8)
    p = V.prog(t, 0.0, 0.4)
    V.pegar(base, a, W / 2, 360, escala=0.9 + 0.1 * V.ease_out(p), alfa=p)
    V.pegar(base, b, W / 2, 455, escala=0.9 + 0.1 * V.ease_out(V.prog(t, 0.15, 0.55)), alfa=V.prog(t, 0.15, 0.55))


def subtitulo(base, t):
    for blq in BLQ:
        if blq[0][1] - 0.05 <= t <= blq[-1][2] + 0.25:
            # medir la línea y pintar palabra a palabra (la que suena, en ámbar)
            capas = [V.capa_texto(w[0].upper(), F_SUB, relleno=AMBAR if w[1] <= t <= w[2] + 0.05 else (255, 255, 255),
                                  borde=6, sombra=8) for w in blq]
            esp = 4
            tot = sum(c.width for c in capas) + esp * (len(capas) - 1)
            x = W / 2 - tot / 2
            for c in capas:
                V.pegar(base, c, x + c.width / 2, VY + 608 + 170)
                x += c.width + esp
            return


def fondo_de(fr):
    bg = fr.resize((int(1080 * 1920 / 608), 1920), Image.BILINEAR)
    x0 = (bg.width - W) // 2
    bg = bg.crop((x0, 0, x0 + W, H)).filter(ImageFilter.GaussianBlur(28))
    return ImageEnhance.Brightness(bg).enhance(0.38).convert('RGBA')


def marco(fr, t):
    im = fondo_de(fr)
    im.alpha_composite(fr.convert('RGBA'), (0, VY))
    titulo(im, t)
    subtitulo(im, t)
    V.pegar(im, V.capa_texto('JAGER AVIACIÓN', V.fuente(FB, 34), relleno=HIELO), W / 2, 1640, alfa=0.85)
    return im


def cierre(ultimo, t):
    im = fondo_de(ultimo)
    k = V.prog(t, T_FIN, T_FIN + 0.4)
    fr = ImageEnhance.Brightness(ultimo).enhance(1 - 0.6 * k).convert('RGBA')
    im.alpha_composite(fr, (0, VY))
    V.pegar(im, V.capa_texto('¿QUIÉN TENÍA RAZÓN?', V.fuente(FB, 78), relleno=HIELO, borde=6, sombra=10), W / 2, 450,
            escala=V.back_out(V.prog(t, T_FIN + 0.1, T_FIN + 0.5)))
    q = V.prog(t, T_FIN + 0.8, T_FIN + 1.2)
    V.pegar(im, V.capa_texto('LA HISTORIA COMPLETA,', V.fuente(FB, 56), borde=5, sombra=8), W / 2, VY + 608 + 150, alfa=q)
    V.pegar(im, V.capa_texto('MUY PRONTO EN YOUTUBE', V.fuente(FB, 56), borde=5, sombra=8), W / 2, VY + 608 + 230, alfa=q)
    V.pegar(im, V.capa_texto('JAGER AVIACIÓN', V.fuente(FB, 70), relleno=AMBAR, borde=5, sombra=8), W / 2, VY + 608 + 340,
            escala=V.back_out(V.prog(t, T_FIN + 1.2, T_FIN + 1.6)))
    return im


if __name__ == '__main__':
    mudo = os.path.join(SAL, 'mudo.mp4')
    w = V.Escritor(mudo, crf=27)
    i = 0; ultimo = None
    for fr in leer_frames():
        w.frame(marco(fr, i / FPS)); ultimo = fr; i += 1
    while i < int(DUR * FPS):
        w.frame(cierre(ultimo, i / FPS)); i += 1
    w.cerrar()
    # audio: el del montaje hasta T_FIN, con cola de música/efectos que se apaga en el cierre
    aud = os.path.join(SAL, 'audio.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-t', str(T_FIN), '-i', SRC, '-af',
                    f'apad=pad_dur={CIERRE},afade=t=out:st={T_FIN - 0.3}:d={CIERRE}', '-ar', '44100', aud], check=True)
    mb = V.unir(mudo, aud, os.path.join(SAL, 'aviacion_01_erebus.mp4'))
    print(f'ok · {mb:.1f} MB · {DUR:.1f} s')
