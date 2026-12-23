"""Música original y efectos sintetizados por código (numpy), sincronizados con el montaje.

Música en re menor, por secciones de ánimo (gancho, relato, tensión, cárcel, revelación, humor, serio, final).
Efectos derivados de los eventos del motor (cortes, sellos, cifras, terminal, suscripción...).
"""
import os, subprocess, wave
import numpy as np

SR = 44100
RNG = np.random.default_rng(11)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def guardar(ruta, x):
    x = np.clip(x, -1, 1)
    with wave.open(ruta, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype('<i2').tobytes())


def leer(ruta):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', ruta, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def filtro(x, lo=0, hi=20000, suave=0.15):
    n = len(x); X = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(n, 1 / SR)
    m = np.ones_like(f)
    if lo > 0:
        m *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4)
    if hi < 20000:
        m *= 1 / (1 + (f / hi) ** 4)
    X *= m[:, None] if x.ndim == 2 else m
    return np.fft.irfft(X, n, axis=0)


def reverb(x, seg=2.6, wet=0.28, hi=5000):
    n_ir = int(seg * SR); t = np.arange(n_ir) / SR
    out = x.copy() * (1 - wet * 0.5)
    for c in range(2):
        ir = RNG.normal(0, 1, n_ir) * np.exp(-t / (seg / 6.5))
        ir = filtro(ir, 200, hi); ir[:int(0.012 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
        B = 1 << 17; NF = 1 << 18
        IR = np.fft.rfft(ir, NF * 2)
        y = np.zeros(len(x) + n_ir + NF * 2)
        for s in range(0, len(x), B):
            blk = x[s:s + B, c]
            Y = np.fft.irfft(np.fft.rfft(blk, NF * 2) * IR, NF * 2)
            y[s:s + NF * 2] += Y
        out[:, c] += wet * y[:len(x)]
    return out


def env(n, a=0.005, tau=0.3):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / tau)


def tono(f, dur, harm=(1, .5, .25), tau=0.4, a=0.004, det=0.0):
    n = int(dur * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for k, amp in enumerate(harm, 1):
        y += amp * np.sin(2 * np.pi * f * k * t * (1 + det)) * np.exp(-t * (k - 1) * 1.5)
    return y * env(n, a, tau)


def bombo(dur=0.6, f0=110, f1=42, tau=0.28, amp=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t / 0.045)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return amp * np.sin(ph) * env(n, 0.002, tau)


def ruido(dur, lo, hi, tau=0.05, a=0.001):
    n = int(dur * SR)
    return filtro(RNG.normal(0, 1, n), lo, hi) * env(n, a, tau) * 0.6


def poner(buf, pos_s, sig, gan=1.0, pan=0.0):
    i = int(pos_s * SR)
    if i >= len(buf) or i + len(sig) <= 0:
        return
    if i < 0:
        sig = sig[-i:]; i = 0
    sig = sig[:len(buf) - i]
    l = np.cos((pan + 1) * np.pi / 4); r = np.sin((pan + 1) * np.pi / 4)
    if sig.ndim == 1:
        buf[i:i + len(sig), 0] += sig * gan * l * 1.41
        buf[i:i + len(sig), 1] += sig * gan * r * 1.41
    else:
        buf[i:i + len(sig)] += sig * gan


# ---------------------------------------------------------------- música
ACORDES = [[50, 53, 57], [46, 50, 53], [43, 46, 50], [45, 49, 52]]   # Dm  Bb  Gm  A
COMPAS = 8.0


def acorde_en(t):
    return ACORDES[int(t // COMPAS) % 4]


def pad(n, t0, brillo=1.0, oct=0, gan=1.0):
    y = np.zeros((n, 2)); dur = n / SR
    k0 = int(t0 // COMPAS); k1 = int((t0 + dur) // COMPAS) + 1
    for k in range(k0, k1 + 1):
        ini = k * COMPAS - t0 - 1.0
        L = COMPAS + 2.5; m = int(L * SR); t = np.arange(m) / SR
        e = np.minimum(1, t / 1.6) * np.minimum(1, np.maximum(0, (L - t) / 1.6))
        s = np.zeros((m, 2))
        for nota in ACORDES[k % 4]:
            f = hz(nota + 12 * oct)
            for h, a in enumerate([1, .35 * brillo, .15 * brillo, .07 * brillo], 1):
                for c, dt in enumerate((-0.0018, 0.0021)):
                    s[:, c] += a * np.sin(2 * np.pi * f * h * (1 + dt) * t + h * c)
        s *= (e * (0.8 + 0.2 * np.sin(2 * np.pi * 0.11 * t)))[:, None]
        poner(y, ini, s * 0.06 * gan)
    return y


def dron(n, t0, gan=1.0):
    t = (np.arange(n) / SR) + t0
    lfo = 0.75 + 0.25 * np.sin(2 * np.pi * 0.05 * t)
    s = (np.sin(2 * np.pi * hz(26) * t) * 0.9 + np.sin(2 * np.pi * hz(38) * t) * 0.45 + np.sin(2 * np.pi * hz(38) * 2.002 * t) * 0.12) * lfo
    return np.stack([s, s * 0.97], 1) * 0.10 * gan


def latido(n, t0, bpm, gan=1.0):
    y = np.zeros((n, 2)); p = 60 / bpm; b1 = bombo(0.5, 95, 40, 0.22); b2 = bombo(0.45, 80, 38, 0.18)
    k = np.ceil(t0 / p)
    while k * p < t0 + n / SR:
        poner(y, k * p - t0, b1, 0.55 * gan); poner(y, k * p - t0 + 0.24, b2, 0.32 * gan); k += 1
    return y


def ticks(n, t0, bpm, gan=1.0, div=2):
    y = np.zeros((n, 2)); p = 60 / bpm / div
    clk = ruido(0.04, 4000, 12000, 0.012)
    k = np.ceil(t0 / p)
    while k * p < t0 + n / SR:
        acc = 1.0 if int(k) % div == 0 else 0.55
        poner(y, k * p - t0, clk, 0.16 * gan * acc, pan=0.35 if int(k) % 2 else -0.35); k += 1
    return y


def ostinato(n, t0, bpm, gan=1.0, patron=(0, 0, 3, 0, 0, 0, 5, 3)):
    y = np.zeros((n, 2)); p = 60 / bpm / 4
    k = np.ceil(t0 / p)
    while k * p < t0 + n / SR:
        raiz = acorde_en(k * p)[0] - 12
        f = hz(raiz + patron[int(k) % len(patron)])
        poner(y, k * p - t0, tono(f, 0.3, (1, .6, .3, .15), tau=0.09), 0.13 * gan); k += 1
    return y


def pulsos(n, t0, bpm, gan=1.0, oct=12, cada=2):
    y = np.zeros((n, 2)); p = 60 / bpm * cada
    k = np.ceil(t0 / p)
    while k * p < t0 + n / SR:
        ac = acorde_en(k * p); nota = ac[int(k) % 3] + oct
        poner(y, k * p - t0, tono(hz(nota), 2.0, (1, .3, .1), tau=0.7), 0.10 * gan, pan=0.4 * np.sin(k)); k += 1
    return y


def pizz(n, t0, bpm, gan=1.0):
    y = np.zeros((n, 2)); p = 60 / bpm / 2
    mel = [62, 57, 65, 57, 64, 57, 62, 61, 62, 57, 65, 69, 67, 65, 64, 61]
    k = np.ceil(t0 / p)
    while k * p < t0 + n / SR:
        f = hz(mel[int(k) % len(mel)])
        poner(y, k * p - t0, tono(f, 0.25, (1, .5, .3, .1), tau=0.07), 0.16 * gan, pan=-0.3 if int(k) % 2 else 0.3)
        if int(k) % 4 == 0:
            poner(y, k * p - t0, tono(hz(acorde_en(k * p)[0] - 12), 0.4, (1, .7, .3), tau=0.15), 0.22 * gan)
        k += 1
    return y


def piano(n, t0, gan=1.0):
    y = np.zeros((n, 2)); mel = [69, 65, 64, 62, 65, 62, 61, 57]; p = 2.6
    k = np.ceil(t0 / p)
    while k * p < t0 + n / SR:
        f = hz(mel[int(k) % len(mel)])
        poner(y, k * p - t0, tono(f, 4.0, (1, .4, .2, .12, .06), tau=1.4, a=0.003), 0.16 * gan)
        poner(y, k * p - t0, tono(f / 2, 4.0, (1, .3, .1), tau=1.8), 0.07 * gan)
        k += 1
    return y


def metal(n, t0, cada=16.0, gan=1.0):
    y = np.zeros((n, 2)); k = np.ceil(t0 / cada)
    while k * cada < t0 + n / SR:
        m = int(3.5 * SR); t = np.arange(m) / SR
        s = sum(a * np.sin(2 * np.pi * 180 * r * t) * np.exp(-t * d) for r, a, d in [(1, 1, 1.2), (2.76, .5, 2), (5.4, .25, 3.5), (8.93, .12, 5)])
        poner(y, k * cada - t0, s * 0.06 * gan, pan=0.5); k += 1
    return y


def metales(n, gan=1.0):
    t = np.arange(n) / SR; s = np.zeros(n)
    for nota in (26, 38, 45, 50):
        for h in range(1, 10):
            s += np.sin(2 * np.pi * hz(nota) * h * t) / h
    s = filtro(s, 30, 900) * np.minimum(1, t / 3.5) * 0.05 * gan
    return np.stack([s, s], 1)


def seccion(m, n, t0):
    z = np.zeros((n, 2))
    if m == 'gancho':
        return dron(n, t0) + latido(n, t0, 80) + ticks(n, t0, 80, 0.9) + ostinato(n, t0, 80, 0.8) + pad(n, t0, 0.6, gan=0.7)
    if m == 'gancho_suave':
        return dron(n, t0) + latido(n, t0, 72, 0.6) + pad(n, t0, 0.6) + pulsos(n, t0, 72, 0.8)
    if m == 'sintonia':
        y = dron(n, t0) + pad(n, t0, 1.0, gan=1.2)
        poner(y, 0, bombo(1.6, 70, 30, 0.7), 0.9); poner(y, 0, ruido(1.5, 60, 800, 0.4), 0.5)
        return y
    if m == 'relato':
        return dron(n, t0, 0.8) + pad(n, t0, 0.7) + pulsos(n, t0, 70) + ticks(n, t0, 70, 0.35, 1)
    if m == 'suave':
        return dron(n, t0, 0.6) + pad(n, t0, 0.5, gan=0.8) + pulsos(n, t0, 60, 0.7, cada=4)
    if m == 'tension':
        return dron(n, t0) + pad(n, t0, 0.8) + ostinato(n, t0, 84) + ticks(n, t0, 84, 0.7) + latido(n, t0, 84, 0.6)
    if m == 'carcel':
        return dron(n, t0, 1.1) + latido(n, t0, 66, 0.9) + pad(n, t0, 0.4, oct=-1) + metal(n, t0) + ticks(n, t0, 66, 0.4, 1)
    if m == 'revelacion':
        y = dron(n, t0, 1.2) + metales(n) + ostinato(n, t0, 92, 1.1) + ticks(n, t0, 92, 0.9) + latido(n, t0, 92, 0.7) + pad(n, t0, 1.0)
        poner(y, 0, bombo(2.0, 65, 28, 0.9), 1.0); poner(y, 0, ruido(2.0, 40, 1500, 0.6), 0.6)
        return y
    if m == 'humor':
        return pizz(n, t0, 112) + pad(n, t0, 0.4, gan=0.5)
    if m == 'serio':
        y = np.zeros((n, 2)); hueco = int(min(n, 14 * SR))
        y[hueco:] = (piano(n - hueco, t0 + 14) + pad(n - hueco, t0 + 14, 0.3, gan=0.6) + dron(n - hueco, t0 + 14, 0.5))
        fi = min(int(3 * SR), n - hueco)
        y[hueco:hueco + fi] *= np.linspace(0, 1, fi)[:, None]
        return y
    if m == 'final':
        return dron(n, t0) + pad(n, t0, 1.0, gan=1.1) + pulsos(n, t0, 76, 1.0) + latido(n, t0, 76, 0.5) + ticks(n, t0, 76, 0.5)
    return z


def componer_musica(dur, cues):
    N = int(dur * SR); mus = np.zeros((N, 2))
    cues = sorted(cues) + [(dur, None)]
    for (a, m), (b, _) in zip(cues[:-1], cues[1:]):
        a0 = max(0, a - 0.3); n = int((b - a0 + 0.6) * SR)
        s = seccion(m, n, a0)
        f = int(0.3 * SR)
        if m != 'silencio_corto':
            s[:f] *= np.linspace(0, 1, f)[:, None]; s[-f * 2:] *= np.linspace(1, 0, f * 2)[:, None]
        poner(mus, a0, s)
        if m == 'silencio_corto':
            i0, i1 = int(a0 * SR), int(min(b, dur) * SR)
            mus[i0:i1] = 0
    # inicio: la primera frase entra "en seco" con un golpe
    mus = reverb(mus, 2.8, 0.30)
    return mus


# ---------------------------------------------------------------- efectos
def whoosh(dur=0.55, sube=True):
    n = int(dur * SR); t = np.arange(n) / SR
    x = RNG.normal(0, 1, n); out = np.zeros(n); B = 2048
    for s in range(0, n, B // 2):
        k = s / n; fc = 300 + 3200 * (k if sube else 1 - k)
        seg = x[s:s + B]
        if len(seg) < 64:
            break
        y = filtro(seg, fc * 0.6, fc * 1.6) * np.hanning(len(seg))
        out[s:s + len(seg)] += y
    e = np.sin(np.pi * np.minimum(1, t / dur)) ** 2
    return out * e * 0.5


def suma(*xs):
    n = max(len(x) for x in xs); y = np.zeros(n)
    for x in xs:
        y[:len(x)] += x
    return y


def golpe(gan=1.0):
    s = suma(bombo(1.4, 75, 30, 0.45), ruido(0.6, 50, 2500, 0.08) * 0.5)
    return s * gan


def sello_sfx():
    return suma(bombo(0.35, 140, 55, 0.08) * 0.9, ruido(0.12, 200, 6000, 0.03) * 0.9)


def tecleo(dur):
    n = int(dur * SR); y = np.zeros(n); t = 0.0
    while t < dur:
        c = ruido(0.02, 1500, 9000, 0.006) * RNG.uniform(0.5, 1)
        i = int(t * SR); y[i:i + len(c)] += c[:max(0, n - i)]
        t += RNG.uniform(0.05, 0.12)
    return y * 0.8


def glitch(dur=0.18):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.sign(np.sin(2 * np.pi * RNG.choice([220, 330, 880]) * t)) * (RNG.random(n) > 0.3)
    return s * 0.15 * env(n, 0.001, 0.08)


def campana():
    m = int(1.4 * SR); t = np.arange(m) / SR
    return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in [(1320, 1, 2.5), (2640, .4, 4), (3960, .2, 6), (1760, .3, 3)]) * 0.18


def clic():
    return ruido(0.015, 2000, 9000, 0.004) * 1.2


def pop():
    return suma(tono(880, 0.12, (1, .3), tau=0.04) * 0.4, clic() * 0.3)


def riser(dur=1.6):
    n = int(dur * SR); t = np.arange(n) / SR
    x = whoosh(dur, True) * (t / dur) ** 2 * 2
    f = 180 + 900 * (t / dur) ** 2
    x += np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.08 * (t / dur) ** 2
    return x


def componer_efectos(mo, dur):
    N = int(dur * SR); fx = np.zeros((N, 2))
    for i, p in enumerate(mo.planos):
        if p['corte'] and p['t0'] > 0.5 and p.get('tr') in ('whip', None):
            poner(fx, p['t0'] - 0.25, whoosh(0.5, i % 2 == 0), 0.24, pan=0.4 if i % 2 else -0.4)
    for ev in mo.ev:
        t0, t1, tp, pr = ev['t0'], ev['t1'], ev['tipo'], ev.get('p', {})
        if tp == 'sello':
            poner(fx, t0, sello_sfx(), 0.9); poner(fx, t0, golpe(), 0.45)
        elif tp == 'numero':
            poner(fx, t0, golpe(), 0.9); poner(fx, t0 + 0.9, bombo(0.5, 90, 38, 0.2), 0.5); poner(fx, t0 + 1.14, bombo(0.45, 75, 36, 0.18), 0.3)
        elif tp == 'contador':
            dd = pr.get('dur', 1.4)
            for k in range(int(dd * 14)):
                poner(fx, t0 + k / 14 * (k / (dd * 14)) ** 0.5 * dd, clic(), 0.3)
            poner(fx, t0 + dd, golpe(), 0.45)
        elif tp == 'terminal':
            poner(fx, t0, glitch(), 0.8)
            nchar = sum(len(l) for l in pr['lineas']); poner(fx, t0, tecleo(min(t1 - t0, nchar / pr.get('cps', 38) + 0.6)), 0.5)
        elif tp == 'acceso':
            poner(fx, t0 + 0.4, tecleo(2.0), 0.5); poner(fx, t0 + 3.5, tono(1046, 0.25, (1,), tau=0.1), 0.25); poner(fx, t0 + 3.65, tono(1568, 0.35, (1,), tau=0.15), 0.25)
        elif tp == 'suscribir':
            poner(fx, t0, whoosh(0.4), 0.2); poner(fx, t0 + 1.3, clic(), 0.8); poner(fx, t0 + 1.7, campana(), 0.8)
        elif tp == 'capitulo':
            poner(fx, t0 - 1.5, riser(1.5), 0.35); poner(fx, t0, golpe(), 0.6)
        elif tp == 'mapa':
            for k, _ in enumerate(pr['puntos']):
                poner(fx, t0 + 0.4 + k * pr.get('stagger', 0.9), tono(1318, 0.6, (1, .2), tau=0.25), 0.25)
        elif tp == 'tarjetas':
            for ti in pr.get('tiempos', []):
                poner(fx, t0 + ti, whoosh(0.3), 0.15); poner(fx, t0 + ti + 0.45, sello_sfx(), 0.6)
        elif tp in ('cronologia', 'linea_det', 'iconos', 'encuesta'):
            ts = pr.get('tiempos') or [0.4 + k * pr.get('stagger', 0.55) for k in range(len(pr.get('items', pr.get('hitos', pr.get('ops', [1] * 5)))))]
            for ti in ts:
                poner(fx, t0 + ti, pop(), 0.5)
            if tp == 'iconos' and pr.get('sello'):
                poner(fx, t0 + pr['sello'], sello_sfx(), 0.9); poner(fx, t0 + pr['sello'], golpe(), 0.4)
        elif tp in ('rotulo', 'cita'):
            poner(fx, t0, bombo(0.4, 120, 50, 0.1), 0.35); poner(fx, t0, ruido(0.2, 300, 5000, 0.04), 0.15)
        elif tp == 'nombre':
            poner(fx, t0, whoosh(0.35), 0.18)
        elif tp == 'etiqueta':
            poner(fx, t0, pop(), 0.25)
        elif tp == 'cifra':                       # Motor 2.0: la cifra «cuenta» con ticks que se aceleran y golpe al llegar
            dd = pr.get('dur', 1.6)
            for k in range(int(dd * 16)):
                poner(fx, t0 + dd * (k / (dd * 16)) ** 0.7, clic(), 0.22)
            poner(fx, t0 + dd, golpe(), 0.55); poner(fx, t0 + dd, bombo(0.5, 95, 40, 0.2), 0.45)
        elif tp == 'documento':                   # papel que entra + rotulador mientras se lee
            poner(fx, t0, whoosh(0.45), 0.22); poner(fx, t0 + 0.45, ruido(0.12, 200, 3000, 0.03), 0.35)
            tl, dl = pr.get('t_lec', 0.9), pr.get('dur_lec', 3.0)
            poner(fx, t0 + tl, ruido(dl, 2500, 7000, dl / 2) * 0.6, 0.12)
        elif tp in ('mapa_es', 'tablero'):
            poner(fx, t0, whoosh(0.7, True), 0.25)
        elif tp == 'candado':
            poner(fx, t0, pop(), 0.4)
            if pr.get('abre'):
                poner(fx, t0 + pr['abre'], clic(), 1.0); poner(fx, t0 + pr['abre'] + 0.05, golpe(), 0.5)
    # golpe inicial sobre la primera frase
    poner(fx, 0.3, golpe(), 0.8)
    fx = efectos_v2(mo, fx)
    return reverb(fx, 1.2, 0.18, 7000)




# ---------------------------------------------------------------- efectos v2: ambientes y gags
def zumbido(dur):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * 100 * k * t) / k ** 1.3 for k in range(1, 8)) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.7 * t))
    return s * 0.05


def viento(dur):
    n = int(dur * SR); t = np.arange(n) / SR
    return filtro(RNG.normal(0, 1, n), 80, 700) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.13 * t + 1)) * 0.25


