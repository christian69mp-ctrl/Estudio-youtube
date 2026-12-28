"""Texto de locución por capítulo (números en letra) y reparto de tiempos de la voz por frase."""
import json, re, plan2
N = [('1856', 'mil ochocientos cincuenta y seis'), ('1868', 'mil ochocientos sesenta y ocho'), ('1830', 'mil ochocientos treinta'), ('1873', 'mil ochocientos setenta y tres'), ('1878', 'mil ochocientos setenta y ocho'),
     ('1865', 'mil ochocientos sesenta y cinco'), ('1883', 'mil ochocientos ochenta y tres'), ('1884', 'mil ochocientos ochenta y cuatro'),
     ('1885', 'mil ochocientos ochenta y cinco'), ('1887', 'mil ochocientos ochenta y siete'), ('1889', 'mil ochocientos ochenta y nueve'),
     ('1947', 'mil novecientos cuarenta y siete'), ('1965', 'mil novecientos sesenta y cinco'), ('1997', 'mil novecientos noventa y siete'),
     ('2017', 'dos mil diecisiete'), ('2021', 'dos mil veintiuno'), ('2022', 'dos mil veintidós')]
def norm(s):
    for a, b in N: s = s.replace(a, b)
    return s
def frases(cap, grupo=None):
    out = []
    for i, f in enumerate(plan2.PLAN2[cap]):
        if not f['sub'] or f.get('voz') != grupo: continue
        if grupo and not plan2.activa(f): continue
        t = norm(f['sub']); pre = '[pause] ' if 'silence' in f['sfx'] and out else ''
        out.append((i, pre + t))
    return out
def texto(cap): return ' '.join(t for _, t in frases(cap)).replace('… …', '… ')
def palabras(t): return [w for w in t.split() if not w.startswith('[')]
def tiempos(cap, words):
    """words: lista de dict(text,start,end) de ElevenLabs. Devuelve {indice_frase: (ini, fin)}."""
    ws = [w for w in words if w.get('type', 'word') == 'word' and not w['text'].startswith('[')]
    r, k = {}, 0
    for i, t in frases(cap):
        n = len(palabras(t)); seg = ws[k:k + n]; k += n
        r[i] = (seg[0]['start'], seg[-1]['end'])
    assert k == len(ws), (cap, k, len(ws))
    return r
if __name__ == '__main__':
    for c in plan2.PLAN2: print(c, len(texto(c)), re.findall(r'\d+', texto(c)))


VOZ_DIR = '/tmp/claude-0/s/239389360154/scratchpad/shap/voz'
def silencios(wav):
    import subprocess
    r = subprocess.run(['ffmpeg', '-i', wav, '-af', 'silencedetect=noise=-38dB:d=0.1', '-f', 'null', '-'], capture_output=True, text=True).stderr
    ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]; fin = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    return list(zip(ini, fin))
def duracion(wav):
    import wave
    with wave.open(wav) as w: return w.getnframes() / w.getframerate()
def alinear(cap, wav=None, grupo=None):
    """Inicio (s) de cada frase dentro del audio del capítulo. Programación dinámica sobre los silencios reales: cada frase debe
    tener una velocidad de habla plausible (sílabas/s) y los cortes prefieren silencios largos (fin de oración)."""
    import math
    wav = wav or f'{VOZ_DIR}/{grupo or cap}.wav'; F = frases(cap, grupo); D = duracion(wav); S = [s for s in silencios(wav) if 0.05 < s[0] < D - 0.05]
    sil = [len(re.findall(r'[aeiouáéíóúü]+', t.replace('[pause]', '').lower())) for _, t in F]
    habla = D - sum(b - a for a, b in S); r0 = sum(sil) / habla
    n, m = len(F), len(S)
    # puntos de corte posibles: índice de silencio j (0..m-1); frase k va de fin(S[j_{k-1}]) a ini(S[j_k])
    def coste(k, j0, j1):   # frase k entre el silencio j0 (o inicio, -1) y j1 (o final, m)
        t0 = 0.0 if j0 < 0 else S[j0][1]; t1 = D if j1 >= m else S[j1][0]
        dentro = sum(min(b, t1) - max(a, t0) for a, b in S if a < t1 and b > t0)
        h = max(0.15, t1 - t0 - dentro); c = 6.0 * abs(math.log(sil[k] / h / r0))
        if j1 < m: c -= (6.0 if F[k + 1][1].startswith('[pause]') else 2.5) * min(S[j1][1] - S[j1][0], 0.9)
        return c
    INF = 1e18; C = {(-1, -1): 0.0}; P = {}
    prev = {-1: 0.0}
    for k in range(n - 1):
        cur = {}
        for j1 in range(k, m):
            best = INF; arg = None
            for j0, c0 in prev.items():
                if j0 >= j1: continue
                v = c0 + coste(k, j0, j1)
                if v < best: best, arg = v, j0
            if arg is not None: cur[j1] = best; P[(k, j1)] = arg
        prev = cur
    best = INF; last = None
    for j0, c0 in prev.items():
        v = c0 + coste(n - 1, j0, m)
        if v < best: best, last = v, j0
    sel = [last]
    for k in range(n - 2, 0, -1): sel.append(P[(k, sel[-1])])
    sel = [S[j] for j in sel[::-1]]
    inicios = [0.0] + [b - 0.06 for a, b in sel]
    fines = [a + 0.05 for a, b in sel] + [D]
    return [(F[k][0], inicios[k], fines[k]) for k in range(len(F))], D


if __name__ == '__main__' and False: pass
