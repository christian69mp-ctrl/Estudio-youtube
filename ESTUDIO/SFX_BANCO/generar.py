#!/usr/bin/env python3
"""Generador reproducible del banco de efectos de sonido (SFX) del estudio.

Síntesis procedural propia (numpy + ffmpeg). No usa muestras de terceros:
todo el audio sale de osciladores, ruido y modelos físicos sencillos
(modos resonantes, convolución con reverb sintética), así que la licencia
es «propia» y apta para uso comercial en YouTube.

Uso:
    python3 generar.py                 # genera todo (FLAC 48 kHz / 16 bit)
    python3 generar.py --formato wav   # WAV 48 kHz / 16 bit
    python3 generar.py --solo whoosh   # solo una carpeta
    python3 generar.py --lista         # muestra el catálogo sin generar

Cada sonido tiene una semilla fija derivada de su nombre: volver a ejecutar
el script reproduce exactamente los mismos archivos (con la misma versión
de numpy). Después de sintetizar, cada archivo se mide con ffmpeg (ebur128)
y se normaliza: one-shots a ≈ −16 LUFS integrados, ambientes a ≈ −28 LUFS,
pico verdadero ≤ −1 dBTP. Los sonidos cuya sonoridad integrada no se puede
medir (demasiado cortos) se ajustan por pico (entre −3 y −1 dBTP).

Requisitos: python3, numpy, ffmpeg en el PATH.
"""
import argparse
import csv
import os
import re
import struct
import subprocess
import sys
import tempfile
import zlib
from concurrent.futures import ProcessPoolExecutor

import numpy as np

SR = 48000
BASE = os.path.dirname(os.path.abspath(__file__))
SEMILLA_BASE = 20261227
OBJ_ONESHOT = -16.0
OBJ_AMBIENTE = -28.0
TECHO_TP = -1.0

# ---------------------------------------------------------------- utilidades


def n_(d):
    return max(1, int(round(d * SR)))


def tv(n):
    return np.arange(n) / SR


def fmt(x, dec=1):
    return f"{x:.{dec}f}".replace(".", ",")


def ruido(n, rng, color=0.0):
    """Ruido blanco (0), rosa (1) o marrón (2); normalizado a pico 1."""
    x = rng.standard_normal(n)
    if color:
        X = np.fft.rfft(x)
        f = np.fft.rfftfreq(n, 1 / SR)
        f[0] = f[1] if n > 1 else 1.0
        X *= f ** (-color / 2)
        x = np.fft.irfft(X, n)
    return x / (np.max(np.abs(x)) + 1e-12)


def filtro(x, lo=None, hi=None, orden=2):
    """Filtro de magnitud tipo Butterworth en frecuencia (aplicar a fuentes
    continuas ANTES de la envolvente para evitar pre-eco)."""
    if x.ndim == 2:
        return np.stack([filtro(x[:, c], lo, hi, orden) for c in range(x.shape[1])], 1)
    n = len(x)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    H = np.ones_like(f)
    if hi:
        H /= np.sqrt(1 + (f / hi) ** (2 * orden))
    if lo:
        H /= np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** (2 * orden))
    return np.fft.irfft(X * H, n)


