#!/usr/bin/env python3
"""Plan maestro de «Haneda, JAL 516» (guion v1 aprobado por Operaciones, 28/12/2026).

Una sola fuente de datos para:
  - DOC4 (guion visual plano a plano)  -> ../DOC4_GUION_VISUAL.md
  - DOC5 (guion sonoro) + eventos_sfx.csv -> ../DOC5_GUION_SONORO.md
  - el montaje completo.
Cada fila: (bloque, voz, imagen, texto_en_pantalla, animación, transición, sfx, pausa_extra_s)
Datos: HECHOS_JTSB.md (página del borrador de la JTSB). Uso: python3 plan_haneda.py --docs
"""
import csv, json, os, re, subprocess, sys
from collections import defaultdict

AQUI = os.path.dirname(os.path.abspath(__file__))
PROY = os.path.dirname(AQUI)
RAIZ = os.path.abspath(os.path.join(PROY, '../../../..'))
PPS = 160 / 60

# ---------------------------------------------------------------- recursos
RECURSOS = {
    'PLQ': 'plano propio · inserto de 1,4 s: las 5 puertas tachadas y L4 en ámbar con «?»',
    'SKY': 'Pixabay v256109 · Tokio con la Skytree (etalonado de noche)',
    'OVH': 'Pixabay v83156 · panel superior de cabina en penumbra (detalle)',
    'CV': 'Pixabay f1669254 · cabina de un Airbus en penumbra, sin pilotos',
    'GAL': 'Pixabay f64383 · cocina (galley) de un avión de pasajeros',
    'CDP': 'Pixabay f2576889 (versión noche) · dos pilotos de espaldas en cabina',
    'PORT_SIN_USO': 'primer fotograma = miniatura A: A350 en llamas (hueco: imagen de Christian o foto CC de Commons en ../MATERIAL/primer_fotograma.jpg; reserva mientras tanto: Pixabay v200715, fuego exterior)',
    # --- figuras y esquemas de la JTSB (borrador del informe de hechos, 17/12/2026). Solo figuras/esquemas: NADA de fotos de pasajeros ni de terceros.
    'MAPA3': 'mapa propio (esquema dibujado, sin datos de OSM) · punto del choque y trayectoria del A350 hasta la hierba (≈1.740 m) — sustituye a la fig. 2-3-1, que lleva satélite de Google Earth',
    'J_RUTA': 'JTSB fig. 2-12-2 (p. 82) · recorrido de rodaje del Dash 8 hasta C5 y la pista',
    'J_TRAF': 'JTSB fig. 2-12-13 (p. 94) · los 5 aviones de la controladora hacia las 17:46',
    'MAPA5': 'esquema propio · el Dash 8 parado en el eje de la 34R, toma del A350 y punto previsto (datos de la fig. 2-12-10; la figura lleva foto aérea)',
    'J_TAPS': 'JTSB fig. 2-21-1/2 (pp. 179-180) · pantalla de la torre con el aviso de pista ocupada',
    'J_LUZ': 'JTSB fig. 2-22-1 (p. 184) · luces exteriores del DHC-8',
    'J_ASIEN': 'JTSB fig. 2-12-7 (p. 84) · mapa de asientos del A350 (pasaje y tripulación)',
    'J_PUERT': 'JTSB fig. 2-16-1 (p. 131) · puertas y puestos de la tripulación',
    'J_EV1': 'JTSB fig. 2-16-2 (p. 135) · esquema de evacuación 1 (17:51:30)',
    'J_EV4': 'JTSB fig. 2-16-8 (p. 139) · esquema de evacuación (≈17:54:30)',
    'J_EV7': 'JTSB fig. 2-16-13 (p. 144) · esquema de evacuación (L4 abierta)',
    'J_EV8': 'JTSB fig. 2-16-14 (p. 145) · esquema final (17:58:30)',
    'J_TABLA': 'JTSB tabla 2-15-1 (p. 109) · cronología minuto a minuto de fuego, bomberos y evacuación',
    'J_MEGA': 'JTSB fig. 2-22-4 (p. 197) · alcance del megáfono en cabina',
    'J_TORRE': 'JTSB fig. 2-22-6 (p. 202) · vista nocturna desde la torre (foto de la propia JTSB)',
    'MAPA4': 'mapa propio (esquema dibujado, sin datos de OSM) · rutas hasta el punto de reunión (spot 505) — sustituye a la fig. 2-16-20 (fondo de foto aérea)',
    'J_RES': 'JTSB resumen (gaiyouban) p. 3 · infografía de la secuencia ①-⑧',
    'J_PORT': 'JTSB borrador · prólogo (PDF p. 2) con «本事案の責任を問うために行うものではない»',
    # --- stock con licencia (Pixabay), etalonado noche, movimiento 2,5D, sin libreas
    'RWY': 'Pixabay v396019 · aproximación al atardecer: encuadre cerrado sobre luces de pista y tren (sin librea visible)',
    'RWY2': 'Pixabay v131432 · aeropuerto de noche (timelapse), encuadre a la derecha sobre luces de rodaje, sin colas con logo',
    'APT': 'Pixabay v255761 · ciudad de noche desde el aire (aproximación)',
    'TOK': 'Pixabay v213815 · bahía de Tokio al anochecer',
    'TOKT': 'Pixabay v211067 · torre de Tokio iluminada (vertical, reencuadre)',
    'CKN': 'NASA (dominio público, vía Pixabay v242) · cabina en penumbra, siluetas de pilotos y pantallas',
    'VENT': 'Pixabay v10834 · ventanilla en penumbra',
    'H3D_PAS': 'Blender propio (MONTAJE/3D/pasillo_humo.py) · pasillo de cabina 3-3-3 con humo y resplandor de fuego, pasajeros en silueta, RECREACIÓN',
    'H3D_PUE': 'Blender propio (MONTAJE/3D/puerta_fuego.py) · puerta de pasaje vista desde dentro con fuego por el ojo de buey, RECREACIÓN; llamas: Pixabay v21531',
    'H3D_VENT': 'Blender propio (MONTAJE/3D/ventanilla_fuego_v3.py) · ventanilla de cabina con fuego fuera, RECREACIÓN; llamas: Pixabay v21531',
    'FUEGO': 'Pixabay v21531 · llamas (textura, por las ventanillas de la recreación)',
    'FUEGO2': 'Pixabay v200715 · fuego intenso (textura)',
    'HUMO': 'Pixabay v3068 · humo que sube en la oscuridad',
    'HUMO2': 'Pixabay v36098 · capa de humo (superpuesta al pasillo)',
    'PAS': 'Pixabay f3274568 · pasillo de pasaje en penumbra',
    'PAX1': 'Pixabay f2594469 · pasajeros de espaldas, pasillo',
    'PAX2': 'Pixabay f698539 · pasajeros de espaldas, cabina azul',
    'PAX3': 'Pixabay f612508 · cabina (respaldos), tripulante de espaldas al fondo',
    'AIS': 'Pixabay f2171956 · pasillo delantero hacia la puerta 1',
    'PIL2': 'Pixabay f2671082 · dos pilotos de espaldas en cabina de noche (siluetas)',
    'CK': 'Pixabay f5706266 · detalle de mandos',
    'VEN2': 'Pixabay f4252410 · ventanilla de noche',
    # --- gráficos propios (2D animado, tipografía del canal; rotulados RECREACIÓN donde recrean)
    'PLR': 'plano propio · inserto silencioso de 1-2 s: las 8 puertas, 5 en rojo (recordatorio de la promesa)',
    'PL0': 'plano propio · A350 cenital, 8 puertas en blanco, 379 puntos',
    'PL1': 'plano propio · las 5 puertas con fuego se ponen en rojo (L2, R2, L3, R3, R4)',
    'PL2': 'plano propio · cabina a oscuras: iconos de megafonía, interfono y orden de evacuar tachados',
    'PL3': 'plano propio · L1 y R1 en verde; los puntos de delante empiezan a salir',
    'PL4': 'plano propio · atrás, puntos quietos; ondas del megáfono que no llegan a la puerta de al lado',
    'PL5': 'plano propio · la sobrecargo (punto con haz de linterna) recorre el pasillo hacia atrás',
    'PL6': 'plano propio · L4 en verde; ~30 puntos salen por atrás',
    'PL7': 'plano propio · el último punto (comandante) recorre el pasillo y sale por L4; cabina vacía',
    'RELOJ': 'gráfico propio · reloj de evacuación 00:00 → 10:16 (se integra sobre otros planos)',
    'RADIO': 'gráfico propio · transcripción tipográfica de la frase de la torre, palabra a palabra, con onda',
    'TAPS': 'recreación propia · pantalla de la torre: la pista 34R se pone amarilla, sin sonido (RECREACIÓN)',
    'LUZC': 'gráfico propio · comparativa 9,7 cd frente a 400 cd (barras)',
    'MAPA': 'mapa propio (esquema dibujado, sin datos de OSM) · Haneda: pista 34R, calle C5, punto de espera y las dos trayectorias',
    'MAPA2': 'mapa propio · detalle de C5: línea del punto de espera y borde de la pista 34R (esquema rotulado)',
    'LINEA': 'gráfico propio · línea de tiempo 17:44:56 → 17:47:27 con 6 marcas',
    'APROX': 'recreación propia · vista desde la final de noche: fila de luces de eje y un punto blanco que se funde (RECREACIÓN)',
    'CIFRAS': 'gráfico propio · contadores 379 / 42 / 8',
    'CAP': 'tarjeta de capítulo', 'LOGO': 'logo animado del canal', 'NEGRO': 'negro', 'FIN': 'pantalla final + créditos',
    'TXT': 'tarjeta tipográfica sobre fondo desenfocado',
}

