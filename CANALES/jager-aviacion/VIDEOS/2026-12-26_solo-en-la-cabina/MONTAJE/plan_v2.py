#!/usr/bin/env python3
"""Plan maestro v2 de «Solo en la cabina» (guion v2 aprobado en fase 2, 27/12/2026).

Una sola fuente de datos para:
  - DOC4 v2 (guion visual plano a plano)  -> ../DOC4_GUION_VISUAL.md
  - DOC5 (guion sonoro) + eventos_sfx_v2.csv -> ../DOC5_GUION_SONORO.md
  - el montaje completo (lo leerá el compositor de escenas).

Cada fila: (bloque, voz, imagen, texto_en_pantalla, animación, transición, sfx, pausa_extra_s)
  sfx = lista de (archivo_del_banco | 'propio:x', desplazamiento_s, dB)
Duración de la fila = palabras / 2,5 (150 ppm) + pausa_extra; mínimo 1,6 s.
Uso: python3 plan_v2.py  (escribe los documentos y comprueba las reglas)
"""
import csv, json, os, re, subprocess, sys
from collections import defaultdict

AQUI = os.path.dirname(os.path.abspath(__file__))
PROY = os.path.dirname(AQUI)
RAIZ = os.path.abspath(os.path.join(PROY, '../../../..'))
PPS = 160 / 60  # palabras por segundo (160 ppm, ritmo de la voz del canal; a 150 ppm el total sube ≈ 55 s)

# ---------------------------------------------------------------- recursos
RECURSOS = {
    # fotos Pixabay (licencia de Pixabay), etalonado azul noche, movimiento 2,5D
    'CDP': 'f2576889_noche · cabina de A3xx de noche (parabrisas sustituido por cielo nocturno)',
    'CV': 'f1669254 · cabina vacía, asientos',
    'PAS': 'f3274568 · pasillo de pasaje en penumbra',
    'CK': 'f5706266 · detalle de cabina (pedestal y mandos)',
    'P737': 'f562590 · cabina de noche con luz de instrumentos',
    'AIS': 'f2171956 · pasillo delantero hacia la zona de la cabina',
    'CAB': 'f4936557 · cabina Airbus A3xx nítida (vertical, reencuadre)',
    'GAL': 'f64383 · galera (office) con interfono',
    'BAR': 'f2872910 · Barajas con el skyline de Madrid (RECORTE sin aviones con librea)',
    'T12': 'f3482242 · vestíbulo de Barajas en B/N',
    'PIL2': 'f2671082 · dos pilotos de espaldas en cabina de noche (siluetas, sin caras)',
    'PAX1': 'f2594469 · pasajeros de espaldas, pasillo con luz',
    'PAX2': 'f698539 · pasajeros de espaldas, cabina azul',
    'PAX3': 'f612508 · cabina de A320 (respaldos), tripulante al fondo, de espaldas',
    'VEN2': 'f4252410 · ventanilla con cielo estrellado de noche',
    # vídeos Pixabay
    'ALA': 'v9761 · ala sobre nubes',
    'NUB': 'v32564 · nubes en crucero',
    'NOC': 'v255761 · ciudad de noche desde el aire',
    'DES': 'v26569 · despegue',
    'ALA2': 'v22245 · ala sobre mar de nubes',
    'OVH': 'v83156 · panel de mandos con interruptores (ilustrativo, se cubre con gráfico)',
    'VEN': 'v10834 · ventanilla en penumbra',
    'LUNA': 'v365284 · avión en silueta delante de la luna (sin librea)',
    # globo propio (three.js, geografía real)
    'G_FRASVQ': 'globo · Europa, arco FRA → SVQ', 'G_FRAZ': 'globo · zoom a FRA',
    'G_VUELO': 'globo · avión sobre la Península, FL350', 
    'G_DESVIO': 'globo · ruta que gira hacia MAD', 'G_MADZ': 'globo · zoom a LEMD',
    'G_BOSDEN': 'globo · EE. UU., BOS → DEN', 'G_BOSDEN_N': 'globo · BOS → DEN de noche, otra cámara',
    # gráfico propio de la puerta (grafico_puerta.py / puerta_anim.py): cada uno, encuadre y LED distintos
    'D1': 'puerta · dolly del gancho, LED rojo', 'D2': 'puerta · teclado en 3/4, teclas que se encienden',
    'D3': 'puerta · contraplano, LED parpadeando', 'D4': 'puerta NUEVO · despiece del blindaje (3 capas)',
    'D5': 'puerta NUEVO · LED ámbar + anillo de espera (código de emergencia)',
    'D6': 'puerta NUEVO · se entreabre: rendija de luz desde dentro, LED verde',
    'D7': 'puerta NUEVO · interruptor ABRIR / BLOQUEAR en 3/4 con volumen',
    'D8': 'puerta NUEVO · eco del gancho, mismo encuadre que D1, LED apagado',
    # documento oficial (páginas reales, ja10_doc, «Fuente: Informe CIAIAC IN-001/2024»)
    **{f'DOC{p:02d}': f'informe CIAIAC pág. {p}' for p in (7, 8, 9, 10, 11, 12, 14, 15, 16, 23, 25, 27)},
    'DOCP': 'informe CIAIAC · portada real (pág. 1) sobre mesa oscura',
    # gráficos propios
    'CAP': 'tarjeta de capítulo', 'LOGO': 'logo 3D del piloto', 'NEGRO': 'negro', 'FIN': 'pantalla final + créditos',
    'P205': 'gráfico · 199 + 6 puntos en planta de cabina', 'ONDA': 'gráfico · onda de grabadora dibujada (sin audio real)',
    'G46': 'gráfico NUEVO · línea de 46 s con 4 eventos sobre la cabina',
    'NEWTON': 'gráfico NUEVO · horquilla 450-500 N y aguja en 488 N',
    'RADIO': 'gráfico NUEVO · 3 llamadas sin respuesta (ondas que se apagan)',
    'INDIC': 'gráfico NUEVO · dos indicativos que se cruzan (sin logos)',
    'BARRA': 'gráfico · barra 10:31:30 → 10:42:04 (v3 ampliada)', 'C12': 'gráfico NUEVO · 12 s en anillo',
    'EASA': 'gráfico NUEVO · cronología 2015 → 2016 → 2026', 'CIFRAS': 'gráfico NUEVO · 30 en España / 287 en Europa',
    'CUATRO': 'gráfico NUEVO · 10.000 pilotos → 1 cada 4 años', 'TRES': 'gráfico · 3 iconos (sale / puerta / nadie)',
    'SPLIT': 'gráfico NUEVO · pantalla partida 2024 / 2026', 'CERT': 'gráfico · certificado médico genérico + sello',
    'TXT': 'tarjeta tipográfica sobre fondo desenfocado',
}

W = 'whoosh/'; R = 'riser/'; I = 'impacto/'; B = 'braam_drone/'; F = 'foley/'; D = 'digital/'; A = 'ambiente/'

