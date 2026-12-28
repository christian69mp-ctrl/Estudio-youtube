"""PILOTO Jager Explica · «Te avisan: un asteroide caerá en España dentro de 20 horas» · vídeo completo SIN VOZ (prueba para Christian, 26/12).
- Guion visual: DOC4.
- Subtítulos con el guion (DOC3) al ritmo previsto de 150 palabras por minuto, en grupos de 2-4 palabras.
- Música por actos, diseño sonoro (whoosh, golpes, riser, tics) y silencios antes de las revelaciones.
- Imágenes reales con licencia (MATERIAL/reales/licencias.json), globo con textura real de la NASA y mapas/contadores propios.
- Logo 3D (moneda con el avatar) tras la apuesta. LUT del canal y grano.
Uso: python3 piloto_ast.py [plan|video|audio|final|prueba t1 t2 …]"""
import os, sys, json, re, math, subprocess, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
AQUI = os.path.dirname(os.path.abspath(__file__)); VID = os.path.dirname(AQUI)
MARCA = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA'
sys.path.insert(0, os.path.join(MARCA, 'anim')); sys.path.insert(0, os.path.join(MARCA, 'anim3d'))
from cuaderno import FB
import acabado as A
import v4fx
W, H, FPS, SR = 1920, 1080, 25, 48000
AMA, CORAL, BLANCO, NEGRO = (255, 212, 0), (255, 90, 78), (255, 255, 255), (0, 0, 0)
RDIR = os.path.join(VID, 'MATERIAL', 'reales'); LIC = json.load(open(os.path.join(RDIR, 'licencias.json'))) if os.path.exists(os.path.join(RDIR, 'licencias.json')) else {}
GLOBO = os.path.join(MARCA, 'anim3d', 'fotogramas', 'ast_globo'); LOGO = os.path.join(MARCA, 'anim3d', 'fotogramas', 'logo_jager')
SAL = os.path.join(VID, 'SALIDA'); os.makedirs(SAL, exist_ok=True)
APOLLO = '/tmp/claude-0/s/559610332127/scratchpad/real/t.jpg'   # The Earth seen from Apollo 17 (NASA, dominio público), respaldo

