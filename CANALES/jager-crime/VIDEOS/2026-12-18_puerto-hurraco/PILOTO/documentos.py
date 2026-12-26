"""Genera PILOTO_03_GUION.md y PILOTO_04_GUION_VISUAL.md a partir de piloto_linea.json (D-ESTUDIO-059, skill guion-visual §3, §4 y §4b)."""
import json, os, re
AQ = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(os.path.join(AQ, 'piloto_linea.json')))
mmss = lambda t: f"{int(t//60)}:{t%60:04.1f}"
# ---------- documento 3
g = ["# PILOTO · Documento 3 · Guion de altísima retención · Puerto Hurraco (D-ESTUDIO-059)",
     "Canal: Historias Prohibidas | Voz: la EXISTENTE (1.816 palabras, voz femenina del canal), reordenada; 0 créditos. Duración: " + mmss(D['total']) + " con la pantalla final de 20 s.",
     "Fuentes: INVESTIGACION.md (cada dato con su etiqueta). Sin jerga en el gancho. Las versiones van atribuidas («según algunas versiones», «según las crónicas»).",
     "",
     "## Cumplimiento de la skill",
     "| Regla | Dónde |", "|---|---|",
     "| Gancho 0-2 s (<10 palabras) | 0:00 «En pocos minutos, nueve personas mueren.» (6 palabras) sobre la calle vacía al atardecer |",
     "| Apuesta y promesa antes del 0:30 / primer dato | 0:03 «Nos vamos de caza… No iban de caza» · 0:24 las dos niñas · promesa explícita a 0:57-1:07 («qué dijo de verdad el tribunal») |",
     "| Giro hacia el 1:30 | 1:22-1:43 «la primera pieza del expediente: una cuenta pendiente que todo el pueblo conocía» + el herido que quedó parapléjico |",
     "| Bloques de 60-90 s con enganche | cada bloque acaba en «pero eso no es lo peor» / «la primera página no es de 1990» / «empezó con humo» / «guarda esa frase» |",
     "| Segundo gancho a mitad | 6:2x «Aquí la historia da un giro que casi nadie recuerda: la segunda historia, la de la televisión» |",
     "| Clímax = respuesta al gancho | 8:0x «La sentencia condena a los dos hermanos. A los que dispararon. No a las hermanas.» (1 s de silencio antes) |",
     "| Cierre ≤20 s con puente | 11:10 pregunta de dos opciones → siguiente expediente → pantalla final (sin despedida) |",
     "| Silencio antes de cada revelación | 0,5-1 s en 9 puntos (marcados abajo) |",
     "| Cambios respecto a la v1 | gancho nuevo con la cifra; fuera el «suscríbete» del 2:26 y el «mándale este vídeo» del 9:00 (relleno); cartelas de capítulo I-V |",
     ""]
for tr in D['tramos']:
    g.append(f"### {mmss(tr['t0'])} · {tr['acto']} — {tr['nota']}")
    for f in tr['frases']:
        g.append(f"- `{mmss(f['t'])}` {f['texto']}")
    g.append("")
open(os.path.join(AQ, '..', 'PILOTO_03_GUION.md'), 'w').write('\n'.join(g))

