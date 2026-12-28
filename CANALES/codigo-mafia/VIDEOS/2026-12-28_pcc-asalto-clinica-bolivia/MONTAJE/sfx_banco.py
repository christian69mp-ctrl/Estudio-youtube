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


def _vibracion(dur, seed):
    _rg(seed); n = int(dur * SR); t = np.arange(n) / SR
    pulso = ((t % 0.5) < 0.32).astype(float)
    return np.sin(2 * np.pi * (150 + 10 * (seed % 3)) * t) * pulso * (0.6 + 0.4 * np.sin(2 * np.pi * 37 * t)) * 0.5


def _puerta_metal(f0, seed):
    _rg(seed); n = int(1.6 * SR); t = np.arange(n) / SR
    clang = sum(np.sin(2 * np.pi * f0 * k * 1.37 * t) * np.exp(-t * (3 + k)) / k for k in range(1, 6))
    return A.suma(A.bombo(0.6, 90, 40, 0.15), clang * 0.5, A.ruido(0.08, 300, 6000, 0.02) * 0.6)


def _chispa(seed):
    _rg(seed); y = A.ruido(0.06, 2000, 10000, 0.01)
    fl = A.filtro(A.RNG.normal(0, 1, int(0.9 * SR)), 200, 2000) * np.exp(-np.arange(int(0.9 * SR)) / SR * 2.5) * 0.3
    return A.suma(y, np.concatenate([np.zeros(int(0.04 * SR)), fl]))


def _billetes(dur, seed):
    _rg(seed); n = int(dur * SR); y = np.zeros(n); t = 0.02
    while t < dur - 0.08:
        c = A.ruido(0.05, 1500, 9000, 0.015) * A.RNG.uniform(0.5, 1); i = int(t * SR); y[i:i + len(c)] += c[:n - i]; t += A.RNG.uniform(0.09, 0.16)
    return y * 0.7


def _pasos(dur, seed):
    _rg(seed); n = int(dur * SR); y = np.zeros(n); t = 0.05
    while t < dur - 0.2:
        c = A.suma(A.bombo(0.12, 120, 60, 0.03) * 0.6, A.ruido(0.05, 300, 3000, 0.02) * 0.4); i = int(t * SR); y[i:i + len(c)] += c[:n - i]; t += 0.55
    return y


def _arena(dur, seed):
    _rg(seed); n = int(dur * SR); t = np.arange(n) / SR
    return A.filtro(A.RNG.normal(0, 1, n), 2500, 9000) * 0.12 * np.minimum(1, t / 0.3) * np.minimum(1, (dur - t) / 0.3)


def _chincheta(seed):
    _rg(seed); return A.suma(A.ruido(0.012, 2500, 9000, 0.003) * 1.0, A.bombo(0.08, 400, 200, 0.02) * 0.3)


FAMILIAS.update({
    'vibracion': [(f'vibracion_{k}', (lambda d=d, k=k: _vibracion(d, 1700 + k))) for k, d in enumerate([1.0, 1.5])],
    'puerta_metal': [(f'puerta_metal_{k}', (lambda f=f, k=k: _puerta_metal(f, 1800 + k))) for k, f in enumerate([180, 140, 220])],
    'chispa': [(f'chispa_{k}', (lambda k=k: _chispa(1900 + k))) for k in range(2)],
    'billetes': [(f'billetes_{k}', (lambda d=d, k=k: _billetes(d, 2000 + k))) for k, d in enumerate([1.2, 1.6, 1.0])],
    'pasos': [(f'pasos_{k}', (lambda d=d, k=k: _pasos(d, 2100 + k))) for k, d in enumerate([2.5, 3.0])],
    'arena': [('arena_0', (lambda: _arena(2.0, 2200)))],
    'chincheta': [(f'chincheta_{k}', (lambda k=k: _chincheta(2300 + k))) for k in range(3)],
})
RESERVA.update({'vibracion': ['bips'], 'puerta_metal': ['impacto'], 'chispa': ['clic'], 'billetes': ['papel'], 'pasos': ['viento'], 'arena': ['viento'], 'chincheta': ['clic']})


