"""Rehace solo la pantalla final de un largo v2 y la empalma sobre el MP4 ya terminado (sin re-renderizar todo).
Uso: python3 empalme_final.py MONTAJE_DIR entrada.mp4 salida.mp4"""
import os, sys, subprocess
mon, ent, sal = sys.argv[1:4]
sys.path.insert(0, mon); os.chdir(mon)
import montar_v2 as V
M = V.M; t0 = M.VOZ + 0.6; n = int((M.TOTAL - t0) * V.FPS); i0 = int(t0 * V.FPS)
P, ts, caps_t, post = M.preparar()
fin = os.path.join(V.SAL, '_final.mp4')
pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{V.W}x{V.H}', '-r', str(V.FPS), '-i', '-',
                       '-vf', 'lut3d=' + V.A.lut_canal() + ',format=yuv420p', '-c:v', 'libx264', '-crf', '20', fin], stdin=subprocess.PIPE)
for k in range(n): pr.stdin.write(V.frame(i0 + k, P, ts, caps_t, post).tobytes())
pr.stdin.close(); pr.wait()
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', ent, '-itsoffset', '%.3f' % (i0 / V.FPS), '-i', fin, '-filter_complex', '[0:v][1:v]overlay=enable=gte(t\\,%.3f)[v]' % (i0 / V.FPS),
                '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', sal], check=True)
os.remove(fin); print('empalmado', sal)