# ---------- documento 4: reglas de imagen por frase (override por palabras clave) + rotación por acto
# Códigos: CC = foto real Wikimedia Commons con licencia (por confirmar) · MAPA = IGN/PNOA CC BY 4.0 · BANCO = banco con licencia revisado
# DOC = documento recreado del expediente (texto literal con fuente) · CROQUIS = tinta propia · REC = recreación 2,5D (silueta/fuera de plano) sobre foto real
K = [  # (patrón, imagen, capa, texto, animación/énfasis, transición, sonido)
 (r'nueve personas mueren', 'CC/BANCO: calle encalada de La Serena al atardecer, VACÍA', 'REC: sombras de dos hombres con escopeta cruzando la pared (fuera de plano) + viñeta', '9 MUERTOS', 'punch-in 115 % + temblor suave en «mueren»', 'corte seco desde negro', 'golpe grave + campo (grillos) + escopeta lejana'),
 (r'Nos vamos de caza', 'BANCO: escopeta de caza antigua apoyada en una mesa de cocina rural', 'DOC: nota a máquina «Nos vamos de caza» (cita atribuida a sus hermanas)', '«NOS VAMOS DE CAZA»', 'máquina de escribir letra a letra', 'whip', 'teclas + silencio'),
 (r'No iban de caza', 'misma escopeta, contrapicado', 'subrayado en lacre sobre «caza»', 'NO IBAN DE CAZA', 'congelado + tachón lacre', 'corte en el golpe', 'golpe + riser corto'),
 (r'26 de agosto de 1990', 'MAPA: satélite de España → Badajoz → La Serena → Puerto Hurraco', 'pin de lacre + rótulo', '26·08·1990', 'zoom continuo (Ken Burns de mapa)', 'zoom de mapa', 'whoosh largo + ambiente de campo'),
 (r'Está atardeciendo', 'CC: Puerto Hurraco / Benquerencia de la Serena (paisaje real)', 'parallax 2,5D (cielo / casas / primer término)', 'PUERTO HURRACO · BADAJOZ', 'parallax lento', 'L-cut (el campo sigue)', 'ambiente: campanas lejanas, grillos'),
 (r'niñas están entre las víctimas', 'NEGRO', 'una sola línea de texto', 'DOS NIÑAS', 'aparición lenta', 'fundido a negro', 'silencio 0,6 s → nota grave'),
 (r'ingeniero|parapléjico|nunca volvió a caminar', 'BANCO: orla/título universitario enmarcado en una pared encalada (licencia revisada)', 'viñeta + desenfoque de fondo', 'INGENIERO · 1990', 'push-in lento', 'fundido cruzado', 'silencio + piano grave'),
 (r'Cabanillas', 'CROQUIS: árbol de las dos familias a tinta (IZQUIERDO | CABANILLAS), sin fotos', 'línea de lacre entre las dos ramas', 'DOS FAMILIAS', 'ramas que se dibujan', 'match cut', 'pluma + golpe'),
 (r'Emilio y Antonio|Emilio tiene|Antonio, unos', 'DOC: ficha del expediente «EMILIO IZQUIERDO» / «ANTONIO IZQUIERDO» (sin foto: recuadro vacío con «SIN IMAGEN»)', 'clip de papel + sello', 'EMILIO · ANTONIO', 'ficha que entra deslizando', 'whip', 'papel + clic de grapa'),
 (r'Monterrubio', 'MAPA: Monterrubio de la Serena ↔ Puerto Hurraco (IGN, CC BY 4.0)', 'ruta a trazos en lacre + distancia', 'EL PUEBLO DE AL LADO', 'ruta que se dibuja', 'zoom de mapa', 'whoosh + pasos'),
 (r'Castuera', 'MAPA: Puerto Hurraco → Castuera (IGN, CC BY 4.0)', 'ruta de lacre que esquiva el pueblo', 'CASTUERA', 'ruta que se dibuja', 'zoom de mapa', 'motor lejano + whoosh'),
 (r'linchen', 'REC: puerta encalada de noche con luz interior; sombras de vecinos en la pared (fuera de plano)', 'viñeta fuerte', 'MIEDO', 'temblor suave', 'corte seco', 'murmullo de gente + golpe'),
 (r'televisiones privadas', 'BANCO: televisor de 1990 apagado que se enciende (licencia revisada)', 'rótulo «1990 · TELEVISIONES PRIVADAS»', '1990 · TV PRIVADA', 'encendido de tubo + barrido', 'corte en el golpe', 'clic + zumbido de tubo'),
 (r'Dos niñas', 'BANCO: calle de pueblo con dos sillas de enea en la puerta (sin personas)', 'círculo de lacre en la puerta', '', 'push-in lento', 'corte', 'risas lejanas muy bajas (ambiente), corte a silencio'),
 (r'callejón a oscuras', 'REC: callejón encalado en penumbra', 'dos siluetas recortadas al fondo, fuera de foco', '', 'desenfoque → foco', 'J-cut (pasos antes del corte)', 'pasos + carga de escopeta (lejana)'),
 (r'heridas|heridos', 'CROQUIS: plano a tinta de la calle con 12 marcas de lacre', '', '12 HERIDOS', 'contador 0→12', 'match cut', 'golpes rítmicos por marca'),
 (r'forasteros|habían nacido allí', 'CC: calle real del pueblo', 'ficha del expediente: «EMILIO · ANTONIO IZQUIERDO» (sin fotos de cara)', 'NACIDOS ALLÍ', 'ficha que entra deslizando', 'whip', 'papel + whoosh'),
 (r'treinta años antes|tres décadas', 'DOC: línea del tiempo 1961 → 1984 → 1990 sobre papel', 'marcas de lacre que caen', '30 AÑOS', 'línea que se dibuja', 'corte en el golpe', 'pluma rasgando + golpe por fecha'),
 (r'dos mujeres', 'BANCO: dos sillas vacías junto a una ventana con cortina', 'interrogación de lacre', '¿ELLAS?', 'punch-in 110 %', 'corte seco', 'silencio 0,8 s antes + riser'),
 (r'qué dijo de verdad el tribunal', 'DOC: carpeta «SENTENCIA · 1994» cerrada con lacre', '', 'LA SENTENCIA', 'sello de cera que cae', 'match cut', 'golpe de sello'),
 (r'Guardia Civil', 'BANCO: carretera de tierra al anochecer con faros lejanos (época sin identificar → sin coche reconocible)', 'flecha de ruta en lacre', 'GUARDIA CIVIL', 'travelling lateral', 'whip', 'motor lejano + disparo lejano'),
 (r'sierra|monte|campo', 'CC: sierra / dehesa de La Serena (real)', 'parallax', '', 'drone simulado (parallax de capas)', 'L-cut', 'viento + grillos'),
 (r'1961|cuchilladas', 'DOC: recorte recreado «1961» con la frase atribuida («según las crónicas»)', 'subrayado en lacre', '1961', 'congelado + texto', 'fundido a negro', 'silencio 0,8 s antes + golpe'),
 (r'1984|\\barde\\b|incendio|humo|fuego', 'BANCO: interior rural quemado / vigas ennegrecidas (licencia revisada)', 'humo 2,5D + resplandor', '18·10·1984', 'temblor suave + punch-in', 'fundido desde blanco', 'fuego crepitando + golpe'),
 (r'linde|tierras|terreno', 'CC/BANCO: dehesa con muro de piedra seca (linde)', 'línea de lacre que divide la imagen en dos', 'LA LINDE', 'línea que se dibuja', 'match cut', 'viento + pluma'),
 (r'televisi|cámaras|micrófono|España negra|cainita', 'BANCO: televisor de 1990 encendido en un salón (licencia revisada)', 'DOC: titulares recreados SOLO con frases literales de fuentes («España negra», «mito de la España cainita», Público)', 'LA TELE', 'zoom a pantalla + barrido de líneas', 'corte en el golpe', 'estática de TV + murmullo de noticiario'),
 (r'Luciana y Ángela|hermanas Izquierdo|cargado las escopetas|empujado', 'BANCO: dos chales negros sobre una silla (sin personas)', 'subrayado en lacre de «ELLAS»', '¿ELLAS?', 'congelado + texto', 'corte seco', 'silencio 0,8 s + riser'),
 (r'1994|Audiencia|tribunal|juzga|condenas|cárcel|locos', 'DOC: portada recreada con el titular literal de Servimedia «no están locos e irán a la cárcel» + carpeta del juicio', 'subrayado en lacre', 'ENERO 1994', 'máquina de escribir', 'match cut', 'teclas + golpe'),
 (r'No a las hermanas|no fueron condenadas', 'NEGRO → DOC: «CONDENADOS: EMILIO Y ANTONIO»', 'tachón de lacre sobre «LAS HERMANAS»', 'NO A LAS HERMANAS', 'congelado + texto', 'fundido a negro', 'silencio 1 s → golpe grave'),
 (r'psiquiátrico|Mérida', 'CC: Mérida (vista real, sin identificar edificio sanitario)', 'rótulo de lugar', 'MÉRIDA · 2005', 'parallax', 'whip', 'ambiente urbano bajo'),
 (r'prisión|celda|2006|2010', 'BANCO: pasillo de prisión vacío (licencia revisada)', 'fechas en lacre', '2006 · 2010', 'push-in lento', 'fundido a negro', 'puerta metálica + silencio'),
 (r'Lo que consta', 'DOC: hoja «LO QUE CONSTA» con 3 líneas que se tachan/marcan', '', 'LO QUE CONSTA', 'check de lacre por línea', 'corte', 'pluma + golpe por línea'),
 (r'Lo que no consta', 'DOC: hoja «LO QUE NO CONSTA»', 'interrogaciones de lacre', 'LO QUE NO CONSTA', 'aparición por línea', 'corte', 'riser suave'),
 (r'comentarios|te pregunto', 'CROQUIS: la plaza a tinta, vacía', 'texto de pregunta en pantalla', '¿SE PODÍA EVITAR?', 'cursor que parpadea', 'corte', 'música baja'),
 (r'próximo expediente|te dejo aquí', 'PANTALLA FINAL: fondo CC del Pirineo con huecos fijos', '', 'SIGUIENTE EXPEDIENTE', 'entrada del recuadro', 'corte', 'golpe final + cama'),
]
ROT = [  # rotación por defecto para que no se repita el tipo de plano >3 veces seguidas
 ('CC: lugar real (calle, plaza, paisaje de La Serena)', 'parallax 2,5D + rótulo de lugar', 'push-in 110 %', 'L-cut', 'ambiente del lugar'),
 ('DOC: hoja del expediente con la frase clave subrayada', 'recorte de papel + subrayado lacre', 'subrayado animado', 'match cut', 'papel + pluma'),
 ('CROQUIS: tinta del pueblo con flechas', 'flecha / círculo de lacre', 'trazo que se dibuja', 'whip', 'whoosh'),
 ('BANCO: objeto de época (licencia revisada)', 'viñeta + grano', 'punch-in 115 % en la palabra clave', 'corte en el golpe', 'golpe grave'),
]
CARTELA = {'I': 'I · LA TARDE', 'II': 'II · LA PRIMERA PÁGINA', 'III': 'III · LA DETENCIÓN Y LA TELEVISIÓN', 'IV': 'IV · EL JUICIO', 'V': 'V · LA ÚLTIMA PÁGINA'}
h = ["# PILOTO · Documento 4 · Guion visual plano a plano · Puerto Hurraco (D-ESTUDIO-059 §4 y §4b)",
     "Etalonaje: sepia del canal (LUT hp_sepia), lacre protegido, grano y viñeta en todo el vídeo. Subtítulos dinámicos de 2-4 palabras, palabra clave en lacre, abajo, sin tapar los textos. Música por acto a −20 dB bajo la voz, con cortes en el golpe y que desaparece antes de cada revelación.",
     "Códigos de imagen: **CC** = foto real de Wikimedia Commons con licencia (autor y licencia rotulados y en la descripción; [PENDIENTE] de descargar por el 429) · **MAPA** = IGN/PNOA, CC BY 4.0 · **BANCO** = banco con licencia, revisado plano a plano (país y época) · **DOC** = documento recreado con texto literal de una fuente o atribuido · **CROQUIS** = tinta propia · **REC** = recreación 2,5D (silueta o fuera de plano) sobre foto real, rotulada RECREACIÓN. Sin caras ni figuras de bloques.",
     "Cada fila = una interrupción (cambio de plano, punch-in, texto o sonido). Las frases de más de 6 s se parten en dos filas (A/B).",
     "", "| t | voz | imagen | capa | texto (≤5 palabras) | animación / énfasis | transición | sonido |", "|---|---|---|---|---|---|---|---|"]
