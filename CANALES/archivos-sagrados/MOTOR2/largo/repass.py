"""Re-pasada v3b (D-047): segmentos 3D con DOF + desenfoque de movimiento + cortes de voz + -14 LUFS.
uso: python3 repass.py PROY [a b ...]   (a b = tramos a quitar, en segundos del montaje)"""
import sys, json, subprocess, os
from multiprocessing import Process
P = sys.argv[1]; cuts = sys.argv[2:]; S = '/tmp/claude-0/s/239389360154/scratchpad'; D = f'{S}/m2l/{P}'
c = json.load(open(f'{D}/cfg.json')); src = open(f'{S}/{P}/render.py').read(); i = src.index('T = ['); j = src.index(']\n', i); T = eval(src[i + 4:j + 1])
R = {int(k) for k in c.get('rehook', {})}; K = set(c.get('keep_clips', [])); M = {int(k) for k in c.get('maps', {})}
L = [n for n in range(len(T)) if n not in R | M and not (T[n][1] == 'clip' and n in K) and T[n][1] != 'clipimg']
print('segmentos', len(L), L, flush=True)
def run(idx): subprocess.run(['python3', f'{S}/m2l/run_segs.py', P, ','.join(map(str, idx))], stdout=open(f'{D}/rp_{idx[0]}.log', 'w'), stderr=subprocess.STDOUT)
ps = [Process(target=run, args=(L[w::2],)) for w in range(2)]; [p.start() for p in ps]; [p.join() for p in ps]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{D}/list.txt', '-c', 'copy', f'{D}/mudo_v3b.mp4'], check=True, cwd=D)
lut = f'{S}/m3d/archivos_dorado.cube'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{D}/mudo_v3b.mp4', '-i', f'{D}/mezcla.wav', '-filter_complex', f"[0:v]tmix=frames=3:weights='1 2 1',lut3d={lut},noise=alls=4:allf=t,format=yuv420p[v]",
                '-map', '[v]', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-c:a', 'pcm_s16le', '-shortest', f'{D}/premix_v3b.mkv'], check=True)
out = f'{D}/{P}_v3b_MOTOR2_AUDIO-OK.mp4'
if cuts: subprocess.run(['python3', f'{S}/m2l/cut_av.py', f'{D}/premix_v3b.mkv', out] + cuts, check=True)
else: subprocess.run(['bash', f'{S}/audiook/norm4c.sh', f'{D}/premix_v3b.mkv', out], check=True)
print(subprocess.run(['python3', f'{S}/m2l/audit_quietos.py', out], capture_output=True, text=True).stdout)
print('ok', out)
