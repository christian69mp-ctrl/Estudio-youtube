"""Banco de efectos de HistoriasProhibidas con VARIEDAD SONORA (regla de Christian, 27/12/2026, GUIA_EDICION_EPICA.md):
≥40 SFX distintos en ≥6 familias; el mismo archivo nunca antes de 90 s ni más de 3 veces por vídeo; foley motivado por la imagen;
auditoría obligatoria. Síntesis propia (sin bancos de terceros), cada variante con parámetros distintos y semilla fija.

Uso:
    import sfx_banco_hp as SB
    banco = SB.Banco(carpeta)                       # genera (o reutiliza) los .wav
    ag = SB.Agenda(banco)                           # reparte respetando la regla
    ag.poner('impacto', t, gan)  /  ag.poner('foley:sello', t)
    fx = ag.mezcla(dur);  ag.auditoria(ruta_md)
"""
import os, json, math
import numpy as np
import audio as A

SR = A.SR


def _ruido(rng, n, lo, hi):
    return A.filtro(rng.normal(0, 1, n), lo, hi, 0.2)


def _env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(d, 1e-4))


def _st(x, pan=0.0):
    return np.stack([x * (1 - max(0, pan)), x * (1 + min(0, pan))], 1)


# ------------------------------------------------------------------ generadores por familia (rng → señal estéreo)
def whoosh(rng):
    dur = rng.uniform(0.3, 1.2); n = int(dur * SR); t = np.arange(n) / SR
    sube = rng.random() < 0.6; f0, f1 = rng.uniform(150, 600), rng.uniform(1800, 6000)
    x = rng.normal(0, 1, n); out = np.zeros(n); B = 2048
    for s in range(0, n, B // 2):
        k = s / n; fc = f0 + (f1 - f0) * (k if sube else 1 - k); seg = x[s:s + B]
        if len(seg) < 64:
            break
        out[s:s + len(seg)] += A.filtro(seg, fc * 0.6, fc * 1.5) * np.hanning(len(seg))
    e = np.sin(np.pi * t / dur) ** rng.uniform(1.2, 3.0)
    p0 = rng.uniform(-0.8, 0.8); pan = np.linspace(p0, -p0, n)
    y = out * e * 0.45
    return np.stack([y * (1 - np.clip(pan, 0, 1)), y * (1 + np.clip(pan, -1, 0))], 1)


def impacto(rng):
    dur = rng.uniform(0.9, 2.2); f0 = rng.uniform(45, 130); f1 = rng.uniform(25, 45)
    y = A.bombo(dur, f0, f1, rng.uniform(0.25, 0.9), 1.0) * rng.uniform(0.5, 0.8)
    n = len(y)
    capa = rng.integers(0, 3)
    if capa == 0:     # cuerpo de ruido grave
        y += _ruido(rng, n, 30, rng.uniform(300, 1500)) * _env(n, 0.002, rng.uniform(0.08, 0.4)) * 0.4
    elif capa == 1:   # anillo metálico apagado
        t = np.arange(n) / SR; f = rng.uniform(180, 420)
        y += sum(np.sin(2 * np.pi * f * m * t) / m for m in (1, 2.76, 5.4)) * np.exp(-t / rng.uniform(0.3, 0.9)) * 0.12
    else:             # chasquido seco
        y += _ruido(rng, n, 800, 7000) * _env(n, 0.0005, 0.02) * 0.6
    return _st(y, rng.uniform(-0.2, 0.2)) * 0.55


def riser(rng):
    dur = rng.uniform(0.8, 2.0); n = int(dur * SR); t = np.arange(n) / SR; k = t / dur
    f = rng.uniform(120, 300) + rng.uniform(500, 1400) * k ** rng.uniform(1.5, 3)
    y = sum(a * np.sin(2 * np.pi * np.cumsum(f * h) / SR) for h, a in ((1, 0.12), (1.5, 0.05), (2, 0.04))) * k ** 2   # riser tonal
    y += _ruido(rng, n, rng.uniform(1500, 3000), rng.uniform(5000, 8000)) * 0.04 * k ** 4                                 # solo un soplo de aire
    return _st(y)


def reverse(rng):
    dur = rng.uniform(0.6, 1.4); n = int(dur * SR)
    base = _ruido(rng, n, rng.uniform(200, 900), rng.uniform(3000, 10000)) * _env(n, 0.001, rng.uniform(0.2, 0.6))
    if rng.random() < 0.5:
        base += A.bombo(dur, rng.uniform(60, 110), 35, 0.4, 1.0)[:n] * 0.4
    return _st(base[::-1] * 0.5)


def braam(rng):
    dur = rng.uniform(1.6, 3.2); n = int(dur * SR); t = np.arange(n) / SR
    f = rng.uniform(38, 70); y = np.zeros(n)
    for d in (0, 0.12, -0.1, 7.02):                       # armónicos suaves (senos), nada de diente de sierra ni onda cuadrada
        for h, a in ((1, 1.0), (2, 0.45), (3, 0.22), (4, 0.1)):
            y += a * np.sin(2 * np.pi * f * h * 2 ** (d / 12) * t + rng.uniform(0, 6.28))
    y = A.filtro(y, 25, rng.uniform(400, 900)) * _env(n, rng.uniform(0.08, 0.3), rng.uniform(0.8, 1.8)) * 0.12
    return A.reverb(_st(y), 2.2, 0.3, 3000)


def papel(rng):
    dur = rng.uniform(0.35, 0.8); n = int(dur * SR); t = np.arange(n) / SR; k = t / dur
    s = A.filtro(rng.normal(0, 1, (n, 2)), rng.uniform(400, 900), rng.uniform(5000, 9000), 0.3)
    e = np.sin(np.pi * k) ** rng.uniform(1, 2.2) * (0.6 + 0.4 * np.sin(2 * np.pi * rng.uniform(4, 11) * k))
    return s * e[:, None] * 0.16


def pluma(rng):
    dur = rng.uniform(0.4, 1.3); n = int(dur * SR); t = np.arange(n) / SR
    s = A.filtro(rng.normal(0, 1, (n, 2)), rng.uniform(1800, 3500), rng.uniform(7000, 11000), 0.2)
    e = (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * rng.uniform(3, 9) * t))) * np.minimum(1, t / 0.05) * np.minimum(1, (dur - t) / 0.1)
    return s * e[:, None] * 0.07


