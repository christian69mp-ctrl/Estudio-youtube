# PCC / Clínica Las Américas · FASE 3 · Guion visual plano a plano (D-ESTUDIO-062)
Estado: **propuesto a Operaciones, pendiente de OK**. No se renderiza nada completo hasta aprobar las fases 3 y 4.
Tiempos reales de la voz grabada (`frases_tiempos.json`, 223 frases; voz 12:45). El n.º de fila es el índice de frase.

## Idea visual (lo que lo hace distinto de Alcasec)
- **Dos texturas que no se mezclan:**
  - **la noche del asalto** (azul frío, linternas, luces de policía, grano), siempre como **RECREACIÓN**;
  - **el expediente PCC** (tablero de corcho con hilo rojo, documentos, mapas), cálido.
  - Saltar de una a otra es el ritmo del vídeo.
- **Motivo recurrente: contador «7 vs 30»** (siete escudos azules frente a treinta siluetas).
  - Aparece en el gancho, en el 1:31, en el 5:04 (hipótesis de «eliminar») y en el cierre.
  - Coincide con la miniatura A, «7 POLICÍAS».
- **El mapa como columna vertebral:** Brasil → Bolivia → Santa Cruz (asalto) · São Paulo (origen) · Santos → Amberes / Lisboa / España (destino). Cada capítulo vuelve al mismo mapa con otro zoom, así el espectador siempre sabe dónde está.
- **Sin caras reales:**
  - Engri, Marset y Marcola = **fichas sin foto**, con sello «ACUSADO» o «CONDENADO»;
  - la clínica, **sin rótulo legible**;
  - ningún clip de televisión, de cámara de seguridad real ni de redes sociales.

## Leyenda de fuentes
- **⬇P CÓDIGO** = clip de Pixabay de la descarga del 28/12 (`MATERIAL/catalogo.json`, 241 candidatos en 28 categorías).
  - Se curará fotograma a fotograma, con la auditoría OCR de marcas de Alcasec.
  - El archivo concreto se fija en la curación.
- **A·alc** = clip ya revisado del material de Alcasec (licencia Pixabay), reutilizado.
- **✎G** = gráfico propio hecho por código: mapas Natural Earth, tablero, documento, contador, iconos, diagrama, línea de tiempo o red.
- **R** = recreación. Lleva «RECREACIÓN» discreto arriba a la derecha.
- **Q** = cita literal en pantalla, con atribución.

## Reglas
1. Cada plano responde a la pregunta «¿qué aprende el espectador al verlo?».
2. Una frase de más de 4,6 s lleva dos planos, y los dos están motivados.
3. El texto en pantalla es una idea corta; no repite la voz.
4. Las tarjetas de solo texto no pasan del 15 %.
5. Ningún clip se repite antes de 2 min, salvo los motivos recurrentes: el contador 7 vs 30, el tablero y el mapa.
6. Encuadre al 0,82 y franja de subtítulos libre, como en Alcasec v15.

---

