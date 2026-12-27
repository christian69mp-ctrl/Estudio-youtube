"""FASE 4 · Guion sonoro plano a plano de Alcasec 2 (D-ESTUDIO-062).
Lee el guion visual aprobado o propuesto (FASE3_GUION_VISUAL.md) y asigna, plano a plano, el sonido motivado por lo que se ve
(o «SECO»), con el tema musical del capítulo y los silencios. Reparte archivos concretos del banco con la regla de variedad
(mismo archivo nunca antes de 90 s y como máximo 3 veces) y escribe FASE4_GUION_SONORO.md con la auditoría.
Uso: python3 fase4.py
"""
import os, re, sys, json
AQUI = os.path.dirname(os.path.abspath(__file__)); VID = os.path.dirname(AQUI)
sys.path.insert(0, os.path.abspath(os.path.join(VID, '../../../../ESTUDIO/herramientas/video/montaje')))
import numpy as np
import sfx_banco as SB

R = json.load(open(os.path.join(VID, 'frases_tiempos.json')))
F3 = open(os.path.join(VID, 'FASE3_GUION_VISUAL.md')).read()

# --- filas del guion visual
FILAS = {}
cap = 'GANCHO'
for ln in F3.splitlines():
    if ln.startswith('## '):
        cap = ln[3:].strip()
    m = re.match(r'^\| (\d+) \| ([\d:]+) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \|$', ln)
    if m:
        FILAS[int(m.group(1))] = dict(t=R[int(m.group(1))]['t'], d=R[int(m.group(1))]['d'], frase=m.group(3), plano=m.group(4), ensena=m.group(5), fuente=m.group(6), cap=cap)

# --- música: un tema por capítulo (con variación si dura más de 2 min)
TEMAS = [(0, 'gancho', 'Gancho: dron grave, latido a 80 bpm, ticks y ostinato'),
         (13, 'tension', 'Cap. 1: tensión a 84 bpm (ostinato, ticks, latido)'),
         (41, 'relato', 'Cap. 2 (2022): relato a 70 bpm, pad y pulsos'),
         (68, 'carcel', 'Cap. 2 (2025): cárcel a 66 bpm, metal grave'),
         (97, 'tension_b', 'Cap. 3: tensión B a 96 bpm (pizzicato y pulsos)'),
         (110, 'revelacion', 'Cap. 3 (revelación): metales, ostinato a 92 bpm'),
         (116, 'gancho_suave', 'Cap. 4: pulso suave a 72 bpm'),
         (132, 'gancho_suave_var', 'Cap. 4 (variación): + ticks y pizzicato'),
         (150, 'tension_c', 'Cap. 4 (dinero): piano y ostinato a 88 bpm'),
         (165, 'suave', 'Cap. 4 (lo que no se sabe): pad suave a 60 bpm'),
         (174, 'revelacion_b', 'Cap. 5: revelación B a 100 bpm, metal y bombo'),
         (192, 'final', 'Cierre: tema final a 76 bpm')]
SILENCIOS = {36: 'silencio 0,8 s antes (negro)', 110: 'silencio 0,8 s antes de la frase de la nota', 174: 'silencio 0,8 s antes del dato', 198: 'música baja al mínimo: rótulo solemne'}


def tema_de(i):
    t = TEMAS[0]
    for x in TEMAS:
        if x[0] <= i: t = x
    return t


# --- reglas de sonido motivado por el plano (orden = prioridad); (patrón, familia, ancla, motivo)
REGLAS = [
    (r'^tarjeta de capítulo|^capítulo \d', 'braam', 'corte', 'apertura de capítulo'),
    (r'sello', 'sello', 'dentro', 'el sello golpea el papel'),
    (r'vibra', 'vibracion', 'dentro', 'el móvil vibra'),
    (r'puerta de celda que se cierra|puerta de celda cerrada', 'puerta_metal', 'dentro', 'puerta metálica'),
    (r'portátil que se cierra', 'tapa', 'dentro', 'la tapa del portátil'),
    (r'candado', 'candado', 'dentro', 'el candado se cierra'),
    (r'bolsa que se cierra', 'cremallera', 'dentro', 'cremallera de la bolsa'),
    (r'carpeta (judicial )?que se cierra|carpeta de expediente que se abre', 'papel', 'dentro', 'la carpeta'),
    (r'mechero|llama', 'chispa', 'dentro', 'chispa del mechero'),
    (r'hilo|ficha|tablero', 'chincheta', 'dentro', 'chincheta o ficha en el corcho'),
    (r'documento|nota|cita', 'papel', 'dentro', 'el papel del documento'),
    (r'contador', 'bips', 'dentro', 'el contador avanza'),
    (r'teclea|escribe letra a letra|cursor|login|línea de texto', 'tecleo', 'dentro', 'tecleo'),
    (r'chat|burbuja|foro|mensaje', 'pop', 'dentro', 'mensaje que entra'),
    (r'billetes', 'billetes', 'dentro', 'billetes que se cuentan'),
    (r'camión', 'motor', 'dentro', 'motor del camión'),
    (r'grúa|grúas', 'motor', 'dentro', 'maquinaria del puerto'),
    (r'barco|portacontenedores|lancha', 'agua', 'dentro', 'agua contra el casco'),
    (r'reloj de arena', 'arena', 'dentro', 'arena que cae'),
    (r'cámara de vigilancia|cámara del puerto', 'obturador', 'dentro', 'servo de la cámara'),
    (r'pasillo de celdas', 'pasos', 'dentro', 'pasos del funcionario'),
    (r'muro|alambre|valla', 'viento', 'dentro', 'viento exterior'),
    (r'escáner|arco de control', 'bips', 'dentro', 'pitido del control'),
    (r'tacha|✖|se apaga|falla|congela', 'glitch', 'dentro', 'fallo o tachado'),
    (r'mapa.*zoom|zoom.*mapa|→ zoom|zoom out', 'whoosh', 'corte', 'movimiento de cámara del mapa'),
    (r'rebobinado', 'succion', 'corte', 'cinta hacia atrás'),
    (r'calendario', 'papel', 'dentro', 'hoja de calendario'),
    (r'icono|iconos|✔', 'clic', 'dentro', 'icono que aparece'),
    (r'escalera', 'riser', 'corte', 'subida'),
    (r'negro', 'impacto', 'corte', 'golpe tras el negro'),
]
GOLPES = {2: 'impacto', 12: 'impacto', 34: 'impacto', 72: 'impacto', 110: 'impacto', 176: 'impacto', 162: 'glitch'}  # momentos de golpe narrativo
SECO_FORZADO = {15, 19, 187, 188, 191, 198}  # lo humano y lo solemne van sin efectos, solo música