def maquina(rng):
    dur = rng.uniform(0.8, 2.6); y = np.zeros((int((dur + 1.0) * SR), 2)); t = 0.0
    lo, hi = rng.uniform(600, 1300), rng.uniform(3500, 6500); grave = rng.uniform(110, 220)
    while t < dur:
        n = int(0.04 * SR); c = _ruido(rng, n, lo, hi) * _env(n, 0.0005, 0.008) * 0.5 + A.bombo(0.04, grave, grave * 0.6, 0.02, 0.4)[:n] * 0.15
        A.poner(y, t, _st(c, rng.uniform(-0.3, 0.3)) * rng.uniform(0.6, 1.0)); t += rng.uniform(0.055, 0.15)
    if rng.random() < 0.6:   # campanilla de retorno
        A.poner(y, dur + 0.05, _st(A.tono(rng.uniform(1500, 2600), 0.7, (1, .3), 0.4, 0.001)) * 0.05)
    return y


def sello(rng):
    n = int(0.6 * SR)
    y = A.bombo(0.6, rng.uniform(110, 170), rng.uniform(45, 70), rng.uniform(0.05, 0.12), 1.0)[:n] * 0.8
    y += _ruido(rng, n, 150, rng.uniform(2500, 6000)) * _env(n, 0.001, rng.uniform(0.02, 0.06)) * 0.8
    y += _ruido(rng, n, 2000, 8000)[::-1] * _env(n, 0.002, 0.1)[::-1] * 0.05      # despegue de la cera
    return _st(y) * 0.6