def sirena(dur):
    n = int(dur * SR); t = np.arange(n) / SR
    f = np.where((t % 1.2) < 0.6, 660, 880)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return filtro(s, 300, 1800) * 0.05 * np.minimum(1, t / 1.0) * np.minimum(1, (dur - t) / 1.0)


def datos_bips(dur):
    y = np.zeros(int(dur * SR)); t = 0.1
    while t < dur - 0.1:
        b = tono(RNG.choice([1760, 2093, 2637, 3136]), 0.05, (1,), tau=0.015) * 0.18
        i = int(t * SR); y[i:i + len(b)] += b[:len(y) - i]; t += RNG.uniform(0.12, 0.5)
    return y


def bocina(dur=2.5):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * 73 * k * t) / k for k in range(1, 10))
    return filtro(s, 40, 600) * np.minimum(1, t / 0.3) * np.minimum(1, (dur - t) / 0.6) * 0.06


def scratch():
    n = int(0.45 * SR); t = np.arange(n) / SR
    f = 300 + 1500 * np.abs(np.sin(2 * np.pi * 2.6 * t))
    return filtro(RNG.normal(0, 1, n), 200, 4000) * np.sin(np.pi * t / 0.45) * 0.5 * (0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR))


def fanfarria():
    y = np.zeros(int(1.6 * SR))
    for i, m in enumerate([62, 66, 69, 74]):
        b = tono(hz(m), 1.2 - i * 0.2, (1, .5, .3, .2), tau=0.35); j = int(i * 0.12 * SR)
        y[j:j + len(b)] += b[:len(y) - j] * 0.35
    return y


