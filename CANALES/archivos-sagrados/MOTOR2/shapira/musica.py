"""Música propia del piloto (generada por código, sin derechos de terceros). Un tema DISTINTO por capítulo
(tonalidad, modo, tímbrica y pulso propios) y variación cada ~60 s (entran/salen capas, cambia el orden de acordes),
para que no haya bucles audibles (regla 5 de variedad sonora).
uso: python3 musica.py bloques.json salida.wav    bloques: {"bloques": [[t0, t1, "TEMA"], ...], "silencios": [t, ...]}"""
import sys, json, wave, numpy as np
SR = 44100
def f(m): return 440 * 2 ** ((m - 69) / 12)

# tema: raíz MIDI, acordes (en semitonos sobre la raíz), capas y tempo del pulso (s)
TEMAS = {
    'PROLOGO': dict(raiz=50, acordes=[[0, 1, 7], [0, 3, 7], [0, 1, 5], [-2, 3, 7]], capas=['dron', 'pulso', 'braam'], pulso=0.85),   # Re frigio
    'ANTE':    dict(raiz=40, acordes=[[0, 3, 7], [0, 1, 5], [-2, 3, 7], [0, 3, 8]], capas=['dron', 'arpa_lenta'], pulso=0.0),          # Mi menor, antigüedad (la piedra)
    'CAP1':    dict(raiz=45, acordes=[[0, 3, 7], [-4, 0, 3], [-2, 2, 5], [-5, -1, 2]], capas=['pad', 'arpa'], pulso=0.0),           # La menor
    'CAP2':    dict(raiz=41, acordes=[[0, 4, 7], [2, 5, 9], [-3, 0, 4], [5, 9, 12]], capas=['pad', 'campana'], pulso=0.0),           # Fa mayor, noble
    'CAP3':    dict(raiz=52, acordes=[[0, 1, 7], [0, 3, 8], [-1, 3, 6], [0, 1, 5]], capas=['dron', 'susurro', 'arpa_lenta'], pulso=0.0),  # Mi frigio, misterio
    'CAP4':    dict(raiz=48, acordes=[[0, 3, 7], [0, 3, 8], [-2, 3, 7], [-4, 0, 3]], capas=['cuerdas', 'ostinato', 'pulso'], pulso=0.62),  # Do menor, tensión
    'CAP5':    dict(raiz=43, acordes=[[0, 3, 7], [-4, 0, 3], [0, 5, 7], [-2, 2, 7]], capas=['pad'], pulso=0.0),                  # Sol menor, solo pad: la muerte de Shapira sin música dramática
    'CAP6':    dict(raiz=47, acordes=[[0, 4, 7], [5, 9, 12], [2, 5, 9], [7, 11, 14]], capas=['pad', 'arpa'], pulso=0.0),            # Si mayor, apertura (Qumrán)
    'CAP7':    dict(raiz=45, acordes=[[0, 3, 7], [-2, 2, 5], [0, 4, 7], [-4, 0, 3]], capas=['cuerdas', 'arpa_lenta'], pulso=0.0),   # La, descubrimiento
    'CAP8':    dict(raiz=46, acordes=[[0, 3, 7], [0, 3, 8], [-2, 3, 7], [-5, -1, 2]], capas=['cuerdas', 'ostinato', 'pulso'], pulso=0.7),  # Si bemol menor, contraataque
    'CAP9':    dict(raiz=52, acordes=[[0, 1, 7], [0, 3, 7], [-1, 3, 6]], capas=['dron', 'susurro'], pulso=0.0),                    # Mi frigio, vacío
    'CIERRE':  dict(raiz=50, acordes=[[0, 3, 7], [0, 4, 7]], capas=['pad', 'campana'], pulso=0.0),                                   # Re menor → mayor
}


def env_adsr(n, a, r):
    t = np.arange(n) / SR; L = n / SR
    return np.minimum(1, t / max(a, 1e-3)) * np.clip((L - t) / max(r, 1e-3), 0, 1)


def pad(notas, L, brillo=0.25, seed=0):
    n = int(L * SR); t = np.arange(n) / SR; s = np.zeros(n); rng = np.random.default_rng(seed)
    for j, m in enumerate(notas):
        for det in (-0.08, 0.08):
            fr = f(m) * (1 + det / 100); ph = rng.random() * 6.28
            s += np.sin(2 * np.pi * fr * t + ph) * (0.5 if j == 0 else 0.25)
            s += brillo * 0.3 * np.sin(4 * np.pi * fr * t + ph) * (0.4 if j else 0.2)
    return s * env_adsr(n, 2.0, 2.5)


def pluck(m, L=2.2, dur=1.6):
    n = int(L * SR); t = np.arange(n) / SR; fr = f(m); s = np.zeros(n)
    for h, a in ((1, 1), (2, 0.5), (3, 0.28), (4, 0.15), (5, 0.08)): s += a * np.sin(2 * np.pi * fr * h * t) * np.exp(-t * (2.2 + h * 1.3) / dur)
    return s * np.minimum(1, t / 0.004)


def campana(m, L=4.0):
    n = int(L * SR); t = np.arange(n) / SR; fr = f(m); s = np.zeros(n)
    for r, a, d in ((1, 1, 1.2), (2.76, 0.5, 2.2), (5.4, 0.3, 3.5), (8.9, 0.12, 5)): s += a * np.sin(2 * np.pi * fr * r * t) * np.exp(-t * d)
    return s * np.minimum(1, t / 0.002)


