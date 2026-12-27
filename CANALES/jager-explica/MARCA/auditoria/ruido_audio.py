"""Busca tramos de ruido fuerte en el audio final: RMS (dBFS) y planitud espectral por ventana de 1 s."""
import sys, subprocess, numpy as np
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.float32); SR = 48000; malos = []; tabla = []
for i in range(len(x) // SR):
    w = x[i * SR:(i + 1) * SR]; rms = 20 * np.log10(np.sqrt(np.mean(w ** 2)) + 1e-9)
    P = np.abs(np.fft.rfft(w * np.hanning(len(w)))) ** 2 + 1e-12; fl = np.exp(np.mean(np.log(P))) / np.mean(P)
    tabla.append((i, rms, fl))
    if rms > -15 and fl > 0.25: malos.append((i, round(rms, 1), round(fl, 2)))
r = np.array([t[1] for t in tabla]); f = np.array([t[2] for t in tabla])
print(f'ventanas: {len(tabla)} · RMS medio {r.mean():.1f} dB · máx {r.max():.1f} dB · planitud media {f.mean():.3f} · máx {f.max():.2f}')
print('tramos de ruido fuerte (RMS > −15 dB y planitud > 0,25):', malos if malos else 'NINGUNO')
for a, b in [(26, 52), (655, 682)]:
    if b > len(r): continue
    print(f'{a}-{b} s: RMS máx {r[a:b].max():.1f} dB · planitud máx {f[a:b].max():.2f}')
