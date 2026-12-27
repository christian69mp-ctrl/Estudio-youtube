"""Alinea la locución (ElevenLabs, bloques B00-B15) con las filas del plan v2.
Entrada: bloques_voz.json (qué filas tiene cada bloque) y palabras_whisper.json (marcas por palabra de faster-whisper).
Salida: tiempos_voz.json → {fila: {"bloque": "B03", "a0": s, "a1": s}}: el tramo del audio del bloque que le toca a cada fila
(desde el arranque de su primera palabra hasta el arranque de la primera palabra de la fila siguiente; la última, hasta el final del bloque).
"""
import json, os, re, subprocess, difflib, unicodedata

A = os.path.dirname(os.path.abspath(__file__))


def norm(w):
    w = unicodedata.normalize('NFD', w.lower())
    w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9ñ]', '', w)


SUST = [('A321', 'A trescientos veintiuno'), ('la 02/25', 'la cero dos barra veinticinco'), ('STOP RUDDER INPUT', 'stop rudder input')]


def tokens(txt):
    for a, b in SUST:
        txt = txt.replace(a, b)
    return [t for t in (norm(x) for x in txt.split()) if t]


def dur(mp3):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp3], capture_output=True, text=True).stdout)


if __name__ == '__main__':
    bloques = json.load(open(os.path.join(A, 'bloques_voz.json')))
    pal = json.load(open(os.path.join(A, 'palabras_whisper.json')))
    res = {}
    for b in bloques:
        bid = b['id']; ws = pal[bid]
        wt = [norm(w[0]) for w in ws]
        seq = []; fila_de = []
        for n, voz in b['filas']:
            tk = tokens(voz); seq += tk; fila_de += [n] * len(tk)
        sm = difflib.SequenceMatcher(a=seq, b=wt, autojunk=False)
        mapa = {}
        for blk in sm.get_matching_blocks():
            for k in range(blk.size):
                mapa[blk.a + k] = blk.b + k
        D = dur(os.path.join(A, f'{bid}.mp3'))
        inicios = []
        pos = 0
        for n, voz in b['filas']:
            L = len(tokens(voz)); idx = None
            for k in range(pos, pos + L):          # primera palabra de la fila que whisper reconoce
                if k in mapa:
                    j = mapa[k]; idx = ws[j][1] - 0.0 if k == pos else None
                    if idx is None:                  # estima hacia atrás con 0,32 s por palabra
                        idx = max(0.0, ws[j][1] - 0.32 * (k - pos))
                    break
            inicios.append((n, idx)); pos += L
        # huecos sin reconocer: interpolar
        for i, (n, t) in enumerate(inicios):
            if t is None:
                prev = next((inicios[j][1] for j in range(i - 1, -1, -1) if inicios[j][1] is not None), 0.0)
                inicios[i] = (n, prev + 0.5)
        inicios[0] = (inicios[0][0], 0.0)            # la primera fila arranca con el bloque (incluye la respiración)
        for i, (n, t) in enumerate(inicios):
            fin = inicios[i + 1][1] if i + 1 < len(inicios) else D
            res[str(n)] = {'bloque': bid, 'a0': round(max(0.0, t - 0.08) if i else 0.0, 3), 'a1': round(max(0.0, fin - 0.08) if i + 1 < len(inicios) else D, 3)}
        ok = sum(1 for k in range(len(seq)) if k in mapa)
        print(bid, f'{ok}/{len(seq)} palabras alineadas', f'{D:.1f} s')
    json.dump(res, open(os.path.join(A, 'tiempos_voz.json'), 'w'), indent=1)
    print('filas con voz:', len(res))