def golpe(L=0.9, f0=70):
    n = int(L * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (f0 - 30 * t) * t) * np.exp(-t * 7) + 0.15 * np.random.default_rng(1).standard_normal(n) * np.exp(-t * 40)


def ruido_banda(n, fc, ancho=0.5, seed=0):
    x = np.random.default_rng(seed).standard_normal(n); F = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR)
    g = np.exp(-((np.log(fr + 1) - np.log(fc)) ** 2) / ancho); y = np.fft.irfft(F * g, n); return y / (np.abs(y).max() + 1e-9)


def tema(nombre, L, seed):
    T = TEMAS[nombre]; n = int(L * SR); out = np.zeros(n + SR * 16); r = T['raiz']; rng = np.random.default_rng(seed)
    acorde_dur = 8.0; k = 0; t0 = 0.0
    while t0 < L:
        var = int(t0 // 60)                       # variación cada 60 s
        ac = T['acordes'][(k + var) % len(T['acordes'])]; notas = [r + x for x in ac]
        i0 = int(t0 * SR)
        for capa in T['capas']:
            if capa == 'pad' or (capa == 'cuerdas'):
                s = pad([m - 12 for m in notas[:1]] + notas, acorde_dur + 2.5, 0.4 if capa == 'cuerdas' else 0.2, seed + k)
                out[i0:i0 + len(s)] += s * (0.55 if capa == 'pad' else 0.5)
            elif capa == 'dron':
                s = pad([r - 24, r - 12 + (1 if var % 2 else 0) * 0], acorde_dur + 2.5, 0.1, seed + 7 + k); out[i0:i0 + len(s)] += 0.45 * s
            elif capa == 'arpa' or capa == 'arpa_lenta':
                paso = 0.5 if capa == 'arpa' else 1.3
                if capa == 'arpa' and var % 2 == 1: paso = 0.25   # variación: arpegio al doble
                tt = 0.0; j = 0
                while tt < acorde_dur:
                    m = notas[j % len(notas)] + 12 * ((j // len(notas)) % 2); s = pluck(m)
                    a = int((t0 + tt) * SR); out[a:a + len(s)] += 0.18 * s; tt += paso; j += 1
            elif capa == 'campana':
                for jj, off in enumerate((0.0, 3.0, 5.5)):
                    if var % 2 == 0 and jj == 2: continue
                    s = campana(notas[jj % len(notas)] + 12); a = int((t0 + off) * SR); out[a:a + len(s)] += 0.12 * s
            elif capa == 'susurro':
                nn = int((acorde_dur + 2) * SR); s = ruido_banda(nn, 900 + 300 * (k % 3), 0.3, seed + k) * env_adsr(nn, 2.5, 2.5); out[i0:i0 + nn] += 0.05 * s
            elif capa == 'ostinato':
                paso = 0.31 if var % 2 == 0 else 0.155; tt = 0.0; j = 0
                while tt < acorde_dur:
                    s = pluck(notas[0] - 12 + (7 if j % 4 == 2 else 0), 0.6, 0.35); a = int((t0 + tt) * SR); out[a:a + len(s)] += 0.16 * s; tt += paso; j += 1
            elif capa == 'tic':
                tt = 0.0
                while tt < acorde_dur:
                    s = pluck(r + 24, 0.25, 0.08); a = int((t0 + tt) * SR); out[a:a + len(s)] += 0.06 * s; tt += 1.0
            elif capa == 'braam' and k % 2 == 0:
                nn = int(4 * SR); tb = np.arange(nn) / SR
                s = sum(np.sign(np.sin(2 * np.pi * f(r - 24) * h * tb)) / h for h in (1, 2, 3)) * env_adsr(nn, 0.05, 3.2)
                out[i0:i0 + nn] += 0.10 * ruido_banda(nn, 250, 0.4, k) * 0 + 0.08 * s
        if T['pulso']:
            tt = 0.0; p = T['pulso'] * (0.8 if var % 2 else 1.0)
            while tt < acorde_dur:
                s = golpe(); a = int((t0 + tt) * SR); out[a:a + len(s)] += 0.22 * s; tt += p
        t0 += acorde_dur; k += 1
    out = out[:n]
    for dl, g in ((0.137, 0.32), (0.231, 0.22), (0.397, 0.16), (0.61, 0.1)):   # sala
        d = int(dl * SR); out[d:] += out[:-d] * g
    return out


def main(cfg_path, sal):
    cfg = json.load(open(cfg_path)); tot = max(b for a, b, _ in cfg['bloques']); n = int(tot * SR); mix = np.zeros(n)
    for i, (a, b, nom) in enumerate(cfg['bloques']):
        s = tema(nom, b - a + 1.5, 10 + i); i0 = int(a * SR); i1 = min(n, i0 + len(s))
        fade = np.ones(i1 - i0); fi = min(len(fade), int(0.4 * SR)); fade[:fi] = np.linspace(0, 1, fi)
        fo = min(len(fade), int(1.2 * SR)); fade[-fo:] *= np.linspace(1, 0, fo)
        mix[i0:i1] += s[:i1 - i0] * fade
    mix /= np.abs(mix).max() * 1.05
    st = np.stack([mix, np.roll(mix, int(0.013 * SR))], 1)
    with wave.open(sal, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
    print('ok', sal)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