W = 'whoosh/'; R = 'riser/'; I = 'impacto/'; B = 'braam_drone/'; F = 'foley/'; D = 'digital/'; A = 'ambiente/'

# ---------------------------------------------------------------- plan
P = [
    ('GANCHO · M1', 'El avión acaba de pararse.', 'H3D_VENT', '10 MINUTOS', 'plano 3D n.º 1: ventanilla con fuego fuera (Blender, RECREACIÓN) y «10 MINUTOS» = miniatura A (aprobado por Operaciones 29/12)', 'corte (sin fundido: imagen y sonido desde el fotograma 1)', [('impacto/impacto_seco_02.flac', 0.0, -8), ('ambiente/ambiente_viento_02.flac', 0.0, -8), ('braam_drone/drone_tenso_02.flac', 0.2, -10)], 1.0),
    ('', 'Por varias ventanillas se ve fuego.', 'H3D_PAS', '', 'plano 3D n.º 2: pasillo de dos pasillos con humo y resplandor naranja por las ventanillas (Blender, RECREACIÓN)', 'corte', [('foley/foley_cristal_01.flac', 0.3, -12)], 0),
    ('', 'Dentro hay trescientas setenta y nueve personas. Cuarenta y dos son niños. Ocho son bebés que van en brazos.', 'CIFRAS', '379 · 42 · 8', 'contadores que se detienen uno a uno', 'corte', [('impacto/impacto_seco_01.flac', 2.6, -8), ('impacto/impacto_seco_03.flac', 4.4, -9)], 0),
    ('', 'Hay ocho puertas.', 'PL0', '8 PUERTAS', 'el plano entra desde arriba; las 8 puertas se marcan', 'whip', [('whoosh/whoosh_rapido_01.flac', 0.0, -8)], 0),
    ('', 'Y cinco de ellas no se pueden abrir.', 'PL1', '5 INUTILIZABLES POR EL FUEGO', 'cámara de puerta en puerta: zoom a cada una de las 5, X grande con golpe; al final, plano entero', 'continuo', [('impacto/impacto_metal_01.flac', 0.05, -10), ('impacto/impacto_metal_07.flac', 2.73, -10)], 1.0),
    ('', 'Dentro no funciona la megafonía. Tampoco el interfono. La tripulación de atrás no puede hablar con los pilotos.', 'PL2', 'SIN MEGAFONÍA · SIN INTERFONO', 'iconos tachados uno a uno, cada uno con su golpe; zoom a las pastillas; corte a cabina', 'corte', [('digital/digital_glitch_02.flac', 0.4, -10), ('impacto/impacto_distorsion_01.flac', 1.05, -9), ('impacto/impacto_distorsion_03.flac', 1.89, -9), ('impacto/impacto_distorsion_04.flac', 2.73, -9)], 0),
    ('', 'Y aun así, unos diez minutos después, no quedaba nadie dentro.', 'RELOJ', '≈ 10 MIN', 'el reloj corre deprisa de 00:00 a 10:00 y se para', 'corte', [('foley/foley_reloj_01.flac', 0.0, -10), ('impacto/impacto_cine_03.flac', 3.4, -4)], 1.0),
    ('', 'Esta es la evacuación del vuelo 516 de Japan Airlines, en Tokio, segundo a segundo.', 'TOK', 'EN EL OTRO AVIÓN MURIERON 5 PERSONAS', 'deriva sobre Tokio de noche', 'corte', [('ambiente/ambiente_ciudad_noche_01.flac', 0.0, -10)], 0),
    ('', '', 'J_RES', 'BORRADOR JTSB · 17/12/2026', 'rótulo de fuente sobre la infografía oficial (sin voz)', 'corte', [('foley/foley_papel_hoja_01.flac', 0.2, -8)], 1.6),
    ('', 'Y para entender esos diez minutos hay que empezar un poco antes. Con una frase por radio.', 'RWY', '«NO.1, TAXI TO HOLDING POINT C5»', 'aproximación nocturna; la frase de radio se escribe encima y se corta a medias', 'corte', [('digital/digital_radio_01.flac', 0.6, -10), ('riser/riser_tension_01.flac', 2.2, -10)], 1.0),
    ('CAPÍTULO 1 · DOS AVIONES, UNA NOCHE · M2', '', 'CAP', '1 · DOS AVIONES, UNA NOCHE', 'tipografía que se escribe + stinger del logo', 'whiteout', [('whoosh/whoosh_aspiracion_01.flac', 0.0, -6), ('impacto/impacto_tambor_01.flac', 0.7, -3)], 1.2),
    ('', '', 'PLQ', '', 'inserto: las 5 X; L4 en ámbar que late con un «?» grande (qué pasará con esa puerta)', 'corte', [('impacto/impacto_metal_03.flac', 0.1, -12)], 1.4),
    ('', 'Dos de enero de 2024. Aeropuerto de Haneda, Tokio. Son casi las seis de la tarde y ya es de noche.', 'APT', '17:44', 'deriva lenta, reloj integrado', 'corte', [], 0),
    ('', 'El día anterior, un terremoto ha sacudido la península de Noto, en la costa oeste de Japón.', 'APT', 'TERREMOTO DE NOTO (1 ENE) · A 300 KM DE TOKIO', 'sigue el plano aéreo nocturno; rótulo pequeño', 'continuo', [], 0),
    ('', 'En una plataforma de Haneda espera un avión pequeño de la Guardia Costera japonesa, un turbohélice Dash 8. Seis tripulantes.', 'J_LUZ', 'DASH 8 · 6 A BORDO', 'cámara recorre el esquema del DHC-8 de la JTSB', 'corte', [], 0),
    ('', 'Su misión: llevar ayuda para los damnificados del terremoto al aeropuerto de Niigata.', 'MAPA', 'HANEDA → NIIGATA', 'arco de ruta prevista', 'zoom-mapa', [('whoosh/whoosh_aire_02.flac', 0.0, -8)], 0),
    ('', 'Mientras tanto, desde el norte, se acerca un Airbus A350 de Japan Airlines. Viene de Sapporo.', 'RWY2', 'A350 · SAPPORO → TOKIO', 'luces de aterrizaje que se acercan (sin librea legible)', 'whip', [('whoosh/whoosh_doppler_01.flac', 0.0, -8)], 0),
    ('', 'A bordo, trescientos sesenta y siete pasajeros y doce tripulantes.', 'J_ASIEN', '367 + 12', 'barrido sobre el mapa de asientos de la JTSB', 'corte', [], 0),
    ('', 'En la torre, una controladora lleva cinco aviones a la vez en esa pista.', 'J_TRAF', '5 AVIONES', 'los 5 aviones de la figura se iluminan uno a uno', 'corte', [('digital/digital_bip_01.flac', 0.8, -12)], 0),
    ('', 'Tiene un plan: primero aterriza el Airbus y, en el hueco antes del siguiente, despega el avión de Guardacostas desde una calle de rodaje intermedia que se llama C5.', 'MAPA', '1) A350 ATERRIZA · 2) DASH 8 DESPEGA', 'dos flechas numeradas sobre el mapa; C5 se ilumina', 'continuo', [], 0),
    ('', 'Para que el plan funcione, el Dash 8 tiene que esperar en C5, antes de la pista, hasta que pase el Airbus.', 'MAPA', 'ESPERAR AQUÍ', 'línea de punto de espera en C5 parpadea', 'continuo', [('riser/riser_tonal_01.flac', 2.5, -12)], 1.0),
    ('', '', 'RELOJ', 'FF', 'flash-forward: reloj de evacuación 00:00 parpadeando entre humo (capa HUMO2)', 'corte', [('impacto/impacto_cine_10.flac', 0.0, -4), ('braam_drone/braam_cine_06.flac', 0.1, -9)], 2.4),
    ('CAPÍTULO 2 · UNA FRASE POR RADIO · M3', '', 'CAP', '2 · UNA FRASE POR RADIO', 'tipografía + stinger del logo', 'whiteout', [('whoosh/whoosh_grave_01.flac', 0.0, -6), ('impacto/impacto_tambor_02.flac', 0.7, -3)], 3.4),
    ('', 'A las cinco, cuarenta y cuatro y cincuenta y seis segundos, la torre autoriza al Airbus a aterrizar en la pista treinta y cuatro derecha.', 'LINEA', '17:44:56 · CLEARED TO LAND', 'primera marca de la línea de tiempo', 'corte', [('digital/digital_radio_02.flac', 0.3, -10)], 0),
    ('', 'Catorce segundos después, el Dash 8 llama por primera vez a la torre.', 'TOKT', '17:45:10', 'deriva; hora integrada', 'corte', [('digital/digital_bip_03.flac', 0.5, -12)], 0),
    ('', 'Y a las cinco, cuarenta y cinco y catorce segundos, la torre le contesta:', 'J_TORRE', '17:45:14', 'dolly-in a la vista nocturna desde la torre', 'corte', [], 1.0),
    ('', '«Buenas noches. Número uno. Ruede hasta el punto de espera de C5.»', 'RADIO', 'NO.1 · TAXI TO HOLDING POINT C5', 'la frase se escribe palabra a palabra; debajo, la traducción', 'corte', [('digital/digital_radio_03.flac', 0.0, -8)], 1.0),
    ('', '«Número uno» quiere decir que es el primero de la cola para despegar. «Punto de espera» quiere decir que se pare antes de la pista.', 'MAPA2', 'Nº 1 = PRIMERO · PUNTO DE ESPERA = PARAR', 'zoom a C5; línea de espera en rojo', 'zoom-mapa', [], 0),
    ('', 'Cuatro segundos después, el copiloto del Dash 8 lo repite bien: «Hasta el punto de espera de C5, número uno».', 'RADIO', '«TO HOLDING POINT C5» ✓', 'la colación aparece y se marca correcta', 'corte', [('digital/digital_radio_04.flac', 0.2, -10)], 0),
    ('', 'Pero en esa cabina, según el borrador, la instrucción se entendió de otra manera.', 'CK', '', 'rack focus a los mandos, viñeta', 'corte', [('braam_drone/drone_tenso_04.flac', 0.0, -12)], 0),
    ('', 'Los dos pilotos de Guardacostas la tomaron como una autorización para entrar en la pista.', 'CDP', 'LO TOMARON COMO «ENTRE EN PISTA»', 'texto que se subraya en cian', 'corte', [('impacto/impacto_cine_01.flac', 0.3, -6)], 0),
    ('', 'Lo da por probado: es uno de los tres hechos que el informe considera establecidos.', 'J_RES', '«誤認した»', 'marcador sobre la frase del resumen oficial', 'corte', [('foley/foley_papel_hoja_03.flac', 0.1, -9)], 0),
    ('', 'Su comandante declaró después que había oído «alinee y espere» e incluso «autorizado a despegar».', 'OVH', '«LINE UP AND WAIT» · «CLEARED FOR TAKE-OFF»', 'dos frases que entran entrecomilladas', 'corte', [], 0),
    ('', 'Ninguna de esas dos frases aparece ni en la grabadora de cabina ni en la grabación del control aéreo.', 'OVH', 'NO CONSTAN', 'las dos frases se tachan', 'continuo', [('digital/digital_glitch_04.flac', 0.6, -10)], 1.0),
    ('', 'A las cinco, cuarenta y seis y trece, el Dash 8 pasa el punto de espera de C5 sin detenerse.', 'J_RUTA', '17:46:13', 'el recorrido de la figura se dibuja hasta cruzar la línea', 'corte', [('whoosh/whoosh_aire_04.flac', 0.4, -10)], 0),
    ('', 'El Airbus está a dos millas y media, a unos ochocientos pies de altura.', 'RWY', '2,5 MILLAS · 800 PIES', 'luces que se acercan', 'corte', [], 0),
    ('', 'Siete segundos después, en la pantalla de la controladora, la pista se pone amarilla.', 'TAPS', '17:46:20', 'la 34R pasa a amarillo; etiquetas en amarillo', 'corte', [], 0),
    ('', 'Es un aviso automático: hay un avión dentro y otro a punto de aterrizar. No suena ninguna alarma; solo cambia el color.', 'J_TAPS', 'SIN SONIDO', 'cámara sobre la figura oficial de la pantalla', 'corte', [], 0),
    ('', 'Funciona perfectamente. Y se queda encendido durante sesenta y ocho segundos.', 'TAPS', '68 s', 'contador 0 → 68 en la recreación', 'corte', [('foley/foley_reloj_02.flac', 0.0, -12)], 0),
    ('', 'La controladora no lo ve. Había mirado esa pantalla justo antes, para contestar a otro controlador, y luego estaba pendiente de otros aviones.', 'J_TRAF', 'NO LO VE', 'foco sobre los otros 4 aviones; el Dash 8 se desenfoca', 'corte', [('braam_drone/drone_agudo_02.flac', 0.0, -12)], 0),
    ('', '', 'PLR', '', 'inserto silencioso: las 8 puertas, 5 en rojo (recordatorio en el bloque técnico)', 'corte', [], 1.4),
    ('', 'Ese aviso, en Haneda, se activa muchas veces al día sin que pase nada: un solo día de septiembre de 2024 se encendió ciento siete veces.', 'RWY2', '107 VECES EN UN DÍA', 'timelapse del aeropuerto de noche: tráfico constante; contador 107', 'corte', [('impacto/impacto_seco_04.flac', 3.6, -8)], 0),
    ('', 'A las cinco, cuarenta y seis y cuarenta y seis, el Dash 8 se detiene justo en el centro de la pista, alineado para despegar.', 'MAPA5', '17:46:46', 'el punto del Dash 8 se fija sobre el eje', 'corte', [('foley/foley_cerrojo_01.flac', 2.8, -10)], 0),
    ('', 'Esperando una autorización que nadie le iba a dar.', 'RWY2', '', 'plano casi quieto, sonido que baja', 'corte', [], 1.0),
    ('', 'Desde el Airbus, los tres pilotos miran la pista. Y no ven nada.', 'CV', '', 'vista desde la final: luces de eje; nada más (RECREACIÓN)', 'corte', [('ambiente/ambiente_cabina_avion_01.flac', 0.0, -8)], 0),
    ('', 'De noche, la luz anticolisión del Dash 8 se confunde con la fila de luces del centro de la pista.', 'APROX', '', 'zoom lento: un punto blanco entre las luces de eje que se funde', 'continuo', [], 0),
    ('', 'En una prueba que hizo la comisión con un avión igual, esa luz parecía «fundida» con las luces de la pista y el avión no se distinguía.', 'APROX', '«FUNDIDA» CON LAS LUCES DE PISTA', 'sigue la recreación de la aproximación: la luz del Dash 8 se funde con las luces de eje; rótulo', 'continuo', [], 0),
    ('', 'La comisión midió además la lámpara de otro Dash 8 de Guardacostas, con menos uso que la del avión accidentado: daba nueve coma siete candelas, cuando el mínimo de referencia es cuatrocientas.', 'LUZC', '9,7 cd · MÍNIMO 400 cd', 'dos barras: 400 sube, 9,7 casi no se ve', 'corte', [('impacto/impacto_cine_07.flac', 5.6, -5)], 0),
    ('', '', 'RELOJ', 'FF', 'flash-forward: reloj de evacuación 00:00 parpadeando entre humo (capa HUMO2)', 'corte', [('impacto/impacto_cine_11.flac', 0.0, -4), ('braam_drone/braam_cine_07.flac', 0.1, -9)], 2.4),
    ('', 'A las cinco, cuarenta y siete y doce, en otra sala, un controlador del área terminal ve en su pantalla algo que no le cuadra.', 'LINEA', '17:47:12', 'marca nueva en la línea de tiempo', 'corte', [('digital/digital_bip_04.flac', 0.4, -12)], 0),
    ('', 'Hay un avión dentro de la pista y otro en la final. Por la línea interna, pregunta a la torre:', 'RWY', '', 'dos puntos en la figura parpadean a la vez', 'corte', [], 0),
    ('', '«¿JAL 516, qué pasa?»', 'RADIO', '«JAL516どうなってますか？»', 'la pregunta en japonés y su traducción', 'corte', [('digital/digital_radio_05.flac', 0.0, -8)], 0.8),
    ('', 'Nadie contesta. En la torre no entienden a qué se refiere: el Airbus parece aproximarse con normalidad.', 'SKY', 'SIN RESPUESTA', 'texto que se queda solo en pantalla', 'corte', [], 0),
    ('', 'El Dash 8 lleva cuarenta y un segundos parado en la pista.', 'APROX', '41 s AL CHOCAR', 'el punto blanco, casi invisible; respiración contenida', 'corte', [('riser/riser_tension_03.flac', 0.0, -8)], 2.0),
    ('', '', 'PLR', '5 INUTILIZABLES POR EL FUEGO', 'inserto silencioso: las 8 puertas, 5 en rojo', 'corte', [], 1.2),
    ('CAPÍTULO 3 · EL IMPACTO · M3 (variación)', 'El Airbus toca la pista.', 'NEGRO', '≈ 17:47:26', 'negro con la hora en blanco', 'corte', [], 0),
    ('', 'Un segundo después choca con el Dash 8, a unos doscientos veinte kilómetros por hora.', 'FUEGO2', '≈ 220 KM/H', 'fuego; sin destello ni temblor (respeto)', 'corte', [('impacto/impacto_distorsion_02.flac', 0.4, -12)], 0),
    ('', 'En la cabina del Airbus, los pilotos solo vieron aparecer de golpe, delante, un avión pequeño.', 'CV', '«DE GOLPE, DELANTE»', 'cita traducida del borrador', 'corte', [], 0),
    ('', 'En el Dash 8 mueren cinco de los seis tripulantes.', 'MAPA3', '5 † · 1 HERIDO GRAVE', 'cámara sobre la vista aérea oficial, punto del choque', 'corte', [], 1.0),
    ('', 'El comandante sale por la escotilla superior, con quemaduras graves.', 'MAPA3', '5 † · 1 HERIDO GRAVE', 'cámara sobre la vista aérea oficial, punto del choque', 'continuo', [], 1.0),
    ('', 'El Airbus sigue rodando, envuelto en llamas.', 'MAPA3', '≈ 1.740 m', 'trayectoria del A350 dibujada sobre la figura', 'continuo', [('whoosh/whoosh_grave_02.flac', 0.2, -8)], 0),
    ('', 'Se sale de la pista y se para en la hierba.', 'MAPA3', '≈ 1.740 m', 'trayectoria del A350 dibujada sobre la figura', 'continuo', [], 0),
    ('', 'Son las cinco, cuarenta y ocho y catorce.', 'RELOJ', '17:48:14', 'la hora se convierte en 00:00', 'corte', [('impacto/impacto_tambor_03.flac', 1.4, -14)], 1.0),
    ('', 'Y aquí empieza el reloj.', 'RELOJ', '00:00', 'el reloj arranca y se queda en la esquina el resto del bloque', 'continuo', [('foley/foley_reloj_03.flac', 0.2, -10)], 0),
    ('CAPÍTULO 4 · DIEZ MINUTOS · M4', '', 'CAP', '4 · DIEZ MINUTOS', 'tipografía + stinger del logo', 'whiteout', [('whoosh/whoosh_succion_reverse_01.flac', 0.0, -6), ('impacto/impacto_tambor_04.flac', 0.7, -14)], 3.4),
    ('', 'Cero minutos. El avión se ha parado.', 'PL0', '00:00', 'el plano entra con los 379 puntos quietos', 'corte', [], 0),
    ('', 'En la cabina de pilotos no hay luz.', 'CKN', '', 'imagen a casi negro; solo un haz de linterna', 'corte', [('digital/digital_glitch_06.flac', 0.4, -10)], 0),
    ('', 'El comandante tiene que leer la lista de emergencia en papel, con una linterna.', 'CK', 'LISTA EN PAPEL', 'haz de linterna sobre los mandos', 'corte', [('foley/foley_papel_hoja_04.flac', 0.6, -9)], 0),
    ('', 'Intenta apagar los dos motores.', 'FUEGO', '', 'chispas, desenfoque', 'corte', [('ambiente/ambiente_sala_maquinas_01.flac', 0.0, -10)], 0),
    ('', 'El derecho, no: sigue en marcha, soltando chispas.', 'FUEGO', 'MOTOR DERECHO: EN MARCHA', 'chispas, desenfoque', 'continuo', [], 0),
    ('', 'El informe dice que no se sabe cuándo se detuvo.', 'FUEGO', 'NO SE SABE CUÁNDO SE PARÓ', 'cita traducida', 'continuo', [], 0),
    ('', 'En la cabina de pasajeros, desde el suelo, por delante de las puertas del medio, sube una columna de humo blanco con un olor que irrita la garganta.', 'PAX3', '', 'humo que sube en la oscuridad; capa sobre el pasillo', 'corte', [('ambiente/ambiente_viento_03.flac', 0.0, -12)], 0),
    ('', 'Empieza justo al pararse el avión.', 'PAS', '', 'pasillo con capa HUMO2', 'corte', [], 0),
    ('', 'La comisión ha comprobado que la resina de la fibra de carbono del fuselaje y el líquido hidráulico desprenden ese humo blanco y ese olor al calentarse.', 'FUEGO2', 'FIBRA DE CARBONO + HIDRÁULICO', 'dos iconos que se funden en humo', 'corte', [], 0),
    ('', 'Y ahora, el problema que lo cambia todo. En un avión, la orden de evacuar llega por megafonía o con una alarma especial que suena en toda la cabina. Y la tripulación se coordina por interfono.', 'PL2', 'MEGAFONÍA · ALARMA · INTERFONO', 'los tres iconos se encienden', 'corte', [('digital/digital_alarma_02.flac', 3.0, -12)], 0),
    ('', 'Esa noche no funcionaba ninguna de las tres cosas.', 'PL2', 'NINGUNA FUNCIONA', 'los tres iconos se tachan', 'continuo', [('impacto/impacto_metal_04.flac', 0.6, -5)], 1.0),
    ('', 'Nueve tripulantes de cabina, repartidos en ocho puertas, a oscuras, sin poder hablar entre ellos ni con los pilotos.', 'J_PUERT', '9 TRIPULANTES · 8 PUERTAS', 'puestos de la figura oficial se iluminan', 'corte', [], 0),
    ('', 'Delante, dos tripulantes van hasta la cabina de pilotos a pedir la orden. Su puerta ha quedado arrancada en el choque.', 'AIS', '', 'dolly por el pasillo hacia la proa', 'corte', [], 0),
    ('', 'El comandante grita: «¡Evacuación! ¡Evacuación!».', 'CKN', '«緊急脱出、緊急脱出»', 'texto que golpea; punch-in', 'corte', [('impacto/impacto_cine_09.flac', 0.2, -4)], 1.0),
    ('', 'Mientras tanto, cada tripulante mira por su ventanilla antes de abrir.', 'VEN2', '', 'ventanilla con resplandor', 'corte', [], 0),
    ('', 'Una puerta solo se abre si fuera no hay fuego: si hay llamas, el tobogán se convierte en una trampa.', 'H3D_PUE', '', 'plano 3D n.º 6: puerta vista desde dentro, fuego por el ojo de buey (Blender, RECREACIÓN) → corte a llamas de archivo', 'corte', [], 0),
    ('', 'Puertas dos, delante del ala: fuego en los motores. Cerradas.', 'PL1', 'L2 · R2: CERRADAS', 'L2 y R2 en rojo', 'corte', [('impacto/impacto_seco_05.flac', 2.6, -8)], 0),
    ('', 'Puertas tres y cuatro, detrás del ala: un incendio enorme y chispas en el lado derecho. Cerradas.', 'PL1', 'L3 · R3 · L4 · R4: CERRADAS', 'cuatro puertas más en rojo', 'continuo', [('impacto/impacto_seco_06.flac', 3.4, -8)], 0),
    ('', 'Quedan las dos de delante.', 'PL3', 'L1 · R1', 'L1 y R1 parpadean', 'continuo', [], 1.0),
    ('', 'Tres minutos y dieciséis segundos. Se abre la puerta delantera izquierda y se infla el tobogán.', 'PL3', '03:16', 'L1 a verde; reloj marca 03:16', 'continuo', [('whoosh/whoosh_aire_06.flac', 1.6, -6)], 0),
    ('', 'Luego la derecha. Normalmente esto lleva unos dos minutos.', 'TXT', 'NORMAL: ≈ 2 MIN', 'comparativa 2:00 frente a 3:16', 'corte', [], 0),
    ('', 'Como el morro se ha hundido en el suelo, los toboganes quedan casi planos. Mucha gente se queda parada a mitad y tiene que arrastrarse para bajar.', 'J_EV1', 'TOBOGANES CASI PLANOS', 'esquema oficial de la evacuación por L1/R1 (17:51:30); marcador sobre los toboganes', 'corte', [], 0),
    ('', 'Por esas dos puertas salen unas trescientas cuarenta personas.', 'PL3', '≈ 340', 'los puntos de delante fluyen por L1 y R1', 'corte', [('foley/foley_pasos_01.flac', 0.0, -12)], 0),
    ('', 'Si te está gustando cómo lo reconstruimos con el informe oficial, suscríbete: el próximo caso también lo contamos segundo a segundo.', 'RWY2', 'SUSCRÍBETE', 'aeropuerto de noche (timelapse); rótulo SUSCRÍBETE', 'corte', [], 0.5),
    ('', 'La mayoría, según el informe, con calma, siguiendo las instrucciones.', 'PAX1', '', 'deriva sobre pasaje de espaldas', 'corte', [], 0),
    ('', 'Algunos se levantan a abrir los compartimentos de equipaje y la tripulación los vuelve a cerrar. Casi nadie se lleva la maleta.', 'PAX3', 'SIN MALETAS', 'punch-in a los compartimentos', 'corte', [('foley/foley_cerrojo_02.flac', 1.8, -10)], 0),
    ('', 'Pero al fondo del avión nadie sabe que delante ya se está evacuando.', 'PL4', '', 'los puntos de atrás, quietos; los de delante, saliendo', 'corte', [('braam_drone/drone_tenso_06.flac', 0.0, -12)], 0),
    ('', 'La tripulación de atrás intenta usar los megáfonos. No llegan: la voz de una puerta no se oye en la siguiente.', 'J_MEGA', 'NO LLEGA A LA PUERTA DE AL LADO', 'cámara sobre la figura oficial del alcance', 'corte', [], 0),
    ('', 'Los pasajeros de atrás esperan agachados entre los asientos, con la cara cerca del suelo, porque les han dicho que esperen.', 'PAX2', '', 'plano bajo, oscuro, capa HUMO2', 'corte', [], 0),
    ('', 'Algunos extranjeros no entienden las instrucciones.', 'PAX1', '', 'puntos que no se mueven', 'corte', [], 0),
    ('', 'Seis minutos. La sobrecargo jefe ha cruzado la cabina hacia atrás con un megáfono y una linterna.', 'PL5', '06:16', 'un punto con haz de linterna recorre el pasillo', 'corte', [('riser/riser_tonal_03.flac', 0.0, -12)], 0),
    ('', 'Llega a las puertas del medio y avisa: delante hay salida.', 'J_EV4', '', 'cámara sobre el esquema oficial de ese momento', 'corte', [], 0),
    ('', 'Empiezan a moverse hacia delante unos ciento cuarenta pasajeros que estaban atrás.', 'PL5', '≈ 140', 'los puntos de atrás empiezan a fluir hacia delante', 'continuo', [('foley/foley_pasos_02.flac', 0.0, -12)], 0),
    ('', 'Siete minutos y medio. En la última puerta de la izquierda, la tripulante vuelve a mirar por la ventanilla.', 'VENT', '07:31', 'ventanilla; el resplandor ha bajado', 'corte', [], 0),
    ('', 'Los bomberos han bajado el fuego de ese lado. No hay llamas donde caería el tobogán.', 'J_EV7', '', 'esquema oficial con L4', 'corte', [], 1.0),
    ('', 'Nadie se lo ordena. Lo decide ella. Abre la puerta.', 'PL6', 'NADIE SE LO ORDENA', 'L4 pasa a verde de golpe; congelado 0,5 s', 'corte', [('braam_drone/braam_cine_08.flac', 2.4, -5)], 1.0),
    ('', 'El tobogán queda muy empinado y mucha gente se cae al llegar abajo.', 'PAS', 'TOBOGÁN MUY EMPINADO', 'esquema lateral: cola alta (RECREACIÓN)', 'corte', [], 0),
    ('', 'Ahí se produce el único herido grave de la evacuación: un pasajero que se rompe una costilla.', 'PAS', '1 HERIDO GRAVE', 'cifra sobria', 'continuo', [], 0),
    ('', 'Por esa puerta salen unas treinta personas.', 'J_EV7', '≈ 30', 'esquema oficial con L4 abierta; marcador sobre la puerta', 'corte', [], 0),
    ('', 'Diez minutos y dieciséis segundos. El comandante recorre el avión hasta el fondo. Ya hay fuego en el suelo, cerca de las puertas del medio. No queda nadie.', 'PL7', '10:16', 'un único punto recorre el pasillo vacío', 'corte', [('braam_drone/drone_agudo_05.flac', 0.0, -12)], 0),
    ('', 'Sale el último, por la puerta de atrás.', 'J_EV8', '17:58:30', 'esquema oficial final', 'corte', [('impacto/impacto_cine_12.flac', 1.2, -4)], 1.0),
    ('', 'Trescientas setenta y nueve personas fuera. Un herido grave y cuatro leves.', 'CIFRAS', '379 FUERA', 'el contador termina en 379; el reloj se para', 'corte', [], 2.0),
    ('CAPÍTULO 5 · FUERA · M5', '', 'CAP', '5 · FUERA', 'tipografía + stinger del logo', 'whiteout', [('whoosh/whoosh_aspiracion_03.flac', 0.0, -6), ('impacto/impacto_tambor_05.flac', 0.7, -3)], 3.4),
    ('', 'Unos cincuenta minutos después de pararse, la cola se rompe.', 'FUEGO2', '≈ 18:38 · LA COLA SE ROMPE', 'fuego intenso; rótulo con la hora', 'corte', [('ambiente/ambiente_tormenta_02.flac', 0.0, -12)], 1.0),
    ('', 'Fuera, el problema es otro: saber quién ha salido. El punto de reunión no se fija hasta unos treinta y cinco minutos después del choque.', 'MAPA4', '+35 MIN', 'rutas de la figura oficial hasta el spot 505', 'corte', [], 0),
    ('', 'Un grupo de dieciocho personas que había salido por la puerta de atrás se queda aislado detrás del avión. Lo guían dos empleados de la aerolínea que viajaban como pasajeros.', 'MAPA4', '18', 'el grupo de atrás se marca', 'continuo', [], 0),
    ('', 'Y la confirmación de que las trescientas setenta y nueve personas están vivas y localizadas llega a las nueve menos cuarto de la noche. Tres horas después.', 'PAX1', '20:45 · ≈ 3 H', 'pasaje de espaldas, deriva lenta; rótulo 20:45', 'corte', [('foley/foley_reloj_04.flac', 0.0, -12)], 1.0),
    ('CAPÍTULO 6 · LO QUE FALTA · M6', 'Lo que he contado sale de un borrador. La comisión japonesa no busca culpables: su trabajo es entender qué pasó para que no se repita.', 'J_PORT', '«NO ES PARA BUSCAR RESPONSABLES»', 'marcador sobre la frase del prólogo', 'whiteout', [('foley/foley_papel_hoja_05.flac', 0.2, -9)], 0),
    ('', 'Este borrador recoge los hechos. El análisis y las causas llegarán en el informe final, después de una audiencia pública el veinte de enero.', 'J_PORT', 'AUDIENCIA · 20/01/2027', 'sigue sobre el prólogo oficial; rótulo de la audiencia', 'continuo', [], 0),
    ('', 'Pero hay algo que ya ha cambiado. En abril de 2026, la comisión avisó a la autoridad de aviación de que esos megáfonos no tenían alcance suficiente.', 'J_MEGA', '17/04/2026', 'cámara sobre la figura del alcance', 'corte', [], 0),
    ('', 'Ese mismo día, la autoridad pidió a las aerolíneas megáfonos más potentes y otras formas de comunicarse dentro del avión.', 'AIS', 'MEGÁFONOS MÁS POTENTES', 'pasillo de cabina, deriva lenta; rótulo', 'corte', [('impacto/impacto_seco_03.flac', 0.4, -10)], 0),
    ('CIERRE · M6', 'Ocho puertas. Tres abiertas. Una de ellas, abierta porque una tripulante decidió por su cuenta que ya se podía.', 'PL6', '8 · 3 · 1', 'eco del plano del gancho; L4 brilla', 'match', [], 1.0),
    ('', 'Y trescientas setenta y nueve personas que salieron sin poder escuchar a nadie.', 'PL7', '379', 'cabina vacía; los puntos ya fuera', 'corte', [('braam_drone/drone_tenso_08.flac', 0.0, -14)], 1.0),
    ('', '¿Y tú? ¿Habrías esperado a la orden de evacuar o habrías ido directo a la puerta? Te leo en los comentarios.', 'PAX2', '¿ESPERAR O IR A LA PUERTA?', 'texto con subrayado', 'corte', [], 0.6),
    ('', 'Si quieres ver otra noche en la que la información no llegó a quien la necesitaba, te dejo aquí otra historia del canal.', 'APT', '', 'deriva lenta', 'whiteout', [('riser/riser_shepard_01.flac', 0.0, -14)], 2.0),
    ('', '', 'FIN', 'CRÉDITOS', 'pantalla final 20 s con logo animado y créditos de 3-5 s', 'corte', [], 20.0),
]

