"""Montaje final del piloto (sin voz): capítulos + música por acto + diseño sonoro + acabado del canal.
- Música: music.py (propia, generada por código): un tema por capítulo; se corta a silencio 0,6 s antes de cada revelación.
- Sonido: síntesis propia vectorizada (whoosh, golpe grave, riser, boom, gota en la galería, viento, papel, sintonía del logo).
- Acabado: LUT dorada del canal, grano fino, viñeta y deriva de cámara de ±3 px; −14 LUFS y pico ≤ −1,5 dBTP."""
import os, json, subprocess, numpy as np, wave
S = '/tmp/claude-0/s/239389360154/scratchpad'; J = f'{S}/jaem'; CL = f'{J}/clips'
CAPS = ['PROLOGO', 'CAP1', 'CAP2', 'CAP3', 'CAP4', 'CAP5', 'CIERRE']
SR = 48000
LUT = f'{S}/m3d/archivos_dorado.cube'
SAL = f'{J}/piloto_jaemuaset_SIN_VOZ.mp4'


def env(n, a=0.01, r=0.3):
    t = np.arange(n) / SR; e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / max(r, 1e-4)); return e


def ruido_filtrado(n, f0, f1, seed=0):
    """ruido con un barrido de banda f0→f1 (por FFT a trozos)"""
    rng = np.random.default_rng(seed); x = rng.standard_normal(n); out = np.zeros(n); B = 4096
    for i in range(0, n, B):
        seg = x[i:i + B]; u = i / max(1, n); fc = f0 * (f1 / f0) ** u
        F = np.fft.rfft(seg); fr = np.fft.rfftfreq(len(seg), 1 / SR); g = np.exp(-((np.log(fr + 1) - np.log(fc)) ** 2) / 0.35)
        out[i:i + B] = np.fft.irfft(F * g, len(seg))
    return out / (np.abs(out).max() + 1e-9)


def sfx(tipo):
    if tipo == 'whoosh':
        n = int(0.7 * SR); x = ruido_filtrado(n, 250, 3500, 1); return 0.35 * x * np.sin(np.pi * np.linspace(0, 1, n)) ** 1.6
    if tipo == 'hit':
        n = int(1.2 * SR); t = np.arange(n) / SR; return 0.6 * np.sin(2 * np.pi * (58 - 18 * t) * t) * env(n, 0.004, 0.35) + 0.12 * ruido_filtrado(n, 900, 300, 2) * env(n, 0.002, 0.05)
    if tipo == 'boom':
        n = int(2.2 * SR); t = np.arange(n) / SR; return 0.8 * np.sin(2 * np.pi * (46 - 14 * t) * t) * env(n, 0.006, 0.7) + 0.35 * ruido_filtrado(n, 600, 80, 3) * env(n, 0.003, 0.5)
    if tipo == 'riser':
        n = int(1.6 * SR); x = ruido_filtrado(n, 300, 6000, 4); t = np.linspace(0, 1, n); return 0.25 * x * t ** 2 + 0.08 * np.sin(2 * np.pi * (110 + 330 * t ** 2) * np.arange(n) / SR) * t
    if tipo == 'drip':
        n = int(1.4 * SR); t = np.arange(n) / SR; d = 0.25 * np.sin(2 * np.pi * (1400 - 600 * t) * t) * env(n, 0.001, 0.06)
        eco = np.zeros(n); k = int(0.23 * SR); eco[k:] = d[:-k] * 0.4; eco[2 * k:] += d[:-2 * k] * 0.15; return d + eco
    if tipo == 'wind':
        n = int(3.0 * SR); return 0.12 * ruido_filtrado(n, 500, 700, 5) * np.sin(np.pi * np.linspace(0, 1, n))
    if tipo == 'paper':
        n = int(0.5 * SR); return 0.18 * ruido_filtrado(n, 3000, 5000, 6) * env(n, 0.01, 0.12)
    if tipo == 'logo':
        n = int(1.5 * SR); t = np.arange(n) / SR
        return (0.5 * np.sin(2 * np.pi * 55 * t) * np.exp(-6 * t) + 0.22 * np.sin(2 * np.pi * 880 * t) * np.exp(-9 * t) + 0.16 * np.sin(2 * np.pi * 1320 * t) * np.exp(-12 * t))
    return np.zeros(1)


