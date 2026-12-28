# PCC / Clínica Las Américas · FASE 4 · Guion sonoro plano a plano (D-ESTUDIO-062)
Estado: **propuesto a Operaciones, pendiente de OK**. Se basa en la FASE 3 propuesta; si cambia un plano, este documento se regenera (`MONTAJE/fase4.py`).

## Criterios
- **Música:** un tema distinto por capítulo, sin bucles audibles; los capítulos de más de 1:30 (4 y 5) llevan variación a mitad. Los silencios antes de las revelaciones son parte de la música.
- **SFX motivado:** cada efecto sale de lo que se ve (pitido del monitor, pasos, sirena lejana, motor de los coches y del avión, esposas, sello, papel, chincheta del tablero, puerta metálica…). Los de transición (braam, golpe, whoosh, succión) se reservan para aperturas de capítulo, revelaciones y movimientos de mapa.
- **Seco:** lo humano (heridos, rehenes, escudos, Carandiru, los 564 muertos de 2006) y lo solemne («a la espera de juicio») van sin efectos, solo música o silencio.
- **Banco:** el compartido del estudio, `ESTUDIO/SFX_BANCO` (FLAC, síntesis propia, licencia propia), combinado con el propio de este vídeo, `MONTAJE/SFX` (foley específico: vibración del móvil, chincheta, cremallera, tapa de portátil, arena, billetes, motor, agua…). En total hay 263 sonidos en 27 familias. El planificador prefiere el banco compartido y alterna descriptores.

## Auditoría (regla de variedad sonora)
- **Auditoría oficial** (`ESTUDIO/scripts/auditoria_sfx.py MONTAJE/eventos_sfx.csv`): código 0 → **CUMPLE**
- Banco compartido `ESTUDIO/SFX_BANCO`: 53 archivos usados; banco propio `MONTAJE/SFX`: 42. Las parejas parecidas del banco (whoosh_grave 02/03, whoosh_aire 05/06, impacto_cine 01/05, latido 01/02 y 04/05) se bloquean juntas durante 90 s.
- SFX distintos usados: **95** (mínimo 40) · familias usadas: **17** (mínimo 6)
- Cortes: 180 · cortes con SFX de transición: 13 · **cortes en seco: 93%** (mínimo 50 %)
- Planos totalmente secos (sin ningún SFX): 64 de 147
- Archivos que incumplen «nunca antes de 90 s y como mucho 3 veces»: **0** 


## 0 · GANCHO + APUESTA (0:00-0:44)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 0 | 0:00 | Fachada de clínica de noche, luz fría, letrero desenfocado; reloj digital «02:30» parpadea | gancho | **SECO** | corte en seco sobre la música |
| 1 | 0:01 | Plano 1: siluetas armadas a contraluz por un pasillo, con linterna. Plano 2: el contador « | ↳ | `impacto_cine_01.flac` (en el corte) + `foley_pasos_01.flac` | golpe narrativo; pasos en el pasillo |
| 2 | 0:04 | Mostrador de recepción vacío e intacto | ↳ | **SECO** | corte en seco sobre la música |
| 3 | 0:05 | Cama con monitor de constantes; entra el pitido | ↳ | **SECO** | lo humano o solemne, sin efecto |
| 4 | 0:07 | Calendario «LUN 07 DIC 2026» que cae como un sello | ↳ | `foley_sello_01.flac` + `foley_papel_arrugar_01.flac` | el sello golpea el papel; hoja de calendario |
| 5 | 0:09 | Reloj de pared de hospital con las agujas en 2:30 | ↳ | **SECO** | corte en seco sobre la música |
| 6 | 0:11 | Sudamérica → zoom a Bolivia → pin en Santa Cruz | ↳ | `whoosh_aire_01.flac` (en el corte) | movimiento de cámara del mapa |
| 7 | 0:14 | Todoterrenos negros que se paran de noche; rótulo «Clínica Las Américas · Santa Cruz» | ↳ | `ambiente_sala_maquinas_01.flac` + `impacto_distorsion_01.flac` (en el corte) | motor de los vehículos; golpe tras el negro |
| 8 | 0:17 | Botas que bajan de un coche, plano bajo | ↳ | **SECO** | corte en seco sobre la música |
| 9 | 0:19 | Silueta con capucha a contraluz | ↳ | **SECO** | corte en seco sobre la música |
| 10 | 0:20 | Chaleco y fusil sobre una mesa | ↳ | **SECO** | corte en seco sobre la música |
| 11 | 0:22 | Habitación en penumbra, monitor, vendaje desenfocado | ↳ | `digital_bip_01.flac` | pitido del monitor de constantes |
| 12 | 0:26 | Esposas en la baranda de la cama | ↳ | `foley_cerrojo_01.flac` | cierre metálico de las esposas |
| 13 | 0:27 | Luces azules reflejadas en una ventana | ↳ | `sirena_0` | sirena lejana |
| 14 | 0:28 | Corte duro: una linterna barre el pasillo hacia cámara | ↳ | `impacto_cine_02.flac` (en el corte) + `pasos_0` | golpe narrativo; pasos en el pasillo |
| 15 | 0:30 | Tablero: hilo rojo de «CLÍNICA · 07/12» a un «?» | ↳ | `chincheta_0` | chincheta o ficha en el corcho |
| 16 | 0:33 | Ficha sin foto «EL PACIENTE» con sello «?» | ↳ | `sello_0` + `chincheta_1` | el sello golpea el papel; chincheta o ficha en el corcho |
| 17 | 0:35 | Barrotes que se cierran; «15.3.3» grabado en la pared de una celda. No se usa ningún logo  | ↳ | **SECO** | corte en seco sobre la música |