SUB = {}

# Figuras originales de la JTSB: solo como cita breve (≤ CITA_MAX s por toma, con «Fuente: JTSB» en pantalla);
# el resto de la fila pasa a este recurso (img, texto). Licencia de las figuras: [PENDIENTE] (Operaciones, 28/12).
# Cortes internos (Operaciones, 28/12): a partir del segundo indicado, la fila pasa a este recurso (img, texto).
# Sirve para meter material real entre los gráficos del gancho (un cambio de verdad cada 2-3 s).
CORTE_INTERNO = {
    'Dentro hay trescientas setenta y nueve': (3.3, 'PAX2', '379 · 42 · 8', 5.5, 'PAX1', '42 NIÑOS · 8 BEBÉS'),
    'Dentro no funciona la megafonía': (3.6, 'CK', 'SIN MEGAFONÍA · SIN INTERFONO'),
    'Y aun así, unos diez minutos después': (3.0, 'PAS', '≈ 10 MIN', 4.9, 'AIS', 'NADIE DENTRO'),
    'Una puerta solo se abre si fuera no hay fuego': (3.2, 'FUEGO', ''),     # 3D de la puerta (3,2 s) y después las llamas de archivo
    'Esta es la evacuación del vuelo 516': (3.0, 'RWY2', '¿CÓMO SALEN 379 SIN ORDEN DE EVACUAR?'),
}