## 0 · GANCHO + APUESTA (0:00-0:44)
| # | t | Frase (abrev.) | Plano | Qué enseña / por qué | Fuente |
|---|---|---|---|---|---|
| 0 | 0:00 | De madrugada. | Fachada de clínica de noche, luz fría, letrero desenfocado; reloj digital «02:30» parpadeando en una esquina | Cuándo y dónde en un plano | ⬇P CLINICA_N + ✎G reloj · R |
| 1 | 0:01 | Treinta hombres armados entran en una clínica. | Plano 1: siluetas armadas a contraluz por un pasillo, con linterna. Plano 2: el contador «30» se llena de siluetas rojas | La amenaza y su tamaño | ⬇P TACTICO + ✎G siluetas · R |
| 2 | 0:04 | No buscan dinero. | Mostrador de recepción vacío e intacto | Lo que NO buscan | ⬇P PASILLO_HOSP · R |
| 3 | 0:05 | Buscan a un paciente. | Cama con monitor de constantes; entra el pitido | El objetivo, frágil | ⬇P HABITACION_HOSP · R |
| 4 | 0:07 | Lunes 7 de diciembre. | Calendario «LUN 07 DIC 2026» que cae como un sello | Fecha | ✎G |
| 5 | 0:09 | Hacia las 2:30. | Reloj de pared de hospital con las agujas en 2:30 | Hora (según las cámaras) | ✎G sobre ⬇P PASILLO_HOSP |
| 6 | 0:11 | Santa Cruz de la Sierra, Bolivia. | Sudamérica → zoom a Bolivia → pin en Santa Cruz | Dónde | ✎G mapa |
| 7 | 0:14 | Vehículos frente a la Clínica Las Américas. | Todoterrenos negros que se paran de noche; rótulo «Clínica Las Américas · Santa Cruz» | El comando llega | ⬇P SUV_NOCHE · R |
| 8 | 0:17 | Vestidos de negro. | Botas que bajan de un coche, plano bajo | Sin caras | ⬇P TACTICO · R |
| 9 | 0:19 | Encapuchados. | Silueta con capucha a contraluz | Ídem | ⬇P TACTICO · R |
| 10 | 0:20 | Chalecos y armas largas. | Chaleco y fusil sobre una mesa | Material | ⬇P ARMAS |
| 11 | 0:22 | Herida de bala en la cabeza. | Habitación en penumbra, monitor, vendaje desenfocado | El paciente | ⬇P HABITACION_HOSP · R |
| 12 | 0:26 | Está detenido. | Esposas en la baranda de la cama | Detenido | ⬇P ESPOSAS · R |
| 13 | 0:27 | Le vigila la policía. | Luces azules reflejadas en una ventana | Custodia | ⬇P POLICIA_N · R |
| 14 | 0:29 | Vienen a sacarlo. | Corte duro: una linterna barre el pasillo hacia cámara | Colisión | ⬇P LINTERNA · R |
| 15 | 0:31 | Quién puede organizar algo así. | Tablero: hilo rojo de «CLÍNICA · 07/12» a un «?» | Arranca el expediente | ✎G CORCHO |
| 16 | 0:34 | Por qué ese hombre vale tanto. | Ficha sin foto «EL PACIENTE» con sello «?» | Segunda pregunta | ✎G |
| 17 | 0:36 | Nació… dentro de una cárcel. | Barrotes que se cierran; «15.3.3» grabado en la pared de una celda. No se usa ningún logo ni grafiti real del PCC | Promesa | ⬇P PRISION + ✎G · R |
| L | 0:41 | (logo, 2,4 s) | Logo del canal sobre los barrotes congelados | Marca | Logo original |

## CAPÍTULO 1 · LA NOCHE DEL ASALTO (0:44-2:02)
| # | t | Frase | Plano | Qué enseña | Fuente |
|---|---|---|---|---|---|
| 18-19 | 0:44 | Lo que se sabe y lo que no. | Tarjeta «1 · LA NOCHE DEL ASALTO», que se parte en «SE SABE / NO SE SABE» | Contrato de veracidad | ✎G + ⬇P PASILLO_HOSP |
| 20 | 0:47 | ¿Cuántos eran? | 30 siluetas desenfocadas en fila | Pregunta | ✎G |
| 21 | 0:48 | Depende de a quién preguntes. | Tres fichas: MINISTRO · FISCAL · COMANDANTE | Tres fuentes | ✎G CORCHO |
| 22 | 0:50 | Oviedo: 32 desde Brasil. | Ficha MINISTRO → «32» + flecha Brasil → Bolivia | Cifra 1 con su autor | ✎G |
| 23 | 0:56 | «Comando narcoterrorista». | Cita con atribución | Q | ✎G |
| 24 | 0:59 | La fiscal: unos 26, por las cámaras. | Monitor de vigilancia genérico con 4 cuadros de ruido, sin imagen real → «≈26» | Cifra 2 y su origen | ✎G · R |
| 25 | 1:03 | El comandante: más de 30. | Ficha COMANDANTE → «+30» | Cifra 3 | ✎G |
| 26 | 1:06 | Entre 26 y 32. | Barra de horquilla 26 ━━ 32 | Discrepancia | ✎G |
| 27 | 1:09 | Para entrar en una clínica. | Puerta de cristal de urgencias que se abre sola | Desproporción | ⬇P CLINICA_N · R |
| 28 | 1:11 | Siete policías. | **Contador 7 vs 30**: aparecen los 7 escudos | Motivo | ✎G 7vs30 |
| 29 | 1:14 | No era casualidad. | Se congela; se enciende «AVISO PREVIO» | Giro pequeño | ✎G |
| 30 | 1:16 | Dos brasileños detenidos días antes… algo grande. | Plano 1: esposas que se cierran. Plano 2: documento «INDICIOS» con líneas tachadas | De dónde salió el aviso | ⬇P ESPOSAS + ✎G |
| 31 | 1:23 | La custodia pasó de 2 a 7. | De 2 escudos a 7 | Literal | ✎G 7vs30 |
| 32 | 1:28 | Unidad táctica cerca. | Furgoneta policial genérica de noche, sin insignias | Refuerzo | ⬇P POLICIA_N · R |
| 33 | 1:31 | Siete contra treinta. | Contador completo + golpe | Clímax del capítulo | ✎G 7vs30 |
| 34 | 1:33 | Escudos (según la Fiscalía, citada por la prensa). | Gráfico: siluetas con bata delante de siluetas armadas, con atribución. No se dramatiza con personas | Atribuido, sin morbo | ✎G |
| 35 | 1:39 | No llegan a su objetivo. | Puerta cerrada al fondo del pasillo, luz roja | Fracaso | ⬇P PASILLO_HOSP · R |
| 36-37 | 1:42 | Se llevan a 3 policías; los liberan. | 3 escudos se separan y vuelven | Rehenes, sin caras | ✎G 7vs30 |
| 38-39 | 1:48 | Heridos: dos de seguridad (según la clínica). | Camilla vacía + ficha «2 HERIDOS · fuente: la clínica» | Con fuente | ⬇P PASILLO_HOSP + ✎G |
| 40 | 1:52 | Ningún muerto. | Monitor estable | Alivio | ⬇P HABITACION_HOSP |
| 41 | 1:53 | Huye y deja un arma. | Coches que se alejan → arma en el suelo bajo una linterna | Rastro | ⬇P SUV_NOCHE + ARMAS · R |
| 42 | 1:56 | «Esto ha ingresado a otro nivel.» | Cita sobre luces azules | Q (Oviedo) | ✎G + ⬇P POLICIA_N |

