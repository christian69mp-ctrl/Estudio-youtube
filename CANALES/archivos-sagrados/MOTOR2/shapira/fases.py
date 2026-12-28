"""Genera los documentos revisables de las fases 3 (guion visual motivado) y 4 (guion sonoro plano a plano) a partir de
plan.py y de las mismas reglas que usan render.py y montar.py (lo que se aprueba es exactamente lo que se renderiza).
uso: python3 fases.py → VIDEOS/2026-12-28_pergamino-shapira/05_FASE3_GUION_VISUAL.md y 06_FASE4_GUION_SONORO.md + CREDITOS_IMAGEN.txt"""
import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan as PL, render as R

V = '/home/user/Estudio-youtube/CANALES/archivos-sagrados/VIDEOS/2026-12-28_pergamino-shapira'
J = '/tmp/claude-0/s/239389360154/scratchpad/shap'

# qué se ve en cada imagen (descripción real del archivo) y su tipo
QUE = {
    'Auguste_Mariette': 'Retrato fotográfico de Auguste Mariette (s. XIX, dominio público)', 'p5767708.jpg': 'El Louvre hoy (Pixabay)',
    PL.MASK: 'Máscara funeraria de oro atribuida a Jaemuaset (Louvre, N 2291), recortada sobre fondo oscuro', PL.MASK2: 'La misma máscara, encuadre recortado (Louvre)',
    PL.TESORO: 'Joyas y objetos del enterramiento «de Jaemuaset» hallados por Mariette en el Serapeo (Louvre)', PL.PECT1: 'Pectoral del Serapeo (Louvre, E 68)',
    PL.PECT2: 'Pectoral de halcón del Serapeo (Louvre, E 2988)', PL.AMUL: 'Amuleto de halcón con cabeza de carnero (Louvre, E 80)',
    PL.SHABTI: 'Shabti con el nombre de Jaemuaset, hijo de Ramsés II', PL.SER12: 'Galería subterránea del Serapeo (foto actual)', PL.SER15: 'Galería del Serapeo con nichos',
    PL.SER18: 'Nicho con sarcófago de granito en el Serapeo', PL.SER19: 'Sarcófago abierto del Serapeo', PL.SER6: 'Pasillo del Serapeo, luz baja', PL.SERSARC: 'Sarcófago de granito sin tapa, Serapeo',
    PL.SER9: 'Galería del Serapeo (perspectiva larga)', PL.SER11: 'Interior del Serapeo, sarcófago en nicho', PL.SERGATE: 'Entrada/fachada del Serapeo',
    PL.G1856: 'Grabado de las Grandes Galerías del Serapeo (1856, dominio público)', PL.RHONE: 'Plano del Serapeo de A. Rhoné (s. XIX, dominio público)',
    PL.OVMAP: 'Plano general del Serapeo (dominio público)', PL.STONES: 'Grabado: piedras apiladas sobre un sarcófago del Serapeo (dominio público)',
    PL.TOMBG: 'Lámina: shabtis y joyas de la tumba aislada G del Serapeo (dominio público)', PL.DIAG: 'Diagrama de una tumba aislada del Serapeo (CC)',
    PL.APIS: 'Estatua del toro Apis (Louvre)', PL.PROC: '«La procesión del buey Apis», F. A. Bridgman (1879)', PL.APISMOM: 'Relieve del Louvre: traslado de la momia de Apis',
    PL.ESFINGE: 'Esfinge de Saqqara (Louvre, de la avenida de Mariette)', PL.ESFINGES: 'Fila de esfinges del Serapeo en el Louvre', PL.SAQ1: 'Saqqara: patio de Djoser al atardecer (Pixabay)',
    PL.SAQ2: 'Pirámide escalonada de Djoser, Saqqara (Pixabay)', PL.SAQ3: 'Complejo de Djoser, Saqqara (Pixabay)', PL.SAQPD: 'Ruinas de Saqqara (Pixabay)',
    PL.ROBERTS: 'Entrada del complejo de Djoser, Saqqara (Pixabay)', PL.BEIT: 'Relieve de Beit el-Wali: Ramsés II con sus hijos en carro', PL.DAPUR: 'Relieve: asedio de Dapur por Ramsés II (dominio público)',
    PL.R2BM: 'Ramsés II, estatua (Menfis, Pixabay)', PL.R2LUX: 'Ramsés II, estatua de pie en Menfis (Pixabay)', PL.R2HEAD: 'Rostro del coloso de Ramsés II en Menfis (Pixabay)',
    PL.R2TUYA: 'Coloso yacente de Ramsés II en Menfis (Pixabay)', PL.ABY15: 'Relieve de Ramsés II, Abydos', PL.ABY16: 'Relieve de Ramsés II, Abydos (otro panel)', PL.CART: 'Cartelas reales de Ramsés II, Abydos',
    PL.JEROG: 'Relieve de una mastaba de Saqqara (Pixabay)', PL.STELAE: 'Estelas privadas del Serapeo (Louvre)', PL.KARNAK: 'Cabeza del coloso de Ramsés II en Menfis (Pixabay)',
    PL.PL3: 'Lámina: escenas de la tumba aislada D del Serapeo (dominio público)', PL.PL8: 'Lámina: escena de la tumba aislada G del Serapeo (dominio público)',
    PL.SAQA: 'Pirámide de Djoser con andamios de restauración (Pixabay)', PL.SAQB: 'Pirámide de Djoser, otro ángulo (Pixabay)', PL.SAQC: 'Pirámide de Djoser con rocas en primer plano (Pixabay)',
    PL.SAQD: 'Pirámide de Djoser, cielo limpio (Pixabay)', PL.SENET: 'Tablero de senet de museo (pendiente)', 'All_Gizah_Pyramids.jpg': 'Pirámides de Guiza, obra de Keops y sus sucesores (Pixabay)',
    'Canopic_jars.jpg': 'Vasos canopos de museo (pendiente)',
}


