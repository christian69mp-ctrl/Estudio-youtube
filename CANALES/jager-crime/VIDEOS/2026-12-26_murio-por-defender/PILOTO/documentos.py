"""Genera PILOTO_03_GUION.md y PILOTO_04_GUION_VISUAL.md desde guion.py (D-ESTUDIO-059, skill guion-visual §3, §4 y §4b).
Tiempos estimados a 2,45 palabras/s (voz de ElevenLabs del canal) + 0,3 s entre frases; se recalculan con la voz real."""
import os, re, sys
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
from guion import G
WPS, PAUSA, CART, FINAL = 2.45, 0.3, 3.0, 20.0
mmss = lambda t: f"{int(t//60)}:{t%60:04.1f}"
CARTELA = {'I': 'I · LA MADRUGADA', 'II': 'II · EL MONOPATÍN', 'III': 'III · EL PROFESOR', 'IV': 'IV · EL MITO DE LOS 38', 'V': 'V · EL PRECIO'}

# ---- línea de tiempo
t = 0.0; L = []          # (t, d, tipo, texto, acto)
for acto, nota, fs in G:
    for f in fs:
        if isinstance(f, tuple) and f[0] == 'S': L.append((t, f[1], 'S', f'[silencio {f[1]:.1f} s]', acto)); t += f[1]
        elif isinstance(f, tuple) and f[0] == 'L': L.append((t, f[1], 'L', 'LOGO', acto)); t += f[1]
        elif isinstance(f, tuple) and f[0] == 'C': L.append((t, CART, 'C', CARTELA[f[1]], acto)); t += CART
        else:
            d = len(f.split()) / WPS + PAUSA; L.append((t, d, 'F', f, acto)); t += d
L.append((t, FINAL, 'E', 'PANTALLA FINAL', 'V · EL PRECIO')); TOTAL = t + FINAL
pal = sum(len(x[3].split()) for x in L if x[2] == 'F')

# ---- documento 3
CAR = sum(len(x[3]) for x in L if x[2]=='F')
g = ["# PILOTO · Documento 3 · Guion de altísima retención · «Murió por defender a una desconocida» (D-ESTUDIO-059)",
     f"Canal: Historias Prohibidas | 26/12/2026 | Estado: para aprobar por Operaciones. Voz NUEVA: {pal} palabras (unos {CAR:,} caracteres ≈ el mismo número de créditos de ElevenLabs), **solo con el OK directo de Christian**.".replace('{:,}'.format(CAR), '{:,}'.format(CAR).replace(',', '.')),
     f"Duración estimada: {mmss(TOTAL)} (a {WPS} palabras/s, con 5 cartelas y pantalla final de 20 s). Cada dato sale de INVESTIGACION.md; lo [PENDIENTE] no se dice.",
     "", "## Normas del caso, comprobadas frase a frase",
     "- Presunción de inocencia: «investigados» siempre; ni nombres ni caras de los investigados; el acusado de Neira no se nombra (nunca fue juzgado).",
     "- Ningún dato de la camarera. Ningún detalle de la agresión ni de las heridas («lo apuñalan», nada más).",
     "- Neira: «casi le cuesta la vida»; no se afirma relación entre la agresión y su muerte.",
     "- Fuera, por no estar contrastado: «por la espalda», la edad de 42, la profesión, «pidió ayuda a la policía», la versión de los «tocamientos».",
     "", "## Cumplimiento de la skill",
     "| Regla | Dónde |", "|---|---|",
     "| Gancho 0-2 s (<10 palabras) | 0:00 «Se metió a defender a una desconocida.» (6 palabras) + 0:02 «Y no volvió a casa.» |",
     "| Apuesta y promesa antes del 0:30 | «no es el primero» (~0:25) + promesa explícita: «lo que pasa de verdad cuando alguien pide ayuda… está mal contado» (~0:35) |",
     "| Giro hacia el 1:30 | «Se quedó. Podía haberse ido… que la mayoría se habría ido. Guarda esa idea» (siembra el giro final) |",
     "| Bloques de 60-90 s con enganche | cada capítulo cierra con pregunta o puente: «¿por qué él sí?», «también tiene un precio», «¿qué hacían los demás?», «la parte que duele» |",
     "| Segundo gancho a mitad | Capítulo IV: «Pero aquí viene el giro» → «la historia de los 38 testigos no era verdad» → 9 de cada 10 |",
     "| Clímax = respuesta al gancho | V: por qué los conocemos (acabaron mal) y a quién protegieron: «no estuvo solo» |",
     "| Cierre ≤20 s con puente | pregunta de dos opciones («¿Te habrías metido? Sí o no») → siguiente expediente → pantalla final, sin despedida |",
     "| Silencio antes de cada revelación | 0,6-1 s en 7 puntos (marcados abajo) |",
     "| Recapitulación | final del capítulo II (para quien llega tarde) |",
     ""]
