# Alcasec 2 · FASE 4 · Guion sonoro plano a plano (D-ESTUDIO-062)
Estado: **propuesto a Operaciones, pendiente de OK**. Se basa en la FASE 3 propuesta; si cambia un plano, este documento se regenera (`MONTAJE/fase4.py`).

## Criterios
- **Música:** un tema distinto por capítulo, sin bucles audibles; el tema de más de 2 min (capítulo 4) lleva variación a mitad. Los silencios antes de las revelaciones son parte de la música.
- **SFX motivado:** cada efecto sale de lo que se ve (sello, papel, chincheta del tablero, motor del camión, agua del barco, vibración del móvil, puerta metálica, mechero, arena del reloj…). Los de transición (braam, golpe, whoosh, succión) se reservan para aperturas de capítulo, revelaciones y movimientos de mapa.
- **Seco:** lo humano (enfermería, las 28 personas) y lo solemne («nadie ha sido juzgado») van sin efectos, solo música o silencio.
- **Banco:** el compartido del estudio, `ESTUDIO/SFX_BANCO` (FLAC, síntesis propia, licencia propia), combinado con el propio de este vídeo, `MONTAJE/SFX` (foley específico: vibración del móvil, chincheta, cremallera, tapa de portátil, arena, billetes, motor, agua…). En total hay 263 sonidos en 27 familias. El planificador prefiere el banco compartido y alterna descriptores.

## Auditoría (regla de variedad sonora)
- **Auditoría oficial** (`ESTUDIO/scripts/auditoria_sfx.py MONTAJE/eventos_sfx.csv`): código 0 → **CUMPLE**
- Banco compartido `ESTUDIO/SFX_BANCO`: 61 archivos usados; banco propio `MONTAJE/SFX`: 53. Las parejas parecidas del banco (whoosh_grave 02/03, whoosh_aire 05/06, impacto_cine 01/05, latido 01/02 y 04/05) se bloquean juntas durante 90 s.
- SFX distintos usados: **114** (mínimo 40) · familias usadas: **26** (mínimo 6)
- Cortes: 255 · cortes con SFX de transición: 21 · **cortes en seco: 92%** (mínimo 50 %)
- Planos totalmente secos (sin ningún SFX): 89 de 204
- Archivos que incumplen «nunca antes de 90 s y como mucho 3 veces»: **0** 


## 0 · GANCHO (0:00-0:40)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 0 | 0:00 | Manos con un móvil encendido en la penumbra; barrotes desenfocados delante | gancho | **SECO** | corte en seco sobre la música |
| 1 | 0:01 | Primerísimo plano de la pantalla, cuya luz azul ilumina los dedos | ↳ | **SECO** | corte en seco sobre la música |
| 2 | 0:03 | Corte duro: la Tierra (NASA) → zoom a España → terminal de contenedores de noche | ↳ | `impacto_cine_01.flac` (en el corte) + `whoosh_aire_01.flac` (en el corte) | golpe narrativo; movimiento de cámara del mapa |
| 3 | 0:04 | Documento: la nota, con su frase clave subrayada (cabecera recortada, sin escudo) | ↳ | `foley_papel_arrugar_01.flac` | el papel del documento |
| 4 | 0:07 | Plano 1: muro de prisión con alambre de noche. Plano 2: pantalla del sistema de una termin | ↳ | `ambiente_viento_01.flac` | viento exterior |
| 5 | 0:13 | Puerta de contenedor genérica (sin marcas, con número inventado y sello de precinto) que b | ↳ | `foley_sello_01.flac` | el sello golpea el papel |
| 6 | 0:17 | Silueta de espaldas ante pantallas, sin cara | ↳ | **SECO** | corte en seco sobre la música |
| 7 | 0:18 | Tarjeta-nombre «ALCASEC» que entra sobre la misma silueta (continuidad) | ↳ | **SECO** | corte en seco sobre la música |
| 8 | 0:20 | Tablero: ficha «ALCASEC · apodo» con círculo rojo | ↳ | `chincheta_0` | chincheta o ficha en el corcho |
| 9 | 0:22 | Avance rápido de 4 planos de lo que viene: móvil → folios → mapa del Atlántico → grúas | ↳ | `ambiente_sala_maquinas_01.flac` | maquinaria del puerto |
| 10 | 0:24 | Diagrama: MÓVIL → SISTEMA → PUERTO con tres iconos | ↳ | `clic_0` | icono que aparece |
| 11 | 0:25 | La flecha recorre el diagrama y el último icono se ilumina | ↳ | `clic_1` | icono que aparece |
| 12 | 0:27 | Terminal de noche que se congela y vira a rojo, con sello «FALLÓ» | ↳ | `impacto_distorsion_01.flac` (en el corte) + `sello_0` | golpe narrativo; el sello golpea el papel |