def asignar():
    out = {}
    for i, f in sorted(FILAS.items()):
        pl = f['plano'].lower(); ev = []
        if i in SECO_FORZADO:
            out[i] = ev; continue
        if i in GOLPES: ev.append((GOLPES[i], 'corte', 'golpe narrativo'))
        for pat, fam, an, mot in REGLAS:
            if re.search(pat, pl) and not any(e[0] == fam for e in ev):
                ev.append((fam, an, mot))
                if len(ev) >= 2: break
        out[i] = ev
    return out


def planificar():
    ev = asignar(); pl = SB.Planificador(); res = {}
    cortes = len(FILAS) + sum(1 for f in FILAS.values() if f['d'] > 4.6)
    con_corte = [i for i, e in ev.items() if any(x[1] == 'corte' for x in e)]
    lim = int(cortes * 0.48)
    # los sonidos «dentro» del plano no tapan el corte; si los del corte superan el límite, se quitan los de menor peso
    pesos = {'braam': 10, 'impacto': 9, 'glitch': 6, 'succion': 6, 'riser': 5, 'whoosh': 3}
    if len(con_corte) > lim:
        for i in sorted(con_corte, key=lambda k: max(pesos.get(x[0], 1) for x in ev[k] if x[1] == 'corte'))[:len(con_corte) - lim]:
            ev[i] = [x for x in ev[i] if x[1] != 'corte']
    usados = []
    for i in sorted(ev):
        t = FILAS[i]['t']; res[i] = []
        for fam, an, mot in ev[i]:
            tt = t if an == 'corte' else t + 0.35
            n = pl.elige(fam, tt)
            if n:
                res[i].append((n, an, mot)); usados.append((tt, n, an))
    return res, usados, cortes, pl


def mmss(t): return f"{int(t // 60)}:{int(t % 60):02d}"


