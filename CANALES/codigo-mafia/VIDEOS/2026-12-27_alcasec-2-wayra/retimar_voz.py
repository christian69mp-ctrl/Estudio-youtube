"""Retima frases_tiempos.json con la locución real (AUDIO/b*.mp3, Santiago eleven_v4) y monta AUDIO/voz_completa.wav.
Alinea cada frase del guion con las palabras de Whisper (AUDIO/whisper_palabras.json) por bloque.
Pausas entre bloques: 0,5 s; 1,0 s antes del giro, el segundo gancho y el clímax; 2,4 s para la tarjeta del logo tras la apuesta."""
import json, re, subprocess, difflib, unicodedata
import numpy as np
SR = 48000
R0 = json.load(open('frases_tiempos_SIN_VOZ.json'))
WH = json.load(open('AUDIO/whisper_palabras.json'))
ARCH = ['b00_01.mp3'] * 2 + [f'b{k:02d}.mp3' for k in range(2, 14)]
bloques = []
for x in R0:
    if not bloques or bloques[-1][0] != x['b']: bloques.append((x['b'], []))
    bloques[-1][1].append(x)
assert len(bloques) == 14, len(bloques)
def norm(w):
    w = unicodedata.normalize('NFD', w.lower()); w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9ñ]', '', w)
def dec(f):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'AUDIO/' + f, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    return np.frombuffer(b, np.int16).astype(np.float32) / 32768
# agrupar bloques por archivo
grupos = []
for (b, filas), a in zip(bloques, ARCH):
    if grupos and grupos[-1][0] == a: grupos[-1][1].extend(filas); grupos[-1][2].append(b)
    else: grupos.append([a, list(filas), [b]])
pista = []; t0 = 0.10; filas_out = []; avisos = []
pista.append(np.zeros(int(t0 * SR), np.float32))
for gi, (a, filas, bs) in enumerate(grupos):
    if gi > 0:
        b = bs[0]; pausa = 2.4 if gi == 1 and False else (1.0 if re.search(r'GIRO|SEGUNDO GANCHO|CLÍMAX', b) else 0.5)
        pista.append(np.zeros(int(pausa * SR), np.float32)); t0 += pausa
    wh = WH[a]; hw = [norm(w) for w, s, e in wh]
    sw = []; dueno = []
    for j, x in enumerate(filas):
        for w in x['voz'].split():
            n = norm(w)
            if n: sw.append(n); dueno.append(j)
    sm = difflib.SequenceMatcher(None, sw, hw, autojunk=False); mapa = {}
    for blk in sm.get_matching_blocks():
        for k in range(blk.size): mapa[blk.a + k] = blk.b + k
    for op in sm.get_opcodes():
        if op[0] != 'equal': avisos.append((a, op[0], ' '.join(sw[op[1]:op[2]]), ' '.join(hw[op[3]:op[4]])))
    au = dec(a); dur = len(au) / SR
    for j, x in enumerate(filas):
        idx = [k for k in range(len(sw)) if dueno[k] == j]
        ms = [mapa[k] for k in idx if k in mapa]
        if ms: s = wh[min(ms)][1]; e = wh[max(ms)][2]
        else: s = e = None
        filas_out.append(dict(b=x['b'], voz=x['voz'], _s=s, _e=e, _off=t0, _dur=dur))
    # partir el archivo si contiene el salto de la tarjeta del logo (b00_01: gancho+apuesta)
    pista.append(au); t0 += dur
    if gi == 0: pass
# interpolar huecos y pasar a tiempo absoluto
for k, x in enumerate(filas_out):
    if x['_s'] is None:
        prev = next((y for y in reversed(filas_out[:k]) if y['_e'] is not None and y['_off'] == x['_off']), None)
        nxt = next((y for y in filas_out[k + 1:] if y['_s'] is not None and y['_off'] == x['_off']), None)
        x['_s'] = prev['_e'] + 0.1 if prev else 0.0; x['_e'] = nxt['_s'] - 0.1 if nxt else x['_dur']
        avisos.append(('INTERPOLADA', k, x['voz']))
voz = np.concatenate(pista)
# insertar la pausa del logo (2,4 s) tras la última frase de la apuesta
li = max(k for k, x in enumerate(filas_out) if x['b'].startswith('0:02'))
corte = filas_out[li]['_off'] + filas_out[li]['_e'] + 0.12
ci = int(corte * SR); voz = np.concatenate([voz[:ci], np.zeros(int(2.4 * SR), np.float32), voz[ci:]])
rows = []
for k, x in enumerate(filas_out):
    t = x['_off'] + x['_s'] + (2.4 if k > li else 0); d = x['_e'] - x['_s']
    rows.append(dict(b=x['b'], t=round(max(0, t - 0.06), 2), d=round(max(0.8, d + 0.06), 2), voz=x['voz']))
json.dump(rows, open('frases_tiempos.json', 'w'), ensure_ascii=False, indent=0)
import wave
with wave.open('AUDIO/voz_completa.wav', 'wb') as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((np.clip(voz, -1, 1) * 32767).astype(np.int16).tobytes())
print(len(rows), 'frases · voz', round(len(voz) / SR, 1), 's')
with open('AUDIO/ALINEACION_AVISOS.txt', 'w') as fh:
    for a in avisos: fh.write(repr(a) + '\n')
print(len(avisos), 'avisos')