for acto, nota, fs in G:
    g.append(f"### {acto} — {nota}")
    for x in L:
        if x[4] == acto and x[2] in 'FS': g.append(f"- `{mmss(x[0])}` {x[3] if x[2]=='F' else '*' + x[3] + '*'}")
    g.append("")
g.append(f"**Total: {pal} palabras · {mmss(TOTAL)}.**")
open(os.path.join(AQ, '..', 'PILOTO_03_GUION.md'), 'w').write('\n'.join(g) + '\n')

# ---- documento 4
# Tipos REALES: CC (Wikimedia Commons con licencia) · MAPA (OpenStreetMap, ODbL) · BANCO (banco con licencia, revisado plano a plano, país y época) · DOCR (captura de documento oficial público: BOE, valencia.es)
# NO reales: DOC (documento recreado con texto literal de fuente) · GRAF (gráfico propio con datos del estudio) · CROQUIS (tinta propia) · REC (recreación 2,5D SIN personas sobre foto real, rotulada RECREACIÓN) · NEGRO
K = [
 (r'Se metió a defender', 'BANCO: terraza de bar de ciudad española de madrugada, cerrada, sillas apiladas, VACÍA', 'REC: una silla volcada bajo la farola (2,5D) + viñeta', 'UNA DESCONOCIDA', 'punch-in 115 % en «desconocida»', 'corte seco desde negro', 'golpe grave + ambiente nocturno urbano'),
 (r'no volvió a casa', 'NEGRO', 'una sola línea', 'NO VOLVIÓ', 'aparición lenta', 'fundido a negro', 'silencio 0,4 s → nota grave'),
 (r'Madrugada del 6|6 de diciembre de 2026', 'MAPA: España → València → Cánovas (OpenStreetMap)', 'pin de lacre + rótulo', '06·12·2026', 'zoom continuo de mapa', 'zoom de mapa', 'whoosh largo + ciudad de noche'),
 (r'casi las tres|tres de la madrugada', 'BANCO: reloj de calle / farola de Valencia de noche', 'rótulo horario', '03:00', 'push-in lento', 'L-cut', 'ciudad lejana, un coche'),
 (r'Cánovas|Joaquín Costa|zonas de copas', 'CC: calle Joaquín Costa / plaza de Cánovas, València (Commons, foto real)', 'parallax 2,5D + rótulo de lugar', 'CÁNOVAS · VALÈNCIA', 'parallax lento', 'L-cut', 'ambiente de calle nocturna'),
 (r'camarera', 'BANCO: puerta de bar con la persiana a medio bajar, de noche (sin personas)', 'círculo de lacre en la puerta', '', 'push-in lento', 'corte', 'música baja, se apaga'),
 (r'43 años|Se llama José Vicente|No la conoce', 'DOC: ficha del expediente «JOSÉ VICENTE · 43 AÑOS» con recuadro «SIN IMAGEN» (respeto a la familia)', 'clip de papel + sello', 'JOSÉ VICENTE · 43', 'ficha que entra deslizando', 'whip', 'papel + clic de grapa'),
 (r'decide no seguir andando|Interviene', 'REC: acera mojada de noche, unos pasos que se detienen (solo sombra en el suelo)', 'sombra 2,5D', '', 'desenfoque → foco', 'J-cut (pasos antes del corte)', 'pasos que se paran'),
 (r'lo apuñalan', 'NEGRO', '', '', 'corte a negro', 'corte seco', 'silencio total 0,5 s'),
 (r'No sobrevive|no sobrevive', 'BANCO: farola encendida en una calle vacía, plano fijo', 'viñeta fuerte', '', 'plano fijo, sin movimiento', 'fundido cruzado', 'tono grave sostenido'),
 (r'no es el primero', 'DOC: tres carpetas sobre la mesa: VALÈNCIA 2026 · LONDRES 2017 · MAJADAHONDA 2008', 'sello de lacre en cada carpeta', 'NO ES EL PRIMERO', 'carpetas que caen una a una', 'match cut', 'tres golpes de sello'),
 (r'otros españoles', 'MAPA: España (OpenStreetMap) con tres pines de lacre', '', 'TRES ESPAÑOLES', 'pines que caen', 'zoom de mapa', 'golpe por pin'),
 (r'monopatín', 'BANCO: monopatín en el suelo de una calle mojada de noche, luces lejanas', 'círculo de lacre', 'EL MONOPATÍN', 'push-in lento', 'corte en el golpe', 'rueda de monopatín que gira y para'),
 (r'Majadahonda', 'CC: Majadahonda, calle real (Commons)', 'parallax 2,5D + rótulo de lugar', 'MAJADAHONDA · 2008', 'parallax lento', 'whip', 'ambiente de verano, cigarras'),
 (r'lo cambia todo|está mal contado|mal contado', 'GRAF: la cifra «38» en papel que se rasga', 'interrogación de lacre', '¿MAL CONTADO?', 'rasgado de papel', 'corte seco', 'riser corto → golpe'),
 (r'pide ayuda en la calle', 'BANCO: cámara de seguridad en una esquina de noche', 'punto rojo REC parpadeando', '', 'punch-in 110 %', 'corte', 'zumbido eléctrico'),
 (r'ni la cara ni el nombre|Por respeto', 'DOC: hoja «NORMAS DE ESTE EXPEDIENTE» con tres líneas', 'check de lacre por línea', 'SIN CARAS · SIN NOMBRES', 'check por línea', 'corte', 'pluma + golpe por línea'),
 (r'policía y la prensa|caso abierto|investigadas\.|Insisto', 'DOC: carpeta «CAUSA ABIERTA · VALÈNCIA» con cinta roja sin cerrar', 'sello «ABIERTO» a tinta', 'CAUSA ABIERTA', 'cinta que se mueve', 'match cut', 'papel'),
 (r'intervino para mediar|Mediar', 'DOC: frase atribuida «INTERVINO PARA MEDIAR» (fuente policial, prensa)', 'subrayado en lacre', '«PARA MEDIAR»', 'máquina de escribir', 'whip', 'teclas'),
 (r'Ponerse en medio', 'BANCO: dos sombras en una pared y una tercera que se interpone (silueta, sin caras)', 'viñeta', 'DECIR BASTA', 'punch-in 115 %', 'corte en el golpe', 'golpe grave'),
 (r'prisión provisional|8 de diciembre', 'BANCO: puerta exterior de un centro penitenciario español (licencia revisada)', 'fecha en lacre', '08·12 · PRISIÓN PROVISIONAL', 'push-in lento', 'fundido cruzado', 'puerta metálica'),
 (r'investigados por homicidio|homicidio', 'DOC: hoja «INVESTIGADOS POR:» con tres líneas (homicidio · tentativas o lesiones · agresión sexual)', 'líneas que aparecen', '3 INVESTIGADOS', 'aparición por línea', 'corte', 'golpe por línea'),
 (r'tribunal|juez', 'BANCO: fachada de la Ciudad de la Justicia de València (licencia revisada) o mazo sobre mesa', 'rótulo', 'LO DECIDE UN JUEZ', 'push-in lento', 'whip', 'golpe de mazo lejano'),
 (r'Ayuntamiento de València|distinción extraordinaria', 'DOCR: captura real de la nota de valencia.es «València condecorará a José Vicente Ribas» (09/12/2026)', 'subrayado en lacre de «a título póstumo»', '09·12 · AYUNTAMIENTO', 'scroll de página + zoom', 'match cut', 'clic + papel'),
 (r'título póstumo|actos heroicos', 'BANCO: medalla sobre terciopelo (genérica, licencia revisada)', 'brillo suave', 'ACTO HEROICO', 'giro lento', 'fundido cruzado', 'campanada suave'),
 (r'auxiliar a una persona|detener a los agresores', 'DOCR: misma nota de valencia.es, detalle del párrafo del motivo', 'subrayado en lacre', '', 'zoom al párrafo', 'corte', 'pluma'),
 (r'^Se quedó\.$', 'NEGRO', 'texto grande en hueso', 'SE QUEDÓ', 'aparición seca', 'corte a negro', 'silencio 0,6 s → golpe'),
 (r'Podía haberse ido|se habría ido|Guarda esa idea', 'CC: calle Joaquín Costa de día, gente de espaldas a lo lejos, desenfocada (Commons)', 'interrogación de lacre', '¿LA MAYORÍA SE IRÍA?', 'push-in lento', 'L-cut', 'murmullo de calle'),
 (r'por qué él sí', 'GRAF: pregunta en papel', '', '¿POR QUÉ ÉL SÍ?', 'máquina de escribir', 'corte', 'teclas + riser'),
 (r'irse a Londres|Nueve años antes', 'MAPA: València → Londres (OpenStreetMap), línea de lacre', '', 'LONDRES · 2017', 'zoom de mapa', 'zoom de mapa', 'whoosh largo'),
 (r'3 de junio de 2017|Sábado por la noche', 'CC: Puente de Londres de noche (Commons)', 'parallax 2,5D + rótulo', '03·06·2017', 'parallax lento', 'L-cut', 'Támesis, tráfico lejano'),
 (r'Ignacio Echeverría tiene|Es de Ferrol', 'CC: Ferrol, puerto o calle real (Commons)', 'ficha «IGNACIO ECHEVERRÍA · 39 · FERROL» (sin foto)', 'FERROL · 39 AÑOS', 'ficha que entra', 'whip', 'gaviotas + papel'),
 (r'blanqueo|abogado', 'CC: la City de Londres, rascacielos de oficinas (Commons)', 'rótulo', 'ABOGADO · BANCO', 'travelling vertical', 'whip', 'ciudad'),
 (r'patinar', 'BANCO: tablas de skate apoyadas en un banco de calle, de noche (sin personas)', '', '', 'push-in', 'corte', 'ruedas sobre asfalto'),
 (r'Borough Market', 'CC: Borough Market, entrada de noche (Commons)', 'rótulo de lugar', 'BOROUGH MARKET', 'parallax', 'L-cut', 'ambiente de pub lejano'),
 (r'atentado terrorista|cuchillos|ocho personas', 'CC: Puente de Londres con las barreras de seguridad instaladas después (Commons)', 'viñeta fuerte', '', 'temblor suave', 'corte seco', 'sirena lejana'),
 (r'ocho personas', 'GRAF: «8» en hueso sobre negro', '', '8 MUERTOS', 'aparición lenta', 'fundido a negro', 'silencio + tono grave'),
 (r'atacando a alguien|una mujer\.', 'REC: calle de Southwark de noche, sombras alargadas en el suelo (sin personas, 2,5D)', '', 'SEGÚN LOS RELATOS', 'desenfoque', 'J-cut', 'pasos rápidos'),
 (r'Se lanza contra ellos|Con el monopatín', 'BANCO: monopatín en el aire / tabla girando (plano de producto, sin persona)', 'congelado', 'CON EL MONOPATÍN', 'congelado + punch-in 120 %', 'corte en el golpe', 'golpe + silencio'),
 (r'su familia no sabe|7 de junio', 'CC: flores y homenajes en el Puente de Londres tras el atentado (Commons)', 'fecha en lacre', '07·06·2017', 'push-in lento', 'fundido cruzado', 'piano grave'),
 (r'Boletín Oficial|Gran Cruz', 'DOCR: BOE-A-2017-6597 (BOE del 10/06/2017), página real', 'subrayado en lacre del nombre', 'BOE · 10·06·2017', 'zoom al texto', 'match cut', 'papel + golpe de sello'),
 (r'George Medal', 'CC: George Medal (fotografía de la medalla, Commons)', 'brillo', 'GEORGE MEDAL · 2018', 'giro lento', 'whip', 'campanada'),
 (r'Las Rozas', 'CC/BANCO: placa de la calle Ignacio Echeverría, Las Rozas [PENDIENTE de licencia; si no, nota de prensa del ayuntamiento como DOCR]', '', 'LAS ROZAS · 2025', 'push-in', 'corte', 'ambiente de calle'),
 (r'héroe del monopatín', 'DOC: titular recreado con la expresión literal «el héroe del monopatín» (El Mostrador, La Nación)', 'subrayado', '«EL HÉROE DEL MONOPATÍN»', 'máquina de escribir', 'corte', 'teclas'),
 (r'Valencia y Londres|Recapitulemos', 'DOC: las dos carpetas VALÈNCIA 2026 y LONDRES 2017 abiertas lado a lado', 'línea de lacre entre ambas', 'VALÈNCIA · LONDRES', 'pantalla partida', 'match cut', 'papel'),
 (r'Ninguno era policía|Ninguno conocía', 'GRAF: tres casillas tachadas: POLICÍA · ARMA · CONOCÍA A LA VÍCTIMA', 'tachón de lacre por casilla', '', 'tachón por casilla', 'corte', 'golpe por casilla'),
 (r'en segundos|en un instante', 'BANCO: segundero de reloj en macro', '', 'SEGUNDOS', 'punch-in', 'corte en el golpe', 'tic-tac que se para'),
 (r'también tiene un precio|no todos los que intervienen', 'BANCO: pasillo de hospital vacío de noche (licencia revisada)', 'viñeta', '', 'travelling lento', 'fundido cruzado', 'zumbido de fluorescente'),
 (r'Agosto de 2008', 'MAPA: Madrid → Majadahonda (OpenStreetMap)', 'pin de lacre', 'AGOSTO · 2008', 'zoom de mapa', 'zoom de mapa', 'whoosh'),
 (r'Neira es profesor', 'DOC: ficha «JESÚS NEIRA · PROFESOR» (sin foto)', 'clip + sello', 'EL PROFESOR', 'ficha que entra', 'whip', 'papel'),
 (r'agrediendo a una mujer|Y se mete', 'REC: portal de noche con la luz encendida, dos sombras en la pared y una tercera que entra (2,5D, sin caras)', '', '', 'desenfoque → foco', 'J-cut', 'pasos'),
 (r'coma', 'BANCO: monitor de constantes de hospital en penumbra (licencia revisada)', 'viñeta', 'EN COMA', 'plano fijo', 'fundido cruzado', 'pitido de monitor muy bajo'),
 (r'España entera|país entero', 'BANCO: televisor de los 2000 en un salón, encendido (pantalla sin imagen reconocible)', 'barrido de líneas', '', 'zoom a pantalla', 'corte en el golpe', 'murmullo de noticiario'),
 (r'Ministerio de Igualdad', 'DOC: recorte recreado con el dato atribuido (Legaltoday, 12/08/2008)', 'subrayado', 'ACUSACIÓN', 'máquina de escribir', 'match cut', 'teclas'),
 (r'envía a prisión|libertad provisional', 'DOC: dos fichas: «14·08·2008 PRISIÓN» → «LIBERTAD PROVISIONAL» (Legaltoday, Libertad Digital)', 'flecha de lacre', 'LIBERTAD PROVISIONAL', 'flecha que se dibuja', 'whip', 'papel + golpe'),
 (r'se tuerce', 'CROQUIS: línea recta a tinta que se dobla', '', '', 'trazo', 'corte', 'cuerda grave'),
 (r'juicio nunca|Nunca fue juzgado|no vas a oír', 'DOC: carpeta «JUICIO» con el sello «NO CELEBRADO»', 'nombre tapado con banda negra', 'SIN JUICIO', 'sello que cae', 'corte seco', 'golpe de sello + silencio'),
 (r'Neira sobrevivió|hemorragia|62', 'DOC: ficha de Neira con «SOBREVIVIÓ» en lacre', '', 'SOBREVIVIÓ', 'subrayado', 'fundido cruzado', 'piano'),
 (r'no lo vamos a afirmar|Nadie ha demostrado', 'DOC: hoja «LO QUE NO CONSTA»', 'interrogación de lacre', 'NO CONSTA', 'aparición', 'corte', 'riser suave'),
 (r'casi le cuesta la vida', 'NEGRO', 'texto en hueso', 'CASI LE CUESTA LA VIDA', 'aparición lenta', 'fundido a negro', 'silencio 0,6 s'),
 (r'Tres casos|Tres hombres', 'DOC: las tres carpetas cerradas en fila', 'sello en cada una', 'TRES EXPEDIENTES', 'travelling lateral', 'match cut', 'tres golpes'),
 (r'qué hacían los demás|misma respuesta: nada', 'BANCO: ventanas iluminadas de un bloque de pisos de noche', 'interrogación de lacre', '¿Y LOS DEMÁS?', 'push-in lento', 'corte', 'silencio + riser'),
 (r'Nueva York, marzo de 1964|Queens|Kitty Genovese', 'CC: Austin Street, Kew Gardens (Queens), lugar real (Commons)', 'parallax + rótulo', 'QUEENS · 1964', 'parallax lento', 'zoom de mapa', 'tráfico de época lejano'),
 (r'New York Times publica', 'DOC: titular recreado solo con la cifra «38» (sin reproducir la portada del NYT)', 'subrayado de lacre en «38»', '38', 'máquina de escribir', 'whip', 'rotativa de imprenta'),
 (r'Treinta y ocho vecinos|Treinta y ocho testigos', 'BANCO: fachada de bloque de ladrillo neoyorquino de noche, ventanas iluminadas', 'contador 0→38 en las ventanas', '38 TESTIGOS', 'contador', 'corte en el golpe', 'golpe por decena'),
 (r'psicología|Darley|efecto espectador', 'DOC: ficha «DARLEY Y LATANÉ · 1968 · EFECTO ESPECTADOR» (cita: JPSP 8(4))', 'sello', 'EFECTO ESPECTADOR', 'ficha que entra', 'match cut', 'papel'),
 (r'intercomunicador|únicos que lo oyen|más gente escuchando', 'BANCO: intercomunicador antiguo de pared (licencia revisada)', 'GRAF: icono de una persona → de varias', '', 'punch-in', 'corte', 'estática de intercomunicador'),
 (r'Cuanta más gente|lo haga otro', 'GRAF: gráfico propio: a más gente, menos ayuda (curva descendente, sin cifras)', '', 'MÁS GENTE = MENOS AYUDA', 'curva que se dibuja', 'corte', 'tono descendente'),
 (r'oído mil veces', 'BANCO: aula universitaria vacía con pizarra', '', '', 'push-in', 'corte', 'eco de aula'),
 (r'aquí viene el giro', 'NEGRO', '', 'EL GIRO', 'punch-in seco', 'corte a negro', 'silencio 1 s → golpe'),
 (r'no era verdad', 'GRAF: la cifra «38» que se tacha en lacre', '', 'NO ERA VERDAD', 'tachón', 'corte seco', 'golpe grave'),
 (r'revisión publicada|American Psychologist', 'DOC: ficha «MANNING, LEVINE Y COLLINS · 2007 · AMERICAN PSYCHOLOGIST»', 'tres líneas tachadas: 38 TESTIGOS · VIERON EL CRIMEN · NO HICIERON NADA', '2007', 'tachón por línea', 'match cut', 'pluma'),
 (r'propio New York Times escribió|exagerado enormemente|errónea', 'DOC: cita atribuida «exageró enormemente» (NYT, 2016) en tarjeta de papel', 'subrayado', 'NYT · 2016', 'máquina de escribir', 'whip', 'teclas'),
 (r'dos sombras|pareja discutiendo', 'REC: ventana de noche con dos sombras lejanas en la calle (2,5D, sin caras)', '', '', 'desenfoque', 'J-cut', 'voces lejanas indistinguibles'),
 (r'gritó al agresor|huyó la primera vez', 'BANCO: ventana abierta de noche con luz dentro', '', 'UNO GRITÓ', 'punch-in', 'corte en el golpe', 'grito lejano no verbal + golpe'),
 (r'gran símbolo', 'GRAF: «NADIE AYUDA» en papel que se rompe por la mitad', '', '', 'rotura de papel', 'corte', 'rasgado'),
 (r'Fuera del laboratorio', 'BANCO: calle de ciudad europea de noche con gente de espaldas, desenfocada', '', '¿EN LA CALLE?', 'push-in', 'L-cut', 'ciudad'),
 (r'2019, un equipo', 'DOC: ficha «PHILPOT Y OTROS · AMERICAN PSYCHOLOGIST · 2019/2020»', 'sello', '2019', 'ficha que entra', 'match cut', 'papel'),
 (r'cámaras de seguridad', 'BANCO: pared de monitores de videovigilancia (sin imágenes identificables)', 'punto REC', 'CÁMARAS DE SEGURIDAD', 'zoom a un monitor', 'corte', 'zumbido de monitores'),
 (r'doscientos diecinueve', 'GRAF: 219 marcas que se rellenan en una cuadrícula', '', '219 CONFLICTOS', 'contador 0→219', 'corte en el golpe', 'tic por marca, acelerando'),
 (r'Lancaster', 'CC: Lancaster, centro de noche (Commons) → Ámsterdam (Commons) → Ciudad del Cabo (Commons), tres planos de 1,5 s', 'rótulo por ciudad', 'LANCASTER · ÁMSTERDAM · CIUDAD DEL CABO', 'corte rítmico', 'corte en el golpe', 'golpe por ciudad'),
 (r'Tres países|Ciudad del Cabo, que', 'CC: Ciudad del Cabo, calle del centro (Commons)', 'parallax', '', 'parallax', 'L-cut', 'ciudad'),
 (r'nueve de cada diez|Nueve de cada diez', 'GRAF: 10 siluetas de papel, 9 se iluminan en lacre', '', '9 DE CADA 10', 'encendido una a una', 'corte seco', 'golpe por silueta → silencio'),
 (r'héroes de película', 'BANCO: butacas de cine vacías', '', '', 'push-in', 'corte', 'proyector'),
 (r'aparta al agresor|pide calma|consuela', 'GRAF: tres iconos a tinta: APARTAR · PEDIR CALMA · CONSOLAR', '', '', 'iconos que se dibujan', 'corte', 'pluma por icono'),
 (r'todavía más sorprendente|más testigos hay|Justo lo contrario', 'GRAF: la curva de antes se da la vuelta: a más testigos, MÁS ayuda', '', 'MÁS TESTIGOS = MÁS AYUDA', 'la curva gira', 'match cut', 'tono ascendente'),
 (r'no eran una rareza|casi siempre hace alguien', 'DOC: las tres carpetas, ahora con el sello «NO ERAN UNA RAREZA»', '', '', 'sello', 'match cut', 'golpe de sello'),
 (r'mide una cosa|No mide qué le pasa|observación', 'GRAF: balanza a tinta: INTERVIENE ✓ · LE PASA ALGO ?', '', '', 'trazo', 'corte', 'pluma'),
 (r'parte que duele', 'NEGRO', '', '', 'fundido', 'fundido a negro', 'silencio + tono grave'),
 (r'acaba bien|ninguna noticia|acabaron mal', 'BANCO: periódicos apilados, sin cabeceras legibles', '', 'ACABARON MAL', 'push-in', 'corte', 'papel'),
 (r'tres terroristas armados', 'CC: Puente de Londres de día, hoy (Commons)', '', '', 'parallax', 'whip', 'ciudad'),
 (r'siguen investigadas', 'CC: plaza de Cánovas de día (Commons)', 'rótulo «CAUSA ABIERTA»', '', 'parallax', 'whip', 'ciudad'),
 (r'alguien a quien defendieron|no estuvo solo', 'REC: silla volcada del inicio, ahora levantada (2,5D, sin personas)', '', 'NO ESTUVO SOLO', 'la silla se endereza', 'fundido cruzado', 'nota sostenida'),
 (r'causa de Valencia sigue abierta|qué pasó exactamente', 'DOC: carpeta «CAUSA ABIERTA · VALÈNCIA»', 'cinta roja sin cerrar', 'SIGUE ABIERTA', 'push-in', 'corte', 'papel'),
 (r'tendrá su distinción', 'DOCR: nota de valencia.es (captura)', '', '', 'zoom', 'match cut', 'campanada suave'),
 (r'su medalla y su calle', 'DOCR: BOE-A-2017-6597 (captura) → CC: George Medal', '', '', 'corte rítmico', 'corte', 'campanada'),
 (r'casi nunca interviene una sola|Intervienen varias', 'GRAF: las 10 siluetas: varias juntas en lacre', '', 'INTERVIENEN VARIAS', 'agrupación', 'match cut', 'golpe suave'),
 (r'112', 'GRAF: «112» en hueso sobre papel, grande', '', 'LLAMA AL 112', 'aparición seca', 'corte', 'golpe'),
 (r'te pregunto a ti|Te habrías metido|comentarios', 'BANCO: la terraza del inicio, vacía, con la luz de la farola', 'texto de pregunta', '¿TE HABRÍAS METIDO?', 'cursor que parpadea', 'corte', 'música baja'),
 (r'siguiente expediente', 'BANCO: la misma terraza, de día', 'entrada de los huecos de pantalla final', 'SIGUIENTE EXPEDIENTE', 'entrada del recuadro', 'corte', 'golpe final + cama'),
]
ROT = [  # relleno: alterna reales y propios para no repetir tipo >3 seguidos
 ('CC: calle real del lugar del capítulo (Commons)', 'parallax 2,5D + rótulo', 'push-in 110 %', 'L-cut', 'ambiente del lugar'),
 ('DOC: hoja del expediente con la frase clave subrayada', 'subrayado de lacre', 'subrayado animado', 'match cut', 'papel + pluma'),
 ('BANCO: detalle nocturno de ciudad (licencia revisada: país y época)', 'viñeta + grano', 'punch-in 115 % en la palabra clave', 'corte en el golpe', 'golpe grave'),
 ('GRAF: palabra clave en hueso sobre papel', 'trazo de lacre', 'trazo', 'whip', 'whoosh'),
 ('MAPA: el lugar del capítulo (OpenStreetMap)', 'pin de lacre', 'zoom de mapa', 'zoom de mapa', 'whoosh'),
]
REALES = ('CC', 'MAPA', 'BANCO', 'DOCR', 'CC/BANCO')
h = ["# PILOTO · Documento 4 · Guion visual plano a plano · «Murió por defender a una desconocida» (D-ESTUDIO-059 §4 y §4b)",
     "Canal: Historias Prohibidas | 26/12/2026 | Para aprobar por Operaciones. No se renderiza nada sin aprobación.",
     "Etalonaje: sepia del canal (LUT hp_sepia), lacre protegido, grano y viñeta. Subtítulos dinámicos de 2-4 palabras, palabra clave en lacre, abajo, sin tapar textos (subtitulos_hp.comprobar). Música a −20 dB bajo la voz, que desaparece antes de cada revelación.",
     "Códigos REALES: **CC** = Wikimedia Commons con licencia (autor y licencia rotulados; descarga por upload.wikimedia.org) · **MAPA** = OpenStreetMap (ODbL, crédito en pantalla) · **BANCO** = banco con licencia revisado plano a plano (país y época) · **DOCR** = captura de documento oficial público (BOE, valencia.es).",
     "Códigos PROPIOS: **DOC** = documento recreado con texto literal y fuente · **GRAF** = gráfico propio con datos del estudio · **CROQUIS** = tinta · **REC** = recreación 2,5D SIN personas sobre foto real, rotulada RECREACIÓN · **NEGRO**. Nunca caras, nunca figuras de bloques, nunca imágenes de los hechos ni de la víctima.",
     "Cada fila = una interrupción (plano, punch-in, texto o sonido). Frases de más de 6 s → dos filas con cambio de encuadre.",
     "", "| t | voz | imagen | capa | texto (≤5 palabras) | animación / énfasis | transición | sonido |", "|---|---|---|---|---|---|---|---|"]