def que_se_ve(img):
    if img.startswith('MAPA:'): return {'saqqara_zoom': 'Mapa propio: zoom Egipto → Menfis → Saqqara Sur (zona aproximada)', 'menfis': 'Mapa propio: Menfis y su necrópolis', 'piramides': 'Mapa propio: Guiza, Abusir y Saqqara (Djoser, Unas, Userkaf)', 'egipto_kv5': 'Mapa propio: de Saqqara al Valle de los Reyes (KV5)'}.get(img[5:], img)
    if img.startswith('ESQ:'): return ['Esquema: boca del pozo en superficie', 'Esquema: el pozo baja 11 m con regla de profundidad', 'Esquema: cámara 1 con los dos sarcófagos de granito rosa',
                                       'Esquema: cámara 2 sellada con sarcófago y canopos', 'Esquema: los 2 sarcófagos con su nombre, marcados'][int(img[4:])]
    if img.startswith('DOC:'): return 'Documento de archivo: ' + R.DOCS[img[4:]][0]
    if img.startswith('CARD'): return 'Tarjeta de capítulo: ' + img.split(':', 1)[1]
    return {'NEGRO': 'Negro (pausa antes de la revelación)', 'LOGO': 'Logo original del canal', 'FINAL': 'Tarjeta final', 'CREDITOS': 'Rótulo de créditos de imagen'}.get(img, QUE.get(img, img))


def motivo(sub, img, txt):
    s = sub.lower()
    if img.startswith('CARD'): return 'Reenganche: capítulo nuevo + cambio de música'
    if img == 'NEGRO': return 'Silencio visual: la frase es una revelación y necesita aire'
    if img in ('LOGO', 'FINAL', 'CREDITOS'): return 'Marca del canal / créditos (regla de créditos)'
    if img.startswith('MAPA:'): return 'La frase sitúa un lugar: se enseña en el mapa'
    if img.startswith('ESQ:'): return 'La frase describe el pozo o las cámaras de 2026: no hay foto con licencia, se explica con un esquema'
    if img.startswith('DOC:'): return 'La frase cita un texto: se enseña el texto (paráfrasis marcada)'
    if img in (PL.MASK, PL.MASK2) and ('máscara' in s or 'oro' in s or 'momia' in s or 'él' in s or 'nombre' in s or 'hombre' in s): return 'La frase habla de la «momia» con máscara: se ve la máscara real'
    if img in (PL.MASK, PL.MASK2) and 'egiptólogos' in s: return 'Cierre en bucle: vuelve la imagen del gancho (la máscara de 1852)'
    if img == PL.SENET: return 'El cuento narra una partida de senet: se ve un tablero real de senet de museo'
    if 'Canopic' in img: return 'La frase nombra los vasos canopos: se ven canopos reales de museo'
    if img == PL.APISMOM and 'resina' in s: return 'La frase revela que era un toro momificado: relieve del traslado de una momia de Apis'
    if img in (PL.APIS, PL.PROC, PL.APISMOM, PL.PL3) and ('toro' in s or 'apis' in s or 'ptah' in s or 'negro' in s or 'embalsam' in s): return 'La frase habla del toro Apis: se ve el Apis'
    if img in (PL.SHABTI,) : return 'La frase habla del propio Jaemuaset: su shabti es la pieza con su nombre'
    if 'Serapeum' in img or img in (PL.G1856, PL.STONES, PL.TOMBG, PL.DIAG, PL.RHONE, PL.OVMAP, PL.SERSARC, PL.SER9, PL.SER11, PL.PL8): return 'La frase ocurre en el Serapeo (o en sus galerías): se ve el Serapeo'
    if img in (PL.SAQ1, PL.SAQ2, PL.SAQ3, PL.SAQPD, PL.ROBERTS, PL.SAQA, PL.SAQB, PL.SAQC, PL.SAQD): return 'La frase ocurre en Saqqara o habla de sus pirámides: lugar exacto'
    if img in (PL.R2BM, PL.R2LUX, PL.R2HEAD, PL.R2TUYA, PL.KARNAK): return 'La frase habla de Ramsés II o de Menfis: su coloso en Menfis'
    if img in (PL.CART, PL.ABY15, PL.ABY16, PL.STELAE, PL.JEROG): return 'La frase habla de nombres o inscripciones: se ve piedra inscrita de la época'
    if img in (PL.PECT1, PL.PECT2, PL.AMUL, PL.TESORO): return 'La frase habla de las joyas o los amuletos: se ven las joyas reales del Serapeo'
    if img in (PL.BEIT, PL.DAPUR): return 'La frase habla de sus campañas de niño: el relieve donde aparece'
    if img in (PL.ESFINGE, PL.ESFINGES): return 'La frase habla de la avenida de esfinges: esfinges reales de esa avenida'
    if 'Gizah' in img: return 'La frase habla de la época de Keops: sus pirámides'
    return 'Ilustra la frase con material del mismo lugar o época'


