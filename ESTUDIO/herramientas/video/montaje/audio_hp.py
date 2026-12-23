"""Música y efectos propios de HistoriasProhibidas («El expediente», D-ESTILO-HP).

Distinto de Código Mafia (re menor, ostinato, ticks, latido) y de Jager Aviación (mi menor abierto, cuerdas agudas,
motores): aquí fa menor oscuro a compases lentos de 12 s (Fm · Db · Bbm · C), piano grave a notas sueltas con
mucha cola, cuerdas graves sostenidas y un dron de órgano lejano; sin percusión electrónica. Efectos de archivo:
máquina de escribir con campanilla de retorno, paso de página, clac de proyector, rasgueo de pluma y golpe sordo.
"""
import os
import numpy as np
from audio import SR, hz, guardar, leer, filtro, reverb, poner, tono, ruido, bombo, mezclar  # noqa: F401

R = np.random.default_rng(41)
# Limitador de pico real a −1,5 dBTP para todo lo NUEVO del canal (Muse 23/12/2026). Se añade como -af en el ffmpeg final.
# Con alimiter, el AAC volvía a subir el pico (−1,2 dBTP en Fago v2). loudnorm a −14 LUFS y techo −2,5 dBTP deja −14,4 LUFS / −1,7 dBTP medido.
AF_LIMITE = 'loudnorm=I=-14:TP=-2.5:LRA=11,aresample=48000'
ACORDES = [[41, 48, 53, 56], [37, 44, 49, 53], [46, 53, 58, 61], [36, 43, 52, 55]]   # Fm Db Bbm C
COMPAS = 12.0


