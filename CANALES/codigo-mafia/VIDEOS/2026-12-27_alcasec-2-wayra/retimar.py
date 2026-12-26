"""Recalcula frases_tiempos.json desde DOC3 (148 ppm, pausas en giro/2.º gancho/clímax, tarjeta de logo tras la apuesta) y reconstruye plan_visual.py desde plan_por_frase.json."""
import re, json
s = open('DOC3_GUION.md').read(); body = s.split('\n---\n')[1]
blk = None; out = []
for l in body.splitlines():
    if l.startswith('## '): blk = l[3:]; continue
    if not l.strip() or l.startswith('*('): continue
    for f in re.split(r'(?<=[.?!…»])\s+(?=[A-ZÁÉÍÓÚ¿«])', l.strip()): out.append((blk, f))
t = 0.0; rows = []
for b, f in out:
    w = len(re.findall(r'\w+', f)); d = max(1.6, w / 148 * 60)
    if rows and rows[-1]['b'] != b and re.search(r'GIRO|SEGUNDO GANCHO|CLÍMAX', b): t += 0.8
    if rows and rows[-1]['b'].startswith('0:02') and not b.startswith('0:02'): t += 2.4
    rows.append(dict(b=b, t=round(t, 1), d=round(d, 1), voz=f)); t += d + 0.15
json.dump(rows, open('frases_tiempos.json', 'w'), ensure_ascii=False, indent=0)
plan = json.load(open('plan_por_frase.json')); V = {}; falta = []
for i, x in enumerate(rows):
    if x['voz'] in plan: V[i] = tuple(plan[x['voz']])
    else: falta.append((i, x['voz']))
open('plan_visual.py', 'w').write('V = ' + repr(V) + '\n')
print(len(rows), round(t / 60, 2), 'min'); [print('FALTA', i, v) for i, v in falta]