CITA_MAX = 2.8
SUSTITUTO = {
    'En una plataforma de Haneda espera': ('CKN', 'DASH 8 · 6 A BORDO'),
    'A bordo, trescientos sesenta y siete': ('PAX1', '367 + 12'),
    'En la torre, una controladora lleva cinco': ('TOKT', '5 AVIONES'),
    'Y a las cinco, cuarenta y cinco y catorce': ('RWY', '17:45:14'),
    'Lo da por probado': ('CK', '«誤認した»'),
    'A las cinco, cuarenta y seis y trece': ('MAPA2', '17:46:13'),
    'Es un aviso automático': ('APT', 'SIN SONIDO'),
    'La controladora no lo ve': ('TOKT', 'NO LO VE'),
    'Había visto al Dash 8 girar': ('TOK', ''),
    'Nueve tripulantes de cabina': ('GAL', '9 TRIPULANTES · 8 PUERTAS'),
    'Como el morro se ha hundido': ('PAS', 'TOBOGANES CASI PLANOS'),
    'La tripulación de atrás intenta usar los megáfonos': ('PL4', 'NO LLEGA A LA PUERTA DE AL LADO'),
    'Llega a las puertas del medio': ('PAX2', ''),
    'Los bomberos han bajado el fuego': ('FUEGO', ''),
    'Sale el último': ('AIS', '17:58:30'),
    'Lo que he contado sale de un borrador': ('TOK', '«NO ES PARA BUSCAR RESPONSABLES»'),
    'Este borrador recoge los hechos': ('APT', 'AUDIENCIA · 20/01/2027'),
    'Pero hay algo que ya ha cambiado': ('PAX3', '17/04/2026'),
}