# ---------------- guion: (texto, plano, opciones) ----------------
# planos: ('foto', clave, mov) · ('globo', escena) · ('cont', 'H−20') · ('ficha', clave, título, dato) · ('texto', 'TEXTO', fondo) · ('negro',)
# mov: in / out / izq / der / sube · opciones: g=golpe, s=silencio previo (s), rot=rótulo grande, cr=círculo (x,y,r)
S = [
 # ---- PRÓLOGO (0-~50 s): imágenes «de tráiler» de lo mejor del vídeo ----
 ("", ('bol', 'abre', 'tejados', 8), dict(rec=1, dur=2.8, acto=0)),
 ("Esto pasó de verdad.", ('clip', 'meteoro', 0), dict(g=1)),
 ("Tenían 20 horas.", ('multi', [('par', 'n:perseidas_3'), ('foto', 'n:espana_noche_3', 'in')]), dict(rot='20 HORAS', tic=1)),
 ("El 6 de octubre de 2008, un astrónomo de Arizona", ('foto', 'Mountlemmonobservatory', 'in'), dict(rot='06·10·2008')),
 ("vio un punto de luz que no estaba en ningún mapa.", ('foto', 'n:observatorio_0', 'in'), dict(cr=(0.5, 0.5, 0.06))),
 ("Era una roca del espacio. E iba directa hacia la Tierra.", ('bennu', 'pasa'), dict(g=1)),
 ("Cayó 20 horas después.", ('foto', '323213main Petersmeteorites', 'in'), dict(s=0.7, g=1)),
 ("Hoy vamos a hacer un experimento:", ('clip', 'madrid_noche', 2), dict(rot='EXPERIMENTO', rec=1)),
 ("vamos a contar lo que pasaría si esas 20 horas empezaran ahora… y el punto de impacto fuera España.", ('multi', [('foto', 'n:iberia_0', 'in'), ('bol', 'previo', 'madrid_dia', 4), ('pen', 'impacto', 0.35, 1.0)]), dict(rot='ESPAÑA', riser=1, rec=1)),
 ("Que quede claro desde el principio: no hay ningún asteroide conocido que vaya a chocar contra nosotros.", ('foto', 'n:pdco_0', 'in'), dict(rot='NINGUNO CONOCIDO', calma=1)),
 ("Esto es un ejercicio basado en casos reales.", ('foto', 'n:bolido_0', 'in'), dict(rot='CASOS REALES')),
 ("Pero lo que vas a ver es exactamente lo que harían los científicos, hora a hora.", ('cont', 'H−20:00'), dict(tic=1)),
 ("Y al final sabrás la única cosa que tendrías que hacer tú para salvarte.", ('clip', 'miran_cielo', 9), dict(rec=1)),
 ("Te adelanto que no es huir.", ('clip', 'calle_vacia', 4), dict(s=0.5, rot='NO ES HUIR', g=1, rec=1)),
 ("LOGO", ('logo',), dict()),
 # ---- CAPÍTULO 1 ----
 ("", ('cap', 1, 'El punto de luz'), dict(s=0.4)),
 ("Lucía está en Madrid, terminando de cenar con su hijo. No sabe nada.", ('clip', 'madrid_noche', 12), dict(acto=1, cont='H−20:00', rec=1)),
 ("Al otro lado del mundo, un telescopio que vigila el cielo cada noche", ('multi', [('clip', 'telescopio', 0), ('foto', 'Mountlemmonobservatory', 'izq')]), dict()),
 ("encuentra un punto que se mueve deprisa. El programa lo marca. Un astrónomo lo mira dos veces.", ('foto', 'n:observatorio_0', 'in2'), dict(cr=(0.5, 0.5, 0.06), tic=1)),
 ("Lo primero que hace no es avisar a nadie. Es pedir ayuda:", ('foto', 'n:perseidas_2', 'izq'), dict()),
 ("manda los datos a un centro que recoge las observaciones de todo el planeta, el Centro de Planetas Menores.", ('texto', 'MINOR PLANET CENTER', 'n:perseidas_2'), dict()),   # 28/12: no sobre la antena de Goldstone (el MPC no está allí)
 ("Con cuatro o cinco medidas ya se puede trazar una línea.", ('med', 'n:observatorio_0'), dict(rot='4-5 MEDIDAS')),
 ("Y esa línea dice algo que no gusta: el punto no pasa cerca de la Tierra. Choca con ella.", ('foto', 'The Earth seen from Apollo 17', 'in'), dict(s=0.6, rot='CHOCA', g=1)),
 ("Y aquí viene lo que casi nadie sabe: esto no es una película.", ('foto', 'n:amanecer_2', 'in'), dict(riser=1)),
 ("Ya ha pasado varias veces. Y casi nadie se ha enterado.", ('texto', '3 VECES', 'n:amanecer_2'), dict(g=1)),
 # ---- CAPÍTULO 2 ----
 ("", ('cap', 2, 'Ya ha pasado'), dict(s=0.4)),
 ("En 2008 fue 2008 TC3: 20 horas de aviso.", ('ficha', '323213main Petersmeteorites', '2008 TC3', '20 HORAS DE AVISO'), dict(acto=2, g=1)),
 ("Cayó sobre el desierto de Nubia, en Sudán.", ('clip', 'desierto', 0), dict(rot='2008 TC3')),
 ("En 2023, otro de un metro: lo vieron menos de siete horas antes.", ('ficha', 'Etretat Normandia fotograma', '2023 CX1', 'MENOS DE 7 HORAS'), dict(g=1)),
 ("Se deshizo en el cielo sobre la costa de Normandía, en Francia.", ('clip', 'etretat', 0), dict(rot='NORMANDÍA')),
 ("En diciembre de 2024, otro más, sobre Siberia: lo vio mucha gente.", ('clip', 'taiga', 0), dict(rot='SIBERIA · 2024')),
 ("Era el undécimo choque predicho de la historia… y el cuarto de ese año.", ('texto', 'N.º 11', 'n:observatorio_0'), dict(g=1, tic=1)),
 ("Lo que antes era imposible, ver una roca antes de que llegue, ahora pasa varias veces al año.", ('par', 'n:perseidas_0'), dict()),
 ("Casi siempre son piedras pequeñas que caen en el mar o en el desierto.", ('foto', 'n:crater_0', 'in'), dict()),
 ("Pero en nuestro experimento la línea no termina en un desierto. Termina en España.", ('pen', 'contorno', 0, 1), dict(s=0.5, rot='ESPAÑA', g=1)),
 ("Te estarás preguntando: si hay telescopios vigilando el cielo cada noche,", ('clip', 'telescopio', 3), dict()),
 ("¿cómo es posible que una roca aparezca con solo 20 horas de margen?", ('texto', '¿SOLO 20 HORAS?', 'n:perseidas_2'), dict()),
 ("La respuesta es el tamaño. Una piedra de cuatro metros, a millones de kilómetros,", ('par', 'n:perseidas_2'), dict(rot='4 METROS')),
 ("refleja tan poca luz como una vela vista desde el otro lado del país. Solo se ve cuando ya está muy cerca.", ('multi', [('foto', 'n:iberia_3', 'out'), ('bennu', 'acerca')]), dict()),
 ("Es como intentar ver un grano de arena en un campo de fútbol de noche.", ('par', 'n:perseidas_1'), dict()),
 ("Y hay un punto ciego peor todavía: el Sol.", ('foto', 'n:sol_0', 'in'), dict(s=0.5, rot='EL SOL', g=1)),
 ("Los telescopios no pueden mirar hacia él. Lo que llega desde esa dirección llega sin avisar.", ('multi', [('foto', 'n:amanecer_4', 'in'), ('foto', 'n:sol_1', 'out')]), dict()),
 ("Guárdate esto, porque vuelve dentro de unos minutos.", ('texto', 'GUÁRDATE ESTO', 'n:sol_0'), dict()),
 # ---- CAPÍTULO 3 ----
 ("", ('cap', 3, 'La franja roja'), dict(s=0.4)),
 ("Cuando se supo lo de 2008 TC3, pasó algo precioso:", ('cont', 'H−19:00'), dict(acto=3, tic=1)),
 ("astrónomos profesionales y aficionados de todo el mundo se pusieron a apuntar sus telescopios al mismo punto.", ('multi', [('clip', 'telescopio', 5), ('par', 'n:perseidas_3')]), dict()),
 ("En menos de 19 horas enviaron casi seiscientas medidas.", ('texto', '586 MEDIDAS', 'n:goldstone_0'), dict(g=1, tic=1)),
 ("Cada medida afina la línea. Primero sabes que choca con la Tierra.", ('clip', 'telescopio', 10), dict()),
 ("Luego, en qué mitad. Luego, en qué país.", ('foto', 'n:iberia_0', 'out'), dict(tic=1)),
 ("Pero, ¿cómo pueden saber dónde va a caer algo que casi ni se ve?", ('foto', 'n:observatorio_0', 'in2'), dict(cr=(0.5, 0.5, 0.05))),
 ("Cada vez que un telescopio ve el punto, apunta dos datos: dónde está en el cielo y a qué hora exacta.", ('ret',), dict()),
 ("Para describir una órbita hacen falta seis números. Cada observación da dos.", ('texto', '6 NÚMEROS · 2 POR MEDIDA', 'n:perseidas_1'), dict(g=1)),
 ("Con tres observaciones ya se puede calcular una órbita. Con cientos, se afina muchísimo.", ('med3',), dict()),
 ("Pero ninguna medida es perfecta. Siempre queda un pequeño margen de error.", ('elip',), dict()),
 ("Y aquí está el truco: en lugar de calcular una sola órbita, los ordenadores calculan miles. Asteroides virtuales, todos compatibles con las medidas.", ('nube', 'nace'), dict(rot='ASTEROIDES VIRTUALES', rec=1, riser=1)),
 ("En su versión más sencilla, los hacen avanzar en el tiempo y cuentan cuántos chocan. Si de cada cien chocan tres, la probabilidad de impacto es del tres por ciento.", ('nube', 'cuenta'), dict(rot='3 DE CADA 100', rec=1)),
 ("Eso es lo que pasó con 2024 YR4: durante unas semanas, una parte de esos asteroides virtuales caía sobre la Tierra.", ('texto', '2024 YR4 · 3,1 %', 'n:asteroide_0'), dict(g=1)),
 ("Y donde caen, dibujan la franja.", ('nube', 'franja'), dict(rec=1)),
 ("Cada nueva medida elimina los que ya no encajan. La nube se encoge… y la franja se estrecha.", ('nube', 'encoge'), dict(rec=1)),
 ("Con 2008 TC3, menos de una hora después de recibir los primeros datos, la NASA predijo que entraría sobre el norte de Sudán hacia las 2:46 de la madrugada. Entró a las 2:45 y 40 segundos.", ('nube', 'converge'), dict(rot='02:45:40 UT · NORTE DE SUDÁN', rec=1)),
 ("Ya no era una probabilidad. Era una cita.", ('texto', 'ERA UNA CITA', 'n:perseidas_0'), dict(s=0.6, g=1)),
 ("En nuestro experimento, a las tres de la mañana, la línea cruza la península.", ('foto', 'n:iberia_3', 'in'), dict(rec=1)),
 ("Los organismos de defensa planetaria avisan a los gobiernos", ('foto', 'n:pdco_1', 'in'), dict()),
 ("y Protección Civil recibe un mensaje que nadie había recibido nunca.", ('texto', 'AVISO A PROTECCIÓN CIVIL', 'n:espana_noche_1'), dict(rec=1)),
 ("Imagina que Lucía duerme. Su móvil, en la mesilla, todavía no ha sonado.", ('clip', 'madrid_noche', 26), dict(rec=1)),
 ("Mañana le toca llevar al niño al colegio.", ('clip', 'ventana2', 1), dict(rec=1)),
 ("Con cada nueva medida, los ordenadores dibujan sobre el mapa una franja: los sitios donde podría caer.", ('pen', 'estrecha2', 0, 0.45), dict(cont='H−15:00')),
 ("Al principio cruza medio planeta. Hora a hora se va estrechando, como cuando haces zoom en el móvil.", ('pen', 'estrecha2', 0.45, 1), dict(riser=1)),
 ("En 2008, la NASA llegó a calcular la zona de caída con tanta precisión", ('med', 'n:perseidas_1'), dict()),
 ("que meses después la usaron como mapa del tesoro.", ('foto', '323213main Petersmeteorites', 'izq'), dict(g=1)),
 ("Una búsqueda guiada por esos cálculos encontró los primeros meteoritos en el desierto.", ('clip', 'desierto', 12), dict()),
 ("Primero de Portugal a Cataluña. Luego, más estrecha. Y empieza a pasar por encima de ciudades.", ('multi', [('foto', 'n:iberia_2', 'in2'), ('foto', 'n:madrid_1', 'in')]), dict(rec=1, g=1)),
 ("Mientras tanto, cerca de Roma, se encienden las luces de la oficina de defensa planetaria de Europa.", ('texto', 'ESA · DEFENSA PLANETARIA', 'n:perseidas_0'), dict(cont='H−14:00')),   # 28/12: no sobre España (la oficina está cerca de Roma)
 ("Allí, y en su equivalente de la NASA en California, cruzan las medidas de todos los telescopios.", ('foto', 'n:goldstone_1', 'in'), dict(rot='NASA · JPL')),
 ("Y hacen dos cálculos: la órbita exacta y el riesgo.", ('orb', 0), dict()),
 ("Dos equipos, a nueve horas de diferencia, comprobando el trabajo del otro.", ('texto', '9 HORAS', 'n:goldstone_2'), dict(tic=1)),
 ("Porque, en un caso así, equivocarse en un decimal significa equivocarse de país.", ('foto', 'n:espana_noche_1', 'in'), dict(s=0.5, g=1)),
 # ---- CAPÍTULO 4 ----
 ("", ('cap', 4, '¿Cómo de grande es?'), dict(s=0.4)),
 ("A estas alturas, todo el mundo hace la misma pregunta: ¿dónde va a caer?", ('cont', 'H−12:00'), dict(acto=4, tic=1)),
 ("Pero los científicos están obsesionados con otra: ¿cómo de grande es?", ('texto', '¿CÓMO DE GRANDE?', 'n:asteroide_0'), dict(s=0.6, g=1)),
 ("Porque ese dato lo cambia todo. Y es justo el más difícil de saber.", ('bennu', 'acerca'), dict()),
 ("Desde tan lejos, un asteroide es solo un punto de luz. Uno pequeño y brillante se parece mucho a uno grande y oscuro.", ('multi', [('foto', 'n:observatorio_0', 'out'), ('bennu', 'detalle')]), dict()),
 ("2008 TC3 medía unos cuatro metros: como una furgoneta.", ('texto', 'UNOS 4 METROS', 'n:perseidas_2'), dict(g=1)),
 ("¿Y qué le pasó? Que nunca tocó el suelo: explotó a 37 kilómetros de altura,", ('foto', 'n:bolido_0', 'in'), dict(rot='37 KM')),
 ("con la energía de una bomba pequeña, sobre un desierto vacío. Después se recogieron unos seiscientos meteoritos.", ('foto', '323213main Petersmeteorites', 'der'), dict(rot='600 METEORITOS')),
 ("¿Y por qué explotan en el aire en vez de chocar? Por la velocidad.", ('comp', 'cono', 0, 0.3), dict(rec=1)),
 ("Una roca así entra a decenas de miles de kilómetros por hora y aplasta el aire que tiene delante.", ('comp', 'cono', 0.3, 0.65), dict()),
 ("Ese aire comprimido se calienta muchísimo.", ('comp', 'cono', 0.65, 1), dict(rot='COMPRESIÓN', rec=1)),
 ("Y no por el roce: por la compresión, como se calienta una bomba de bici al inflarla.", ('comp', 'detalle', 0, 1), dict(rec=1)),
 ("La presión acaba rompiendo la roca en pedazos, y toda su energía se libera de golpe, en el cielo.", ('comp', 'rompe', 0, 1), dict(g=1, rec=1)),
 ("Si nuestra roca fuera así, España tendría el amanecer más espectacular de su historia… y poco más.", ('clip', 'amanecer', 0), dict(rec=1)),
 ("Pero, ¿y si fuera más grande?", ('texto', '¿Y SI FUERA MÁS GRANDE?', 'n:bolido_1'), dict(s=0.6, riser=1)),
 ("Vamos con el caso que da miedo de verdad, porque también pasó.", ('cont', 'H−6:00'), dict(acto=5, tic=1)),
 ("15 de febrero de 2013. Cheliábinsk, Rusia.", ('texto', 'CHELIÁBINSK · 15·02·2013', 'n:sol_1'), dict(g=1)),
 ("Una roca de unos 17 a 20 metros entra en la atmósfera. Nadie la había visto venir.", ('bol', 'entrada', 'taiga', 2), dict(rot='17-20 METROS', rec=1)),
 ("¿Te acuerdas del punto ciego? Llegaba justo desde la dirección del Sol.", ('foto', 'n:sol_0', 'in'), dict(g=1)),
 ("Explotó en el cielo con un destello más brillante que el Sol.", ('bol', 'suelo', 'taiga', 10), dict(rec=1)),
 ("Y la gente hizo lo que haríamos todos: correr a la ventana a mirar.", ('clip', 'ventana_mujer', 3, (1.22, 0.38, 0.45)), dict(rec=1)),
 ("Minutos después llegó la onda expansiva.", ('clip', 'cristal_roto', 0), dict(s=1.0, g=2, rec=1, tiembla=1)),
 ("Rompió los cristales de unos 7.200 edificios. Hubo casi 1.500 heridos.", ('clip', 'taiga', 12), dict(g=1, rot='1.491 HERIDOS · CHELIÁBINSK 2013')),
 ("Y aquí está el dato que tienes que recordar: ninguno fue por la roca.", ('texto', 'NINGUNO POR LA ROCA', 'n:perseidas_1'), dict(s=0.5)),
 ("Casi todos fueron por los cristales de las ventanas a las que se habían asomado.", ('clip', 'cristal_roto', 12), dict(rot='LOS CRISTALES', g=1, rec=1)),
 ("Ahora imagina eso sobre Madrid, Sevilla o Valencia. Con aviso, la historia cambia por completo.", ('multi', [('foto', 'n:madrid_1', 'in'), ('clip', 'madrid_noche', 20)]), dict(rec=1)),
 # ---- CAPÍTULO 5 ----
 ("", ('cap', 5, 'El mensaje'), dict(s=0.4)),
 ("A las nueve de la mañana, el móvil de Lucía suena con un pitido que no ha oído nunca.", ('clip', 'movil', 0), dict(acto=6, cont='H−3:00', rec=1)),
 ("Es una alerta de Protección Civil.", ('clip', 'movil', 4), dict(alerta=1, rec=1, nota='En España existe un sistema de alertas al móvil (ES-Alert). Usarlo para un asteroide es parte del experimento.')),
 ("El mensaje es corto: posible caída de un objeto en el cielo a primera hora de la tarde.", ('texto', 'ALERTA', 'n:espana_noche_1'), dict(rec=1)),
 ("Aléjese de las ventanas. No se asome. Quédese en el interior.", ('clip', 'persiana', 0), dict(rot='ALÉJESE DE LAS VENTANAS', g=1, rec=1)),
 ("¿Evacuar una ciudad entera en tres horas? Imposible, y peligroso.", ('clip', 'atasco', 0), dict(rec=1)),
 ("Para una roca de este tamaño, lo que salva vidas es mucho más simple:", ('clip', 'cristal_roto', 20), dict(rec=1)),
 ("no estar detrás de un cristal cuando llegue la onda.", ('clip', 'tele', 2), dict(rec=1)),
 ("Lucía hace lo que haría cualquiera con un poco de cabeza. Baja las persianas.", ('clip', 'persiana', 9), dict(rec=1)),
 ("Llena un par de botellas de agua, por si se va la luz. Busca la linterna.", ('multi', [('clip', 'agua', 5), ('clip', 'linterna', 2)]), dict(rec=1)),
 ("Y elige el sitio de la casa sin ventanas: el pasillo.", ('clip', 'pasillo', 0), dict(rec=1)),
 ("Su hijo pregunta si puede verlo. Ella le dice que sí… por la tele.", ('clip', 'linterna', 6), dict(rec=1)),
 ("En la calle, el tráfico se para. Los colegios mandan a los niños a los pasillos.", ('multi', [('clip', 'atasco', 8), ('clip', 'colegio', 0)]), dict(rec=1)),
 ("Y millones de personas, por primera vez en su vida, miran el cielo a la vez esperando algo.", ('clip', 'miran_cielo', 0), dict(rec=1, riser=1)),
 # ---- CAPÍTULO 6 ----
 ("", ('cap', 6, 'Hora cero'), dict(s=0.4)),
 ("Pero falta la pregunta que todos tenemos en la cabeza: ¿y si fuera de los que destruyen ciudades?", ('texto', '¿Y SI DESTRUYE CIUDADES?', 'Tunguska Ereignis-1'), dict(acto=7)),
 ("Hay un caso así en la historia moderna. En 1908, en Tunguska, en plena Siberia, algo explotó en el aire sobre un bosque.", ('multi', [('clip', 'taiga', 8), ('foto', 'Tunguska Ereignis-1', 'in')]), dict(rot='1908')),
 ("La roca medía unos 50 o 60 metros y estalló a entre 5 y 10 kilómetros de altura.", ('bennu', 'acerca'), dict(rot='50-60 METROS')),
 ("Derribó unos 30 millones de árboles en 2.150 kilómetros cuadrados.", ('foto', 'Tunguska Ereignis-1', 'out'), dict(rot='2.150 KM²')),
 ("Más de tres veces la superficie del municipio de Madrid.", ('tung',), dict(g=1)),
 ("Por suerte, allí no vivía casi nadie.", ('clip', 'taiga', 18), dict()),
 ("Aquí viene la buena noticia: los grandes son los más fáciles de ver. Los vigilamos con años de antelación.", ('multi', [('foto', 'n:goldstone_0', 'out'), ('foto', 'n:neosurveyor_0', 'in')]), dict(calma=1)),
 ("En 2024 se descubrió uno de unos 60 metros, 2024 YR4.", ('ficha', 'n:asteroide_0', '2024 YR4', 'UNOS 60 METROS'), dict(g=1)),
 ("Durante unas semanas, la probabilidad de que chocara en 2032 llegó al 3,1 %. El mundo se asustó.", ('orb', 1), dict(rot='3,1 %')),
 ("Siguieron observándolo… y en menos de un mes quedó descartado.", ('texto', 'DE 3,1 % A DESCARTADO', 'n:asteroide_0'), dict(g=1)),
 ("Y si alguno viniera de verdad, ya sabemos qué hacer.", ('foto', 'n:dartsc_2', 'in'), dict()),
 ("En 2022, la NASA estrelló a propósito una nave contra un asteroide para ver si podía desviarlo.", ('multi', [('foto', 'n:dartimp_0', 'in'), ('foto', 'n:dartimp_2', 'in')]), dict(rot='DART · 2022')),
 ("Cambió su órbita 32 minutos. El objetivo era cambiarla poco más de un minuto.", ('foto', 'n:dartimp_3', 'in'), dict(rot='−32 MINUTOS', g=1)),
 ("Para eso hacen falta años de aviso, no horas. Por eso los que llegan con 20 horas son siempre pequeños.", ('multi', [('foto', 'n:dartimp_5', 'in'), ('foto', 'n:dartimp_4', 'out')]), dict()),
 ("Las tres y cuarto de la tarde. Lucía está en el pasillo de casa, lejos de las ventanas, con su hijo.", ('multi', [('clip', 'pasillo', 0), ('clip', 'madrid_dia', 30)]), dict(cont='H−0:00', rec=1, acto=8)),
 ("Fuera, media España mira al cielo por la tele.", ('clip', 'madrid_dia', 20), dict(rec=1)),
 ("Un destello cruza la península de oeste a este.", ('multi', [('pen', 'impacto', 0, 0.62), ('bol', 'iss', 'n:iberia_2', 0)]), dict(rec=1, dur=7.5)),
 ("Durante un segundo, en Madrid hay dos soles.", ('bol', 'soles', 'tejados', 8), dict(rec=1, dur=4.2)),
 ("Silencio.", ('bol', 'calma', 'tejados', 12), dict(s=1.0, rec=1, dur=2.4)),
 ("Y entonces, el estruendo: la onda llega, las ventanas vibran… y aguantan. O se rompen, pero no hay nadie detrás.", ('clip', 'persiana', 3), dict(g=2, rec=1, tiembla=1)),
 ("Esa noche, cientos de personas saldrían al campo a buscar meteoritos.", ('clip', 'miran_cielo', 12), dict(calma=1, rec=1)),
 ("En 2008, en Sudán, lo hicieron 45 estudiantes y profesores de la Universidad de Jartum.", ('foto', '323213main Petersmeteorites', 'in2'), dict()),
 ("Con un científico del Instituto SETI, en tres días encontraron los primeros quince. Aquí, a lo mejor, alguno cae en tu pueblo.", ('foto', 'n:espana_noche_1', 'in'), dict(rot='15 EN 3 DÍAS')),
 # ---- CIERRE ----
 ("La lección de 2008 y de 2013 es la misma: si algún día te avisan, no mires por la ventana. Aléjate de ella.", ('clip', 'ventana_mujer', 4, (1.32, 0.62, 0.4)), dict(acto=9, g=1, rot='ALÉJATE DE LA VENTANA', rec=1)),
 ("¿Y tú qué harías con 20 horas de aviso? Te leo en los comentarios.", ('texto', '¿QUÉ HARÍAS EN 20 HORAS?', 'n:iberia_3'), dict()),
 ("Y si te ha gustado mirar hacia arriba, suscríbete: el próximo experimento ya está en marcha.", ('foto', 'n:iberia_2', 'out'), dict()),
]
WPM = 150


