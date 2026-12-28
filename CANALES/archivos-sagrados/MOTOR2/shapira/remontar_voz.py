"""Rehace el audio de un capítulo juntando frases ya grabadas (sin gastar voz). Cada frase se corta desde su inicio hasta el
inicio de la frase siguiente del audio original (conserva su pausa natural); la última de cada tramo, hasta su fin + 0,55 s.
uso: python3 remontar_voz.py  (aplica REORDEN; guarda los originales como *_orig.wav)"""
import json, os, wave, numpy as np, voz as VZ
CL = '/tmp/claude-0/s/239389360154/scratchpad/shap/clips'; SR = 48000
REORDEN = {   # D-076/Operaciones 28/12: Shapira primero; la estela, recortada, como explicación de por qué lo moabita valía oro
    'CAP1': [('CAP1', 1), ('CAP1', 2), ('CAP1', 3), ('CAP1', 4), ('ANTE', 2), ('ANTE', 3), ('ANTE', 5), ('ANTE', 6), ('ANTE', 8), ('ANTE', 9),
             ('CAP1', 5), ('CAP1', 6), ('CAP1', 7), ('CAP1', 8), ('CAP1', 9), ('CAP1', 10), ('CAP1', 11), ('CAP1', 12)],
}
def leer(p):
    w = wave.open(p); x = np.frombuffer(w.readframes(w.getnframes()), np.int16); return x
def escribir(p, x):
    with wave.open(p, 'w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.astype(np.int16).tobytes())
def main():
    T = json.load(open(f'{CL}/voz_tiempos_orig.json' if os.path.exists(f'{CL}/voz_tiempos_orig.json') else f'{CL}/voz_tiempos.json'))
    if not os.path.exists(f'{CL}/voz_tiempos_orig.json'): json.dump(T, open(f'{CL}/voz_tiempos_orig.json', 'w'))
    for dst, spec in REORDEN.items():
        partes = []
        for k, (c, i) in enumerate(spec):
            src = f'{VZ.VOZ_DIR}/{c}_orig.wav' if os.path.exists(f'{VZ.VOZ_DIR}/{c}_orig.wav') else f'{VZ.VOZ_DIR}/{c}.wav'
            x = leer(src); fr = T[c]['frases']; j = [n for n, f in enumerate(fr) if f[0] == i][0]; a = fr[j][1]
            sig_mismo = k + 1 < len(spec) and spec[k + 1] == (c, fr[j + 1][0] if j + 1 < len(fr) else None)
            b = fr[j + 1][1] if (sig_mismo and j + 1 < len(fr)) else min(T[c]['D'], fr[j][2] + 0.55)
            seg = x[int(a * SR):int(b * SR)].astype(np.float32); f = int(0.008 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
            partes.append(seg)
        for c in {c for c, _ in spec}:
            if not os.path.exists(f'{VZ.VOZ_DIR}/{c}_orig.wav'): os.rename(f'{VZ.VOZ_DIR}/{c}.wav', f'{VZ.VOZ_DIR}/{c}_orig.wav')
        escribir(f'{VZ.VOZ_DIR}/{dst}.wav', np.concatenate(partes)); print(dst, round(sum(len(p) for p in partes) / SR, 1), 's')
    T2 = json.load(open(f'{CL}/voz_tiempos.json'))
    for dst in REORDEN: T2.pop(dst, None)
    T2.pop('ANTE', None); json.dump(T2, open(f'{CL}/voz_tiempos.json', 'w'))
if __name__ == '__main__': main()