def obturador(rng):
    y = np.zeros(int(0.5 * SR))
    for dt in (0.0, rng.uniform(0.06, 0.16)):
        n = int(0.03 * SR); i = int(dt * SR); y[i:i + n] += _ruido(rng, n, 1500, 9000) * _env(n, 0.0003, 0.006) * 0.9
    return _st(y)


def teletipo(rng):
    dur = rng.uniform(1.2, 2.0); y = np.zeros(int(dur * SR)); paso = rng.uniform(0.045, 0.07); t = 0.0
    while t < dur - 0.05:
        n = int(0.02 * SR); i = int(t * SR); y[i:i + n] += _ruido(rng, n, 700, 4000) * _env(n, 0.0003, 0.005) * (0.4 + 0.3 * (int(t / paso) % 3 == 0))
        t += paso
    return _st(y * 0.7)


def reloj(rng):
    y = np.zeros(int(2.2 * SR)); f = rng.uniform(1800, 3200)
    for k in range(4):
        n = int(0.03 * SR); i = int(k * 0.5 * SR); y[i:i + n] += np.sin(2 * np.pi * (f if k % 2 else f * 0.8) * np.arange(n) / SR) * _env(n, 0.0005, 0.006) * 0.4
    return _st(y)


def viento(rng):
    dur = rng.uniform(2.5, 4.0); n = int(dur * SR); t = np.arange(n) / SR
    y = _ruido(rng, n, rng.uniform(150, 300), rng.uniform(900, 1800)) * (0.5 + 0.5 * np.sin(2 * np.pi * rng.uniform(0.2, 0.5) * t)) * np.sin(np.pi * t / dur)
    return _st(y * 0.18)


def sirena(rng):
    dur = rng.uniform(2.5, 3.5); n = int(dur * SR); t = np.arange(n) / SR
    f = rng.uniform(600, 800) + rng.uniform(150, 300) * np.sign(np.sin(2 * np.pi * rng.uniform(0.6, 1.0) * t))
    y = A.filtro(np.sin(2 * np.pi * np.cumsum(f) / SR), 300, 1800) * np.sin(np.pi * t / dur) * 0.03
    return A.reverb(_st(y), 2.5, 0.6, 2500)


def monitor(rng):
    y = np.zeros(int(2.4 * SR)); f = rng.uniform(900, 1100)
    for k in range(3):
        n = int(0.12 * SR); i = int(k * 0.8 * SR); y[i:i + n] += np.sin(2 * np.pi * f * np.arange(n) / SR) * 0.05
    return _st(y)


def puerta(rng):
    n = int(1.8 * SR); t = np.arange(n) / SR
    y = A.bombo(1.8, rng.uniform(70, 100), 40, 0.4, 1.0) * 0.5
    y += sum(np.sin(2 * np.pi * f * t) for f in rng.uniform(300, 900, 4)) * np.exp(-t / 0.5) * 0.04
    return A.reverb(_st(y), 1.8, 0.35, 3000)


def cristal(rng):
    n = int(1.2 * SR); t = np.arange(n) / SR
    y = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in zip(rng.uniform(2500, 6000, 5), rng.uniform(3, 9, 5))) * 0.04
    return _st(y)


def rueda(rng):
    dur = rng.uniform(1.4, 2.2); n = int(dur * SR); t = np.arange(n) / SR
    y = _ruido(rng, n, 80, 1200) * (0.7 + 0.3 * np.sin(2 * np.pi * 14 * t)) * np.exp(-t / (dur * 0.6)) * 0.25
    return _st(y)