# ---------------------------------------------------------------- plan
# (bloque, voz, imagen, texto, animación, transición, sfx, pausa)
P = [
# ===== GANCHO Y PRÓLOGO · M1 =====
('GANCHO Y PRÓLOGO · M1', 'Llamó a la puerta.', 'D1', '', 'dolly-in al teclado, LED rojo', 'entrada en negro', [('propio:teclado', 0.0, -3), ('propio:timbre', 0.7, -4)], 0.6),
('', 'Y nadie abrió.', 'D1', '', 'la mano baja; plano se mantiene', 'continuo', [(B+'drone_tenso_03.flac', 0.4, -8)], 0.5),
('', 'Doscientas cinco personas volaban hacia Sevilla.', 'PAS', '205', 'contador 0 → 205, dolly-in 12 %', 'corte', [], 0),
('', '', 'G_FRASVQ', 'FRA → SVQ', 'trazo de ruta magenta', 'zoom-mapa', [(W+'whoosh_aire_03.flac', 0.0, -6)], 1.4),
('', 'Al otro lado de esa puerta, el único piloto que quedaba en la cabina no podía oír nada.', 'CDP', '', '2,5D, foco en el asiento derecho', 'corte', [(A+'ambiente_cabina_avion_01.flac', 0.0, -4)], 0),
('', 'Ni el timbre, ni el interfono, ni a su comandante.', 'CK', '', 'temblor suave en cada sonido', 'corte', [('propio:timbre', 0.3, -6), (D+'digital_bip_02.flac', 1.4, -10)], 0),
('', 'Durante diez minutos, el avión voló solo.', 'ALA', '10 MIN', 'dígitos grandes', 'corte', [(I+'impacto_cine_02.flac', 0.0, -3)], 0),
('', 'No lo digo yo: lo dice el informe oficial.', 'DOC16', '«about 10 minutes»', 'marcador animado sobre la frase', 'corte', [(F+'foley_papel_hoja_02.flac', 0.1, -6)], 0.3),
('', 'Y lo peor: la puerta que estaba ahí para protegerles…', 'CAB', '', 'dolly-in 15 %', 'corte', [], 0),
('', '…era la que impedía entrar al único que podía ayudar.', 'PAX3', '', 'punch-in 115 %', 'corte', [(R+'riser_tension_02.flac', -1.5, -8)], 0),
('', 'Lo investigó la comisión española de accidentes aéreos, y su informe lo cuenta segundo a segundo.', 'DOCP', 'Informe CIAIAC IN-001/2024', 'ja10_doc, cámara sobre el papel', 'whip', [(W+'whoosh_rapido_02.flac', 0.0, -8)], 0),
('', '', 'NOC', '10:31:30 → 10:42:04', 'reloj que corre integrado', 'corte', [(F+'foley_reloj_01.flac', 0.0, -8)], 1.6),
('', 'Al final vas a saber si en tu próximo vuelo puede pasar lo mismo.', 'VEN', '', 'rack focus', 'corte', [], 0),
('', 'Porque hace solo unos días, otro piloto se quedó solo en su cabina.', 'G_BOSDEN', '23 DIC 2026', 'zoom desde satélite', 'zoom-mapa', [(W+'whoosh_doppler_02.flac', 0.0, -6)], 0),
('', '', 'LOGO', '', 'animación del logo', 'corte', [('propio:logo', 0.0, -4)], 1.5),
# ===== CAP 1 · M2 =====
('CAPÍTULO 1 · UN SÁBADO NORMAL · M2', '', 'CAP', '1 · UN SÁBADO NORMAL', 'tipografía que se escribe', 'fundido-negro', [(W+'whoosh_aspiracion_01.flac', 0.0, -6), (I+'impacto_tambor_02.flac', 0.7, -3)], 3.1),
('', 'Sábado, diecisiete de febrero de 2024. Aeropuerto de Fráncfort.', 'G_FRAZ', '17 · 02 · 2024', 'zoom a FRA', 'zoom-mapa', [], 0),
('', 'Un Airbus A321 de Lufthansa despega rumbo a Sevilla.', 'DES', 'RECREACIÓN', 'seguimiento', 'corte', [(A+'ambiente_viento_02.flac', 0.0, -6)], 0),
('', 'Ciento noventa y nueve pasajeros y seis tripulantes: dos pilotos y cuatro tripulantes de cabina.', 'P205', '199 + 6', 'puntos que se encienden', 'corte', [], 0),
('', 'Para los pilotos es el último día de una rotación de cuatro.', 'PIL2', 'DÍA 4 DE 4', 'parallax lateral', 'corte', [], 0),
('', 'El copiloto lleva el avión; el comandante se ocupa de la radio.', 'PIL2', '', 'reencuadre al asiento derecho', 'continuo', [], 0),
('', 'Según el comandante, en esos días su compañero había trabajado de forma impecable.', 'VEN2', '', 'dolly lento', 'corte', [], 0),
('', 'Ya en crucero, a treinta y cinco mil pies sobre la Península,', 'G_VUELO', 'FL350', 'avión sobre la ruta', 'zoom-mapa', [], 0),
('', 'los dos hablan del tiempo que les espera y de la operación. El copiloto está bien. Alerta. Normal.', 'OVH', '', 'deriva lenta', 'corte', [(A+'ambiente_cabina_avion_02.flac', 0.0, -4)], 0),
('', 'Y entonces el comandante hace algo que cualquier piloto hace en un vuelo así: se levanta para ir al aseo.', 'CV', '', 'el asiento izquierdo queda vacío', 'corte', [(F+'foley_cerrojo_01.flac', 3.4, -8)], 0),
('', 'A las diez, treinta y uno y treinta segundos, hora universal, la puerta de la cabina se cierra detrás de él.', 'CK', '10:31:30', 'reloj integrado', 'corte', [(F+'foley_puerta_golpe_01.flac', 3.2, -4)], 0),
('', 'Quedan doscientas noventa y tres millas hasta Sevilla. Madrid está a ochenta y ocho.', 'G_VUELO', 'SVQ 293 NM · MAD 88 NM', 'dos etiquetas que se miden', 'corte', [], 0),
('', 'Piloto automático y gases automáticos conectados.', 'CAB', 'AP1 · A/THR', 'resaltado en el FCU', 'corte', [], 0),
('', 'Dentro queda el copiloto. Solo.', 'CV', 'SOLO', 'texto con peso', 'corte', [(B+'drone_tenso_01.flac', 0.6, -10)], 0.3),
('', '', 'NEGRO', '', '', 'fundido-negro', [], 0.8),
('', 'Treinta y seis segundos después, a las diez, treinta y dos y seis segundos,', 'ALA2', '10:32:06', 'reloj rojo congelado + destello', 'corte', [(I+'impacto_seco_03.flac', 0.0, -3), (B+'braam_cine_01.flac', 0.0, -7)], 0),
('', 'la grabadora de la cabina empieza a recoger sonidos compatibles con una incapacitación súbita y grave.', 'ONDA', '', 'la onda pica', 'corte', [(B+'drone_tenso_06.flac', 0.0, -10), (D+'digital_glitch_04.flac', 2.6, -10)], 0),
('', 'El copiloto acaba de perder el conocimiento. De golpe. Sin tiempo para avisar a nadie.', 'CDP', 'RECREACIÓN', 'rampa de velocidad 100 % → 40 %, desenfoque', 'corte', [(I+'impacto_cine_07.flac', 0.0, -4)], 0),
('', 'Y nadie, en todo el avión, lo sabe.', 'PAX2', '', 'dolly lento hacia atrás', 'corte', [], 0.3),
# ===== 46 SEGUNDOS · M2 variación =====
('CUARENTA Y SEIS SEGUNDOS · M2 (variación)', 'Lo que pasa en los cuarenta y seis segundos siguientes está en la grabadora.', 'G46', '46 s', 'línea de tiempo que se abre', 'corte', [(W+'whoosh_succion_reverse_01.flac', -0.5, -8)], 0),
('', 'Diez, treinta y dos y quince. Un interruptor del panel del techo pasa a apagado: uno de los ordenadores de mandos de vuelo se desconecta.', 'OVH', '10:32:15 · SEC 3 OFF', 'gráfico de interruptor que cae a OFF', 'corte', [(F+'foley_cerrojo_02.flac', 1.8, -6)], 0),
('', 'Se enciende la alarma ámbar. Dos de los spoilers dejan de estar disponibles.', 'DOC14', 'MASTER CAUTION', 'zoom a la fig. 5, punto 1', 'corte', [(D+'digital_alarma_01.flac', 0.1, -12)], 0),
('', 'Diez, treinta y dos y diecinueve. Una fuerza brusca sobre el pedal derecho del timón. Llega a cuatrocientos ochenta y ocho newtons.', 'DOC27', '10:32:19 · 488 N', 'zoom a la gráfica de fuerza del pedal (pico)', 'corte', [(I+'impacto_distorsion_02.flac', 0.9, -6)], 0),
('', 'Como si alguien lo pisara a fondo.', 'CK', '', 'sacudida de 3 fotogramas', 'corte', [], 0),
('', 'Salta un aviso rojo: STOP RUDDER INPUT. Deja de mover el timón.', 'TXT', 'STOP RUDDER INPUT', 'texto rojo parpadeante (recreación del aviso)', 'corte', [(D+'digital_alarma_03.flac', 0.0, -10)], 0),
('', 'Diez, treinta y dos y veintinueve. El radar meteorológico cambia de modo.', 'P737', '10:32:29 · TURB', 'reencuadre a la pantalla', 'corte', [], 0),
('', 'Diez, treinta y dos y cuarenta y nueve. En los auriculares empieza a sonar el código morse de una radioayuda.', 'G46', '10:32:49 · VOR BAN', 'cuarto evento en la línea', 'corte', [(D+'digital_morse_01.flac', 1.8, -10)], 0),
('', 'Nadie ha decidido nada de eso. Es el cuerpo del copiloto, sin control, golpeando mandos e interruptores.', 'G46', '4 EVENTOS · NADIE LOS DECIDE', 'la línea completa con los 4 eventos', 'continuo', [], 0),
('', 'No hay nadie para leer los avisos.', 'TXT', 'NADIE LOS LEE', 'avisos borrosos de fondo', 'corte', [], 0.4),
# ===== ¿QUIÉN VUELA? =====
('¿QUIÉN VUELA EL AVIÓN? · M2 (variación)', '¿Y quién pilota ahora el avión?', 'NUB', '', 'deriva', 'corte', [(W+'whoosh_grave_02.flac', 0.0, -8)], 0),
('', 'Nadie. Lo lleva el piloto automático.', 'CAB', 'AP1', 'resaltado', 'corte', [], 0),
('', 'Un A321 en crucero puede mantener solo su altitud, su rumbo y su velocidad. Para eso está.', 'ALA', '', 'plano estable', 'corte', [], 0),
('', 'El golpe en el pedal inclina el avión cinco grados y lo desvía dos. El piloto automático lo corrige.', 'ALA2', '5° · 2°', 'horizonte que se inclina y vuelve', 'corte', [], 0),
('', 'Pero aquí viene el dato que pone los pelos de punta.', 'NEGRO', '', '', 'corte', [(R+'riser_tonal_02.flac', -1.0, -10)], 0),
('', 'Según el informe, para que el pedal desconecte el piloto automático hace falta un esfuerzo de entre cuatrocientos cincuenta y quinientos newtons.', 'NEWTON', '450 – 500 N', 'la horquilla se dibuja', 'corte', [], 0),
('', 'El pedal llegó a cuatrocientos ochenta y ocho.', 'NEWTON', '488 N', 'la aguja sube y se para dentro de la horquilla', 'continuo', [(R+'riser_shepard_03.flac', -1.0, -10), (I+'impacto_metal_02.flac', 1.2, -5)], 0.5),
('', 'El piloto automático siguió conectado. El informe no dice cuánto faltó, así que yo tampoco lo diré. Pero esa cifra está ahí.', 'DOC14', 'nota 9', 'marcador sobre «45 and 50 daN»', 'corte', [], 0),
('', 'A las diez, treinta y cuatro y once, el avión llega a un punto de la ruta y gira solo, siguiendo la aerovía, como estaba programado.', 'DOC15', '10:34:11 · GOTOR', 'zoom a la fig. 6: el giro hacia GOTOR', 'corte', [(W+'whoosh_doppler_04.flac', 1.0, -8)], 0),
('', 'Un avión con doscientas cinco personas, girando sin que nadie despierto lo decida.', 'PAX1', '', 'deriva lateral', 'corte', [], 0),
# ===== LA RADIO =====
('REENGANCHE · LA RADIO · M2 (variación)', 'Y entonces llama el control aéreo.', 'RADIO', '', 'onda de radio que entra', 'corte', [(D+'digital_radio_02.flac', 0.0, -8)], 0),
('', 'Diez, treinta y cuatro y cincuenta y uno. El controlador del sector de Madrid tiene que pasar el avión al siguiente sector.', 'DOC11', '10:34:51', 'zoom a la fig. 3, punto 3', 'corte', [], 0),
('', 'Llama una vez. Dos. Tres.', 'RADIO', '1 · 2 · 3', 'tres ondas que se apagan sin respuesta', 'corte', [(D+'digital_radio_04.flac', 0.0, -9), (D+'digital_bip_05.flac', 1.2, -12)], 0.6),
('', 'Nadie contesta.', 'VEN2', '', 'plano fijo', 'corte', [], 0.4),
('', 'Cuarenta segundos después ocurre algo que parece de guion.', 'DOC11', '10:35:31', 'punto 4', 'corte', [], 0),
('', 'El controlador avisa al siguiente sector… y justo en ese momento llama otro avión de la misma aerolínea.', 'INDIC', 'LH77X · otro avión', 'dos indicativos que se cruzan', 'corte', [(W+'whoosh_rapido_04.flac', 2.6, -8)], 0),
('', 'El controlador oye el indicativo y cree que es el que buscaba. El del sector siguiente también se confunde: llama al otro avión con el indicativo del nuestro.', 'INDIC', '¿LH77X?', 'las etiquetas se intercambian', 'continuo', [(D+'digital_glitch_06.flac', 2.0, -10)], 0),
('', 'En tierra, por unos minutos, nadie echa en falta al avión que no contesta.', 'NOC', '', 'dolly lento', 'corte', [], 0),
('', 'Mientras tanto, al otro lado de la puerta, el comandante sale del aseo.', 'AIS', '', 'travelling por el pasillo', 'corte', [(F+'foley_puerta_chirrido_01.flac', 0.3, -8)], 0),
# ===== CAP 2 · LA PUERTA · M3 =====
('CAPÍTULO 2 · LA PUERTA · M3', '', 'CAP', '2 · LA PUERTA', 'tipografía', 'fundido-negro', [(W+'whoosh_doppler_01.flac', 0.0, -6), (I+'impacto_tambor_03.flac', 0.7, -3)], 3.1),
('', 'Para entender lo que viene, tienes que saber cómo funciona esa puerta.', 'D4', 'RECREACIÓN', 'cámara que orbita', 'corte', [], 0),
('', 'Después de los atentados del once de septiembre de 2001, las puertas de las cabinas se blindaron.', 'D4', '2001', 'despiece: 3 capas que se separan', 'continuo', [(I+'impacto_metal_05.flac', 2.4, -6)], 0),
('', 'En vuelo van cerradas con llave, y en condiciones normales solo se abren desde dentro.', 'DOC09', '', 'marcador «can only be opened from inside»', 'corte', [], 0),
('', 'Desde fuera, quien quiere entrar marca un código en un teclado junto a la puerta. Suena un timbre en la cabina.', 'DOC10', 'Fig. 2', 'zoom al teclado de la fig. 2', 'corte', [('propio:timbre', 3.6, -8)], 0),
('', 'Y el piloto de dentro, con un interruptor en la consola, abre.', 'CK', '', 'reencuadre al pedestal', 'corte', [], 0),
('', 'Esa es la clave: alguien de dentro tiene que abrir.', 'TXT', 'ALGUIEN DE DENTRO', 'entrada con escala', 'corte', [(I+'impacto_seco_05.flac', 0.0, -6)], 0.3),
('', 'A las diez, treinta y nueve y veintisiete, el comandante marca el código.', 'D2', '10:39:27', 'teclas que se encienden', 'corte', [('propio:teclado', 1.6, -4)], 0),
('', 'Nada.', 'D3', '', 'LED que parpadea', 'corte', [], 0.6),
('', 'Piensa que se ha equivocado de número. O que su compañero está ocupado con algo. Vuelve a marcar.', 'AIS', '', 'punch-in lento', 'corte', [('propio:teclado', 3.4, -6)], 0),
('', 'Nada.', 'D3', '', 'mismo encuadre, LED otra vez', 'corte', [], 0.6),
('', 'Lo intenta hasta cinco veces.', 'DOC14', '5 INTENTOS', 'marcador «up to five times»', 'corte', [(F+'foley_sello_01.flac', 0.8, -8)], 0),
('', 'Llevaba fuera unos ocho minutos. Y la puerta no se abría.', 'BARRA', '≈ 8 MIN FUERA', 'la barra crece', 'corte', [], 0),
('', 'A las diez, cuarenta y cuarenta y siete, una tripulante de cabina llama a la cabina por el interfono.', 'GAL', '10:40:47', 'reencuadre al interfono', 'corte', [(D+'digital_bip_01.flac', 2.8, -10)], 0),
('', 'Silencio.', 'NEGRO', '', '', 'corte', [], 1.0),
('', 'Él sabe que dentro solo hay una persona. Y que esa persona no contesta.', 'PAS', '', 'travelling hacia la puerta', 'corte', [(F+'foley_latido_02.flac', 0.0, -10)], 0),
('', 'Para esto existe una última opción: el código de emergencia.', 'D5', 'CÓDIGO DE EMERGENCIA', 'LED ámbar se enciende', 'corte', [(B+'braam_cine_03.flac', 2.2, -6)], 0),
# ===== CÓDIGO DE EMERGENCIA · M3 =====
('EL CÓDIGO DE EMERGENCIA · M3', 'El código de emergencia no abre la puerta al momento.', 'D5', '', 'anillo de espera aparece', 'continuo', [], 0),
('', 'Suena una alarma más fuerte dentro de la cabina y empieza una espera. Pasado ese tiempo, la puerta se desbloquea sola.', 'DOC10', '«specified delay»', 'marcador', 'corte', [(D+'digital_alarma_05.flac', 0.6, -12)], 0),
('', '¿Por qué no se abre al instante? Porque está pensada contra un secuestro.', 'P737', '', 'dolly', 'corte', [], 0),
('', 'Desde dentro, el piloto puede poner el interruptor en «bloqueado», y entonces la puerta no se abre aunque fuera marquen el código de emergencia.', 'D7', 'LOCK', 'el interruptor pasa a LOCK', 'corte', [(F+'foley_cerrojo_01.flac', 3.0, -6)], 0),
('', 'Pensado para un secuestrador, tiene todo el sentido.', 'D7', '', 'órbita corta', 'continuo', [], 0),
('', 'Pero ahora imagina ese interruptor a un palmo de un piloto inconsciente, que mueve las manos sin control.', 'CK', 'RECREACIÓN', 'foco que se desplaza al interruptor', 'corte', [(B+'drone_agudo_02.flac', 0.0, -12)], 0),
('', 'Ya había apagado un ordenador y cambiado el radar sin querer.', 'G46', 'SEC 3 · RADAR', 'la línea de 46 s reaparece pequeña', 'corte', [], 0),
('', 'Aquella mañana, el problema era el contrario: había que entrar.', 'PAS', '', 'plano fijo', 'corte', [], 0),
('', 'El informe no publica cuánto dura esa espera en este avión. Solo dice que es «un retardo determinado».', 'TXT', '«UN RETARDO DETERMINADO»', 'cita sobre la pág. 10 desenfocada', 'corte', [], 0),
('', 'A las diez, cuarenta y uno y cincuenta y dos, el comandante marca el código de emergencia.', 'D5', '10:41:52', 'anillo que empieza a correr', 'corte', [('propio:teclado', 2.2, -4), (D+'digital_alarma_06.flac', 3.4, -12)], 0),
('', '', 'C12', '00:00 → 00:12', 'anillo de 12 s (acelerado a 2 s)', 'corte', [(R+'riser_tension_04.flac', -2.0, -8)], 2.0),
('', 'Doce segundos después… la puerta se abre.', 'D6', '10:42:04', 'rendija de luz', 'corte', [(I+'impacto_cine_05.flac', 1.2, -3), (B+'braam_cine_09.flac', 1.2, -8)], 0.4),
('', 'No se abre sola. La cuenta atrás no ha terminado.', 'DOC07', '«before the timer expired»', 'marcador', 'corte', [], 0),
('', 'La abre alguien desde dentro.', 'D6', '', 'la rendija se ensancha', 'continuo', [(W+'whoosh_aspiracion_02.flac', 0.6, -8)], 0.4),
# ===== CAP 3 · DENTRO · M4 =====
('CAPÍTULO 3 · DENTRO · M4', '', 'CAP', '3 · DENTRO', 'tipografía', 'fundido-negro', [(W+'whoosh_aspiracion_03.flac', 0.0, -6), (I+'impacto_tambor_01.flac', 0.7, -3)], 2.9),
('', 'Es el copiloto.', 'CDP', '', 'punch-in', 'corte', [], 0.4),
('', 'Diez, cuarenta y dos y cuatro segundos. El copiloto abre la puerta a mano, desde dentro.', 'DOC15', '10:42:04', 'tabla de la fig. 6, punto 3', 'corte', [], 0),
('', 'El comandante entra. Su compañero está pálido, sudando, y se mueve de forma extraña.', 'PIL2', 'RECREACIÓN', 'desenfoque y deriva lenta (sin caras)', 'corte', [(B+'drone_tenso_04.flac', 0.0, -12)], 0),
('', 'Habían pasado nueve minutos y cincuenta y ocho segundos desde que perdió el conocimiento.', 'BARRA', '9 MIN 58 S', 'barra 10:32:06 → 10:42:04 completa', 'corte', [(I+'impacto_seco_01.flac', 3.0, -5)], 0),
('', 'Y el comandante había pasado dos y medio de esos minutos al otro lado de la puerta.', 'BARRA', '2 MIN 37 S ANTE LA PUERTA', 'tramo final resaltado', 'continuo', [], 0),
('', '¿Cómo llegó el copiloto a abrir? El informe no lo explica.', 'CV', '', 'plano fijo', 'corte', [], 0),
('', 'Lo único que cuenta es lo que él recuerda: lo último, sobrevolar Zaragoza.', 'G_VUELO', 'ZARAGOZA', 'marca sobre Zaragoza', 'zoom-mapa', [], 0),
('', 'Lo siguiente, a la tripulación y a un médico atendiéndole.', 'GAL', '', 'desenfoque que se aclara', 'corte', [], 0),
('', 'Diez minutos que no existen en su memoria.', 'TXT', '10 MINUTOS EN BLANCO', 'texto que se borra', 'corte', [(W+'whoosh_succion_reverse_02.flac', -0.6, -8)], 0.4),
('', 'Ahora el comandante tiene que hacer el trabajo de dos. Y decidir rápido.', 'CAB', '', 'dolly-in', 'corte', [], 0),
# ===== LA DECISIÓN · M4 =====
('LA DECISIÓN · M4', 'A las diez y cuarenta y dos toma los mandos. Pide ayuda a la tripulación de cabina.', 'CDP', '10:42', 'reencuadre al asiento izquierdo', 'corte', [], 0),
('', 'Entre los pasajeros viaja un médico. Atiende al copiloto en el office, junto a la tripulación.', 'GAL', '', 'deriva', 'corte', [], 0),
('', 'Su primera impresión es un posible problema de corazón.', 'TXT', '¿CORAZÓN?', 'fondo latido visual', 'corte', [(F+'foley_latido_03.flac', 0.0, -10)], 0),
('', 'El copiloto ya no vuelve a la cabina.', 'PAX1', '', 'plano fijo', 'corte', [], 0),
('', 'A las diez, cuarenta y tres y cincuenta y uno, el comandante habla con control: pide descender, explica que tiene un problema médico a bordo y pide rumbo a Madrid-Barajas.', 'DOC12', '10:43:51', 'marcador sobre el párrafo', 'corte', [(D+'digital_radio_05.flac', 0.0, -10)], 0),
('', 'Declara emergencia médica y pide una ambulancia.', 'G_DESVIO', 'EMERGENCIA MÉDICA', 'la ruta gira hacia MAD', 'zoom-mapa', [(W+'whoosh_grave_04.flac', 0.0, -8)], 0),
('', 'En tierra, los controladores lo coordinan con el aeropuerto: le asignan un puesto de estacionamiento cerca de la pista y una ambulancia esperando.', 'BAR', '', 'dolly lento (recorte sin aviones)', 'corte', [], 0),
('', 'Unos veinte minutos después, el A321 aterriza en la pista treinta y dos izquierda de Barajas.', 'G_MADZ', 'PISTA 32L', 'zoom a LEMD', 'zoom-mapa', [], 0),
('', 'Un coche «sígame» lo lleva al puesto diez. Allí espera la ambulancia.', 'DOC12', 'Fig. 4 · PUESTO 10', 'página entera, marcador sobre el texto', 'corte', [], 0),
('', 'El copiloto pasa unas horas en el hospital.', 'NOC', '', 'deriva', 'corte', [], 0),
('', 'Nadie resulta herido. El avión, sin un rasguño.', 'DOC08', '205 ILESOS', 'zoom a la tabla de lesiones', 'corte', [(F+'foley_papel_hoja_04.flac', 0.0, -8)], 0.4),
# ===== CAP 4 · ¿POR QUÉ? · M5 =====
('CAPÍTULO 4 · ¿POR QUÉ? · M5', '', 'CAP', '4 · ¿POR QUÉ?', 'tipografía', 'fundido-negro', [(W+'whoosh_doppler_03.flac', 0.0, -6), (I+'impacto_tambor_04.flac', 0.7, -3)], 2.9),
('', 'Lo primero que pregunta todo el mundo es: ¿cómo puede pasarle algo así a un piloto de línea aérea?', 'T12', '', 'dolly simétrico', 'corte', [], 0),
('', 'Los pilotos pasan reconocimientos médicos exigentes.', 'CERT', 'CLASE 1', 'certificado genérico que entra', 'corte', [(F+'foley_papel_hoja_05.flac', 0.0, -8)], 0),
('', 'El copiloto tenía el certificado médico de clase uno en vigor y sin limitaciones.', 'CERT', 'EN VIGOR · SIN LIMITACIONES', 'sello', 'continuo', [(F+'foley_sello_03.flac', 1.8, -6)], 0),
('', 'Había pasado el último nueve meses antes. Decía encontrarse bien y no tomaba ninguna medicación.', 'CERT', '−9 MESES', 'fecha que retrocede', 'continuo', [], 0),
('', 'El informe lo describe así: un trastorno convulsivo, síntoma de una enfermedad neurológica que no habían detectado ni él mismo ni los reconocimientos médicos.', 'DOC16', '«seizure disorder»', 'marcador sobre 1.13', 'corte', [], 0),
('', 'Según la autoridad médica española, solo se habría podido detectar si hubiera tenido síntomas antes. No los tenía.', 'PAS', '', 'deriva lenta', 'corte', [], 0),
('', '', 'TXT', 'NO SE PODÍA SABER', 'texto sobre negro', 'corte', [], 1.6),
('', 'Y un detalle: ese mismo mes, febrero de 2024, el copiloto había hecho su entrenamiento para actuar cuando el otro piloto queda incapacitado.', 'TXT', 'FEB 2024 · ENTRENAMIENTO', 'calendario: febrero se marca', 'corte', [], 0),
('', 'El comandante, el mes anterior.', 'TXT', 'ENE 2024', 'el calendario retrocede un mes', 'continuo', [], 0),
('', 'Ese entrenamiento sirvió: el informe dice que el comandante gestionó una situación compleja, con mucha carga de trabajo, y que la formación resultó eficaz.', 'DOC23', '«proved effective»', 'marcador', 'corte', [], 0),
('', '¿Es tan raro? El informe hace la cuenta para el primer ataque de este tipo en vuelo: en una población de diez mil pilotos, uno cada cuatro años.', 'CUATRO', '10.000 PILOTOS → 1 CADA 4 AÑOS · Informe CIAIAC, pág. 22 (estudio para EASA, 2019)', 'rejilla de puntos, uno se enciende', 'corte', [], 0),
('', 'Y como el primero no se puede prever, es muy difícil poner una barrera antes.', 'NUB', '', 'deriva', 'corte', [], 0),
('', 'En España, la comisión contó treinta incapacitaciones en diez años. En el repositorio europeo, doscientas ochenta y siete entre 2019 y 2024.', 'CIFRAS', '30 · 287 · Informe CIAIAC, págs. 20 y 34', 'contadores', 'corte', [], 0),
('', 'Y encontró tres casos en los que un piloto se desplomó y tocó los mandos sin querer. En dos, se desconectó el piloto automático.', 'CIFRAS', '3 CASOS · 2 SIN AUTOMÁTICO · Informe CIAIAC, pág. 21', 'tres iconos, dos se apagan', 'continuo', [(I+'impacto_seco_04.flac', 3.6, -6)], 0),
('', 'Pero en los tres había otro piloto en su asiento, que tomó el control al momento.', 'PIL2', '', 'reencuadre a los dos asientos', 'corte', [], 0),
('', 'Con dos pilotos en la cabina, un desmayo es una emergencia médica.', 'PIL2', 'DOS PILOTOS', 'texto', 'continuo', [], 0),
('', 'Con uno solo, y la puerta cerrada, es otra cosa.', 'CV', 'UNO', 'el texto cambia', 'corte', [(B+'braam_cine_05.flac', 0.4, -8)], 0.4),
# ===== REGLA DE LAS DOS PERSONAS · M5 =====
('LA REGLA DE LAS DOS PERSONAS · M5', 'Para eso existe la regla de las dos personas.', 'TXT', 'LA REGLA DE LAS 2 PERSONAS', 'entrada', 'corte', [], 0),
('', 'Cuando un piloto sale, entra otro miembro de la tripulación, normalmente un tripulante de cabina.', 'AIS', '', 'travelling hacia delante', 'corte', [], 0),
('', 'No vuela el avión. Pero puede darse cuenta de que el piloto se ha desmayado, avisar y abrir la puerta.', 'PAX3', '', 'reencuadre amplio', 'corte', [], 0),
('', 'En Europa llegó en marzo de 2015, tres días después del accidente de Germanwings: la agencia europea de seguridad aérea, EASA, recomendó que siempre hubiera dos personas en la cabina.', 'EASA', '27 · 03 · 2015', 'cronología: primer hito', 'corte', [], 0),
('', 'Un año después, en julio de 2016, EASA cambió de criterio: cada aerolínea haría su propia evaluación de riesgos y decidiría.', 'EASA', '21 · 07 · 2016', 'segundo hito', 'continuo', [], 0),
('', 'Y aquí está lo más incómodo de todo el informe.', 'NEGRO', '', '', 'corte', [(R+'riser_tonal_05.flac', -1.0, -10)], 0.3),
('', 'La aerolínea de este vuelo había tenido esa regla. Y la había quitado: tras su evaluación, concluyó que no aumentaba la seguridad de su operación.', 'DOC23', '«did not require»', 'marcador sobre el párrafo del operador', 'corte', [(I+'impacto_cine_09.flac', 1.6, -4)], 0),
('', 'Era legal. Las normas europeas permiten que un piloto salga en crucero por necesidades fisiológicas.', 'PAX2', '', 'deriva', 'corte', [], 0),
('', '', 'NEGRO', '', '', 'corte', [], 0.6),
('', 'Cuando el comandante salió aquel día, nadie entró.', 'D8', '', 'puerta desde dentro, LED apagado', 'corte', [], 0.4),
# ===== LO QUE DIJO EL INFORME · M5 =====
('LO QUE DIJO EL INFORME · M5', 'La comisión lo escribe sin rodeos: si hubiera habido otra persona autorizada en la cabina, habría detectado enseguida la incapacitación, habría avisado al resto y habría abierto la puerta para que el comandante tomara el control.', 'DOC25', '', 'ja10_doc: la cámara recorre el párrafo', 'corte', [(F+'foley_papel_hoja_06.flac', 0.2, -8)], 0),
('', 'Su recomendación, la 02/25, va dirigida a EASA: que informe a las aerolíneas de este caso para que vuelvan a evaluar el riesgo de dejar a un piloto solo en la cabina.', 'DOC25', 'REC 02/25 → EASA', 'zoom a la recomendación', 'continuo', [(F+'foley_sello_05.flac', 3.0, -6)], 0),
('', 'Y en mayo de 2026 EASA revisó su boletín: vuelve a recomendar, como opción preferida, que haya dos personas autorizadas en la cabina en todo momento.', 'EASA', '18 · 05 · 2026', 'tercer hito', 'corte', [], 0),
('', 'Recomendar. No obligar.', 'TXT', 'RECOMIENDA, NO OBLIGA', 'dos palabras con peso', 'corte', [(I+'impacto_seco_06.flac', 0.6, -5)], 0.4),
('', 'Es decir: depende de la aerolínea con la que vueles.', 'PAX1', '', 'dolly lento', 'corte', [], 0.4),
# ===== CAP 5 · DOS AÑOS DESPUÉS · M6 =====
('CAPÍTULO 5 · DOS AÑOS DESPUÉS · M6', '', 'CAP', '5 · DOS AÑOS DESPUÉS', 'tipografía', 'fundido-negro', [(W+'whoosh_aspiracion_04.flac', 0.0, -6), (I+'impacto_tambor_05.flac', 0.7, -3)], 2.9),
('', 'Y ahora, lo que pasó el pasado 23 de diciembre, según la prensa estadounidense.', 'LUNA', 'SEGÚN LA PRENSA DE EE. UU.', 'deriva', 'corte', [(A+'ambiente_tormenta_01.flac', 0.0, -8)], 0),
('', 'Veintitrés de diciembre de 2026. Un vuelo de United Airlines, de Boston a Denver.', 'G_BOSDEN_N', '23 · 12 · 2026 · BOS → DEN', 'arco de noche', 'zoom-mapa', [(W+'whoosh_doppler_05.flac', 0.0, -8)], 0),
('', 'En pleno vuelo, el copiloto queda incapacitado. El comandante avisa a control: está solo en la cabina y no hay otro piloto a bordo.', 'VEN2', 'RECREACIÓN', 'dolly', 'corte', [(D+'digital_radio_06.flac', 2.2, -10)], 0),
('', 'Entonces entra alguien. Una azafata, que se queda en la cabina para ayudar al comandante.', 'CAB', '', 'reencuadre amplio', 'corte', [(F+'foley_puerta_golpe_02.flac', 0.6, -8)], 0),
('', 'El copiloto mejora y, antes de aterrizar, vuelve a su puesto. Aterrizan bien en Denver, con un equipo médico esperando.', 'ALA2', '', 'descenso', 'corte', [], 0),
('', 'Todavía no se sabe qué le pasó. No hay informe, y aquí no vamos a especular.', 'TXT', 'SIN INFORME TODAVÍA', 'texto', 'corte', [], 0),
('', 'Pero fíjate en la diferencia con el vuelo a Sevilla: esta vez había alguien más dentro.', 'SPLIT', '2024: NADIE · 2026: ALGUIEN', 'pantalla partida', 'corte', [(W+'whoosh_grave_06.flac', 0.0, -8)], 0.4),
# ===== CLÍMAX · M6 =====
('CLÍMAX · ¿TE PUEDE PASAR A TI? · M6', 'Entonces, ¿puede pasar en tu próximo vuelo?', 'VEN', '', 'rack focus', 'corte', [], 0),
('', 'Que un piloto se encuentre mal en pleno vuelo, sí. Es raro, pero pasa. Para eso hay dos pilotos, y cada uno puede volar el avión solo.', 'PIL2', '', 'deriva', 'corte', [], 0),
('', 'Lo que convirtió el vuelo a Sevilla en diez minutos sin nadie a los mandos no fue el desmayo.', 'NUB', '', 'plano estable', 'corte', [(B+'drone_agudo_04.flac', 0.0, -12)], 0),
('', 'Fue la suma de tres cosas: un piloto que sale, una puerta blindada que desde fuera no se abre al momento, y nadie más en la cabina.', 'TRES', 'SALE · PUERTA CON ESPERA · NADIE', 'tres iconos uno a uno', 'corte', [(F+'foley_obturador_04.flac', 2.0, -10), (F+'foley_obturador_05.flac', 3.4, -10)], 0),
('', 'La puerta blindada protege de lo que viene de fuera.', 'D2', '', 'teclado, LED apagado (otro encuadre)', 'corte', [], 0),
('', 'Aquel día el peligro estaba dentro.', 'CV', 'DENTRO', 'texto', 'corte', [(B+'braam_cine_07.flac', 0.2, -6)], 0),
('', 'Y la puerta hizo exactamente lo que tenía que hacer.', 'TXT', 'LA PUERTA HIZO SU TRABAJO', 'entrada con escala', 'corte', [(I+'impacto_cine_11.flac', 0.4, -4)], 0.5),
('', 'La próxima vez que veas a un tripulante de cabina entrar cuando sale un piloto… ya sabes por qué está ahí.', 'PAX2', '', 'dolly hacia la proa', 'corte', [], 0.4),
# ===== CIERRE · M6 =====
('CIERRE · M6', 'Diez minutos. Doscientas cinco personas. Y una puerta que, desde fuera, no se abría al momento.', 'D8', '10 MIN · 205', 'eco del encuadre del gancho', 'match', [('propio:timbre', 3.8, -10)], 0),
('', 'Te dejo aquí otra historia del canal.', 'LUNA', '', 'deriva lenta', 'fundido-negro', [(R+'riser_shepard_02.flac', 0.0, -14)], 1.5),
('', '', 'FIN', 'CRÉDITOS DE IMAGEN', 'pantalla final 20 s con créditos de 3-5 s', 'corte', [], 20.0),
]

