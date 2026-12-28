"""Música propia en tono alegre para «aviones y mapas» (D-ESTUDIO-074: canal «más alegre y más contento»).

Síntesis propia, sin coste ni licencias. Frente al motor `musica()` del piloto, que va en menor (Lam-Fa-Sol-Mim):
  - tonalidad mayor y progresiones luminosas (I-V-vi-IV, I-IV-V-IV, vi-IV-I-V...);
  - piano/pluck en staccato con rebote (swing ligero), bajo saltarín en la tónica y la quinta;
  - percusión suave: shaker en corcheas, palmada en 2 y 4, bombo blando en 1 y 3;
  - glockenspiel ocasional que adorna la melodía;
  - modo «suave» (sin percusión) para la explicación y el cierre.
Uso: python3 musica_alegre.py SALIDA.wav [segundos]   → maqueta con los temas de los capítulos seguidos.
"""
import sys
import numpy as np

SR = 44100
PROGS = [  # grados en semitonos sobre la tónica: (raíz, tipo) · tipo 'M' mayor, 'm' menor
    [(0, 'M'), (7, 'M'), (9, 'm'), (5, 'M')],    # I-V-vi-IV
    [(0, 'M'), (5, 'M'), (7, 'M'), (5, 'M')],    # I-IV-V-IV
    [(9, 'm'), (5, 'M'), (0, 'M'), (7, 'M')],    # vi-IV-I-V
    [(0, 'M'), (9, 'm'), (5, 'M'), (7, 'M')],    # I-vi-IV-V
]
MAYOR = [0, 2, 4, 5, 7, 9, 11]


def _nota(m, dur, amp, timbre):
    f = 440 * 2 ** ((m - 69) / 12); L = int(dur * SR); x = np.arange(L) / SR
    if timbre == 'piano':
        env = np.minimum(1, x / 0.005) * np.exp(-x * 5.5)
        w = np.sin(2 * np.pi * f * x) + 0.45 * np.sin(4 * np.pi * f * x) + 0.18 * np.sin(6 * np.pi * f * x) + 0.08 * np.sin(8 * np.pi * f * x)
    elif timbre == 'glock':
        env = np.minimum(1, x / 0.002) * np.exp(-x * 3.2)
        w = np.sin(2 * np.pi * f * x) + 0.25 * np.sin(2 * np.pi * f * 2.76 * x) + 0.1 * np.sin(2 * np.pi * f * 5.4 * x)
    elif timbre == 'bajo':
        env = np.minimum(1, x / 0.01) * np.exp(-x * 4.0)
        w = np.sin(2 * np.pi * f * x) + 0.3 * np.sin(4 * np.pi * f * x)
    else:  # pad
        env = np.minimum(1, x / 0.4) * np.minimum(1, (dur - x) / 0.4)
        w = np.sin(2 * np.pi * f * x) + 0.2 * np.sin(2 * np.pi * f * 1.003 * x)
    return amp * env * w


def _ruido(rng, dur, amp, decay, hp=True):
    L = int(dur * SR); n = rng.standard_normal(L)
    if hp: n = np.diff(n, prepend=0)                      # paso alto sencillo: más brillo (shaker, palmada)
    return amp * n * np.exp(-np.arange(L) / SR * decay)


def _pega(out, s, t):
    i0 = int(t * SR); L = min(len(s), len(out) - i0)
    if L > 0 and i0 >= 0: out[i0:i0 + L] += s[:L]


def musica_alegre(dur, semilla, bpm, tono=60, suave=False):
    """dur s · semilla (variación) · bpm · tono MIDI de la tónica (60 = Do) · suave: sin percusión ni bajo saltarín."""
    rng = np.random.default_rng(semilla); out = np.zeros(int(dur * SR) + SR); beat = 60 / bpm
    prog = PROGS[semilla % len(PROGS)]; sw = beat * 0.08     # swing ligero en las corcheas a contratiempo
    compas, tt = 0, 0.0
    mel = 4                                                 # grado actual de la melodía (índice en MAYOR, puede pasar de 6)
    while tt < dur:
        raiz, tipo = prog[compas % 4]; r = tono + raiz
        acorde = [r, r + (4 if tipo == 'M' else 3), r + 7]
        _pega(out, sum(_nota(m, beat * 4, 0.05, 'pad') for m in acorde), tt)       # colchón
        for b in range(4):                                                         # piano: acorde en staccato a contratiempo
            for k, off in enumerate((0, beat / 2 + sw)):
                if suave and k == 0: continue
                for m in acorde:
                    _pega(out, _nota(m + 12, 0.22, 0.05 if k else 0.035, 'piano'), tt + b * beat + off)
        if not suave:                                                              # bajo saltarín: tónica-quinta
            for b, iv in enumerate((0, 7, 12, 7)):
                _pega(out, _nota(r - 24 + iv, beat * 0.9, 0.16, 'bajo'), tt + b * beat)
            for b in range(4):                                                     # percusión
                if b in (0, 2): _pega(out, _nota(36, 0.25, 0.25, 'bajo') * np.exp(-np.arange(int(0.25 * SR)) / SR * 18), tt + b * beat)
                if b in (1, 3): _pega(out, _ruido(rng, 0.12, 0.10, 38), tt + b * beat)
                for off in (0, beat / 2 + sw): _pega(out, _ruido(rng, 0.05, 0.025, 90), tt + b * beat + off)
        # melodía: paso a paso por la escala mayor, con saltos cortos y notas del acorde al empezar el compás
        frase = rng.integers(0, 3)
        for b in range(8 if not suave else 4):
            if rng.random() < (0.35 if suave else 0.25): continue
            mel = int(np.clip(mel + rng.choice([-2, -1, -1, 1, 1, 2]), 0, 11))
            m = tono + 12 + 12 * (mel // 7) + MAYOR[mel % 7]
            t = tt + b * (beat if suave else beat / 2) + (sw if (b % 2 and not suave) else 0)
            _pega(out, _nota(m, 0.35, 0.07, 'glock' if (frase == 0 and not suave) else 'piano'), t)
        compas += 1; tt += 4 * beat
    out = out[:int(dur * SR)]
    fade = np.minimum(1, np.minimum(np.arange(len(out)) / (0.5 * SR), (len(out) - np.arange(len(out))) / (1.0 * SR)))
    out *= fade
    return out / max(1e-6, np.abs(out).max())


# Temas por capítulo (sustituyen a la tabla de la fase 4 si Operaciones lo aprueba): (bpm, tónica MIDI, suave)
TEMAS = {
    'gancho': (104, 62, False),       # Re mayor, con chispa
    'cap1': (112, 60, False),         # viaje: alegre y en marcha
    'cap2': (100, 65, False),         # experimento en casa, juguetón
    'cap3': (108, 62, False),         # revelación divertida
    'cap4': (116, 67, False),
    'cap5': (120, 60, False),         # lista de rutas, la más rápida
    'cap6': (92, 65, True),           # explicación: mayor, sin percusión, para no tapar la voz
    'cap7': (88, 62, True),
    'cierre': (104, 60, False),
}

if __name__ == '__main__':
    import subprocess
    sal = sys.argv[1]; seg = float(sys.argv[2]) if len(sys.argv) > 2 else 10
    trozos = [musica_alegre(seg, i, *TEMAS[k]) for i, k in enumerate(['gancho', 'cap1', 'cap2', 'cap6', 'cap5'])]
    x = np.concatenate(trozos) * 0.6
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', sal], input=pcm.tobytes(), check=True)
    print('ok', sal, round(len(x) / SR, 1), 's')