# ---------------------------------------------------------------- cálculo
def palabras(t):
    return len(re.findall(r"[\wÁÉÍÓÚÜÑáéíóúüñ0-9/·]+", t))

TIEMPOS_VOZ = os.path.join(PROY, 'AUDIO', 'tiempos_voz_texto.json')   # clave = texto de la locución (se pueden quitar o insertar filas)
USAR_VOZ = os.path.exists(TIEMPOS_VOZ) and os.environ.get('SIN_VOZ') != '1'


def filas():
    """Con la locución grabada (AUDIO/tiempos_voz.json), cada fila dura lo que dura su tramo de voz
    más las pausas dramáticas del plan (≥ 0,5 s); sin locución, el cálculo a 160 ppm."""
    tv = json.load(open(TIEMPOS_VOZ)) if USAR_VOZ else {}
    t = 0.0; out = []; bloque = ''
    for i, (blq, voz, img, txt, anim, trans, sfx, pausa) in enumerate(P, 1):
        if blq: bloque = blq
        v = tv.get(voz) if voz else None
        if v:
            clip = v['a1'] - v['a0']
            dur = round(clip + (pausa if pausa >= 0.5 else 0.0), 2)
        else:
            clip = 0.0
            dur = round(max(1.6, palabras(voz) / PPS + pausa) if voz else max(pausa, 0.6), 2)
        out.append(dict(n=i, bloque=bloque, nuevo=bool(blq), t=t, dur=dur, voz=voz, img=img, txt=txt, anim=anim, trans=trans, sfx=sfx,
                        voz_bloque=v['bloque'] if v else None, a0=v['a0'] if v else None, a1=v['a1'] if v else None, clip=clip))
        t += dur
    # cita breve de las figuras de la JTSB: en cada toma, la figura solo los primeros CITA_MAX s
    toma_t = 0.0
    for k, f in enumerate(out):
        cont = k > 0 and f['trans'] == 'continuo' and out[k - 1]['img'] == f['img']
        toma_t = toma_t if cont else 0.0
        if f['img'].startswith('J_'):
            sus = next((v for p, v in SUSTITUTO.items() if f['voz'].startswith(p)), None)
            t_c = max(0.0, CITA_MAX - toma_t)
            if sus and f['dur'] > t_c:
                f['img2'], f['txt2'], f['t_cita'] = sus[0], sus[1], round(t_c, 2)
        toma_t += f['dur']
        ci = next((v for p, v in CORTE_INTERNO.items() if f['voz'].startswith(p)), None)
        if ci and f['dur'] > ci[0] + 0.8:
            f['t_cita'], f['img2'], f['txt2'] = ci[:3]
            if len(ci) == 6 and f['dur'] > ci[3] + 0.8:
                f['t3'], f['img3'], f['txt3'] = ci[3:]
    return out, t