## GIRO (2:02-2:21)
| # | t | Frase | Plano | Qué enseña | Fuente |
|---|---|---|---|---|---|
| 43 | 2:02 | No es cuántos entraron. | El contador se desvanece | Se cierra el «cuántos» | ✎G |
| 44 | 2:05 | A por quién iban. | Zoom lento a la puerta de la habitación | Se abre el «quién» | ⬇P PASILLO_HOSP · R |
| 45 | 2:07 | No cruzan una frontera por cualquiera. | 30 puntos rojos cruzan la frontera Brasil → Bolivia | Escala | ✎G mapa |
| 46 | 2:12 | Dos de los narcos más buscados. | La ficha «CLÍNICA» se une a dos fichas tapadas «?» «?» | Promesa | ✎G CORCHO |

## CAPÍTULO 2 · EL PACIENTE (2:21-3:36)
| # | t | Frase | Plano | Qué enseña | Fuente |
|---|---|---|---|---|---|
| 47-49 | 2:21 | Engri Junior de Almeida Maia, 38, brasileño. | Ficha sin foto, nombre a máquina, sello «ACUSADO» y bandera de Brasil pequeña | Identidad sin cara | ✎G |
| 50-51 | 2:26 | «El Pablo Escobar de Goiás»: apodo, no dato. | Recorte genérico, sin cabecera real, con el apodo subrayado + sello «APODO DE PRENSA» | Rigor | ✎G |
| 52 | 2:31 | Cómo le ven en su país. | Mapa de Brasil → Goiás | Origen | ✎G |
| 53 | 2:34 | 2 órdenes de captura (Policía Federal). | Dos documentos «ORDEN DE CAPTURA» genéricos | Atribuido | ✎G |
| 54 | 2:41 | 2017: fuga de Aparecida de Goiânia. | Línea de tiempo + muro con valla de noche | Fuga | ✎G + ⬇P PRISION |
| 55 | 2:44 | 2021: entra en Bolivia. | Flecha Goiás → Bolivia | Ruta | ✎G |
| 56 | 2:48 | Identidades falsas. | 3 documentos de identidad ficticios con la misma silueta | Literal | ✎G |
| 57-58 | 2:50 | Años sin encontrarle… hasta octubre. | Calendario rápido 2021 → «OCT 2026» | Tiempo | ✎G |
| 59 | 2:54 | Enfrentamiento con la antidroga. | Camino de tierra de noche, luces lejanas | Sin inventar detalles | ⬇P PISTA / POLICIA_N · R |
| 60-61 | 2:56 | Un disparo en la cabeza. Sobrevive. | Fogonazo de 2 fotogramas → negro → el monitor vuelve a latir | Impacto sin sangre | ✎G + ⬇P HABITACION_HOSP |
| 62 | 2:59 | Ingresado y detenido en Santa Cruz. | Pin en Santa Cruz: «CLÍNICA · BAJO CUSTODIA» | Cierra el círculo | ✎G |
| 63-64 | 3:04 | 40 asesinatos (según el ministro). Son acusaciones. | 40 marcas tachadas + sello «ACUSACIÓN» | Presunción | ✎G |
| 65 | 3:09 | Nivel de alarma. | Luces azules | Puente | ⬇P POLICIA_N |
| 66 | 3:12 | Él no es del PCC. | Se corta el hilo entre la ficha de Engri y la del PCC | Giro | ✎G |
| 67-68 | 3:15 | MP de Goiás: Amigos do Estado, aliada del PCC. | Ficha «ADE» + hilo punteado ADE ↔ PCC «aliada» | Relación exacta | ✎G red |
| 69-70 | 3:24 | Seguridad a la red de Marset (según la policía). | Ficha sin foto «SEBASTIÁN MARSET» + hilo ADE → MARSET «SEGURIDAD DE CARGAMENTOS» | Segundo narco | ✎G |
| 71 | 3:32 | De los más buscados del continente. | Halo sobre Bolivia en el mapa de Sudamérica | Peso | ✎G |

