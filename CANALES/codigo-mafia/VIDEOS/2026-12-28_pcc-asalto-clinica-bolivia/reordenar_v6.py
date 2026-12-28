"""Guion v6 (verificación de hechos, 28/12): además de la v5, fuera 172 (cita de Europol sin fuente primaria), 199-201 (policía portuguesa y «células», sin fuente) y en la 83 se corta «Al día siguiente del asalto,» (la emergencia fue el mismo 7/12).
Antes: guion v5 (revisión del editor, 28/12): fuera 5, 115, 129, 151-159, 171, 173 y 181; la 186 se recorta a «Hasta el trece de marzo». Antes: guion v4 (D-075/076/078: fuera 0 y 18-25, suscripción N3 al ~50 %, pregunta final N4). Antes: guion v3 (D-ESTUDIO-073): el payoff (quién está detrás: ADE-PCC-Marset, y la hipótesis de «eliminar») pasa después de la mitad.
Reordena frases de AUDIO/voz_completa.wav (v2) y añade 2 frases nuevas (n1, n2). Escribe AUDIO/voz_v3.wav y frases_tiempos_v3.json."""
import json, subprocess, numpy as np, wave
SR = 48000
R = json.load(open('frases_tiempos.json'))
def dec(f):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    return np.frombuffer(b, np.int16).astype(np.float32) / 32768
V = dec('AUDIO/voz_completa.wav')
NUEVAS = {'N1': ('AUDIO/n1_pregunta_abierta.mp3', 'Pero hay una pregunta que, de momento, vamos a dejar abierta: para quién trabajaba. Primero, mira cómo se preparó el asalto.', '2:10 · BLOQUE 2 · EL PACIENTE'),
          'N2': ('AUDIO/n2_pieza_faltaba.mp3', 'Y aquí está la pieza que faltaba: él no es del PCC.', '9:30 · BLOQUE 5 · POR QUÉ BOLIVIA (REVELACIÓN)'),
          'N3': ('AUDIO/n3_suscripcion.mp3', 'Si te gusta entender cómo funcionan estas redes por dentro, suscríbete: aquí no contamos titulares, contamos el mecanismo.', '4:50 · BLOQUE 3 · UNA MAFIA NACIDA EN UNA CELDA (4:50-6:30)'),
          'N4': ('AUDIO/n4_pregunta_final.mp3', 'Y ahora te pregunto a ti: ¿fueron a rescatarlo… o a callarlo? Te leo en los comentarios.', '13:00 · CIERRE (≤20 s)')}
ORDEN = list(range(1, 18)) + ['N4b'] + list(range(26, 66)) + ['N1'] + list(range(72, 89)) + [98] + list(range(99, 129)) + list(range(129, 181)) + ['N2'] + list(range(67, 72)) + list(range(181, 191)) + ['N3'] + list(range(191, 203)) + list(range(89, 98)) + list(range(203, 220)) + ['N4']
FUERA = {5, 115, 129, 151, 152, 153, 154, 155, 156, 157, 158, 159, 171, 172, 173, 174, 175, 181, 199, 200, 201}   # 174-175: «controla la puerta de salida», sin fuente primaria comprobada (28/12)
ORDEN = [o for o in ORDEN if o not in FUERA]
RECORTE = {186: (1.47, 'Hasta el trece de marzo.')}
INICIO = {83: (1.61, 'Bolivia no se arriesga.')}   # recorte del principio: segundos que se quitan
PAUSA_LARGA = {'N2', 89, 203, 'N4'}
def seg(i):
    if isinstance(i, str):
        if i == 'N4b':   # bucle abierto hacia el 0:35 (panel de espectadores, 28/12): fragmento ya grabado de la N4
            a = dec(NUEVAS['N4'][0]); return a[int(1.96 * SR):int(4.56 * SR)].copy(), '¿Fueron a rescatarlo… o a callarlo?', '0:30 · BUCLE ABIERTO'
        a = dec(NUEVAS[i][0]); return a, NUEVAS[i][1], NUEVAS[i][2]
    x = R[i]; d, voz = RECORTE.get(i, (x['d'], x['voz'])); s = int(max(0, x['t'] - 0.02) * SR); e = int((x['t'] + d + 0.06) * SR)
    if i in INICIO: s = int((x['t'] + INICIO[i][0]) * SR); voz = INICIO[i][1]
    a = V[s:e].copy()
    if i in INICIO: f = int(0.03 * SR); a[:f] *= np.linspace(0, 1, f)
    if i in RECORTE: f = int(0.05 * SR); a[-f:] *= np.linspace(1, 0, f)
    return a, voz, x['b']
pista = [np.zeros(int(0.04 * SR), np.float32)]; t = 0.04; filas = []
for k, i in enumerate(ORDEN):
    if k > 0:
        p = ORDEN[k - 1]
        if isinstance(p, int) and isinstance(i, int) and i == p + 1:
            gap = R[i]['t'] - (R[p]['t'] + R[p]['d']) - 0.04   # pausa original (incluye la tarjeta del logo)
        else:
            gap = 2.4 if p == 'N4b' else (1.0 if i in PAUSA_LARGA else 0.6)   # tras la 17: tarjeta del logo (después del 0:30)
        gap = max(0.12, gap); pista.append(np.zeros(int(gap * SR), np.float32)); t += gap
    a, voz, b = seg(i); filas.append(dict(b=b, t=round(t + 0.02, 2), d=round(len(a) / SR - 0.08, 2), voz=voz, origen=i)); pista.append(a); t += len(a) / SR
voz = np.concatenate(pista)
with wave.open('AUDIO/voz_v6.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(voz, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump(filas, open('frases_tiempos_v6.json', 'w'), ensure_ascii=False, indent=0)
tot = len(voz) / SR
def at(o): return next(f['t'] for f in filas if f['origen'] == o)
m = lambda s: f"{int(s // 60)}:{s % 60:04.1f}"
print('frases', len(filas), 'voz', m(tot), 'mitad', m(tot / 2))
print('marzo', m(at(186)))
print('suscripción (N3)', m(at('N3')), f"({at('N3')/tot:.0%})", '· pregunta final (N4)', m(at('N4')), '· logo tras', m(at(17)))
print('pista abierta (N1)', m(at('N1')), '· revelación ADE (N2)', m(at('N2')), '· Marset', m(at(70)), '· hipótesis eliminar', m(at(90)), '· clímax', m(at(203)))