def escribir():
    res, usados, cortes, pl = planificar()
    from collections import defaultdict
    us = defaultdict(list)
    for t, n, an in usados: us[n].append(t)
    cortes_con = sum(1 for i, e in res.items() if any(x[1] == 'corte' for x in e))
    fams = {SB.familia_de(n) for n in us}
    mal = [n for n, ts in us.items() if len(ts) > SB.MAX_USOS or (len(ts) > 1 and min(np.diff(sorted(ts))) < SB.MIN_INTERVALO)]
    secos = sum(1 for e in res.values() if not e)
    L = ['# Alcasec 2 · FASE 4 · Guion sonoro plano a plano (D-ESTUDIO-062)',
         'Estado: **propuesto a Operaciones, pendiente de OK**. Se basa en la FASE 3 propuesta; si cambia un plano, este documento se regenera (`MONTAJE/fase4.py`).', '',
         '## Criterios',
         '- **Música:** un tema distinto por capítulo, sin bucles audibles; el tema de más de 2 min (capítulo 4) lleva variación a mitad. Los silencios antes de las revelaciones son parte de la música.',
         '- **SFX motivado:** cada efecto sale de lo que se ve (sello, papel, chincheta del tablero, motor del camión, agua del barco, vibración del móvil, puerta metálica, mechero, arena del reloj…). Los de transición (braam, golpe, whoosh, succión) se reservan para aperturas de capítulo, revelaciones y movimientos de mapa.',
         '- **Seco:** lo humano (enfermería, las 28 personas) y lo solemne («nadie ha sido juzgado») van sin efectos, solo música o silencio.',
         f'- **Banco:** el compartido del estudio, `ESTUDIO/SFX_BANCO` (FLAC, síntesis propia, licencia propia), combinado con el propio de este vídeo, `MONTAJE/SFX` (foley específico: vibración del móvil, chincheta, cremallera, tapa de portátil, arena, billetes, motor, agua…). En total hay {sum(len(v) for v in SB.FAMILIAS.values())} sonidos en {len(SB.FAMILIAS)} familias. El planificador prefiere el banco compartido y alterna descriptores.', '',
         '## Auditoría (regla de variedad sonora)',
         f'- SFX distintos usados: **{len(us)}** (mínimo 40) · familias usadas: **{len(fams)}** (mínimo 6)',
         f'- Cortes: {cortes} · cortes con SFX de transición: {cortes_con} · **cortes en seco: {1 - cortes_con / cortes:.0%}** (mínimo 50 %)',
         f'- Planos totalmente secos (sin ningún SFX): {secos} de {len(res)}',
         f'- Archivos que incumplen «nunca antes de 90 s y como mucho 3 veces»: **{len(mal)}** {mal if mal else ""}', '']
    cap = None
    for i in sorted(res):
        f = FILAS[i]
        if f['cap'] != cap:
            cap = f['cap']; L += ['', f'## {cap}', '', '| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |', '|---|---|---|---|---|---|']
        te = tema_de(i); mus = te[1].replace('_var', ' (variación)') if te[0] == i else '↳'
        if i in SILENCIOS: mus = f'{mus} · **{SILENCIOS[i]}**'
        snd = ' + '.join(f"`{os.path.basename(n)}`" + (' (en el corte)' if an == 'corte' else '') for n, an, _ in res[i]) or '**SECO**'
        mot = '; '.join(m for _, _, m in res[i]) or ('lo humano o solemne, sin efecto' if i in SECO_FORZADO else 'corte en seco sobre la música')
        L.append(f"| {i} | {mmss(f['t'])} | {f['plano'][:90]} | {mus} | {snd} | {mot} |")
    L += ['', '## Temas por capítulo', '', '| Desde el plano | Tema | Descripción |', '|---|---|---|']
    L += [f'| {a} ({mmss(FILAS[a]["t"])}) | {b} | {c} |' for a, b, c in TEMAS]
    L += ['', '## Usos por archivo', '', '| Archivo | Familia | Usos | Marcas | Intervalo mínimo |', '|---|---|---|---|---|']
    for n in sorted(us, key=lambda z: (SB.familia_de(z), z)):
        ts = sorted(us[n]); mi = f"{min(np.diff(ts)):.0f} s" if len(ts) > 1 else '—'
        L.append(f"| {n[6:] if n.startswith('BANCO/') else 'MONTAJE/SFX/' + n + '.wav'} | {SB.familia_de(n)} | {len(ts)} | {' · '.join(mmss(t) for t in ts)} | {mi} |")
    # hoja de eventos y auditoría oficial del estudio (ESTUDIO/scripts/auditoria_sfx.py)
    import csv, subprocess
    ev_csv = os.path.join(AQUI, 'eventos_sfx.csv')
    with open(ev_csv, 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['t_segundos', 'archivo', 'familia'])
        for t, n, an in sorted(usados):
            w.writerow([f'{t:.2f}', n[6:] if n.startswith('BANCO/') else f'MONTAJE/SFX/{n}.wav', '' if n.startswith('BANCO/') else SB.familia_de(n)])
    aud = subprocess.run([sys.executable, os.path.abspath(os.path.join(VID, '../../../../ESTUDIO/scripts/auditoria_sfx.py')), ev_csv], capture_output=True, text=True)
    L[L.index('## Auditoría (regla de variedad sonora)') + 1:L.index('## Auditoría (regla de variedad sonora)') + 1] = [
        f'- **Auditoría oficial** (`ESTUDIO/scripts/auditoria_sfx.py MONTAJE/eventos_sfx.csv`): código {aud.returncode} → **{"CUMPLE" if aud.returncode == 0 else "NO CUMPLE"}**',
        f'- Banco compartido `ESTUDIO/SFX_BANCO`: {sum(1 for n in us if n.startswith("BANCO/"))} archivos usados; banco propio `MONTAJE/SFX`: {sum(1 for n in us if not n.startswith("BANCO/"))}. Las parejas parecidas del banco (whoosh_grave 02/03, whoosh_aire 05/06, impacto_cine 01/05, latido 01/02 y 04/05) se bloquean juntas durante 90 s.']
    L += ['', '## Salida de la auditoría oficial', '', '```', aud.stdout.strip()[-3000:], '```']
    open(os.path.join(VID, 'FASE4_GUION_SONORO.md'), 'w').write('\n'.join(L) + '\n')
    print('auditoria', aud.returncode)
    print('SFX', len(us), 'familias', len(fams), 'seco', f'{1 - cortes_con / cortes:.0%}', 'planos secos', secos, 'incumplen', mal)


if __name__ == '__main__':
    escribir()
