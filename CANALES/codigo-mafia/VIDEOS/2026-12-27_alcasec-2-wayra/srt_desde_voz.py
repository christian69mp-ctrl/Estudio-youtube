"""Genera SUBTITULOS_v15.srt (castellano) a partir del TEXTO del guion v2.1 y los tiempos REALES de la voz final (Whisper palabra a palabra).
Reglas: líneas de 42 caracteres como máximo, 2 líneas por bloque como máximo, corte preferente en fin de frase o coma,
duración mínima 1,0 s y máxima 6,5 s, sin solapes. Misma línea de tiempo que el vídeo (pausas entre bloques y tarjeta del logo)."""
import json, re, difflib, unicodedata, subprocess
SR = 48000
R0 = json.load(open('frases_tiempos_SIN_VOZ.json')); RV = json.load(open('frases_tiempos.json'))
WH = json.load(open('AUDIO/whisper_palabras.json'))
ARCH = ['b00_01.mp3'] * 2 + [f'b{k:02d}.mp3' for k in range(2, 14)]
def norm(w):
    w = unicodedata.normalize('NFD', w.lower()); w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    w = re.sub(r'[^a-z0-9ñ]', '', w)
    return NUM.get(w, w)
NUM = {'cuatro': '4', 'cinco': '5', 'seis': '6', 'siete': '7', 'nueve': '9', 'diez': '10', 'dieciocho': '18', 'veintiocho': '28', 'cincuenta': '50', 'noventa': '90', 'dos': '2', 'tres': '3'}
def dur(f):   # muestras decodificadas, igual que retimar_voz.py
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'AUDIO/' + f, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    return len(b) / 2 / SR
bloques = []
for x in R0:
    if not bloques or bloques[-1][0] != x['b']: bloques.append((x['b'], []))
    bloques[-1][1].append(x)
grupos = []
for (b, filas), a in zip(bloques, ARCH):
    if grupos and grupos[-1][0] == a: grupos[-1][1].extend(filas); grupos[-1][2].append(b)
    else: grupos.append([a, list(filas), [b]])
# misma construcción de la pista que retimar_voz.py
t0 = 0.10; palabras = []   # (texto, inicio, fin, fila)
fila = 0
for gi, (a, filas, bs) in enumerate(grupos):
    if gi > 0: t0 += 1.0 if re.search(r'GIRO|SEGUNDO GANCHO|CLÍMAX', bs[0]) else 0.5
    wh = WH[a]; hw = [norm(w) for w, s, e in wh]
    sw = []; dueno = []
    for j, x in enumerate(filas):
        for w in x['voz'].split():
            sw.append(w); dueno.append(fila + j)
    sm = difflib.SequenceMatcher(None, [norm(w) for w in sw], hw, autojunk=False); mapa = {}
    for blk in sm.get_matching_blocks():
        for k in range(blk.size): mapa[blk.a + k] = blk.b + k
    tiempos = [(wh[mapa[k]][1], wh[mapa[k]][2]) if k in mapa else None for k in range(len(sw))]
    # interpolar huecos (números leídos como cifras, etc.)
    for k in range(len(sw)):
        if tiempos[k] is None:
            p = next((tiempos[j] for j in range(k - 1, -1, -1) if tiempos[j]), (0, 0)); q = next((tiempos[j] for j in range(k + 1, len(sw)) if tiempos[j]), None)
            n0 = next((j for j in range(k - 1, -1, -1) if tiempos[j]), -1); n1 = next((j for j in range(k + 1, len(sw)) if tiempos[j]), len(sw))
            if q is None: q = (p[1] + 0.4 * (n1 - n0), p[1] + 0.4 * (n1 - n0))
            f_ = (k - n0) / (n1 - n0); s_ = p[1] + (q[0] - p[1]) * f_; tiempos[k] = (s_, s_ + max(0.15, (q[0] - p[1]) / (n1 - n0) * 0.9))
    for (w, d_), (s, e) in zip(zip(sw, dueno), tiempos): palabras.append([w, t0 + s, t0 + e, d_])
    fila += len(filas); t0 += dur(a)
# tarjeta del logo (2,4 s) tras la apuesta, igual que en el vídeo
li = max(k for k, x in enumerate(R0) if x['b'].startswith('0:02'))
for p in palabras:
    if p[3] > li: p[1] += 2.4; p[2] += 2.4
# comprobación contra los tiempos de frase del montaje
difs = []
for i, x in enumerate(RV):
    ini = min(p[1] for p in palabras if p[3] == i)
    if abs(ini - (x['t'] + 0.06)) > 0.3: difs.append((i, round(ini - x['t'] - 0.06, 2)))
print('frases con inicio distinto del montaje (>0,3 s):', difs)
# bloques
MAXL = 42
def lineas(ws):
    t = ' '.join(ws)
    if len(t) <= MAXL: return [t]
    mejor = None
    for k in range(1, len(ws)):
        a, b = ' '.join(ws[:k]), ' '.join(ws[k:])
        if len(a) <= MAXL and len(b) <= MAXL:
            pen = abs(len(a) - len(b)) - (12 if re.search(r'[,.;:?!…]$', ws[k - 1]) else 0)
            if mejor is None or pen < mejor[0]: mejor = (pen, [a, b])
    if mejor: return mejor[1]
    out = ['']
    for w in ws:
        if len((out[-1] + ' ' + w).strip()) > MAXL: out.append(w)
        else: out[-1] = (out[-1] + ' ' + w).strip()
    return out
bl = []; cur = []
for k, p in enumerate(palabras):
    prueba = cur + [p]
    if cur and len(lineas([q[0] for q in prueba])) > 2:
        # retrocede hasta el último corte natural (coma o punto) si lo hay
        cortes = [j for j, q in enumerate(cur[:-1]) if re.search(r'[,;:…]$', q[0])]
        if cortes and cortes[-1] >= len(cur) // 3:
            j = cortes[-1] + 1; bl.append(cur[:j]); cur = cur[j:] + [p]
        else:
            bl.append(cur); cur = [p]
    else:
        cur = prueba
    fin_frase = re.search(r'[.?!»]$', p[0]) and (k + 1 == len(palabras) or palabras[k + 1][3] != p[3] or True)
    if fin_frase and cur and (cur[-1][2] - cur[0][1] > 1.2 or k + 1 == len(palabras)):
        bl.append(cur); cur = []
if cur: bl.append(cur)
subs = []
for b in bl:
    s, e = b[0][1], b[-1][2] + 0.25
    subs.append([s, e, lineas([q[0] for q in b])])
for k in range(len(subs)):
    if subs[k][1] - subs[k][0] < 1.0: subs[k][1] = subs[k][0] + 1.0
    if k + 1 < len(subs) and subs[k][1] > subs[k + 1][0] - 0.04: subs[k][1] = subs[k + 1][0] - 0.04
def ts(t): t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60; return f'{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}'
with open('SUBTITULOS_v15.srt', 'w', encoding='utf-8') as fh:
    for n, (s, e, ls) in enumerate(subs, 1): fh.write(f'{n}\n{ts(s)} --> {ts(e)}\n' + '\n'.join(ls) + '\n\n')
mal = [(n, ls) for n, (s, e, ls) in enumerate(subs, 1) if len(ls) > 2 or any(len(l) > MAXL for l in ls)]
largos = [(n, round(e - s, 1)) for n, (s, e, ls) in enumerate(subs, 1) if e - s > 6.5]
print(len(subs), 'bloques · incumplen formato:', mal, '· de más de 6,5 s:', largos, '· fin', ts(subs[-1][1]))
