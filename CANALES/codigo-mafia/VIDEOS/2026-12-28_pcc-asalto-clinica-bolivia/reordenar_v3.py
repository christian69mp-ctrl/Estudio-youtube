"""Guion v3 (D-ESTUDIO-073): el payoff (quién está detrás: ADE-PCC-Marset, y la hipótesis de «eliminar») pasa después de la mitad.
Reordena frases de AUDIO/voz_completa.wav (v2) y añade 2 frases nuevas (n1, n2). Escribe AUDIO/voz_v3.wav y frases_tiempos_v3.json."""
import json, subprocess, numpy as np, wave
SR = 48000
R = json.load(open('frases_tiempos.json'))
def dec(f):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    return np.frombuffer(b, np.int16).astype(np.float32) / 32768
V = dec('AUDIO/voz_completa.wav')
NUEVAS = {'N1': ('AUDIO/n1_pregunta_abierta.mp3', 'Pero hay una pregunta que, de momento, vamos a dejar abierta: para quién trabajaba. Primero, mira cómo se preparó el asalto.', '2:10 · BLOQUE 2 · EL PACIENTE'),
          'N2': ('AUDIO/n2_pieza_faltaba.mp3', 'Y aquí está la pieza que faltaba: él no es del PCC.', '9:30 · BLOQUE 5 · POR QUÉ BOLIVIA (REVELACIÓN)')}
ORDEN = list(range(0, 66)) + ['N1'] + list(range(72, 89)) + [98] + list(range(99, 181)) + ['N2'] + list(range(67, 72)) + list(range(181, 203)) + list(range(89, 98)) + list(range(203, 223))
PAUSA_LARGA = {'N2', 89, 203}
def seg(i):
    if isinstance(i, str):
        a = dec(NUEVAS[i][0]); return a, NUEVAS[i][1], NUEVAS[i][2]
    x = R[i]; s = int(max(0, x['t'] - 0.02) * SR); e = int((x['t'] + x['d'] + 0.06) * SR)
    return V[s:e], x['voz'], x['b']
pista = [np.zeros(int(0.04 * SR), np.float32)]; t = 0.04; filas = []
for k, i in enumerate(ORDEN):
    if k > 0:
        p = ORDEN[k - 1]
        if isinstance(p, int) and isinstance(i, int) and i == p + 1:
            gap = R[i]['t'] - (R[p]['t'] + R[p]['d']) - 0.04   # pausa original (incluye la tarjeta del logo)
        else:
            gap = 1.0 if i in PAUSA_LARGA else 0.6
        gap = max(0.12, gap); pista.append(np.zeros(int(gap * SR), np.float32)); t += gap
    a, voz, b = seg(i); filas.append(dict(b=b, t=round(t + 0.02, 2), d=round(len(a) / SR - 0.08, 2), voz=voz, origen=i)); pista.append(a); t += len(a) / SR
voz = np.concatenate(pista)
with wave.open('AUDIO/voz_v3.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(voz, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump(filas, open('frases_tiempos_v3.json', 'w'), ensure_ascii=False, indent=0)
tot = len(voz) / SR
def at(o): return next(f['t'] for f in filas if f['origen'] == o)
m = lambda s: f"{int(s // 60)}:{s % 60:04.1f}"
print('frases', len(filas), 'voz', m(tot), 'mitad', m(tot / 2))
print('pista abierta (N1)', m(at('N1')), '· revelación ADE (N2)', m(at('N2')), '· Marset', m(at(70)), '· hipótesis eliminar', m(at(90)), '· clímax', m(at(203)))