def plan():
    """Tiempos: palabras a 150 ppm + pausa de frase + silencios previos (s). Devuelve [(t0, t1, i)] y las palabras con su tiempo."""
    t = 0.4; seg = []; pal = []
    for i, (txt, vis, op) in enumerate(S):
        t += op.get('s', 0)
        if txt == 'LOGO':
            seg.append((t, t + 1.5, i)); t += 1.5; continue            # norma de marca 27/12: logo tras el gancho ~1,5 s
        if vis[0] == 'cap':
            seg.append((t, t + 3.0, i)); t += 3.0; continue            # 0,7 s de stinger de logo + tarjeta
        ws = txt.split()
        if str(i) in VOZT:                                            # v8: tiempos de la LOCUCIÓN REAL (AUDIO/tiempos.json, alinear.py)
            bq, a_, b_ = VOZT[str(i)]; vd = b_ - a_; VOZ.append((t, bq, a_, b_))
            d = max(vd + 0.1, op.get('dur', 0), 1.0)
            if txt == 'Silencio.': d = max(vd + 0.6, 1.6)
            pesos = [max(2, len(w)) for w in ws]; acc = 0
            for w, q in zip(ws, pesos): pal.append((w, t + vd * acc / sum(pesos), i)); acc += q
            seg.append((t, t + d, i)); t += d; continue
        d = max(1.6, len(ws) * 60 / WPM)
        if txt == 'Silencio.': d = 1.6
        d = max(d, op.get('dur', 0))
        for k, w in enumerate(ws): pal.append((w, t + k * d / len(ws), i))
        seg.append((t, t + d + 0.25, i)); t += d + 0.25
    return seg, pal, t + 18.0                                         # + pantalla final


