"""Acabado de cine de HistoriasProhibidas (D-ESTUDIO-042 §4): LUT sepia FIJA del canal, desenfoque de movimiento,
grano, viñeta y el aviso «RECREACIÓN». Mismo LUT para todo lo nuevo del canal (3D, fotos y vídeo de archivo).

Uso: python3 acabado.py carpeta_fotogramas salida.mp4 [--nota "RECREACIÓN · …"] [--audio a.wav] [--fps 60]  (la maqueta se renderiza a 60 fps)
     python3 acabado.py --lut   (regenera hp_sepia.cube)
"""
import os, sys, subprocess
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
LUT = os.path.join(AQUI, 'hp_sepia.cube')
FUENTE = os.path.join(AQUI, '..', '..', 'fuentes', 'CourierPrime-Bold.ttf')


def crear_lut(n=33):
    """Sepia de archivo: luminancia → rampa sepia (sombras tabaco, luces hueso), con un 18 % del color original y
    el rojo lacre protegido (los rojos saturados conservan más color para que las marcas sigan leyéndose)."""
    os_ = np.array([24, 19, 16]) / 255; cl = np.array([238, 222, 192]) / 255
    lineas = ['TITLE "HP sepia archivo"', f'LUT_3D_SIZE {n}']
    for b in range(n):
        for g in range(n):
            for r in range(n):
                c = np.array([r, g, b]) / (n - 1)
                y = 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]
                y = np.clip((y - 0.5) * 1.12 + 0.5, 0, 1)                       # contraste
                sep = os_ + (cl - os_) * y ** 0.95
                rojo = np.clip((c[0] - max(c[1], c[2])) * 2.2, 0, 1)              # protege el lacre
                mezcla = 0.18 + 0.55 * rojo
                o = sep * (1 - mezcla) + c * mezcla
                lineas.append('%.5f %.5f %.5f' % tuple(np.clip(o, 0, 1)))
    open(LUT, 'w').write('\n'.join(lineas) + '\n')
    return LUT


def acabar(carpeta, salida, nota=None, audio=None, fps=60):
    if not os.path.exists(LUT):
        crear_lut()
    vf = ["tmix=frames=2:weights='1 1'", "fps=30",                                     # desenfoque de movimiento: render a 60 fps, mezcla de 2 → 30 fps
          f"lut3d='{LUT}'",
          "noise=alls=7:allf=t",                                                     # grano
          "vignette=PI/5"]
    if nota:
        nota = nota.replace(':', '\\:').replace("'", "\u2019")
        vf.append(f"drawtext=fontfile='{FUENTE}':text='{nota}':x=w-tw-46:y=h-th-34:fontsize=24:fontcolor=0xF0E6D2@0.8")
    cmd = ['ffmpeg', '-loglevel', 'error', '-y', '-framerate', str(fps), '-i', os.path.join(carpeta, 'f_%05d.jpg')]
    if audio:
        cmd += ['-i', audio]
    cmd += ['-vf', ','.join(vf), '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p']
    if audio:
        sys.path.insert(0, os.path.join(AQUI, '..')); import audio_hp as A
        cmd += ['-af', A.AF_LIMITE, '-c:a', 'aac', '-b:a', '192k', '-shortest']
    cmd.append(salida)
    subprocess.run(cmd, check=True)
    return salida


if __name__ == '__main__':
    if sys.argv[1] == '--lut':
        print(crear_lut()); sys.exit()
    a = sys.argv[1:]
    op = lambda k: a[a.index(k) + 1] if k in a else None
    print(acabar(a[0], a[1], op('--nota'), op('--audio'), int(op('--fps') or 60)))
