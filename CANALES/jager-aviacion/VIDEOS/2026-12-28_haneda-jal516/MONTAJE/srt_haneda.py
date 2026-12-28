"""Subtítulos .srt de Haneda JAL 516 (decisión de Christian, 28/12: sin subtítulos grabados; .srt aparte para YouTube).
Texto: el de la locución del plan (ortografía del guion). Tiempos: palabra a palabra con faster-whisper sobre los bloques de voz,
colocados en el segundo de cada fila como hace componer_audio (inicio global = t_fila + (t_palabra − a0)).
Reglas: ≤ 42 caracteres por línea, ≤ 2 líneas por bloque, 1,0-6,0 s por bloque, cortes en puntuación cuando se puede.
Uso: python3 srt_v2.py [salida.srt]
"""
import os, sys, json, re, difflib, unicodedata, textwrap
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan_haneda as PL

AUD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'AUDIO')
MAXL, MAXC = 42, 84
NUM = {'379': 'trescientos setenta y nueve', '42': 'cuarenta y dos', '367': 'trescientos sesenta y siete', '12': 'doce', '2024': 'dos mil veinticuatro', '2026': 'dos mil veintiseis', '516': 'quinientos dieciseis'}


def norm(w):
    w = unicodedata.normalize('NFD', w.lower())
    w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9ñ]', '', w)


def claves(palabra):
    k = norm(palabra)
    return norm(NUM[k]) if k in NUM else k


def tiempos_tokens(voz, words, a0, a1):
    """Instante (s, relativo a a0) en que empieza cada palabra del texto."""
    toks = voz.split()
    ws = [w for w in words if a0 - 0.15 <= w[1] < a1]
    sm = difflib.SequenceMatcher(a=[claves(t) for t in toks], b=[norm(w[0]) for w in ws], autojunk=False)
    t = [None] * len(toks)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            t[blk.a + k] = max(0.0, ws[blk.b + k][1] - a0)
    t[0] = 0.0 if t[0] is None else t[0]
    for i in range(len(t)):                         # interpolar los que whisper no reconoce
        if t[i] is None:
            j = next((j for j in range(i + 1, len(t)) if t[j] is not None), None)
            fin = t[j] if j is not None else (a1 - a0)
            n = (j if j is not None else len(t)) - i + 1
            t[i] = t[i - 1] + (fin - t[i - 1]) / n
    return toks, t


BUENOS = {'desde', 'que', 'cuando', 'porque', 'pero', 'para', 'mientras', 'aunque', 'sin', 'con', 'hasta', 'donde', 'como'}


def cabe(g):
    t = ' '.join(g)
    if len(t) > MAXC:
        return False
    w = g; ok = len(t) <= MAXL
    for k in range(1, len(w)):
        if len(' '.join(w[:k])) <= MAXL and len(' '.join(w[k:])) <= MAXL:
            ok = True
    return ok


def partir(g):
    """Divide un grupo que no cabe por el mejor punto: equilibrado y, si puede, tras una coma."""
    if cabe(g):
        return [g]
    mejor = None
    for k in range(2, len(g) - 1):
        a, b = len(' '.join(g[:k])), len(' '.join(g[k:]))
        coste = abs(a - b) - (25 if re.search(r'[,;:]$', g[k - 1]) else 0) - (25 if norm(g[k]) in BUENOS else 0)
        if mejor is None or coste < mejor[0]:
            mejor = (coste, k)
    k = mejor[1] if mejor else len(g) // 2
    return partir(g[:k]) + partir(g[k:])


def trocear(toks):
    """Frases (cortes en . ? ! …) y, las que no caben en 2 líneas de 42, partidas de forma equilibrada.
    Frases cortas seguidas se juntan si caben."""
    frases, cur = [], []
    for w in toks:
        cur.append(w)
        if re.search(r'[.?!…]$', w):
            frases.append(cur); cur = []
    if cur:
        frases.append(cur)
    grupos = []
    for f in frases:
        grupos += partir(f)
    out = []
    for g in grupos:
        if out and len(' '.join(out[-1] + g)) <= 40 and cabe(out[-1] + g):
            out[-1] = out[-1] + g
        else:
            out.append(g)
    return out


def lineas(txt):
    """Reparte en 1 o 2 líneas de ≤ 42 caracteres, lo más equilibradas posible."""
    if len(txt) <= MAXL:
        return [txt]
    w = txt.split(); mejor = None
    for k in range(1, len(w)):
        a, b = ' '.join(w[:k]), ' '.join(w[k:])
        if len(a) <= MAXL and len(b) <= MAXL:
            coste = abs(len(a) - len(b)) - (6 if re.search(r'[,;:]$', w[k - 1]) else 0)
            if mejor is None or coste < mejor[0]:
                mejor = (coste, [a, b])
    return mejor[1] if mejor else textwrap.wrap(txt, MAXL)


VISTA = []


def ts(s):
    ms = int(round(s * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); x, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{x:02d},{ms:03d}'


def main(salida):
    F, total = PL.filas()
    pal = json.load(open(os.path.join(AUD, 'palabras_whisper.json')))
    cues = []
    for f in F:
        if not f['voz'] or not f.get('voz_bloque'):
            continue
        toks, tt = tiempos_tokens(f['voz'], pal[f['voz_bloque']], f['a0'], f['a1'])
        fin_fila = f['t'] + (f['a1'] - f['a0'])
        idx = 0
        for g in trocear(toks):
            ini = f['t'] + tt[idx]
            idx += len(g)
            fin = f['t'] + tt[idx] if idx < len(toks) else fin_fila
            cues.append([ini, fin, ' '.join(g)])
    for a, b in VISTA:
        for c in cues:
            c[2] = c[2].replace(a, b)
    # bloques de menos de 1 s: se unen al siguiente si caben en 2 líneas y están pegados
    i = 0
    while i < len(cues) - 1:
        a, b = cues[i], cues[i + 1]
        junto = a[2] + ' ' + b[2]
        if (a[1] - a[0] < 1.0 or b[1] - b[0] < 1.0) and b[0] - a[1] < 0.6 and len(junto) <= MAXC and len(lineas(junto)) <= 2 \
                and all(len(l) <= MAXL for l in lineas(junto)) and b[1] - a[0] <= 6.0:
            a[1] = b[1]; a[2] = junto; del cues[i + 1]
        else:
            i += 1
    # ajustes: sin solapes, mínimo 1,0 s si cabe, máximo 6,0 s, 80 ms de hueco
    for i, c in enumerate(cues):
        nxt = cues[i + 1][0] if i + 1 < len(cues) else total
        c[1] = min(max(c[1], c[0] + 1.0), nxt - 0.08, c[0] + 6.0)
    with open(salida, 'w', encoding='utf-8') as o:
        for i, (a, b, txt) in enumerate(cues, 1):
            o.write(f'{i}\n{ts(a)} --> {ts(b)}\n' + '\n'.join(lineas(txt)) + '\n\n')
    largas = [c for c in cues if any(len(l) > MAXL for l in lineas(c[2])) or len(lineas(c[2])) > 2]
    print(f'{len(cues)} bloques · {ts(cues[0][0])} → {ts(cues[-1][1])} · fuera de norma: {len(largas)}')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'SUBTITULOS_v1.es.srt'))