AUD = os.path.join(VID, 'AUDIO'); VOZ = []
VOZT = json.load(open(os.path.join(AUD, 'tiempos.json'))) if os.path.exists(os.path.join(AUD, 'tiempos.json')) and os.environ.get('SIN_VOZ') != '1' else {}


SEG, PAL, TOTAL = plan()


NDIR = os.path.join(VID, 'MATERIAL', 'nasa'); NASA = json.load(open(os.path.join(NDIR, 'nasa.json'))) if os.path.exists(os.path.join(NDIR, 'nasa.json')) else {}
# Sustituciones: la imagen prevista no tiene licencia libre accesible → imagen real de la NASA (dominio público) o de Commons ya verificada.
ALIAS = {'Starry Night at La Silla': 'n:perseidas_1', 'Comet ISON Oct 08 2013': 'n:observatorio_0', 'Detection- What': 'n:pdco_0', 'Corcovado sunset silhouette': 'n:cupula_0',
         'Iberian Peninsula at Night': 'n:iberia_3', 'Astronomy Amateur 3 V2': 'n:perseidas_2', 'First Hint of Sunrise From Space': 'n:amanecer_2', 'Eumetsat-composite-2008TC3-impact': 'n:bolido_0',
         'Beneath the Milky Way': 'n:perseidas_0', 'Meteorite hunting in Mojave desert': 'n:crater_0', 'Outreach, one of the most': 'n:perseidas_3', 'Cheljabinsk meteorite fragment': 'n:meteorito_3',
         'Hand held phones': 'n:espana_noche_1', '2008TC3-groundpath-rev': 'n:iberia_0', 'Iberia Europe satfoto 2014067': 'n:iberia_0', 'ESA ESRIN Vega': 'n:control_3', 'NASA-Logo-at-JPL': 'n:goldstone_1',
         'Goldstone DSN antenna': 'n:goldstone_0', 'Penultimate image of Dimorphos': 'n:asteroide_0', 'DART Sets Sights': 'n:observatorio_0', 'ELG webcam record of 2008 TC3': 'n:asteroide_0',
         'Bolide': 'n:bolido_0', 'Chelyabinsk meteor trace 15-02-2013': 'n:bolido_1', '2013 Chelyabinsk meteor trace': 'n:bolido_0', 'SmallAsteroidImpacts-Frequency': 'n:bolido_0',
         'Trajectory of Chelyabinsk meteoroid': 'n:amanecer_4', 'Below Bethesda Terrace': 'n:cupula_2', 'Chelyabinsk meteor event consequences in Drama Theatre': 'n:espana_noche_3',
         'Madrid,_Spain_ESA': 'n:madrid_1', '(Castillejos) Vista de Madrid': 'n:madrid_3', 'Blinds-Aluminium-50mm-Kitchen': 'n:cupula_3', 'Bottled water': 'n:cupula_4', 'Luhrs Tower Hallway': 'n:cupula_1',
         'Family watching television 1958': 'n:control_1', 'M-30 (Madrid, Spain) 04': 'n:espana_noche_2', 'Edificio España - 05': 'n:ciudad_noche_3', 'Tunguska_and_Chelyabinsk_meteoroid_size': 'n:asteroide_2',
         '2024 YR4 JWST NIRCam': 'n:asteroide_0', '2024 YR4 risk corridor': 'n:didymos_0', 'DART inside the payload fairing': 'n:dartsc_2', 'Dimorphos from DART aprox. 3 sec before impact': 'n:dartimp_0',
         'Aftermath of DART Collision': 'n:dartimp_1', 'Webb and Hubble Capture Detailed Views of DART Impact': 'n:dartimp_4', 'Meteorite Saint-Pierre-le-Viger': 'n:meteorito_3', 'Sar2667': 'Sar2667'}


DESC = {'n:observatorio_0': 'Asteroide 2012 DA14 visto desde Australia (2013)', 'n:bolido_0': 'Bólido real sobre el mar de Bering (2018), satélite Terra', 'n:bolido_1': 'Bólido real sobre el mar de Bering (2018), satélite Terra',
        'n:control_0': 'Control de misión de la NASA (archivo)', 'n:control_1': 'Control de misión de la NASA (archivo)', 'n:control_2': 'Control de misión de la NASA (archivo)', 'n:control_3': 'Control de misión de la NASA (archivo)',
        'n:pdco_0': 'Oficina de Defensa Planetaria de la NASA', 'n:pdco_1': 'Oficina de Defensa Planetaria de la NASA', 'n:goldstone_0': 'Antena de Goldstone (NASA/JPL), California', 'n:goldstone_1': 'Antena de Goldstone (NASA/JPL), California',
        'n:goldstone_2': 'Antena de Goldstone (NASA/JPL), California', 'n:didymos_0': 'Órbita del asteroide Didymos (NASA)', 'n:asteroide_0': 'Ilustración de asteroides (NASA)', 'n:meteorito_3': 'Meteorito (NASA)',
        'n:dartimp_1': 'Equipo de DART (NASA/APL), 2022', 'n:dartimp_2': 'Equipo de DART (NASA/APL), 2022', 'n:dartimp_3': 'Equipo de DART (NASA/APL), 2022', 'n:dartimp_4': 'Equipo de DART (NASA/APL), 2022', 'n:dartimp_5': 'Equipo de DART (NASA/APL), 2022',
        'n:iberia_0': 'La península desde la ISS', 'n:iberia_2': 'La península desde la ISS', 'n:iberia_3': 'Madrid de noche desde la ISS', 'n:perseidas_0': 'Perseidas', 'n:perseidas_1': 'Perseidas', 'n:perseidas_2': 'Perseidas', 'n:perseidas_3': 'Perseidas'}


def busca(clave):
    clave = ALIAS.get(clave, clave)
    if clave.startswith('n:'):
        m = NASA.get(clave[2:])
        if m and os.path.exists(os.path.join(NDIR, m['archivo'])):
            a = re.sub(r'\s+', ' ', m.get('autor') or '').strip()
            if clave in DESC: return os.path.join(NDIR, m['archivo']), DESC[clave] + ' · NASA · dominio público'
            return os.path.join(NDIR, m['archivo']), 'NASA' + (' · ' + a[:50] if a and 'NASA' not in a[:6] else (' · ' + a[:50] if a else '')) + ' · dominio público'
        return None, None
    for k, v in LIC.items():
        if clave.lower().replace('_', ' ') in k.lower() and v.get('archivo') and os.path.exists(os.path.join(RDIR, v['archivo'])): return os.path.join(RDIR, v['archivo']), credito(k, v)
    return None, None


def credito(k, v):
    a = re.sub(r'\s+', ' ', v.get('autor') or '').strip(); l = v.get('licencia') or ''
    l = 'dominio público' if ('public' in l.lower() or 'Public_domain' in l or v.get('dominio_publico')) and 'creativecommons' not in l else re.sub(r'.*licenses/([a-z\-]+)/([\d.]+).*', lambda m: 'CC ' + m.group(1).upper() + ' ' + m.group(2), l)
    return (a[:60] + ' · ' if a else '') + (l or 'Wikimedia Commons')


_cache = {}


def img(clave, w=int(W * 1.3)):
    if clave in _cache: return _cache[clave]
    f, cr = busca(clave)
    if not f: f, cr = (APOLLO, 'NASA · dominio público') if os.path.exists(APOLLO) else (None, None)
    if not f: im = Image.new('RGB', (W, H), (10, 14, 30))
    else:
        im = Image.open(f).convert('RGB'); r = max(w / im.width, int(H * 1.3) / im.height); im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
        im = ImageEnhance.Contrast(im).enhance(1.06)
    _cache[clave] = (im, cr); return _cache[clave]


def kb(clave, u, mov):
    im, cr = img(clave); iw, ih = im.size; e = lambda x: x * x * (3 - 2 * x)
    z = {'in': 1 + 0.15 * e(u), 'in2': 1.05 + 0.14 * e(u), 'out': 1.16 - 0.15 * e(u),   # 28/12: más movimiento (sin subtítulos grabados que lo disimulen)
          'izq': 1.07, 'der': 1.07, 'sube': 1.07, 'tiembla': 1.08}[mov]
    cw, ch = W * (iw / (W * 1.3)) / z, H * (ih / (H * 1.3)) / z; cw, ch = min(cw, iw), min(ch, ih)
    fx = {'izq': 0.75 - 0.5 * u, 'der': 0.25 + 0.5 * u}.get(mov, 0.5); fy = (0.8 - 0.6 * u) if mov == 'sube' else 0.5
    x0, y0 = (iw - cw) * fx, (ih - ch) * fy
    if mov == 'tiembla': x0 += math.sin(u * 90) * 8 * (1 - u); y0 += math.cos(u * 77) * 6 * (1 - u)
    return im.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch)), cr


PDIR = os.path.join(VID, 'MATERIAL', 'pixabay'); PIX = json.load(open(os.path.join(PDIR, 'pixabay.json'))) if os.path.exists(os.path.join(PDIR, 'pixabay.json')) else {}
_lect = {}


class Clip:
    def __init__(self, clave, ini):
        self.f = os.path.join(PDIR, 'hd', clave + '.mp4'); self.ini = ini; self.n = -1; self.ult = None; self.p = None; self._abre()

    def _abre(self):
        if self.p: self.p.kill()
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(self.ini), '-i', self.f, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE); self.n = -1

    def get(self, k):
        if k < self.n: self._abre()
        while self.n < k:
            b = self.p.stdout.read(W * H * 3)
            if len(b) < W * H * 3:
                self.p.kill(); self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', self.f, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
                b = self.p.stdout.read(W * H * 3)
                if len(b) < W * H * 3: break
            self.ult = Image.frombytes('RGB', (W, H), b); self.n += 1
        return self.ult or Image.new('RGB', (W, H), (0, 0, 0))