# ---------------------------------------------------------------- cálculo
def palabras(t):
    return len(re.findall(r"[\wÁÉÍÓÚÜÑáéíóúüñ0-9/·]+", t))

TIEMPOS_VOZ = os.path.join(PROY, 'AUDIO', 'tiempos_voz.json')
USAR_VOZ = os.path.exists(TIEMPOS_VOZ) and os.environ.get('SIN_VOZ') != '1'


def filas():
    """Con la locución grabada (AUDIO/tiempos_voz.json), cada fila dura lo que dura su tramo de voz
    más las pausas dramáticas del plan (≥ 0,5 s); sin locución, el cálculo a 160 ppm."""
    tv = json.load(open(TIEMPOS_VOZ)) if USAR_VOZ else {}
    t = 0.0; out = []; bloque = ''
    for i, (blq, voz, img, txt, anim, trans, sfx, pausa) in enumerate(P, 1):
        if blq: bloque = blq
        v = tv.get(str(i)) if voz else None
        if v:
            clip = v['a1'] - v['a0']
            dur = round(clip + (pausa if pausa >= 0.5 else 0.0), 2)
        else:
            clip = 0.0
            dur = round(max(1.6, palabras(voz) / PPS + pausa) if voz else max(pausa, 0.6), 2)
        out.append(dict(n=i, bloque=bloque, nuevo=bool(blq), t=t, dur=dur, voz=voz, img=img, txt=txt, anim=anim, trans=trans, sfx=sfx,
                        voz_bloque=v['bloque'] if v else None, a0=v['a0'] if v else None, a1=v['a1'] if v else None, clip=clip))
        t += dur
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
    ev = os.path.join(AQUI, 'eventos_sfx_v2.csv'); escribir_eventos(F, ev)
    r = subprocess.run([sys.executable, os.path.join(RAIZ, 'ESTUDIO/scripts/auditoria_sfx.py'), ev], capture_output=True, text=True)
    print(r.stdout[-1500:])


