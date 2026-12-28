"""Regla: ningún recurso más de 2 veces en 2 minutos (fotos, dibujos y fichas repetidas; no cuenta carpetas, hojas, líneas ni fundidos)."""
import collections, render as R, montar as M
def check():
    t = 0; uses = collections.defaultdict(list)
    for c in M.CAPS:
        prev = None
        for p in R.expandir(c):
            img = p['img']; s = R.sustituido(img); key = img
            if s: key = s[0]
            if key.startswith('PLX:'): import plan2 as P2; key = P2.PLX_SRC[key[4:]]
            if key != prev and not key.startswith(('EXP', 'LOGO', 'FINAL', 'CREDITOS', 'NEGRO', 'LINEA')): uses[key].append(t)
            prev = key; t += int(round(p['d'] * 30)) / 30
    bad = []
    for k, v in uses.items():
        for i in range(len(v)):
            w = [x for x in v if v[i] <= x < v[i] + 120]
            if len(w) > 2: bad.append((k, [f'{int(x // 60)}:{int(x % 60):02d}' for x in w])); break
    return bad
if __name__ == '__main__':
    b = check(); print('CUMPLE' if not b else 'NO CUMPLE'); [print(x) for x in b]