def game_over():
    y = np.zeros(int(1.4 * SR))
    for i, m in enumerate([72, 67, 64, 60]):
        n = int(0.28 * SR); t = np.arange(n) / SR
        b = np.sign(np.sin(2 * np.pi * hz(m) * t)) * env(n, 0.002, 0.2) * 0.12; j = int(i * 0.3 * SR)
        y[j:j + n] += b[:len(y) - j]
    return y


def ding(ok=True):
    return tono(1568 if ok else 220, 0.4, (1, .3) if ok else (1, .8, .6, .4), tau=0.15 if ok else 0.25) * (0.35 if ok else 0.25)


def efectos_v2(mo, fx):
    from motor import AMB
    for i, p in enumerate(mo.planos):
        d = p['t1'] - p['t0']; tipo = AMB.get(p['img'])
        tr = p.get('tr', 'mezcla')
        if p['t0'] > 0.5:
            if tr == 'glitch':
                poner(fx, p['t0'], glitch(0.2), 0.45)
            elif tr == 'zoom':
                poner(fx, p['t0'] - 0.2, whoosh(0.45, True), 0.2)
            elif tr == 'flash':
                poner(fx, p['t0'], suma(ruido(0.25, 1000, 9000, 0.05), bombo(0.3, 120, 50, 0.08)), 0.35)
            elif not p['corte'] and tr != 'corte':
                poner(fx, p['t0'] - 0.15, whoosh(0.3), 0.07)
        if not p['corte']:
            continue
        # duración de la escena completa (hasta el siguiente corte)
        j = i + 1
        while j < len(mo.planos) and not mo.planos[j]['corte']:
            j += 1
        fin = mo.planos[j - 1]['t1']; dd = fin - p['t0']
        if tipo == 'fluor':
            poner(fx, p['t0'], zumbido(dd), 0.5)
        elif tipo == 'puerto':
            poner(fx, p['t0'], viento(dd), 0.5)
            if dd > 4:
                poner(fx, p['t0'] + 0.8, bocina(), 0.6, pan=0.6)
        elif tipo == 'digital':
            poner(fx, p['t0'], datos_bips(dd), 0.45)
        elif tipo == 'policia':
            poner(fx, p['t0'], sirena(dd), 0.55, pan=-0.5)
    for ev in mo.ev:
        t0, tp, pr = ev['t0'], ev['tipo'], ev.get('p', {})
        if tp == 'logo':
            poner(fx, t0 - 1.2, riser(1.2), 0.35); poner(fx, t0, golpe(), 1.0); poner(fx, t0, glitch(0.3), 0.6)
        elif tp == 'sellos':
            for k in range(len(pr['items'])):
                poner(fx, t0 + k * pr.get('stagger', 0.4), sello_sfx(), 0.85)
        elif tp == 'lista':
            for k, (txt, ok) in enumerate(pr['items']):
                poner(fx, t0 + pr['tiempos'][k], ding(ok), 1.0)
        elif tp == 'trofeo':
            poner(fx, t0, fanfarria(), 0.9)
        elif tp == 'gameover':
            poner(fx, t0, game_over(), 1.0)
        elif tp == 'llamada':
            poner(fx, t0, pop(), 0.35); poner(fx, t0 - 0.1, whoosh(0.25), 0.1)
        elif tp == 'sfx' and pr.get('n') == 'scratch':
            poner(fx, t0 - 0.35, scratch(), 0.8)
    return fx


