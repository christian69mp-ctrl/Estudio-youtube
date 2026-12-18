"""Jager Aviación · verticales 02–06 sacados de Erebus (16/12/2026). Mismo formato que el 01 (montar_vertical.py).

Cada vertical son uno o varios tramos del montaje largo (tiempos de la línea de tiempo), con título propio arriba,
subtítulos palabra a palabra y cierre. Requisitos: material restaurado y MONTAJE/SALIDA/mezcla.wav (montar.py audio + final).
Uso: python3 montar_verticales.py [02 03 ...]
"""
import os, sys, json, subprocess
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__))
VID = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(VID, '../../../../ESTUDIO/herramientas/video/montaje'))
sys.path.insert(0, os.path.join(VID, 'MONTAJE'))
import vertical as V
import montar_vertical as MV      # composición del 01: fondo, colores, fuentes

W, H, FPS = V.W, V.H, V.FPS
SAL = os.path.join(AQUI, 'SALIDA'); os.makedirs(SAL, exist_ok=True)
TMP = os.path.join(SAL, 'tmp'); os.makedirs(TMP, exist_ok=True)
MEZCLA = os.path.join(VID, 'MONTAJE', 'SALIDA', 'mezcla.wav')
CIERRE = 3.6

EP = {
    '02': dict(slug='el-avion-no-fallo', trozos=[(54.0, 101.3)],
               titulo=('EL AVIÓN', 'NO TENÍA NINGÚN FALLO'),
               cierre=('ESE FUE', 'EL PROBLEMA')),
    '03': dict(slug='la-correccion-de-madrugada', trozos=[(224.0, 288.6)],
               titulo=('LE CAMBIARON LA RUTA', 'Y NO LES AVISARON'),
               cierre=('UNA LÍNEA EN UN ORDENADOR', 'APUNTANDO A UN VOLCÁN')),
    '04': dict(slug='whiteout', trozos=[(386.6, 398.9), (411.7, 458.9)],
               titulo=('LA MONTAÑA', 'QUE NADIE PODÍA VER'),
               cierre=('SE LLAMA WHITEOUT', 'Y ENGAÑA AL OJO')),
    '05': dict(slug='seis-segundos', trozos=[(476.1, 528.9)],
               titulo=('LA ALARMA SONÓ', '6 SEGUNDOS ANTES'),
               cierre=('LAS ALARMAS DE ENTONCES', 'MIRABAN HACIA ABAJO')),
    '06': dict(slug='letania-de-mentiras', trozos=[(636.4, 687.5)],
               titulo=('EL JUEZ QUE ACUSÓ', 'A LA AEROLÍNEA'),
               cierre=('«UNA LETANÍA', 'ORQUESTADA DE MENTIRAS»')),
    # --- tanda 3 (17/12): PROTOCOLO_ENGANCHE — gancho a pantalla completa en el segundo 0, 30–40 s, voz desde el fotograma 1
    '07': dict(slug='la-ruta-de-sus-hijas', trozos=[(192.0, 223.7)],
               titulo=('COMPROBÓ LA RUTA', 'CON SUS HIJAS'), gancho=('COMPROBÓ LA RUTA', 'CON SUS HIJAS…', 'Y NO SIRVIÓ DE NADA'),
               cierre=('ESA LÍNEA YA', 'NO ERA VERDAD')),
    '08': dict(slug='precision-impecable', trozos=[(314.7, 321.7), (292.5, 314.6)],
               titulo=('LA MÁQUINA', 'NO SE EQUIVOCÓ'), gancho=('EL AVIÓN', 'NO FALLÓ', 'Y AUN ASÍ…'),
               cierre=('¿TE FIARÍAS', 'DE LA MÁQUINA?')),
    '09': dict(slug='las-fotos-de-los-pasajeros', trozos=[(364.5, 378.9), (459.1, 476.0)],
               titulo=('LAS FOTOS', 'DE LOS PASAJEROS'), gancho=('SUS FOTOS', 'DEMOSTRARON', 'LA VERDAD'),
               cierre=('EL AIRE ESTABA', 'DESPEJADO')),
    '10': dict(slug='la-cinta-que-no-existe', trozos=[(529.2, 544.3), (562.2, 579.4)],
               titulo=('LA GRABACIÓN', 'YA NO EXISTE'), gancho=('LA CINTA', 'DE CABINA', 'DESAPARECIÓ'),
               cierre=('¿ERROR', 'DEL PILOTO?')),
    '11': dict(slug='cuarenta-anos-despues', trozos=[(792.2, 823.9)],
               titulo=('40 AÑOS DESPUÉS', 'PIDIÓ PERDÓN'), gancho=('40 AÑOS', 'DESPUÉS', 'PIDIÓ PERDÓN'),
               cierre=('NINGUNA MÁQUINA', 'FALLÓ')),
}