def _cremallera(dur, seed):
    _rg(seed); n = int(dur * SR); y = np.zeros(n); t = 0.0; k = 0
    while t < dur - 0.01:
        c = A.ruido(0.006, 2500, 9000, 0.002) * (0.6 + 0.4 * (k % 2)); i = int(t * SR); y[i:i + len(c)] += c[:n - i]; t += 0.012 + 0.006 * np.sin(k / 6) ** 2; k += 1
    return y * 0.8


def _tapa(seed):
    _rg(seed); return A.suma(A.bombo(0.25, 160, 80, 0.05) * 0.7, A.ruido(0.05, 400, 3000, 0.02) * 0.5)


def _candado(seed):
    _rg(seed); y = np.zeros(int(0.4 * SR))
    for p, g in ((0.0, 0.7), (0.09, 1.0)):
        c = A.suma(A.ruido(0.02, 1500, 8000, 0.006), A.tono(2400 + 300 * (seed % 2), 0.08, (1, .5), tau=0.02) * 0.4) * g; i = int(p * SR); y[i:i + len(c)] += c
    return y


FAMILIAS['motor'] += [(f'motor_{k}', (lambda f=f, d=d, k=k: _motor(f, d, 1450 + k))) for k, (f, d) in enumerate([(48, 2.2), (30, 3.2)], start=3)]
FAMILIAS['bips'] += [(f'bips_{k}', (lambda d=d, k=k: _bips(d, 1650 + k))) for k, d in enumerate([0.9, 1.5], start=2)]
FAMILIAS['pop'] += [(f'pop_{k}', (lambda f=f, k=k: _pop(f, 1250 + k))) for k, f in enumerate([990, 740], start=3)]
FAMILIAS['papel'] += [(f'papel_{k}', (lambda d=d, lo=lo, hi=hi, k=k: _papel(d, lo, hi, 750 + k))) for k, (d, lo, hi) in enumerate([(0.42, 900, 6500), (0.3, 700, 5500)], start=4)]
FAMILIAS['agua'] += [('agua_3', (lambda: _agua(2.8, 1555)))]
FAMILIAS.update({
    'cremallera': [(f'cremallera_{k}', (lambda d=d, k=k: _cremallera(d, 2400 + k))) for k, d in enumerate([0.6, 0.8])],
    'tapa': [(f'tapa_{k}', (lambda k=k: _tapa(2500 + k))) for k in range(2)],
    'candado': [(f'candado_{k}', (lambda k=k: _candado(2600 + k))) for k in range(2)],
})
# el foley nunca cae en otra familia: si se agota, el plano va en seco
for f in ['papel', 'obturador', 'sello', 'clic', 'pop', 'tecleo', 'bips', 'agua', 'motor', 'viento', 'vibracion', 'puerta_metal', 'chispa', 'billetes', 'pasos', 'arena', 'chincheta', 'cremallera', 'tapa', 'candado']:
    RESERVA.pop(f, None)

FAMILIAS['chincheta'] += [(f'chincheta_{k}', (lambda k=k: _chincheta(2350 + k))) for k in range(3, 9)]
FAMILIAS['clic'] += [(f'clic_{k}', (lambda h=h, k=k: _clic(h, 1150 + k))) for k, h in enumerate([7500, 8500, 5000, 9500, 6500], start=2)]
FAMILIAS['glitch'] += [(f'glitch_{k}', (lambda d=d, k=k: _glitch(d, 1050 + k))) for k, d in enumerate([0.18, 0.26, 0.12], start=3)]
RESERVA.pop('glitch', None)


# ------------------------------------------------------------------ banco compartido del estudio (ESTUDIO/SFX_BANCO, 225 FLAC propios)
BANCO = os.path.abspath(os.path.join(AQUI, '../../../../../ESTUDIO/SFX_BANCO'))


