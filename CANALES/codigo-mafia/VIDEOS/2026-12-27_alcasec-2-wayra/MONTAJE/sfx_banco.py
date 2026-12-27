"""Banco de SFX de Alcasec 2 (REGLA DE VARIEDAD SONORA, GUIA_EDICION_EPICA.md).
Genera variantes sintéticas deterministas por familia, las guarda en SFX/<familia>_<n>.wav
y reparte los eventos con un planificador: mismo archivo nunca antes de 90 s y como máximo 3 veces.
"""
import os
import numpy as np
import audio as A

AQUI = os.path.dirname(os.path.abspath(__file__)); DIR = os.path.join(AQUI, 'SFX'); os.makedirs(DIR, exist_ok=True)
SR = A.SR
MIN_INTERVALO = 90.0; MAX_USOS = 3


def _rev(x):
    return x[::-1].copy()


def _norm(x, pico=0.9):
    m = np.abs(x).max()
    return x if m < 1e-9 else x / m * pico


def _rg(seed):
    A.RNG = np.random.default_rng(seed)


def _whoosh(dur, sube, lo, hi, seed):
    _rg(seed); w = A.whoosh(dur, sube)
    return A.filtro(w, lo, hi)


def _impacto(f0, f1, tau, ruido_hi, cola=0.0, seed=0):
    _rg(seed); s = A.suma(A.bombo(1.2 + tau, f0, f1, tau), A.ruido(0.5, 40, ruido_hi, 0.06) * 0.5)
    if cola:
        s = A.reverb(np.stack([s, s], 1), 1.8, cola)[:, 0]
    return s


def _braam(f, dur, seed):
    _rg(seed); n = int(dur * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * k * t + k) / k for k in range(1, 9))
    s = np.tanh(s * 2.2) * np.minimum(1, t / 0.08) * np.exp(-t / (dur * 0.55))
    return A.filtro(s, 30, 2500) * 0.6


def _obturador(seed, motor=False):
    _rg(seed); y = np.zeros(int(0.35 * SR))
    for k, p in enumerate((0.0, 0.07 + 0.02 * (seed % 3))):
        c = A.ruido(0.03, 1200 + 400 * k, 8000, 0.008) * (1 if k == 0 else 0.7); i = int(p * SR); y[i:i + len(c)] += c
    if motor:
        m = A.ruido(0.18, 300, 1800, 0.12) * 0.25; y[int(0.1 * SR):int(0.1 * SR) + len(m)] += m
    return y


def _papel(dur, lo, hi, seed):
    _rg(seed); n = int(dur * SR); t = np.arange(n) / SR
    x = A.filtro(A.RNG.normal(0, 1, n), lo, hi) * (0.4 + 0.6 * np.abs(np.sin(2 * np.pi * (3 + seed % 4) * t)))
    return x * np.minimum(1, t / 0.03) * np.minimum(1, (dur - t) / 0.08) * 0.35


def _motor(f, dur, seed):
    _rg(seed); n = int(dur * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * k * t) / k ** 1.5 for k in range(1, 6)) * (0.7 + 0.3 * np.sin(2 * np.pi * 7 * t))
    s += A.filtro(A.RNG.normal(0, 1, n), 60, 600) * 0.4
    return s * np.minimum(1, t / 0.4) * np.minimum(1, (dur - t) / 0.5) * 0.18


def _agua(dur, seed):
    _rg(seed); n = int(dur * SR); t = np.arange(n) / SR
    return A.filtro(A.RNG.normal(0, 1, n), 150, 2500) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.35 * t + seed)) ** 2 * 0.3


def _bips(dur, seed):
    _rg(seed); return A.datos_bips(dur)


def _tecleo(dur, seed):
    _rg(seed); return A.tecleo(dur)


def _glitch(dur, seed):
    _rg(seed); return A.suma(A.glitch(dur), A.glitch(dur * 0.6) * 0.6)


def _sello(f0, seed):
    _rg(seed); return A.suma(A.bombo(0.35, f0, f0 * 0.4, 0.08) * 0.9, A.ruido(0.12, 200, 6000, 0.03) * 0.9)


def _riser(dur, seed, tono_hi=900):
    _rg(seed); n = int(dur * SR); t = np.arange(n) / SR
    x = A.whoosh(dur, True) * (t / dur) ** 2 * 2
    f = 160 + tono_hi * (t / dur) ** 2
    return x + np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.08 * (t / dur) ** 2


def _clic(hi, seed):
    _rg(seed); return A.ruido(0.015, 1500, hi, 0.004) * 1.2


def _pop(f, seed):
    _rg(seed); return A.suma(A.tono(f, 0.12, (1, .3), tau=0.04) * 0.4, A.ruido(0.015, 2000, 9000, 0.004) * 0.3)


def _viento(dur, lo, hi, seed):
    _rg(seed); n = int(dur * SR); t = np.arange(n) / SR
    return A.filtro(A.RNG.normal(0, 1, n), lo, hi) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.13 * t + seed)) * 0.25


def _sirena(dur, f1, f2, seed):
    n = int(dur * SR); t = np.arange(n) / SR
    f = np.where((t % 1.2) < 0.6, f1, f2); s = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return A.filtro(s, 300, 1800) * 0.05 * np.minimum(1, t / 0.8) * np.minimum(1, (dur - t) / 0.8)


def _succion(seed, dur):
    _rg(seed); w = A.whoosh(dur, True); r = _rev(A.reverb(np.stack([w, w], 1), 1.5, 0.5)[:, 0][:int(dur * SR)])
    return r


