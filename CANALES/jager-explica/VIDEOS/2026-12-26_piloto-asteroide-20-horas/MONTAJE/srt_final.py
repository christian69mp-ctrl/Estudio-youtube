"""SRT final para subir a YouTube (decisión de Christian 28/12/2026: sin subtítulos grabados).
Texto: el guion exacto que lee la voz (S de piloto_ast.py = AUDIO/bloques.json, comprobado palabra a palabra).
Tiempos: palabras de la locución final reconocidas con faster-whisper (modelo small, local) y emparejadas con el guion;
donde el reconocimiento no empareja, se interpola entre vecinas o se usa el reparto del alineador (AUDIO/tiempos.json).
Normas: ≤ 42 caracteres por línea, ≤ 2 líneas por bloque, cortes en puntuación cuando se puede, 1-7 s por bloque.
Uso: python3 srt_final.py palabras_whisper.json"""
import os, sys, json, re, difflib, unicodedata
os.environ.setdefault('SIN_VOZ', '0')
import piloto_ast as P

MAXL, MAXB = 42, 2


def norm(w):
    w = unicodedata.normalize('NFD', w.lower()); w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]', '', w)


DEBIL = set('de la el los las un una unos unas y e o u a al del en que por con para se no lo su sus mi tu le les me te nos sin'.split())


def largo(ws, a, b): return sum(len(w) for w in ws[a:b]) + max(0, b - a - 1)


def corte(ws, a, b):
    """(coste, índice) del mejor corte en dos líneas ≤ 42: equilibradas, premia la puntuación, castiga una palabra débil o un número al final de la primera línea."""
    best = None
    for c in range(a + 1, b):
        l1, l2 = largo(ws, a, c), largo(ws, c, b)
        if l1 > MAXL or l2 > MAXL: continue
        coste = abs(l1 - l2) * 0.5
        if re.search(r'[.?!…:]$', ws[c - 1]): coste -= 20
        elif re.search(r'[,;]$', ws[c - 1]): coste -= 14
        if norm(ws[c - 1]) in DEBIL: coste += 50
        if re.match(r'^[\d.]+$', ws[c - 1]): coste += 30
        if best is None or coste < best[0]: best = (coste, c)
    return best


def bloques_de(ws):
    """Partición óptima (programación dinámica) de la frase en bloques de ≤ 2 líneas de ≤ 42 caracteres."""
    n = len(ws); INF = 1e9; dp = [0.0] + [INF] * n; prev = [None] * (n + 1); lin = [None] * (n + 1)
    for b in range(1, n + 1):
        for a in range(b - 1, -1, -1):
            L = largo(ws, a, b)
            if L > MAXL * 2 + 1: break
            if L <= MAXL: cc, cut = 0.0, None
            else:
                r = corte(ws, a, b)
                if r is None: continue
                cc, cut = r
            fin = 0.0
            if b < n:
                if re.search(r'[.?!…:]$', ws[b - 1]): fin -= 22
                elif re.search(r'[,;]$', ws[b - 1]): fin -= 12
                if norm(ws[b - 1]) in DEBIL: fin += 45
                if re.match(r'^[\d.]+$', ws[b - 1]): fin += 30
            corto = 45 if L < 18 and not (a == 0 and b == n) else 0
            v = dp[a] + 40 + cc + fin + corto
            if v < dp[b]: dp[b], prev[b], lin[b] = v, a, cut
    out = []; b = n
    while b:
        a = prev[b]; c = lin[b]
        out.append([list(range(a, b))] if c is None else [list(range(a, c)), list(range(c, b))]); b = a
    return out[::-1]


def main(ruta):
    rec = json.load(open(ruta))                                          # [(ini, fin, palabra)]
    rn = [norm(w) for _, _, w in rec]
    guion = []                                                           # (palabra, idx_frase, t_est)
    for w, t, k in P.PAL: guion.append((w, k, t))
    gn = [norm(w) for w, _, _ in guion]
    sm = difflib.SequenceMatcher(None, gn, rn, autojunk=False); ti = [None] * len(guion); tf = [None] * len(guion)
    for a, b, size in sm.get_matching_blocks():
        for q in range(size): ti[a + q], tf[a + q] = rec[b + q][0], rec[b + q][1]
    emp = sum(x is not None for x in ti)
    # interpolación de las no emparejadas: desplazamiento medio de las vecinas respecto al reparto estimado
    for q in range(len(guion)):
        if ti[q] is None:
            prev = next((p for p in range(q - 1, -1, -1) if ti[p] is not None and guion[p][1] == guion[q][1]), None)
            nxt = next((p for p in range(q + 1, len(guion)) if ti[p] is not None and guion[p][1] == guion[q][1]), None)
            d = [ti[p] - guion[p][2] for p in (prev, nxt) if p is not None]
            ti[q] = guion[q][2] + (sum(d) / len(d) if d else 0); tf[q] = ti[q] + 0.3
    # frases → bloques
    frases = {}
    for q, (w, k, _) in enumerate(guion): frases.setdefault(k, []).append(q)
    voz_fin = {}
    for t0, bq, a_, b_ in P.VOZ: voz_fin[round(t0, 3)] = t0 + (b_ - a_)
    seg_de = {k: (t0, t1) for t0, t1, k in P.SEG}
    blq = []
    for k in sorted(frases, key=lambda k: seg_de[k][0]):
        qs = frases[k]; ws = [guion[q][0] for q in qs]
        for lineas in bloques_de(ws):
            q0, q1 = qs[lineas[0][0]], qs[lineas[-1][-1]]
            texto = '\n'.join(' '.join(ws[i] for i in l) for l in lineas)
            blq.append([ti[q0], tf[q1] + 0.25, texto, k])
    blq.sort(key=lambda b: b[0])
    for i, b in enumerate(blq):                                           # sin solapes, 1-7 s, hueco mínimo 0,05 s
        sig = blq[i + 1][0] if i + 1 < len(blq) else P.TOTAL - 18
        lec = b[0] + len(b[2].replace('\n', ' ')) / 17.0                  # tiempo de lectura a 17 car/s si hay hueco
        b[1] = min(max(b[1], b[0] + 1.0, lec), sig - 0.05, b[0] + 7.0)
    def ts(x): x = max(0, x); return '%02d:%02d:%02d,%03d' % (x // 3600, x % 3600 // 60, x % 60, int(round(x * 1000)) % 1000)
    out = [f'{n}\n{ts(a)} --> {ts(b)}\n{t}\n' for n, (a, b, t, _) in enumerate(blq, 1)]
    open(os.path.join(P.SAL, 'PILOTO_ASTEROIDE.srt'), 'w').write('\n'.join(out))
    # informe
    largas = [t for _, _, t, _ in blq if any(len(l) > MAXL for l in t.split('\n')) or t.count('\n') >= MAXB]
    cps = [len(t.replace('\n', ' ')) / max(0.1, b - a) for a, b, t, _ in blq]
    print(f'bloques {len(blq)} · palabras del guion {len(guion)} · emparejadas con la voz {emp} ({100 * emp / len(guion):.1f} %)')
    print(f'líneas > {MAXL} o > {MAXB} líneas: {len(largas)} · velocidad media {sum(cps) / len(cps):.1f} car/s · máx {max(cps):.1f} · bloques > 20 car/s: {sum(c > 20 for c in cps)}')
    print('duración mín/máx', round(min(b - a for a, b, _, _ in blq), 2), round(max(b - a for a, b, _, _ in blq), 2))


if __name__ == '__main__': main(sys.argv[1])