GANCHO = 1.5   # segundos de gancho a pantalla completa


def pegar_gancho(im, fr, ep, t):
    """Segundo 0: el propio plano a pantalla completa (recorte con zoom lento) y el gancho en letra enorme."""
    from PIL import ImageEnhance, ImageFilter
    k = V.prog(t, 0, GANCHO)
    esc = 1920 / 608 * (1.0 + 0.06 * k)
    from PIL import Image as _I
    big = fr.resize((int(1080 * esc), int(608 * esc)), _I.BILINEAR)
    x0 = (big.width - W) // 2; y0 = (big.height - H) // 2
    cov = ImageEnhance.Brightness(big.crop((x0, y0, x0 + W, y0 + H)).filter(ImageFilter.GaussianBlur(3))).enhance(0.5).convert('RGBA')
    sal = V.prog(t, GANCHO - 0.25, GANCHO)
    for i, l in enumerate(ep['gancho']):
        rel = MV.AMBAR if i == len(ep['gancho']) - 1 else (255, 255, 255)
        tam = 118
        while tam > 60 and V.medir(l, V.fuente(MV.FB, tam))[0] > 960:
            tam -= 4
        c = V.capa_texto(l, V.fuente(MV.FB, tam), relleno=rel, borde=8, sombra=12)
        V.pegar(cov, c, W / 2, 760 + i * 150, escala=1.0 + 0.04 * (1 - V.ease_out(V.prog(t, 0, 0.3))))
    if sal > 0:
        cov.putalpha(cov.getchannel('A').point(lambda v: int(v * (1 - sal))))
    im.alpha_composite(cov)


PAL = [(p[0], p[1], p[2]) for f in json.load(open(os.path.join(VID, 'MONTAJE', 'linea_tiempo.json'))) for p in f['palabras']]


def _render_trozo(args):
    import render_util
    return render_util.trozo(*args)


def render_video(t0, t1, ruta):
    """Renderiza el montaje largo entre t0 y t1 (8 partes en paralelo) y lo baja a 1080x608."""
    n = 4; paso = (t1 - t0) / n
    partes = [(os.path.join(TMP, f'p{i}.mp4'), t0 + i * paso, t0 + (i + 1) * paso) for i in range(n)]
    with Pool(4) as p:
        p.map(_render_trozo, partes)
    lst = os.path.join(TMP, 'lista.txt'); open(lst, 'w').write(''.join(f"file '{x[0]}'\n" for x in partes))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', 'scale=1080:608',
                    '-c:v', 'libx264', '-crf', '18', ruta], check=True)


def frames(ruta):
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', ruta, '-vf', f'fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         stdout=subprocess.PIPE)
    n = 1080 * 608 * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield V.Image.frombytes('RGB', (1080, 608), b) if hasattr(V, 'Image') else __import__('PIL.Image').Image.frombytes('RGB', (1080, 608), b)


