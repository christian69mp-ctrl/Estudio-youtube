"""Alinea cada frase (segmento) del guion con la locución real (sin modelos de voz).
Alineamiento de secuencias por programación dinámica entre los SIGNOS DE PUNTUACIÓN del texto y las PAUSAS reales del audio:
punto/interrogación → pausa larga, dos puntos → media, coma → corta; cada signo cerca del instante que predice su posición en el texto.
Salida: AUDIO/tiempos.json {indice_S: [bloque, inicio, fin]}."""
import json, os, re, subprocess
AU = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'AUDIO')
os.environ['SIN_VOZ'] = '1'
import piloto_ast as P
B = json.load(open(os.path.join(AU, 'bloques.json'))); out = {}
U = 'cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte'.split()
D_ = {3: 'treinta', 4: 'cuarenta', 5: 'cincuenta', 6: 'sesenta', 7: 'setenta', 8: 'ochenta', 9: 'noventa'}
C_ = {1: 'ciento', 2: 'doscientos', 3: 'trescientos', 4: 'cuatrocientos', 5: 'quinientos', 6: 'seiscientos', 7: 'setecientos', 8: 'ochocientos', 9: 'novecientos'}


def num(n):
    """Número en palabras (aproximado, para estimar la duración hablada)."""
    if n <= 20: return U[n]
    if n < 30: return 'veinti' + U[n - 20]
    if n < 100: return D_[n // 10] + ('' if n % 10 == 0 else ' y ' + U[n % 10])
    if n < 1000: return ('cien' if n == 100 else C_[n // 100]) + ('' if n % 100 == 0 else ' ' + num(n % 100))
    if n < 1000000: return ('mil' if n // 1000 == 1 else num(n // 1000) + ' mil') + ('' if n % 1000 == 0 else ' ' + num(n % 1000))
    return num(n // 1000000) + ' millones' + ('' if n % 1000000 == 0 else ' ' + num(n % 1000000))


def hablado(t):
    """Texto como se pronuncia (cifras, siglas y símbolos) para medir su duración por caracteres."""
    t = t.replace('TC3', 'te ce tres').replace('YR4', 'i griega erre cuatro').replace('XA1', 'equis a uno').replace('CX1', 'ce equis uno').replace('%', ' por ciento').replace('km²', 'kilómetros cuadrados')
    t = re.sub(r'(\d+),(\d+)', lambda m: num(int(m.group(1))) + ' coma ' + num(int(m.group(2))), t)
    t = re.sub(r'(\d{1,3})\.(\d{3})', lambda m: m.group(1) + m.group(2), t)
    return re.sub(r'\d+', lambda m: num(int(m.group(0))), t)


PESO = {'f': 6.0, 'm': 4.0, 'd': 2.0}; SALTA = {'f': 3.0, 'm': 1.5, 'd': 0.35}
for bi, b in enumerate(B):
    f = os.path.join(AU, f'bloque_{bi}.mp3')
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
    log = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'silencedetect=n=-42dB:d=0.12', '-f', 'null', '-'], capture_output=True, text=True).stderr
    sil = list(zip([float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)], [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]))
    voz0 = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    vozf = sil[-1][0] if sil and sil[-1][1] > dur - 0.05 else dur
    Ps = [((a + c) / 2, c - a) for a, c in sil if voz0 + 0.1 < (a + c) / 2 < vozf - 0.1]
    textos = [hablado(P.S[k][0]) for k in b['sidx']]; texto = ' '.join(textos); N = len(texto)
    # fronteras: signos de puntuación + finales de segmento
    fr = {}
    for m in re.finditer(r'[.?!…]+(?=\s)|[:;](?=\s)|,(?=\s)', texto):
        c = m.group(0)[-1]; fr[m.end()] = 'f' if c in '.?!…' else ('m' if c in ':;' else 'd')
    pos = 0; finseg = []
    for t in textos[:-1]: pos += len(t); finseg.append(pos); fr.setdefault(pos, 'm'); pos += 1
    Bd = sorted(fr.items()); n, m = len(Bd), len(Ps)
    e = [voz0 + (vozf - voz0) * c / N for c, _ in Bd]
    INF = 1e18; D = [[INF] * (m + 1) for _ in range(n + 1)]; A = [[None] * (m + 1) for _ in range(n + 1)]; D[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            if D[i][j] >= INF: continue
            if i < n and j < m:   # emparejar frontera i con pausa j
                sig = 2.0 + 0.02 * (e[i] - voz0)
                c = D[i][j] - PESO[Bd[i][1]] * Ps[j][1] + ((Ps[j][0] - e[i]) / sig) ** 2
                if c < D[i + 1][j + 1]: D[i + 1][j + 1] = c; A[i + 1][j + 1] = ('M', i, j)
            if i < n:             # frontera sin pausa
                c = D[i][j] + SALTA[Bd[i][1]]
                if c < D[i + 1][j]: D[i + 1][j] = c; A[i + 1][j] = ('B', i, j)
            if j < m:             # pausa sin signo (respiración)
                c = D[i][j] + 0.6 + 5.0 * Ps[j][1]
                if c < D[i][j + 1]: D[i][j + 1] = c; A[i][j + 1] = ('P', i, j)
    i, j = n, m; t = {}
    while (i, j) != (0, 0):
        k, pi, pj = A[i][j]
        if k == 'M': t[pi] = Ps[pj][0]
        i, j = pi, pj
    # fronteras sin pausa: interpoladas por caracteres entre vecinas emparejadas
    pts = [(0, voz0)] + [(Bd[q][0], t[q]) for q in sorted(t)] + [(N, vozf)]
    def tiempo(c):
        for (ca, ta), (cb, tb) in zip(pts, pts[1:]):
            if ca <= c <= cb: return ta + (tb - ta) * (c - ca) / max(1, cb - ca)
        return vozf
    tb_ = {Bd[q][0]: t[q] for q in t}
    cortes = [voz0] + [tb_.get(c, tiempo(c)) for c in finseg] + [vozf]
    for q in range(1, len(cortes)): cortes[q] = max(cortes[q], cortes[q - 1] + 0.3)
    for jj, k_ in enumerate(b['sidx']): out[k_] = [bi, round(cortes[jj], 3), round(cortes[jj + 1], 3)]
    print(bi, round(dur, 1), 'pausas', m, 'fronteras', n, 'emparejadas', len(t))
json.dump(out, open(os.path.join(AU, 'tiempos.json'), 'w'), indent=0); print('segmentos', len(out))
