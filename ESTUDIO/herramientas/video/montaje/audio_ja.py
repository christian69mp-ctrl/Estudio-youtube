"""Música y efectos propios de Jager Aviación (D-ESTUDIO-020): amplios, aéreos y fríos.

Distinto de Código Mafia (re menor con ostinato, ticks y latido): aquí mi menor modal con acordes abiertos
(Em9 · Cmaj7 · G6 · D/F#) a compases de 10 s, colchón de cuerdas agudas con vibrato, zumbido de motores de
fondo en los tramos de vuelo, pulso grave de violonchelo en la tensión, piano a notas sueltas en el duelo.
Efectos: aire entre nubes, campanilla de cabina en los capítulos, bips de datos, aviso genérico de terreno
(sin voces ni audios reales de cabina) y golpe grave con retumbo.
"""
import os
import numpy as np
from audio import SR, hz, guardar, leer, filtro, reverb, poner, tono, ruido, bombo, mezclar  # noqa: F401 (mezclar se reexporta)

R = np.random.default_rng(23)
ACORDES = [[40, 47, 54, 55, 59], [36, 43, 52, 55, 59], [43, 50, 55, 59, 64], [42, 50, 54, 57, 62]]   # Em9 Cmaj7 G6 D/F#
COMPAS = 10.0


