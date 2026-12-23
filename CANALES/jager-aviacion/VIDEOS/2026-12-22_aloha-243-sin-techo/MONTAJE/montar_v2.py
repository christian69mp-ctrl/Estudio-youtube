"""Aloha 243 con el MOTOR 2: python3 montar_v2.py [fotos t1 t2 ...]. No toca SALIDA/ (v1): escribe en SALIDA_V2/.
Vídeo con escenas_v2 + la misma mezcla de audio de la v1 (misma línea de tiempo) y recorte de 0,35 s (voz desde el fotograma 1)."""
import os, sys, subprocess
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/montaje'))
import escenas_v2
sys.modules['escenas'] = escenas_v2
import montar as MO
import tecnica_ja8
MO.ES = escenas_v2
MO.SAL = os.path.join(AQUI, 'SALIDA_V2'); os.makedirs(MO.SAL, exist_ok=True)

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'fotos':
        mo, _ = MO.motor()
        from PIL import Image
        for s in sys.argv[2:]:
            Image.fromarray(mo.frame(float(s))).save(os.path.join(MO.SAL, f'foto_{float(s):07.2f}.jpg'), quality=88)
        sys.exit()
    mo, _ = MO.motor()
    t0, t1 = 0.0, mo.dur
    n = 8; paso = (t1 - t0) / n
    with Pool(4) as p:
        fs = p.map(MO._trozo, [(i, t0 + i * paso, t0 + (i + 1) * paso) for i in range(n)])
    lst = os.path.join(MO.SAL, 'lista.txt'); open(lst, 'w').write(''.join(f"file '{f}'\n" for f in fs))
    mudo = os.path.join(MO.SAL, 'video_mudo.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', mudo], check=True)
    for f in fs:
        os.remove(f)
    mez = os.path.join(AQUI, 'SALIDA', 'aloha243_montaje.mp4')   # audio YA normalizado (-14 LUFS); mezcla.wav no lo está
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '0.35', '-i', mudo, '-ss', '0.35', '-i', mez, '-map', '0:v', '-map', '1:a:0',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest',
                    os.path.join(MO.SAL, 'aloha243_v2_final.mp4')], check=True)
    print('HECHO')