def clip(clave, ini, dt, u, enc=None):
    key = (clave, ini)
    if key not in _lect:
        if len(_lect) > 6:
            for kk in list(_lect)[:3]: _lect[kk].p.kill(); del _lect[kk]
        _lect[key] = Clip(clave, ini)
    im = _lect[key].get(int(dt * FPS))
    m = PIX.get(clave, {}); cr = 'Pixabay · ' + (m.get('autor') or '') if m else 'Pixabay'
    if enc:
        z = enc[0] + 0.04 * u; cw, ch = W / z, H / z; x0 = min(W - cw, max(0, enc[1] * W - cw / 2)); y0 = min(H - ch, max(0, enc[2] * H - ch / 2))
        return im.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch)), cr
    z = 1.02 + 0.04 * u; cw, ch = W / z, H / z
    return im.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2)), cr


_vin = {}


def vineta(img):
    if 'v' not in _vin:
        y, x = np.mgrid[0:H, 0:W]; d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2); _vin['v'] = (1 - 0.25 * np.clip(d - 0.6, 0, 1) ** 1.6)[..., None]
    return Image.fromarray(np.clip(np.asarray(img).astype(np.float32) * _vin['v'], 0, 255).astype(np.uint8))


BENNU = os.path.join(MARCA, 'anim3d', 'fotogramas', 'ast_bennu')


def bennu(esc, u):
    a, n = {'acerca': (0, 175), 'pasa': (175, 125), 'detalle': (300, 175)}[esc]
    f = os.path.join(BENNU, '%05d.jpg' % (a + min(n - 1, int(u * n))))
    return Image.open(f).convert('RGB'), 'Modelo 3D real del asteroide Bennu (NASA, dominio público) · luz HDRI Poly Haven (CC0)'


def plano(vis, u, dt):
    if vis[0] == 'bennu': return bennu(vis[1], u)
    if vis[0] == 'foto': return kb(vis[1], u, vis[2])
    if vis[0] == 'globo': return globo(vis[1], u)
    if vis[0] == 'clip': return clip(vis[1], vis[2], dt, u, vis[3] if len(vis) > 3 else None)
    if vis[0] == 'pen': return pen(vis[1], vis[2] + (vis[3] - vis[2]) * u if len(vis) > 2 else u)
    if vis[0] == 'bol': return bol(vis, u, dt)
    if vis[0] == 'med':
        b, cr = kb(vis[1], u, 'in2'); return v4fx.medidas(b, u), cr
    if vis[0] == 'tung': return tung(u)
    if vis[0] == 'nube': return nube(vis[1], u)
    if vis[0] == 'orb': return orb(u, vis[1] if len(vis) > 1 else 0), None
    if vis[0] in ('ret', 'med3', 'elip'):
        b, cr = kb('n:observatorio_0', u, 'in'); return graf(vis[0], b, u), cr
    if vis[0] == 'comp': return comp(vis[1], vis[2] + (vis[3] - vis[2]) * u)
    if vis[0] == 'par': return par(vis[1], u)
    return Image.new('RGB', (W, H), (0, 0, 0)), None


PEN = os.path.join(MARCA, 'anim3d', 'fotogramas', 'ast_pen')


def pen(esc, u):
    a, n = {'contorno': (0, 150), 'estrecha': (150, 225), 'impacto': (375, 175), 'estrecha2': (550, 225)}[esc]
    f = os.path.join(PEN, '%05d.jpg' % (a + min(n - 1, max(0, int(u * n)))))
    return Image.open(f).convert('RGB'), 'Globo: NASA Blue Marble (CC BY-SA 3.0) · límites: Natural Earth (dominio público)' + (' · bólido: recreación' if esc == 'impacto' else '')


COMP = os.path.join(MARCA, 'anim3d', 'fotogramas', 'ast_comp')


def comp(esc, u):
    a, n = {'cono': (0, 300), 'detalle': (300, 150), 'rompe': (450, 150)}[esc]
    f = os.path.join(COMP, '%05d.jpg' % (a + min(n - 1, max(0, int(u * n)))))
    return Image.open(f).convert('RGB'), 'Gráfico propio: compresión del aire ante una roca (forma: modelo 3D de Bennu, NASA)'


NUBE = os.path.join(MARCA, 'anim3d', 'fotogramas', 'ast_nube')


def nube(esc, u):
    a, n = {'nace': (0, 150), 'cuenta': (150, 250), 'franja': (400, 125), 'encoge': (525, 150), 'converge': (675, 200)}[esc]
    f = os.path.join(NUBE, '%05d.jpg' % (a + min(n - 1, max(0, int(u * n)))))
    return Image.open(f).convert('RGB'), 'Gráfico propio: asteroides virtuales (concepto de NASA/JPL CNEOS, Sentry) · globo NASA Blue Marble (CC BY-SA 3.0)'


def graf(tipo, base, u):
    """Gráficos del tramo «¿cómo saben dónde va a caer?»: retícula de una observación, 3 medidas → cientos, y elipses de error."""
    im = base.convert('RGBA'); ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov); cx, cy = W * 0.5, H * 0.5
    if tipo == 'ret':
        a = min(1, u / 0.25); r = 90 + 60 * (1 - a)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 212, 0, int(255 * a)), width=4)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): d.line([(cx + dx * (r - 25), cy + dy * (r - 25)), (cx + dx * (r + 45), cy + dy * (r + 45))], fill=(255, 212, 0, int(255 * a)), width=4)
        b1 = min(1, max(0, (u - 0.3) / 0.15)); b2 = min(1, max(0, (u - 0.6) / 0.15))
        if b1: d.text((cx + 170, cy - 70), 'POSICIÓN EN EL CIELO', font=FB(48), fill=(255, 255, 255, int(255 * b1)), stroke_width=4, stroke_fill=(0, 0, 0, int(255 * b1)))
        if b2: d.text((cx + 170, cy + 10), 'HORA EXACTA', font=FB(48), fill=(255, 212, 0, int(255 * b2)), stroke_width=4, stroke_fill=(0, 0, 0, int(255 * b2)))
    else:
        rng = np.random.default_rng(5); n = 3 if tipo == 'elip' else (3 if u < 0.45 else int(3 + 140 * min(1, (u - 0.45) / 0.4)))
        xs = np.linspace(0.18, 0.82, max(n, 3)) if n <= 3 else np.sort(rng.uniform(0.15, 0.85, n)); xs = xs[:n]
        for i, x in enumerate(xs):
            y = 0.62 - 0.3 * x + (rng.normal(0, 0.012) if n > 3 else 0); px, py = x * W, y * H
            if tipo == 'elip':
                aa = min(1, max(0, (u - 0.15 - 0.12 * i) / 0.2))
                for k in range(6, 0, -1): rx, ry = 70 * k / 6, 30 * k / 6; d.ellipse([px - rx, py - ry, px + rx, py + ry], fill=(255, 90, 70, int(28 * aa)))
            r = 10 if n <= 3 else 5; d.ellipse([px - r, py - r, px + r, py + r], fill=(255, 255, 255, 255), outline=(255, 70, 60, 255), width=3 if n <= 3 else 1)
        if tipo == 'med3' and u > 0.15:
            L = min(1, (u - 0.15) / 0.25); d.line([(0.1 * W, (0.62 - 0.03) * H), ((0.1 + 0.8 * L) * W, (0.62 - 0.3 * (0.1 + 0.8 * L) - 0.0 + 0.0) * H)], fill=(255, 212, 0, 230), width=6 if n <= 3 else 3)
        if tipo == 'elip' and u > 0.6:
            d.text((0.5 * W - 330, 0.16 * H), 'MARGEN DE ERROR', font=FB(64), fill=(255, 120, 100, 255), stroke_width=5, stroke_fill=NEGRO)
    im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(3))); im.alpha_composite(ov); return im.convert('RGB')


