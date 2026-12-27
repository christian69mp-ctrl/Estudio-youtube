import sys, os, math
sys.path.insert(0, '/home/user/Estudio-youtube/ESTUDIO/herramientas/video/montaje')
from multiprocessing import Pool
import grafico_puerta as G
OUT = '/tmp/claude-0/s/681878284490/scratchpad/escena/puerta_anim'
FPS = 30
def lerp(a, b, k): return [a[i] + (b[i] - a[i]) * k for i in range(len(a))]
def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
TOMAS = {
 'D1': dict(dur=3.4, cam=((-1.35, 1.3, 2.7), (-0.95, 1.25, 1.55)), obj=((0.5, 1.0, 0), (-0.05, 1.15, 0)), foc=(1350, 1350)),
 'D2': dict(dur=3.0, cam=((-1.1, 1.3, 1.3), (-1.05, 1.28, 1.15)), obj=((-0.27, 1.17, 0.02), (-0.265, 1.17, 0.02)), foc=(3600, 3900), teclas=True),
 'D3': dict(dur=3.2, cam=((1.7, 1.25, 2.5), (1.45, 1.22, 2.15)), obj=((0.25, 1.05, 0), (0.2, 1.08, 0)), foc=(1250, 1250), parpadeo=True),
}
def frame(arg):
    nombre, i = arg; T = TOMAS[nombre]; n = int(round(T['dur'] * FPS)); u = ease(i / max(1, n - 1)); t = i / FPS
    G.FOCO = (-0.27, 1.17, 0.04) if nombre == 'D2' else (0.35, 1.2, 0)
    G.poner_camara(lerp(T['cam'][0], T['cam'][1], u), lerp(T['obj'][0], T['obj'][1], u), T['foc'][0] + (T['foc'][1] - T['foc'][0]) * u)
    gan = 1.0 + 0.12 * math.sin(t * 5)
    tecla = None
    if T.get('teclas'):
        k = int(t / 0.28)
        tecla = [1, 4, 7, 10][k] if k < 4 else None
    if T.get('parpadeo'):
        gan = 1.25 if (t % 0.5) < 0.25 else 0.35
    ruta = os.path.join(OUT, nombre, f'f_{i:05d}.jpg')
    G.main(ruta, textos=False, led_gan=gan, tecla=tecla)
if __name__ == '__main__':
    tareas = []
    for nombre, T in TOMAS.items():
        os.makedirs(os.path.join(OUT, nombre), exist_ok=True)
        if nombre != 'D2':
            continue
        tareas += [(nombre, i) for i in range(int(round(T['dur'] * FPS)))]
    with Pool(4) as p:
        p.map(frame, tareas, chunksize=4)
    print('ok', len(tareas))