## CAPÍTULO 3 · EL ENSAYO (3:36-4:38)
| # | t | Frase | Plano | Qué enseña | Fuente |
|---|---|---|---|---|---|
| 72 | 3:36 | ¿Improvisado? Espera. | Tarjeta «3 · EL ENSAYO» | Orientación | ✎G |
| 73 | 3:40 | Primeros sospechosos detenidos. | Esposas + luces | Detenciones | ⬇P ESPOSAS · R |
| 74 | 3:44 | En sus móviles… | Móvil en una mesa de pruebas que se ilumina | Hallazgo | ⬇P MOVIL · R |
| 75 | 3:48 | Vídeos. | Galería de miniaturas negras con ▶, sin imágenes reales | Qué había | ✎G · R |
| 76 | 3:49 | Entrenando. | Siluetas repitiendo un movimiento en un campo, con filtro de vídeo de móvil y rótulo RECREACIÓN | Sin usar el vídeo real | ⬇P TACTICO · R |
| 77 | 3:53 | Tácticas para el rescate. | Pizarra táctica con flechas sobre un pasillo GENÉRICO, rotulada «ilustrativo» (no es el plano real) | Concepto | ✎G · R |
| 78-79 | 3:56 | Operación con ensayo previo. | Sello «PLANIFICADO» → vuelve el pasillo de la clínica | Liga con el gancho | ✎G + ⬇P PASILLO_HOSP |
| 80 | 4:00 | 14 armas, 11 vehículos, 19 chalecos. | Tres contadores sobre una mesa de incautación | Cifras exactas | ✎G + ⬇P ARMAS |
| 81-82 | 4:08 | 3 del PCC y un exmilitar (comandante). | 3 siluetas en rojo «PCC · según la policía» + 1 en verde oliva «EXMILITAR» | Atribuido | ✎G |
| 83 | 4:15 | Bolivia no se arriesga. | Patrullas en hilera | Reacción | ⬇P POLICIA_N |
| 84 | 4:19 | Emergencia. | Documento «DECLARATORIA DE EMERGENCIA» genérico | Decisión | ✎G |
| 85-86 | 4:21 | Martes 8: expulsado en un avión de la PF a Goiás. | Calendario «MAR 08 DIC» → avioneta que despega de noche + flecha Santa Cruz → Goiânia | Traslado | ✎G + ⬇P AVION |
| 87 | 4:28 | Preso en Brasil. | Puerta de celda que se cierra | Estado | ⬇P PRISION |
| 88 | 4:30 | «Estructuras más grandes de lo previsto.» | Cita + el tablero se agranda | Q | ✎G |

## RE-GANCHO · ¿RESCATE… O ALGO PEOR? (4:38-5:15)
| # | t | Frase | Plano | Qué enseña | Fuente |
|---|---|---|---|---|---|
| 89 | 4:38 | Dos días después, otra posibilidad. | «MIÉ 09 DIC»; la palabra «RESCATE» tiembla en el tablero | Giro | ✎G |
| 90 | 4:43 | No descarta que fuera a eliminarle. | «RESCATE» tachado → «¿ELIMINAR?» + «HIPÓTESIS DEL GOBIERNO» | Nunca como hecho | ✎G |
| 91 | 4:50 | ¿Por qué? | Puerta de la habitación, plano fijo, pitido del monitor | Tensión | ⬇P HABITACION_HOSP · R |
| 92-93 | 4:51 | Nombres, rutas, quién paga. | Etiquetas tapadas «NOMBRES / RUTAS / PAGOS» con hilos a fichas vacías | Sin inventar el contenido | ✎G red |
| 94 | 4:58 | Detenido y herido, puede hablar. | Grabadora sobre una mesa de interrogatorio | Riesgo | ⬇P DOCUMENTOS · R |
| 95-96 | 5:01 | Hipótesis. No probada. | Sellos «HIPÓTESIS» y «NO PROBADA» | Rigor | ✎G |
| 97 | 5:04 | El mensaje cambia. | 7 vs 30: las siluetas pasan de mirar a la puerta a mirar a la cama | Miniatura B en movimiento | ✎G 7vs30 |
| 98 | 5:08 | Cómo de grande es. | Zoom out de Bolivia a Sudamérica → se ilumina São Paulo | Transición | ✎G mapa |

