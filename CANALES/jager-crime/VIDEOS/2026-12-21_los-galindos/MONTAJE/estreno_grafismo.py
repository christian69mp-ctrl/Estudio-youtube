"""Estreno del grafismo nuevo (grafismo_hp.py) en Los Galindos, sobre los bloques de voz ya grabados (3 y 4, ~2:14).
Orden de Muse 23/12/2026: plano del lugar, cronología con el tiempo contado, expediente con la frase subrayada y lacre,
parallax sobre fotos libres. Los bloques 1 y 2 están sin grabar; cuando existan, este grafismo pasa a escenas.py del largo.
Se corta «Si conoces a alguien… mándale este vídeo» (un solo CTA, D-ESTUDIO-041). Sin música bajo la voz.
Uso: python3 estreno_grafismo.py [t …]
"""
import os, sys, subprocess, math
import numpy as np
from PIL import Image
sys.path.insert(0, '/home/user/Estudio-youtube/ESTUDIO/herramientas/video/montaje')
import motor as M, estilo_hp as S, grafismo_hp as G

AQUI = os.path.dirname(os.path.abspath(__file__))
FOT = os.path.join(AQUI, '..', 'MATERIAL', 'fotos')
VOZ = os.path.join(AQUI, 'estreno_voz.wav')
CORTE = (124.2, 129.5)                     # «Si conoces… mándale este vídeo.»
DUR = 138.7 - (CORTE[1] - CORTE[0]) + 1.6
W, H = M.W, M.H
f = lambda n: os.path.join(FOT, n + '.jpg')

TRAMOS = [
    (0.0, 7.6, [('hp_cronologia', dict(titulo='LOS GALINDOS · PARADAS (SEVILLA)', hitos=[
        dict(t=0.1, fecha='1975', texto='22 de julio\n5 muertos'),
        dict(t=1.2, fecha='1983', texto='exhumación\nde los 5 cuerpos')], cuenta=['+8 AÑOS']))]),
    (7.6, 26.4, [('hp_expediente', dict(rotulo='AUTOPSIA · OCTUBRE DE 1983', lineas_previas=['Nueva autopsia de los cinco cuerpos,', 'firmada por el forense Luis Frontela.'],
                                         frase='José González no pudo ser el autor.', t_frase=11.6, t_subraya=13.6, nota='ERA OTRA VÍCTIMA', t_nota=16.0,
                                         t_lacre=17.4, lacre='HP', atribucion='Conclusión según la prensa (elDiario.es, Público)'))]),
    (26.4, 38.6, [('hp_parallax', dict(foto=f('pf10482823'), horizonte=0.66, dir=1, aviso='IMAGEN DE ARCHIVO · NO ES LOS GALINDOS'))]),
    (38.6, 51.3, [('hp_expediente', dict(rotulo='HIPÓTESIS · JUEZ ANTONIO MORENO', lineas_previas=['Móvil económico:'],
                                          frase='Un fraude millonario en la venta de trigo.', t_frase=1.6, t_subraya=4.6, nota='SOSPECHA, NO PRUEBA', t_nota=5.8))]),
    (51.3, 64.3, [('hp_plano', dict(titulo='CAMPIÑA DE SEVILLA · 1975', dur=4.0, foco=(0.6, 0.55), zoom=(1.0, 1.1), nota='ESQUEMA · NO A ESCALA · UBICACIÓN DEL CORTIJO APROXIMADA', elementos=[
        dict(tipo='camino', pts=[(300, 470), (700, 540), (1050, 600), (1300, 600), (1520, 540)], t=0.05, d=0.35),
        dict(tipo='pin', xy=(330, 470), nombre='SEVILLA', lado='t', t=0.15, d=0.25),
        dict(tipo='pin', xy=(1000, 610), nombre='ARAHAL', lado='b', t=0.3, d=0.25, size=34),
        dict(tipo='pin', xy=(1300, 600), nombre='PARADAS', lado='t', t=0.42, d=0.25),
        dict(tipo='pin', xy=(1500, 540), nombre='MARCHENA', lado='t', t=0.52, d=0.25, size=34),
        dict(tipo='casa', xy=(1360, 760, 90, 60), nombre='LOS GALINDOS', t=0.65, d=0.3, size=40),
        dict(tipo='texto', xy=(1405, 920), nombre='término de Paradas', t=0.8, d=0.2, size=32, lacre=True)]))]),
    (64.3, 79.6, [('hp_cronologia', dict(titulo='EL TIEMPO TAMBIÉN JUZGA', hitos=[
        dict(t=0.1, fecha='1975', texto='el crimen'),
        dict(t=5.0, fecha='1995', texto='prescribe\nsin juicio')], cuenta=['+20 AÑOS']))]),
    (79.6, 90.5, [('hp_parallax', dict(foto=f('pf2326787'), horizonte=0.62, dir=-1, aviso='IMAGEN DE ARCHIVO · NO ES LOS GALINDOS'))]),
    (90.5, 104.4, [('hp_expediente', dict(rotulo='LEYENDA DEL PUEBLO', lineas_previas=['Lo que se contó durante años:'],
                                           frase='«El asesino se lo confesó al cura».', t_frase=2.0, t_subraya=6.0, nota='NO ES VERDAD', t_nota=8.9))]),
    (104.4, 112.4, [('hp_parallax', dict(foto=f('pf10482823'), horizonte=0.66, dir=-1, aviso='IMAGEN DE ARCHIVO · NO ES LOS GALINDOS')),
                    ('hp_pregunta', dict(lineas=['EL ÚLTIMO CRIMEN IMPUNE', 'DE LA ESPAÑA FRANQUISTA'], pie='elDiario.es'))]),
    (112.4, 124.2, [('hp_consta', dict(titulo='LOS GALINDOS · HOJA DE RESUMEN', consta=['Cinco muertos', 'Una escena destruida',
                                       'Una versión oficial que culpó a una víctima', 'Un crimen prescrito (1995)'], no=['Quién fue', 'Por qué']))]),
    (124.2, DUR, [('hp_parallax', dict(foto=f('pf2326787'), horizonte=0.62, dir=1, aviso='IMAGEN DE ARCHIVO · NO ES LOS GALINDOS')),
                  ('hp_pregunta', dict(lineas=['¿QUIÉN CREES', 'QUE FUE?'], pie='Déjalo en los comentarios'))]),
]