## CAPÍTULO 1 · LA NOCHE DEL ASALTO (0:44-2:02)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 18 | 0:44 | Tarjeta «1 · LA NOCHE DEL ASALTO», que se parte en «SE SABE / NO SE SABE» | tension | **SECO** | corte en seco sobre la música |
| 20 | 0:47 | 30 siluetas desenfocadas en fila | ↳ | **SECO** | corte en seco sobre la música |
| 21 | 0:48 | Tres fichas: MINISTRO · FISCAL · COMANDANTE | ↳ | `chincheta_2` | chincheta o ficha en el corcho |
| 22 | 0:50 | Ficha MINISTRO → «32» + flecha Brasil → Bolivia | ↳ | `chincheta_3` | chincheta o ficha en el corcho |
| 23 | 0:56 | Cita con atribución | ↳ | `foley_papel_hoja_01.flac` | el papel del documento |
| 24 | 0:59 | Monitor de vigilancia genérico con 4 cuadros de ruido, sin imagen real → «≈26» | ↳ | `digital_escaneo_01.flac` | pitido del monitor de constantes |
| 25 | 1:03 | Ficha COMANDANTE → «+30» | ↳ | `chincheta_4` | chincheta o ficha en el corcho |
| 26 | 1:06 | Barra de horquilla 26 ━━ 32 | ↳ | **SECO** | corte en seco sobre la música |
| 27 | 1:09 | Puerta de cristal de urgencias que se abre sola | ↳ | **SECO** | corte en seco sobre la música |
| 28 | 1:11 | **Contador 7 vs 30**: aparecen los 7 escudos | ↳ | `digital_bip_02.flac` | el contador avanza |
| 29 | 1:14 | Se congela; se enciende «AVISO PREVIO» | ↳ | `digital_glitch_01.flac` | fallo o tachado |
| 30 | 1:16 | Plano 1: esposas que se cierran. Plano 2: documento «INDICIOS» con líneas tachadas | ↳ | `candado_0` + `foley_papel_arrugar_02.flac` | cierre metálico de las esposas; el papel del documento |
| 31 | 1:23 | De 2 escudos a 7 | ↳ | **SECO** | corte en seco sobre la música |
| 32 | 1:28 | Furgoneta policial genérica de noche, sin insignias | ↳ | `sirena_1` | sirena lejana |
| 33 | 1:31 | Contador completo + golpe | ↳ | `impacto_distorsion_02.flac` (en el corte) + `digital_escaneo_02.flac` | golpe narrativo; el contador avanza |
| 34 | 1:33 | Gráfico: siluetas con bata delante de siluetas armadas, con atribución. No se dramatiza co | ↳ | **SECO** | lo humano o solemne, sin efecto |
| 35 | 1:39 | Puerta cerrada al fondo del pasillo, luz roja | ↳ | **SECO** | corte en seco sobre la música |
| 36 | 1:42 | 3 escudos se separan y vuelven | ↳ | **SECO** | corte en seco sobre la música |
| 38 | 1:48 | Camilla vacía + ficha «2 HERIDOS · fuente: la clínica» | ↳ | **SECO** | lo humano o solemne, sin efecto |
| 40 | 1:52 | Monitor estable | ↳ | **SECO** | lo humano o solemne, sin efecto |
| 41 | 1:53 | Coches que se alejan → arma en el suelo bajo una linterna | ↳ | `foley_pasos_02.flac` + `motor_0` | pasos en el pasillo; motor de los vehículos |
| 42 | 1:56 | Cita sobre luces azules | ↳ | `foley_papel_hoja_02.flac` | el papel del documento |

## GIRO (2:02-2:21)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 43 | 2:02 | El contador se desvanece | revelacion · **silencio 0,8 s antes del giro** | `digital_bip_03.flac` | el contador avanza |
| 44 | 2:05 | Zoom lento a la puerta de la habitación | ↳ | **SECO** | corte en seco sobre la música |
| 45 | 2:07 | 30 puntos rojos cruzan la frontera Brasil → Bolivia | ↳ | **SECO** | corte en seco sobre la música |
| 46 | 2:12 | La ficha «CLÍNICA» se une a dos fichas tapadas «?» «?» | ↳ | `chincheta_5` | chincheta o ficha en el corcho |