i = 0; filas = 0; real = 0; prev = None; ult = []; usados = {}
def fila_de(txt):
    global i
    for k, (pat, *r) in enumerate(K):
        if re.search(pat, txt):
            if usados.get(k, 0) >= 3: continue      # un mismo recurso, máximo 3 veces
            usados[k] = usados.get(k, 0) + 1; return list(r)
    im, capa, an, trn, so = ROT[i % len(ROT)]; i += 1
    return [im, capa, '', an, trn, so]
for t0, d, tp, txt, acto in L:
    if tp == 'C':
        h.append(f"| {mmss(t0)} | — | CARTELA sobre papel envejecido | pestaña de archivo | {txt} | pestaña que se despliega + cuenta de capítulos | fundido a negro | golpe de sello + riser → silencio |"); filas += 1; ult.append('CARTELA'); prev = 'CARTELA'; continue
    if tp == 'L':
        h.append(f"| {mmss(t0)} | — | LOGO: sello de lacre 3D con el avatar del canal que cae y se asienta (D-049) | | | caída + asentamiento | corte | golpe sordo |"); filas += 1; continue
    if tp == 'S':
        h.append(f"| {mmss(t0)} | *{txt}* | (se mantiene el plano) | la música cae a 0 | | congelado suave | — | silencio |"); filas += 1; continue
    if tp == 'E':
        h.append(f"| {mmss(t0)} | — | PANTALLA FINAL: fondo BANCO de la terraza de día con huecos fijos (hp_final3d no: aquí fondo real) | sello LA ESPAÑA MALDITA | SIGUIENTE EXPEDIENTE | entrada de recuadros | corte | cama musical 20 s |"); filas += 1; real += 1; continue
    base = fila_de(txt)
    partes = [(t0, txt)] if d <= 6 else [(t0, txt[:len(txt)//2] + '…'), (t0 + d/2, '…' + txt[len(txt)//2:])]
    cambiado = False
    for k, (t, v) in enumerate(partes):
        im, capa, tx, an, trn, so = base
        if k == 1 and not cambiado:
            im = im.split(':')[0] + ': otro encuadre del mismo recurso (detalle)'; an = 'punch-in 120 % / cambio de ángulo'; trn = 'corte en el golpe'; tx = ''
        if im == prev:
            im, capa, an, trn, so = ROT[i % len(ROT)]; i += 1; tx = ''; cambiado = cambiado or k == 0
        tipo = im.split(':')[0]
        if len(ult) >= 3 and all(x == tipo for x in ult[-3:]):
            for _ in range(len(ROT)):
                c = ROT[i % len(ROT)]; i += 1
                if c[0].split(':')[0] != tipo: im, capa, an, trn, so = c; tx = ''; cambiado = cambiado or k == 0; break
            tipo = im.split(':')[0]
        ult.append(tipo); prev = im
        if tipo in REALES: real += 1
        h.append(f"| {mmss(t)} | {v} | {im} | {capa} | {tx} | {an} | {trn} | {so} |"); filas += 1
consec = max((len(list(gr)) for _, gr in __import__('itertools').groupby(ult)), default=0)
h += ["", f"**Resumen:** {filas} filas en {mmss(TOTAL)} → un cambio cada {TOTAL/filas:.1f} s de media (objetivo 3-7 s). Filas con imagen REAL (CC/MAPA/BANCO/DOCR): {real} de {filas} ({100*real/filas:.0f} %; objetivo ≥40 %). Máximo de filas seguidas del mismo tipo: {consec}.",
      "", "## Riesgos y pendientes",
      "- [PENDIENTE] Fotos CC concretas (Joaquín Costa/Cánovas, Borough Market, Puente de Londres, Ferrol, Majadahonda, Austin Street, Lancaster, Ámsterdam, Ciudad del Cabo, George Medal): localizarlas y bajarlas por upload.wikimedia.org con autor y licencia. Si falta alguna, pasa a BANCO revisado o MAPA, nunca a recreación con personas.",
      "- [PENDIENTE] Placa de la calle Ignacio Echeverría (Las Rozas): sin licencia comprobada, se usa la nota de prensa del ayuntamiento (DOCR).",
      "- Las capturas DOCR (BOE y valencia.es) son documentos públicos oficiales; se muestran sin alterar.",
      "- El titular del NYT de 1964 NO se reproduce: solo la cifra «38» en un DOC propio.",
      "- Ninguna foto de José Vicente, ni de Neira, ni de Echeverría salvo licencia comprobada (respeto a las familias). Las fichas llevan «SIN IMAGEN».",
      "- Escena de prueba propuesta para la puerta B+: 0:00-0:35 (gancho y promesa) y el giro del capítulo IV (unos 20 s, de «Pero aquí viene el giro» a «no hicieron nada»)."]
open(os.path.join(AQ, '..', 'PILOTO_04_GUION_VISUAL.md'), 'w').write('\n'.join(h) + '\n')
print(pal, 'palabras ·', mmss(TOTAL), '·', filas, 'filas ·', real, 'reales', f'({100*real/filas:.0f} %) · consecutivos máx', consec)
