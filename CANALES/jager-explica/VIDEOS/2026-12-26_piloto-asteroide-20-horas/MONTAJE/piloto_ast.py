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
 # ---- GANCHO Y APUESTA ----
 ("Esto pasó de verdad.", ('foto', 'n:perseidas_1', 'in'), dict(g=1, acto=0)),
 ("Tenían 20 horas.", ('foto', 'Starry Night at La Silla', 'in'), dict(rot='20 HORAS', cont='H−20:00:00', tic=1)),
 ("El 6 de octubre de 2008, un astrónomo de Arizona", ('foto', 'Mountlemmonobservatory', 'der'), dict(rot='06·10·2008')),
 ("vio un punto de luz que no estaba en ningún mapa.", ('foto', 'Comet ISON Oct 08 2013', 'in'), dict(cr=(0.52, 0.48, 0.07))),
 ("Era una roca del espacio. E iba directa hacia la Tierra.", ('globo', 'linea'), dict(g=1)),
 ("Cayó 20 horas después.", ('foto', '323213main Petersmeteorites', 'in'), dict(s=0.7, g=1)),
 ("Hoy vamos a hacer un experimento:", ('globo', 'gira'), dict(rot='EXPERIMENTO')),
 ("vamos a contar lo que pasaría si esas 20 horas empezaran ahora… y el punto de impacto fuera España.", ('globo', 'franja'), dict(rot='ESPAÑA', riser=1)),
 ("Que quede claro desde el principio: no hay ningún asteroide conocido que vaya a chocar contra nosotros.", ('foto', 'The Earth seen from Apollo 17', 'out'), dict(rot='NINGUNO CONOCIDO', calma=1)),
 ("Esto es un ejercicio basado en casos reales.", ('foto', 'Detection- What', 'in'), dict(rot='CASOS REALES')),
 ("Pero lo que vas a ver es exactamente lo que harían los científicos, hora a hora.", ('cont', 'H−20:00'), dict(tic=1)),
 ("LOGO", ('logo',), dict()),
 ("Y al final sabrás la única cosa que tendrías que hacer tú para salvarte.", ('foto', 'Corcovado sunset silhouette', 'in'), dict()),
 ("Te adelanto que no es huir.", ('foto', 'Corcovado sunset silhouette', 'in2'), dict(s=0.5, rot='NO ES HUIR', g=1)),
 # ---- H−20 ----
 ("Lucía está en Madrid, terminando de cenar con su hijo. No sabe nada.", ('foto', 'Iberian Peninsula at Night', 'in'), dict(acto=1, cont='H−20:00', rec=1)),
 ("Al otro lado del mundo, un telescopio que vigila el cielo cada noche", ('foto', 'Mountlemmonobservatory', 'izq'), dict()),
 ("encuentra un punto que se mueve deprisa. El programa lo marca. Un astrónomo lo mira dos veces.", ('foto', 'Comet ISON Oct 08 2013', 'in'), dict(cr=(0.5, 0.5, 0.06), tic=1)),
 ("Lo primero que hace no es avisar a nadie. Es pedir ayuda:", ('foto', 'Astronomy Amateur 3 V2', 'in'), dict()),
 ("manda los datos a un centro que recoge las observaciones de todo el planeta, el Centro de Planetas Menores.", ('globo', 'gira'), dict(rot='MINOR PLANET CENTER')),
 ("Con cuatro o cinco medidas ya se puede trazar una línea.", ('globo', 'linea'), dict(rot='4-5 MEDIDAS')),
 ("Y esa línea dice algo que no gusta: el punto no pasa cerca de la Tierra. Choca con ella.", ('globo', 'linea2'), dict(s=0.6, rot='CHOCA', g=1)),
 ("Y aquí viene lo que casi nadie sabe: esto no es una película.", ('foto', 'First Hint of Sunrise From Space', 'in'), dict(riser=1)),
 ("Ya ha pasado varias veces. Y casi nadie se ha enterado.", ('texto', '3 VECES', 'First Hint of Sunrise From Space'), dict(g=1)),
 # ---- CASOS REALES ----
 ("En 2008 fue 2008 TC3: 20 horas de aviso.", ('ficha', '323213main Petersmeteorites', '2008 TC3', '20 HORAS DE AVISO'), dict(acto=2, g=1)),
 ("Cayó sobre el desierto de Nubia, en Sudán.", ('foto', 'Eumetsat-composite-2008TC3-impact', 'in'), dict(rot='SUDÁN')),
 ("En 2023, otro de un metro: lo vieron menos de siete horas antes.", ('ficha', 'Sar2667', '2023 CX1', 'MENOS DE 7 HORAS'), dict(g=1)),
 ("Se deshizo en el cielo sobre la costa de Normandía, en Francia, y hay fotos.", ('foto', 'Sar2667', 'in'), dict(rot='NORMANDÍA')),
 ("En diciembre de 2024, otro más, sobre Siberia: lo vio mucha gente.", ('globo', 'gira'), dict(rot='SIBERIA · 2024')),
 ("Era el undécimo choque predicho de la historia… y el cuarto de ese año.", ('texto', 'N.º 11', 'Starry Night at La Silla'), dict(g=1, tic=1)),
 ("Lo que antes era imposible, ver una roca antes de que llegue, ahora pasa varias veces al año.", ('foto', 'Beneath the Milky Way', 'in'), dict()),
 ("Casi siempre son piedras pequeñas que caen en el mar o en el desierto.", ('foto', 'Meteorite hunting in Mojave desert', 'der'), dict()),
 ("Pero en nuestro experimento la línea no termina en un desierto. Termina en España.", ('globo', 'franja'), dict(s=0.5, rot='ESPAÑA', g=1)),
 # ---- POR QUÉ NO LO VIMOS ----
 ("Te estarás preguntando: si hay telescopios vigilando el cielo cada noche,", ('foto', 'Outreach, one of the most', 'in'), dict(acto=3)),
 ("¿cómo es posible que una roca aparezca con solo 20 horas de margen?", ('texto', '¿SOLO 20 HORAS?', 'Starry Night at La Silla'), dict()),
 ("La respuesta es el tamaño. Una piedra de cuatro metros, a millones de kilómetros,", ('foto', 'Cheljabinsk meteorite fragment', 'in'), dict(rot='4 METROS')),
 ("refleja tan poca luz como una vela vista desde el otro lado del país. Solo se ve cuando ya está muy cerca.", ('foto', 'Iberian Peninsula at Night', 'out'), dict()),
 ("Es como intentar ver un grano de arena en un campo de fútbol de noche.", ('foto', 'Beneath the Milky Way', 'izq'), dict()),
 ("Y hay un punto ciego peor todavía: el Sol.", ('foto', 'First Hint of Sunrise From Space', 'in'), dict(s=0.5, rot='EL SOL', g=1)),
 ("Los telescopios no pueden mirar hacia él. Lo que llega desde esa dirección llega sin avisar.", ('foto', 'First Hint of Sunrise From Space', 'out'), dict()),
 ("Guárdate esto, porque vuelve dentro de unos minutos.", ('texto', 'GUÁRDATE ESTO', 'First Hint of Sunrise From Space'), dict()),
 # ---- H−19 ----
 ("Cuando se supo lo de 2008 TC3, pasó algo precioso:", ('cont', 'H−19:00'), dict(acto=4, tic=1)),
 ("astrónomos profesionales y aficionados de todo el mundo se pusieron a apuntar sus telescopios al mismo punto.", ('foto', 'Astronomy Amateur 3 V2', 'izq'), dict()),
 ("En menos de 19 horas enviaron casi seiscientas medidas.", ('texto', '586 MEDIDAS', 'Starry Night at La Silla'), dict(g=1, tic=1)),
 ("Cada medida afina la línea. Primero sabes que choca con la Tierra.", ('globo', 'linea'), dict()),
 ("Luego, en qué mitad. Luego, en qué país.", ('globo', 'acerca'), dict(tic=1)),
 ("En nuestro experimento, a las tres de la mañana, la línea cruza la península.", ('globo', 'franja'), dict(rec=1)),
 ("Los organismos de defensa planetaria avisan a los gobiernos", ('foto', 'Detection- What', 'in'), dict()),
 ("y Protección Civil recibe un mensaje que nadie había recibido nunca.", ('foto', 'Hand held phones', 'in'), dict(rec=1)),
 ("Lucía duerme. Su móvil, en la mesilla, todavía no ha sonado.", ('foto', 'Iberian Peninsula at Night', 'in2'), dict(rec=1)),
 # ---- H−15 ----
 ("Con cada nueva medida, los ordenadores dibujan sobre el mapa una franja: los sitios donde podría caer.", ('globo', 'franja'), dict(acto=5, cont='H−15:00')),
 ("Al principio cruza medio planeta. Hora a hora se va estrechando, como cuando haces zoom en el móvil.", ('globo', 'franja2'), dict(riser=1)),
 ("En 2008, la NASA llegó a calcular la zona de caída con tanta precisión", ('foto', '2008TC3-groundpath-rev', 'in'), dict()),
 ("que meses después la usaron como mapa del tesoro: una búsqueda guiada por esos cálculos encontró los primeros meteoritos en el desierto.", ('foto', '323213main Petersmeteorites', 'izq'), dict(g=1)),
 ("En nuestro experimento, de madrugada la franja ya no cruza medio planeta: cruza España.", ('globo', 'franja'), dict(rec=1)),
 ("Primero de Portugal a Cataluña. Luego, más estrecha. Y empieza a pasar por encima de ciudades.", ('foto', 'Iberia Europe satfoto 2014067', 'in'), dict(rec=1, g=1)),
 # ---- H−14 ----
 ("Mientras tanto, en Frascati, cerca de Roma, se encienden las luces de una oficina que casi nadie conoce:", ('foto', 'ESA ESRIN Vega', 'in'), dict(acto=6, cont='H−14:00')),
 ("el Centro de Coordinación de Objetos Cercanos a la Tierra, de la Agencia Espacial Europea. Es la oficina de defensa planetaria de Europa.", ('foto', 'Detection- What', 'out'), dict(rot='ESA · FRASCATI')),
 ("Allí, y en su equivalente de la NASA en California,", ('foto', 'NASA-Logo-at-JPL', 'in'), dict(rot='NASA · JPL')),
 ("toman todas las medidas que llegan de los telescopios del mundo y hacen dos cálculos: la órbita exacta y el riesgo.", ('foto', 'Goldstone DSN antenna', 'in'), dict()),
 ("Dos equipos, a nueve horas de diferencia, comprobando el trabajo del otro.", ('texto', '9 HORAS', 'Goldstone DSN antenna'), dict(tic=1)),
 ("Porque, en un caso así, equivocarse en un decimal significa equivocarse de país.", ('globo', 'acerca'), dict(s=0.5, g=1)),
 # ---- H−12 ----
 ("A estas alturas, todo el mundo hace la misma pregunta: ¿dónde va a caer?", ('cont', 'H−12:00'), dict(acto=7, tic=1)),
 ("Pero los científicos están obsesionados con otra: ¿cómo de grande es?", ('texto', '¿CÓMO DE GRANDE?', 'Penultimate image of Dimorphos'), dict(s=0.6, g=1)),
 ("Porque ese dato lo cambia todo. Y es justo el más difícil de saber.", ('foto', 'Penultimate image of Dimorphos', 'in'), dict()),
 ("Desde tan lejos, un asteroide es solo un punto de luz. Uno pequeño y brillante se parece mucho a uno grande y oscuro.", ('foto', 'DART Sets Sights', 'in'), dict()),
 ("2008 TC3 medía unos cuatro metros: como una furgoneta.", ('ficha', 'ELG webcam record of 2008 TC3', '2008 TC3', '≈ 4 METROS'), dict(g=1)),
 ("¿Y qué le pasó? Que nunca tocó el suelo: explotó a 37 kilómetros de altura,", ('foto', 'Eumetsat-composite-2008TC3-impact', 'in'), dict(rot='37 KM')),
 ("con la energía de una bomba pequeña, sobre un desierto vacío. Después se recogieron unos seiscientos meteoritos.", ('foto', '323213main Petersmeteorites', 'der'), dict(rot='600 METEORITOS')),
 ("¿Y por qué explotan en el aire en vez de chocar? Por la velocidad.", ('foto', 'Bolide', 'in'), dict()),
 ("Una roca así entra a decenas de miles de kilómetros por hora y aplasta el aire que tiene delante.", ('foto', 'Chelyabinsk meteor trace 15-02-2013', 'in'), dict()),
 ("Ese aire comprimido se calienta muchísimo, y no por el roce, sino por la compresión, igual que se calienta una bomba de bici al inflar.", ('foto', '2013 Chelyabinsk meteor trace', 'in'), dict(rot='COMPRESIÓN')),
 ("La presión acaba rompiendo la roca en pedazos, y toda su energía se libera de golpe, en el cielo.", ('foto', 'SmallAsteroidImpacts-Frequency', 'out'), dict(g=1)),
 ("Si nuestra roca fuera así, España tendría el amanecer más espectacular de su historia… y poco más.", ('foto', 'Iberian Peninsula at Night', 'out'), dict(rec=1)),
 ("Pero, ¿y si fuera más grande?", ('texto', '¿Y SI FUERA MÁS GRANDE?', 'Chelyabinsk meteor trace 15-02-2013'), dict(s=0.6, riser=1)),
 # ---- H−6 · 20 METROS ----
 ("Vamos con el caso que da miedo de verdad, porque también pasó.", ('cont', 'H−6:00'), dict(acto=8, tic=1)),
 ("15 de febrero de 2013. Cheliábinsk, Rusia.", ('ficha', 'Chelyabinsk meteor trace 15-02-2013', 'CHELIÁBINSK', '15·02·2013'), dict(g=1)),
 ("Una roca de unos 17 a 20 metros entra en la atmósfera. Nadie la había visto venir.", ('foto', '2013 Chelyabinsk meteor trace', 'in'), dict(rot='17-20 METROS')),
 ("¿Te acuerdas del punto ciego? Llegaba justo desde la dirección del Sol.", ('foto', 'Trajectory of Chelyabinsk meteoroid', 'in'), dict(g=1)),
 ("Explotó en el cielo con un destello más brillante que el Sol.", ('foto', 'Chelyabinsk meteor trace 15-02-2013', 'in2'), dict(flash=1)),
 ("Y la gente hizo lo que haríamos todos: correr a la ventana a mirar.", ('foto', 'Below Bethesda Terrace', 'in'), dict()),
 ("Minutos después llegó la onda expansiva.", ('negro',), dict(s=1.0, g=2)),
 ("Rompió los cristales de unos 7.200 edificios. Hubo casi 1.500 heridos.", ('foto', 'Chelyabinsk meteor event consequences in Drama Theatre', 'in'), dict(rot='1.491 HERIDOS', g=1)),
 ("Y aquí está el dato que tienes que recordar: ninguno fue por la roca.", ('texto', 'NINGUNO POR LA ROCA', 'Chelyabinsk meteor event consequences in Drama Theatre'), dict(s=0.5)),
 ("Casi todos fueron por los cristales de las ventanas a las que se habían asomado.", ('foto', 'Chelyabinsk meteor event consequences in Drama Theatre', 'out'), dict(rot='LOS CRISTALES', g=1)),
 ("Ahora imagina eso sobre Madrid, Sevilla o Valencia. Con aviso, la historia cambia por completo.", ('foto', 'Madrid,_Spain_ESA', 'in'), dict(rec=1)),
 # ---- H−3 · EL MENSAJE ----
 ("A las nueve de la mañana, el móvil de Lucía suena con un pitido que no ha oído nunca: es una alerta de Protección Civil.", ('foto', 'Hand held phones', 'in'), dict(acto=9, cont='H−3:00', alerta=1, rec=1, nota='En España existe un sistema de alertas al móvil (ES-Alert). Usarlo para un asteroide es parte del experimento.')),
 ("El mensaje es corto: posible caída de un objeto en el cielo a primera hora de la tarde.", ('texto', 'ALERTA', 'Hand held phones'), dict(rec=1)),
 ("Aléjese de las ventanas. No se asome. Quédese en el interior.", ('texto', 'ALÉJESE DE LAS VENTANAS', 'Blinds-Aluminium-50mm-Kitchen'), dict(g=1)),
 ("¿Evacuar una ciudad entera en tres horas? Imposible, y peligroso.", ('foto', '(Castillejos) Vista de Madrid', 'in'), dict()),
 ("Para una roca de este tamaño, lo que salva vidas es mucho más simple: no estar detrás de un cristal cuando llegue la onda.", ('foto', 'Blinds-Aluminium-50mm-Kitchen', 'in'), dict()),
 ("Lucía hace lo que haría cualquiera con un poco de cabeza. Baja las persianas.", ('foto', 'Blinds-Aluminium-50mm-Kitchen', 'izq'), dict(rec=1)),
 ("Llena un par de botellas de agua, por si se va la luz. Busca la linterna.", ('foto', 'Bottled water', 'in'), dict(rec=1)),
 ("Y elige el sitio de la casa sin ventanas: el pasillo.", ('foto', 'Luhrs Tower Hallway', 'in'), dict(rec=1)),
 ("Su hijo pregunta si puede verlo. Ella le dice que sí… por la tele.", ('foto', 'Family watching television 1958', 'in'), dict(rec=1)),
 ("En la calle, el tráfico se para. Los colegios mandan a los niños a los pasillos.", ('foto', 'M-30 (Madrid, Spain) 04', 'in'), dict(rec=1)),
 ("Y millones de personas, por primera vez en su vida, miran el cielo a la vez esperando algo.", ('foto', 'Edificio España - 05', 'sube'), dict(rec=1, riser=1)),
 # ---- ¿Y SI FUERA MÁS GRANDE? ----
 ("Pero falta la pregunta que todos tenemos en la cabeza: ¿y si fuera de los que destruyen ciudades?", ('texto', '¿Y SI DESTRUYE CIUDADES?', 'Tunguska Ereignis-1'), dict(acto=10, s=0.4)),
 ("Hay un caso así en la historia moderna. En 1908, en Tunguska, en plena Siberia, algo explotó en el aire sobre un bosque.", ('foto', 'Tunguska Ereignis-1', 'in'), dict(rot='TUNGUSKA · 1908')),
 ("La roca medía unos 50 o 60 metros y estalló a entre 5 y 10 kilómetros de altura.", ('foto', 'Tunguska_and_Chelyabinsk_meteoroid_size', 'in'), dict(rot='50-60 METROS')),
 ("Derribó unos 30 millones de árboles en 2.150 kilómetros cuadrados: más de tres veces toda la superficie del municipio de Madrid.", ('foto', 'Tunguska Ereignis-1', 'out'), dict(rot='2.150 KM²', g=1)),
 ("Por suerte, allí no vivía casi nadie.", ('foto', 'Tunguska Ereignis-1', 'izq'), dict()),
 ("Aquí viene la buena noticia: los grandes son los más fáciles de ver. Los vigilamos con años de antelación.", ('foto', 'Goldstone DSN antenna', 'out'), dict(calma=1)),
 ("En 2024 se descubrió uno de unos 60 metros, 2024 YR4.", ('ficha', '2024 YR4 JWST NIRCam', '2024 YR4', '≈ 60 METROS'), dict(g=1)),
 ("Durante unas semanas, la probabilidad de que chocara en 2032 llegó al 3,1 %. El mundo se asustó.", ('foto', '2024 YR4 risk corridor', 'in'), dict(rot='3,1 %')),
 ("Siguieron observándolo… y en menos de un mes quedó descartado.", ('texto', '3,1 % → 0 %', '2024 YR4 JWST NIRCam'), dict(g=1)),
 ("Y si alguno viniera de verdad, ya sabemos qué hacer.", ('foto', 'DART inside the payload fairing', 'in'), dict()),
 ("En 2022, la NASA estrelló a propósito una nave contra un asteroide para ver si podía desviarlo.", ('foto', 'Dimorphos from DART aprox. 3 sec before impact', 'in'), dict(rot='DART · 2022')),
 ("Cambió su órbita 32 minutos. El objetivo era cambiarla poco más de un minuto.", ('foto', 'Aftermath of DART Collision', 'in'), dict(rot='−32 MINUTOS', g=1)),
 ("Para eso hacen falta años de aviso, no horas. Por eso los que llegan con 20 horas son siempre pequeños.", ('foto', 'Webb and Hubble Capture Detailed Views of DART Impact', 'in'), dict()),
 # ---- HORA 0 ----
 ("Las tres y cuarto de la tarde. Lucía está en el pasillo de casa, lejos de las ventanas, con su hijo.", ('foto', 'Luhrs Tower Hallway', 'in2'), dict(acto=11, cont='H−0:00', rec=1)),
 ("Fuera, media España mira al cielo por la tele.", ('foto', 'Family watching television 1958', 'out'), dict(rec=1)),
 ("Un destello cruza la península de oeste a este.", ('foto', 'Iberia Europe satfoto 2014067', 'in'), dict(flash=1, rec=1)),
 ("Durante un segundo, en Madrid hay dos soles.", ('foto', '(Castillejos) Vista de Madrid', 'in2'), dict(flash=2, rec=1)),
 ("Silencio.", ('negro',), dict(s=1.0)),
 ("Y entonces, el estruendo: la onda llega, las ventanas vibran… y aguantan. O se rompen, pero no hay nadie detrás.", ('foto', 'Blinds-Aluminium-50mm-Kitchen', 'tiembla'), dict(g=2, rec=1)),
 ("Esa noche, cientos de personas saldrían al campo a buscar meteoritos.", ('foto', 'Meteorite hunting in Mojave desert', 'in'), dict(calma=1)),
 ("En 2008, en Sudán, lo hicieron 45 estudiantes y profesores de la Universidad de Jartum, con un científico del Instituto SETI:", ('foto', '323213main Petersmeteorites', 'in2'), dict()),
 ("en tres días encontraron los primeros quince. Aquí, a lo mejor, alguno cae en tu pueblo.", ('foto', 'Meteorite Saint-Pierre-le-Viger', 'in'), dict(rot='15 EN 3 DÍAS')),
 # ---- CIERRE ----
 ("La lección de 2008 y de 2013 es la misma: si algún día te avisan, no mires por la ventana. Aléjate de ella.", ('texto', 'ALÉJATE DE LA VENTANA', 'Corcovado sunset silhouette'), dict(acto=12, g=1)),
 ("¿Y tú qué harías con 20 horas de aviso? Te leo en los comentarios.", ('texto', '¿QUÉ HARÍAS EN 20 HORAS?', 'Starry Night at La Silla'), dict()),
 ("Y si te ha gustado mirar hacia arriba, en el siguiente vídeo vamos a ver qué pasaría si la Tierra girara… al revés.", ('globo', 'gira'), dict()),
]
WPM = 150