def compo(t):
    img = Image.new('RGB', (W, H), S.CARBON)
    for a, b, capas in TRAMOS:
        if a <= t < b or (b == DUR and t >= DUR - 1e-6):
            for tipo, p in capas:
                img = M.ANIM[tipo](img, t - a, b - a, p)
    return img


def audio(sal):
    import audio_hp as A
    v = A.leer(VOZ)
    if v.ndim == 1:
        v = np.stack([v, v], 1)
    i0, i1 = int(CORTE[0] * A.SR), int(CORTE[1] * A.SR)
    y = np.concatenate([v[:i0], v[i1:]])
    n = int(DUR * A.SR); y = np.concatenate([y, np.zeros((max(0, n - len(y)), 2))])[:n]
    y = np.pad(y, ((int(0.35 * A.SR), 0), (0, 0)))[:n]
    y += A.filtro(A.R.normal(0, 1, (n, 2)), 60, 900, 0.004)
    for a, b, capas in TRAMOS:                                   # golpe sordo al lacrar o anotar
        for tipo, p in capas:
            for k in ('t_lacre', 't_nota'):
                if tipo == 'hp_expediente' and p.get(k) is not None:
                    g = A.golpe_sordo(0.45); j = int((a + p[k] + 0.35) * A.SR); y[j:j + len(g)] += g[:n - j]
    y /= max(1.0, np.abs(y).max() / 0.95)
    A.guardar(sal, y)


def main():
    V = np.clip(1.08 - 0.32 * ((np.mgrid[0:H, 0:W][1] - W / 2) ** 2 / (W / 2) ** 2 + (np.mgrid[0:H, 0:W][0] - H / 2) ** 2 / (H / 2) ** 2), 0.55, 1)[..., None].astype(np.float32)
    rng = np.random.default_rng(5); grano = [rng.normal(0, 5, (H, W, 1)).astype(np.float32) for _ in range(6)]

    def frame(t):
        tv = t - 0.35                                            # la voz entra a los 0,35 s
        a = np.asarray(compo(max(tv, 0))).astype(np.float32) * V * (1 + 0.015 * math.sin(t * 23) * math.sin(t * 7.3)) + grano[int(t * 8) % 6]
        if t < 0.3:
            a *= t / 0.3
        return np.clip(a, 0, 255).astype(np.uint8)
    os.makedirs(os.path.join(AQUI, 'SALIDA'), exist_ok=True)
    if len(sys.argv) > 1:
        for t in sys.argv[1:]:
            Image.fromarray(frame(float(t))).save(os.path.join(AQUI, 'SALIDA', f'estreno_t{t}.jpg'), quality=88)
        return
    wav = os.path.join(AQUI, 'SALIDA', 'estreno_mezcla.wav'); audio(wav)
    sal = os.path.join(AQUI, 'SALIDA', 'galindos_estreno_grafismo.mp4')
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
                          '-i', wav, '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-af', __import__('audio_hp').AF_LIMITE, '-c:a', 'aac', '-b:a', '192k', '-shortest', sal],
                         stdin=subprocess.PIPE)
    for i in range(int(DUR * 30)):
        p.stdin.write(frame(i / 30).tobytes())
    p.stdin.close(); p.wait(); os.remove(wav)
    print(sal)


if __name__ == '__main__':
    main()