def componer(num):
    from PIL import Image, ImageEnhance
    ep = EP[num]
    # 1) vídeo de cada tramo
    clips, offs, acc = [], [], 0.0
    for k, (a, b) in enumerate(ep['trozos']):
        r = os.path.join(TMP, f'{num}_t{k}.mp4'); render_video(a, b, r); clips.append(r); offs.append((acc, a, b)); acc += b - a
    dur = acc
    # palabras en el tiempo del vertical
    ws = []
    for acc0, a, b in offs:
        ws += [(w, s - a + acc0, e - a + acc0) for w, s, e in PAL if s >= a - 0.05 and e <= b + 0.05]
    blq = MV.bloques(ws)

    def subt(base, t):
        for bq in blq:
            if bq[0][1] - 0.05 <= t <= bq[-1][2] + 0.25:
                capas = [V.capa_texto(w[0].upper(), MV.F_SUB, relleno=MV.AMBAR if w[1] <= t <= w[2] + 0.05 else (255, 255, 255),
                                      borde=6, sombra=8) for w in bq]
                tot = sum(c.width for c in capas) + 4 * (len(capas) - 1); x = W / 2 - tot / 2
                for c in capas:
                    V.pegar(base, c, x + c.width / 2, MV.VY + 608 + 170); x += c.width + 4
                return

    def titulo(base, t):
        a = V.capa_texto(ep['titulo'][0], MV.F_TIT, borde=5, sombra=8)
        b = V.capa_texto(ep['titulo'][1], MV.F_TIT, relleno=MV.HIELO, borde=5, sombra=8)
        p = V.prog(t, 0.0, 0.4); q = V.prog(t, 0.15, 0.55)
        V.pegar(base, a, W / 2, 360, escala=0.9 + 0.1 * V.ease_out(p), alfa=p)
        V.pegar(base, b, W / 2, 455, escala=0.9 + 0.1 * V.ease_out(q), alfa=q)

    mudo = os.path.join(TMP, f'{num}_mudo.mp4')
    w = V.Escritor(mudo, crf=27)
    i = 0; ultimo = None
    for clip in clips:
        p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', clip, '-vf', f'fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                             stdout=subprocess.PIPE)
        n = 1080 * 608 * 3
        while True:
            bts = p.stdout.read(n)
            if len(bts) < n:
                break
            fr = Image.frombytes('RGB', (1080, 608), bts); t = i / FPS
            im = MV.fondo_de(fr); im.alpha_composite(fr.convert('RGBA'), (0, MV.VY))
            titulo(im, t); subt(im, t)
            V.pegar(im, V.capa_texto('JAGER AVIACIÓN', V.fuente(MV.FB, 34), relleno=MV.HIELO), W / 2, 1640, alfa=0.85)
            if ep.get('gancho') and t < GANCHO:
                pegar_gancho(im, fr, ep, t)
            w.frame(im); ultimo = fr; i += 1
    while i < int((dur + CIERRE) * FPS):
        t = i / FPS
        im = MV.fondo_de(ultimo)
        k = V.prog(t, dur, dur + 0.4)
        im.alpha_composite(ImageEnhance.Brightness(ultimo).enhance(1 - 0.6 * k).convert('RGBA'), (0, MV.VY))
        V.pegar(im, V.capa_texto(ep['cierre'][0], V.fuente(MV.FB, 64), relleno=MV.HIELO, borde=6, sombra=10), W / 2, 400,
                escala=V.back_out(V.prog(t, dur + 0.1, dur + 0.5)))
        V.pegar(im, V.capa_texto(ep['cierre'][1], V.fuente(MV.FB, 64), relleno=MV.HIELO, borde=6, sombra=10), W / 2, 490,
                escala=V.back_out(V.prog(t, dur + 0.25, dur + 0.65)))
        q = V.prog(t, dur + 0.8, dur + 1.2)
        V.pegar(im, V.capa_texto('LA HISTORIA COMPLETA,', V.fuente(MV.FB, 56), borde=5, sombra=8), W / 2, MV.VY + 608 + 150, alfa=q)
        V.pegar(im, V.capa_texto('MUY PRONTO EN YOUTUBE', V.fuente(MV.FB, 56), borde=5, sombra=8), W / 2, MV.VY + 608 + 230, alfa=q)
        V.pegar(im, V.capa_texto('JAGER AVIACIÓN', V.fuente(MV.FB, 70), relleno=MV.AMBAR, borde=5, sombra=8), W / 2, MV.VY + 608 + 340,
                escala=V.back_out(V.prog(t, dur + 1.2, dur + 1.6)))
        w.frame(im); i += 1
    w.cerrar()
    # 2) audio: tramos de la mezcla del largo, unidos con fundidos cortos, cola de 3,6 s y normalizado a -14 LUFS
    ins = []; fc = ''
    for k, (a, b) in enumerate(ep['trozos']):
        ins += ['-ss', str(a), '-t', str(b - a), '-i', MEZCLA]
        fc += f'[{k}:a]afade=t=in:d=0.08,afade=t=out:st={b - a - 0.12}:d=0.12[a{k}];'
    fc += ''.join(f'[a{k}]' for k in range(len(ep['trozos']))) + f'concat=n={len(ep["trozos"])}:v=0:a=1,apad=pad_dur={CIERRE},' \
          f'afade=t=out:st={dur - 0.3}:d={CIERRE},loudnorm=I=-14:TP=-1.5:LRA=11[o]'
    aud = os.path.join(TMP, f'{num}.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + ins + ['-filter_complex', fc, '-map', '[o]', '-ar', '44100', aud], check=True)
    sal = os.path.join(SAL, f"aviacion_{num}_{ep['slug']}.mp4")
    mb = V.unir(mudo, aud, sal)
    print(f'{num} ok · {mb:.1f} MB · {dur + CIERRE:.1f} s', flush=True)


if __name__ == '__main__':
    for num in (sys.argv[1:] or sorted(EP)):
        componer(num)