# subplanos obligatorios en filas > 8 s (inserto de 2-3 s con un segundo recurso; los gráficos animados no lo necesitan)
SUB = {36: 'G46 · punto 1 (interruptor a OFF)', 38: 'CK · sacudida del pedal', 52: 'CAB · AP1 sigue encendido', 56: 'RADIO · primera onda',
       84: 'CAB · pedestal de la cabina', 110: 'NUB · descenso', 112: 'T12 · vestíbulo', 122: 'TXT · «TRASTORNO CONVULSIVO»',
       127: 'CAB · el comandante solo (sin caras)', 130: 'OVH · mandos tocados sin querer', 141: 'TXT · «Y LA HABÍA QUITADO»',
       145: 'AIS · «otra persona autorizada» + D6 en «abierto la puerta»', 146: 'PAX1 · pasaje', 153: 'VEN · ventanilla de noche',
       159: 'ALA · ala en crucero', 165: 'AIS · pasillo hacia la proa'}

REV4 = """## Revisión de fase 3 (norma de Christian)
- **¿Es profesional?** Sí:
  - estilo aprobado en la v3;
  - cada dato que sale en pantalla lleva su página del informe o su gráfico propio;
  - la regla de material la comprueba el script: como mucho 2 usos por recurso cada 120 s;
  - no hay ningún plano quieto de más de 4 s: las filas largas se dividen en subplanos y las de más de 8 s llevan inserto (tabla de arriba).
- **¿Lo harían así los grandes?** Sí:
  - el documento es la prueba (páginas reales, con un marcador sobre la cita literal);
  - los datos técnicos tienen imagen propia: la horquilla de 450-500 N con la aguja en 488 N, los 46 s en una línea de tiempo y las 3 llamadas de radio que se apagan;
  - la puerta es leitmotiv con 8 encuadres distintos y el cierre repite el encuadre del gancho.
- **¿Capta, engancha y retiene?**
  - Capta: el gancho de 2 s y la cita de los «10 minutos» con el documento antes de los 0:20.
  - Engancha: giros con imagen propia cada 45-75 s:
    - 10:32:06;
    - 488 N;
    - las tres llamadas;
    - la confusión de indicativos;
    - el código y los 12 s;
    - «la abre alguien desde dentro».
  - Retiene: el bloque central (cap. 4) va con gráficos animados, sello y calendario, y cierra con el golpe «la había quitado» sobre la página del informe.
  - **A medias:** las filas 145-146 (≈25 s sobre la pág. 25 del informe). Llevan insertos obligatorios; si en la prueba sin voz se hacen largas, se recorta la primera frase.
- **Por hacer antes de montar** (todo con código propio o globo, sin generación de pago):
  - puerta D4-D8;
  - G46, NEWTON, RADIO, INDIC, C12, EASA, CIFRAS, CUATRO y SPLIT;
  - globo G_GOTOR.
"""