def archivo_usado(nombre):
    """('commons', nombre saneado) o ('pix', archivo) de la imagen que de verdad sale en pantalla"""
    import plan2 as P2
    sa = re.sub(r'[^A-Za-z0-9._-]', '_', nombre)[:90]
    if R.resolver(nombre, _sin_alt=True) is not None:
        if nombre.startswith(('met_', 'aic_', 'cma_', 'loc_')): return ('cc0', nombre)
        if nombre.startswith('p') and os.path.exists(f'{J}/pix/{nombre}'): return ('pix', nombre)
        if os.path.exists(f'{R.IMG}/{sa}') or any(f.startswith(sa[:40]) for f in os.listdir(R.IMG)): return ('commons', sa)
        return ('pix', PL.SUST.get(nombre))
    alt = P2.ALT_FALTA.get(nombre)
    return archivo_usado(alt[0]) if alt else None


def creditos():
    import plan2 as P2
    d = json.load(open(f'{J}/imagenes.json')); san = lambda t: re.sub(r'[^A-Za-z0-9._-]', '_', t.split(':', 1)[1])[:90]
    usados = set()
    for cap in P2.PLAN2:
        for p in R.expandir(cap):
            img = p['img']
            if img.startswith('EXPLOSION:'): img = P2.G1856
            elif img.startswith('ARENA:'): img = P2.ESFINGE
            if not R.es_real(img): continue
            u = archivo_usado(img)
            if u: usados.add(u)
    com = {f for k, f in usados if k == 'commons'}; pix = {f for k, f in usados if k == 'pix'}
    if 'DIAG_ES.png' in com: com.discard('DIAG_ES.png'); com.add(re.sub(r'[^A-Za-z0-9._-]', '_', PL.DIAG)[:90])
    lin = ['CRÉDITOS DE IMAGEN · Creyeron encontrar al hijo de RAMSÉS II… y era un toro', '', 'Wikimedia Commons:']
    for k, v in d.items():
        if any(san(k).startswith(f[:40]) for f in com):
            extra = ' (leyenda traducida al español por Archivos Sagrados)' if 'Diagram_of_Isolated_Tomb' in k else ''
            lin.append(f"· {k.split(':', 1)[1]} — {re.sub('<[^>]+>', '', v['artist']).split('<')[0].strip() or 'ver Wikimedia Commons'} — {v['lic']}{extra}")
    cc = json.load(open(f'{J}/cc0/meta.json')); cc0 = sorted(f for k, f in usados if k == 'cc0')
    lin += ['', 'Museos y archivos en dominio público / CC0:']
    for f in cc0:
        m = cc.get(f, {}); lin.append(f"· {m.get('titulo', f)}{(' (' + m['fecha'] + ')') if m.get('fecha') else ''} — {m.get('credito', '')} — {m.get('url', '')}")
    lin += ['', 'Pixabay (Licencia de Pixabay):']
    for x in json.load(open(f'{J}/pix/pix_meta.json')):
        if x['f'] in pix: lin.append(f"· {x['tags'][:60]} — {x['user']} — {x['page']}")
    lin += ['', 'Locución: voz sintética (ElevenLabs).', 'Mapas, esquema del pozo, líneas de tiempo, tipografía animada, música y diseño sonoro: Archivos Sagrados (elaboración propia).']
    open(f'{V}/CREDITOS_IMAGEN.txt', 'w').write('\n'.join(dict.fromkeys(lin)) + '\n')
    return len(com), len(cc0), len(pix)