## CAPÍTULO 1 · VEINTIOCHO (0:40-2:24)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 13 | 0:34 | Tarjeta de capítulo «1 · VEINTIOCHO» sobre muro de prisión | tension | `braam_cine_01.flac` (en el corte) + `viento_0` | apertura de capítulo; viento exterior |
| 14 | 0:35 | Contador 0 → 28 en grande | ↳ | `digital_bip_01.flac` | el contador avanza |
| 15 | 0:37 | Camilla vacía de enfermería, luz fría | ↳ | **SECO** | lo humano o solemne, sin efecto |
| 16 | 0:40 | Calendario de pared: febrero y marzo se tachan día a día | ↳ | `digital_glitch_01.flac` + `foley_papel_hoja_01.flac` | fallo o tachado; hoja de calendario |
| 17 | 0:42 | Mapa: España → zoom a Estremera (Madrid) con la etiqueta «MÓDULOS 5 Y 6» | ↳ | `whoosh_doppler_01.flac` (en el corte) | movimiento de cámara del mapa |
| 18 | 0:46 | Gota que cae sobre papel y se extiende (macro) | ↳ | **SECO** | corte en seco sobre la música |
| 19 | 0:50 | Pasillo de hospital con luz roja | ↳ | **SECO** | lo humano o solemne, sin efecto |
| 20 | 0:51 | Escáner: una hoja pasa por un control y la luz verde no detecta nada | ↳ | `digital_escaneo_01.flac` | pitido del control |
| 21 | 0:54 | Pasillo de control de prisión, cámara que avanza | ↳ | **SECO** | corte en seco sobre la música |
| 22 | 0:56 | Sala/locutorio: icono VISITAS que se marca ✔ (control) | ↳ | `clic_2` | icono que aparece |
| 23 | 0:57 | Icono PAQUETES ✔ | ↳ | `clic_3` | icono que aparece |
| 24 | 0:58 | Icono CARTAS ✔ (los tres en fila) | ↳ | `clic_4` | icono que aparece |
| 25 | 0:59 | Los tres ✔ se vuelven ✖ rojos, uno a uno | ↳ | `glitch_0` + `clic_5` | fallo o tachado; icono que aparece |
| 26 | 1:02 | Mano que escribe una carta a mano, luz de lámpara | ↳ | **SECO** | corte en seco sobre la música |
| 27 | 1:05 | Pila de folios y sobres bajo la lámpara | ↳ | **SECO** | corte en seco sobre la música |
| 28 | 1:09 | Rótulo del canal «NO ES UN MANUAL» sobre folios desenfocados | ↳ | **SECO** | corte en seco sobre la música |
| 29 | 1:13 | El tablero se ilumina: fichas ESTREMERA y ALCASEC | ↳ | `chincheta_1` | chincheta o ficha en el corcho |
| 30 | 1:15 | Plano 1: contador de folios 0 → 50. Plano 2: sello «INTERCEPTADO» sobre un sobre | ↳ | `foley_sello_02.flac` + `digital_bip_02.flac` | el sello golpea el papel; el contador avanza |
| 31 | 1:22 | Tablero: el hilo rojo se tensa entre las fichas | ↳ | `chincheta_2` | chincheta o ficha en el corcho |
| 32 | 1:23 | El hilo acaba en la ficha «CELDA» → zoom | ↳ | `chincheta_3` + `whoosh_aire_02.flac` (en el corte) | chincheta o ficha en el corcho; movimiento de cámara del mapa |
| 33 | 1:26 | Pasillo de celdas, haz de linterna que barre | ↳ | `foley_pasos_01.flac` | pasos del funcionario |
| 34 | 1:30 | El móvil encendido, congelado; golpe | ↳ | `impacto_cine_02.flac` (en el corte) + `digital_glitch_02.flac` | golpe narrativo; fallo o tachado |
| 35 | 1:32 | Plano 1: llama de mechero en la oscuridad. Plano 2: el móvil en la celda (paralelo) | ↳ | `chispa_0` | chispa del mechero |
| 36 | 1:39 | Negro 0,8 s → el móvil vibra | ↳ · **silencio 0,8 s antes (negro)** | `vibracion_0` + `impacto_distorsion_02.flac` (en el corte) | el móvil vibra; golpe tras el negro |
| 37 | 1:41 | Pantalla de chat genérica, borrosa, sin nombres, con burbujas que suben | ↳ | `pop_0` | mensaje que entra |
| 38 | 1:50 | Pantalla de acceso «INTRANET · TERMINAL» con cursor | ↳ | `digital_teletipo_01.flac` | tecleo |
| 39 | 1:53 | Rebobinado: los planos del gancho pasan hacia atrás → «2022» | ↳ | `whoosh_aspiracion_01.flac` (en el corte) | cinta hacia atrás |