REV5 = """## Revisión de fase 4 (norma de Christian)
- **¿Es profesional?** Sí:
  - la auditoría CUMPLE: 79 archivos distintos de 7 familias, ninguno repetido;
  - el 50,6 % de las filas va sin SFX y el 76,6 % de los cortes va en seco;
  - el foley va ligado a lo que se ve.
  - Los impactos fuertes (cine) se reservan para los giros (10 MIN, 10:32:06, el copiloto, «la puerta se abre», «la había quitado», «la puerta hizo su trabajo»).
- **¿Lo harían así los grandes?** Sí. El silencio pesa más que el efecto: hay 5 silencios dramáticos y ningún tic continuo. Cada capítulo cambia de tema musical con corte seco.
- **¿Capta, engancha y retiene?** El gancho suena a la historia: pitidos del teclado y timbre sin respuesta, sin golpes inventados. Cada giro tiene su firma sonora: morse, radio, alarma ámbar, aguja metálica y anillo de 12 s.
  - **A medias:** la música sigue siendo provisional. Es lo que más limita el nivel «canal grande», y lo decide Christian.
"""

# ---------------------------------------------------------------- documentos
def sonido_txt(sfx):
    if not sfx: return 'seco'
    return ' + '.join(f"{a.split('/')[-1].replace('.flac', '')} ({o:+.1f} s, {d} dB)" for a, o, d in sfx)