def leer_wav(p):
    w = wave.open(p); n = w.getnframes(); ch = w.getnchannels(); sr = w.getframerate()
    x = np.frombuffer(w.readframes(n), np.int16).astype(np.float32) / 32768
    x = x.reshape(-1, ch).mean(1) if ch > 1 else x
    if sr != SR: x = np.interp(np.linspace(0, len(x) - 1, int(len(x) * SR / sr)), np.arange(len(x)), x)
    return x


def montar():
    # 1) vídeo crudo
    lst = f'{CL}/lista.txt'; open(lst, 'w').write(''.join(f"file '{CL}/{c}.mp4'\n" for c in CAPS))
    crudo = f'{CL}/crudo.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', crudo], check=True)
    # 2) línea de tiempo de eventos
    t0 = 0.0; ev = []; bloques = []; silencios = []
    temas = {'PROLOGO': 0, 'CAP1': 2, 'CAP2': 1, 'CAP3': 3, 'CAP4': 0, 'CAP5': 2, 'CIERRE': 1}
    for c in CAPS:
        e = json.load(open(f'{CL}/{c}_eventos.json')); bloques.append([t0, temas[c]])
        for x in e['eventos']:
            if x['tipo'] == 'silence': silencios.append(t0 + x['t'])
            else: ev.append((t0 + x['t'], x['tipo']))
        t0 += e['dur']
    DUR = t0
    # 3) música propia por acto
    cfg = f'{CL}/musica.json'; json.dump(dict(blocks=bloques, swells=[[t, 3] for t, k in ev if k in ('boom',)]), open(cfg, 'w'))
    mus_w = f'{CL}/musica.wav'
    subprocess.run(['python3', f'{S}/m2l/music.py', str(DUR + 1), cfg, mus_w], check=True)
    mus = leer_wav(mus_w)[:int(DUR * SR)]; mus = np.pad(mus, (0, max(0, int(DUR * SR) - len(mus))))
    g = np.ones_like(mus)
    for t in silencios:   # la música se va antes de la revelación y vuelve después
        a, b = int((t - 0.05) * SR), int((t + 0.65) * SR); g[max(0, a):min(len(g), b)] = 0.04
    g = np.convolve(g, np.ones(2400) / 2400, mode='same'); mus *= g
    # 4) sonido
    fx = np.zeros(int(DUR * SR) + SR * 3); cache = {}
    for t, k in ev:
        if k not in cache: cache[k] = sfx(k)
        x = cache[k]; i = int(t * SR); fx[i:i + len(x)] += x
    fx = fx[:len(mus)]
    mezcla = 0.55 * mus / (np.abs(mus).max() + 1e-9) + 0.75 * fx
    mezcla = np.stack([mezcla, mezcla], 1)
    pre = f'{CL}/mezcla_pre.wav'
    with wave.open(pre, 'w') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mezcla, -1, 1) * 32767).astype(np.int16).tobytes())
    norm = f'{CL}/mezcla.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-af', 'loudnorm=I=-14:TP=-2.5:LRA=11:linear=false,aresample=48000', norm], check=True)
    # 5) acabado de imagen + audio
    vf = (f"lut3d={LUT},eq=contrast=1.04:saturation=0.95,vignette=PI/5,noise=alls=5:allf=t+u,"
          f"crop=iw-16:ih-16:x='8+3*sin(t*1.3)':y='8+3*cos(t*1.1)',scale=1920:1080,format=yuv420p")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', crudo, '-i', norm, '-map', '0:v', '-map', '1:a', '-vf', vf, '-c:v', 'libx264', '-crf', '19',
                    '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', SAL], check=True)
    print('ok', SAL, round(DUR, 1), 's')
    return SAL


if __name__ == '__main__':
    montar()
