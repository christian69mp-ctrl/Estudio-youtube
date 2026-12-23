"""Auditoría D-ESTUDIO-047: busca planos quietos de más de 4 s muestreando a 5 fps (diferencia media entre fotogramas a 160×90).
Uso: python3 planos_quietos.py video.mp4 [umbral=1.2] [max_s=4]"""
import sys, subprocess, numpy as np
f = sys.argv[1]; um = float(sys.argv[2]) if len(sys.argv) > 2 else 1.2; mx = float(sys.argv[3]) if len(sys.argv) > 3 else 4.0
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', 'fps=5,scale=160:90,format=gray', '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.uint8).reshape(-1, 90, 160).astype(np.float32)
d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))
quieto = d < um; tramos = []; i = 0
while i < len(quieto):
    if quieto[i]:
        j = i
        while j < len(quieto) and quieto[j]: j += 1
        if (j - i) / 5 > mx: tramos.append((i / 5, j / 5))
        i = j
    else: i += 1
print(f'{f.split("/")[-1]}: {len(a)/5:.1f} s · tramos quietos > {mx} s: {len(tramos)}')
for a0, b0 in tramos: print(f'  {a0:7.1f}–{b0:7.1f} s ({b0-a0:.1f} s)')