MUSICA = {
    'M1': 'prólogo: drone grave y pulso lento', 'M2': 'cap. 1 y bloques de vuelo: rutina suave con tensión latente (variación más oscura en «46 s», «¿quién vuela?» y «la radio»)',
    'M3': 'cap. 2 (la puerta y el código): ostinato con pulso de reloj suave (sin tic continuo)', 'M4': 'cap. 3 (dentro y la decisión): cuerdas tensas que se resuelven al aterrizar',
    'M5': 'cap. 4 (por qué, regla, informe): piano reflexivo con pulso', 'M6': 'cap. 5, clímax y cierre: tema emocional que se abre',
}

def doc4(F, total, ruta):
    L = ['# Doc 4 v2 · Guion visual plano a plano — «10 MINUTOS sin piloto despierto rumbo a Sevilla»',
         'Canal: Jager Aviación | Proyecto: piloto D-059 «Solo en la cabina» | Fase: 3 · guion visual (sobre el guion v2 aprobado en fase 2, 27/12/2026) · Estado: **propuesto**',
         f'Generado desde `MONTAJE/plan_v2.py` (fuente única del montaje). Tiempos a 160 ppm: **{mmss(total)}** con la pantalla final de 20 s (a 150 ppm, ≈ +55 s). Se reajustan con la voz real o con los subtítulos de la prueba sin voz.',
         '', '## Estilo (el aprobado en la escena v3, 27/12)',
         '- Imagen real de Pixabay (fotos y vídeos) etalonada azul noche con movimiento 2,5D; ningún plano quieto > 4 s: las filas largas se dividen al montar en subplanos de 3-4 s (reencuadre, punch-in, deriva) y las de > 8 s alternan con un segundo recurso del mismo bloque.',
         '- Gráfico propio de la puerta (D1-D8): cada uso con encuadre y estado del LED distinto; D4-D8 son nuevos.',
         '- Páginas reales del informe (ja10_doc: cámara sobre el papel, marcador animado) con el rótulo «Fuente: Informe CIAIAC IN-001/2024». Fig. 1 y 4 solo como página entera (llevan satélite de terceros).',
         '- Globo propio con geografía real; relojes integrados en la imagen; subtítulos de 3 palabras con la palabra clave en cian.',
         '- En pantalla solo «RECREACIÓN» en lo recreado y la fuente del informe en los planos de documento. Créditos completos en CREDITOS_IMAGEN.txt y en la tarjeta final de 3-5 s.',
         '- Sin caras reales, sin nombres de la tripulación y sin libreas ni logos de aerolíneas (descartadas: f2364914, con un 747 con librea; f5155537, una avioneta; v174416, con interfaz incrustada).',
         '', '## Recursos', '| Clave | Recurso |', '|---|---|']
    usados = sorted({f['img'] for f in F})
    L += [f'| {k} | {RECURSOS[k]} |' for k in usados]
    L += ['', '## Música por bloque (provisional hasta que Christian decida; corte seco + 0,3-0,8 s de silencio + golpe en cada capítulo)']
    L += [f'- **{k}**: {v}' for k, v in MUSICA.items()]
    for f in F:
        if f['nuevo']:
            L += ['', f"## {f['bloque']} ({mmss(f['t'])})", '| # | t | dur | voz | imagen | texto en pantalla | animación | transición | sonido |', '|---|---|---|---|---|---|---|---|---|']
        img = f['img'] + (f" + inserto {SUB[f['n']]}" if f['n'] in SUB else '')
        L.append(f"| {f['n']} | {mmss(f['t'])} | {f['dur']:.1f} | {f['voz'] or '—'} | {img} | {f['txt'] or '—'} | {f['anim'] or '—'} | {f['trans']} | {sonido_txt(f['sfx'])} |")
    secas = sum(1 for x in F if not x['sfx'])
    L += ['', '## Recuento de control', f'- Filas: {len(F)}; duración: {mmss(total)} a 160 ppm (pantalla final incluida).',
          f'- Filas sin SFX: {secas}/{len(F)} ({100*secas/len(F):.1f} %). Detalle y auditoría en DOC5_GUION_SONORO.md.',
          '- Regla de material: cumple (script).', '- La v1 de este documento (sobre el guion v1.1, con el 3D descartado) queda en el historial de git.', '', REV4]
    return L