def plan():
    """Tiempos: palabras a 150 ppm + pausa de frase + silencios previos (s). Devuelve [(t0, t1, i)] y las palabras con su tiempo."""
    t = 0.4; seg = []; pal = []
    for i, (txt, vis, op) in enumerate(S):
        t += op.get('s', 0)
        if txt == 'LOGO':
            seg.append((t, t + 1.3, i)); t += 1.3; continue
        ws = txt.split(); d = max(1.6, len(ws) * 60 / WPM)
        if vis[0] == 'negro' and txt == 'Silencio.': d = 1.6
        for k, w in enumerate(ws): pal.append((w, t + k * d / len(ws), i))
        seg.append((t, t + d + 0.25, i)); t += d + 0.25
    return seg, pal, t + 18.0                                         # + pantalla final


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


def busca(clave):
    clave = ALIAS.get(clave, clave)
    if clave.startswith('n:'):
        m = NASA.get(clave[2:])
        if m and os.path.exists(os.path.join(NDIR, m['archivo'])):
            a = re.sub(r'\s+', ' ', m.get('autor') or '').strip()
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
    z = {'in': 1 + 0.18 * e(u), 'in2': 1.1 + 0.14 * e(u), 'out': 1.2 - 0.18 * e(u), 'izq': 1.12, 'der': 1.12, 'sube': 1.15, 'tiembla': 1.12}[mov]
    cw, ch = W * (iw / (W * 1.3)) / z, H * (ih / (H * 1.3)) / z; cw, ch = min(cw, iw), min(ch, ih)
    fx = {'izq': 0.8 - 0.6 * u, 'der': 0.2 + 0.6 * u}.get(mov, 0.5); fy = (0.8 - 0.6 * u) if mov == 'sube' else 0.5
    x0, y0 = (iw - cw) * fx, (ih - ch) * fy
    if mov == 'tiembla': x0 += math.sin(u * 90) * 8 * (1 - u); y0 += math.cos(u * 77) * 6 * (1 - u)
    return im.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch)), cr