def _banco(rel, max_s=3.5):
    import subprocess
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(BANCO, rel), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
    x = np.frombuffer(r.stdout, np.float32).astype(np.float64)
    if len(x) > max_s * SR:
        x = x[:int(max_s * SR)].copy(); f = int(0.6 * SR); x[-f:] *= np.linspace(1, 0, f)
    return x


def _del_banco(desc):
    out = []
    if os.path.isdir(BANCO):
        import csv
        for row in csv.DictReader(open(os.path.join(BANCO, 'MANIFIESTO.csv'))):
            if os.path.basename(row['archivo']).rsplit('_', 1)[0] == desc:
                rel = row['archivo']; out.append(('BANCO/' + rel, (lambda rel=rel: _banco(rel))))
    return out


MAPA_BANCO = {
    'whoosh': ['whoosh_aire', 'whoosh_rapido', 'whoosh_doppler', 'whoosh_grave'], 'succion': ['whoosh_succion_reverse', 'whoosh_aspiracion'],
    'impacto': ['impacto_cine', 'impacto_seco', 'impacto_tambor', 'impacto_distorsion'], 'braam': ['braam_cine'], 'riser': ['riser_tonal', 'riser_shepard', 'riser_tension'],
    'papel': ['foley_papel_hoja', 'foley_papel_arrugar'], 'sello': ['foley_sello'], 'obturador': ['foley_obturador'], 'bips': ['digital_bip', 'digital_escaneo'],
    'glitch': ['digital_glitch'], 'puerta_metal': ['foley_puerta_golpe'], 'candado': ['foley_cerrojo'], 'pasos': ['foley_pasos'], 'viento': ['ambiente_viento'],
    'motor': ['ambiente_sala_maquinas'], 'tecleo': ['digital_teletipo'],
}
for fam, descs in MAPA_BANCO.items():
    for dsc in descs:
        FAMILIAS.setdefault(fam, []).extend(_del_banco(dsc))
# parejas parecidas del banco: no seguidas (se bloquean juntas durante 90 s)
GEMELOS = [('whoosh_grave_02', 'whoosh_grave_03'), ('whoosh_aire_05', 'whoosh_aire_06'), ('impacto_cine_01', 'impacto_cine_05'), ('foley_latido_01', 'foley_latido_02'), ('foley_latido_04', 'foley_latido_05')]


def _gemelo(n):
    b = os.path.basename(n).rsplit('.', 1)[0]
    for a, c in GEMELOS:
        if b == a: return c
        if b == c: return a
    return None

_CACHE = {}


def sonido(nombre):
    if nombre not in _CACHE:
        gen = dict(x for f in FAMILIAS.values() for x in f)[nombre]
        s = _norm(gen().astype(np.float64)); _CACHE[nombre] = s
        if not nombre.startswith('BANCO/'):
            A.guardar(os.path.join(DIR, nombre + '.wav'), np.stack([s, s], 1) * 0.9)
    return _CACHE[nombre]


class Planificador:
    def __init__(self):
        self.usos = {}  # nombre -> [t]

    def elige(self, familia, t):
        for fam in [familia] + RESERVA.get(familia, []):
            libres = [n for n, _ in FAMILIAS[fam] if len(self.usos.get(n, [])) < MAX_USOS and all(abs(t - u) >= MIN_INTERVALO for u in self.usos.get(n, []))
                      and all(abs(t - u) >= MIN_INTERVALO for g in [_gemelo(n)] if g for k, v in self.usos.items() if os.path.basename(k).startswith(g) for u in v)]
            if libres:
                # preferir el banco compartido y alternar descriptores (aire → rápido → doppler…)
                ult = getattr(self, '_ult', {}).get(fam)
                n = min(libres, key=lambda z: (len(self.usos.get(z, [])), os.path.basename(z).rsplit('_', 1)[0] == ult, not z.startswith('BANCO/'), z))
                self._ult = getattr(self, '_ult', {}); self._ult[fam] = os.path.basename(n).rsplit('_', 1)[0]
                self.usos.setdefault(n, []).append(t); return n
        return None


def familia_de(nombre):
    return next(f for f, xs in FAMILIAS.items() if any(n == nombre for n, _ in xs))