## CAPÍTULO 4 · NACIDA EN UNA CELDA (5:15-6:38)
| # | t | Frase | Plano | Qué enseña | Fuente |
|---|---|---|---|---|---|
| 99 | 5:15 | Volver a 1992. | Tarjeta «4 · NACIDA EN UNA CELDA» + línea de tiempo que rebobina | Salto | ✎G |
| 100 | 5:19 | Carandiru, São Paulo. | Pin en São Paulo + muro de prisión genérico (no es Carandiru) | Lugar | ✎G + ⬇P PRISION |
| 101-102 | 5:22 | Motín; entra la policía militar. | Humo en un patio → pasillo de prisión con linternas | Contexto | ⬇P PRISION + A·alc PASILLO2 · R |
| 103-104 | 5:25 | 111 muertos: la masacre de Carandiru. | Contador 0 → 111 en blanco sobre negro, sin víctimas en imagen + «CARANDIRU · 02/10/1992» | Dato con respeto | ✎G |
| 105 | 5:31 | Una herida. | Barrotes con una luz que se apaga | Tono | A·alc CELDA |
| 106 | 5:35 | 1993, Taubaté, 8 presos, fútbol. | Línea de tiempo «1993 · TAUBATÉ» → balón en un campo de tierra con valla | Origen literal | ✎G + ⬇P FUTBOL · R |
| 107-108 | 5:42 | «Comando Capital»… se protegerán ellos. | Pizarra de alineación con 8 casillas → «COMANDO CAPITAL» → se unen en círculo | Idea fundacional | ✎G |
| 109-110 | 5:51 | Primeiro Comando da Capital. El PCC. | Título grande que se reduce a «PCC» | Nombre | ✎G |
| 111 | 5:55 | Paz, Justicia y Libertad. | Lema en tipografía genérica (no el grafiti real) | Lema | ✎G |
| 112-114 | 5:59 | 15.3.3: la P es la 15, la C la 3. | Abecedario que se ilumina hasta la P y luego la C → «P.C.C.» | El acertijo explicado | ✎G |
| 115-116 | 6:06 | Funciona como una empresa. | Organigrama que se llena | Metáfora | ✎G |
| 117-118 | 6:11 | Cuota mensual → abogados, familias, celdas. | Libro de cuentas → 3 iconos (balanza · familia · paquete) | Para qué | ⬇P DOCUMENTOS + ✎G |
| 119-123 | 6:20 | Sintonías: finanzas, registro, abogados. | Cajas «SINTONIAS» que se iluminan con su icono | Estructura | ✎G |
| 124-126 | 6:28 | Estatuto, normas y castigos. | Documento «ESTATUTO» genérico; un artículo en rojo | Disciplina | ✎G |
| 127-128 | 6:33 | Mafia con contabilidad; sindicato en la cárcel. | Calculadora → barrotes con el organigrama superpuesto | Síntesis | ⬇P BILLETES + A·alc CELDA |