## CAPÍTULO 2 · EL CHAVAL QUE ENTRÓ EN TODO (2:24-6:15)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 40 | 1:56 | Habitación juvenil de noche con portátil | ↳ | **SECO** | corte en seco sobre la música |
| 41 | 2:01 | Tarjeta de capítulo 2 + línea de tiempo «OCT 2022» | relato | `braam_0` (en el corte) | apertura de capítulo |
| 42 | 2:03 | Ficha sin foto «JOSÉ LUIS HUERTAS · 18» en el tablero | ↳ | `chincheta_4` | chincheta o ficha en el corcho |
| 43 | 2:05 | Pantalla con un alias que se escribe letra a letra | ↳ | `tecleo_0` | tecleo |
| 44 | 2:08 | Diagrama: JUZGADOS ↔ PNJ ↔ HACIENDA / DGT / SEG. SOCIAL; un punto rojo entra en el centro | ↳ | **SECO** | corte en seco sobre la música |
| 45 | 2:17 | Ficha genérica de ciudadano (DNI ficticio, borroso) | ↳ | `chincheta_5` | chincheta o ficha en el corcho |
| 46 | 2:18 | Documento fiscal genérico con cifras borrosas | ↳ | `foley_papel_arrugar_02.flac` | el papel del documento |
| 47 | 2:20 | Estatua de la justicia con balanza | ↳ | **SECO** | corte en seco sobre la música |
| 48 | 2:23 | Plano 1: fachada del Banco de España. Plano 2: puertas de cámara acorazada | ↳ | **SECO** | corte en seco sobre la música |
| 49 | 2:31 | Habitación con portátil (otro ángulo) | ↳ | **SECO** | corte en seco sobre la música |
| 50 | 2:33 | Manos que teclean (sin cara) | ↳ | `digital_teletipo_02.flac` | tecleo |
| 51 | 2:33 | Foro genérico: un mensaje que se publica con contador de «me gusta» | ↳ | `digital_escaneo_02.flac` + `pop_1` | el contador avanza; mensaje que entra |
| 52 | 2:35 | Mapa de España que se llena de puntos hasta el 90 % | ↳ | **SECO** | corte en seco sobre la música |
| 53 | 2:41 | 10 siluetas, 9 se encienden | ↳ | **SECO** | corte en seco sobre la música |
| 54 | 2:42 | Mano anónima con móvil, primer plano (el espectador) | ↳ | **SECO** | corte en seco sobre la música |
| 55 | 2:45 | Pregunta sobre pantalla de datos | ↳ | **SECO** | corte en seco sobre la música |
| 56 | 2:47 | 3 planos: formulario de préstamo ficticio → DNI que cambia de foto (silueta) → SMS falso d | ↳ | **SECO** | corte en seco sobre la música |
| 57 | 2:56 | Filas de datos que pasan | ↳ | **SECO** | corte en seco sobre la música |
| 58 | 3:00 | Pantalla de mercado: lotes de «registros» con precio que sube y baja | ↳ | **SECO** | corte en seco sobre la música |
| 59 | 3:03 | Contador de euros que sube sobre filas de datos | ↳ | `digital_bip_03.flac` | el contador avanza |
| 60 | 3:07 | Línea de tiempo «2022 · ATAQUE A UNA ELÉCTRICA · 37.000» y enchufe que chispea | ↳ | **SECO** | corte en seco sobre la música |
| 61 | 3:14 | Tablero: aparecen fichas de detención | ↳ | `chincheta_6` | chincheta o ficha en el corcho |
| 62 | 3:17 | Abanico de carnés claramente FICTICIOS que caen sobre la mesa | ↳ | **SECO** | corte en seco sobre la música |
| 63 | 3:27 | Coche de autoescuela / señal «L» | ↳ | **SECO** | corte en seco sobre la música |
| 64 | 3:29 | El carné gira y cae sobre la mesa | ↳ | **SECO** | corte en seco sobre la música |
| 65 | 3:34 | Icono de micrófono animado / estudio de pódcast vacío | ↳ | `clic_6` | icono que aparece |
| 66 | 3:38 | Tablero: se apartan los recortes de anécdota y quedan las fichas oficiales | ↳ | `chincheta_7` | chincheta o ficha en el corcho |
| 67 | 3:42 | Escalera que sube → negro | ↳ | `riser_shepard_01.flac` (en el corte) + `impacto_cine_03.flac` (en el corte) | subida; golpe tras el negro |
| 68 | 3:46 | Línea de tiempo «MAYO 2025» | carcel | **SECO** | corte en seco sobre la música |
| 69 | 3:48 | Fachada de la Audiencia Nacional (sede real) | ↳ | **SECO** | corte en seco sobre la música |
| 70 | 3:49 | Carpeta de expediente que se abre: «OPERACIÓN BORRASKA» | ↳ | `foley_papel_hoja_02.flac` | la carpeta |
| 71 | 3:51 | Red de nodos: organismos públicos y empresas → flechas a un comprador | ↳ | **SECO** | corte en seco sobre la música |
| 72 | 3:56 | Tablero: entra la ficha «F. MARTÍNEZ» sin foto | ↳ | `impacto_distorsion_03.flac` (en el corte) + `chincheta_8` | golpe narrativo; chincheta o ficha en el corcho |
| 73 | 4:03 | Fachada de la sede del Ministerio del Interior | ↳ | **SECO** | corte en seco sobre la música |
| 74 | 4:06 | Pantalla partida: silueta del hacker / fachada de Interior | ↳ | **SECO** | corte en seco sobre la música |
| 75 | 4:12 | Hilo rojo que une las dos fichas | ↳ | `chincheta_0` | chincheta o ficha en el corcho |
| 76 | 4:14 | Aparecen dos fichas más | ↳ | `chincheta_1` | chincheta o ficha en el corcho |
| 77 | 4:16 | Mapa: pin en Andorra + fichas | ↳ | `chincheta_2` | chincheta o ficha en el corcho |
| 78 | 4:25 | Sala de servidores en penumbra | ↳ | **SECO** | corte en seco sobre la música |
| 79 | 4:29 | Disco duro abierto en primer plano | ↳ | **SECO** | corte en seco sobre la música |
| 80 | 4:32 | Documento: resumen de su versión, atribuido | ↳ | `foley_papel_arrugar_03.flac` | el papel del documento |
| 81 | 4:40 | Puerta que se abre a la luz | ↳ | **SECO** | corte en seco sobre la música |
| 82 | 4:42 | Tablero: contador de fichas «9» | ↳ | `chincheta_3` + `digital_escaneo_03.flac` | chincheta o ficha en el corcho; el contador avanza |
| 83 | 4:47 | Sala de vistas española / estrado vacío (sin mazo) | ↳ | **SECO** | corte en seco sobre la música |
| 84 | 4:50 | Pregunta sobre el estrado desenfocado | ↳ | **SECO** | corte en seco sobre la música |
| 85 | 4:53 | Disco duro + candado que se cierra | ↳ | `foley_cerrojo_01.flac` | el candado se cierra |
| 86 | 4:56 | Rótulo explicativo «PROVISIONAL ≠ CONDENA» | ↳ | **SECO** | corte en seco sobre la música |
| 87 | 4:59 | Reloj de arena | ↳ | `arena_0` | arena que cae |
| 88 | 5:01 | Icono «repetir» que se tacha | ↳ | `glitch_1` + `clic_0` | fallo o tachado; icono que aparece |
| 89 | 5:05 | Fachada o muro de Estremera | ↳ | `ambiente_viento_02.flac` | viento exterior |
| 90 | 5:07 | Portátil que se cierra | ↳ | `tapa_0` | la tapa del portátil |
| 91 | 5:08 | Cámara de vigilancia | ↳ | `foley_obturador_01.flac` | servo de la cámara |
| 92 | 5:10 | Puerta de celda que se cierra | ↳ | `foley_puerta_golpe_01.flac` | puerta metálica |
| 93 | 5:11 | Pasillo vacío de noche | ↳ | **SECO** | corte en seco sobre la música |

