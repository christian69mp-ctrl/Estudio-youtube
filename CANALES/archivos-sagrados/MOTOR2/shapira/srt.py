"""Subtítulos .srt a partir de la locución final: mismo reparto de tiempos que montar.py (expandir + redondeo a fotogramas).
Bloques de 2 líneas como máximo, 42 caracteres por línea como máximo, repartidos por caracteres dentro de cada frase."""
import os, sys, re, textwrap
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R, plan2 as P2
from montar import CAPS
MAXC, MAXL = 42, 2

def ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'

def equilibrar(txt):
    """una línea si cabe; si no, dos líneas lo más parecidas posible (≤42 cada una)"""
    if len(txt) <= MAXC: return txt
    pal = txt.split(); mejor = None
    for k in range(1, len(pal)):
        l1, l2 = ' '.join(pal[:k]), ' '.join(pal[k:])
        if len(l1) <= MAXC and len(l2) <= MAXC:
            coste = abs(len(l1) - len(l2)) - (6 if l1[-1] in ',;:.…' else 0)
            if mejor is None or coste < mejor[0]: mejor = (coste, l1 + '\n' + l2)
    return mejor[1] if mejor else '\n'.join(textwrap.wrap(txt, MAXC))

def bloques(txt):
    """bloques de ≤2 líneas de ≤42 caracteres, de tamaño parecido (sin palabras huérfanas); cortes en puntuación si es posible"""
    import math
    if len(txt) <= 2 * MAXC - 4 and equilibrar(txt).count('\n') <= 1: return [equilibrar(txt)]
    pal = txt.split(); n = max(2, math.ceil(len(txt) / (2 * MAXC - 8)))
    while True:
        objetivo = len(txt) / n; out = []; cur = []
        for k, w in enumerate(pal):
            cur.append(w); largo = len(' '.join(cur))
            resto = len(pal) - k - 1
            if len(out) < n - 1 and resto and (largo >= objetivo * 0.85 and w[-1] in ',;:.…?' or largo >= objetivo):
                out.append(' '.join(cur)); cur = []
        if cur: out.append(' '.join(cur))
        if all(len(x) <= 2 * MAXC - 2 and '\n' in equilibrar(x) or len(x) <= MAXC for x in out) and all(len(l) <= MAXC for x in out for l in equilibrar(x).split('\n')): break
        n += 1
    return [equilibrar(x) for x in out]


def generar(dest):
    t0 = 0.0; n = 0; filas = []
    for c in CAPS:
        V = R.tiempos_voz(c); tl = t0
        import json
        T = json.load(open(f'{R.CL}/voz_tiempos.json'))
        fines = {}
        for key, v in T.items():
            if key.split('|')[0] == c:
                for i, a, b in v['frases']: fines[i] = b
        for p in R.expandir(c):
            nfr = int(round(p['d'] * 30))
            if p['parte'][0] == 0 and p['sub'] and p['idx'] in V:
                a, dur, b_seg, src = V[p['idx']]
                ini = tl + 0.06; fin = tl + (fines[p['idx']] - a)
                bl = bloques(p['sub']); tot = sum(len(x) for x in bl); t = ini
                for x in bl:
                    d = (fin - ini) * len(x) / tot; n += 1
                    filas.append(f'{n}\n{ts(t)} --> {ts(max(t + 0.8, t + d - 0.04))}\n{x}\n'); t += d
            tl += nfr / 30
        t0 = tl
    # ningún bloque se solapa con el siguiente
    def seg(x): h, m, r = x.split(':'); a_, ms = r.split(','); return int(h) * 3600 + int(m) * 60 + int(a_) + int(ms) / 1000
    for k in range(len(filas) - 1):
        L = filas[k].split('\n'); a_, b_ = L[1].split(' --> '); nxt = seg(filas[k + 1].split('\n')[1].split(' --> ')[0])
        if seg(b_) > nxt - 0.04: L[1] = f'{a_} --> {ts(nxt - 0.04)}'; filas[k] = '\n'.join(L)
    open(dest, 'w', encoding='utf-8').write('\n'.join(filas)); return n, t0

if __name__ == '__main__':
    print(generar(sys.argv[1]))
