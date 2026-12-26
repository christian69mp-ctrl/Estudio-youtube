"""Rehace solo unos tramos del vídeo mudo del piloto y los pega encima. Uso: python3 empalme.py t0-t1 [t0-t1 …]"""
import os, sys, subprocess
import piloto_ast as P
ent = os.path.join(P.SAL, 'piloto_ast_mudo.mp4'); sal = os.path.join(P.SAL, 'piloto_ast_mudo_b.mp4')
tr = [tuple(map(float, x.split('-'))) for x in sys.argv[1:]]; entradas, filtros, prev = ['-i', ent], [], '[0:v]'
for k, (a, b) in enumerate(tr):
    f = os.path.join(P.SAL, f'_t{k}.mp4'); i0, n = int(a * P.FPS), int((b - a) * P.FPS)
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{P.W}x{P.H}', '-r', str(P.FPS), '-i', '-', '-vf', 'lut3d=' + P.A.lut_canal() + ',format=yuv420p', '-c:v', 'libx264', '-crf', '18', f], stdin=subprocess.PIPE)
    for j in range(n): pr.stdin.write(P.frame(i0 + j).tobytes())
    pr.stdin.close(); pr.wait()
    entradas += ['-itsoffset', '%.3f' % (i0 / P.FPS), '-i', f]
    filtros.append(f'{prev}[{k + 1}:v]overlay=enable=between(t\\,{i0 / P.FPS:.3f}\\,{(i0 + n) / P.FPS - 0.001:.3f})[v{k}]'); prev = f'[v{k}]'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + entradas + ['-filter_complex', ';'.join(filtros), '-map', prev, '-c:v', 'libx264', '-preset', 'fast', '-crf', '19', '-pix_fmt', 'yuv420p', sal], check=True)
for k in range(len(tr)): os.remove(os.path.join(P.SAL, f'_t{k}.mp4'))
os.replace(sal, ent); print('empalmado')