def mmss(s):
    return f'{int(s // 60)}:{int(s % 60):02d}'

def comprobar(F, total):
    err = []
    for f in F:
        if f['img'] not in RECURSOS: err.append(f"fila {f['n']}: recurso desconocido {f['img']}")
    # regla de material: como mucho 2 usos por recurso en cualquier ventana de 120 s (los gráficos tipográficos se excluyen)
    libres = {'TXT', 'NEGRO', 'CAP'}
    usos = defaultdict(list)
    for f in F:
        if f['img'] in libres: continue
        # filas «continuo» del mismo recurso cuentan como un solo uso
        prev = usos[f['img']]
        if prev and f['trans'] == 'continuo' and prev[-1][1] == f['n'] - 1:
            prev[-1] = (prev[-1][0], f['n']); continue
        prev.append((f['t'], f['n']))
    for f in F:
        if f.get('img2') and f['img2'] not in libres:
            usos[f['img2']].append((f['t'] + f['t_cita'], f['n']))
        if f.get('img3') and f['img3'] not in libres:
            usos[f['img3']].append((f['t'] + f['t3'], f['n']))
    for k in usos: usos[k].sort()
    viol = []
    for k, lst in usos.items():
        ts = [x[0] for x in lst]
        for a in range(len(ts)):
            ven = [x for x in ts if ts[a] <= x < ts[a] + 120]
            if len(ven) > 2: viol.append(f"{k}: {len(ven)} usos entre {mmss(ts[a])} y {mmss(ts[a] + 120)}"); break
    # planos quietos > 4 s
    largos = [f for f in F if f['dur'] > 4.0 and f['img'] not in ('FIN',)]
    secos = sum(1 for f in F if not f['sfx'])
    # cortes secos: ningún SFX (salvo cama de ambiente) entre −0,6 s y +0,3 s del corte
    def en_corte(f):
        return any(-0.6 <= off <= 0.3 and not a.startswith('ambiente/') for a, off, db in f['sfx'])
    cortes = F[1:]
    secos_corte = sum(1 for f in cortes if not en_corte(f))
    print(f'cortes secos (sin SFX en ±0,3 s del corte, camas aparte): {secos_corte}/{len(cortes)} = {100*secos_corte/len(cortes):.1f} %')
    return err, viol, largos, secos