def sustitutos_md():
    import plan2 as P2
    L = ['# Planos con imagen sustituta · piloto Jaemuaset (con voz)', '',
         'Wikimedia Commons volvió a bloquear las descargas (429, política de robots) tras bajar 8 de las 31 imágenes pedidas. En lugar de esperar, cada imagen que falta usa la mejor alternativa real disponible; nunca relleno genérico sin relación. Lista para Operaciones:', '',
         '| imagen prevista | sustituto en pantalla | rótulo | motivo | planos |', '|---|---|---|---|---|']
    from collections import Counter
    n = Counter()
    for cap in P2.PLAN2:
        for p in R.expandir(cap):
            img = P2.G1856 if p['img'].startswith('EXPLOSION:') else (P2.ESFINGE if p['img'].startswith('ARENA:') else p['img'])
            if R.es_real(img) and R.sustituido(img): n[img] += 1
    for img, k in n.most_common():
        alt, rot, mot = P2.ALT_FALTA[img]
        L.append(f'| {img[:60]} | {alt} | {"se mantiene" if rot else "se quita"} | {mot} | {k} |')
    L += ['', f'Total: {sum(n.values())} planos con sustituto, {len(n)} imágenes distintas. Si Christian sube las originales a Drive, se cambian sin tocar nada más.']
    open(f'{V}/SUSTITUTOS_IMAGEN.md', 'w').write('\n'.join(L) + '\n'); return sum(n.values()), len(n)


def disponible(img):
    if img.startswith(('MAPA', 'ESQ', 'DOC', 'CARD', 'NEGRO', 'LOGO', 'FINAL', 'CREDITOS', 'LINEA')): return 'generado'
    if img.startswith('EXPLOSION:'): return 'generado sobre ' + disponible(getattr(PL, img[10:].upper(), img[10:]))
    if img.startswith('ARENA:'): return 'generado sobre ' + disponible(PL.ESFINGE)
    return 'en disco' if R.resolver(img) is not None else 'DESCARGA MANUAL'


def fase3():
    import plan2 as P2
    t = 0.0; L = ['# FASE 3 · Guion visual motivado · v2 (revisión de Operaciones, 27/12) · piloto Jaemuaset', '',
                  'Cambios respecto a la v1: intención editorial escrita a mano en cada frase (qué tiene que sentir o entender el espectador y por qué esa imagen); 1-2 planos por frase elegidos a mano con imagen o escala distintas; nunca 3 planos seguidos de la misma imagen (máximo 2 encuadres); Pixabay solo cuando la frase habla del lugar; recursos nuevos: recreación de la explosión (2,5D, polvo, cascotes, destello, temblor), la arena que descubre la esfinge, retrato de Mariette, líneas de tiempo propias y mapa de Saqqara con el Serapeo.', '',
                  '| t | frase | plano(s): qué se ve | intención editorial | disponible |', '|---|---|---|---|---|']
    pend = set(); disco = 0; tot = 0
    for cap in P2.PLAN2:
        L.append(f'| **{cap}** | | | | |')
        for e in P2.PLAN2[cap]:
            ps = [p for p in R.expandir(cap)]
            planos = ' → '.join(f"{que_se_ve(img)} [{mov}{(' · «' + txt + '»') if txt else ''}]" for img, mov, txt in e['planos'])
            disp = ' / '.join(disponible(img) for img, _, _ in e['planos'])
            for img, _, _ in e['planos']:
                tot += 1; dd = disponible(img)
                if 'DESCARGA' in dd: pend.add(img)
                else: disco += 1
            d = (2.6 if e['planos'][0][0].startswith('CARD') else 1.6 if e['planos'][0][0] == 'LOGO' else 4.5 if e['planos'][0][0] == 'CREDITOS' else 3.2 if e['planos'][0][0] == 'FINAL' else PL.dur(e['sub'], e['sfx']))
            L.append(f"| {int(t // 60)}:{int(t % 60):02d} | {e['sub']} | {planos} | {e['intencion']} | {disp} |"); t += d
    L += ['', f'Duración: {int(t // 60)}:{int(t % 60):02d} · planos con imagen ya disponible (en disco o generada): {disco} de {tot}',
          f'Imágenes que dependen de la descarga manual de Christian ({len(pend)}):'] + [f'- {x}' for x in sorted(pend)]
    open(f'{V}/05_FASE3_GUION_VISUAL.md', 'w').write('\n'.join(L) + '\n')
    print(L[-len(pend) - 2])