# familia -> lista de (nombre, generador sin argumentos)
FAMILIAS = {
    'whoosh': [(f'whoosh_{k}', (lambda d=d, s=s, lo=lo, hi=hi, k=k: _whoosh(d, s, lo, hi, 100 + k)))
               for k, (d, s, lo, hi) in enumerate([(0.35, True, 200, 6000), (0.5, True, 300, 4000), (0.6, False, 200, 5000), (0.45, False, 400, 7000),
                                                   (0.7, True, 150, 3000), (0.8, False, 100, 2500), (0.4, True, 800, 9000), (0.55, False, 250, 3500)])],
    'impacto': [(f'impacto_{k}', (lambda a=a, k=k: _impacto(*a, seed=200 + k)))
                for k, a in enumerate([(75, 30, 0.45, 2500), (60, 26, 0.6, 1500), (95, 38, 0.3, 4000), (70, 28, 0.5, 2000, 0.35),
                                       (110, 45, 0.25, 5000), (55, 24, 0.7, 1200, 0.4), (85, 33, 0.4, 3000)])],
    'riser': [(f'riser_{k}', (lambda d=d, h=h, k=k: _riser(d, 300 + k, h))) for k, (d, h) in enumerate([(0.9, 700), (1.2, 900), (1.5, 1200), (1.8, 600), (2.2, 1000)])],
    'succion': [(f'succion_{k}', (lambda d=d, k=k: _succion(400 + k, d))) for k, d in enumerate([0.5, 0.7, 0.9, 1.1, 0.6])],
    'braam': [(f'braam_{k}', (lambda f=f, d=d, k=k: _braam(f, d, 500 + k))) for k, (f, d) in enumerate([(55, 2.2), (49, 2.8), (65, 1.8), (41, 3.2), (58, 2.5)])],
    'obturador': [(f'obturador_{k}', (lambda k=k: _obturador(600 + k, motor=k % 2 == 1))) for k in range(4)],
    'papel': [(f'papel_{k}', (lambda d=d, lo=lo, hi=hi, k=k: _papel(d, lo, hi, 700 + k))) for k, (d, lo, hi) in enumerate([(0.35, 800, 6000), (0.5, 1200, 8000), (0.28, 600, 5000), (0.6, 1000, 7000)])],
    'sello': [(f'sello_{k}', (lambda f=f, k=k: _sello(f, 800 + k))) for k, f in enumerate([140, 120, 165])],
    'tecleo': [(f'tecleo_{k}', (lambda d=d, k=k: _tecleo(d, 900 + k))) for k, d in enumerate([1.0, 1.4, 0.8])],
    'glitch': [(f'glitch_{k}', (lambda d=d, k=k: _glitch(d, 1000 + k))) for k, d in enumerate([0.15, 0.22, 0.3])],
    'clic': [(f'clic_{k}', (lambda h=h, k=k: _clic(h, 1100 + k))) for k, h in enumerate([9000, 6000])],
    'pop': [(f'pop_{k}', (lambda f=f, k=k: _pop(f, 1200 + k))) for k, f in enumerate([880, 660, 1100])],
    'viento': [(f'viento_{k}', (lambda d=d, lo=lo, hi=hi, k=k: _viento(d, lo, hi, 1300 + k))) for k, (d, lo, hi) in enumerate([(2.5, 80, 700), (2.0, 120, 1100), (3.0, 60, 500)])],
    'motor': [(f'motor_{k}', (lambda f=f, d=d, k=k: _motor(f, d, 1400 + k))) for k, (f, d) in enumerate([(42, 2.5), (55, 2.0), (36, 3.0)])],
    'agua': [(f'agua_{k}', (lambda d=d, k=k: _agua(d, 1500 + k))) for k, d in enumerate([2.5, 3.0, 2.0])],
    'sirena': [(f'sirena_{k}', (lambda f1=f1, f2=f2, k=k: _sirena(2.0, f1, f2, k))) for k, (f1, f2) in enumerate([(660, 880), (590, 790)])],
    'bips': [(f'bips_{k}', (lambda d=d, k=k: _bips(d, 1600 + k))) for k, d in enumerate([1.2, 1.8])],
}
# familias de reserva si una se agota
RESERVA = {'whoosh': ['succion'], 'impacto': ['braam'], 'riser': ['succion'], 'braam': ['impacto'], 'succion': ['whoosh'],
           'papel': ['obturador'], 'obturador': ['papel'], 'sello': ['impacto'], 'clic': ['pop'], 'pop': ['clic'],
           'tecleo': ['bips'], 'bips': ['tecleo'], 'glitch': ['bips'], 'agua': ['viento'], 'motor': ['viento'], 'viento': ['agua']}

_CACHE = {}


def sonido(nombre):
    if nombre not in _CACHE:
        gen = dict(x for f in FAMILIAS.values() for x in f)[nombre]
        s = _norm(gen().astype(np.float64)); _CACHE[nombre] = s
        A.guardar(os.path.join(DIR, nombre + '.wav'), np.stack([s, s], 1) * 0.9)
    return _CACHE[nombre]


class Planificador:
    def __init__(self):
        self.usos = {}  # nombre -> [t]

    def elige(self, familia, t):
        for fam in [familia] + RESERVA.get(familia, []):
            libres = [n for n, _ in FAMILIAS[fam] if len(self.usos.get(n, [])) < MAX_USOS and all(abs(t - u) >= MIN_INTERVALO for u in self.usos.get(n, []))]
            if libres:
                n = min(libres, key=lambda z: (len(self.usos.get(z, [])), z))
                self.usos.setdefault(n, []).append(t); return n
        return None


def familia_de(nombre):
    return next(f for f, xs in FAMILIAS.items() if any(n == nombre for n, _ in xs))