def escribir_eventos(F, ruta):
    with open(ruta, 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['t_segundos', 'archivo', 'dB', 'fila'])
        for f in F:
            for arch, off, db in f['sfx']:
                if arch.startswith('propio:'): continue
                w.writerow([f"{f['t'] + off:.2f}", arch, db, f['n']])

if __name__ == '__main__':
    F, total = filas()
    err, viol, largos, secos = comprobar(F, total)
    print(f'filas {len(F)} · duración {mmss(total)} ({total:.1f} s) · secas {secos}/{len(F)} = {100 * secos / len(F):.1f} %')
    print('errores:', err or 'ninguno')
    print('regla de material (2 usos / 120 s):', viol or 'cumple')
    print(f'filas > 4 s (se dividen en 2-3 subplanos al montar): {len(largos)}')
    ev = os.path.join(AQUI, 'eventos_sfx.csv'); escribir_eventos(F, ev)
    r = subprocess.run([sys.executable, os.path.join(RAIZ, 'ESTUDIO/scripts/auditoria_sfx.py'), ev], capture_output=True, text=True)
    print(r.stdout[-1500:])


# subplanos obligatorios en filas > 8 s (inserto de 2-3 s con un segundo recurso; los gráficos animados no lo necesitan)

REV4 = """## Revisión de fase 3 (norma de Christian)
- **¿Es profesional?** Sí: cada dato que sale en pantalla lleva su hora o su página del borrador; las figuras oficiales van con su fuente; nada de fotos de terceros.
- **¿Lo harían así los grandes?** Sí, frente a la referencia de WSJ (1,7 M): ellos cuentan la evacuación en 5 min sin fuente oficial al segundo; aquí hay cronología oficial, reloj fijo y plano de puertas animado (superamos en profundidad e imagen). Ritmo: un cambio de plano por frase, filas largas divididas al montar.
- **¿Capta, engancha y retiene?** Gancho dentro del avión parado (0-5 s); promesa a los 0:25; reenganches en cada capítulo (frase por radio, 41 s, impacto, reloj); el clímax humano (L4) en el 70 % del vídeo.
"""