def acordes(t):
    return ACORDES[int(t // COMPAS) % 4]


def cuerdas_graves(n, t0, gan=1.0):
    y = np.zeros((n, 2)); dur = n / SR
    for k in range(int(t0 // COMPAS), int((t0 + dur) // COMPAS) + 2):
        ini = k * COMPAS - t0 - 2.0; Lg = COMPAS + 4.0; m = int(Lg * SR); t = np.arange(m) / SR
        e = np.minimum(1, t / 3.5) * np.minimum(1, np.maximum(0, (Lg - t) / 3.5))
        s = np.zeros((m, 2))
        for nota in ACORDES[k % 4][:3]:
            f = hz(nota - 12)
            vib = 1 + 0.003 * np.sin(2 * np.pi * 4.6 * t)
            ph = 2 * np.pi * f * np.cumsum(vib) / SR
            for c, dt in enumerate((-0.002, 0.0024)):
                s[:, c] += np.sin(ph * (1 + dt)) + 0.35 * np.sin(2 * ph * (1 + dt)) + 0.12 * np.sin(3 * ph)
        poner(y, ini, s * e[:, None] * 0.03 * gan)
    return y


def dron(n, t0, gan=1.0):
    t = np.arange(n) / SR + t0
    f = hz(ACORDES[0][0] - 24)
    s = np.sin(2 * np.pi * f * t) * 0.6 + np.sin(2 * np.pi * f * 1.5 * t) * 0.25 + np.sin(2 * np.pi * f * 2 * t) * 0.15
    lfo = 0.8 + 0.2 * np.sin(2 * np.pi * 0.05 * t)
    return np.stack([s * lfo, s * lfo * 0.95], 1) * 0.05 * gan


def piano_grave(n, t0, gan=1.0, paso=3.0):
    y = np.zeros((n, 2)); dur = n / SR
    k = int(np.ceil(t0 / paso))
    while k * paso < t0 + dur:
        ch = acordes(k * paso); nota = ch[(k * 5) % len(ch)] + (12 if k % 4 == 3 else 0)
        poner(y, k * paso - t0, np.stack([tono(hz(nota), 4.0, (1, .5, .2, .08), 2.2, 0.004)] * 2, 1) * 0.12 * gan, pan=((k % 3) - 1) * 0.25)
        k += 1
    return y


def caja_musica(n, t0, gan=1.0):
    """Notas agudas muy suaves y espaciadas (inquietud), sin melodía reconocible."""
    y = np.zeros((n, 2)); dur = n / SR; paso = 4.5
    k = int(np.ceil(t0 / paso))
    while k * paso < t0 + dur:
        nota = acordes(k * paso)[(k * 2) % 4] + 36
        poner(y, k * paso - t0 + 0.7, np.stack([tono(hz(nota), 2.0, (1, .2), 1.2, 0.002)] * 2, 1) * 0.035 * gan)
        k += 1
    return y


def latido_sordo(n, t0, bpm, gan=1.0):
    y = np.zeros((n, 2)); paso = 60 / bpm; dur = n / SR
    k = int(np.ceil(t0 / paso))
    while k * paso < t0 + dur:
        poner(y, k * paso - t0, np.stack([bombo(0.6, 48, 30, 0.35, 0.8)] * 2, 1) * 0.12 * gan); k += 1
    return y


def seccion(m, n, t0):
    if m == 'gancho':
        return cuerdas_graves(n, t0, 1.1) + dron(n, t0, 1.0) + piano_grave(n, t0, 0.9, 2.2) + latido_sordo(n, t0, 54, 0.8)
    if m == 'relato':
        return cuerdas_graves(n, t0, 0.8) + piano_grave(n, t0, 0.7)
    if m == 'misterio':
        return cuerdas_graves(n, t0, 0.8) + dron(n, t0, 0.8) + caja_musica(n, t0)
    if m == 'tension':
        return cuerdas_graves(n, t0, 1.0) + dron(n, t0, 1.1) + latido_sordo(n, t0, 62, 1.0) + piano_grave(n, t0, 0.5, 2.0)
    if m == 'juicio':
        return cuerdas_graves(n, t0, 0.9) + piano_grave(n, t0, 0.8, 2.6) + dron(n, t0, 0.6)
    if m == 'duelo':
        return cuerdas_graves(n, t0, 0.7) + piano_grave(n, t0, 1.0, 3.4)
    if m == 'revelacion':
        y = cuerdas_graves(n, t0, 1.3) + dron(n, t0, 1.2) + piano_grave(n, t0, 0.9, 2.0)
        poner(y, 0, golpe_sordo(1.0)); return y
    if m == 'final':
        return cuerdas_graves(n, t0, 1.0) + piano_grave(n, t0, 0.8) + caja_musica(n, t0, 0.8)
    return np.zeros((n, 2))


def componer_musica(dur, cues):
    N = int(dur * SR); mus = np.zeros((N, 2))
    cues = sorted(cues) + [(dur, None)]
    for (a, m), (b, _) in zip(cues[:-1], cues[1:]):
        a0 = max(0, a - 0.5); n = int((b - a0 + 1.0) * SR)
        s = seccion(m, n, a0); f = int(0.6 * SR)
        s[:f] *= np.linspace(0, 1, f)[:, None]; s[-f * 2:] *= np.linspace(1, 0, f * 2)[:, None]
        poner(mus, a0, s)
    return reverb(mus, 4.2, 0.42, 4500)


# ------------------------------------------------------------------ efectos de archivo
def tecla():
    y = np.zeros((int(0.045 * SR), 2))
    poner(y, 0, np.stack([ruido(0.035, 900, 4500, 0.008), ruido(0.035, 900, 4500, 0.009)], 1) * 0.5)
    poner(y, 0, np.stack([bombo(0.04, 180, 120, 0.02, 0.5)] * 2, 1) * 0.15)
    return y


def maquina(dur, gan=1.0):
    y = np.zeros((int((dur + 1.2) * SR), 2)); t = 0.0
    while t < dur:
        poner(y, t, tecla() * gan * R.uniform(0.6, 1.0)); t += R.uniform(0.06, 0.14)
    poner(y, dur + 0.05, np.stack([tono(hz(96), 0.9, (1, .4, .2), 0.6, 0.001)] * 2, 1) * 0.06 * gan)   # campanilla de retorno
    return y


def pagina(gan=1.0):
    n = int(0.55 * SR); t = np.arange(n) / SR; k = t / 0.55
    s = filtro(R.normal(0, 1, (n, 2)), 600, 7000, 0.3)
    e = np.sin(np.pi * k) ** 1.5 * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * k))
    return s * e[:, None] * 0.14 * gan


def proyector(gan=1.0):
    clac = np.stack([ruido(0.05, 700, 5000, 0.01)] * 2, 1) * 0.35
    n = int(0.8 * SR); t = np.arange(n) / SR
    zum = (np.sin(2 * np.pi * 24 * t) * 0.3 * (np.sin(2 * np.pi * 24 * t) > 0.6))[:, None] * np.exp(-t / 0.4)[:, None]
    y = np.zeros((n, 2)); poner(y, 0, clac * gan); y += np.repeat(zum, 2, 1) * 0.08 * gan
    return y


def pluma(dur=0.9, gan=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    s = filtro(R.normal(0, 1, (n, 2)), 2500, 9000, 0.2)
    e = (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 6 * t))) * np.minimum(1, t / 0.05) * np.minimum(1, (dur - t) / 0.1)
    return s * e[:, None] * 0.05 * gan


def golpe_sordo(gan=1.0):
    return np.stack([bombo(2.0, 50, 28, 0.9, 1.0)] * 2, 1) * 0.5 * gan + \
        filtro(R.normal(0, 1, (int(2.0 * SR), 2)), 20, 180, 0.2) * 0.2 * np.exp(-np.arange(int(2.0 * SR)) / SR / 0.5)[:, None] * gan


def componer_efectos(mo, dur):
    N = int(dur * SR); fx = np.zeros((N, 2))
    for p in mo.planos:
        if p.get('tr') == 'pagina':
            poner(fx, max(0, p['t0'] - 0.1), pagina(0.8))
        elif p.get('tr') == 'proyector':
            poner(fx, max(0, p['t0'] - 0.05), proyector(0.9))
    for e in mo.ev:
        t0 = e['t0']; tp = e['tipo']; D = e['t1'] - t0
        if tp == 'hp_tecleado':
            n = sum(len(s) for s in e['p']['lineas']); poner(fx, t0 + 0.2, maquina(min(D - 0.4, n / e['p'].get('cps', 26)), 0.9))
        elif tp == 'hp_pestana':
            poner(fx, t0, pagina(1.0))
        elif tp == 'hp_margen':
            poner(fx, t0 + 0.1, pluma(0.9))
            if e['p'].get('resolver') is not None:
                poner(fx, t0 + e['p']['resolver'], pluma(1.2, 1.2))
        elif tp in ('hp_palabra', 'hp_cifra', 'hp_pregunta'):
            poner(fx, t0, golpe_sordo(0.55))
        elif tp in ('hp_consta', 'hp_etiqueta'):
            poner(fx, t0 + 0.4, maquina(min(D - 0.8, 4.0), 0.6))
        elif tp == 'hp_recorte':
            poner(fx, t0, pagina(1.1))
        elif tp == 'hp_croquis':
            poner(fx, t0 + 0.2, pluma(min(2.4, D - 0.3), 0.9))
        elif tp in ('hp_final', 'hp_final3d'):
            poner(fx, t0, pagina(1.2))
    for g in mo.golpes:
        poner(fx, g, golpe_sordo(0.9))
    return fx


def componer(mo, cues, sal):
    dur = mo.dur
    if not os.path.exists(os.path.join(sal, 'musica.wav')) or os.environ.get('REHACER_MUSICA'):
        guardar(os.path.join(sal, 'musica.wav'), componer_musica(dur, cues) * 0.9)
    guardar(os.path.join(sal, 'efectos.wav'), componer_efectos(mo, dur) * 0.9)
    print('audio ok')