def globo(esc, u):
    base = {'gira': (0, 200), 'linea': (200, 150), 'linea2': (200, 150), 'franja': (350, 200), 'franja2': (350, 200), 'acerca': (550, 125)}[esc]
    k = base[0] + min(base[1] - 1, int(u * base[1])) if esc not in ('linea2', 'franja2') else base[0] + base[1] - 1 - int((1 - u) * 20)
    f = os.path.join(GLOBO, '%05d.jpg' % max(0, k))
    return (Image.open(f).convert('RGB') if os.path.exists(f) else Image.new('RGB', (W, H), (5, 8, 18))), 'Globo: NASA Blue Marble (CC BY-SA 3.0)'


def texto_c(d, s, y, tam, col=BLANCO, sombra=True):
    f = FB(tam); w = d.textlength(s, font=f)
    while w > W - 160 and tam > 40: tam -= 6; f = FB(tam); w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=col, stroke_width=max(4, tam // 14), stroke_fill=NEGRO); return w


def frame(i):
    t = i / FPS
    if t >= TOTAL - 18:
        u = (t - (TOTAL - 18)) / 18; base, _ = globo('gira', u % 1); im = base.filter(ImageFilter.GaussianBlur(3)).convert('RGBA')
        d = ImageDraw.Draw(im); texto_c(d, 'SIGUIENTE EXPERIMENTO', 120, 70, AMA); texto_c(d, 'Si la Tierra girara al revés', 210, 54)
        return A.grano_vineta(im.convert('RGB'), i)
    cur = None
    for t0, t1, k in SEG:
        if t0 <= t < t1: cur = (t0, t1, k); break
    if cur is None:
        cur = max((s for s in SEG if s[0] <= t), key=lambda s: s[0], default=SEG[0])
    t0, t1, k = cur; txt, vis, op = S[k]; u = min(1, max(0, (t - t0) / max(0.1, t1 - t0)))
    cr = None
    if vis[0] == 'foto': base, cr = kb(vis[1], u, vis[2])
    elif vis[0] == 'globo': base, cr = globo(vis[1], u)
    elif vis[0] in ('texto', 'cont', 'ficha', 'logo'):
        fondo = vis[2] if vis[0] == 'texto' else (vis[1] if vis[0] == 'ficha' else 'Starry Night at La Silla')
        b, cr = kb(fondo, u, 'in'); base = ImageEnhance.Brightness(b.filter(ImageFilter.GaussianBlur(9))).enhance(0.45)
    else: base = Image.new('RGB', (W, H), (0, 0, 0))
    # nuevo encuadre cada ~3,2 s dentro de los planos largos (ningún plano quieto más de 4 s)
    if t1 - t0 > 4.2 and vis[0] in ('foto', 'globo'):
        jj = int((t - t0) / 3.2) % 3
        if jj:
            z = [1.0, 1.16, 1.08][jj]; cx, cy = [(0.5, 0.5), (0.42, 0.45), (0.58, 0.56)][jj]; cw, ch = W / z, H / z
            x0 = min(W - cw, max(0, cx * W - cw / 2)); y0 = min(H - ch, max(0, cy * H - ch / 2)); base = base.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
    # punch-in en el golpe (los 0,25 s tras el inicio, si hay golpe)
    if op.get('g') and t - t0 < 0.3: z = 1.12 - 0.4 * (t - t0); cw, ch = W / z, H / z; base = base.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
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
    elif vis[0] == 'logo':
        kk = int((t - t0) * FPS)
        if kk < 30:
            L = Image.open(os.path.join(LOGO, '%05d.png' % kk)).convert('RGBA'); im.alpha_composite(L)
            if kk > 14: texto_c(d, 'JAGER EXPLICA', 760, 72, AMA)
    if op.get('rot'):
        pop = min(1, (t - t0) / 0.2); f = FB(int(86 * (0.8 + 0.2 * pop))); s = op['rot']; w = d.textlength(s, font=f)
        d.rounded_rectangle((70, 150, 70 + w + 60, 270), 18, fill=(255, 212, 0, 235)); d.text((100, 160), s, font=f, fill=NEGRO)
    if op.get('cr'):
        x, y, r = op['cr']; rr = r * W * (0.8 + 0.2 * math.sin(t * 6)); d.ellipse((x * W - rr, y * H - rr, x * W + rr, y * H + rr), outline=CORAL, width=8)
    if op.get('alerta'):
        d.rounded_rectangle((W / 2 - 520, 300, W / 2 + 520, 620), 34, fill=(30, 30, 34, 235), outline=CORAL, width=6)
        d.text((W / 2 - 470, 330), '⚠ ALERTA · PROTECCIÓN CIVIL', font=FB(56), fill=CORAL)
        d.text((W / 2 - 470, 430), 'Posible caída de un objeto del cielo.', font=FB(44), fill=BLANCO); d.text((W / 2 - 470, 500), 'Aléjese de las ventanas.', font=FB(44), fill=AMA)
    if op.get('nota'):
        d.text((70, H - 150), op['nota'], font=FB(30), fill=(255, 255, 255, 230), stroke_width=3, stroke_fill=NEGRO)
    # contador permanente desde la H−20
    cont = None
    for tt0, tt1, kk in SEG:
        if tt0 > t: break
        if S[kk][2].get('cont'): cont = S[kk][2]['cont']
    if cont and vis[0] != 'cont':
        cs = cont if len(cont) <= 7 else cont[:7]; fw = d.textlength(cs, font=FB(48)); d.rounded_rectangle((40, 36, 80 + fw, 106), 14, fill=(10, 12, 24, 200)); d.text((60, 44), cs, font=FB(48), fill=AMA)
    # subtítulos dinámicos: 2-4 palabras, la clave en amarillo
    ws = [p for p in PAL if p[2] == k]
    if ws:
        j = max([n for n, p in enumerate(ws) if p[1] <= t + 0.02] or [0]); g0 = j - j % 3; grupo = ws[g0:g0 + 3]
        s = ' '.join(p[0] for p in grupo); f = FB(64); w = d.textlength(s, font=f); x = (W - w) / 2
        for n, p in enumerate(grupo):
            pal_ = p[0] + ' '; col = AMA if (g0 + n == j) else BLANCO
            d.text((x, H - 230), pal_, font=f, fill=col, stroke_width=7, stroke_fill=NEGRO); x += d.textlength(pal_, font=f)
    if cr and vis[0] in ('foto', 'globo'):
        f = FB(24); w = d.textlength(cr, font=f); d.text((W - w - 30, H - 48), cr, font=f, fill=(255, 255, 255, 215), stroke_width=2, stroke_fill=NEGRO)
    if op.get('rec'): d.text((W - 260, 40), 'RECREACIÓN', font=FB(34), fill=(255, 255, 255, 220), stroke_width=3, stroke_fill=NEGRO)
    out = im.convert('RGB')
    # transición: whip/zoom en el cambio de plano (0,15 s)
    for s0, _, _ in SEG:
        dt = t - s0
        if 0 <= dt < 0.15: out = out.filter(ImageFilter.GaussianBlur(10 * (1 - dt / 0.15)))
    return A.grano_vineta(out, i)


def video():
    n = int(TOTAL * FPS); mudo = os.path.join(SAL, 'piloto_ast_mudo.mp4')
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-vf', 'lut3d=' + A.lut_canal() + ',format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', mudo], stdin=subprocess.PIPE)
    for i in range(n):
        pr.stdin.write(frame(i).tobytes())
        if i % 1500 == 0: print('fotograma', i, 'de', n, flush=True)
    pr.stdin.close(); pr.wait(); print('vídeo listo', mudo)


def musica(dur, semilla, bpm, trans, suave=False):
    out = np.zeros(int(dur * SR)); rng = np.random.default_rng(semilla); beat = 60 / bpm
    esc = [m + trans for m in [57, 60, 62, 64, 67, 69, 72]]; acs = [[x + trans for x in ac] for ac in [[45, 52, 57], [41, 48, 53], [43, 50, 55], [40, 47, 52]]]; tt, j = 0.0, 0
    while tt < dur - 0.2:
        ac = acs[(j // 8) % 4]
        notas = [(ac[0] - 12, 2.4, 0.22, 0)] if j % 4 == 0 else []
        if not suave and j % 2 == 1: notas.append((esc[rng.integers(0, 7)] + 12, 0.5, 0.08, 0))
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
    ev = []
    for t0, _, k in SEG:
        op = S[k][2]; ev.append((max(0, t0 - 0.2), 'whoosh'))
        if op.get('g'): ev.append((t0, 'golpe'))
        if op.get('g') == 2: ev.append((t0 + 0.05, 'golpe'))
        if op.get('tic'):
            for q in range(6): ev.append((t0 + q * 0.5, 'tic'))
        if op.get('riser'): ev.append((t0, 'rumor', min(3.0, SEG[k][1] - t0 if k < len(SEG) else 3.0)))
        if S[k][0] == 'LOGO': ev += [(t0, 'whoosh'), (t0 + 0.8, 'golpe')]
    s48 = A.sfx(TOTAL, ev); s = np.pad(s48, (0, max(0, n - len(s48))))[:n]
    mez = mus + s * 0.45; mez[-int(2 * SR):] *= np.linspace(1, 0, int(2 * SR)); mez = np.clip(mez / max(1.0, np.abs(mez).max() / 0.95), -1, 1)
    A.escribir_wav(os.path.join(SAL, 'piloto_ast_mezcla.wav'), mez); print('audio listo')


def final():
    sys.path.insert(0, MARCA); sys.argv = ['x', 'wombat', 'nada']
    import dato_short as D
    D.masterizar(os.path.join(SAL, 'piloto_ast_mudo.mp4'), os.path.join(SAL, 'piloto_ast_mezcla.wav'), os.path.join(SAL, 'PILOTO_ASTEROIDE_SIN_VOZ.mp4'))


if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'plan'
    if m == 'plan':
        print('duración total', round(TOTAL, 1), 's ·', len(SEG), 'planos'); faltan = sorted({v[1] for _, v, _ in S if v[0] in ('foto', 'ficha') and not busca(v[1])[0]} | {v[2] for _, v, _ in S if v[0] == 'texto' and not busca(v[2])[0]})
        print('imágenes que faltan:', faltan)
    elif m == 'prueba':
        for x in sys.argv[2:]: frame(int(float(x) * FPS)).save(os.path.join(SAL, f'prueba_{x}.jpg'), quality=85)
    else: {'video': video, 'audio': audio, 'final': final}[m]()
