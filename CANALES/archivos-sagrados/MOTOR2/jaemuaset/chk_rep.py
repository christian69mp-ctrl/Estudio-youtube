import render as R, plan2 as P2, plan as PL, os, sys
from collections import defaultdict
def recurso(img):
    if img.startswith('EXPLOSION:'): img = P2.G1856
    if img.startswith('ARENA:'): img = P2.ESFINGE
    if not R.es_real(img): return None
    s = R.sustituido(img)
    if s: img = s[0]
    if R.resolver(img, _sin_alt=True) is None or not os.path.exists(f'{R.IMG}/{img}'):
        img = PL.SUST.get(img, img)
    k = img
    grupos = {'coloso': ['p4283322.jpg','p4283326.jpg','p4283327.jpg','p582002.jpg','p1955768.jpg','loc_2019705730.jpg','p4283323.jpg'],
              'mascara': [P2.MASK, P2.MASK2]}
    for g, L in grupos.items():
        if k in L: return g
    return k
t = 0; usos = defaultdict(list)
for cap in P2.PLAN2:
    for p in R.expandir(cap):
        r = recurso(p['img'])
        if r and p['parte'][0] == 0 or (r and usos[r] and usos[r][-1][0] < t - 0.01 and p['parte'][0] > 0 and False): pass
        if r: usos[r].append((t, cap, p['idx'], p['sub'][:40]))
        t += round(p['d'] * 30) / 30
mal = 0
for r, L in usos.items():
    # contar por frase (dos encuadres de la misma frase = 1 uso)
    fr = []
    for x in L:
        if not fr or (fr[-1][1], fr[-1][2]) != (x[1], x[2]): fr.append(x)
    for i in range(len(fr) - 2):
        if fr[i + 2][0] - fr[i][0] < 120:
            mal += 1; print(f'{r[:34]:34} {int(fr[i][0])//60}:{int(fr[i][0])%60:02d} → {int(fr[i+2][0])//60}:{int(fr[i+2][0])%60:02d}', [(x[1], x[2]) for x in fr[i:i + 3]])
print('violaciones', mal)
