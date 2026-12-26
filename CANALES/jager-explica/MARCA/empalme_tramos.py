"""Rehace solo unos tramos del vídeo mudo de un largo v2/v3 y los pega encima (sin re-renderizar todo).
Uso: python3 empalme_tramos.py MONTAJE_DIR entrada_mudo.mp4 salida_mudo.mp4 t0-t1 [t0-t1 …]"""
import os, sys, subprocess
mon, ent, sal = sys.argv[1:4]; tramos = [tuple(map(float, x.split('-'))) for x in sys.argv[4:]]
sys.path.insert(0, mon); os.chdir(mon)
import montar_v2 as V
M = V.M; P, ts, caps_t, post = M.preparar()
entradas, filtros, prev = ['-i', ent], [], '[0:v]'
for k, (a, b) in enumerate(tramos):
    f = os.path.join(V.SAL, f'_tramo{k}.mp4'); i0, n = int(a * V.FPS), int((b - a) * V.FPS)
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{V.W}x{V.H}', '-r', str(V.FPS), '-i', '-',
                           '-vf', 'lut3d=' + V.A.lut_canal() + ',format=yuv420p', '-c:v', 'libx264', '-crf', '18', f], stdin=subprocess.PIPE)
    for j in range(n): pr.stdin.write(V.frame(i0 + j, P, ts, caps_t, post).tobytes())
    pr.stdin.close(); pr.wait()
    entradas += ['-itsoffset', '%.3f' % (i0 / V.FPS), '-i', f]
    filtros.append(f'{prev}[{k + 1}:v]overlay=enable=between(t\\,{i0 / V.FPS:.3f}\\,{(i0 + n) / V.FPS - 0.001:.3f})[v{k}]'); prev = f'[v{k}]'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + entradas + ['-filter_complex', ';'.join(filtros), '-map', prev, '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', sal], check=True)
for k in range(len(tramos)): os.remove(os.path.join(V.SAL, f'_tramo{k}.mp4'))
print('empalmado', sal)