def barrido(x, fc, modo="bp", bw=1.0, orden=2, nfft=2048):
    """Filtro variable en el tiempo (STFT). fc: array por muestra (Hz).
    modo bp: campana en octavas de anchura bw; lp: paso bajo; hp: paso alto."""
    n = len(x)
    hop = nfft // 4
    win = np.hanning(nfft)
    pad = np.concatenate([np.zeros(nfft), x, np.zeros(nfft)])
    out = np.zeros_like(pad)
    ws = np.zeros_like(pad)
    f = np.fft.rfftfreq(nfft, 1 / SR)
    fl = np.maximum(f, 1.0)
    for s in range(0, len(pad) - nfft + 1, hop):
        c = int(np.clip(s + nfft // 2 - nfft, 0, n - 1))
        fcc = max(20.0, float(fc[c]))
        if modo == "bp":
            H = np.exp(-0.5 * (np.log2(fl / fcc) / bw) ** 2)
        elif modo == "lp":
            H = 1 / np.sqrt(1 + (f / fcc) ** (2 * orden))
        else:
            H = 1 / np.sqrt(1 + (fcc / fl) ** (2 * orden))
        seg = pad[s:s + nfft] * win
        out[s:s + nfft] += np.fft.irfft(np.fft.rfft(seg) * H, nfft) * win
        ws[s:s + nfft] += win ** 2
    return (out / np.maximum(ws, 1e-6))[nfft:nfft + n]


def osc(freq, n, forma="sine", fase=0.0):
    """Oscilador con frecuencia escalar o array (fase integrada)."""
    fr = np.broadcast_to(np.asarray(freq, dtype=float), (n,))
    ph = fase + 2 * np.pi * np.cumsum(fr) / SR
    if forma == "sine":
        return np.sin(ph)
    if forma == "saw":
        return 2 * ((ph / (2 * np.pi)) % 1.0) - 1
    if forma == "square":
        return np.sign(np.sin(ph))
    if forma == "tri":
        return 2 * np.abs(2 * ((ph / (2 * np.pi)) % 1.0) - 1) - 1
    raise ValueError(forma)


def modal(freqs, decays, amps, n, ataque=0.0008):
    """Suma de modos resonantes amortiguados (causal, sin pre-eco)."""
    t = tv(n)
    y = np.zeros(n)
    for f, d, a in zip(freqs, decays, amps):
        if f >= SR / 2 - 500:
            continue
        y += a * np.sin(2 * np.pi * f * t) * np.exp(-t / d)
    na = max(2, n_(ataque))
    y[:na] *= np.linspace(0, 1, na)
    return y


def env_exp(n, tau, ataque=0.0005):
    t = tv(n)
    e = np.exp(-t / tau)
    na = max(2, n_(ataque))
    e[:na] *= np.linspace(0, 1, na)
    return e


def campana(n, pico, a=2.0, b=2.0):
    u = np.linspace(0, 1, n)
    e = np.where(u < pico, (u / max(pico, 1e-6)) ** a, ((1 - u) / max(1 - pico, 1e-6)) ** b)
    return np.clip(e, 0, 1)


def suave(n, rng, velocidad=0.5):
    """Curva aleatoria lenta entre 0 y 1 (LFO de paseo aleatorio con
    interpolación cosenoidal; «velocidad» = puntos de control por segundo)."""
    m = max(4, int(n / SR * velocidad) + 3)
    pts = rng.uniform(0, 1, m)
    pos = np.linspace(0, m - 1.001, n)
    i0 = np.floor(pos).astype(int)
    w = (1 - np.cos(np.pi * (pos - i0))) / 2
    x = pts[i0] * (1 - w) + pts[i0 + 1] * w
    x -= x.min()
    return x / (x.max() + 1e-12)


def paneo(m, p):
    """Mono → estéreo con paneo de potencia constante; p escalar o array en [−1, 1]."""
    p = np.clip(np.broadcast_to(np.asarray(p, dtype=float), m.shape), -1, 1)
    ang = (p + 1) * np.pi / 4
    return np.stack([m * np.cos(ang), m * np.sin(ang)], 1) * np.sqrt(2)


def st(m):
    return np.stack([m, m], 1)


def colocar(dst, src, t0):
    """Suma src (mono o estéreo) en dst a partir del segundo t0."""
    i = n_(t0) if t0 > 0 else 0
    if i >= len(dst):
        return dst
    m = min(len(src), len(dst) - i)
    dst[i:i + m] += src[:m]
    return dst


def fades(x, fi=0.002, fo=0.01):
    n = len(x)
    a = min(n // 2, n_(fi))
    b = min(n // 2, n_(fo))
    if a > 1:
        x[:a] *= np.linspace(0, 1, a)[:, None] if x.ndim == 2 else np.linspace(0, 1, a)
    if b > 1:
        x[-b:] *= np.linspace(1, 0, b)[:, None] if x.ndim == 2 else np.linspace(1, 0, b)
    return x


def fftconv(a, b):
    n = len(a) + len(b) - 1
    N = 1 << (n - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(a, N) * np.fft.rfft(b, N), N)[:n]


def reverb(x, rng, rt60=1.5, wet=0.25, damp=6000, pre=0.012, ancho=1.0):
    """Reverb por convolución con respuesta sintética (ruido con decaimiento
    exponencial, distinto en cada canal). Alarga el sonido con su cola."""
    if x.ndim == 1:
        x = st(x)
    nir = n_(rt60 * 1.1)
    t = tv(nir)
    envr = 10 ** (-3 * t / rt60)
    comun = filtro(ruido(nir, rng), hi=damp)
    out = np.zeros((len(x) + nir - 1, 2))
    for c in range(2):
        ind = filtro(ruido(nir, rng), hi=damp)
        ir = (comun * (1 - ancho) + ind * ancho) * envr
        # refuerzo de reflexiones tempranas
        for _ in range(6):
            k = n_(pre + rng.uniform(0.002, 0.06))
            if k < nir:
                ir[k] += rng.uniform(-1, 1) * 3 * np.sqrt(np.mean(ir[:n_(0.1)] ** 2) + 1e-12)
        ir[:n_(pre)] = 0
        ir /= np.sqrt(np.sum(ir ** 2)) + 1e-12
        out[:, c] = fftconv(x[:, c], ir)
    y = out * wet
    y[:len(x)] += x * (1 - wet)
    return y


def saturar(x, g):
    return np.tanh(x * g) / np.tanh(g)


def triturar(x, bits=6, hold=8):
    """Bitcrush + reducción de frecuencia de muestreo (sample & hold)."""
    q = 2 ** (bits - 1)
    y = np.round(x * q) / q
    idx = (np.arange(len(y)) // hold) * hold
    return y[np.minimum(idx, len(y) - 1)]


def norm(x):
    return x / (np.max(np.abs(x)) + 1e-12)


def bucle(x, xf):
    """Convierte x (n + xf muestras) en un bucle sin costura de n muestras."""
    X = n_(xf)
    n = len(x) - X
    y = x[:n].copy()
    u = np.linspace(0, 1, X)[:, None] if x.ndim == 2 else np.linspace(0, 1, X)
    y[:X] = x[:X] * np.sin(np.pi / 2 * u) + x[n:n + X] * np.cos(np.pi / 2 * u)
    return y


def lado(rng):
    return "izquierda → derecha" if rng.uniform() < 0.5 else "derecha → izquierda"


# ================================================================== WHOOSH


def whoosh_aire(rng, k):
    d = rng.uniform(0.6, 2.0)
    n = n_(d)
    pico = rng.uniform(0.35, 0.7)
    flo, fhi = rng.uniform(250, 700), rng.uniform(1800, 6500)
    bell = campana(n, pico, rng.uniform(1.5, 3), rng.uniform(1, 2.5))
    fc = flo * (fhi / flo) ** bell
    color = rng.choice([0.0, 0.5, 1.0])
    bw = rng.uniform(0.5, 1.4)
    m = barrido(ruido(n, rng, color), fc, "bp", bw)
    sentido = lado(rng)
    s = 1 if sentido.startswith("izq") else -1
    p = s * np.linspace(-0.9, 0.9, n)
    y = paneo(m * bell ** 1.3, p)
    y += 0.25 * np.stack([barrido(ruido(n, rng, color), fc, "bp", bw) * bell ** 1.3 for _ in range(2)], 1)
    y = reverb(y, rng, rng.uniform(0.4, 1.2), rng.uniform(0.08, 0.25))
    return y, f"Whoosh de aire de {fmt(d)} s, barrido {sentido}, pico al {pico*100:.0f} %, {'brillante' if fhi > 4000 else 'cálido'}"


def whoosh_grave(rng, k):
    d = rng.uniform(1.0, 2.5)
    n = n_(d)
    pico = rng.uniform(0.4, 0.65)
    bell = campana(n, pico, rng.uniform(1.5, 2.5), rng.uniform(1.2, 2))
    fhi = rng.uniform(900, 2200)
    m = barrido(ruido(n, rng, 2.0), 150 * (fhi / 150) ** bell, "lp", orden=2)
    f0, f1 = rng.uniform(140, 230), rng.uniform(38, 60)
    sub = osc(f0 * (f1 / f0) ** np.linspace(0, 1, n), n) * bell ** 1.5
    y = norm(m) * bell + rng.uniform(0.3, 0.7) * sub
    y = saturar(y, rng.uniform(1.2, 2.5))
    y = paneo(y, np.linspace(-0.4, 0.4, n) * rng.choice([-1, 1]))
    y = reverb(y, rng, rng.uniform(1.0, 2.2), rng.uniform(0.15, 0.3), damp=3500)
    return y, f"Whoosh grave y pesado de {fmt(d)} s con sub descendente {f0:.0f}→{f1:.0f} Hz"


def whoosh_rapido(rng, k):
    d = rng.uniform(0.25, 0.6)
    n = n_(d)
    pico = rng.uniform(0.3, 0.55)
    bell = campana(n, pico, rng.uniform(2, 4), rng.uniform(1.5, 3))
    flo, fhi = rng.uniform(1500, 3000), rng.uniform(5000, 10000)
    m = barrido(ruido(n, rng), flo * (fhi / flo) ** bell, "bp", rng.uniform(0.6, 1.2), nfft=1024)
    sentido = lado(rng)
    s = 1 if sentido.startswith("izq") else -1
    y = paneo(m * bell, s * np.linspace(-0.8, 0.8, n))
    y = reverb(y, rng, rng.uniform(0.3, 0.8), rng.uniform(0.05, 0.18), damp=9000)
    return y, f"Swish rápido y agudo de {fmt(d, 2)} s, {sentido}"


def whoosh_doppler(rng, k):
    d = rng.uniform(1.0, 2.2)
    n = n_(d)
    pico = rng.uniform(0.4, 0.6)
    u = np.linspace(0, 1, n)
    f = rng.uniform(220, 900)
    v = rng.uniform(0.08, 0.25)
    fr = f * (1 - v * np.tanh((u - pico) * rng.uniform(6, 14)))
    bell = campana(n, pico, 2.2, 1.6)
    forma = rng.choice(["saw", "square", "tri"])
    ton = filtro(osc(fr, n, forma), hi=rng.uniform(1500, 4000))
    ton += 0.5 * osc(fr * rng.choice([1.5, 2.0, 2.01]), n)
    nz = barrido(ruido(n, rng, 1.0), 400 * (6 * bell + 1), "bp", 1.0)
    y = (rng.uniform(0.3, 0.6) * norm(ton) + norm(nz)) * bell ** 1.4
    sentido = lado(rng)
    s = 1 if sentido.startswith("izq") else -1
    y = paneo(y, s * np.tanh((u - pico) * 5))
    y = reverb(y, rng, rng.uniform(0.8, 1.6), 0.2)
    return y, f"Paso con efecto Doppler ({forma}, {f:.0f} Hz) de {fmt(d)} s, {sentido}"


def _golpe_para_invertir(rng):
    tipo = rng.choice(["boom", "metal", "ruido", "acorde"])
    n = n_(0.6)
    if tipo == "boom":
        m = osc(np.linspace(rng.uniform(90, 160), 40, n), n) * env_exp(n, 0.25)
        m += 0.5 * filtro(ruido(n, rng), hi=3000) * env_exp(n, 0.02)
    elif tipo == "metal":
        f0 = rng.uniform(180, 600)
        r = np.sort(rng.uniform(1, 6, 7))
        m = modal(f0 * r, rng.uniform(0.1, 0.5, 7), rng.uniform(0.3, 1, 7), n)
    elif tipo == "ruido":
        m = filtro(ruido(n, rng, 1.0), lo=rng.uniform(200, 800), hi=rng.uniform(3000, 9000)) * env_exp(n, 0.06)
    else:
        f0 = rng.uniform(80, 200)
        m = sum(osc(f0 * r, n, "saw") for r in (1, 1.5, 2, 2.4)) * env_exp(n, 0.3)
        m = filtro(m, hi=2500)
    return norm(m), tipo


def succion_reverse(rng, k):
    m, tipo = _golpe_para_invertir(rng)
    rt = rng.uniform(1.5, 3.5)
    y = reverb(m, rng, rt, 1.0, damp=rng.uniform(3000, 8000))
    y = y[::-1].copy()
    y = y[-n_(rt * rng.uniform(0.7, 1.0)):]
    y = fades(y, 0.3, 0.004)
    nombres = {"boom": "golpe grave", "metal": "golpe metálico", "ruido": "ráfaga de ruido", "acorde": "acorde"}
    return y, f"Succión inversa (reverb invertida de un {nombres[tipo]}) de {fmt(len(y)/SR)} s, acaba en seco"


def succion_aspiracion(rng, k):
    d = rng.uniform(0.8, 2.5)
    n = n_(d)
    u = np.linspace(0, 1, n)
    e = u ** rng.uniform(2, 5)
    flo, fhi = rng.uniform(200, 600), rng.uniform(3000, 9000)
    m = barrido(ruido(n, rng, rng.choice([0.0, 1.0])), flo * (fhi / flo) ** u ** 1.5, "bp", rng.uniform(0.6, 1.3))
    f0 = rng.uniform(80, 300)
    m = norm(m) + rng.uniform(0.1, 0.4) * osc(f0 * 2 ** (u * rng.uniform(1, 3)), n)
    y = paneo(m * e, rng.uniform(-0.3, 0.3))
    y += 0.3 * paneo(norm(barrido(ruido(n, rng), flo * (fhi / flo) ** u, "bp", 1.0)) * e, rng.choice([-0.7, 0.7]))
    y = fades(y, 0.05, 0.003)
    return y, f"Aspiración ascendente de {fmt(d)} s que corta en seco (transición a revelación)"


# =================================================================== RISER


def riser_ruido(rng, k):
    d = rng.uniform(2, 8)
    n = n_(d)
    u = np.linspace(0, 1, n)
    flo, fhi = rng.uniform(150, 400), rng.uniform(6000, 12000)
    curva = rng.uniform(1.0, 2.5)
    fc = flo * (fhi / flo) ** u ** curva
    color = rng.choice([0.0, 0.5, 1.0])
    L = barrido(ruido(n, rng, color), fc, "bp", rng.uniform(0.7, 1.5))
    R = barrido(ruido(n, rng, color), fc, "bp", rng.uniform(0.7, 1.5))
    e = 0.03 + u ** rng.uniform(1.2, 3)
    y = np.stack([L, R], 1) * e[:, None]
    final = rng.choice(["corte", "caida"])
    if final == "caida":
        y = np.concatenate([y, y[-1:] * np.exp(-tv(n_(0.4)) / 0.08)[:, None] * np.stack([ruido(n_(0.4), rng)] * 2, 1)], 0)
    y = fades(y, 0.05, 0.005)
    return y, f"Riser de ruido de {fmt(d)} s ({'blanco' if color == 0 else 'rosado'}), filtro que sube hasta {fhi/1000:.0f} kHz, final {'en seco' if final == 'corte' else 'con caída breve'}"


def riser_tonal(rng, k):
    d = rng.uniform(2, 8)
    n = n_(d)
    u = np.linspace(0, 1, n)
    voces = rng.integers(3, 8)
    f0 = rng.uniform(55, 220)
    octs = rng.uniform(1, 2.5)
    curva = rng.uniform(1.2, 2.5)
    y = np.zeros((n, 2))
    for i in range(voces):
        cents = rng.uniform(-25, 25)
        fr = f0 * 2 ** (cents / 1200) * 2 ** (octs * u ** curva) * rng.choice([1, 1, 2, 1.5])
        v = osc(fr, n, rng.choice(["saw", "square"]), rng.uniform(0, 6.28))
        y += paneo(v, -0.8 + 1.6 * i / max(1, voces - 1)) / voces
    fc = 300 * (rng.uniform(4000, 9000) / 300) ** u
    y = np.stack([barrido(y[:, c], fc, "lp") for c in range(2)], 1)
    trem = rng.uniform() < 0.5
    if trem:
        rate = 2 + 14 * u ** 2
        y *= (1 - 0.5 * (0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(rate) / SR)))[:, None]
    y += 0.3 * st(barrido(ruido(n, rng), fc, "bp", 1.0))
    y *= (0.05 + u ** rng.uniform(1.3, 2.5))[:, None]
    y = fades(y, 0.05, 0.004)
    return y, f"Riser tonal de {fmt(d)} s: {voces} osciladores desafinados que suben {fmt(octs)} octavas{', trémolo que se acelera' if trem else ''}"


def riser_shepard(rng, k):
    d = rng.uniform(3, 8)
    n = n_(d)
    t = tv(n)
    vel = rng.uniform(0.25, 0.8)
    fmin = rng.uniform(30, 60)
    N = 8
    centro = np.log2(rng.uniform(300, 700) / fmin)
    y = np.zeros((n, 2))
    for i in range(N):
        pos = (i + vel * t) % N
        fr = fmin * 2 ** pos
        amp = np.exp(-0.5 * ((pos - centro) / 1.3) ** 2)
        for c, det in enumerate((0, rng.uniform(1, 4))):
            y[:, c] += amp * osc(fr * 2 ** (det / 1200), n, fase=rng.uniform(0, 6.28))
    y *= (0.15 + np.linspace(0, 1, n) ** 1.5)[:, None]
    y = reverb(fades(y, 0.3, 0.02), rng, 1.5, 0.2)
    return y, f"Riser de escala de Shepard de {fmt(d)} s (sensación de subida infinita, {fmt(vel, 2)} oct/s)"


def riser_tension(rng, k):
    d = rng.uniform(3, 8)
    n = n_(d)
    u = np.linspace(0, 1, n)
    base = rng.uniform(300, 900)
    voces = rng.integers(4, 7)
    bend = rng.uniform(1, 4)
    y = np.zeros((n, 2))
    for i in range(voces):
        semi = i * rng.choice([1, 1, 2])
        vib = (0.002 + 0.01 * u) * np.sin(2 * np.pi * rng.uniform(4.5, 6.5) * t_(n) + rng.uniform(0, 6))
        fr = base * 2 ** (semi / 12) * 2 ** (bend * u ** 2 / 12) * (1 + vib)
        v = filtro(osc(fr, n, "saw"), hi=rng.uniform(1500, 3500))
        y += paneo(v, rng.uniform(-0.8, 0.8)) / voces
    y *= (0.05 + u ** 2)[:, None]
    cola = min(n, n_(rng.uniform(1.0, 1.6)))
    rc = np.zeros((n, 2))
    rc[-cola:] = np.stack([filtro(ruido(cola, rng), lo=4000) for _ in range(2)], 1) * (np.linspace(0, 1, cola) ** 4)[:, None]
    y = norm(y) + 0.6 * rc
    y = fades(reverb(y, rng, 1.8, 0.2), 0.1, 0.004)
    return y, f"Riser de tensión tipo cuerdas ({voces} voces en clúster, sube {fmt(bend)} semitonos) de {fmt(d)} s con platillo invertido final"


def t_(n):
    return tv(n)


# ================================================================= IMPACTO


def impacto_cine(rng, k):
    n = n_(2.5)
    t = tv(n)
    f0, f1 = rng.uniform(90, 160), rng.uniform(30, 48)
    tp = rng.uniform(0.05, 0.25)
    fr = f1 + (f0 - f1) * np.exp(-t / tp)
    sub = osc(fr, n) * env_exp(n, rng.uniform(0.4, 1.2), 0.002)
    click = filtro(ruido(n, rng), hi=rng.uniform(3000, 8000)) * env_exp(n, rng.uniform(0.004, 0.015))
    cuerpo = filtro(ruido(n, rng, 1.0), lo=rng.uniform(120, 300), hi=rng.uniform(600, 1500)) * env_exp(n, rng.uniform(0.05, 0.15))
    m = sub + rng.uniform(0.3, 0.8) * norm(click) + rng.uniform(0.3, 0.9) * norm(cuerpo)
    m = saturar(m, rng.uniform(1, 3))
    rt = rng.uniform(1.5, 4)
    y = reverb(m, rng, rt, rng.uniform(0.15, 0.35), damp=rng.uniform(3000, 7000))
    return y, f"Impacto cinematográfico grave (sub {f0:.0f}→{f1:.0f} Hz) con cola de reverb de {fmt(rt)} s"


RAT_METAL = [1.0, 1.59, 2.14, 2.30, 2.65, 2.92, 3.16, 3.50, 4.15, 4.60, 5.40, 6.27]


def impacto_metal(rng, k):
    n = n_(3.0)
    f0 = rng.uniform(150, 600)
    np_ = rng.integers(6, 11)
    rat = np.sort(rng.choice(RAT_METAL, np_, replace=False)) * rng.uniform(0.97, 1.03, np_)
    dec = rng.uniform(0.6, 2.5) / rat ** rng.uniform(0.3, 0.9)
    m = modal(f0 * rat, dec, rng.uniform(0.3, 1.0, np_), n)
    m += 0.4 * norm(filtro(ruido(n, rng), lo=1000)) * env_exp(n, 0.006)
    if rng.uniform() < 0.5:
        m += 0.6 * osc(np.linspace(110, 45, n), n) * env_exp(n, 0.25)
    rt = rng.uniform(2, 4)
    y = reverb(norm(m), rng, rt, 0.3, damp=8000)
    return y, f"Golpe metálico resonante (fundamental {f0:.0f} Hz, {np_} modos) con reverb de sala de {fmt(rt)} s"


def golpe_seco(rng, k):
    n = n_(0.6)
    f = rng.uniform(55, 110)
    m = osc(np.linspace(f * 1.4, f, n), n) * env_exp(n, rng.uniform(0.08, 0.2), 0.001)
    m += rng.uniform(0.5, 1.0) * norm(filtro(ruido(n, rng, 1.0), hi=rng.uniform(300, 900))) * env_exp(n, rng.uniform(0.03, 0.08))
    m += 0.2 * norm(filtro(ruido(n, rng), lo=1500)) * env_exp(n, 0.003)
    y = reverb(norm(m), rng, rng.uniform(0.3, 0.7), rng.uniform(0.08, 0.15), damp=4000)
    return y, f"Golpe seco y sordo (mesa o madera, {f:.0f} Hz), sala pequeña"


def impacto_tambor(rng, k):
    n = n_(2.0)
    f0 = rng.uniform(60, 120)
    t = tv(n)
    caida = 1 + 0.15 * np.exp(-t / 0.05)
    m = np.zeros(n)
    for r, a, d in ((1, 1, 0.5), (1.59, 0.5, 0.3), (2.14, 0.35, 0.2), (2.65, 0.2, 0.15)):
        m += a * osc(f0 * r * caida, n) * env_exp(n, d * rng.uniform(0.6, 1.4), 0.001)
    m += 0.5 * norm(filtro(ruido(n, rng), lo=200, hi=2000)) * env_exp(n, 0.01)
    flam = rng.uniform() < 0.4
    if flam:
        m2 = np.zeros(n)
        colocar(m2, m * 0.6, rng.uniform(0.02, 0.045))
        m = m + m2
    rt = rng.uniform(1.5, 3)
    y = reverb(saturar(norm(m), 1.5), rng, rt, 0.25)
    return y, f"Tambor grande tipo taiko ({f0:.0f} Hz){' con doble golpe' if flam else ''}, reverb de {fmt(rt)} s"


def impacto_distorsion(rng, k):
    n = n_(2.0)
    t = tv(n)
    f0 = rng.uniform(70, 130)
    m = osc(40 + (f0 - 40) * np.exp(-t / 0.1), n) * env_exp(n, rng.uniform(0.3, 0.8))
    m += norm(filtro(ruido(n, rng), hi=5000)) * env_exp(n, 0.03)
    m = saturar(m, rng.uniform(5, 12))
    if rng.uniform() < 0.5:
        m = triturar(m, int(rng.integers(4, 8)), int(rng.integers(2, 10)))
    cr = np.zeros(n)
    idx = rng.integers(0, n, int(rng.integers(40, 200)))
    cr[idx] = rng.uniform(-1, 1, len(idx)) * np.exp(-idx / SR / 0.4)
    m = norm(m) + 0.3 * filtro(cr, lo=1000)
    y = reverb(m, rng, rng.uniform(1.5, 3), 0.25, damp=5000)
    return y, f"Impacto distorsionado y sucio ({f0:.0f} Hz) con chisporroteo en la cola"


# ============================================================= BRAAM/DRONE

INTERVALOS = {"quinta": [1, 1.5, 2], "segunda menor": [1, 1.0595, 2], "tritono": [1, 1.4142, 2], "octavas": [1, 2, 4], "menor": [1, 1.189, 1.5, 2]}


def braam(rng, k):
    d = rng.uniform(2.5, 5)
    n = n_(d)
    raiz = rng.uniform(36, 62)
    nombre = list(INTERVALOS)[k % len(INTERVALOS)]
    y = np.zeros((n, 2))
    for i, r in enumerate(INTERVALOS[nombre]):
        for j in range(rng.integers(2, 4)):
            v = osc(raiz * r * 2 ** (rng.uniform(-15, 15) / 1200), n, rng.choice(["saw", "square"]), rng.uniform(0, 6.28))
            y += paneo(v, rng.uniform(-0.7, 0.7))
    a = rng.uniform(0.03, 0.25)
    u = np.linspace(0, 1, n)
    pk = rng.uniform(0.1, 0.3)
    fc = np.where(u < pk, 150 + (rng.uniform(1500, 4500) - 150) * (u / pk), 0)
    fpk = fc.max()
    fc = np.where(u < pk, fc, fpk * (400 / fpk) ** ((u - pk) / (1 - pk)))
    y = np.stack([barrido(y[:, c], fc, "lp", orden=2) for c in range(2)], 1)
    e = np.minimum(1, tv(n) / a) * np.where(u > 0.7, ((1 - u) / 0.3) ** 1.5, 1)
    y = saturar(norm(y) * e[:, None], rng.uniform(2, 5))
    y += 0.5 * st(osc(raiz, n) * e)
    y = reverb(y, rng, rng.uniform(2.5, 4), 0.3, damp=4000)
    return y, f"Braam cinematográfico de {fmt(d)} s, raíz {raiz:.0f} Hz, intervalo de {nombre}, filtro que se abre y se cierra"


def drone_tenso(rng, k):
    d = rng.uniform(8, 12)
    n = n_(d)
    y = np.zeros((n, 2))
    base = rng.uniform(40, 90)
    for i in range(rng.integers(3, 6)):
        f = base * rng.choice([1, 1.5, 2, 1.0595, 3]) + rng.uniform(-1, 1)
        v = osc(f, n, rng.choice(["sine", "saw"]), rng.uniform(0, 6.28))
        lfo = 0.4 + 0.6 * suave(n, rng, rng.uniform(0.1, 0.4))
        y += paneo(v * lfo, rng.uniform(-0.8, 0.8))
    y = filtro(y, hi=rng.uniform(400, 1200))
    fc = 200 + 1500 * suave(n, rng, 0.15)
    y += 0.4 * np.stack([norm(barrido(ruido(n, rng, 1.0), fc, "bp", 0.5)) for _ in range(2)], 1)
    y = fades(norm(y), 1.5, 1.5)
    y = reverb(y, rng, 3, 0.3, damp=3000)
    return y, f"Drone tenso grave de {fmt(d)} s (base {base:.0f} Hz) con batido lento y banda de ruido que respira"


def drone_agudo(rng, k):
    d = rng.uniform(8, 12)
    n = n_(d)
    base = rng.uniform(900, 2200)
    y = np.zeros((n, 2))
    voces = rng.integers(3, 6)
    for i in range(voces):
        f = base * 2 ** (i * rng.choice([1, 1, 2]) / 12)
        vib = 1 + 0.003 * np.sin(2 * np.pi * rng.uniform(4, 6) * tv(n) + rng.uniform(0, 6))
        trem = 0.6 + 0.4 * suave(n, rng, 0.3)
        y += paneo(osc(f * vib, n) * trem, rng.uniform(-0.9, 0.9)) / voces
    u = np.linspace(0, 1, n)
    y *= (0.2 + 0.8 * u ** rng.uniform(0.5, 2))[:, None]
    y = reverb(fades(y, 2, 1.0), rng, 3, 0.35)
    return y, f"Drone agudo disonante de {fmt(d)} s ({voces} sinusoides en clúster sobre {base:.0f} Hz), tensión creciente"


# =================================================================== FOLEY


def papel_hoja(rng, k):
    d = rng.uniform(0.4, 0.9)
    n = n_(d)
    bell = campana(n, rng.uniform(0.3, 0.6), 1.5, 2)
    nz = filtro(ruido(n, rng), lo=rng.uniform(800, 1500), hi=rng.uniform(6000, 10000))
    flutter = 0.6 + 0.4 * np.abs(np.sin(2 * np.pi * np.cumsum(rng.uniform(15, 40) + 10 * suave(n, rng, 3)) / SR))
    cr = np.zeros(n)
    idx = rng.integers(0, n, int(rng.integers(10, 50)))
    cr[idx] = rng.uniform(-1, 1, len(idx))
    cr = filtro(cr, lo=2000)
    m = norm(nz) * bell * flutter + 0.5 * norm(cr) * bell
    flap = filtro(ruido(n, rng), hi=350) * env_exp(n, 0.03)
    m = colocar(m, 0.4 * norm(flap), d * 0.75)
    y = reverb(paneo(m, rng.uniform(-0.3, 0.3)), rng, 0.4, 0.08)
    return y, f"Pasar una hoja de papel ({fmt(d, 2)} s)"


def papel_arrugar(rng, k):
    d = rng.uniform(1.0, 2.5)
    n = n_(d)
    bandas = [filtro(ruido(n, rng), lo=c * 0.7, hi=c * 1.4) for c in (1500, 2800, 4500, 7000)]
    m = np.zeros(n)
    ne = int(rng.integers(80, 300))
    tiempos = np.sort(rng.beta(rng.uniform(1, 2), rng.uniform(1, 2), ne)) * (d - 0.01)
    for t0 in tiempos:
        b = bandas[rng.integers(0, 4)]
        L = n_(rng.uniform(0.001, 0.006))
        i = n_(t0)
        seg = b[i:i + L] * np.exp(-np.arange(min(L, n - i)) / max(1, L / 3)) * rng.uniform(0.2, 1)
        m[i:i + len(seg)] += seg
    m += 0.15 * norm(filtro(ruido(n, rng), lo=1000, hi=6000)) * suave(n, rng, 4)
    y = reverb(paneo(norm(m), rng.uniform(-0.3, 0.3)), rng, 0.3, 0.06)
    return y, f"Arrugar papel ({ne} crujidos en {fmt(d)} s)"


def sello(rng, k):
    n = n_(0.5)
    f = rng.uniform(80, 140)
    golpe = osc(np.linspace(f * 1.3, f, n), n) * env_exp(n, rng.uniform(0.05, 0.09))
    golpe += 0.7 * norm(filtro(ruido(n, rng), hi=rng.uniform(500, 1200))) * env_exp(n, 0.03)
    golpe += 0.5 * norm(filtro(ruido(n, rng), lo=1000, hi=4000)) * env_exp(n, 0.012)
    golpe += 0.3 * modal([rng.uniform(300, 700), rng.uniform(900, 1500)], [0.03, 0.02], [1, 0.5], n)
    golpe = norm(golpe)
    tot = np.zeros(n_(1.4))
    t0 = 0.0
    desc = "Sello de caucho golpeando papel sobre mesa"
    if rng.uniform() < 0.5:
        tap = 0.3 * norm(filtro(ruido(n, rng), lo=300, hi=2500)) * env_exp(n, 0.015)
        colocar(tot, tap, 0.0)
        t0 = rng.uniform(0.25, 0.45)
        desc += ", con toque previo en el tampón"
    colocar(tot, golpe, t0)
    if rng.uniform() < 0.4:
        colocar(tot, golpe * rng.uniform(0.7, 0.95), t0 + rng.uniform(0.35, 0.55))
        desc += ", doble estampado"
    tot = tot[:n_(t0 + 1.0)]
    y = reverb(paneo(tot, rng.uniform(-0.2, 0.2)), rng, rng.uniform(0.3, 0.6), 0.1)
    return y, desc


def _tecla(rng, n, fuerza=1.0):
    m = norm(filtro(ruido(n, rng), lo=2000)) * env_exp(n, 0.002) * 0.6
    m += modal(rng.uniform(1800, 3500, 3), rng.uniform(0.008, 0.02, 3), rng.uniform(0.3, 1, 3), n)
    m += 0.6 * osc(rng.uniform(120, 200), n) * env_exp(n, 0.015)
    r = 0.3 * modal(rng.uniform(2500, 4000, 2), [0.006, 0.005], [1, 0.5], n)
    colocar(m, r, rng.uniform(0.03, 0.06))
    return norm(m) * fuerza


def maquina_escribir(rng, k):
    d = rng.uniform(1.5, 4)
    n = n_(d + 1.5)
    y = np.zeros(n)
    t = 0.05
    rate = rng.uniform(6, 11)
    nt = 0
    while t < d:
        y = colocar(y, _tecla(rng, n_(0.12), rng.uniform(0.6, 1.0)), t)
        nt += 1
        t += rng.exponential(1 / rate) + 0.03
        if rng.uniform() < 0.12:
            t += rng.uniform(0.15, 0.4)
    campanilla = k % 2 == 0
    if campanilla:
        nb = n_(1.2)
        fb = rng.uniform(2100, 3000)
        bell = modal([fb, fb * 2.76, fb * 5.4], [0.6, 0.3, 0.15], [1, 0.4, 0.2], nb)
        y = colocar(y, 0.5 * bell, t)
        ns = n_(0.4)
        sl = norm(filtro(ruido(ns, rng), lo=500, hi=2000)) * campana(ns, 0.2, 1, 1) * 0.4
        y = colocar(y, sl, t + 0.15)
        t += 0.6
    y = y[:n_(t + 0.3)]
    yy = reverb(paneo(norm(y), rng.uniform(-0.2, 0.2)), rng, 0.5, 0.1)
    return yy, f"Máquina de escribir: {nt} pulsaciones en {fmt(d)} s{' y campanilla de retorno de carro' if campanilla else ''}"


def obturador(rng, k):
    n = n_(0.1)
    def click():
        m = modal(rng.uniform(2000, 6000, 4), rng.uniform(0.003, 0.012, 4), rng.uniform(0.3, 1, 4), n)
        m += 0.5 * norm(filtro(ruido(n, rng), lo=1500)) * env_exp(n, 0.002)
        return norm(m)
    espejo = 0.6 * norm(filtro(ruido(n, rng), lo=300, hi=700)) * env_exp(n, 0.01)
    vel = rng.uniform(0.03, 0.15)
    tot = np.zeros(n_(1.0))
    colocar(tot, click() + espejo, 0.01)
    colocar(tot, click() * 0.8, 0.01 + vel)
    fin = 0.15 + vel
    motor = k % 2 == 1
    if motor:
        dm = rng.uniform(0.25, 0.5)
        nm = n_(dm)
        fm = rng.uniform(150, 300)
        w = filtro(osc(fm * np.linspace(1.1, 0.95, nm), nm, "saw"), lo=400, hi=3000)
        w *= 0.7 + 0.3 * np.sign(np.sin(2 * np.pi * 60 * tv(nm)))
        w = norm(w) * campana(nm, 0.1, 1, 0.5) * 0.4
        colocar(tot, w, 0.05 + vel)
        fin = 0.1 + vel + dm
    tot = tot[:n_(fin + 0.1)]
    y = reverb(paneo(tot, rng.uniform(-0.2, 0.2)), rng, 0.3, 0.06)
    return y, f"Obturador de cámara réflex (1/{int(round(1/vel))} aprox.){' con arrastre motorizado' if motor else ''}"


def latido(rng, k):
    d = rng.uniform(4, 8)
    n = n_(d + 0.5)
    y = np.zeros(n)
    bpm0 = rng.uniform(50, 110)
    acel = k == 0
    bpm1 = bpm0 * (1.6 if acel else 1.0)
    t = 0.1
    nb = n_(0.4)
    f1, f2 = rng.uniform(45, 62), rng.uniform(62, 85)
    while t < d:
        bpm = bpm0 + (bpm1 - bpm0) * t / d
        per = 60 / bpm
        for f, amp, off in ((f1, 1.0, 0), (f2, rng.uniform(0.55, 0.8), per * rng.uniform(0.25, 0.35))):
            b = osc(f * (1 + 0.3 * np.exp(-tv(nb) / 0.02)), nb) * env_exp(nb, rng.uniform(0.06, 0.1), 0.008)
            b += 0.3 * norm(filtro(ruido(nb, rng), hi=180)) * env_exp(nb, 0.04)
            colocar(y, amp * b, t + off)
        t += per
    y = filtro(y[:n_(d)], hi=rng.uniform(150, 220))
    return st(norm(y)), f"Latido de corazón {'acelerándose de ' + str(int(bpm0)) + ' a ' + str(int(bpm1)) if acel else 'a ' + str(int(bpm0))} ppm, {fmt(d)} s"


def reloj(rng, k):
    tipos = ["pared", "pendulo", "bolsillo", "cocina", "antiguo"]
    tipo = tipos[k % len(tipos)]
    d = rng.uniform(4, 8)
    n = n_(d + 1)
    y = np.zeros(n)
    rate = {"pared": 1.0, "pendulo": 1.0, "bolsillo": 5.0, "cocina": 2.0, "antiguo": 1.0}[tipo]
    fb = {"pared": 3000, "pendulo": 1600, "bolsillo": 5000, "cocina": 3800, "antiguo": 2200}[tipo] * rng.uniform(0.85, 1.15)
    nt = n_(0.08)
    t, i = 0.05, 0
    while t < d:
        f = fb * (1 if i % 2 == 0 else rng.uniform(0.75, 0.85))
        m = modal([f, f * 1.7, f * 2.6], [0.01, 0.006, 0.004], [1, 0.5, 0.3], nt)
        m += 0.3 * osc(rng.uniform(200, 400), nt) * env_exp(nt, 0.006)
        colocar(y, m * (0.4 if tipo == "bolsillo" else 1.0), t)
        t += 1 / rate
        i += 1
    y = y[:n_(d)]
    rt = 1.8 if tipo in ("pendulo", "antiguo") else 0.4
    yy = reverb(paneo(norm(y), rng.uniform(-0.2, 0.2)), rng, rt, 0.25 if rt > 1 else 0.08)
    nombres = {"pared": "reloj de pared", "pendulo": "reloj de péndulo en sala grande", "bolsillo": "reloj de bolsillo rápido", "cocina": "temporizador de cocina", "antiguo": "reloj antiguo con eco"}
    return yy, f"Tic-tac de {nombres[tipo]}, {fmt(d)} s"


def pasos(rng, k):
    tipos = ["hormigon", "grava", "pasillo", "madera"]
    tipo = tipos[k % 4]
    d = rng.uniform(3, 6)
    n = n_(d + 1)
    y = np.zeros((n, 2))
    per = rng.uniform(0.45, 0.7)
    t, i = 0.05, 0
    ns = n_(0.25)
    while t < d:
        h = norm(filtro(ruido(ns, rng), hi=rng.uniform(400, 1200))) * env_exp(ns, 0.03)
        h += 0.6 * osc(rng.uniform(70, 110), ns) * env_exp(ns, 0.04)
        toe = 0.4 * norm(filtro(ruido(ns, rng), lo=1000, hi=3000)) * env_exp(ns, 0.015)
        s = colocar(h.copy(), toe, rng.uniform(0.05, 0.09))
        if tipo == "grava":
            g = np.zeros(ns)
            idx = rng.integers(0, n_(0.12), 120)
            g[idx] = rng.uniform(-1, 1, 120)
            s += 0.8 * norm(filtro(g, lo=1000, hi=5000))
        if tipo == "madera":
            s += 0.4 * modal(rng.uniform(150, 400, 3), [0.08, 0.06, 0.05], [1, 0.6, 0.4], ns)
        colocar(y, paneo(norm(s) * rng.uniform(0.7, 1), (-0.15 if i % 2 else 0.15)), t)
        t += per * rng.uniform(0.92, 1.08)
        i += 1
    y = y[:n_(d)]
    rt, wet = (1.4, 0.3) if tipo == "pasillo" else (0.4, 0.08)
    y = reverb(y, rng, rt, wet)
    nombres = {"hormigon": "sobre hormigón", "grava": "sobre grava", "pasillo": "en pasillo con eco", "madera": "sobre tarima de madera"}
    return y, f"Pasos {nombres[tipo]} ({i} pasos, {fmt(d)} s)"


def puerta_chirrido(rng, k):
    d = rng.uniform(1.5, 3)
    n = n_(d)
    f = 80 + rng.uniform(150, 350) * suave(n, rng, rng.uniform(1, 3))
    ph = np.cumsum(f * (1 + 0.05 * rng.standard_normal(n))) / SR
    imp = np.zeros(n)
    imp[np.nonzero(np.diff(np.floor(ph)) > 0)[0]] = 1.0
    nr = n_(0.05)
    ir = modal(rng.uniform(500, 2200, 4), rng.uniform(0.005, 0.02, 4), rng.uniform(0.4, 1, 4), nr)
    m = fftconv(imp, ir)[:n] * campana(n, rng.uniform(0.2, 0.5), 0.8, 1.2)
    y = reverb(paneo(norm(m), rng.uniform(-0.3, 0.3)), rng, 1.2, 0.2)
    return y, f"Chirrido de bisagra metálica oxidada ({fmt(d)} s)"


def puerta_golpe(rng, k):
    n = n_(1.5)
    m = osc(np.linspace(rng.uniform(70, 100), 45, n), n) * env_exp(n, 0.15)
    m += norm(filtro(ruido(n, rng, 1.0), hi=rng.uniform(600, 1500))) * env_exp(n, 0.05)
    for j in range(int(rng.integers(3, 7))):
        r = modal(rng.uniform(800, 3000, 3), rng.uniform(0.01, 0.04, 3), [1, 0.5, 0.3], n_(0.2))
        colocar(m, r * rng.uniform(0.1, 0.35), rng.uniform(0.03, 0.25))
    rt = rng.uniform(1.0, 2.2)
    y = reverb(norm(m), rng, rt, 0.3, damp=4000)
    return y, f"Portazo de puerta metálica (celda o mamparo) con traqueteo, eco de {fmt(rt)} s"


def cristal_rotura(rng, k):
    d = rng.uniform(0.6, 1.5)
    n = n_(d + 0.5)
    y = np.zeros((n, 2))
    golpe = norm(filtro(ruido(n_(0.05), rng), lo=2000)) * env_exp(n_(0.05), 0.008)
    colocar(y, st(golpe), 0)
    nsh = int(rng.integers(30, 70))
    for j in range(nsh):
        t0 = d * rng.uniform(0, 1) ** 2
        L = n_(0.4)
        fr = rng.uniform(2000, 9000, 3)
        s = modal(fr, rng.uniform(0.02, 0.3, 3), rng.uniform(0.3, 1, 3), L) * rng.uniform(0.1, 0.5)
        colocar(y, paneo(s, rng.uniform(-0.9, 0.9)), t0)
    y = reverb(y, rng, 1.0, 0.2, damp=10000)
    return y, f"Cristal que se rompe ({nsh} fragmentos en {fmt(d)} s)"


def cerrojo(rng, k):
    n = n_(1.0)
    ds = rng.uniform(0.2, 0.4)
    ns = n_(ds)
    sl = norm(filtro(ruido(ns, rng), lo=1000, hi=4000)) * campana(ns, 0.5, 1, 1) * (0.5 + 0.5 * suave(ns, rng, 30))
    y = np.zeros(n)
    colocar(y, 0.4 * sl, 0.02)
    cl = modal(rng.uniform(1000, 3000, 3), [0.03, 0.02, 0.01], [1, 0.6, 0.4], n_(0.2))
    cl += osc(rng.uniform(120, 200), n_(0.2)) * env_exp(n_(0.2), 0.03)
    colocar(y, norm(cl), 0.02 + ds)
    y = y[:n_(ds + 0.3)]
    yy = reverb(paneo(norm(y), rng.uniform(-0.2, 0.2)), rng, 0.8, 0.15)
    return yy, "Cerrojo metálico: deslizamiento y encaje"


# ================================================================= DIGITAL


def glitch(rng, k):
    nseg = int(rng.integers(6, 20))
    partes = []
    for _ in range(nseg):
        L = n_(rng.uniform(0.01, 0.12))
        tipo = rng.choice(["tono", "crush", "tartamudeo", "barrido", "silencio"], p=[0.25, 0.25, 0.2, 0.15, 0.15])
        if tipo == "tono":
            s = osc(rng.uniform(200, 4000), L, rng.choice(["square", "sine", "saw"]))
        elif tipo == "crush":
            s = triturar(ruido(L, rng) * 0.8 + 0.4 * osc(rng.uniform(100, 800), L), int(rng.integers(2, 6)), int(rng.integers(4, 40)))
        elif tipo == "tartamudeo":
            b = n_(rng.uniform(0.005, 0.03))
            base = osc(rng.uniform(300, 2000), b, "square") * 0.5 + ruido(b, rng) * 0.5
            s = np.tile(base, L // b + 1)[:L]
        elif tipo == "barrido":
            s = osc(np.geomspace(rng.uniform(100, 600), rng.uniform(2000, 8000), L)[::rng.choice([1, -1])], L)
        else:
            s = np.zeros(L)
        s = fades(s * rng.uniform(0.4, 1), 0.001, 0.001)
        partes.append(paneo(s, rng.uniform(-0.9, 0.9)))
    y = np.concatenate(partes, 0)
    return y, f"Glitch digital de {fmt(len(y)/SR, 2)} s ({nseg} fragmentos: tonos, bitcrush, tartamudeo)"


def teletipo(rng, k):
    d = rng.uniform(2, 5)
    n = n_(d + 0.5)
    y = np.zeros(n)
    rate = rng.uniform(10, 16)
    t = 0.05
    nt = n_(0.05)
    lineas = 0
    while t < d:
        lon = rng.uniform(0.6, 1.6)
        fin = min(d, t + lon)
        while t < fin:
            m = modal(rng.uniform(1500, 3000, 2), rng.uniform(0.005, 0.01, 2), [1, 0.5], nt)
            m += 0.4 * osc(200, nt) * env_exp(nt, 0.008)
            colocar(y, m * rng.uniform(0.6, 1), t)
            t += 1 / rate * rng.uniform(0.85, 1.15)
        lineas += 1
        if k % 2 == 0:
            colocar(y, 0.3 * modal([2600, 7176], [0.4, 0.2], [1, 0.3], n_(0.6)), t)
        t += rng.uniform(0.2, 0.45)
    f0 = rng.choice([50, 60])
    hum = sum(osc(f0 * h, n) / h for h in range(1, 6))
    y = norm(y) + 0.12 * norm(hum) + 0.05 * norm(filtro(ruido(n, rng), lo=200, hi=2000))
    y = y[:n_(d)]
    return reverb(paneo(y, rng.uniform(-0.2, 0.2)), rng, 0.5, 0.1), f"Teletipo de agencia: {lineas} líneas en {fmt(d)} s, con zumbido del motor"


def radio_interferencia(rng, k):
    d = rng.uniform(2, 5)
    n = n_(d)
    est = filtro(ruido(n, rng), lo=300, hi=3500)
    am = 0.3 + 0.7 * suave(n, rng, rng.uniform(3, 10)) ** 2
    cr = np.zeros(n)
    idx = rng.integers(0, n, int(rng.integers(50, 300)))
    cr[idx] = rng.uniform(-1, 1, len(idx))
    m = norm(est) * am + 0.4 * filtro(cr, lo=500)
    f = rng.uniform(300, 600) + rng.uniform(800, 2500) * suave(n, rng, rng.uniform(0.5, 2))
    m += rng.uniform(0.15, 0.5) * osc(f, n)
    if rng.uniform() < 0.5:
        gate = (suave(n, rng, 2) > 0.4).astype(float)
        gate = np.convolve(gate, np.ones(200) / 200, "same")
        m *= 0.3 + 0.7 * gate
    y = paneo(norm(m), rng.uniform(-0.3, 0.3))
    return fades(y, 0.02, 0.05), f"Interferencia de radio: estática, silbido de sintonía y cortes ({fmt(d)} s)"


def alarma(rng, k):
    tipos = ["triple", "dos_tonos", "cabina", "sirena", "intermitente", "despertador"]
    tipo = tipos[k % len(tipos)]
    d = rng.uniform(1.5, 4)
    n = n_(d)
    t = tv(n)
    f1 = rng.uniform(800, 2500)
    forma = rng.choice(["square", "sine", "tri"])
    if tipo == "triple":
        per = rng.uniform(0.6, 1.0)
        ph = t % per
        gate = ((ph < 0.36) & ((ph % 0.12) < 0.08)).astype(float)
        src = osc(f1, n, forma)
    elif tipo == "dos_tonos":
        rate = rng.uniform(2, 4)
        f2 = f1 * rng.uniform(0.7, 0.85)
        fr = np.where((t * rate) % 1 < 0.5, f1, f2)
        src = osc(fr, n, forma)
        gate = np.ones(n)
    elif tipo == "cabina":
        per = rng.uniform(0.8, 1.2)
        fr = np.where((t % per) < 0.15, f1 * 0.6, f1 * 0.45)
        src = osc(fr, n, "square")
        gate = ((t % per) < 0.35).astype(float)
    elif tipo == "sirena":
        per = rng.uniform(0.8, 1.5)
        fr = 600 + 800 * ((t % per) / per)
        src = osc(fr, n, forma)
        gate = np.ones(n)
    elif tipo == "intermitente":
        per = rng.uniform(0.6, 1.2)
        gate = ((t % per) < per / 2).astype(float)
        src = osc(f1, n, forma)
    else:
        per = rng.uniform(0.8, 1.1)
        ph = t % per
        gate = ((ph < 0.4) & ((ph % 0.1) < 0.06)).astype(float)
        src = osc(f1 * 1.5, n, "square")
    g = np.convolve(gate, np.ones(144) / 144, "same")
    m = filtro(src, hi=5000) * g
    y = reverb(paneo(m, rng.uniform(-0.3, 0.3)), rng, 0.6, 0.12)
    nombres = {"triple": "triple pitido", "dos_tonos": "alarma de dos tonos", "cabina": "aviso de cabina", "sirena": "sirena ascendente", "intermitente": "pitido intermitente", "despertador": "despertador digital"}
    return y, f"Alarma: {nombres[tipo]} ({forma}, {f1:.0f} Hz), {fmt(d)} s"


ESCALA = [0, 2, 4, 7, 9, 12, 14, 16, 19]


def ui_bip(rng, k):
    pasos_ = int(rng.integers(2, 7))
    base = rng.uniform(600, 1600)
    sentido = ["sube", "baja", "aleatorio"][k % 3]
    notas = rng.choice(ESCALA, pasos_)
    notas = np.sort(notas) if sentido == "sube" else (np.sort(notas)[::-1] if sentido == "baja" else notas)
    forma = rng.choice(["sine", "tri", "square"])
    partes = []
    for nt in notas:
        L = n_(rng.uniform(0.03, 0.08))
        s = osc(base * 2 ** (nt / 12), L, forma) * env_exp(L, 0.04, 0.002)
        partes.append(filtro(s, hi=6000) if forma == "square" else s)
    m = np.concatenate(partes)
    y = reverb(paneo(m, rng.uniform(-0.3, 0.3)), rng, 0.5, 0.15)
    return y, f"Bip de interfaz/datos: {pasos_} notas que {'suben' if sentido == 'sube' else 'bajan' if sentido == 'baja' else 'saltan'} ({forma})"


MORSE = {"A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.", "L": ".-..", "M": "--", "O": "---", "R": ".-.", "S": "...", "T": "-", "Y": "-.--", "Q": "--.-"}


def morse(rng, k):
    palabra = ["SOS", "CQD", "MAYDAY", "ALFA", "ROMEO", "DATOS"][k % 6]
    u = rng.uniform(0.05, 0.09)
    f = rng.uniform(550, 850)
    gate = []
    for letra in palabra:
        for s in MORSE[letra]:
            gate += [1] * (1 if s == "." else 3) + [0]
        gate += [0, 0]
    gate = np.repeat(np.array(gate, float), n_(u))
    gate = np.convolve(gate, np.ones(192) / 192, "same")
    n = len(gate)
    m = osc(f, n) * gate + 0.06 * norm(filtro(ruido(n, rng), lo=300, hi=3000))
    return fades(paneo(m, 0), 0.05, 0.05), f"Telégrafo en Morse: «{palabra}» a {f:.0f} Hz"


def escaneo(rng, k):
    d = rng.uniform(2, 3)
    n = n_(d)
    y = np.zeros((n, 2))
    rate = rng.uniform(20, 40)
    t = 0.0
    while t < d - 0.05:
        L = n_(rng.uniform(0.01, 0.03))
        s = osc(rng.uniform(1000, 5000), L) * env_exp(L, 0.01)
        colocar(y, paneo(s * rng.uniform(0.2, 0.6), rng.uniform(-0.8, 0.8)), t)
        t += rng.exponential(1 / rate)
    u = np.linspace(0, 1, n)
    fc = 500 * 10 ** (np.abs(np.sin(np.pi * u * rng.uniform(1, 3))))
    y += 0.3 * st(norm(barrido(ruido(n, rng), fc, "bp", 0.4)))
    y += 0.1 * st(osc(rng.uniform(55, 120), n))
    return fades(y, 0.02, 0.05), f"Escaneo / procesamiento de datos ({fmt(d)} s): pitidos rápidos y barrido de filtro"


# ================================================================ AMBIENTE

DUR_AMB = 20.0
XF = 2.0


def _amb_n():
    return n_(DUR_AMB + XF)


def amb_viento(rng, k):
    n = _amb_n()
    tipo = ["suave", "fuerte", "silbante"][k % 3]
    y = np.zeros((n, 2))
    for c in range(2):
        fc = 200 + rng.uniform(300, 1000) * suave(n, rng, rng.uniform(0.05, 0.3))
        y[:, c] = norm(barrido(ruido(n, rng, 1.5 if tipo != "fuerte" else 1.0), fc, "bp", rng.uniform(0.8, 1.6)))
    rachas = 0.3 + 0.7 * suave(n, rng, rng.uniform(0.1, 0.25))
    y *= rachas[:, None]
    if tipo == "silbante":
        fw = 600 + 900 * suave(n, rng, 0.15)
        w = norm(barrido(ruido(n, rng), fw, "bp", 0.04)) * rachas ** 2
        y += 0.5 * paneo(w, 0.3 * np.sin(2 * np.pi * 0.05 * tv(n)))
    return bucle(y, XF), f"Viento {tipo} en bucle de {fmt(DUR_AMB, 0)} s, con rachas"


def amb_maquinas(rng, k):
    n = _amb_n()
    f0 = [50, 60][k % 2]
    hum = sum(osc(f0 * h, n) * rng.uniform(0.2, 1) / h for h in range(1, 8))
    y = st(0.3 * norm(hum))
    y += 0.5 * np.stack([norm(filtro(ruido(n, rng, 1.0), hi=2000)) for _ in range(2)], 1)
    per = rng.uniform(0.4, 1.2)
    t = 0.1
    nc = n_(0.5)
    while t < DUR_AMB + XF:
        cl = modal(rng.uniform(150, 600, 3), rng.uniform(0.05, 0.2, 3), [1, 0.6, 0.4], nc)
        cl += 0.5 * norm(filtro(ruido(nc, rng), lo=300, hi=1500)) * env_exp(nc, 0.04)
        colocar(y, paneo(cl * 0.4, rng.uniform(-0.5, 0.5)), t)
        t += per
    y = reverb(y, rng, 1.6, 0.3, damp=3000)[:n]
    return bucle(y, XF), f"Sala de máquinas en bucle: zumbido de {f0} Hz, golpeteo rítmico cada {fmt(per, 2)} s"


def amb_cabina(rng, k):
    n = _amb_n()
    y = np.stack([norm(filtro(ruido(n, rng, 2.0), hi=rng.uniform(500, 900))) for _ in range(2)], 1)
    fe = rng.uniform(80, 140)
    mot = sum(osc(fe * h + rng.uniform(-0.3, 0.3), n) / h for h in (1, 2, 3)) + 0.7 * osc(fe * 1.004, n)
    y += 0.35 * st(norm(mot)) * (0.85 + 0.15 * suave(n, rng, 0.2))[:, None]
    y += 0.04 * st(osc(rng.uniform(3000, 6000), n))
    return bucle(y, XF), f"Cabina de avión en vuelo en bucle: rumor grave y zumbido de motor de {fe:.0f} Hz"


def amb_ciudad(rng, k):
    n = _amb_n()
    y = np.stack([norm(filtro(ruido(n, rng, 2.0), hi=300)) for _ in range(2)], 1) * (0.6 + 0.4 * suave(n, rng, 0.1))[:, None]
    t = rng.uniform(0.5, 3)
    while t < DUR_AMB:
        dcar = rng.uniform(2, 4)
        nn = n_(dcar)
        bell = campana(nn, 0.5, 2, 2)
        car = norm(barrido(ruido(nn, rng, 1.0), 200 + 800 * bell, "bp", 1.0)) * bell
        colocar(y, paneo(car * rng.uniform(0.2, 0.5), np.linspace(-0.9, 0.9, nn) * rng.choice([-1, 1])), t)
        t += rng.uniform(3, 7)
    nh = n_(1.2)
    if k % 2 == 0:
        bocina = filtro(osc(rng.uniform(350, 450), nh, "saw") + osc(rng.uniform(450, 550), nh, "saw"), hi=1500) * campana(nh, 0.1, 0.5, 0.5)
        colocar(y, paneo(0.08 * norm(bocina), rng.uniform(-0.6, 0.6)), rng.uniform(6, 16))
        extra = "bocina lejana"
    else:
        ns = n_(6)
        sir = osc(700 + 300 * np.sin(2 * np.pi * 0.5 * tv(ns)), ns, "tri") * campana(ns, 0.5, 1, 1)
        colocar(y, paneo(0.06 * sir, 0.4), rng.uniform(6, 14))
        extra = "sirena lejana"
    y = reverb(y, rng, 2.0, 0.3, damp=2500)[:n]
    return bucle(y, XF), f"Ciudad de noche en bucle: tráfico lejano, coches que pasan y {extra}"


def amb_celda(rng, k):
    n = _amb_n()
    y = st(norm(filtro(ruido(n, rng, 2.0), hi=150)) * 0.5 + 0.05 * osc(50, n))
    t = rng.uniform(0.5, 2)
    gotas = 0
    while t < DUR_AMB:
        nd = n_(0.06)
        f = rng.uniform(800, 1500)
        g = osc(f * (1 + 3 * tv(nd) / 0.06), nd) * env_exp(nd, rng.uniform(0.02, 0.04))
        colocar(y, paneo(g * rng.uniform(0.3, 0.8), rng.uniform(-0.7, 0.7)), t)
        t += rng.uniform(1.5, 4)
        gotas += 1
    if k % 2 == 0:
        cad = np.zeros(n_(1.0))
        for j in range(6):
            colocar(cad, modal(rng.uniform(1500, 4000, 2), [0.05, 0.03], [1, 0.5], n_(0.2)) * rng.uniform(0.2, 0.5), rng.uniform(0, 0.7))
        colocar(y, paneo(0.3 * cad, rng.uniform(-0.8, 0.8)), rng.uniform(8, 15))
    y = reverb(y, rng, rng.uniform(2.5, 4), 0.5, damp=3500)[:n]
    return bucle(y, XF), f"Celda o cripta de piedra en bucle: tono de sala, gotas de agua con eco{' y cadenas lejanas' if k % 2 == 0 else ''}"


def amb_tormenta(rng, k):
    n = _amb_n()
    y = np.stack([norm(filtro(ruido(n, rng, 1.0), lo=500, hi=9000)) for _ in range(2)], 1) * 0.5
    for c in range(2):
        g = np.zeros(n)
        nn = int(rng.uniform(300, 800) * (DUR_AMB + XF))
        g[rng.integers(0, n, nn)] = rng.uniform(-1, 1, nn)
        y[:, c] += 0.4 * norm(filtro(g, lo=1500))
    for j in range(int(rng.integers(1, 3))):
        dt = rng.uniform(4, 7)
        nt = n_(dt)
        tr = norm(filtro(ruido(nt, rng, 2.0), hi=rng.uniform(200, 400))) * campana(nt, rng.uniform(0.03, 0.12), 0.7, 1.5) * (0.5 + 0.5 * suave(nt, rng, 3))
        colocar(y, paneo(tr * 1.5, rng.uniform(-0.6, 0.6)), rng.uniform(3, 17 - dt / 2))
    y += 0.3 * np.stack([norm(filtro(ruido(n, rng, 2.0), hi=400)) for _ in range(2)], 1) * suave(n, rng, 0.15)[:, None]
    return bucle(y, XF), "Tormenta en bucle: lluvia intensa, truenos que retumban y viento de fondo"


def amb_campo(rng, k):
    n = _amb_n()
    y = 0.2 * np.stack([norm(filtro(ruido(n, rng, 2.0), hi=600)) for _ in range(2)], 1)
    for j in range(int(rng.integers(3, 6))):
        f = rng.uniform(3800, 5200)
        rate = rng.uniform(1.0, 2.5)
        t = tv(n)
        grupo = ((t * rate + rng.uniform()) % 1 < 0.25).astype(float)
        pulso = (np.sin(2 * np.pi * rng.uniform(25, 40) * t) > 0).astype(float)
        g = np.convolve(grupo * pulso, np.ones(48) / 48, "same")
        y += paneo(osc(f, n) * g * rng.uniform(0.1, 0.3), rng.uniform(-0.9, 0.9))
    y = reverb(y, rng, 1.2, 0.2)[:n]
    return bucle(y, XF), "Campo de noche en bucle: grillos y brisa suave"


# ------------------------------------------------- MAR (familia añadida el 28/12/2026; solo AÑADE archivos)
def _ola_rompiente(rng, dur):
    """Una ola en la orilla: rompiente brillante que se oscurece al lavar la arena y resaca que sisea al retirarse."""
    n = n_(dur)
    u = np.linspace(0, 1, n)
    pico = rng.uniform(0.08, 0.14)
    env = campana(n, pico, 1.4, 1.1)
    fc = 700 + rng.uniform(4500, 7000) * np.exp(-u / rng.uniform(0.12, 0.2))  # brillo que cae tras romper
    cuerpo = norm(barrido(ruido(n, rng, 1.0), fc, "lp", orden=2)) * env
    g = np.zeros(n)
    k = int(rng.uniform(700, 1300) * dur)
    g[rng.integers(0, n, k)] = rng.uniform(-1, 1, k) * (0.3 + u[rng.integers(0, n, k)])
    fizz = norm(filtro(g, lo=2500, hi=9000)) * campana(n, 0.6, 1.5, 1.3)  # burbujas al retirarse
    grave = norm(filtro(ruido(n, rng, 2.0), hi=160)) * campana(n, pico, 1.0, 1.4)
    return 0.8 * cuerpo + 0.3 * fizz + 0.45 * grave


def mar_orilla(rng, k):
    n = _amb_n()
    cama = norm(filtro(ruido(n, rng, 2.0), lo=40, hi=900))
    y = np.stack([cama, norm(filtro(ruido(n, rng, 2.0), lo=40, hi=900))], 1)
    y *= (0.25 + 0.15 * suave(n, rng, 0.15))[:, None]  # la mar de fondo nunca se calla
    t = rng.uniform(0, 1.0)
    per = [rng.uniform(6.5, 8.0), rng.uniform(5.0, 6.2)][k % 2]
    while t < DUR_AMB + XF:
        d = per * rng.uniform(1.5, 1.9)  # las olas se solapan: no hay huecos de silencio
        o = _ola_rompiente(rng, d)
        colocar(y, paneo(o * rng.uniform(0.6, 1.0), rng.uniform(-0.4, 0.4)), t)
        t += per * rng.uniform(0.8, 1.2)
    y = reverb(y, rng, 0.9, 0.15, damp=6500)[:n]
    return bucle(y, XF), f"Orilla del mar en bucle: olas que rompen cada ~{fmt(per, 1)} s, espuma que se apaga y resaca, con mar de fondo continua"


def mar_abierto(rng, k):
    n = _amb_n()
    y = np.stack([norm(filtro(ruido(n, rng, 2.0), lo=30, hi=500)) for _ in range(2)], 1)
    oleaje = 0.45 + 0.55 * (0.5 + 0.5 * np.sin(2 * np.pi * tv(n) / rng.uniform(7, 10))) * suave(n, rng, 0.2)
    y *= oleaje[:, None]
    y += 0.15 * np.stack([norm(filtro(ruido(n, rng, 1.0), lo=800, hi=4000)) for _ in range(2)], 1) * (suave(n, rng, 0.4) ** 2)[:, None]
    return bucle(y, XF), "Mar abierto en bucle: oleaje grave sin rompiente, chapoteo lejano contra el casco"


def mar_puerto(rng, k):
    n = _amb_n()
    y = 0.15 * np.stack([norm(filtro(ruido(n, rng, 2.0), hi=300)) for _ in range(2)], 1)
    t = 0.05
    while t < DUR_AMB + XF:
        nd = n_(rng.uniform(0.15, 0.4))
        ch = norm(barrido(ruido(nd, rng, 1.0), np.full(nd, rng.uniform(250, 900)), "bp", 0.9)) * campana(nd, 0.2, 1.5, 2.5)
        colocar(y, paneo(ch * rng.uniform(0.25, 0.6), rng.uniform(-0.8, 0.8)), t)
        t += rng.uniform(0.25, 0.9)
    for _ in range(int(rng.integers(2, 4))):
        nd = n_(rng.uniform(0.6, 1.2))
        tt = tv(nd)
        f0 = rng.uniform(180, 320) * (1 + 0.15 * np.sin(2 * np.pi * rng.uniform(1.5, 3) * tt))
        cr = np.sin(2 * np.pi * np.cumsum(f0) / SR) * (np.sin(2 * np.pi * 35 * tt) > 0.2) * campana(nd, 0.4, 2, 2)
        colocar(y, paneo(norm(filtro(cr, lo=150, hi=2500)) * 0.12, rng.uniform(-0.6, 0.6)), rng.uniform(1, DUR_AMB - 1.5))
    y = reverb(y, rng, 1.0, 0.18, damp=5000)[:n]
    return bucle(y, XF), "Puerto en bucle: agua que golpea el muelle y crujido de amarras"


def agua_resaca(rng, k):
    d = rng.uniform(3.0, 4.0)
    n = n_(d)
    g = np.zeros(n)
    kk = int(rng.uniform(2500, 4000) * d)
    g[rng.integers(0, n, kk)] = rng.uniform(-1, 1, kk)
    fizz = norm(filtro(g, lo=2000, hi=10000)) * campana(n, 0.15, 1.2, 1.5)
    arr = norm(barrido(ruido(n, rng, 1.0), np.linspace(2500, 500, n), "bp", 0.8)) * campana(n, 0.25, 1.0, 1.8)
    y = 0.6 * fizz + 0.7 * arr
    y = paneo(y, np.linspace(rng.uniform(-0.3, 0.3), rng.uniform(-0.6, 0.6), n))
    return reverb(y, rng, 0.6, 0.1), f"Resaca: el agua se retira por la arena siseando ({fmt(d, 1)} s)"


# ================================================================ CATÁLOGO
# (carpeta, prefijo de archivo, descriptor, cantidad, función)
CATALOGO = [
    ("whoosh", "whoosh", "aire", 10, whoosh_aire),
    ("whoosh", "whoosh", "grave", 6, whoosh_grave),
    ("whoosh", "whoosh", "rapido", 6, whoosh_rapido),
    ("whoosh", "whoosh", "doppler", 5, whoosh_doppler),
    ("whoosh", "whoosh", "succion_reverse", 5, succion_reverse),
    ("whoosh", "whoosh", "aspiracion", 4, succion_aspiracion),
    ("riser", "riser", "ruido", 7, riser_ruido),
    ("riser", "riser", "tonal", 7, riser_tonal),
    ("riser", "riser", "shepard", 4, riser_shepard),
    ("riser", "riser", "tension", 6, riser_tension),
    ("impacto", "impacto", "cine", 12, impacto_cine),
    ("impacto", "impacto", "metal", 7, impacto_metal),
    ("impacto", "impacto", "seco", 6, golpe_seco),
    ("impacto", "impacto", "tambor", 5, impacto_tambor),
    ("impacto", "impacto", "distorsion", 6, impacto_distorsion),
    ("braam_drone", "braam", "cine", 10, braam),
    ("braam_drone", "drone", "tenso", 8, drone_tenso),
    ("braam_drone", "drone", "agudo", 6, drone_agudo),
    ("foley", "foley", "papel_hoja", 6, papel_hoja),
    ("foley", "foley", "papel_arrugar", 5, papel_arrugar),
    ("foley", "foley", "sello", 6, sello),
    ("foley", "foley", "maquina_escribir", 6, maquina_escribir),
    ("foley", "foley", "obturador", 6, obturador),
    ("foley", "foley", "latido", 5, latido),
    ("foley", "foley", "reloj", 5, reloj),
    ("foley", "foley", "pasos", 4, pasos),
    ("foley", "foley", "puerta_chirrido", 2, puerta_chirrido),
    ("foley", "foley", "puerta_golpe", 2, puerta_golpe),
    ("foley", "foley", "cristal", 2, cristal_rotura),
    ("foley", "foley", "cerrojo", 2, cerrojo),
    ("digital", "digital", "glitch", 10, glitch),
    ("digital", "digital", "teletipo", 5, teletipo),
    ("digital", "digital", "radio", 6, radio_interferencia),
    ("digital", "digital", "alarma", 6, alarma),
    ("digital", "digital", "bip", 6, ui_bip),
    ("digital", "digital", "morse", 3, morse),
    ("digital", "digital", "escaneo", 4, escaneo),
    ("ambiente", "ambiente", "viento", 3, amb_viento),
    ("ambiente", "ambiente", "sala_maquinas", 2, amb_maquinas),
    ("ambiente", "ambiente", "cabina_avion", 2, amb_cabina),
    ("ambiente", "ambiente", "ciudad_noche", 2, amb_ciudad),
    ("ambiente", "ambiente", "celda_piedra", 2, amb_celda),
    ("ambiente", "ambiente", "tormenta", 2, amb_tormenta),
    ("ambiente", "ambiente", "campo_noche", 1, amb_campo),
    # carpeta propia «mar» para generarla sola (--solo mar) sin tocar ningún archivo existente
    ("mar", "ambiente", "mar_orilla", 2, mar_orilla),
    ("mar", "ambiente", "mar_abierto", 1, mar_abierto),
    ("mar", "ambiente", "puerto", 1, mar_puerto),
    ("mar", "foley", "agua_resaca", 2, agua_resaca),
]


def tareas(solo=None):
    out = []
    for carpeta, pref, desc, cant, fn in CATALOGO:
        if solo and carpeta != solo:
            continue
        for k in range(cant):
            nombre = f"{pref}_{desc}_{k+1:02d}"
            out.append((carpeta, nombre, fn.__name__, k))
    return out


# ============================================================ MEDIR Y NORMALIZAR


def escribir_wav(ruta, x, flotante=False):
    x = np.asarray(x, dtype=np.float64)
    if x.ndim == 1:
        x = st(x)
    if flotante:
        datos = x.astype("<f4").tobytes()
        fmtc, bits = 3, 32
    else:
        datos = (np.clip(x, -1, 1 - 1 / 32768) * 32767).round().astype("<i2").tobytes()
        fmtc, bits = 1, 16
    ch = 2
    with open(ruta, "wb") as f:
        f.write(b"RIFF" + struct.pack("<I", 36 + len(datos)) + b"WAVE")
        f.write(b"fmt " + struct.pack("<IHHIIHH", 16, fmtc, ch, SR, SR * ch * bits // 8, ch * bits // 8, bits))
        f.write(b"data" + struct.pack("<I", len(datos)) + datos)


def medir(ruta):
    """Devuelve (LUFS integrados, pico verdadero dBTP) medidos con ffmpeg ebur128."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", ruta, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    txt = r.stderr
    resumen = txt[txt.rfind("Summary:"):]
    mi = re.search(r"I:\s+(-?[\d.]+|-inf) LUFS", resumen)
    mp = re.search(r"True peak:\s+Peak:\s+(-?[\d.]+|-inf) dBFS", resumen)
    lufs = float(mi.group(1)) if mi and mi.group(1) != "-inf" else -99.0
    tp = float(mp.group(1)) if mp and mp.group(1) != "-inf" else -99.0
    return lufs, tp


def limitar(y, techo, ventana=96):
    """Limitador sencillo: máximo deslizante + suavizado de la ganancia."""
    a = np.max(np.abs(y), axis=1)
    m = a.copy()
    s = 1
    while s < ventana:
        m[s:] = np.maximum(m[s:], m[:-s])
        m[:-s] = np.maximum(m[:-s], m[s:])
        s *= 2
    g = np.minimum(1.0, techo / np.maximum(m, 1e-9))
    ker = np.hanning(ventana * 2 + 1)
    ker /= ker.sum()
    g = np.convolve(np.pad(g, ventana, mode="edge"), ker, "same")[ventana:-ventana]
    y = y * g[:, None]
    return np.clip(y, -techo, techo)


def recortar_cola(y, umbral_db=-66.0, fo=0.03):
    a = np.max(np.abs(y), axis=1)
    idx = np.nonzero(a > 10 ** (umbral_db / 20))[0]
    if len(idx) == 0:
        return y
    fin = min(len(y), idx[-1] + n_(fo))
    y = y[:fin].copy()
    return fades(y, 0.0, fo)


def procesar(args):
    carpeta, nombre, fn_nombre, k, formato, tmpdir = args
    fn = globals()[fn_nombre]
    seed = SEMILLA_BASE + zlib.crc32(nombre.encode())
    rng = np.random.default_rng(seed)
    y, desc = fn(rng, k)
    y = np.asarray(y, dtype=np.float64)
    if y.ndim == 1:
        y = st(y)
    amb = carpeta == "ambiente" or nombre.startswith("ambiente_")  # bucles de «mar» = ambientes (los existentes no cambian)
    y = y - y.mean(axis=0)
    y = y / (np.max(np.abs(y)) + 1e-12) * 0.5
    if not amb:  # los ambientes no llevan fundidos: son bucles continuos
        y = recortar_cola(fades(y, 0.0005, 0.003), umbral_db=-72.0)
    objetivo = OBJ_AMBIENTE if amb else OBJ_ONESHOT
    tmp = os.path.join(tmpdir, nombre + ".wav")
    techo = 10 ** ((TECHO_TP - 0.6) / 20)
    for intento in range(4):
        escribir_wav(tmp, y, flotante=True)
        lufs, tp = medir(tmp)
        g = (-3.0 - tp) if lufs < -70 else (objetivo - lufs)
        if abs(g) < 0.5 and tp <= TECHO_TP:
            break
        y = y * 10 ** (g / 20)
        if np.max(np.abs(y)) > techo:
            y = limitar(y, techo)
        escribir_wav(tmp, y, flotante=True)
        lufs, tp = medir(tmp)
        if tp > TECHO_TP - 0.1:
            y = y * 10 ** ((TECHO_TP - 0.3 - tp) / 20)
    if not amb:
        y = recortar_cola(y, umbral_db=-70.0)
    destino_dir = os.path.join(BASE, carpeta)
    os.makedirs(destino_dir, exist_ok=True)
    wav16 = os.path.join(tmpdir, nombre + "_16.wav")
    escribir_wav(wav16, y)
    ext = "flac" if formato == "flac" else "wav"
    final = os.path.join(destino_dir, f"{nombre}.{ext}")
    if ext == "flac":
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", wav16, "-c:a", "flac",
                        "-compression_level", "12", "-sample_fmt", "s16", final], check=True)
    else:
        os.replace(wav16, final)
    lufs, tp = medir(final)
    return {
        "archivo": f"{carpeta}/{nombre}.{ext}",
        "familia": carpeta,
        "duracion_s": round(len(y) / SR, 2),
        "origen": "sintetizado",
        "licencia": "propio",
        "descripcion": desc,
        "lufs": lufs if lufs > -70 else "no medible",
        "pico_dbtp": tp,
        "semilla": seed,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--formato", choices=["flac", "wav"], default="flac")
    ap.add_argument("--solo", help="genera solo una carpeta (whoosh, riser, impacto, braam_drone, foley, digital, ambiente, mar)")
    ap.add_argument("--lista", action="store_true")
    ap.add_argument("--procesos", type=int, default=os.cpu_count() or 2)
    a = ap.parse_args()
    ts = tareas(a.solo)
    if a.lista:
        for t in ts:
            print(f"{t[0]}/{t[1]}")
        print(f"Total: {len(ts)}")
        return
    filas = []
    with tempfile.TemporaryDirectory() as tmpdir:
        with ProcessPoolExecutor(a.procesos) as ex:
            for i, fila in enumerate(ex.map(procesar, [t + (a.formato, tmpdir) for t in ts]), 1):
                filas.append(fila)
                print(f"[{i}/{len(ts)}] {fila['archivo']}  {fila['duracion_s']} s  {fila['lufs']} LUFS  {fila['pico_dbtp']} dBTP", flush=True)
    man = os.path.join(BASE, "MANIFIESTO.csv")
    previas = []
    if a.solo and os.path.exists(man):
        with open(man, encoding="utf-8") as f:
            previas = [r for r in csv.DictReader(f) if r["familia"] != a.solo]
    campos = ["archivo", "familia", "duracion_s", "origen", "licencia", "descripcion", "lufs", "pico_dbtp", "semilla"]
    todas = previas + filas
    todas.sort(key=lambda r: r["archivo"])
    with open(man, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(todas)
    print(f"Manifiesto: {man} ({len(todas)} filas)")


if __name__ == "__main__":
    sys.exit(main())