_ORB = {}
def orb(u, var=0):
    """Esquema propio (v10) en lugar del diagrama de la NASA con rótulos en inglés: órbitas de los planetas interiores con rótulos
    en castellano y una maraña de órbitas de asteroides cercanos (perihelio < 1,3 UA, definición de NEO). Nítido a 1920 px."""
    Z = 1.12; LW, LH = int(W * Z), int(H * Z); UA = 250 * Z; cx, cy = LW / 2, LH / 2
    if var not in _ORB:
        rng = np.random.default_rng(11 + var); capa = Image.new('RGBA', (LW, LH), (4, 14, 30, 255)); d = ImageDraw.Draw(capa, 'RGBA'); th = np.linspace(0, 2 * np.pi, 200)
        for _ in range(900):
            q = rng.uniform(0.35, 1.3); a = q + rng.uniform(0.05, 2.6); e = 1 - q / a; w = rng.uniform(0, 2 * np.pi)
            r = a * (1 - e * e) / (1 + e * np.cos(th)); x, y = r * np.cos(th + w), r * np.sin(th + w) * 0.93
            d.line(list(zip(cx + x * UA, cy + y * UA)), fill=(80, 160, 215, 17), width=1)
        _ORB[var] = capa
    z = 1 + 0.06 * u; cw, ch = LW / z, LH / z; x0, y0 = (LW - cw) / 2, (LH - ch) / 2   # capa a 1,12× → siempre se reduce, nunca se amplía
    im = _ORB[var].resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch)).convert('RGBA')
    k = W / cw; ua = UA * k; ox, oy = W / 2, H / 2; d = ImageDraw.Draw(im, 'RGBA')
    PL = [('Mercurio', 0.387, 4.15), ('Venus', 0.723, 1.62), ('Tierra', 1.0, 1.0), ('Marte', 1.524, 0.53)]
    for n_, a, f in PL:
        r = a * ua; d.ellipse((ox - r, oy - r * 0.93, ox + r, oy + r * 0.93), outline=(255, 255, 255, 230 if n_ == 'Tierra' else 150), width=5 if n_ == 'Tierra' else 3)
        ang = 0.9 + var * 2.1 + f * u * 0.5 + a * 1.7; px, py = ox + r * math.cos(ang), oy + r * 0.93 * math.sin(ang)
        d.ellipse((px - 9, py - 9, px + 9, py + 9), fill=(255, 255, 255, 255))
        d.text((px + 16, py - 22), n_, font=FB(40), fill=(255, 255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
    for rr, al in ((34, 40), (24, 90), (15, 255)): d.ellipse((ox - rr, oy - rr, ox + rr, oy + rr), fill=(255, 220, 60, al))
    d.text((ox + 30, oy + 18), 'Sol', font=FB(36), fill=(255, 220, 60, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
    return im.convert('RGB')


MAPU = {'abre': ('suelo', 0.30, 0.85), 'soles': ('suelo', 0.53, 1.0), 'calma': ('suelo', 0.88, 1.0), 'entrada': ('previo', 0.0, 0.72)}


def bol(vis, u, dt):
    esc, src, ini = vis[1], vis[2], vis[3]
    if esc in MAPU: esc, a, b = MAPU[esc]; uu = a + (b - a) * u
    else: uu = u
    base, cr = kb(src, u, 'in') if src.startswith('n:') or src in LIC or ' ' in src else clip(src, ini, dt, u)
    return v4fx.bolido(base, uu, esc), cr + ' · bólido: recreación'


def tung(u):
    im, (cx, cy) = v4fx.mapa_tunguska(u, os.path.join(VID, 'MATERIAL', 'provincias_ne.json')); d = ImageDraw.Draw(im)
    a = min(1, max(0, (u - 0.25) / 0.2))
    if a > 0: d.text((cx + 40, cy - 250), 'COMUNIDAD DE MADRID', font=FB(40), fill=(255, 190, 60), stroke_width=4, stroke_fill=NEGRO)
    d.text((cx + 22, cy - 18), 'Madrid', font=FB(36), fill=BLANCO, stroke_width=4, stroke_fill=NEGRO)
    b = min(1, max(0, (u - 0.7) / 0.15))
    if b > 0:
        d.text((cx - 330, cy + 170), 'Tunguska: 2.150 km²', font=FB(54), fill=(255, 120, 100), stroke_width=5, stroke_fill=NEGRO)
        d.text((cx - 330, cy + 236), 'Unas 3,5 veces el municipio de Madrid', font=FB(38), fill=BLANCO, stroke_width=4, stroke_fill=NEGRO)
    return im, 'Límites: Natural Earth (dominio público) · círculo de superficie equivalente'


_capas = {}


def par(clave, u):
    im, cr = img(clave)
    if clave not in _capas: _capas[clave] = v4fx.capas(im)
    fondo, fg, m = _capas[clave]; iw, ih = im.size; e = u * u * (3 - 2 * u)
    def rec(src, z, fx):
        cw, ch = min(iw, W * (iw / (W * 1.3)) / z), min(ih, H * (ih / (H * 1.3)) / z); x0, y0 = (iw - cw) * fx, (ih - ch) * 0.55
        return src.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
    zf, ff = 1.04 + 0.20 * e, 0.5 + 0.10 * e
    return Image.composite(rec(fg, zf, ff), rec(fondo, 1.04 + 0.025 * e, 0.5 - 0.03 * e), rec(m, zf, ff)), cr


def globo(esc, u):
    base = {'gira': (0, 200), 'linea': (200, 150), 'linea2': (200, 150), 'franja': (350, 200), 'franja2': (350, 200), 'acerca': (550, 125)}[esc]
    k = base[0] + min(base[1] - 1, int(u * base[1])) if esc not in ('linea2', 'franja2') else base[0] + base[1] - 1 - int((1 - u) * 20)
    f = os.path.join(GLOBO, '%05d.jpg' % max(0, k))
    return (Image.open(f).convert('RGB') if os.path.exists(f) else Image.new('RGB', (W, H), (5, 8, 18))), 'Globo: NASA Blue Marble (CC BY-SA 3.0)'


def texto_c(d, s, y, tam, col=BLANCO, sombra=True):
    f = FB(tam); w = d.textlength(s, font=f)
    while w > W - 160 and tam > 40: tam -= 6; f = FB(tam); w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=col, stroke_width=max(4, tam // 14), stroke_fill=NEGRO); return w


CRED = set()
CREDITOS_FINAL = ['Imágenes: NASA (dominio público) · globo con NASA Blue Marble (CC BY-SA 3.0) · límites: Natural Earth (dominio público)',
                  'Wikimedia Commons: Mount Lemmon Observatory y expedición de Kulik a Tunguska (dominio público)',
                  'Modelo 3D de Bennu (NASA) · iluminación Poly Haven (CC0) · vídeo: Pixabay (Pixabay Content License)',
                  'Bólido y escenas de impacto: recreación propia · Sonido y música: propios']
SUBS_GRABADOS = os.environ.get('SUBS_GRABADOS') == '1'
_LC = {}
def logo_fr(kk, esc=1.0):
    """Fotograma kk (0-29) de la moneda 3D del logo (MARCA/anim3d/logo3d.html), escalado; centro de la moneda = centro del lienzo."""
    kk = max(0, min(29, int(kk))); c = (kk, round(esc, 3))
    if c not in _LC:
        L = Image.open(os.path.join(LOGO, '%05d.png' % kk)).convert('RGBA')
        _LC[c] = L if esc == 1.0 else L.resize((int(W * esc), int(H * esc)), Image.LANCZOS)
        if len(_LC) > 200: _LC.pop(next(iter(_LC)))
    return _LC[c]

def pon_logo(im, kk, esc, cx, cy, alfa=1.0):
    L = logo_fr(kk, esc)
    if alfa < 1: L = L.copy(); L.putalpha(L.getchannel('A').point(lambda a: int(a * alfa)))
    im.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))

FONDO_CONT = {'H−19:00': 'n:perseidas_3', 'H−12:00': 'n:iberia_3', 'H−6:00': 'n:madrid_1'}

def frame(i):
    t = i / FPS
    if t >= TOTAL - 18:
        u = (t - (TOTAL - 18)) / 18; base, _ = clip('madrid_noche', 4, t - (TOTAL - 18), u); im = ImageEnhance.Brightness(base).enhance(0.6).convert('RGBA')
        d = ImageDraw.Draw(im)
        if t >= TOTAL - 4.5:                                   # rótulo de créditos (norma 27/12: créditos al final, no por plano)
            im.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 170))); pon_logo(im, 29, 0.24, W / 2, 165); d = ImageDraw.Draw(im); texto_c(d, 'CRÉDITOS', 300, 56, AMA)
            for q, l in enumerate(CREDITOS_FINAL): texto_c(d, l, 420 + q * 62, 30)
            texto_c(d, 'Lista completa en la descripción', 700, 28, (200, 200, 200))
        else:                                                  # tarjeta final con el logo grande animado (norma de marca 27/12)
            tf = t - (TOTAL - 18); al = min(1, (TOTAL - 4.5 - t) / 0.4)
            pon_logo(im, tf * FPS, 0.72 * (1 + 0.015 * math.sin(tf * 1.6)) if tf > 1.2 else 0.72, W / 2, 390, al); d = ImageDraw.Draw(im)
            if tf > 0.8:
                a2 = min(1, (tf - 0.8) / 0.4) * al; texto_c(d, 'JAGER EXPLICA', 680, 84, tuple(int(c * a2) for c in AMA))
                texto_c(d, 'PRÓXIMO EXPERIMENTO: MUY PRONTO', 800, 50, tuple(int(c * a2) for c in BLANCO))
        return vineta(im.convert('RGB'))
    cur = None
    for t0, t1, k in SEG:
        if t0 <= t < t1: cur = (t0, t1, k); break
    if cur is None:
        cur = max((s for s in SEG if s[0] <= t), key=lambda s: s[0], default=SEG[0])
    t0, t1, k = cur; txt, vis, op = S[k]; u = min(1, max(0, (t - t0) / max(0.1, t1 - t0)))
    cr = None
    if vis[0] == 'multi':
        n_ = len(vis[1]); j_ = min(n_ - 1, int(u * n_)); uu = u * n_ - j_; t0j = t0 + (t1 - t0) * j_ / n_
        base, cr = plano(vis[1][j_], uu, t - t0j); vis_eff = vis[1][j_]
    elif vis[0] in ('foto', 'globo', 'clip', 'bennu', 'pen', 'bol', 'med', 'tung', 'par', 'comp', 'nube', 'ret', 'med3', 'elip', 'orb'): base, cr = plano(vis, u, t - t0)
    elif vis[0] == 'cap': base = Image.new('RGB', (W, H), (6, 8, 14))
    elif vis[0] in ('texto', 'cont', 'ficha') and t1 - t0 > 4.2 and t - t0 > 2.8:
        fondo = vis[2] if vis[0] == 'texto' else (vis[1] if vis[0] == 'ficha' else FONDO_CONT.get(vis[1] if len(vis) > 1 else '', 'n:perseidas_0'))
        base, cr = kb(fondo, (t - t0 - 2.8) / max(0.5, t1 - t0 - 2.8), 'in'); op = dict(op); op['rot'] = vis[1] if vis[0] in ('texto', 'cont') else vis[3]; vis = ('foto', fondo, 'in')
    elif vis[0] in ('texto', 'cont', 'ficha', 'logo'):
        fondo = vis[2] if vis[0] == 'texto' else (vis[1] if vis[0] == 'ficha' else FONDO_CONT.get(vis[1] if len(vis) > 1 else '', 'n:perseidas_1'))
        b, cr = kb(fondo, u, 'izq' if (k % 2) else 'der'); base = ImageEnhance.Brightness(b.filter(ImageFilter.GaussianBlur(6))).enhance(0.5)
    else: base = Image.new('RGB', (W, H), (0, 0, 0))
    # nuevo encuadre cada ~3,2 s dentro de los planos largos (ningún plano quieto más de 4 s)
    if t1 - t0 > 4.2 and vis[0] in ('foto', 'globo', 'clip', 'par'):
        jj = int((t - t0) / 3.2) % 3
        if jj:
            z = [1.0, 1.16, 1.08][jj]; cx, cy = [(0.5, 0.5), (0.42, 0.45), (0.58, 0.56)][jj]; cw, ch = W / z, H / z
            x0 = min(W - cw, max(0, cx * W - cw / 2)); y0 = min(H - ch, max(0, cy * H - ch / 2)); base = base.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
    # punch-in en el golpe (los 0,25 s tras el inicio, si hay golpe)
    if op.get('g') and t - t0 < 0.3: z = 1.12 - 0.4 * (t - t0); cw, ch = W / z, H / z; base = base.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
    im = base.convert('RGBA'); d = ImageDraw.Draw(im)
    if op.get('tiembla') and t - t0 < 2.5:
        a_ = (1 - (t - t0) / 2.5) * 14; ox, oy = int(math.sin(t * 70) * a_), int(math.cos(t * 53) * a_); base = base.transform((W, H), Image.AFFINE, (1, 0, ox, 0, 1, oy))
        im = base.convert('RGBA'); d = ImageDraw.Draw(im)
    if op.get('flash'):
        a = max(0, 1 - abs(t - t0 - 0.6) / 0.5) * (0.95 if op['flash'] == 1 else 0.8); im.alpha_composite(Image.new('RGBA', (W, H), (255, 250, 230, int(255 * a)))); d = ImageDraw.Draw(im)
    if vis[0] == 'texto':
        pop = min(1, (t - t0) / 0.2); texto_c(d, vis[1], H / 2 - 90 + (1 - pop) * 30, int(150 * (0.85 + 0.15 * pop)), AMA)
    elif vis[0] == 'cont':
        pop = min(1, (t - t0) / 0.25); s = vis[1]; f = FB(int(190 * (0.9 + 0.1 * pop))); w = d.textlength(s, font=f)
        d.rounded_rectangle(((W - w) / 2 - 50, H / 2 - 150, (W + w) / 2 + 50, H / 2 + 90), 30, fill=(10, 12, 24, 210), outline=AMA, width=6)
        d.text(((W - w) / 2, H / 2 - 135), s, font=f, fill=AMA); texto_c(d, 'CUENTA ATRÁS PARA EL IMPACTO', H / 2 + 110, 44)
    elif vis[0] == 'ficha':
        ph, _ = img(vis[1]); pop = min(1, (t - t0) / 0.3); x = int(-700 + 820 * (1 - (1 - pop) ** 3))
        card = Image.new('RGBA', (1500, 640), (245, 238, 220, 255)); cd = ImageDraw.Draw(card); thumb = ph.copy(); thumb.thumbnail((760, 560)); card.paste(thumb, (40, 40))
        cd.text((850, 70), 'EXPEDIENTE', font=FB(46), fill=(150, 40, 30)); cd.text((850, 150), vis[2], font=FB(110), fill=(20, 20, 20)); cd.text((850, 300), vis[3], font=FB(64), fill=(180, 30, 20))
        cd.rectangle((850, 400, 1440, 408), fill=(150, 40, 30)); im.alpha_composite(card.rotate(-2, expand=True, fillcolor=(0, 0, 0, 0)), (x + 60, 190)); d = ImageDraw.Draw(im)
    elif vis[0] == 'cap':
        # stinger de logo (norma de marca 27/12): la moneda entra girando en 0,7 s, siempre igual, y queda sobre el título
        ts_ = t - t0; out = min(1, (t1 - t) / 0.3); pon_logo(im, ts_ / 0.7 * 29, 0.42, W / 2, 250, out); d = ImageDraw.Draw(im)
        tc = max(0, ts_ - 0.55); al = min(1, tc / 0.3) * out; col = lambda c: tuple(int(x * al) for x in c)
        if al > 0.04: texto_c(d, f'CAPÍTULO {vis[1]}', H / 2 - 100 + (1 - min(1, tc / 0.3)) * 12, 56, col(AMA)); texto_c(d, vis[2].upper(), H / 2 - 20, 130, col(BLANCO)) if al > 0.04 else None
        d.rectangle((W / 2 - 220 * al, H / 2 + 150, W / 2 + 220 * al, H / 2 + 156), fill=col(AMA))
    elif vis[0] == 'logo':
        kk = int((t - t0) * FPS); out = min(1, (t1 - t) / 0.15)
        pon_logo(im, kk, 1.0, W / 2, H / 2, out); d = ImageDraw.Draw(im)
        if kk > 14: texto_c(d, 'JAGER EXPLICA', 900, 72, tuple(int(c * out) for c in AMA))
    if op.get('rot'):
        pop = min(1, (t - t0) / 0.32); dx = int((1 - pop) * 10); f = FB(80); s = op['rot']
        mnum = re.search(r'\d[\d.]*', s)
        if mnum and (t - t0) < 0.7 and '·' not in s and ',' not in s:
            v = int(mnum.group().replace('.', '')); cur = int(v * min(1, (t - t0) / 0.7)); txtn = f'{cur:,}'.replace(',', '.') if '.' in mnum.group() else str(cur); s = s[:mnum.start()] + txtn + s[mnum.end():]
        w = d.textlength(s, font=f)
        d.rounded_rectangle((70 - dx, 150, 70 - dx + w + 60, 262), 16, fill=(255, 212, 0, int(235 * pop))); d.text((100 - dx, 158), s, font=f, fill=(0, 0, 0, int(255 * pop)))
    if op.get('cr'):
        x, y, r = op['cr']; rr = r * W * (0.8 + 0.2 * math.sin(t * 6)); d.ellipse((x * W - rr, y * H - rr, x * W + rr, y * H + rr), outline=CORAL, width=8)
    if op.get('alerta'):
        d.rounded_rectangle((W / 2 - 520, 300, W / 2 + 520, 620), 34, fill=(30, 30, 34, 235), outline=CORAL, width=6)
        d.text((W / 2 - 470, 330), 'ALERTA · PROTECCIÓN CIVIL', font=FB(56), fill=CORAL)
        d.text((W / 2 - 470, 430), 'Posible caída de un objeto del cielo.', font=FB(44), fill=BLANCO); d.text((W / 2 - 470, 500), 'Aléjese de las ventanas.', font=FB(44), fill=AMA)
    if op.get('nota'):
        d.text((70, H - 150), op['nota'], font=FB(30), fill=(255, 255, 255, 230), stroke_width=3, stroke_fill=NEGRO)
    # contador permanente desde la H−20
    cont = None
    for tt0, tt1, kk in SEG:
        if tt0 > t: break
        if S[kk][2].get('cont'): cont = S[kk][2]['cont']
        if S[kk][1][0] == 'cont': cont = S[kk][1][1]
    if cont and vis[0] != 'cont':
        cs = cont if len(cont) <= 7 else cont[:7]; fw = d.textlength(cs, font=FB(48)); d.rounded_rectangle((40, 36, 80 + fw, 106), 14, fill=(10, 12, 24, 200)); d.text((60, 44), cs, font=FB(48), fill=AMA)
    # subtítulos grabados: DESACTIVADOS por decisión de Christian (28/12/2026): van como .srt que se sube a YouTube
    ws = [p for p in PAL if p[2] == k] if (SUBS_GRABADOS and vis[0] != 'cap') else []
    if ws:
        j = max([n for n, p in enumerate(ws) if p[1] <= t + 0.02] or [0]); g0 = j - j % 3; grupo = ws[g0:g0 + 3]
        s = ' '.join(p[0] for p in grupo); f = FB(64); w = d.textlength(s, font=f); x = (W - w) / 2
        for n, p in enumerate(grupo):
            pal_ = p[0] + ' '; col = AMA if (g0 + n == j) else BLANCO
            d.text((x, H - 230), pal_, font=f, fill=col, stroke_width=7, stroke_fill=NEGRO); x += d.textlength(pal_, font=f)
    if cr: CRED.add(cr)                                     # sin pie de fuente en pantalla: va a CREDITOS_IMAGEN.txt y al rótulo final
    if op.get('rec'): d.text((W - 220, 40), 'RECREACIÓN', font=FB(26), fill=(255, 255, 255, 170), stroke_width=2, stroke_fill=NEGRO)
    out = im.convert('RGB')
    # transición: whip/zoom en el cambio de plano (0,15 s)
    return vineta(out)


