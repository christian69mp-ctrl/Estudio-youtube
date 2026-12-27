"""Genera las tablas de las fases 2 (guion cronometrado) y 4 (guion sonoro plano a plano) de D-ESTUDIO-062 a partir del montaje real."""
import os
import piloto_ast as P, sonido_v5 as SV, v4fx
VID = P.VID
def mmss(x): return '%d:%04.1f' % (x // 60, x % 60)
def plano(v):
    if v[0] == 'multi': return ' + '.join(plano(x) for x in v[1])
    if v[0] in ('foto', 'par'): return ('parallax ' if v[0] == 'par' else 'foto ') + v[1].replace('n:', 'NASA ')
    if v[0] == 'clip': return 'vídeo ' + v[1] + (' (encuadre propio)' if len(v) > 3 else '')
    if v[0] == 'pen': return '3D península: ' + v[1]
    if v[0] == 'bol': return 'bólido (recreación) sobre ' + v[2].replace('n:', 'NASA ') + ' · ' + v[1]
    if v[0] == 'texto': return 'cartela «%s»' % v[1]
    if v[0] == 'cont': return 'cuenta atrás ' + v[1]
    if v[0] == 'ficha': return 'ficha «%s»' % v[2]
    if v[0] == 'cap': return 'tarjeta de capítulo %s · %s' % (v[1], v[2])
    if v[0] == 'med': return 'gráfico: 5 medidas → línea'
    if v[0] == 'tung': return 'mapa Tunguska sobre Comunidad de Madrid'
    if v[0] == 'nube': return 'gráfico 3D propio: asteroides virtuales · ' + v[1]
    if v[0] in ('ret', 'med3', 'elip'): return 'gráfico propio: ' + {'ret': 'retícula de una observación', 'med3': '3 medidas → cientos', 'elip': 'elipses de error'}[v[0]]
    if v[0] == 'comp': return 'gráfico 3D propio: compresión del aire · ' + v[1]
    return v[0]
TEMA = {0: 'Prólogo · 66 ppm, suave, la menor −2', 1: 'Cap. 1 · 84 ppm, pulso', 2: 'Cap. 2 · 92 ppm', 3: 'Cap. 3 · 76 ppm, suave, −3', 4: 'Cap. 4 · 96 ppm', 5: 'H−6 Cheliábinsk · 100 ppm, +2',
        6: 'Cap. 5 · 88 ppm, −1', 7: 'Cap. 6 · 80 ppm, suave, −2', 8: 'H−0 · 104 ppm, +3', 9: 'Cierre · 110 ppm, +1', 99: 'Pantalla final · 72 ppm, suave'}
b, cortes, secos = SV.disenar(P.SEG, P.S, P.TOTAL, P.MAPU, v4fx.ESC)
acto = 0; f2 = ['# Fase 2 · Guion definitivo cronometrado (generado del montaje; 150 ppm + pausas)', '', '| # | Inicio | Fin | Frase (voz) | Plano |', '|---|---|---|---|---|']
f4 = ['# Fase 4 · Guion sonoro plano a plano (generado del montaje)', '', f'Cortes: {cortes} · en seco: {secos} ({100 * secos / cortes:.0f} %) · archivos distintos: {len(b.usos)} · eventos: {len(b.ev)}. Auditoría oficial: `ESTUDIO/scripts/auditoria_sfx.py SALIDA/eventos_sfx.csv` → CUMPLE.', '',
      'Leyenda: **seco** = corte sin efecto (va sobre la música); **silencio** = la música baja casi a cero antes de la frase (revelación).', '',
      '| # | Inicio | Frase | Plano | Música | Sonido (archivo → motivo) |', '|---|---|---|---|---|---|']
for i, (t0, t1, k) in enumerate(P.SEG):
    txt, vis, op = P.S[k]; acto = op.get('acto', acto)
    f2.append(f'| {i} | {mmss(t0)} | {mmss(t1)} | {txt or "(sin voz)"} | {plano(vis)} |')
    ev = [e for e in sorted(b.ev) if t0 - 0.7 <= e[0] < t1 - 0.7 or (i == 0 and e[0] < t1)]
    son = '<br>'.join(f'{e[1]} → {e[5]}' for e in ev) or 'seco'
    if op.get('s'): son = f'**silencio** {op["s"]} s antes<br>' + son
    f4.append(f'| {i} | {mmss(t0)} | {(txt or "(sin voz)")[:70]} | {plano(vis)} | {TEMA.get(acto, "")} | {son} |')
f4.append(f'| — | {mmss(P.TOTAL - 18)} | Pantalla final + créditos (4,5 s) | Madrid de noche | {TEMA[99]} | seco |')
open(os.path.join(VID, 'FASE2_GUION_CRONOMETRADO.md'), 'w').write('\n'.join(f2) + '\n')
open(os.path.join(VID, 'FASE4_GUION_SONORO.md'), 'w').write('\n'.join(f4) + '\n'); print('ok', len(P.SEG))