## CAPÍTULO 2 · EL PACIENTE (2:21-3:36)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 47 | 2:21 | Ficha sin foto, nombre a máquina, sello «ACUSADO» y bandera de Brasil pequeña | relato | `foley_sello_02.flac` + `chincheta_6` | el sello golpea el papel; chincheta o ficha en el corcho |
| 50 | 2:26 | Recorte genérico, sin cabecera real, con el apodo subrayado + sello «APODO DE PRENSA» | ↳ | `sello_1` | el sello golpea el papel |
| 52 | 2:31 | Mapa de Brasil → Goiás | ↳ | **SECO** | corte en seco sobre la música |
| 53 | 2:34 | Dos documentos «ORDEN DE CAPTURA» genéricos | ↳ | `foley_papel_arrugar_03.flac` | el papel del documento |
| 54 | 2:41 | Línea de tiempo + muro con valla de noche | ↳ | `ambiente_viento_01.flac` | viento exterior |
| 55 | 2:44 | Flecha Goiás → Bolivia | ↳ | **SECO** | corte en seco sobre la música |
| 56 | 2:48 | 3 documentos de identidad ficticios con la misma silueta | ↳ | `foley_papel_hoja_03.flac` | el papel del documento |
| 57 | 2:50 | Calendario rápido 2021 → «OCT 2026» | ↳ | `foley_papel_arrugar_04.flac` | hoja de calendario |
| 59 | 2:53 | Camino de tierra de noche, luces lejanas | ↳ | `sirena_0` | sirena lejana |
| 60 | 2:56 | Fogonazo de 2 fotogramas → negro → el monitor vuelve a latir | ↳ | `digital_escaneo_03.flac` + `impacto_cine_03.flac` (en el corte) | pitido del monitor de constantes; disparo sugerido, sin sangre |
| 62 | 2:59 | Pin en Santa Cruz: «CLÍNICA · BAJO CUSTODIA» | ↳ | **SECO** | corte en seco sobre la música |
| 63 | 3:04 | 40 marcas tachadas + sello «ACUSACIÓN» | ↳ | `foley_sello_03.flac` + `glitch_0` | el sello golpea el papel; fallo o tachado |
| 65 | 3:09 | Luces azules | ↳ | `sirena_1` | sirena lejana |
| 66 | 3:11 | Se corta el hilo entre la ficha de Engri y la del PCC | ↳ | `impacto_distorsion_03.flac` (en el corte) + `chincheta_7` | golpe narrativo; chincheta o ficha en el corcho |
| 67 | 3:15 | Ficha «ADE» + hilo punteado ADE ↔ PCC «aliada» | ↳ | `chincheta_8` | chincheta o ficha en el corcho |
| 69 | 3:24 | Ficha sin foto «SEBASTIÁN MARSET» + hilo ADE → MARSET «SEGURIDAD DE CARGAMENTOS» | ↳ | `chincheta_0` | chincheta o ficha en el corcho |
| 71 | 3:32 | Halo sobre Bolivia en el mapa de Sudamérica | ↳ | **SECO** | corte en seco sobre la música |