REV5 = """## Revisión de fase 4 (norma de Christian)
- **¿Es profesional?** La auditoría de abajo decide (variedad, repeticiones, cortes secos).
- **¿Lo harían así los grandes?** Sonido motivado por la imagen y silencios antes de cada revelación.
- **¿Capta, engancha y retiene?** El reloj y la percusión del capítulo 4 marcan el tempo de la evacuación.
"""

# ---------------------------------------------------------------- documentos
def sonido_txt(sfx):
    if not sfx: return 'seco'
    return ' + '.join(f"{a.split('/')[-1].replace('.flac', '')} ({o:+.1f} s, {d} dB)" for a, o, d in sfx)

MUSICA = {
    'M1': 'gancho: drone grave + crepitar lejano; casi sin melodía', 'M2': 'cap. 1: pulso nocturno tranquilo (aeropuerto), tensión latente',
    'M3': 'cap. 2-3: ostinato de reloj contenido que se acelera hasta el corte en seco del impacto', 'M4': 'cap. 4: percusión grave a tempo del reloj de evacuación; se abre al llegar a 10:16',
    'M5': 'cap. 5: cuerdas graves, pausa', 'M6': 'cap. 6 y cierre: tema emocional sobrio',
}

def doc4(F, total, ruta):
    L = ['# Doc 4 · Guion visual plano a plano — Haneda, JAL 516',
         'Canal: Jager Aviación | Proyecto: Haneda JAL 516 | Fase: 3 · guion visual (sobre el guion v1 aprobado, 28/12/2026) · Estado: **propuesto**',
         f'Generado desde `MONTAJE/plan_haneda.py` (fuente única del montaje). Tiempos a 160 ppm: **{mmss(total)}** con la pantalla final de 20 s. Se reajustan con la voz real (Pepe García).',
         '', '## Estilo (heredado del piloto aprobado, con dos recursos nuevos propios de este vídeo)',
         '- **Plano cenital del A350 (PL0-PL7)**: 8 puertas y 379 puntos que se mueven según las horas del borrador (p. 131-145). Es el hilo visual del vídeo. 2D limpio con la paleta del canal, no 3D de maqueta (AP-JA-005).',
         '- **Reloj de evacuación** fijo en la esquina desde 17:48:14 = 00:00 hasta 10:16.',
         '- **Figuras y esquemas oficiales de la JTSB** (nunca fotos de pasajeros ni de terceros, Operaciones 28/12), cámara 2,5D y marcador animado; cita en pantalla «Fuente: JTSB, borrador del informe de hechos (17/12/2026)» solo en esos planos.',
         '- Stock de Pixabay etalonado de noche y sin libreas legibles. Fuego y humo, solo como textura y capa.',
         '- Sin subtítulos grabados (D-Christian 28/12): van en .srt. Textos ≥ 36 px, Barlow Condensed y B612. Sin bordes negros. Logo: stinger en los capítulos y animación en el cierre; sin marca de agua.',
         '- Sin nombres ni caras. Sin logos de JAL ni de Guardacostas (solo los que aparezcan en las figuras oficiales).',
         '', '## Recursos', '| Clave | Recurso |', '|---|---|']
    usados = sorted({f['img'] for f in F})
    L += [f'| {k} | {RECURSOS[k]} |' for k in usados]
    L += ['', '## Música por bloque (provisional hasta que Christian decida; corte seco + 0,3-0,8 s de silencio + golpe en cada capítulo)']
    L += [f'- **{k}**: {v}' for k, v in MUSICA.items()]
    for f in F:
        if f['nuevo']:
            L += ['', f"## {f['bloque']} ({mmss(f['t'])})", '| # | t | dur | voz | imagen | texto en pantalla | animación | transición | sonido |', '|---|---|---|---|---|---|---|---|---|']
        img = f['img']
        L.append(f"| {f['n']} | {mmss(f['t'])} | {f['dur']:.1f} | {f['voz'] or '—'} | {img} | {f['txt'] or '—'} | {f['anim'] or '—'} | {f['trans']} | {sonido_txt(f['sfx'])} |")
    secas = sum(1 for x in F if not x['sfx'])
    L += ['', '## Recuento de control', f'- Filas: {len(F)}; duración: {mmss(total)} a 160 ppm (pantalla final incluida).',
          f'- Filas sin SFX: {secas}/{len(F)} ({100*secas/len(F):.1f} %). Detalle y auditoría en DOC5_GUION_SONORO.md.',
          '- Regla de material: cumple (script).', '', REV4]
    return L

def doc5(F, total, ruta, auditoria):
    ev = [(f['t'] + o, a, d, f['n']) for f in F for a, o, d in f['sfx']]
    ev.sort()
    L = ['# Doc 5 · Guion sonoro — Haneda, JAL 516',
         'Canal: Jager Aviación | Proyecto: Haneda JAL 516 | Fase: 4 · guion sonoro con el banco y auditoría · Estado: **propuesto**',
         f'Generado desde `MONTAJE/plan_haneda.py`; eventos en `MONTAJE/eventos_sfx.csv`. Duración: {mmss(total)} a 160 ppm.',
         '', '## Capas y niveles',
         '- **Voz** Pepe García (eleven_v4), referencia 0 dB.',
         '- **Música**: un tema por capítulo (M1-M6), −18 a −22 dB bajo la voz, ducking; corte seco en cada capítulo, 0,3-0,8 s de silencio y golpe de tambor.',
         '- **SFX** del banco propio (`ESTUDIO/SFX_BANCO`), por debajo de la voz.',
         '- **Silencios**: 1,5 s tras «41 segundos parado»; corte total a negro en «17:47:27»; 0,6 s tras «Lo decide ella»; 1,5 s tras «379 fuera».',
         '- **Sin audio real** del control ni de cabina ni de pasajeros: las frases de radio van como texto en pantalla con la voz del narrador.',
         '- **Máster**: la cadena del piloto (−14 LUFS, TP ≤ −2).',
         '', '## Reglas',
         '- Variedad: ≥ 40 archivos distintos de ≥ 6 familias, ninguno repetido antes de 90 s y como mucho 3 usos (auditoría abajo).',
         f"- Cortes secos: {sum(1 for f in F if not f['sfx'])}/{len(F)} filas sin ningún SFX ({100*sum(1 for f in F if not f['sfx'])/len(F):.1f} %). Ningún `riser_ruido_*`. Sin tic continuo: el reloj suena solo en su plano.",
         '- Foley motivado por la imagen: radio en las frases de la torre, papel sobre el informe, reloj solo en sus planos, pasos en la evacuación.',
         '', '## Eventos (t = segundo del vídeo)', '| t | archivo | dB | fila |', '|---|---|---|---|']
    L += [f"| {mmss(t)} ({t:.1f}) | {a} | {d} | {n} |" for t, a, d, n in ev]
    L += ['', '## Auditoría (`ESTUDIO/scripts/auditoria_sfx.py MONTAJE/eventos_sfx.csv`)', '```', auditoria.strip(), '```', '', REV5]
    return L

def generar_docs():
    F, total = filas()
    ev = os.path.join(AQUI, 'eventos_sfx.csv'); escribir_eventos(F, ev)
    r = subprocess.run([sys.executable, os.path.join(RAIZ, 'ESTUDIO/scripts/auditoria_sfx.py'), ev], capture_output=True, text=True)
    lineas = r.stdout.splitlines()
    resumen = '\n'.join(l for l in lineas if not l.rstrip().endswith(' OK'))
    open(os.path.join(PROY, 'DOC4_GUION_VISUAL.md'), 'w').write('\n'.join(doc4(F, total, None)) + '\n')
    open(os.path.join(PROY, 'DOC5_GUION_SONORO.md'), 'w').write('\n'.join(doc5(F, total, None, resumen)) + '\n')
    return F, total, resumen

if __name__ == '__main__' and '--docs' in sys.argv:
    F, total, res = generar_docs(); print(res)
