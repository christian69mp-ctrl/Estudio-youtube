"""Escena de prueba del capítulo 1 (Operaciones, 27/12): solo planos con imagen «en disco» o «generada», para validar animación, ritmo y sonido.
Sustitutos SOLO para la prueba: explosión sobre el diagrama del Serapeo (falta el grabado de 1856) y la arena sobre el coloso de Menfis (falta la esfinge).
uso: python3 escena_prueba.py → jaem/prueba_cap1.mp4"""
import os, sys, json, subprocess, numpy as np, wave
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan as PL, plan2 as P2, render as R, fases as FZ, montar as M, musica as MU

J = '/tmp/claude-0/s/239389360154/scratchpad/jaem'; CL = f'{J}/clips'
PL.G1856 = PL.DIAG; PL.ESFINGE = 'p4283326.jpg'          # sustitutos de la prueba
ok = lambda img: FZ.disponible(img) != 'DESCARGA MANUAL' or img.startswith(('EXPLOSION', 'ARENA'))
P2.PLAN2['PRUEBA'] = [e for e in P2.PLAN2['CAP1'] if all(ok(i) for i, _, _ in e['planos'])]
print('frases de la prueba:', len(P2.PLAN2['PRUEBA']), 'de', len(P2.PLAN2['CAP1']))
R.render_cap('PRUEBA')
dur = json.load(open(f'{CL}/PRUEBA_eventos.json'))['dur']
# audio: tema del capítulo 1 + SFX con la asignación aprobada
SR = M.SR; mus = MU.tema('CAP1', dur + 1, 11)
if MU.SR != SR: mus = np.interp(np.linspace(0, len(mus) - 1, int(len(mus) * SR / MU.SR)), np.arange(len(mus)), mus)
mus = mus[:int(dur * SR)]; mus = mus / (np.abs(mus).max() + 1e-9)
t = 0.0; ev = []; sil = []; cortes = 0
for p in R.expandir('PRUEBA'):
    cortes += 1
    for k in p['sfx'].split('+'):
        if k == 'silence': sil.append(t)
        elif k not in ('', 'none'): ev.append((t, k, p['img']))
    t += round(p['d'] * 30) / 30
g = np.ones_like(mus)
for s in sil: g[max(0, int((s - .05) * SR)):int((s + .65) * SR)] = 0.04
mus *= np.convolve(g, np.ones(2400) / 2400, mode='same')
B = M.banco(); asign, usos = M.asignar(ev, cortes, B); fx = np.zeros(len(mus) + SR * 6)
for t1, n, k, img, _ in asign:
    if n: x = B[n][1]; i = int(t1 * SR); fx[i:i + len(x)] += x
mez = 0.55 * mus + 0.75 * fx[:len(mus)]
pre = f'{CL}/prueba_pre.wav'
with wave.open(pre, 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(np.stack([mez, mez], 1), -1, 1) * 32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-af', 'loudnorm=I=-14:TP=-2.5:LRA=11', f'{CL}/prueba.wav'], check=True)
vf = (f"lut3d={M.LUT},eq=contrast=1.04:saturation=0.95,vignette=PI/5,noise=alls=5:allf=t+u,crop=iw-16:ih-16:x='8+3*sin(t*1.3)':y='8+3*cos(t*1.1)',scale=1920:1080,format=yuv420p")
sal = f'{J}/prueba_cap1.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{CL}/PRUEBA.mp4', '-i', f'{CL}/prueba.wav', '-map', '0:v', '-map', '1:a', '-vf', vf, '-c:v', 'libx264', '-crf', '19',
                '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', sal], check=True)
print('ok', sal, round(dur, 1), 's', '· SFX:', sum(1 for a in asign if a[1]), 'de', cortes, 'cortes')