# ---------------------------------------------------------------- mezcla
def componer(mo, cues, sal):
    dur = mo.dur
    if not os.path.exists(os.path.join(sal, 'musica.wav')) or os.environ.get('REHACER_MUSICA'):
        guardar(os.path.join(sal, 'musica.wav'), componer_musica(dur, cues) * 0.9)
    guardar(os.path.join(sal, 'efectos.wav'), componer_efectos(mo, dur) * 0.9)
    print('audio ok')


def vad_linea(mo, N):
    v = np.zeros(N)
    for (w, s, e, _) in mo.L.words:
        v[int(max(0, s - 0.08) * SR):int((e + 0.12) * SR)] = 1
    return v


def suavizar(v, at=0.05, re=0.35):
    # seguidor de envolvente por bloques de 10 ms
    B = int(0.01 * SR); nb = len(v) // B + 1
    vb = np.array([v[i * B:(i + 1) * B].max() if i * B < len(v) else 0 for i in range(nb)])
    out = np.zeros(nb); a1 = np.exp(-0.01 / at); r1 = np.exp(-0.01 / re); s = 0
    for i, x in enumerate(vb):
        s = x + (s - x) * (a1 if x > s else r1); out[i] = s
    return np.repeat(out, B)[:len(v)]


def mezclar(mo, sal, carpeta_audio, nombre='alcasec_montaje.mp4'):
    mus = leer(os.path.join(sal, 'musica.wav')); fx = leer(os.path.join(sal, 'efectos.wav'))
    N = max(len(mus), len(fx)); voz = np.zeros((N, 2))
    loc = None
    for fichero in ('locucion.wav', 'locucion.mp3'):
        if os.path.exists(os.path.join(carpeta_audio, fichero)):
            loc = os.path.join(carpeta_audio, fichero)
    if loc:
        v = leer(loc); i = int(0.35 * SR); voz[i:i + len(v)] = v[:N - i]
        e = np.abs(voz).max(axis=1); B = int(0.02 * SR)
        nb = len(e) // B; eb = e[:nb * B].reshape(nb, B).max(axis=1)
        vad = np.repeat((eb > 0.03).astype(float), B); vad = np.pad(vad, (0, N - len(vad)))
    else:   # animática: muestra real en los primeros segundos + duck según la línea estimada
        v = leer(os.path.join(carpeta_audio, 'muestra_voz_santiago.mp3')); i = int(0.35 * SR); voz[i:i + len(v)] = v[:N - i]
        vad = vad_linea(mo, N)
    env_ = suavizar(vad)[:, None]
    g_mus = 0.50 - 0.34 * env_          # música baja bajo la voz, sube en los huecos
    mix = voz * 1.0 + mus[:N] * g_mus + fx[:N] * (0.85 - 0.25 * env_)
    ruta = os.path.join(sal, 'mezcla.wav'); guardar(ruta, mix * 0.8)
    final = os.path.join(sal, nombre)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(sal, 'video_mudo.mp4'), '-i', ruta,
                    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', final], check=True)
    print('final', final)