def fase4():
    import montar as M
    B = M.banco(); usos = {k: [] for k in B}; t = 0.0; filas = []; cortes = 0; consfx = 0
    temas = {'PROLOGO': 'dron frigio + pulso + braam', 'CAP1': 'La menor · pad + arpa', 'CAP2': 'Fa mayor · pad + campanas', 'CAP3': 'Mi frigio · dron + susurro + arpa lenta',
             'CAP4': 'Do menor · cuerdas + ostinato + pulso', 'CAP5': 'Sol suspendido · pad + tic + dron', 'CIERRE': 'Re menor → mayor · pad + campanas'}
    planos = []
    import plan2 as P2
    for cap in P2.PLAN2:
        for p in R.expandir(cap): planos.append((cap, t, p)); t += round(p['d'] * 30) / 30
    ev = []
    for cap, t0, p in planos:
        for k in p['sfx'].split('+'):
            if k not in ('', 'none', 'silence'): ev.append((t0, k, p['img']))
    asign, usos = M.asignar(ev, len(planos), B); por_t = {}
    for t1, n, k, img, mot in asign: por_t.setdefault(round(t1, 3), []).append(n or f'seco ({mot})')
    MOT = {'whoosh': 'cambio de lugar o de plano', 'impacto': 'dato o revelación en pantalla', 'reverse': 'entrada de capítulo', 'braam': 'golpe dramático', 'riser': 'tensión antes del giro', 'foley': 'sonido de lo que se ve'}
    for cap, t0, p in planos:
        cortes += 1; sonidos = list(por_t.get(round(t0, 3), []))
        if 'silence' in p['sfx']: sonidos.insert(0, 'SILENCIO 0,6 s (música fuera)')
        fam0 = next((B[x][0] for x in sonidos if x in B), '')
        filas.append(f"| {int(t0 // 60)}:{int(t0 % 60):02d} | {cap} | {que_se_ve(p['img'])[:60]} | {' + '.join(sonidos) or 'seco'} | {MOT.get(fam0, '')} | {temas[cap]} |")
    con = sum(len(v) for v in usos.values()) + 1   # + sintonía del logo
    L = ['# FASE 4 · Guion sonoro plano a plano (D-ESTUDIO-062) · piloto Jaemuaset', '',
         'Reglas: banco propio de 46 SFX (6 familias); el mismo archivo nunca antes de 90 s y como mucho 3 veces; ≥ 50 % de cortes en seco; foley ligado a la imagen; un tema musical distinto por capítulo con variación cada 60 s. Generado con las mismas funciones que montar.py.',
         f'Resumen: {cortes} cortes · {con} con sonido ({100 * con / cortes:.0f} %) · en seco {cortes - con} · archivos distintos {sum(1 for v in usos.values() if v)} de {len(B)}', '',
         '| t | capítulo | imagen | sonido (archivo del banco o seco) | motivo | música |', '|---|---|---|---|---|---|'] + filas
    L += ['', '## Auditoría', '| archivo | usos | marcas | intervalo mínimo |', '|---|---|---|---|']
    ok = True
    for k, v in sorted(usos.items()):
        if not v: continue
        mi = min((b - a for a, b in zip(v, v[1:])), default=None); ok &= (len(v) <= 3 and (mi is None or mi >= 90))
        L.append(f"| {k} | {len(v)} | {', '.join(f'{int(x // 60)}:{int(x % 60):02d}' for x in v)} | {'—' if mi is None else f'{mi:.0f} s'} |")
    L.append(f"\nRegla 2: {'CUMPLE' if ok else 'NO CUMPLE'} · Regla 3 (≥ 50 % en seco): {'CUMPLE' if con <= cortes * 0.5 else 'NO CUMPLE'}")
    L.append('\nCuando esté en main ESTUDIO/SFX_BANCO, se amplía el banco con él para tener más variantes libres y menos cortes secos forzados.')
    open(f'{V}/06_FASE4_GUION_SONORO.md', 'w').write('\n'.join(L) + '\n')
    print(L[3])


if __name__ == '__main__':
    creditos(); fase3(); fase4(); print('ok')