## CAPÍTULO 5 · LA SEMANA QUE PARÓ SÃO PAULO (6:38-8:35)
| # | t | Frase | Plano | Qué enseña | Fuente |
|---|---|---|---|---|---|
| 129 | 6:38 | Primero, un ensayo. | Tarjeta «5 · MAYO DE 2006» | Orientación | ✎G |
| 130 | 6:40 | 2001: 29 cárceles a la vez. | Estado de São Paulo con 29 puntos que se encienden a la vez | Coordinación | ✎G mapa |
| 131-133 | 6:45 | Marcola, +200 años. | Ficha sin foto, sello «CONDENADO», contador «+200 AÑOS» | Líder | ✎G |
| 134 | 6:53 | Mayo de 2006, el choque. | Calendario | Fecha | ✎G |
| 135-137 | 6:56 | 765 trasladados a 600+ km; la cúpula; Marcola. | Plano 1: autobuses de noche en hilera. Plano 2: mapa con la flecha «+600 km», el contador 765 y la ficha de Marcola viajando | Detonante | ⬇P AUTOBUS + ✎G |
| 138-140 | 7:09 | Al día siguiente, el salve geral desde las celdas. | Móvil en una celda que se ilumina con «SALVE GERAL» → el mensaje se multiplica en una rejilla de pantallas | La orden | A·alc MOVIL2 · R + ✎G |
| 141-142 | 7:18 | 74 cárceles en 2 días; más de la mitad de los presos. | 74 puntos en ola + barra que pasa del 50 % (prensa brasileña) | Escala | ✎G |
| 143-146 | 7:27 | Comisarías, bases, agentes fuera de servicio. | Calle con luces y humo → 3 iconos que caen en el mapa, uno por palabra | Objetivos | ⬇P POLICIA_N + ✎G |
| 147 | 7:34 | Decenas de autobuses quemados. | Vehículo en llamas de noche, sin marcas | Imagen icónica | ⬇P AUTOBUS · R |
| 148-149 | 7:36 | La ciudad se para: tiendas, calles, atascos. | São Paulo aérea → calle vacía o persiana → atasco de noche | Parálisis | ⬇P SAOPAULO + CALLE_VACIA + ATASCO |
| 150 | 7:45 | 11 millones paralizados por una orden de una cárcel. | Zoom out del atasco → mapa → punto de luz en una celda | Paradoja | ⬇P ATASCO + ✎G + A·alc CELDA |
| 151 | 7:50 | Lo que menos se cuenta. | Fundido a negro lento | Cambio de tono | — |
| 152-154 | 7:53 | 564 muertos (LAV-Uerj): 59 agentes, 505 civiles. | Contador 0 → 564 que se divide en 59 azul / 505 gris, con fuente | Dato | ✎G |
| 155 | 8:07 | Muchas no las causó el PCC. | El bloque gris se parte; «?» | Giro moral | ✎G |
| 156 | 8:10 | Harvard: indicios en al menos 122. | Informe genérico «CLÍNICA DE DD. HH. · ≥122» | Con fuente | ✎G |
| 157 | 8:19 | Sin culpable (prensa brasileña). | Carpetas que se apilan y se cierran | Impunidad | ⬇P DOCUMENTOS |
| 158-159 | 8:25 | Parar una ciudad; reacción oscura. | São Paulo de noche → celda → luces azules que se apagan | Tesis sobria | ⬇P SAOPAULO + A·alc CELDA + ⬇P POLICIA_N |

## CAPÍTULO 6 · LA LLAVE DE BRASIL (8:35-9:31)
| # | t | Frase | Plano | Qué enseña | Fuente |
|---|---|---|---|---|---|
| 160 | 8:35 | Ya no es una banda de cárceles. | Tarjeta «6 · LA LLAVE DE BRASIL» | Orientación | ✎G |
| 161-162 | 8:39 | 40.000 bautizados + 60.000 colaboradores (The Economist). | Rejilla de siluetas (1 = 1.000): 40 en rojo y 60 en gris | Tamaño | ✎G |
| 163-164 | 8:47 | 4.900 M de reales ≈ 870 M de dólares. | Contador en R$ → conversión a US$ sobre billetes | Dinero | ✎G + ⬇P BILLETES |
| 165-166 | 8:56 | ¿De dónde? De la cocaína. | Paquetes de una incautación genérica | Respuesta | ⬇P COCA |
| 167-170 | 9:00 | Brasil no la produce; puertos; frontera; Bolivia. | Mapa: Bolivia, Perú y Colombia en blanco → grúas → la frontera se ilumina → Bolivia parpadea | Geografía | ✎G + ⬇P PUERTO |
| 171-173 | 9:11 | Europol: nadie saca cocaína de Brasil sin el PCC. | Cita con atribución; flechas de la Ndrangheta y de los Balcanes que rebotan en una puerta «PCC» | Q + metáfora | ✎G |
| 174-175 | 9:26 | Controla la salida. | Puerta de contenedor sin marcas que se cierra con candado | La llave | ⬇P PUERTO + ✎G candado |

## CAPÍTULO 7 · POR QUÉ BOLIVIA (9:31-10:31)
| # | t | Frase | Plano | Qué enseña | Fuente |
|---|---|---|---|---|---|
| 176-177 | 9:31 | Vuelve al mapa: Bolivia productor. | Zoom Brasil–Bolivia | Orientación | ✎G |
| 178 | 9:35 | Más de 3.000 km de frontera, selva. | La frontera se dibuja con contador de km → selva desde el aire | Escala | ✎G + ⬇P SELVA |
| 179 | 9:41 | Cambio de droga por coches robados. | Aparcamiento de noche → icono coche ⇄ paquete | Trueque | ⬇P COCHES + ✎G |
| 180 | 9:48 | Rutas, pistas, protección. | Pista de tierra desde el aire | Logística | ⬇P PISTA |
| 181-183 | 9:53 | La facción daba seguridad; es una pieza. | ADE → escudo; la ficha de Engri se convierte en pieza de ajedrez | Metáfora | ✎G |
| 184-188 | 10:04 | Marset, 13 de marzo, Santa Cruz, la misma ciudad. | Ficha de Marset → «13 MAR 2026» → el pin de Santa Cruz late (el mismo del asalto) | Coincidencia | ✎G |
| 189 | 10:19 | DEA: llevado a EE. UU., acusado de blanqueo. | Avión de noche + flecha a Virginia + «según la DEA» | Fuente primaria | ⬇P AVION + ✎G |
| 190 | 10:26 | 9 meses después, el comando. | 13 MAR → 07 DIC → pasillo de la clínica | Cierre circular | ✎G + ⬇P PASILLO_HOSP · R |