def video():
    n = int(TOTAL * FPS); mudo = os.path.join(SAL, 'piloto_ast_mudo.mp4')
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-vf', 'lut3d=' + A.lut_canal() + ',format=yuv420p', '-c:v', 'libx264', '-preset', 'fast', '-crf', '19', mudo], stdin=subprocess.PIPE)
    for i in range(n):
        pr.stdin.write(frame(i).tobytes())
        if i % 1500 == 0: print('fotograma', i, 'de', n, flush=True)
    pr.stdin.close(); pr.wait(); print('vídeo listo', mudo)


def musica(dur, semilla, bpm, trans, suave=False):
    out = np.zeros(int(dur * SR)); rng = np.random.default_rng(semilla); beat = 60 / bpm
    esc = [m + trans for m in [57, 60, 62, 64, 67, 69, 72]]
    PROG = [[[45, 52, 57], [41, 48, 53], [43, 50, 55], [40, 47, 52]], [[45, 52, 57], [43, 50, 55], [41, 48, 53], [43, 50, 55]], [[41, 48, 53], [43, 50, 55], [45, 52, 57], [45, 52, 57]],
            [[38, 45, 50], [41, 48, 53], [45, 52, 57], [40, 47, 52]], [[45, 52, 57], [40, 47, 52], [41, 48, 53], [38, 45, 50]]]
    tt, j = 0.0, 0
    while tt < dur - 0.2:
        sec = int(tt // 40); acs = [[x + trans for x in ac] for ac in PROG[(semilla + sec) % len(PROG)]]   # cada ~40 s cambia la progresión: variación en temas largos
        ac = acs[(j // 8) % 4]
        notas = [(ac[0] - 12, 2.4, 0.22, 0)] if j % 4 == 0 else []
        if not suave and j % (2 if sec % 2 == 0 else 3) == 1: notas.append((esc[rng.integers(0, 7)] + (12 if sec % 2 == 0 else 24), 0.5, 0.08 if sec % 2 == 0 else 0.05, 0))
        for m, dd, amp, dt in notas:
            f = 440 * 2 ** ((m - 69) / 12); i0 = int((tt + dt) * SR); L = min(int(dd * SR), len(out) - i0)
            if L > 0:
                x = np.arange(L) / SR; env = np.minimum(1, x / 0.08) * np.exp(-x * 1.6)
                out[i0:i0 + L] += amp * env * (np.sin(2 * np.pi * f * x) + 0.3 * np.sin(4 * np.pi * f * x + 0.3) + 0.15 * np.sin(6 * np.pi * f * x))
        if not suave:                                                    # pulso grave
            i0 = int(tt * SR); L = min(int(0.25 * SR), len(out) - i0)
            if L > 0: x = np.arange(L) / SR; out[i0:i0 + L] += 0.12 * np.sin(2 * np.pi * 50 * x) * np.exp(-x * 14)
        tt += beat; j += 1
    x = np.arange(len(out)) / SR; out += 0.04 * np.sin(2 * np.pi * (110 + trans) * x) * (0.6 + 0.4 * np.sin(2 * np.pi * x / 6))
    return out / max(1e-6, np.abs(out).max())


def audio():
    n = int(TOTAL * SR); mus = np.zeros(n)
    actos = [(S[k][2]['acto'], t0) for t0, _, k in SEG if 'acto' in S[k][2]] + [(99, TOTAL - 18)]
    estilos = {0: (66, -2, True), 1: (84, 0, False), 2: (92, 2, False), 3: (76, -3, True), 4: (96, 0, False), 5: (100, 2, False), 6: (88, -1, False),
               7: (80, -2, True), 8: (104, 3, False), 9: (110, 1, False), 10: (78, -4, True), 11: (60, -5, True), 12: (84, 0, False), 99: (72, 0, True)}
    for (a, t0), (_, t1) in zip(actos, actos[1:] + [(0, TOTAL)]):
        bpm, tr, sv = estilos.get(a, (84, 0, False)); m = musica(t1 - t0, 30 + a, bpm, tr, sv)
        i0 = int(t0 * SR); L = min(len(m), n - i0); fade = np.minimum(1, np.minimum(np.arange(L) / (0.6 * SR), (L - np.arange(L)) / (0.6 * SR)))
        mus[i0:i0 + L] += m[:L] * fade
    env = np.ones(n)
    for t0, _, k in SEG:                                                 # silencios antes de las revelaciones
        s = S[k][2].get('s', 0)
        if s: a, b = int((t0 - s) * SR), int(t0 * SR); env[max(0, a):b] = 0.05
    k = int(0.15 * SR); c = np.cumsum(np.insert(env, 0, 0.0)); sm_ = (c[k:] - c[:-k]) / k; env = np.pad(sm_, (k // 2, n - len(sm_) - k // 2), mode='edge'); mus *= env * 0.55
    import sonido_v5 as SV
    b, cortes, secos = SV.disenar(SEG, S, TOTAL, MAPU, v4fx.ESC); s = SV.mezcla(b, n)
    SV.auditoria(b, cortes, secos, os.path.join(SAL, 'AUDITORIA_SFX.md')); SV.eventos_csv(b, os.path.join(SAL, 'eventos_sfx.csv')); print('sfx', len(b.usos), 'archivos ·', secos, 'de', cortes, 'cortes en seco')
    voz = np.zeros(n)
    if VOZ:                                                           # v8: pista de voz (cada frase bajo su plano) y ducking de música y SFX
        bloques = {}
        for t0v, bq, a_, b_ in VOZ:
            if bq not in bloques:
                raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(AUD, f'bloque_{bq}.mp3'), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
                bloques[bq] = np.frombuffer(raw, np.float32).astype(np.float64)
            x = bloques[bq][int(a_ * SR):int(b_ * SR)]; f_ = int(0.015 * SR)
            if len(x) > 2 * f_: x = x.copy(); x[:f_] *= np.linspace(0, 1, f_); x[-f_:] *= np.linspace(1, 0, f_)
            i0 = int(t0v * SR); e_ = min(n, i0 + len(x)); voz[i0:e_] += x[:e_ - i0]
        rv = np.sqrt(np.mean(voz[np.abs(voz) > 1e-4] ** 2)); voz *= 0.16 / max(rv, 1e-6)      # voz a nivel de referencia
        k2 = int(0.35 * SR); c2 = np.cumsum(np.insert(np.abs(voz) > 0.01, 0, 0).astype(float)); act = (c2[k2:] - c2[:-k2]) / k2
        act = np.pad(act, (k2 // 2, n - len(act) - k2 // 2), mode='edge'); act = np.clip(act * 4, 0, 1)
        k3 = int(0.25 * SR); c3 = np.cumsum(np.insert(act, 0, 0)); act = np.pad((c3[k3:] - c3[:-k3]) / k3, (k3 // 2, 0), mode='edge')[:n]
        act = np.pad(act, (0, n - len(act)), mode='edge')
        mus *= (1 - 0.62 * act); s = s * (1 - 0.45 * act); print('voz colocada:', len(VOZ), 'frases')
    if VOZ:
        m_ = act > 0.6; fondo = mus * 0.75 + s * 0.6
        r_v = 20 * np.log10(np.sqrt(np.mean(voz[m_] ** 2)) + 1e-9); r_f = 20 * np.log10(np.sqrt(np.mean(fondo[m_] ** 2)) + 1e-9); r_l = 20 * np.log10(np.sqrt(np.mean(fondo[~m_] ** 2)) + 1e-9)
        print(f'bajo la voz: voz {r_v:.1f} dB · fondo {r_f:.1f} dB (relación {r_v - r_f:.1f} dB) · fondo sin voz {r_l:.1f} dB')
    mez = voz + mus * 0.75 + s * 0.6; mez[-int(2 * SR):] *= np.linspace(1, 0, int(2 * SR)); mez = np.clip(mez / max(1.0, np.abs(mez).max() / 0.95), -1, 1)
    A.escribir_wav(os.path.join(SAL, 'piloto_ast_mezcla.wav'), mez); print('audio listo')


def final():
    sys.path.insert(0, MARCA); sys.argv = ['x', 'wombat', 'nada']
    import dato_short as D
    D.masterizar(os.path.join(SAL, 'piloto_ast_mudo.mp4'), os.path.join(SAL, 'piloto_ast_mezcla.wav'), os.path.join(SAL, 'PILOTO_ASTEROIDE_SIN_VOZ.mp4'))


if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'plan'
    if m == 'srt':
        def ts(x): return '%02d:%02d:%02d,%03d' % (x // 3600, x % 3600 // 60, x % 60, int(x * 1000) % 1000)
        out = []; n_ = 1
        for t0, t1, k in SEG:
            txt = S[k][0]
            if txt and txt != 'LOGO': out.append(f'{n_}\n{ts(t0)} --> {ts(t1 - 0.05)}\n{txt}\n'); n_ += 1
        open(os.path.join(SAL, 'PILOTO_ASTEROIDE.srt'), 'w').write('\n'.join(out)); print('srt', n_ - 1)
    elif m == 'creditos':
        for t0, t1, k in SEG:
            n_ = len(S[k][1][1]) if S[k][1][0] == 'multi' else 1
            for j in range(n_): frame(int((t0 + (t1 - t0) * (j + 0.5) / n_) * FPS))
        FIX = {'dominio público': 'Mount Lemmon Observatory, Arizona (Wikimedia Commons) · dominio público', '[PENDIENTE: autor según Commons] · CC BY-SA 4.0': '2023 CX1 entrando en la atmósfera sobre el norte de Francia, «Sar2667» (Wikimedia Commons) · CC BY-SA 4.0 · autor [PENDIENTE: confirmar en Commons]',
               'Expedición de Leonid Kulik (1927-1930) · dominio público': 'Tunguska, árboles derribados: expedición de Leonid Kulik (1927-1930), Wikimedia Commons · dominio público'}
        L = sorted({FIX.get(c, c) for c in CRED if 'recreación' not in c}); open(os.path.join(SAL, 'CREDITOS_IMAGEN.txt'), 'w').write('CRÉDITOS DE IMAGEN · Te avisan: un asteroide caerá en España dentro de 20 horas\n\n' + '\n'.join('- ' + c for c in L) + '\n\nSonido: banco propio del estudio (síntesis propia). Música: propia.\nEscenas del bólido e impacto: recreación propia (3D y composición sobre imagen real).\n'); print(len(L), 'créditos')
    elif m == 'plan':
        print('duración total', round(TOTAL, 1), 's ·', len(SEG), 'planos'); faltan = sorted({v[1] for _, v, _ in S if v[0] in ('foto', 'ficha') and not busca(v[1])[0]} | {v[2] for _, v, _ in S if v[0] == 'texto' and not busca(v[2])[0]})
        print('imágenes que faltan:', faltan)
    elif m == 'prueba':
        for x in sys.argv[2:]: frame(int(float(x) * FPS)).save(os.path.join(SAL, f'prueba_{x}.jpg'), quality=85)
    else: {'video': video, 'audio': audio, 'final': final}[m]()
