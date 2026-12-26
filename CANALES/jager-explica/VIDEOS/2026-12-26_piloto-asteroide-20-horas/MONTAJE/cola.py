"""Rehace el vídeo mudo desde el segundo T hasta el final (cuando cambia la duración). Uso: python3 cola.py T"""
import os, sys, subprocess
import piloto_ast as P
T = float(sys.argv[1]); ent = os.path.join(P.SAL, 'piloto_ast_mudo.mp4'); cola = os.path.join(P.SAL, '_cola.mp4'); sal = os.path.join(P.SAL, '_mudo_c.mp4')
i0, i1 = int(T * P.FPS), int(P.TOTAL * P.FPS)
pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{P.W}x{P.H}', '-r', str(P.FPS), '-i', '-', '-vf', 'lut3d=' + P.A.lut_canal() + ',format=yuv420p', '-c:v', 'libx264', '-crf', '18', cola], stdin=subprocess.PIPE)
for i in range(i0, i1): pr.stdin.write(P.frame(i).tobytes())
pr.stdin.close(); pr.wait()
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', ent, '-i', cola, '-filter_complex', f'[0:v]trim=0:{i0 / P.FPS:.3f},setpts=PTS-STARTPTS[a];[a][1:v]concat=n=2:v=1[v]', '-map', '[v]', '-c:v', 'libx264', '-preset', 'fast', '-crf', '19', '-pix_fmt', 'yuv420p', sal], check=True)
os.remove(cola); os.replace(sal, ent); print('cola rehecha')