## CAPÍTULO 8 · DESTINO: EUROPA (10:31-11:28)
| # | t | Frase | Plano | Qué enseña | Fuente |
|---|---|---|---|---|---|
| 191-192 | 10:31 | Lo que nos toca. ¿Adónde va? | Tarjeta «8 · DESTINO: EUROPA» → Atlántico | Orientación | ✎G |
| 193-194 | 10:36 | Santos; Europol: principal salida. | Puerto aéreo sin marcas legibles → línea Santos → Europa con atribución | Ruta | ⬇P PUERTO + ✎G |
| 195 | 10:46 | Amberes. | Pin + puerto europeo | Destino | ✎G + ⬇P AMBERES |
| 196-197 | 10:49 | Las rutas cambian: Portugal… y España (InSight Crime). | La flecha se desvía; Lisboa y España se iluminan | Anclaje sin inventar caso | ✎G |
| 198 | 11:01 | Portugal: decenas de miembros (fiscales brasileños). | Lisboa desde el aire + atribución | Dato | ⬇P LISBOA |
| 199-200 | 11:06 | Tráfico no probado; dinero sí. | Balanza «TRÁFICO ✖ / DINERO ✔» con atribución | Las dos versiones | ✎G |
| 201 | 11:13 | Europol: intentan células. | Europa con puntos ilustrativos, sin ubicación exacta + atribución | Riesgo | ✎G |
| 202 | 11:23 | De la celda a Europa. | Celda → zoom out → Europa | Tesis | A·alc CELDA + ✎G |

## CLÍMAX (11:28-12:27)
| # | t | Frase | Plano | Qué enseña | Fuente |
|---|---|---|---|---|---|
| 203-204 | 11:28 | ¿Quién manda a 30 hombres…? | Vuelve el pasillo azul | Cierre del arco | ⬇P PASILLO_HOSP · R |
| 205-207 | 11:35 | Lógica de una red: ADE, PCC, Marset. | Tablero completo con todos los hilos; se iluminan tres fichas | Respuesta | ✎G red |
| 208-210 | 11:46 | Una pieza: recuperar… o que no caiga en manos de nadie. | La pieza vuelve a su casilla → se tumba + «HIPÓTESIS» | Las dos opciones | ✎G |
| 211-212 | 12:00 | 30 años: de la cárcel a una oficina. | Línea de tiempo 1993 → 2026 + luz de móvil en una celda | Síntesis | ✎G + A·alc MOVIL2 |
| 213-215 | 12:09 | Preso en Brasil; 23 de más de 30; 8 en preventiva, a la espera de juicio. | Sello «PRESO · BRASIL» → 23 de las 30 siluetas marcadas → 8 con candado «SIN JUICIO TODAVÍA» | Estado actual | ✎G |
| 216-217 | 12:23 | El asalto fracasó. El negocio, no. | Pasillo vacío que se apaga → grúas de noche funcionando | Cierre | ⬇P PASILLO_HOSP + PUERTO |

## CIERRE (12:27-12:45) + PANTALLA FINAL
| # | t | Frase | Plano | Qué enseña | Fuente |
|---|---|---|---|---|---|
| 218-219 | 12:27 | 7 pararon a 30. ¿Cuántas veces más? | Contador 7 vs 30, que se apaga | Motivo, miniatura A | ✎G |
| 220-221 | 12:33 | ¿Red en España? Te leo. | España con un «?» rojo + icono de comentario | Participación | ✎G |
| 222 | 12:39 | Sin humo. | Transición a la pantalla final | Marca | — |
| E | 12:45 | — | Pantalla final: logo grande con anillos, «SIGUIENTE CASO», «SUSCRÍBETE» y créditos de imagen | Igual que Alcasec v15 | ✎G |

---

## Proporción estimada
- **≈ 40 %** de stock real motivado (noche, clínica, puerto, São Paulo, selva, prisión).
- **≈ 50 %** de gráfico explicativo (mapas, tablero, contadores, documentos).
- **≤ 10 %** de rótulo o cita.

## Pendientes antes de montar
1. **Curar la descarga Pixabay del 28/12** (241 candidatos):
   - hacer hoja de contactos y auditoría OCR de marcas;
   - descartar insignias policiales reales, logos de navieras y rótulos legibles de hospitales.