FAMILIAS = {  # nombre: (generador, nº de variantes)
    'whoosh': (whoosh, 12), 'impacto': (impacto, 14), 'riser': (riser, 8), 'reverse': (reverse, 6), 'braam': (braam, 6),
    'foley:papel': (papel, 6), 'foley:pluma': (pluma, 5), 'foley:maquina': (maquina, 8), 'foley:sello': (sello, 5),
    'foley:obturador': (obturador, 3), 'foley:teletipo': (teletipo, 2), 'foley:reloj': (reloj, 2), 'foley:viento': (viento, 2),
    'foley:sirena': (sirena, 2), 'foley:monitor': (monitor, 1), 'foley:puerta': (puerta, 2), 'foley:cristal': (cristal, 1),
    'foley:rueda': (rueda, 1),
}


COMPARTIDO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'SFX_BANCO')
# prefijo del banco compartido ESTUDIO/SFX_BANCO (225 SFX) → familia de HP
MAPA_COMPARTIDO = [('riser/riser_ruido', None),   # suenan a estática (aviso del banco, 27/12): no se usan
                   ('whoosh/whoosh_succion_reverse', 'reverse'), ('whoosh/', 'whoosh'), ('riser/', 'riser'), ('impacto/', 'impacto'),
                   ('braam_drone/braam_', 'braam'), ('foley/foley_papel', 'foley:papel'), ('foley/foley_sello', 'foley:sello'),
                   ('foley/foley_maquina', 'foley:maquina'), ('foley/foley_obturador', 'foley:obturador'), ('foley/foley_reloj', 'foley:reloj'),
                   ('foley/foley_puerta', 'foley:puerta'), ('foley/foley_cristal', 'foley:cristal'), ('foley/foley_cerrojo', 'foley:puerta'),
                   ('foley/foley_latido', 'foley:latido'), ('foley/foley_pasos', 'foley:pasos'), ('digital/digital_teletipo', 'foley:teletipo')]
# parejas casi iguales del banco compartido: nunca seguidas dentro de su familia (Operaciones, 27/12)
PAREJAS = [('foley_latido_01', 'foley_latido_02'), ('foley_latido_04', 'foley_latido_05'), ('whoosh_grave_02', 'whoosh_grave_03'),
           ('whoosh_aire_05', 'whoosh_aire_06'), ('impacto_cine_01', 'impacto_cine_05')]


class Banco:
    def __init__(self, carpeta, semilla=2712, compartido=True):
        self.d = carpeta; os.makedirs(carpeta, exist_ok=True); self.sfx = {}; self.rutas = {}
        for k, (fam, (gen, n)) in enumerate(sorted(FAMILIAS.items())):
            for v in range(n):
                nombre = f"hp_{fam.replace(':', '_')}_{v + 1:02d}"; ruta = os.path.join(carpeta, nombre + '.wav')   # prefijo hp_: sin choque con el banco compartido
                if not os.path.exists(ruta):
                    rng = np.random.default_rng(semilla + 1000 * k + v); x = gen(rng)
                    x = x / max(1e-6, np.abs(x).max()) * 0.7          # mismo pico para todos; la ganancia la pone la agenda
                    A.guardar(ruta, x)
                self.sfx.setdefault(fam, []).append(nombre); self.rutas[nombre] = ruta
        if compartido and os.path.isdir(COMPARTIDO):
            for sub in sorted(os.listdir(COMPARTIDO)):
                dsub = os.path.join(COMPARTIDO, sub)
                if not os.path.isdir(dsub):
                    continue
                for f in sorted(os.listdir(dsub)):
                    if not f.endswith('.flac'):
                        continue
                    clave = f'{sub}/{f}'; fam = next((fa for pre, fa in MAPA_COMPARTIDO if clave.startswith(pre)), None)
                    if fam:
                        n = 'SB:' + f[:-5]; self.sfx.setdefault(fam, []).append(n); self.rutas[n] = os.path.join(dsub, f)

    def leer(self, nombre):
        x = A.leer(self.rutas[nombre])
        return x / max(1e-6, np.abs(x).max()) * 0.7          # mismo pico que el banco propio