## CAPÍTULO 3 · LA OFICINA EN LA CELDA (6:15-7:44)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 94 | 5:15 | Iconos wifi, portátil y cable que se tachan | ↳ | `digital_glitch_03.flac` + `clic_1` | fallo o tachado; icono que aparece |
| 95 | 5:18 | Escáner de control (gráfico) que revisa un paquete | ↳ | `digital_bip_04.flac` | pitido del control |
| 96 | 5:21 | Una pantalla de móvil se enciende en la oscuridad | ↳ | **SECO** | corte en seco sobre la música |
| 97 | 5:23 | Capítulo 3 + celda recreada en la que aparecen iconos flotantes (móvil, red, dinero, puert | tension_b | `braam_cine_02.flac` (en el corte) + `clic_2` | apertura de capítulo; icono que aparece |
| 98 | 5:29 | El móvil (leitmotiv) | ↳ | **SECO** | corte en seco sobre la música |
| 99 | 5:29 | Del móvil salen líneas hacia el pasillo de la prisión | ↳ | **SECO** | corte en seco sobre la música |
| 100 | 5:35 | Vuelven las 28 siluetas en rojo | ↳ | **SECO** | corte en seco sobre la música |
| 101 | 5:41 | Calendario «4 DIC 2026» | ↳ | `foley_papel_hoja_03.flac` | hoja de calendario |
| 102 | 5:43 | Rótulo de operación sobre muro de prisión de noche | ↳ | `viento_1` | viento exterior |
| 103 | 5:45 | Luces azules reflejadas en un muro (sin vehículos ni insignias) | ↳ | `ambiente_viento_03.flac` | viento exterior |
| 104 | 5:51 | Mapa con pins en Madrid y Cantabria | ↳ | **SECO** | corte en seco sobre la música |
| 105 | 5:54 | Documento: lista de delitos subrayada uno a uno | ↳ | `foley_papel_arrugar_04.flac` | el papel del documento |
| 106 | 6:06 | Tablero: fichas «MADRE» y «NOVIA» | ↳ | `chincheta_4` | chincheta o ficha en el corcho |
| 107 | 6:10 | Plató de televisión vacío (sin logos ni croma) | ↳ | **SECO** | corte en seco sobre la música |
| 108 | 6:17 | Plano general del tablero | ↳ | `chincheta_5` | chincheta o ficha en el corcho |
| 109 | 6:19 | Documento: scroll hasta la última línea | ↳ | `foley_papel_hoja_04.flac` | el papel del documento |
| 110 | 6:25 | Negro → la frase, palabra a palabra, subrayada | revelacion · **silencio 0,8 s antes de la frase de la nota** | `impacto_cine_04.flac` (en el corte) | golpe narrativo |
| 111 | 6:28 | Terminal de contenedores de noche con viraje rojo | ↳ | **SECO** | corte en seco sobre la música |
| 112 | 6:32 | Celda (recreación) | ↳ | **SECO** | corte en seco sobre la música |
| 113 | 6:33 | Puerta de celda cerrada, desde dentro | ↳ | `puerta_metal_0` | puerta metálica |
| 114 | 6:35 | Mapa: zoom satélite a una terminal | ↳ | `whoosh_doppler_02.flac` (en el corte) | movimiento de cámara del mapa |
| 115 | 6:37 | Grúas de noche, plano general | ↳ | `motor_0` | maquinaria del puerto |

## CAPÍTULO 4 · EL PUERTO (7:44-12:27)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 116 | 6:43 | Capítulo 4 + portacontenedores en el mar | gancho_suave | `braam_1` (en el corte) + `agua_0` | apertura de capítulo; agua contra el casco |
| 117 | 6:48 | Pilas de contenedores desde el aire + contador «MILLONES» y barra «REVISADOS» pequeña | ↳ | `digital_escaneo_04.flac` | el contador avanza |
| 118 | 6:52 | Rejilla cenital de contenedores; uno se ilumina | ↳ | **SECO** | corte en seco sobre la música |
| 119 | 7:00 | Billetes contados a mano | ↳ | `billetes_0` | billetes que se cuentan |
| 120 | 7:03 | Trabajador portuario a contraluz / camión en la terminal | ↳ | `ambiente_sala_maquinas_02.flac` | motor del camión |
| 121 | 7:08 | Silueta a contraluz en ventana | ↳ | **SECO** | corte en seco sobre la música |
| 122 | 7:09 | Tres iconos animados: bocadillo, cara, billete | ↳ | `clic_3` | icono que aparece |
| 123 | 7:12 | Transición: el puerto se cubre de una rejilla de datos | ↳ | **SECO** | corte en seco sobre la música |
| 124 | 7:15 | Rótulo grande sobre el puerto con rejilla | ↳ | **SECO** | corte en seco sobre la música |
| 125 | 7:17 | Cursor que entra en un sistema genérico | ↳ | `tecleo_1` | tecleo |
| 126 | 7:20 | Ficha de recogida ficticia: CONTENEDOR · CONDUCTOR, con el nombre que se sustituye | ↳ | `chincheta_6` | chincheta o ficha en el corcho |
| 127 | 7:29 | Camión que sale de la terminal | ↳ | `motor_1` | motor del camión |
| 128 | 7:34 | Grúa que mueve un contenedor; tachado | ↳ | `motor_2` + `glitch_2` | maquinaria del puerto; fallo o tachado |
| 129 | 7:38 | Tabla genérica en la que cambia una fila | ↳ | **SECO** | corte en seco sobre la música |
| 130 | 7:40 | Terminal aérea de noche | ↳ | **SECO** | corte en seco sobre la música |
| 131 | 7:44 | Camión que pasa una puerta de terminal con etiquetas que aparecen | ↳ | `motor_3` | motor del camión |
| 132 | 7:48 | Un contenedor cruza un arco de control y la luz sigue verde | gancho_suave (variación) | `digital_bip_05.flac` | pitido del control |
| 133 | 7:54 | Lancha de noche, tachada | ↳ | `agua_1` + `digital_glitch_04.flac` | agua contra el casco; fallo o tachado |
| 134 | 7:57 | Una línea de texto que parpadea | ↳ | `digital_teletipo_03.flac` | tecleo |
| 135 | 7:59 | Valla y cámara del puerto | ↳ | `obturador_0` + `viento_2` | servo de la cámara; viento exterior |
| 136 | 8:07 | Red de puntos conectados sobre el puerto | ↳ | **SECO** | corte en seco sobre la música |
| 137 | 8:09 | Pregunta sobre el mapa de España | ↳ | **SECO** | corte en seco sobre la música |
| 138 | 8:13 | Documento: zoom a «un puerto español» | ↳ | `foley_papel_arrugar_05.flac` | el papel del documento |
| 139 | 8:15 | Mapa con varios puertos marcados «¿?» | ↳ | **SECO** | corte en seco sobre la música |
| 140 | 8:17 | Mapa → zoom a Barcelona | ↳ | `whoosh_aire_03.flac` (en el corte) | movimiento de cámara del mapa |
| 141 | 8:22 | Puerto de Barcelona, plano general real | ↳ | **SECO** | corte en seco sobre la música |
| 142 | 8:24 | Rótulo de veracidad sobre la foto desenfocada | ↳ | **SECO** | corte en seco sobre la música |
| 143 | 8:30 | Grúas al amanecer | ↳ | `motor_4` | maquinaria del puerto |
| 144 | 8:36 | Un dato cambia de color en una tabla | ↳ | **SECO** | corte en seco sobre la música |
| 145 | 8:43 | Tablero: ficha nueva «PLÁTANOS» | ↳ | `chincheta_7` | chincheta o ficha en el corcho |
| 146 | 8:46 | Mapa del Atlántico con la ruta animada | ↳ | **SECO** | corte en seco sobre la música |
| 147 | 8:55 | Portacontenedores en el mar | ↳ | `agua_2` | agua contra el casco |
| 148 | 8:58 | La ruta se ilumina en rojo | ↳ | **SECO** | corte en seco sobre la música |
| 149 | 9:00 | Negro → billetes que se cuentan | ↳ | `billetes_1` + `impacto_distorsion_04.flac` (en el corte) | billetes que se cuentan; golpe tras el negro |
| 150 | 9:04 | Icono «ACCESO» con etiqueta de precio | tension_c | `clic_4` | icono que aparece |
| 151 | 9:07 | Billetes contados a mano (otro tramo) | ↳ | `billetes_2` | billetes que se cuentan |
| 152 | 9:09 | Billete → moneda digital genérica, con porcentaje que se queda en medio | ↳ | **SECO** | corte en seco sobre la música |
| 153 | 9:15 | Pregunta | ↳ | **SECO** | corte en seco sobre la música |
| 154 | 9:16 | Billetes en una mesa | ↳ | `billetes_0` | billetes que se cuentan |
| 155 | 9:20 | Bolsa que se cierra | ↳ | `cremallera_0` | cremallera de la bolsa |
| 156 | 9:22 | Bolsa bajo una luz de control | ↳ | **SECO** | corte en seco sobre la música |
| 157 | 9:24 | Pantalla de monedero digital genérico | ↳ | **SECO** | corte en seco sobre la música |
| 158 | 9:27 | Flujo efectivo → cartera → «SIN PREGUNTAS» | ↳ | **SECO** | corte en seco sobre la música |
| 159 | 9:34 | Tres iconos alrededor de la celda que se conectan | ↳ | `clic_5` | icono que aparece |
| 160 | 9:41 | Plano cenital de una celda pequeña (recreación) | ↳ | **SECO** | corte en seco sobre la música |
| 161 | 9:46 | Lista que se va marcando: hachís, MDMA, máquinas de envasado, criptoactivos, coche de alta | ↳ | **SECO** | corte en seco sobre la música |
| 162 | 10:00 | Estereotipo: encapuchado con pantalla verde → se tacha | ↳ | `glitch_3` (en el corte) | golpe narrativo |
| 163 | 10:06 | Rótulo grande sobre la terminal de noche | ↳ | **SECO** | corte en seco sobre la música |
| 164 | 10:10 | Pantalla que falla y se apaga | ↳ | `digital_glitch_05.flac` | fallo o tachado |
| 165 | 10:13 | Libreta con preguntas escritas a mano | suave | **SECO** | corte en seco sobre la música |
| 166 | 10:17 | Carpeta con sello «SECRETO» | ↳ | `sello_1` | el sello golpea el papel |
| 167 | 10:21 | El móvil con un «?» | ↳ | **SECO** | corte en seco sobre la música |
| 168 | 10:27 | Dos luces de móvil en dos celdas contiguas | ↳ | **SECO** | corte en seco sobre la música |
| 169 | 10:34 | Terminal de noche con «?» | ↳ | **SECO** | corte en seco sobre la música |
| 170 | 10:39 | Mapa con «¿?» | ↳ | **SECO** | corte en seco sobre la música |
| 171 | 10:42 | Grúas con «?» | ↳ | `ambiente_sala_maquinas_01.flac` | maquinaria del puerto |
| 172 | 10:47 | Tablero: una ficha boca abajo | ↳ | `chincheta_8` | chincheta o ficha en el corcho |
| 173 | 10:50 | La ficha gira lentamente | ↳ | `chincheta_0` | chincheta o ficha en el corcho |

## CAPÍTULO 5 · POR QUÉ FALLÓ (12:27-13:50)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 174 | 10:54 | Capítulo 5 sobre negro | revelacion_b · **silencio 0,8 s antes del dato** | `braam_cine_03.flac` (en el corte) + `impacto_cine_05.flac` (en el corte) | apertura de capítulo; golpe tras el negro |
| 175 | 10:57 | Documento: cita de El Independiente, atribuida | ↳ | `foley_papel_hoja_05.flac` | el papel del documento |
| 176 | 11:02 | Pantalla del sistema que se congela + sello «FRUSTRADO» | ↳ | `impacto_distorsion_05.flac` (en el corte) + `foley_sello_03.flac` | golpe narrativo; el sello golpea el papel |
| 177 | 11:07 | Contenedor cerrado a la luz del día | ↳ | **SECO** | corte en seco sobre la música |
| 178 | 11:13 | Icono acceso ✔ | ↳ | `clic_6` | icono que aparece |
| 179 | 11:15 | Icono plan ✔ | ↳ | `clic_0` | icono que aparece |
| 180 | 11:16 | Mano que detiene ✋ / ✖ | ↳ | `glitch_4` | fallo o tachado |
| 181 | 11:18 | Las 28 siluetas | ↳ | **SECO** | corte en seco sobre la música |
| 182 | 11:22 | El móvil se apaga | ↳ | `digital_glitch_06.flac` | fallo o tachado |
| 183 | 11:27 | Pantalla partida: código / folios | ↳ | **SECO** | corte en seco sobre la música |
| 184 | 11:29 | Folios y teléfono sobre la mesa | ↳ | **SECO** | corte en seco sobre la música |
| 185 | 11:38 | Recortes «leyenda» que vuelan (sin logos) | ↳ | **SECO** | corte en seco sobre la música |
| 186 | 11:45 | Rastro digital que se borra | ↳ | **SECO** | corte en seco sobre la música |
| 187 | 11:50 | Camillas de enfermería | ↳ | **SECO** | lo humano o solemne, sin efecto |
| 188 | 11:55 | Las 28 siluetas, una a una | ↳ | **SECO** | lo humano o solemne, sin efecto |
| 189 | 11:59 | Gota sobre papel (callback del capítulo 1) | ↳ | **SECO** | corte en seco sobre la música |
| 190 | 12:02 | Silueta desenfocada que se aparta | ↳ | **SECO** | corte en seco sobre la música |
| 191 | 12:05 | Enfermera que camina por un pasillo de hospital | ↳ | **SECO** | lo humano o solemne, sin efecto |

## CIERRE (13:50-15:11)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 192 | 12:08 | Recortes que se apagan | final | `glitch_5` | fallo o tachado |
| 193 | 12:12 | Tablero completo con las tres fichas iluminadas | ↳ | `chincheta_1` | chincheta o ficha en el corcho |
| 194 | 12:21 | Carpeta judicial que se cierra | ↳ | `papel_0` | la carpeta |
| 195 | 12:23 | Ficha «PIEZA SEPARADA · NARCOTRÁFICO» | ↳ | `chincheta_2` | chincheta o ficha en el corcho |
| 196 | 12:29 | Muro de prisión de noche | ↳ | `ambiente_viento_01.flac` | viento exterior |
| 197 | 12:32 | Sello «SECRETO» | ↳ | `sello_2` | el sello golpea el papel |
| 198 | 12:33 | Rótulo blanco sobre negro, sin fondo | ↳ · **música baja al mínimo: rótulo solemne** | **SECO** | lo humano o solemne, sin efecto |
| 199 | 12:38 | Terminal de noche, plano general | ↳ | **SECO** | corte en seco sobre la música |
| 200 | 12:43 | Zoom out del puerto a la Tierra de noche | ↳ | `whoosh_doppler_03.flac` (en el corte) | movimiento de cámara del mapa |
| 201 | 12:50 | Encuesta A/B en pantalla | ↳ | **SECO** | corte en seco sobre la música |
| 202 | 12:55 | Icono de comentario | ↳ | `clic_1` | icono que aparece |
| 203 | 12:56 | Miniatura del vídeo anterior en la pantalla final | ↳ | **SECO** | corte en seco sobre la música |

## Temas por capítulo

| Desde el plano | Tema | Descripción |
|---|---|---|
| 0 (0:00) | gancho | Gancho: dron grave, latido a 80 bpm, ticks y ostinato |
| 13 (0:34) | tension | Cap. 1: tensión a 84 bpm (ostinato, ticks, latido) |
| 41 (2:01) | relato | Cap. 2 (2022): relato a 70 bpm, pad y pulsos |
| 68 (3:46) | carcel | Cap. 2 (2025): cárcel a 66 bpm, metal grave |
| 97 (5:23) | tension_b | Cap. 3: tensión B a 96 bpm (pizzicato y pulsos) |
| 110 (6:25) | revelacion | Cap. 3 (revelación): metales, ostinato a 92 bpm |
| 116 (6:43) | gancho_suave | Cap. 4: pulso suave a 72 bpm |
| 132 (7:48) | gancho_suave_var | Cap. 4 (variación): + ticks y pizzicato |
| 150 (9:04) | tension_c | Cap. 4 (dinero): piano y ostinato a 88 bpm |
| 165 (10:13) | suave | Cap. 4 (lo que no se sabe): pad suave a 60 bpm |
| 174 (10:54) | revelacion_b | Cap. 5: revelación B a 100 bpm, metal y bombo |
| 192 (12:08) | final | Cierre: tema final a 76 bpm |

## Usos por archivo

| Archivo | Familia | Usos | Marcas | Intervalo mínimo |
|---|---|---|---|---|
| MONTAJE/SFX/agua_0.wav | agua | 1 | 6:44 | — |
| MONTAJE/SFX/agua_1.wav | agua | 1 | 7:55 | — |
| MONTAJE/SFX/agua_2.wav | agua | 1 | 8:55 | — |
| MONTAJE/SFX/arena_0.wav | arena | 1 | 4:59 | — |
| MONTAJE/SFX/billetes_0.wav | billetes | 2 | 7:00 · 9:17 | 137 s |
| MONTAJE/SFX/billetes_1.wav | billetes | 1 | 9:00 | — |
| MONTAJE/SFX/billetes_2.wav | billetes | 1 | 9:08 | — |
| digital/digital_bip_01.flac | bips | 1 | 0:36 | — |
| digital/digital_bip_02.flac | bips | 1 | 1:15 | — |
| digital/digital_bip_03.flac | bips | 1 | 3:03 | — |
| digital/digital_bip_04.flac | bips | 1 | 5:19 | — |
| digital/digital_bip_05.flac | bips | 1 | 7:49 | — |
| digital/digital_escaneo_01.flac | bips | 1 | 0:51 | — |
| digital/digital_escaneo_02.flac | bips | 1 | 2:34 | — |
| digital/digital_escaneo_03.flac | bips | 1 | 4:43 | — |
| digital/digital_escaneo_04.flac | bips | 1 | 6:48 | — |
| braam_drone/braam_cine_01.flac | braam | 1 | 0:34 | — |
| braam_drone/braam_cine_02.flac | braam | 1 | 5:23 | — |
| braam_drone/braam_cine_03.flac | braam | 1 | 10:54 | — |
| MONTAJE/SFX/braam_0.wav | braam | 1 | 2:01 | — |
| MONTAJE/SFX/braam_1.wav | braam | 1 | 6:43 | — |
| foley/foley_cerrojo_01.flac | candado | 1 | 4:53 | — |
| MONTAJE/SFX/chincheta_0.wav | chincheta | 3 | 0:20 · 4:13 · 10:51 | 233 s |
| MONTAJE/SFX/chincheta_1.wav | chincheta | 3 | 1:13 · 4:14 · 12:13 | 182 s |
| MONTAJE/SFX/chincheta_2.wav | chincheta | 3 | 1:22 · 4:16 · 12:23 | 174 s |
| MONTAJE/SFX/chincheta_3.wav | chincheta | 2 | 1:23 · 4:43 | 199 s |
| MONTAJE/SFX/chincheta_4.wav | chincheta | 2 | 2:03 · 6:07 | 244 s |
| MONTAJE/SFX/chincheta_5.wav | chincheta | 2 | 2:17 · 6:17 | 240 s |
| MONTAJE/SFX/chincheta_6.wav | chincheta | 2 | 3:15 · 7:20 | 245 s |
| MONTAJE/SFX/chincheta_7.wav | chincheta | 2 | 3:39 · 8:43 | 304 s |
| MONTAJE/SFX/chincheta_8.wav | chincheta | 2 | 3:57 · 10:47 | 411 s |
| MONTAJE/SFX/chispa_0.wav | chispa | 1 | 1:32 | — |
| MONTAJE/SFX/clic_0.wav | clic | 3 | 0:25 · 5:01 · 11:15 | 277 s |
| MONTAJE/SFX/clic_1.wav | clic | 3 | 0:26 · 5:15 · 12:55 | 289 s |
| MONTAJE/SFX/clic_2.wav | clic | 2 | 0:57 · 5:23 | 267 s |
| MONTAJE/SFX/clic_3.wav | clic | 2 | 0:58 · 7:10 | 372 s |
| MONTAJE/SFX/clic_4.wav | clic | 2 | 0:59 · 9:04 | 486 s |
| MONTAJE/SFX/clic_5.wav | clic | 2 | 0:59 · 9:34 | 515 s |
| MONTAJE/SFX/clic_6.wav | clic | 2 | 3:35 · 11:13 | 459 s |
| MONTAJE/SFX/cremallera_0.wav | cremallera | 1 | 9:21 | — |
| digital/digital_glitch_01.flac | glitch | 1 | 0:41 | — |
| digital/digital_glitch_02.flac | glitch | 1 | 1:31 | — |
| digital/digital_glitch_03.flac | glitch | 1 | 5:15 | — |
| digital/digital_glitch_04.flac | glitch | 1 | 7:55 | — |
| digital/digital_glitch_05.flac | glitch | 1 | 10:10 | — |
| digital/digital_glitch_06.flac | glitch | 1 | 11:22 | — |
| MONTAJE/SFX/glitch_0.wav | glitch | 1 | 0:59 | — |
| MONTAJE/SFX/glitch_1.wav | glitch | 1 | 5:01 | — |
| MONTAJE/SFX/glitch_2.wav | glitch | 1 | 7:35 | — |
| MONTAJE/SFX/glitch_3.wav | glitch | 1 | 10:00 | — |
| MONTAJE/SFX/glitch_4.wav | glitch | 1 | 11:16 | — |
| MONTAJE/SFX/glitch_5.wav | glitch | 1 | 12:08 | — |
| impacto/impacto_cine_01.flac | impacto | 1 | 0:03 | — |
| impacto/impacto_cine_02.flac | impacto | 1 | 1:30 | — |
| impacto/impacto_cine_03.flac | impacto | 1 | 3:42 | — |
| impacto/impacto_cine_04.flac | impacto | 1 | 6:25 | — |
| impacto/impacto_cine_05.flac | impacto | 1 | 10:54 | — |
| impacto/impacto_distorsion_01.flac | impacto | 1 | 0:27 | — |
| impacto/impacto_distorsion_02.flac | impacto | 1 | 1:39 | — |
| impacto/impacto_distorsion_03.flac | impacto | 1 | 3:56 | — |
| impacto/impacto_distorsion_04.flac | impacto | 1 | 9:00 | — |
| impacto/impacto_distorsion_05.flac | impacto | 1 | 11:02 | — |
| ambiente/ambiente_sala_maquinas_01.flac | motor | 2 | 0:22 · 10:43 | 620 s |
| ambiente/ambiente_sala_maquinas_02.flac | motor | 1 | 7:03 | — |
| MONTAJE/SFX/motor_0.wav | motor | 1 | 6:37 | — |
| MONTAJE/SFX/motor_1.wav | motor | 1 | 7:29 | — |
| MONTAJE/SFX/motor_2.wav | motor | 1 | 7:35 | — |
| MONTAJE/SFX/motor_3.wav | motor | 1 | 7:44 | — |
| MONTAJE/SFX/motor_4.wav | motor | 1 | 8:31 | — |
| foley/foley_obturador_01.flac | obturador | 1 | 5:09 | — |
| MONTAJE/SFX/obturador_0.wav | obturador | 1 | 8:00 | — |
| foley/foley_papel_arrugar_01.flac | papel | 1 | 0:05 | — |
| foley/foley_papel_arrugar_02.flac | papel | 1 | 2:19 | — |
| foley/foley_papel_arrugar_03.flac | papel | 1 | 4:32 | — |
| foley/foley_papel_arrugar_04.flac | papel | 1 | 5:54 | — |
| foley/foley_papel_arrugar_05.flac | papel | 1 | 8:13 | — |
| foley/foley_papel_hoja_01.flac | papel | 1 | 0:41 | — |
| foley/foley_papel_hoja_02.flac | papel | 1 | 3:49 | — |
| foley/foley_papel_hoja_03.flac | papel | 1 | 5:41 | — |
| foley/foley_papel_hoja_04.flac | papel | 1 | 6:19 | — |
| foley/foley_papel_hoja_05.flac | papel | 1 | 10:57 | — |
| MONTAJE/SFX/papel_0.wav | papel | 1 | 12:21 | — |
| foley/foley_pasos_01.flac | pasos | 1 | 1:26 | — |
| MONTAJE/SFX/pop_0.wav | pop | 1 | 1:42 | — |
| MONTAJE/SFX/pop_1.wav | pop | 1 | 2:34 | — |
| foley/foley_puerta_golpe_01.flac | puerta_metal | 1 | 5:10 | — |
| MONTAJE/SFX/puerta_metal_0.wav | puerta_metal | 1 | 6:34 | — |
| riser/riser_shepard_01.flac | riser | 1 | 3:42 | — |
| foley/foley_sello_01.flac | sello | 1 | 0:13 | — |
| foley/foley_sello_02.flac | sello | 1 | 1:15 | — |
| foley/foley_sello_03.flac | sello | 1 | 11:03 | — |
| MONTAJE/SFX/sello_0.wav | sello | 1 | 0:28 | — |
| MONTAJE/SFX/sello_1.wav | sello | 1 | 10:17 | — |
| MONTAJE/SFX/sello_2.wav | sello | 1 | 12:32 | — |
| whoosh/whoosh_aspiracion_01.flac | succion | 1 | 1:53 | — |
| MONTAJE/SFX/tapa_0.wav | tapa | 1 | 5:07 | — |
| digital/digital_teletipo_01.flac | tecleo | 1 | 1:50 | — |
| digital/digital_teletipo_02.flac | tecleo | 1 | 2:33 | — |
| digital/digital_teletipo_03.flac | tecleo | 1 | 7:57 | — |
| MONTAJE/SFX/tecleo_0.wav | tecleo | 1 | 2:06 | — |
| MONTAJE/SFX/tecleo_1.wav | tecleo | 1 | 7:18 | — |
| MONTAJE/SFX/vibracion_0.wav | vibracion | 1 | 1:40 | — |
| ambiente/ambiente_viento_01.flac | viento | 2 | 0:07 · 12:30 | 742 s |
| ambiente/ambiente_viento_02.flac | viento | 1 | 5:05 | — |
| ambiente/ambiente_viento_03.flac | viento | 1 | 5:45 | — |
| MONTAJE/SFX/viento_0.wav | viento | 1 | 0:34 | — |
| MONTAJE/SFX/viento_1.wav | viento | 1 | 5:44 | — |
| MONTAJE/SFX/viento_2.wav | viento | 1 | 8:00 | — |
| whoosh/whoosh_aire_01.flac | whoosh | 1 | 0:03 | — |
| whoosh/whoosh_aire_02.flac | whoosh | 1 | 1:23 | — |
| whoosh/whoosh_aire_03.flac | whoosh | 1 | 8:17 | — |
| whoosh/whoosh_doppler_01.flac | whoosh | 1 | 0:42 | — |
| whoosh/whoosh_doppler_02.flac | whoosh | 1 | 6:35 | — |
| whoosh/whoosh_doppler_03.flac | whoosh | 1 | 12:43 | — |

## Salida de la auditoría oficial

```
        1          —  OK
motor_0.wav                                          motor           1          —  OK
motor_1.wav                                          motor           1          —  OK
motor_2.wav                                          motor           1          —  OK
motor_3.wav                                          motor           1          —  OK
motor_4.wav                                          motor           1          —  OK
obturador_0.wav                                      obturador       1          —  OK
papel_0.wav                                          papel           1          —  OK
pop_0.wav                                            pop             1          —  OK
pop_1.wav                                            pop             1          —  OK
puerta_metal_0.wav                                   puerta_metal    1          —  OK
riser_shepard_01.flac                                riser           1          —  OK
sello_0.wav                                          sello           1          —  OK
sello_1.wav                                          sello           1          —  OK
sello_2.wav                                          sello           1          —  OK
tapa_0.wav                                           tapa            1          —  OK
tecleo_0.wav                                         tecleo          1          —  OK
tecleo_1.wav                                         tecleo          1          —  OK
vibracion_0.wav                                      vibracion       1          —  OK
viento_0.wav                                         viento          1          —  OK
viento_1.wav                                         viento          1          —  OK
viento_2.wav                                         viento          1          —  OK
whoosh_aire_01.flac                                  whoosh          1          —  OK
whoosh_aire_02.flac                                  whoosh          1          —  OK
whoosh_aire_03.flac                                  whoosh          1          —  OK
whoosh_aspiracion_01.flac                            whoosh          1          —  OK
whoosh_doppler_01.flac                               whoosh          1          —  OK
whoosh_doppler_02.flac                               whoosh          1          —  OK
whoosh_doppler_03.flac                               whoosh          1          —  OK

Archivos por familia:
  agua           3
  ambiente       5
  arena          1
  billetes       3
  braam          2
  braam_drone    3
  chincheta      9
  chispa         1
  clic           7
  cremallera     1
  digital        18
  foley          17
  glitch         6
  impacto        10
  motor          5
  obturador      1
  papel          1
  pop            2
  puerta_metal   1
  riser          1
  sello          3
  tapa           1
  tecleo         2
  vibracion      1
  viento         3
  whoosh         7

RESULTADO: CUMPLE la regla de variedad sonora.
```