def acordes(t):
    return ACORDES[int(t // COMPAS) % 4]


def colchon(n, t0, gan=1.0, brillo=0.6, oct=0):
    y = np.zeros((n, 2)); dur = n / SR
    for k in range(int(t0 // COMPAS), int((t0 + dur) // COMPAS) + 2):
        ini = k * COMPAS - t0 - 1.5; Lg = COMPAS + 3.0; m = int(Lg * SR); t = np.arange(m) / SR
        e = np.minimum(1, t / 2.5) * np.minimum(1, np.maximum(0, (Lg - t) / 2.5))
        s = np.zeros((m, 2))
        for nota in ACORDES[k % 4]:
            f = hz(nota + 12 * oct)
            for h, a in enumerate([1, .25 * brillo, .08 * brillo], 1):
                for c, dt in enumerate((-0.0025, 0.0028)):
                    s[:, c] += a * np.sin(2 * np.pi * f * h * (1 + dt) * t + 1.3 * h * c)
        poner(y, ini, s * e[:, None] * 0.045 * gan)
    return y


def cuerdas_agudas(n, t0, gan=1.0):
    """Notas largas agudas con vibrato lento (sensación de altura)."""
    y = np.zeros((n, 2)); dur = n / SR
    for k in range(int(t0 // COMPAS), int((t0 + dur) // COMPAS) + 2):
        nota = ACORDES[k % 4][-1] + 12
        ini = k * COMPAS - t0; Lg = COMPAS; m = int(Lg * SR); t = np.arange(m) / SR
        vib = 1 + 0.004 * np.sin(2 * np.pi * 5.2 * t) * np.minimum(1, t / 2)
        f = hz(nota)
        s = np.sin(2 * np.pi * f * np.cumsum(vib) / SR) + 0.3 * np.sin(4 * np.pi * f * np.cumsum(vib) / SR)
        e = np.minimum(1, t / 3) * np.minimum(1, np.maximum(0, (Lg - t) / 3))
        poner(y, ini, np.stack([s * e, s * e * 0.9], 1) * 0.022 * gan)
    return y


def motores(n, t0, gan=1.0):
    """Zumbido grave de reactores en crucero (ruido filtrado + armónico grave)."""
    t = np.arange(n) / SR + t0
    r = filtro(R.normal(0, 1, (n, 2)), 40, 420, 0.2) * 0.35
    zum = (np.sin(2 * np.pi * 92 * t) * 0.5 + np.sin(2 * np.pi * 184.6 * t) * 0.15)[:, None]
    lfo = (0.85 + 0.15 * np.sin(2 * np.pi * 0.07 * t))[:, None]
    return (r + zum * 0.25) * lfo * 0.08 * gan


def pulso_cello(n, t0, bpm, gan=1.0):
    y = np.zeros((n, 2)); paso = 60 / bpm; dur = n / SR
    k = int(np.ceil(t0 / paso))
    while k * paso < t0 + dur:
        nota = acordes(k * paso)[0] - 12
        poner(y, k * paso - t0, np.stack([tono(hz(nota), 0.9, (1, .6, .3, .15), 0.35, 0.02)] * 2, 1) * 0.16 * gan)
        k += 2 if k % 8 == 7 else 1
    return y


def piano_suelto(n, t0, gan=1.0):
    y = np.zeros((n, 2)); dur = n / SR; paso = 2.5
    k = int(np.ceil(t0 / paso))
    while k * paso < t0 + dur:
        ch = acordes(k * paso); nota = ch[(k * 3) % len(ch)] + 24
        poner(y, k * paso - t0, np.stack([tono(hz(nota), 3.0, (1, .4, .15, .05), 1.4, 0.003)] * 2, 1) * 0.10 * gan, pan=((k % 3) - 1) * 0.3)
        k += 1
    return y


def timbal(gan=1.0):
    return np.stack([bombo(2.2, 62, 34, 0.9, 1.0)] * 2, 1) * 0.5 * gan + np.stack([ruido(2.2, 30, 400, 0.8)] * 2, 1) * 0.12 * gan


def seccion(m, n, t0):
    if m == 'gancho':
        return colchon(n, t0, 0.8, 0.4) + cuerdas_agudas(n, t0, 1.1) + motores(n, t0, 0.8) + pulso_cello(n, t0, 72, 0.6)
    if m == 'misterio':
        return colchon(n, t0, 0.9, 0.5) + cuerdas_agudas(n, t0) + piano_suelto(n, t0, 0.6)
    if m == 'vuelo':
        return colchon(n, t0, 1.0, 0.8) + cuerdas_agudas(n, t0, 0.9) + motores(n, t0, 1.0)
    if m == 'relato':
        return colchon(n, t0, 0.9, 0.6) + piano_suelto(n, t0, 0.5)
    if m == 'tecnico':
        return colchon(n, t0, 0.7, 0.3) + pulso_cello(n, t0, 60, 0.45) + cuerdas_agudas(n, t0, 0.5)
    if m == 'tension':
        return colchon(n, t0, 0.8, 0.4, oct=-1) + pulso_cello(n, t0, 84, 0.9) + cuerdas_agudas(n, t0, 1.0) + motores(n, t0, 0.5)
    if m == 'alarma':
        return colchon(n, t0, 0.6, 0.2, oct=-1) + pulso_cello(n, t0, 96, 1.0) + motores(n, t0, 0.9)
    if m == 'duelo':
        return colchon(n, t0, 0.7, 0.3) + piano_suelto(n, t0, 1.0)
    if m == 'juicio':
        return colchon(n, t0, 0.8, 0.5, oct=-1) + pulso_cello(n, t0, 66, 0.6) + piano_suelto(n, t0, 0.4)
    if m == 'revelacion':
        y = colchon(n, t0, 1.2, 0.9) + cuerdas_agudas(n, t0, 1.4) + pulso_cello(n, t0, 72, 0.8)
        poner(y, 0, timbal(1.0)); return y
    if m == 'resolucion':
        return colchon(n, t0, 1.0, 0.8) + cuerdas_agudas(n, t0, 1.0) + piano_suelto(n, t0, 0.6)
    if m == 'final':
        return colchon(n, t0, 1.1, 0.9) + cuerdas_agudas(n, t0, 1.1) + motores(n, t0, 0.6)
    return np.zeros((n, 2))


def componer_musica(dur, cues):
    N = int(dur * SR); mus = np.zeros((N, 2))
    cues = sorted(cues) + [(dur, None)]
    for (a, m), (b, _) in zip(cues[:-1], cues[1:]):
        a0 = max(0, a - 0.4); n = int((b - a0 + 0.8) * SR)
        if m == 'silencio_corto':      # 0,6 s de vacío como máximo (PROTOCOLOS §14) y vuelve el colchón
            s = np.zeros((n, 2)); i = int(0.6 * SR)
            s[i:] = seccion('duelo', n - i, a0 + 0.6)
            s[i:i + int(1.5 * SR)] *= np.linspace(0, 1, min(int(1.5 * SR), n - i))[:, None]
            i0 = int(a0 * SR); mus[i0:i0 + int(0.6 * SR)] = 0
        else:
            s = seccion(m, n, a0); f = int(0.4 * SR)
            s[:f] *= np.linspace(0, 1, f)[:, None]; s[-f * 2:] *= np.linspace(1, 0, f * 2)[:, None]
        poner(mus, a0, s)
    return reverb(mus, 3.4, 0.36, 6000)


# ------------------------------------------------------------------ efectos
def aire(dur=0.9, gan=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    s = filtro(R.normal(0, 1, (n, 2)), 300, 5000, 0.3)
    e = np.sin(np.pi * t / dur) ** 2
    return s * e[:, None] * 0.18 * gan


def campanilla(gan=1.0):
    """Campanilla genérica de dos tonos (aviso de cabina, no grabación real)."""
    a = tono(hz(81), 1.6, (1, .3, .1), 0.9, 0.002); b = tono(hz(76), 2.0, (1, .3, .1), 1.0, 0.002)
    y = np.zeros((int(2.6 * SR), 2)); poner(y, 0, np.stack([a] * 2, 1) * 0.16 * gan); poner(y, 0.55, np.stack([b] * 2, 1) * 0.16 * gan)
    return y


def bips(n=4, gan=1.0):
    y = np.zeros((int(n * 0.09 * SR + SR * 0.1), 2))
    for i in range(n):
        poner(y, i * 0.09, np.stack([tono(hz(96 + (i % 2) * 3), 0.05, (1,), 0.03, 0.001)] * 2, 1) * 0.05 * gan)
    return y


def aviso_terreno(dur=6.0, gan=1.0):
    """Aviso genérico de alerta (pitidos alternos), sin voz."""
    y = np.zeros((int(dur * SR), 2)); k = 0
    while k * 0.5 < dur - 0.3:
        poner(y, k * 0.5, np.stack([tono(hz(88 if k % 2 == 0 else 84), 0.32, (1, .5), 0.25, 0.004)] * 2, 1) * 0.07 * gan); k += 1
    return y


def golpe_grave(gan=1.0):
    return np.stack([bombo(2.4, 55, 26, 1.0, 1.0)] * 2, 1) * 0.6 * gan + filtro(R.normal(0, 1, (int(2.4 * SR), 2)), 20, 220, 0.2) * 0.25 * np.exp(-np.arange(int(2.4 * SR)) / SR / 0.6)[:, None] * gan


def clic_mecanico():
    return np.stack([ruido(0.06, 1500, 6000, 0.01), ruido(0.06, 1500, 6000, 0.012)], 1) * 0.25


def pasada_avion(dur=1.6, gan=1.0):
    """Pasada de avión (efecto Doppler): zumbido que sube y baja de tono con ruido de chorro."""
    n = int(dur * SR); t = np.arange(n) / SR; k = t / dur
    f = 210 * (1.25 - 0.5 * k)
    ph = 2 * np.pi * np.cumsum(f) / SR
    env_ = np.exp(-((k - 0.5) / 0.22) ** 2)
    zum = (np.sin(ph) * 0.4 + np.sin(2 * ph) * 0.2)[:, None]
    chorro = filtro(R.normal(0, 1, (n, 2)), 200, 4000, 0.3) * 0.6
    pan = np.stack([1 - k, k], 1)
    return (zum + chorro) * env_[:, None] * pan * 0.35 * gan


def obturador():
    a = np.stack([ruido(0.03, 2000, 9000, 0.008), ruido(0.03, 2000, 9000, 0.008)], 1) * 0.5
    y = np.zeros((int(0.2 * SR), 2)); poner(y, 0, a); poner(y, 0.07, a * 0.7); return y


def tecleo_suave(dur):
    y = np.zeros((int(dur * SR) + SR // 10, 2)); t = 0.0
    while t < dur:
        poner(y, t, np.stack([ruido(0.02, 1500, 5000, 0.006)] * 2, 1) * 0.12); t += R.uniform(0.07, 0.16)
    return y


def componer_efectos(mo, dur):
    N = int(dur * SR); fx = np.zeros((N, 2))
    for p in mo.planos:                     # aire en las transiciones por nubes y blanco
        if p.get('tr') == 'logo':
            poner(fx, max(0, p['t0'] - 0.1), pasada_avion(1.6, 1.0))
        elif p.get('tr') in ('nubes', 'blanco'):
            poner(fx, max(0, p['t0'] - 0.3), aire(0.9 if p['tr'] == 'nubes' else 1.4, 0.8))
        elif p.get('tr') == 'horizonte':
            poner(fx, max(0, p['t0'] - 0.2), aire(0.6, 0.5))
    for e in mo.ev:
        t0 = e['t0']; tp = e['tipo']
        if tp == 'ja_capitulo':
            poner(fx, t0, campanilla())
        elif tp in ('ja_telemetria', 'ja_etiqueta', 'ja_informe', 'ja_ficha_avion'):
            poner(fx, t0 + 0.1, bips(4 if tp != 'ja_etiqueta' else 2, 0.8))
            if tp == 'ja_telemetria' and e['p'].get('cuenta'):
                poner(fx, t0, aviso_terreno(min(6.0, e['t1'] - t0)))
        elif tp == 'ja_radioalt':
            D = e['t1'] - t0; poner(fx, t0 + D * 0.62, aviso_terreno(min(3.0, D * 0.35), 0.8))
        elif tp in ('ja_cifra', 'ja_cita', 'ja_pregunta'):
            poner(fx, t0, golpe_grave(0.6))
        elif tp == 'ja_rotulo':
            poner(fx, t0, aire(0.5, 0.5))
        elif tp == 'cajanegra':
            poner(fx, t0, clic_mecanico()); poner(fx, t0 + e['p'].get('abre', 1e9), clic_mecanico())
        elif tp == 'vj_palabra':
            poner(fx, t0, golpe_grave(0.45)); poner(fx, max(0, t0 - 0.25), aire(0.4, 0.6))
        elif tp == 'vj_bienvenida':
            poner(fx, t0, pasada_avion(min(4.5, e['t1'] - t0), 1.1))
        elif tp == 'vj_terminal':
            poner(fx, t0 + 0.3, tecleo_suave(min(5.0, e['t1'] - t0 - 0.5)))
        elif tp == 'vj_ventanilla':
            for tf in e['p'].get('flashes', []):
                poner(fx, t0 + tf, obturador())
        elif tp == 'vj_vuelo':
            poner(fx, t0, motores(int(min(8.0, e['t1'] - t0) * SR), t0, 1.6) * np.linspace(1, 0.2, int(min(8.0, e['t1'] - t0) * SR))[:, None])
        elif tp == 'vj_cabina':
            if e['p'].get('alarma') is not None:
                poner(fx, t0 + e['p']['alarma'], aviso_terreno(min(5.0, e['t1'] - t0 - e['p']['alarma']), 0.9))
            for (tc, _) in e['p'].get('cantos', []):
                poner(fx, t0 + tc, bips(2, 1.2))
        elif tp == 'ja_final':
            poner(fx, t0, campanilla(0.8))
        # motor 2 / 2.0 (D-ESTUDIO-042): whoosh al entrar cada mundo y golpes/clics sincronizados con lo que aparece
        elif tp in ('ja8_mapa', 'ja8_esquema', 'ja8_parallax', 'ja9_globo'):
            poner(fx, max(0, t0 - 0.35), aire(0.8, 0.9))
            if tp == 'ja9_globo':
                poner(fx, t0 + 0.2, pasada_avion(min(3.0, e['t1'] - t0), 0.7))
            if tp == 'ja8_esquema':
                poner(fx, t0 + 0.9, golpe_grave(0.5))       # la pieza se ilumina
        elif tp == 'ja8_cronologia':
            poner(fx, max(0, t0 - 0.3), aire(0.6, 0.7))
            for h in e['p'].get('hitos', []):
                poner(fx, t0 + h['t'], clic_mecanico())
                if h.get('cifra'):
                    poner(fx, t0 + h['t'] + 0.15, bips(3, 0.5))
    for g in mo.golpes:
        poner(fx, g, golpe_grave(1.0))
    return fx


def componer(mo, cues, sal):
    dur = mo.dur
    if not os.path.exists(os.path.join(sal, 'musica.wav')) or os.environ.get('REHACER_MUSICA'):
        guardar(os.path.join(sal, 'musica.wav'), componer_musica(dur, cues) * 0.9)
    guardar(os.path.join(sal, 'efectos.wav'), componer_efectos(mo, dur) * 0.9)
    print('audio ok')