2. **Gráficos nuevos:**
   - contador «7 vs 30», reutilizable en la miniatura A;
   - abecedario 15.3.3;
   - monitor CCTV con ruido;
   - galería de móvil;
   - pizarra táctica ilustrativa;
   - rejilla de siluetas (1 = 1.000);
   - conversión de R$ a US$;
   - balanza de dos versiones.
3. **Mapas nuevos** (Natural Earth, como en Alcasec):
   - estado de São Paulo con 29 y 74 puntos;
   - frontera Brasil–Bolivia con su contador de km;
   - Santos → Amberes / Lisboa / España;
   - Santa Cruz → Virginia.
4. **Sin sustituciones engañosas:** si no hay clips de calidad de Santa Cruz o Bolivia, la ciudad sale solo en el mapa. **Nunca se usa otra ciudad presentándola como Santa Cruz.** Lo mismo con São Paulo y Lisboa: solo se usan si el clip es de verdad de esa ciudad, según las etiquetas y la página de Pixabay.
5. **Disco:** el entorno está al 99 %, con 1,2 GB libres. Para renderizar el 30/12 hace falta borrar las versiones viejas de Alcasec en `SALIDA` (v10-v13, la v9 sin voz y las mezclas, unos 3 GB) y las filas intermedias de Alcasec, que son unos 1,1 GB y se pueden regenerar. El modo automático lo bloqueó, así que **lo tiene que autorizar Christian u Operaciones**.

---
## Ajustes por D-ESTUDIO-072 (28/12, segunda tanda «tipo película»)
- **Material real ≥ 45 %:**
  - las filas que hoy son gráfico sin cifra (fichas, sellos, tarjetas de capítulo) pasan a imagen real con texto sobreimpreso breve;
  - el tablero se hace con foto real de corcho y papel más parallax, no como gráfico plano.
- **Tarjetas de capítulo:** sustituidas por títulos sobreimpresos de 1,5 s sobre imagen real.
- **Ritmo:** planos de 2-3 s en el asalto (0:00-2:02) y en São Paulo 2006 (7:09-7:50).
- **Etalonado:** LUT común con dos variantes, «noche» (azul y cian) y «expediente» (ámbar), más grano fino y viñeta suave.
- **Miniaturas** (patrón Redsys «¿LA TUYA?», foto real + Anton):
  - A: pasillo de hospital de noche con silueta armada a contraluz + «7 POLICÍAS»;
  - B: puerta de habitación con monitor y luz roja + «¿RESCATE?».
- **Títulos candidatos:**
  1. «Un COMANDO asalta una clínica para liberar a un narco»
  2. «30 hombres armados contra 7 policías: el asalto a la clínica»
  3. «¿Fueron a RESCATARLO… o a MATARLO?»
  Las hipótesis están en el mensaje a Operaciones del 28/12.
- **Necesidades pedidas a Operaciones:**
  - permiso de disco de Christian en esta sesión;
  - API key de Pexels como secreto del entorno;
  - 3-4 fotos de Wikimedia, si Operaciones puede abrirlo.

## Orden v3 (D-ESTUDIO-073)
Las filas conservan su número de origen; el orden y los tiempos nuevos están en `frases_tiempos_v3.json` / `DOC3_GUION_v3.md`:
- 66-71 (giro ADE / Marset) se mueven a 9:16, detrás de la 180, con la frase nueva N2 «Y aquí está la pieza que faltaba…»: la ficha de Engri se separa del PCC sobre el mapa de Bolivia.
- 89-97 (¿rescate o eliminación?) se mueven a 11:23, delante del clímax.
- N1 (3:15, pista abierta): la ficha de Engri con un hilo rojo que acaba en una ficha tapada «¿PARA QUIÉN?», sin resolver.
- La fila 98 se queda en el 4:2x como puente hacia el PCC.

## D-ESTUDIO-074 (28/12): «noticia impactante de las cosas que pasan»
- **Ritmo de informativo de investigación**, urgente y directo:
  - rótulos de dato en pantalla (cifra + fuente) en cada dato clave;
  - una «cinta» de última hora solo en el gancho.
- **Mapas animados:** rutas que se encienden en Brasil → Bolivia, Santa Cruz y Santos → Europa.
- **Red ADE-PCC-Marset animada:** un tablero que se construye nodo a nodo en la revelación del 9:16, con hilos que se tensan y la ficha de Engri que salta del PCC a ADE. Se repasa en el clímax.
- **Fotos:** solo con licencia o de fuente oficial reutilizable.
- **Calidad sobre fecha:** si el 31/12 no supera la B+ endurecida, no sale el 01/01.