## CAPÍTULO 3 · EL ENSAYO (3:36-4:38)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 72 | 3:36 | Tarjeta «3 · EL ENSAYO» | tension_b | **SECO** | corte en seco sobre la música |
| 73 | 3:40 | Esposas + luces | ↳ | `foley_cerrojo_02.flac` | cierre metálico de las esposas |
| 74 | 3:44 | Móvil en una mesa de pruebas que se ilumina | ↳ | **SECO** | corte en seco sobre la música |
| 75 | 3:48 | Galería de miniaturas negras con ▶, sin imágenes reales | ↳ | **SECO** | corte en seco sobre la música |
| 76 | 3:49 | Siluetas repitiendo un movimiento en un campo, con filtro de vídeo de móvil y rótulo RECRE | ↳ | **SECO** | corte en seco sobre la música |
| 77 | 3:53 | Pizarra táctica con flechas sobre un pasillo GENÉRICO, rotulada «ilustrativo» (no es el pl | ↳ | **SECO** | corte en seco sobre la música |
| 78 | 3:56 | Sello «PLANIFICADO» → vuelve el pasillo de la clínica | ↳ | `sello_2` | el sello golpea el papel |
| 80 | 4:00 | Tres contadores sobre una mesa de incautación | ↳ | `digital_bip_04.flac` | el contador avanza |
| 81 | 4:08 | 3 siluetas en rojo «PCC · según la policía» + 1 en verde oliva «EXMILITAR» | ↳ | **SECO** | corte en seco sobre la música |
| 83 | 4:15 | Patrullas en hilera | ↳ | **SECO** | corte en seco sobre la música |
| 84 | 4:19 | Documento «DECLARATORIA DE EMERGENCIA» genérico | ↳ | `foley_papel_hoja_04.flac` | el papel del documento |
| 85 | 4:21 | Calendario «MAR 08 DIC» → avioneta que despega de noche + flecha Santa Cruz → Goiânia | ↳ | `ambiente_sala_maquinas_02.flac` + `foley_papel_arrugar_05.flac` | motor del avión; hoja de calendario |
| 87 | 4:28 | Puerta de celda que se cierra | ↳ | `foley_puerta_golpe_01.flac` | puerta metálica |
| 88 | 4:30 | Cita + el tablero se agranda | ↳ | `chincheta_1` + `foley_papel_hoja_05.flac` | chincheta o ficha en el corcho; el papel del documento |

## RE-GANCHO · ¿RESCATE… O ALGO PEOR? (4:38-5:15)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 89 | 4:38 | «MIÉ 09 DIC»; la palabra «RESCATE» tiembla en el tablero | suave · **música baja al mínimo: la hipótesis** | `chincheta_2` | chincheta o ficha en el corcho |
| 90 | 4:43 | «RESCATE» tachado → «¿ELIMINAR?» + «HIPÓTESIS DEL GOBIERNO» | ↳ | `digital_glitch_02.flac` (en el corte) | golpe narrativo |
| 91 | 4:50 | Puerta de la habitación, plano fijo, pitido del monitor | ↳ | `digital_escaneo_04.flac` | pitido del monitor de constantes |
| 92 | 4:51 | Etiquetas tapadas «NOMBRES / RUTAS / PAGOS» con hilos a fichas vacías | ↳ | `chincheta_3` | chincheta o ficha en el corcho |
| 94 | 4:58 | Grabadora sobre una mesa de interrogatorio | ↳ | **SECO** | corte en seco sobre la música |
| 95 | 5:01 | Sellos «HIPÓTESIS» y «NO PROBADA» | ↳ | `foley_sello_04.flac` | el sello golpea el papel |
| 97 | 5:04 | 7 vs 30: las siluetas pasan de mirar a la puerta a mirar a la cama | ↳ | **SECO** | corte en seco sobre la música |
| 98 | 5:08 | Zoom out de Bolivia a Sudamérica → se ilumina São Paulo | ↳ | `whoosh_doppler_01.flac` (en el corte) | movimiento de cámara del mapa |

## CAPÍTULO 4 · NACIDA EN UNA CELDA (5:15-6:38)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 99 | 5:15 | Tarjeta «4 · NACIDA EN UNA CELDA» + línea de tiempo que rebobina | carcel | **SECO** | corte en seco sobre la música |
| 100 | 5:19 | Pin en São Paulo + muro de prisión genérico (no es Carandiru) | ↳ | `viento_0` | viento exterior |
| 101 | 5:22 | Humo en un patio → pasillo de prisión con linternas | ↳ | `pasos_1` + `ambiente_viento_02.flac` | pasos en el pasillo; fuego y aire |
| 103 | 5:25 | Contador 0 → 111 en blanco sobre negro, sin víctimas en imagen + «CARANDIRU · 02/10/1992» | ↳ | **SECO** | lo humano o solemne, sin efecto |
| 105 | 5:31 | Barrotes con una luz que se apaga | ↳ | `glitch_1` | fallo o tachado |
| 106 | 5:35 | Línea de tiempo «1993 · TAUBATÉ» → balón en un campo de tierra con valla | ↳ | `viento_1` | viento exterior |
| 107 | 5:42 | Pizarra de alineación con 8 casillas → «COMANDO CAPITAL» → se unen en círculo | ↳ | **SECO** | corte en seco sobre la música |
| 109 | 5:51 | Título grande que se reduce a «PCC» | ↳ | **SECO** | corte en seco sobre la música |
| 111 | 5:55 | Lema en tipografía genérica (no el grafiti real) | ↳ | **SECO** | corte en seco sobre la música |
| 112 | 5:59 | Abecedario que se ilumina hasta la P y luego la C → «P.C.C.» | ↳ | `impacto_cine_04.flac` (en el corte) | golpe narrativo |
| 115 | 6:06 | Organigrama que se llena | gancho_suave | **SECO** | corte en seco sobre la música |
| 117 | 6:11 | Libro de cuentas → 3 iconos (balanza · familia · paquete) | ↳ | `clic_0` | icono que aparece |
| 119 | 6:20 | Cajas «SINTONIAS» que se iluminan con su icono | ↳ | `clic_1` | icono que aparece |
| 124 | 6:28 | Documento «ESTATUTO» genérico; un artículo en rojo | ↳ | `papel_0` | el papel del documento |
| 127 | 6:33 | Calculadora → barrotes con el organigrama superpuesto | ↳ | **SECO** | corte en seco sobre la música |

## CAPÍTULO 5 · LA SEMANA QUE PARÓ SÃO PAULO (6:38-8:35)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 129 | 6:38 | Tarjeta «5 · MAYO DE 2006» | revelacion_b | **SECO** | corte en seco sobre la música |
| 130 | 6:40 | Estado de São Paulo con 29 puntos que se encienden a la vez | ↳ | **SECO** | corte en seco sobre la música |
| 131 | 6:45 | Ficha sin foto, sello «CONDENADO», contador «+200 AÑOS» | ↳ | `foley_sello_05.flac` + `chincheta_4` | el sello golpea el papel; chincheta o ficha en el corcho |
| 134 | 6:53 | Calendario | ↳ | `foley_papel_hoja_06.flac` | hoja de calendario |
| 135 | 6:56 | Plano 1: autobuses de noche en hilera. Plano 2: mapa con la flecha «+600 km», el contador  | ↳ | `motor_1` + `chincheta_5` | motor de los vehículos; chincheta o ficha en el corcho |
| 138 | 7:09 | Móvil en una celda que se ilumina con «SALVE GERAL» → el mensaje se multiplica en una reji | ↳ | `pop_0` | mensaje que entra |
| 141 | 7:18 | 74 puntos en ola + barra que pasa del 50 % (prensa brasileña) | ↳ | **SECO** | corte en seco sobre la música |
| 143 | 7:27 | Calle con luces y humo → 3 iconos que caen en el mapa, uno por palabra | ↳ | `sirena_0` + `ambiente_viento_03.flac` | sirena lejana; fuego y aire |
| 147 | 7:34 | Vehículo en llamas de noche, sin marcas | ↳ | `viento_2` + `chispa_0` | fuego y aire; chispa del mechero |
| 148 | 7:36 | São Paulo aérea → calle vacía o persiana → atasco de noche | ↳ | **SECO** | corte en seco sobre la música |
| 150 | 7:45 | Zoom out del atasco → mapa → punto de luz en una celda | ↳ | `whoosh_aire_02.flac` (en el corte) | movimiento de cámara del mapa |
| 151 | 7:50 | Fundido a negro lento | suave · **fundido a negro: silencio 1 s antes del dato** | `impacto_distorsion_04.flac` (en el corte) | golpe tras el negro |
| 152 | 7:53 | Contador 0 → 564 que se divide en 59 azul / 505 gris, con fuente | ↳ | **SECO** | lo humano o solemne, sin efecto |
| 155 | 8:07 | El bloque gris se parte; «?» | ↳ | **SECO** | corte en seco sobre la música |
| 156 | 8:10 | Informe genérico «CLÍNICA DE DD. HH. · ≥122» | ↳ | **SECO** | lo humano o solemne, sin efecto |
| 157 | 8:19 | Carpetas que se apilan y se cierran | ↳ | **SECO** | lo humano o solemne, sin efecto |
| 158 | 8:25 | São Paulo de noche → celda → luces azules que se apagan | ↳ | `sirena_1` + `digital_glitch_03.flac` | sirena lejana; fallo o tachado |

## CAPÍTULO 6 · LA LLAVE DE BRASIL (8:35-9:31)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 160 | 8:35 | Tarjeta «6 · LA LLAVE DE BRASIL» | tension_c | **SECO** | corte en seco sobre la música |
| 161 | 8:39 | Rejilla de siluetas (1 = 1.000): 40 en rojo y 60 en gris | ↳ | **SECO** | corte en seco sobre la música |
| 163 | 8:47 | Contador en R$ → conversión a US$ sobre billetes | ↳ | `digital_bip_05.flac` + `billetes_0` | el contador avanza; billetes que se cuentan |
| 165 | 8:56 | Paquetes de una incautación genérica | ↳ | **SECO** | corte en seco sobre la música |
| 167 | 9:00 | Mapa: Bolivia, Perú y Colombia en blanco → grúas → la frontera se ilumina → Bolivia parpad | ↳ | `motor_2` | maquinaria del puerto |
| 171 | 9:11 | Cita con atribución; flechas de la Ndrangheta y de los Balcanes que rebotan en una puerta  | ↳ | `papel_1` | el papel del documento |
| 174 | 9:26 | Puerta de contenedor sin marcas que se cierra con candado | ↳ | `candado_1` | el candado se cierra |

## CAPÍTULO 7 · POR QUÉ BOLIVIA (9:31-10:31)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 176 | 9:31 | Zoom Brasil–Bolivia | gancho_suave (variación) | **SECO** | corte en seco sobre la música |
| 178 | 9:35 | La frontera se dibuja con contador de km → selva desde el aire | ↳ | `ambiente_viento_01.flac` + `bips_0` | aire sobre la selva; el contador avanza |
| 179 | 9:41 | Aparcamiento de noche → icono coche ⇄ paquete | ↳ | `clic_2` | icono que aparece |
| 180 | 9:48 | Pista de tierra desde el aire | ↳ | **SECO** | corte en seco sobre la música |
| 181 | 9:53 | ADE → escudo; la ficha de Engri se convierte en pieza de ajedrez | ↳ | `chincheta_6` | chincheta o ficha en el corcho |
| 184 | 10:04 | Ficha de Marset → «13 MAR 2026» → el pin de Santa Cruz late (el mismo del asalto) | ↳ | `digital_bip_06.flac` + `chincheta_7` | pitido del monitor de constantes; chincheta o ficha en el corcho |
| 189 | 10:19 | Avión de noche + flecha a Virginia + «según la DEA» | ↳ | `motor_3` | motor del avión |
| 190 | 10:26 | 13 MAR → 07 DIC → pasillo de la clínica | ↳ | **SECO** | corte en seco sobre la música |

## CAPÍTULO 8 · DESTINO: EUROPA (10:31-11:28)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 191 | 10:31 | Tarjeta «8 · DESTINO: EUROPA» → Atlántico | tension | **SECO** | corte en seco sobre la música |
| 193 | 10:36 | Puerto aéreo sin marcas legibles → línea Santos → Europa con atribución | ↳ | **SECO** | corte en seco sobre la música |
| 195 | 10:46 | Pin + puerto europeo | ↳ | **SECO** | corte en seco sobre la música |
| 196 | 10:49 | La flecha se desvía; Lisboa y España se iluminan | ↳ | **SECO** | corte en seco sobre la música |
| 198 | 11:00 | Lisboa desde el aire + atribución | ↳ | **SECO** | corte en seco sobre la música |
| 199 | 11:06 | Balanza «TRÁFICO ✖ / DINERO ✔» con atribución | ↳ | `glitch_2` + `clic_3` | fallo o tachado; icono que aparece |
| 201 | 11:13 | Europa con puntos ilustrativos, sin ubicación exacta + atribución | ↳ | **SECO** | corte en seco sobre la música |
| 202 | 11:23 | Celda → zoom out → Europa | ↳ | `whoosh_doppler_02.flac` (en el corte) | movimiento de cámara del mapa |

## CLÍMAX (11:28-12:27)

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 203 | 11:28 | Vuelve el pasillo azul | final | **SECO** | corte en seco sobre la música |
| 205 | 11:35 | Tablero completo con todos los hilos; se iluminan tres fichas | ↳ | `chincheta_8` | chincheta o ficha en el corcho |
| 208 | 11:46 | La pieza vuelve a su casilla → se tumba + «HIPÓTESIS» | ↳ | **SECO** | corte en seco sobre la música |
| 211 | 12:00 | Línea de tiempo 1993 → 2026 + luz de móvil en una celda | ↳ | **SECO** | corte en seco sobre la música |
| 213 | 12:09 | Sello «PRESO · BRASIL» → 23 de las 30 siluetas marcadas → 8 con candado «SIN JUICIO TODAVÍ | ↳ | `foley_sello_06.flac` + `foley_cerrojo_01.flac` | el sello golpea el papel; el candado se cierra |
| 216 | 12:23 | Pasillo vacío que se apaga → grúas de noche funcionando | ↳ · **silencio 0,6 s antes de «El negocio, no»** | `motor_4` + `digital_glitch_04.flac` | maquinaria del puerto; fallo o tachado |

## CIERRE (12:27-12:45) + PANTALLA FINAL

| # | t | Plano (de la fase 3) | Música | Sonido | Motivo |
|---|---|---|---|---|---|
| 218 | 12:27 | Contador 7 vs 30, que se apaga | ↳ | `bips_1` + `glitch_3` | el contador avanza; fallo o tachado |
| 220 | 12:33 | España con un «?» rojo + icono de comentario | ↳ | `clic_4` | icono que aparece |
| 222 | 12:39 | Transición a la pantalla final | ↳ | **SECO** | corte en seco sobre la música |

## Temas por capítulo

| Desde el plano | Tema | Descripción |
|---|---|---|
| 0 (0:00) | gancho | Gancho y apuesta: dron grave, latido a 80 bpm, ticks (la noche) |
| 18 (0:44) | tension | Cap. 1 · La noche del asalto: tensión a 84 bpm, ostinato y latido |
| 43 (2:02) | revelacion | Giro: metales y ostinato a 92 bpm |
| 47 (2:21) | relato | Cap. 2 · El paciente: relato a 70 bpm, pad y pulsos (expediente) |
| 72 (3:36) | tension_b | Cap. 3 · El ensayo: tensión B a 96 bpm (pizzicato, pulsos) |
| 89 (4:38) | suave | Re-gancho ¿rescate o algo peor?: pad suave a 60 bpm, casi silencio |
| 99 (5:15) | carcel | Cap. 4 · Nacida en una celda: cárcel a 66 bpm, metal grave |
| 115 (6:06) | gancho_suave | Cap. 4 (empresa): pulso suave a 72 bpm |
| 129 (6:38) | revelacion_b | Cap. 5 · São Paulo 2006: revelación B a 100 bpm, metal y bombo |
| 151 (7:50) | suave | Cap. 5 (lo que menos se cuenta): pad suave a 60 bpm |
| 160 (8:35) | tension_c | Cap. 6 · La llave de Brasil: piano y ostinato a 88 bpm |
| 176 (9:31) | gancho_suave_var | Cap. 7 · Por qué Bolivia: pulso a 72 bpm + ticks |
| 191 (10:31) | tension | Cap. 8 · Destino Europa: tensión a 84 bpm |
| 203 (11:28) | final | Clímax y cierre: tema final a 76 bpm |

## Usos por archivo

| Archivo | Familia | Usos | Marcas | Intervalo mínimo |
|---|---|---|---|---|
| MONTAJE/SFX/billetes_0.wav | billetes | 1 | 8:47 | — |
| digital/digital_bip_01.flac | bips | 1 | 0:23 | — |
| digital/digital_bip_02.flac | bips | 1 | 1:12 | — |
| digital/digital_bip_03.flac | bips | 1 | 2:02 | — |
| digital/digital_bip_04.flac | bips | 1 | 4:00 | — |
| digital/digital_bip_05.flac | bips | 1 | 8:47 | — |
| digital/digital_bip_06.flac | bips | 1 | 10:04 | — |
| digital/digital_escaneo_01.flac | bips | 1 | 0:59 | — |
| digital/digital_escaneo_02.flac | bips | 1 | 1:31 | — |
| digital/digital_escaneo_03.flac | bips | 1 | 2:57 | — |
| digital/digital_escaneo_04.flac | bips | 1 | 4:50 | — |
| MONTAJE/SFX/bips_0.wav | bips | 1 | 9:35 | — |
| MONTAJE/SFX/bips_1.wav | bips | 1 | 12:27 | — |
| foley/foley_cerrojo_01.flac | candado | 2 | 0:26 · 12:09 | 703 s |
| foley/foley_cerrojo_02.flac | candado | 1 | 3:40 | — |
| MONTAJE/SFX/candado_0.wav | candado | 1 | 1:16 | — |
| MONTAJE/SFX/candado_1.wav | candado | 1 | 9:26 | — |
| MONTAJE/SFX/chincheta_0.wav | chincheta | 2 | 0:31 · 3:25 | 174 s |
| MONTAJE/SFX/chincheta_1.wav | chincheta | 2 | 0:34 · 4:30 | 236 s |
| MONTAJE/SFX/chincheta_2.wav | chincheta | 2 | 0:49 · 4:38 | 230 s |
| MONTAJE/SFX/chincheta_3.wav | chincheta | 2 | 0:50 · 4:51 | 240 s |
| MONTAJE/SFX/chincheta_4.wav | chincheta | 2 | 1:04 · 6:46 | 342 s |
| MONTAJE/SFX/chincheta_5.wav | chincheta | 2 | 2:12 · 6:57 | 284 s |
| MONTAJE/SFX/chincheta_6.wav | chincheta | 2 | 2:21 · 9:53 | 452 s |
| MONTAJE/SFX/chincheta_7.wav | chincheta | 2 | 3:12 · 10:04 | 413 s |
| MONTAJE/SFX/chincheta_8.wav | chincheta | 2 | 3:16 · 11:35 | 500 s |
| MONTAJE/SFX/chispa_0.wav | chispa | 1 | 7:34 | — |
| MONTAJE/SFX/clic_0.wav | clic | 1 | 6:12 | — |
| MONTAJE/SFX/clic_1.wav | clic | 1 | 6:20 | — |
| MONTAJE/SFX/clic_2.wav | clic | 1 | 9:42 | — |
| MONTAJE/SFX/clic_3.wav | clic | 1 | 11:06 | — |
| MONTAJE/SFX/clic_4.wav | clic | 1 | 12:34 | — |
| digital/digital_glitch_01.flac | glitch | 1 | 1:14 | — |
| digital/digital_glitch_02.flac | glitch | 1 | 4:43 | — |
| digital/digital_glitch_03.flac | glitch | 1 | 8:25 | — |
| digital/digital_glitch_04.flac | glitch | 1 | 12:23 | — |
| MONTAJE/SFX/glitch_0.wav | glitch | 1 | 3:04 | — |
| MONTAJE/SFX/glitch_1.wav | glitch | 1 | 5:31 | — |
| MONTAJE/SFX/glitch_2.wav | glitch | 1 | 11:06 | — |
| MONTAJE/SFX/glitch_3.wav | glitch | 1 | 12:27 | — |
| impacto/impacto_cine_01.flac | impacto | 1 | 0:01 | — |
| impacto/impacto_cine_02.flac | impacto | 1 | 0:28 | — |
| impacto/impacto_cine_03.flac | impacto | 1 | 2:56 | — |
| impacto/impacto_cine_04.flac | impacto | 1 | 5:59 | — |
| impacto/impacto_distorsion_01.flac | impacto | 1 | 0:14 | — |
| impacto/impacto_distorsion_02.flac | impacto | 1 | 1:31 | — |
| impacto/impacto_distorsion_03.flac | impacto | 1 | 3:11 | — |
| impacto/impacto_distorsion_04.flac | impacto | 1 | 7:50 | — |
| ambiente/ambiente_sala_maquinas_01.flac | motor | 1 | 0:14 | — |
| ambiente/ambiente_sala_maquinas_02.flac | motor | 1 | 4:22 | — |
| MONTAJE/SFX/motor_0.wav | motor | 1 | 1:53 | — |
| MONTAJE/SFX/motor_1.wav | motor | 1 | 6:57 | — |
| MONTAJE/SFX/motor_2.wav | motor | 1 | 9:01 | — |
| MONTAJE/SFX/motor_3.wav | motor | 1 | 10:20 | — |
| MONTAJE/SFX/motor_4.wav | motor | 1 | 12:23 | — |
| foley/foley_papel_arrugar_01.flac | papel | 1 | 0:07 | — |
| foley/foley_papel_arrugar_02.flac | papel | 1 | 1:16 | — |
| foley/foley_papel_arrugar_03.flac | papel | 1 | 2:34 | — |
| foley/foley_papel_arrugar_04.flac | papel | 1 | 2:50 | — |
| foley/foley_papel_arrugar_05.flac | papel | 1 | 4:22 | — |
| foley/foley_papel_hoja_01.flac | papel | 1 | 0:56 | — |
| foley/foley_papel_hoja_02.flac | papel | 1 | 1:56 | — |
| foley/foley_papel_hoja_03.flac | papel | 1 | 2:48 | — |
| foley/foley_papel_hoja_04.flac | papel | 1 | 4:19 | — |
| foley/foley_papel_hoja_05.flac | papel | 1 | 4:30 | — |
| foley/foley_papel_hoja_06.flac | papel | 1 | 6:54 | — |
| MONTAJE/SFX/papel_0.wav | papel | 1 | 6:29 | — |
| MONTAJE/SFX/papel_1.wav | papel | 1 | 9:11 | — |
| foley/foley_pasos_01.flac | pasos | 1 | 0:02 | — |
| foley/foley_pasos_02.flac | pasos | 1 | 1:53 | — |
| MONTAJE/SFX/pasos_0.wav | pasos | 1 | 0:29 | — |
| MONTAJE/SFX/pasos_1.wav | pasos | 1 | 5:22 | — |
| MONTAJE/SFX/pop_0.wav | pop | 1 | 7:09 | — |
| foley/foley_puerta_golpe_01.flac | puerta_metal | 1 | 4:28 | — |
| foley/foley_sello_01.flac | sello | 1 | 0:07 | — |
| foley/foley_sello_02.flac | sello | 1 | 2:21 | — |
| foley/foley_sello_03.flac | sello | 1 | 3:04 | — |
| foley/foley_sello_04.flac | sello | 1 | 5:01 | — |
| foley/foley_sello_05.flac | sello | 1 | 6:46 | — |
| foley/foley_sello_06.flac | sello | 1 | 12:09 | — |
| MONTAJE/SFX/sello_0.wav | sello | 1 | 0:34 | — |
| MONTAJE/SFX/sello_1.wav | sello | 1 | 2:26 | — |
| MONTAJE/SFX/sello_2.wav | sello | 1 | 3:57 | — |
| MONTAJE/SFX/sirena_0.wav | sirena | 3 | 0:27 · 2:54 · 7:28 | 146 s |
| MONTAJE/SFX/sirena_1.wav | sirena | 3 | 1:28 · 3:10 · 8:25 | 101 s |
| ambiente/ambiente_viento_01.flac | viento | 2 | 2:41 · 9:35 | 415 s |
| ambiente/ambiente_viento_02.flac | viento | 1 | 5:22 | — |
| ambiente/ambiente_viento_03.flac | viento | 1 | 7:28 | — |
| MONTAJE/SFX/viento_0.wav | viento | 1 | 5:20 | — |
| MONTAJE/SFX/viento_1.wav | viento | 1 | 5:35 | — |
| MONTAJE/SFX/viento_2.wav | viento | 1 | 7:34 | — |
| whoosh/whoosh_aire_01.flac | whoosh | 1 | 0:11 | — |
| whoosh/whoosh_aire_02.flac | whoosh | 1 | 7:45 | — |
| whoosh/whoosh_doppler_01.flac | whoosh | 1 | 5:08 | — |
| whoosh/whoosh_doppler_02.flac | whoosh | 1 | 11:23 | — |

## Salida de la auditoría oficial

```
01.flac                                 impacto         1          —  OK
impacto_cine_02.flac                                 impacto         1          —  OK
impacto_cine_03.flac                                 impacto         1          —  OK
impacto_cine_04.flac                                 impacto         1          —  OK
impacto_distorsion_01.flac                           impacto         1          —  OK
impacto_distorsion_02.flac                           impacto         1          —  OK
impacto_distorsion_03.flac                           impacto         1          —  OK
impacto_distorsion_04.flac                           impacto         1          —  OK
motor_0.wav                                          motor           1          —  OK
motor_1.wav                                          motor           1          —  OK
motor_2.wav                                          motor           1          —  OK
motor_3.wav                                          motor           1          —  OK
motor_4.wav                                          motor           1          —  OK
papel_0.wav                                          papel           1          —  OK
papel_1.wav                                          papel           1          —  OK
pasos_0.wav                                          pasos           1          —  OK
pasos_1.wav                                          pasos           1          —  OK
pop_0.wav                                            pop             1          —  OK
sello_0.wav                                          sello           1          —  OK
sello_1.wav                                          sello           1          —  OK
sello_2.wav                                          sello           1          —  OK
sirena_0.wav                                         sirena          3    146.5 s  OK
sirena_1.wav                                         sirena          3    101.2 s  OK
viento_0.wav                                         viento          1          —  OK
viento_1.wav                                         viento          1          —  OK
viento_2.wav                                         viento          1          —  OK
whoosh_aire_01.flac                                  whoosh          1          —  OK
whoosh_aire_02.flac                                  whoosh          1          —  OK
whoosh_doppler_01.flac                               whoosh          1          —  OK
whoosh_doppler_02.flac                               whoosh          1          —  OK

Archivos por familia:
  ambiente       5
  billetes       1
  bips           2
  candado        2
  chincheta      9
  chispa         1
  clic           5
  digital        14
  foley          22
  glitch         4
  impacto        8
  motor          5
  papel          2
  pasos          2
  pop            1
  sello          3
  sirena         2
  viento         3
  whoosh         4

RESULTADO: CUMPLE la regla de variedad sonora.
```

## Marca y voz (como en Alcasec v15)
- **Logo tras la apuesta** (0:41, 2,4 s): braam grave + succión.
- **Stinger del logo en cada capítulo** (0,7 s). Son 8 capítulos y cada uno lleva un SFX distinto:
  1. glitch
  2. impacto
  3. succión
  4. whoosh grave
  5. braam
  6. obturador
  7. riser corto
  8. clic metálico
  Ninguno se repite entre capítulos.
- **Pantalla final:** logo grande con anillos, sobre el tema final a 76 bpm, sin efectos.
- **Mezcla:**
  - música a −10 dB y SFX a −4 dB bajo la voz (ducking);
  - loudnorm en dos pasadas + limitador a 0,70 → objetivo −14 LUFS / ≤ −1 dBTP;
  - subtítulos en .srt aparte (no se queman, decisión del 28/12).
- **Momentos de silencio dramático:**
  - 0,8 s antes del giro (2:02);
  - la hipótesis de «eliminar» casi sin música (4:38);
  - fundido a negro y 1 s de silencio antes de los 564 muertos (7:50);
  - 0,6 s antes de «El negocio, no» (12:25).
