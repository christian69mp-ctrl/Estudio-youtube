"""Antes / después del gancho de Puerto Hurraco (0-16,6 s) con el grafismo nuevo (grafismo_hp.py). Orden de Muse 23/12.
Uso: python3 gancho_v2.py [t …]   (con tiempos: fotogramas de prueba)
Salida: SALIDA/gancho_antes.mp4, SALIDA/gancho_despues.mp4, SALIDA/gancho_antes_despues.mp4 (uno encima del otro).
Mismo audio en los dos (el del largo), para comparar solo la imagen.
"""
import os, sys, subprocess, math
import numpy as np
from PIL import Image
sys.path.insert(0, '/home/user/Estudio-youtube/ESTUDIO/herramientas/video/montaje')
import motor as M, estilo_hp as S, grafismo_hp as G

AQUI = os.path.dirname(os.path.abspath(__file__))
LARGO = os.path.join(AQUI, 'SALIDA', 'puerto_hurraco_montaje.mp4')
FOTO = os.path.join(AQUI, '..', 'MATERIAL', 'fotos', 'pf4827988.jpg')
DUR = 16.6
W, H = M.W, M.H

TRAMOS = [
    (0.0, 5.0, 'hp_expediente', dict(rotulo='PUERTO HURRACO · 1990', lineas_previas=['Lo que dijeron al salir de casa,', 'según contaron después sus hermanas:'],
                                       frase='«Nos vamos de caza».', t_frase=0.25, t_subraya=1.8, nota='NO IBAN DE CAZA', t_nota=2.95,
                                       t_lacre=3.9, lacre='HP', zoom=1.05, foco=(0.5, 0.5))),
    (5.0, 8.9, 'hp_cronologia', dict(titulo='DOMINGO, 26 DE AGOSTO DE 1990', hitos=[
        dict(t=0.15, fecha='1961', texto='una muerte\na cuchilladas'),
        dict(t=0.9, fecha='1984', texto='un incendio'),
        dict(t=1.7, fecha='1990', texto='26 de agosto\nal atardecer')], cuenta=['+23 AÑOS', '+6 AÑOS'])),
    (8.9, 13.4, 'hp_plano', dict(titulo='LA SERENA · BADAJOZ', dur=3.2, foco=(0.55, 0.5), zoom=(1.0, 1.08), elementos=[
        dict(tipo='camino', pts=[(560, 790), (820, 690), (1060, 630), (1260, 520), (1400, 420)], t=0.0, d=0.4),
        dict(tipo='pin', xy=(600, 780), nombre='MONTERRUBIO DE LA SERENA', lado='b', t=0.15, d=0.3, size=38),
        dict(tipo='pin', xy=(1360, 410), nombre='PUERTO HURRACO', lado='t', t=0.45, d=0.3, size=48),
        dict(tipo='ruta', pts=[(640, 750), (900, 650), (1140, 580), (1330, 440)], t=0.55, d=0.4),
        dict(tipo='texto', xy=(880, 560), nombre='el pueblo de al lado', t=0.8, d=0.2, size=36, lacre=True)])),
    (13.4, DUR, 'hp_parallax', dict(foto=FOTO, horizonte=0.6, dir=1)),
]


def despues(t):
    img = Image.new('RGB', (W, H), S.CARBON)
    for a, b, tipo, p in TRAMOS:
        if a <= t < b or (t >= DUR - 1e-6 and b == DUR):
            img = M.ANIM[tipo](img, t - a, b - a, p)
    arr = np.asarray(img).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    return arr


def vineta():
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    return np.clip(1.08 - 0.32 * r ** 2, 0.55, 1)[..., None].astype(np.float32)


def main():
    os.makedirs(os.path.join(AQUI, 'SALIDA'), exist_ok=True)
    V = vineta(); rng = np.random.default_rng(3); grano = [rng.normal(0, 5, (H, W, 1)).astype(np.float32) for _ in range(6)]

    def frame(t):
        a = despues(t) * V * (1 + 0.015 * math.sin(t * 23) * math.sin(t * 7.3)) + grano[int(t * 8) % 6]
        if t < 0.2:
            a *= t / 0.2
        return np.clip(a, 0, 255).astype(np.uint8)
    if len(sys.argv) > 1:
        for t in sys.argv[1:]:
            Image.fromarray(frame(float(t))).save(os.path.join(AQUI, 'SALIDA', f'gancho_v2_t{t}.jpg'), quality=88)
        return
    sal = os.path.join(AQUI, 'SALIDA')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-t', str(DUR), '-i', LARGO, '-c:v', 'libx264', '-crf', '19', '-c:a', 'aac',
                    os.path.join(sal, 'gancho_antes.mp4')], check=True)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-t', str(DUR), '-i', LARGO, '-vn', '-c:a', 'aac', os.path.join(sal, 'gancho_audio.m4a')], check=True)
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
                          '-i', os.path.join(sal, 'gancho_audio.m4a'), '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'copy',
                          '-shortest', os.path.join(sal, 'gancho_despues.mp4')], stdin=subprocess.PIPE)
    for i in range(int(DUR * 30)):
        p.stdin.write(frame(i / 30).tobytes())
    p.stdin.close(); p.wait()
    fc = ("[0:v]scale=1280:720,drawtext=fontfile=/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/CourierPrime-Bold.ttf:"
          "text='ANTES':x=w-tw-30:y=h-th-30:fontsize=44:fontcolor=white:box=1:boxcolor=black@0.6[a];"
          "[1:v]scale=1280:720,drawtext=fontfile=/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/CourierPrime-Bold.ttf:"
          "text='DESPUÉS':x=w-tw-30:y=h-th-30:fontsize=44:fontcolor=white:box=1:boxcolor=black@0.6[b];[a][b]vstack[v]")
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', os.path.join(sal, 'gancho_antes.mp4'), '-i', os.path.join(sal, 'gancho_despues.mp4'),
                    '-filter_complex', fc, '-map', '[v]', '-map', '1:a', '-c:v', 'libx264', '-crf', '27', '-preset', 'slow', '-c:a', 'copy',
                    os.path.join(sal, 'gancho_antes_despues.mp4')], check=True)
    os.remove(os.path.join(sal, 'gancho_audio.m4a'))
    print('ok')


if __name__ == '__main__':
    main()