i = 0; filas = 0; real = 0; prev_im = None; ult = []
for tr in D['tramos']:
    if not tr['frases']:
        n = tr['acto'].split(' ')[0]
        h.append(f"| {mmss(tr['t0'])} | — | CARTELA sobre papel envejecido | pestaña de archivo | {CARTELA.get(n, tr['acto'])} | pestaña que se despliega + cuenta de capítulos | fundido a negro | golpe de sello + riser → silencio |"); filas += 1; continue
    for f in tr['frases']:
        txt = f['texto']; fila = None
        for pat, im, capa, tx, an, trn, so in K:
            if re.search(pat, txt, re.I):
                fila = (im, capa, tx, an, trn, so); break
        if not fila:
            im, capa, an, trn, so = ROT[i % len(ROT)]; i += 1
            pal = [w.strip('.,;:«»¿?¡!') for w in txt.split() if len(w) > 6]
            fila = (im, capa, (pal[0].upper() if pal and re.search(r'\d', txt) else ''), an, trn, so)
        partes = [(f['t'], txt)] if f['d'] <= 6 else [(f['t'], txt[:len(txt)//2] + '…'), (round(f['t'] + f['d']/2, 2), '…' + txt[len(txt)//2:])]
        for k, (t, v) in enumerate(partes):
            im, capa, tx, an, trn, so = fila
            if k == 1:   # segunda mitad: cambio de ángulo obligatorio
                im = im.split(':')[0] + ': otro encuadre del mismo recurso (detalle)'; an = 'punch-in 120 % / cambio de ángulo'; trn = 'corte en el golpe'; tx = ''
            if im == prev_im:                       # dos filas seguidas iguales → se rehace con otro recurso de la rotación
                im, capa, an, trn, so = ROT[i % len(ROT)]; i += 1; tx = ''
                if im == prev_im: im, capa, an, trn, so = ROT[i % len(ROT)]; i += 1
            tipo = im.split(':')[0]
            if len(ult) >= 3 and all(x == tipo for x in ult[-3:]):   # nunca 4 del mismo tipo seguidos
                for _ in range(len(ROT)):
                    cand = ROT[i % len(ROT)]; i += 1
                    if cand[0].split(':')[0] != tipo: im, capa, an, trn, so = cand; tx = ''; break
                tipo = im.split(':')[0]
            ult.append(tipo)
            prev_im = im
            if im.startswith(('CC', 'MAPA', 'BANCO', 'CC/BANCO')): real += 1
            h.append(f"| {mmss(t)} | {v} | {im} | {capa} | {tx} | {an} | {trn} | {so} |"); filas += 1
h += ["", f"**Resumen:** {filas} filas en {mmss(D['total'])} → un cambio cada {D['total']/filas:.1f} s de media (objetivo 3-7 s). Filas con imagen real (CC/MAPA/BANCO): {real} de {filas} ({100*real/filas:.0f} %); objetivo ≥40 %, a confirmar cuando Commons responda.",
      "", "## Riesgos y pendientes", "- [PENDIENTE] Disponibilidad real de fotos CC de Puerto Hurraco, Benquerencia, Monterrubio y La Serena (Commons, ahora con 429). Si faltan, esas filas pasan a BANCO revisado o MAPA IGN.",
      "- [PENDIENTE] Acceso al IGN/PNOA para el zoom desde el satélite (comprobar el host antes de prometerlo).",
      "- Los DOC de prensa solo llevan frases literales con fuente (Servimedia, Público). Nunca titulares inventados.",
      "- Escena de prueba propuesta para la puerta B+: 0:00-0:30 (gancho) y 6:18-6:40 (giro de la televisión)."]
open(os.path.join(AQ, '..', 'PILOTO_04_GUION_VISUAL.md'), 'w').write('\n'.join(h))
print(filas, 'filas ·', real, 'reales')