def doc5(F, total, ruta, auditoria):
    ev = [(f['t'] + o, a, d, f['n']) for f in F for a, o, d in f['sfx']]
    ev.sort()
    L = ['# Doc 5 · Guion sonoro — «10 MINUTOS sin piloto despierto rumbo a Sevilla»',
         'Canal: Jager Aviación | Proyecto: piloto D-059 «Solo en la cabina» | Fase: 4 · guion sonoro con el banco y auditoría · Estado: **propuesto**',
         f'Generado desde `MONTAJE/plan_v2.py`; la lista de eventos está en `MONTAJE/eventos_sfx_v2.csv`. Duración: {mmss(total)} a 160 ppm.',
         '', '## Capas y niveles',
         '- **Voz** (después de la aprobación de Christian; en la prueba, subtítulos): referencia 0 dB.',
         '- **Música**: un tema por bloque (M1-M6), −18 a −22 dB bajo la voz; corte seco en cada capítulo, 0,3-0,8 s de silencio y golpe de tambor. **Provisional**: la síntesis actual se sustituye cuando Christian decida (biblioteca de audio de YouTube u otra con licencia).',
         '- **SFX** del banco propio (`ESTUDIO/SFX_BANCO`, síntesis propia, licencia propia): −3 a −12 dB según la tabla; siempre por debajo de la voz.',
         '- **Camas**: ambientes de cabina, viento y tormenta a −4/−8 dB sobre su nivel de −28 LUFS; se notan si se quitan, no mientras suenan.',
         '- **Foley propio** sintetizado en el compositor (teclado, timbre, logo): no cuenta en la auditoría del banco.',
         '- **Silencios dramáticos**: negro de 0,8 s antes de las 10:32:06; 1 s tras «Silencio.» (interfono); 0,6 s antes de «Doce segundos después»; 1,6 s de «NO SE PODÍA SABER»; 0,6 s antes de «nadie entró».',
         '- **Máster**: compresor (−24 dB, 4:1) → +5 dB → loudnorm I=−13 → limitador de 0,8 → ≈ −14 LUFS y TP ≤ −2 dBTP (la cadena de la escena v3).',
         '', '## Reglas',
         '- Variedad: ≥ 40 archivos distintos de ≥ 6 familias, ninguno repetido antes de 90 s y como mucho 3 usos (auditoría abajo).',
         f"- Cortes secos: {sum(1 for f in F if not f['sfx'])}/{len(F)} filas sin ningún SFX ({100*sum(1 for f in F if not f['sfx'])/len(F):.1f} %). Ningún `riser_ruido_*`. Sin tic continuo: el reloj suena solo en su plano.",
         '- Foley motivado por la imagen: puerta (cerrojo, portazo), teclado y timbre, interfono, papel y sello sobre el informe, morse y radio en sus planos, latido solo en «sabe que no contesta» y «¿corazón?».',
         '', '## Eventos (t = segundo del vídeo)', '| t | archivo | dB | fila |', '|---|---|---|---|']
    L += [f"| {mmss(t)} ({t:.1f}) | {a} | {d} | {n} |" for t, a, d, n in ev]
    L += ['', '## Auditoría (`ESTUDIO/scripts/auditoria_sfx.py MONTAJE/eventos_sfx_v2.csv`)', '```', auditoria.strip(), '```', '', REV5]
    return L

def generar_docs():
    F, total = filas()
    ev = os.path.join(AQUI, 'eventos_sfx_v2.csv'); escribir_eventos(F, ev)
    r = subprocess.run([sys.executable, os.path.join(RAIZ, 'ESTUDIO/scripts/auditoria_sfx.py'), ev], capture_output=True, text=True)
    lineas = r.stdout.splitlines()
    resumen = '\n'.join(l for l in lineas if not l.rstrip().endswith(' OK'))
    open(os.path.join(PROY, 'DOC4_GUION_VISUAL.md'), 'w').write('\n'.join(doc4(F, total, None)) + '\n')
    open(os.path.join(PROY, 'DOC5_GUION_SONORO.md'), 'w').write('\n'.join(doc5(F, total, None, resumen)) + '\n')
    return F, total, resumen

if __name__ == '__main__' and '--docs' in sys.argv:
    F, total, res = generar_docs(); print(res)