class Agenda:
    HUECO, MAX = 90.0, 3

    def __init__(self, banco):
        self.b = banco; self.usos = {}; self.saltados = []

    def poner(self, fam, t, gan=1.0, motivo=''):
        """Elige la variante menos usada de la familia que cumpla la regla (≥90 s desde su último uso, ≤3 usos). Si no hay, se queda en seco."""
        ult = getattr(self, '_ult', {}).get(fam)
        pareja = {b for a, b in PAREJAS if ult and ult.endswith(a)} | {a for a, b in PAREJAS if ult and ult.endswith(b)}
        cand = [n for n in self.b.sfx[fam] if len(self.usos.get(n, [])) < self.MAX and all(abs(t - u[0]) >= self.HUECO for u in self.usos.get(n, []))
                and not any(n.endswith(p) for p in pareja)]
        if not cand:
            self.saltados.append((round(t, 2), fam, motivo)); return None
        n = min(cand, key=lambda x: (len(self.usos.get(x, [])), __import__("zlib").crc32(f"{x}{round(t)}".encode()) % 997))   # rota entre propios y compartidos (determinista)
        self.usos.setdefault(n, []).append((t, gan, motivo)); self.__dict__.setdefault('_ult', {})[fam] = n; return n

    def eventos_csv(self, ruta):
        """Hoja de eventos para ESTUDIO/scripts/auditoria_sfx.py (t_segundos, archivo, familia)."""
        filas = sorted((u[0], n) for n, us in self.usos.items() for u in us)
        with open(ruta, 'w') as f:
            f.write('t_segundos,archivo,familia\n')
            for t, n in filas:
                arch = os.path.relpath(self.b.rutas[n], COMPARTIDO) if n.startswith('SB:') else n + '.wav'
                fam = next((k for k, v in self.b.sfx.items() if n in v), '').split(':')[0]
                f.write(f'{t:.2f},{arch},{fam}\n')

    def mezcla(self, dur):
        fx = np.zeros((int(dur * SR) + SR, 2)); cache = {}
        for n, us in self.usos.items():
            x = cache.setdefault(n, self.b.leer(n))
            for t, g, _ in us:
                A.poner(fx, max(0.0, t), x * g)
        return fx[:int(dur * SR)]

    def auditoria(self, ruta, cortes=None):
        filas = []; incumple = 0
        for n in sorted(self.usos):
            ts = sorted(u[0] for u in self.usos[n]); mi = min((b - a for a, b in zip(ts, ts[1:])), default=None)
            mal = len(ts) > self.MAX or (mi is not None and mi < self.HUECO); incumple += mal
            filas.append(f"| {n} | {len(ts)} | {'—' if mi is None else f'{mi:.0f} s'} | {', '.join(f'{int(t // 60)}:{t % 60:04.1f}' for t in ts)} | {'✘' if mal else '✔'} |")
        fams = {n.rsplit('_', 1)[0] for n in self.usos}
        L = ['# Auditoría de SFX (regla de variedad sonora)', '',
             f'- SFX distintos usados: **{len(self.usos)}** (mínimo 40) · familias: **{len({f.split("_")[0] for f in fams})}** (mínimo 6: whoosh, impacto, riser, reverse, braam, foley)',
             f'- Incumplimientos de la regla 2 (≥90 s entre usos, ≤3 usos): **{incumple}**',
             f'- Eventos que se quedaron en seco por falta de variante libre: {len(self.saltados)}']
        if cortes:
            L.append(f'- Cortes de plano: {cortes[0]}; con SFX propio: {cortes[1]} ({100 * cortes[1] / max(1, cortes[0]):.0f} %) → en seco: {100 - 100 * cortes[1] / max(1, cortes[0]):.0f} % (mínimo 50 %)')
        L += ['', '| archivo | usos | intervalo mínimo | marcas de tiempo | regla |', '|---|---|---|---|---|'] + filas
        open(ruta, 'w').write('\n'.join(L) + '\n')
        return incumple
