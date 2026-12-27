"""Genera los textos de locución por capítulo con el criterio de pausas aprobado (toma 2):
frase corta de revelación (≤5 palabras) en párrafo propio; ('S',s) → [pause]; resto agrupado."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from guion import G
out = {}
for i, (cap, _, items) in enumerate(G):
    paras, cur, pend = [], [], False
    for it in items:
        if isinstance(it, tuple):
            if it[0] == 'S': pend = True
            continue
        corto = len(it.split()) <= 5
        if pend or corto:
            if cur: paras.append(' '.join(cur)); cur = []
            paras.append(('[pause] ' if pend else '') + it); pend = False
        else:
            cur.append(it)
            if len(cur) >= 3: paras.append(' '.join(cur)); cur = []
    if cur: paras.append(' '.join(cur))
    txt = '[serious] ' + '\n\n'.join(paras)
    txt = txt.replace('te ha contado: no es el primero.', 'te ha contado.\n\nNo es el primero.')
    out[f'{i}_{cap}'] = txt
pathlib.Path(__file__).parent.parent.joinpath('AUDIO/bloques/textos.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
for k, v in out.items(): print(k, len(v))
