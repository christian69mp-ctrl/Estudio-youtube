# Panel de 100 espectadores simulado · Jager Aviación · Haneda JAL 516 · montaje v2.1 · 29/12/2026

Canal: Jager Aviación | Proyecto: 2026-12-28_haneda-jal516 | Fase: montaje v2.1 (plan B sin Commons) · prueba D-ESTUDIO-082

> **Todas las cifras de este panel son [INTERPRETACIÓN].** Es el juicio de un evaluador independiente (Claude) sobre 100 perfiles inventados. No es una medición ni un dato de YouTube.
> - Mismos 100 perfiles, mismo método y mismo tablero que en `2026-12-28_panel_Aviacion_v1-9.md` (y en `2026-12-28_panel_espectadores.md`, §1-§3.2), para poder comparar.
> - Público objetivo: S07 (aviación), S08 (pasajeros y miedo a volar) y S11 (documentales largos) = 15 personas.
> - En el objetivo pulsan 11 personas, así que **cada persona mueve unos 9 puntos** en el 30 s, el 60 s y el payoff. El clic se calcula sobre 15 (1 persona ≈ 7 puntos).
> - Las 5 correcciones de la v1.9 se usan como lista de comprobación (§1).
> - No he usado vidIQ, ElevenLabs ni Gemini (D-080/081).

## 0. Resumen

**Paquete juzgado:**
- Título: «Ardía con 379 dentro y la megafonía no funcionaba» (comprobado en la FICHA contra el borrador de la JTSB, p. 84 y p. 133).
- Miniatura A: `MINIATURAS/A_10_MINUTOS.jpg` (ventanilla con fuego compuesto, «10 MINUTOS», «RECREACIÓN»).
- Miniatura B: `MINIATURAS/B_3_DE_8.jpg` (plano de puertas plano, sin fondo de fuego).

**Payoff:** «Diez minutos y dieciséis segundos… No queda nadie. Sale el último, por la puerta de atrás», **9:11-9:24** (≈ 81 % del vídeo), igual que en la v1.9.

| Público | Clic | 30 s | 60 s | 3:00 | 6:00 | Payoff (9:21) |
|---|---|---|---|---|---|---|
| **Objetivo** (15), título + A | **73 %** (11/15) [INTERPRETACIÓN] | **100 %** (11/11) [INTERPRETACIÓN] | **91 %** (10/11) [INTERPRETACIÓN] | 91 % (10/11) [INTERPRETACIÓN] | 73 % (8/11) [INTERPRETACIÓN] | **73 %** (8/11) [INTERPRETACIÓN] |
| **General** (100), título + A | **17 %** (17/100) [INTERPRETACIÓN] | **94 %** (16/17) [INTERPRETACIÓN] | **88 %** (15/17) [INTERPRETACIÓN] | 76 % (13/17) [INTERPRETACIÓN] | 65 % (11/17) [INTERPRETACIÓN] | **59 %** (10/17) [INTERPRETACIÓN] |

El clic se calcula sobre el segmento. Las demás columnas, sobre quienes pulsan.

**Veredicto D-ESTUDIO-082 (más del 90 % en clic, 30 s y 60 s del público objetivo): NO PASA. Lo único que falla es el clic.**
- Clic: 73 % ✗ [INTERPRETACIÓN].
- 30 s: 100 % ✓ [INTERPRETACIÓN].
- 60 s: 91 % ✓ [INTERPRETACIÓN]. Pasa por una sola persona: es frágil.

**Comparación con la v1.9:**

| Medida (objetivo) | v1.9 | v2.1 | Cambio |
|---|---|---|---|
| Clic | 60 % (9/15) | 73 % (11/15) | +13 puntos [INTERPRETACIÓN] |
| 30 s | 89 % (8/9) | 100 % (11/11) | +11 [INTERPRETACIÓN] |
| 60 s | 78 % (7/9) | 91 % (10/11) | +13 [INTERPRETACIÓN] |
| Payoff | 56 % (5/9) | 73 % (8/11) | +17 [INTERPRETACIÓN] |
| Clic general | 15 % | 17 % | +2 [INTERPRETACIÓN] |
| Payoff general | 47 % (7/15) | 59 % (10/17) | +12 [INTERPRETACIÓN] |

Todas las cifras de la tabla son [INTERPRETACIÓN].
- El montaje ha hecho su trabajo: 30 s y 60 s pasan, y el respeto en el choque está resuelto.
- El clic sube con el nuevo título y la A, pero se queda por debajo de la maqueta AV-A del laboratorio (80 %, `2026-12-29_laboratorio_paquetes_CM_AV_AS.md`, §2): la A definitiva es más oscura y su fuego se lee menos (§3).

## 1. Lista de comprobación: las 5 correcciones de la v1.9

| # v1.9 | Qué pedía | Estado en la v2.1 | Dónde lo he comprobado |
|---|---|---|---|
| 1 | Miniatura A con foto real (Commons); B con texto verdadero | **Parcial.** Commons sigue bloqueado: la A es la recreación de la ventanilla (plan B). La B dice «3 DE 8», que es exacto (JTSB p. 131) y ya no sugiere avería. | `MINIATURAS/`, FICHA (plan B) |
| 2 | Primer fotograma = la imagen de la A | **Hecho con el plan B.** 0:00-0:03: ventanilla con fuego + «10 MINUTOS», misma idea que la A. Plano 2 (0:03-0:06): pasillo con resplandor. Ya no se lee como nebulosa. | Hoja `v1_0-36s_1fps.jpg` (0:00-0:05), `plan_haneda.py` fila 1-2 |
| 3 | 0:14-0:19: menos golpes en las 5 X | **Hecho.** Solo `impacto_metal_01` y `_07`, a −10 dB. | DOC4 fila 5, `eventos_sfx.csv` filas 9-10 |
| 4 | Tarjeta del cap. 1 de 1,2 s + inserto L4 «?» | **Hecho.** Tarjeta de 1,2 s (0:47) + inserto PLQ de 1,4 s con L4 en ámbar y «?» (0:48). | DOC4 filas 11-12, `eventos_sfx.csv` fila 23 |
| 5 | Choque a −12 dB, sin braam, 1 s de silencio, suscripción fuera | **Hecho.** `impacto_distorsion_02` a −12 dB, sin braam ni temblor ni destello. 1 s de silencio tras «mueren cinco» (música y efectos a cero). Suscripción en el 7:45, tras «≈ 340». | DOC4 filas 57-59 y 89, `eventos_sfx.csv` fila 53, `montaje_haneda.py` l. 1597-1599 |

Además: el SFX duplicado del 2:40 ya no aparece, y el `RWY2` va sin avión con librea (commit `b4c78e7`).

## 2. Material revisado

- **Hojas de la v2.1** (commit `8af2dbd`): `HOJAS/v1_0-36s_1fps.jpg` y `HOJAS/v1_global_20s.jpg`. El MP4 no está en git, así que el ritmo fino lo saco de `DOC4_GUION_VISUAL.md`, `MONTAJE/eventos_sfx.csv`, `plan_haneda.py` y `montaje_haneda.py`.
- **Paquete:** las miniaturas `A_10_MINUTOS.jpg`, `A_movil.jpg`, `B_3_DE_8.jpg` y `B3_movil.jpg`, más una prueba propia a 168 px junto a Times Radio, Sky, WSJ y BBC (recortadas del `PRUEBA_168px.jpg` del laboratorio).
- **Tablero:** `ESTUDIO/REFERENCIAS_TANDA2/Aviacion_Haneda.md`: en 10 de las 12 miniaturas sale el avión real ardiendo.
- **Situación simulada:** feed de inicio o sugeridos en el móvil, miniatura a 168-246 px.

## 3. El clic (paquete por paquete) [INTERPRETACIÓN]

**Lo que veo en la A definitiva a 168 px:**
- «10 MINUTOS» se lee al primer golpe y el marco de ventanilla real ayuda: se entiende que es «desde dentro».
- Pero el fuego del cristal es un remolino de partículas oscuro, no una masa de llamas. Ocupa menos brillo que en la maqueta AV-A del laboratorio, y el conjunto es mucho más oscuro que el naranja del tablero.
- La silueta del pasajero, a la izquierda, casi no se distingue: se pierde la «mirada del pasajero» que hacía funcionar la AV-A con S08.

**La B definitiva** es el plano plano sobre azul, sin el fuego de fondo que el laboratorio daba como condición («en la final, el fondo tiene que ser la foto real oscura o un fuego más presente»). En el tablero vuelve a leerse como «es un esquema».

| Paquete | S07 | S08 | S11 | Clic objetivo | General |
|---|---|---|---|---|---|
| Título v1.9 + B «5 NO SE ABRÍAN» (v1.9) | 4 | 2 | 3 | 60 % | 15 % |
| **«Ardía con 379…» + A definitiva (hoy)** | 4 | 4 | 3 | **73 %** | 17 % |
| «Ardía con 379…» + B «3 DE 8» definitiva | 5 | 2 | 3 | 67 % | 15 % |
| «Ardía con 379…» + A con el fuego de la maqueta AV-A (corrección 1) | 4 | 4 | 4 | 80 % | 18 % |
| «Ardía con 379…» + foto real de Commons + «10 MINUTOS» | 5 | 4 | 4 | 87 % | 22 % |

Todas las cifras de la tabla son [INTERPRETACIÓN].

**Quién pulsa con la A de hoy** (11):
- **S07 (4):** Andrés, Javi, Florencia y Toni, por la megafonía que no funcionaba, que no venía en ningún vídeo del tablero. Ricardo (piloto retirado) no pulsa una recreación: «ya vi a blancolirio».
- **S08 (4):** Marta, Gabriela y Lorena se ven en ese asiento («¿cómo sales si nadie te dice nada?»). Pablo (miedo a volar) también pulsa. Héctor sigue eligiendo la evacuación real de Sky.
- **S11 (3):** Joaquín, Manuel y Elena. Ramón y Óscar no: buscan el avión ardiendo y aquí solo ven una ventanilla oscura. Ramón sí pulsaba la maqueta AV-A, con más fuego.

**El techo:** ni la foto de Commons llega al 90 %. Sky y la BBC tienen la evacuación grabada por los pasajeros, y no podemos usarla (licencia y caras; D-080). Es el mismo techo del laboratorio. No propongo saltarse ninguna regla.

## 4. Segmento por segmento (título + A)

Leyenda: personas de 5 que pulsan / siguen a los 30 s / 60 s / 3:00 / 6:00 / llegan al payoff. Todas las cifras son [INTERPRETACIÓN].

| Seg. | Clic | 30 s | 60 s | 3:00 | 6:00 | Payoff | Por qué |
|---|---|---|---|---|---|---|---|
| S03 Jóvenes ES | 1 | 1 | 1 | 0 | 0 | 0 | Álex supera el minuto gracias al inserto L4 «?», pero se va en el 1:28-1:49 (el plan de C5). |
| **S07 Aviación** | **4** | **4** | **4** | **4** | **4** | **4** | Toni ya no se va en el 0:47-1:00: la tarjeta dura 1,2 s y el inserto L4 «?» le dice adónde va el vídeo. Los cuatro llegan. |
| **S08 Pasajeros / miedo** | **4** | **4** | **3** | **3** | **1** | **1** | Pablo aguanta el 0:14-0:19 (2 golpes, no 5) y llega al final. Lorena (motivo débil) se va en el 0:57-1:03, con la tarjeta del terremoto de Noto: «¿un terremoto? yo vine por el avión». Marta (3:18) y Gabriela (3:43) se van con las tres figuras oficiales seguidas: TAPS, tráfico, torre, «107 veces». |
| S09 Ciencia | 2 | 2 | 2 | 2 | 2 | 1 | Andrés llega. Diego ya no se va en el 5:46, pero se va en el 7:45, en cuanto le piden la suscripción. |
| S10 Escépticos | 1 | 1 | 1 | 1 | 1 | 1 | Marta (Valencia) llega. Comentará otra vez que el «10:16» sale de horas aproximadas. |
| **S11 Documentales** | **3** | **3** | **3** | **3** | **3** | **3** | Manuel ya no se va: el choque es sobrio y la suscripción ya no está a 22 s de las muertes. Los tres llegan. |
| S18 Fútbol / gaming | 1 | 0 | – | – | – | – | Chris pulsa por el fuego y se va en el 0:19-0:26, con los iconos tachados: «infografía». |
| S19 Mayores ES | 1 | 1 | 1 | 0 | 0 | 0 | Antonio se pierde en el 2:13-2:30 (radio en inglés, «punto de espera»). Sin cambios. |
| Resto (S01-S02, S04-S06, S12-S17, S20) | 0 | – | – | – | – | – | Pulsan las bolas de fuego reales. |
| **Total** | **17** | **16** | **15** | **13** | **11** | **10** | |

## 5. Dónde abandona la gente

| Tramo | Qué pasa en pantalla | Se van (objetivo) | Se van (general) | Quiénes |
|---|---|---|---|---|
| 0:00-0:30 | Ventanilla con fuego + «10 MINUTOS» → pasillo con resplandor → 379/42/8 → puertas (2 golpes) → iconos tachados → reloj | 0 de 11 | 1 de 17 | Chris (S18), 0:19-0:26 |
| 0:30-1:00 | Tokio + «EN EL OTRO AVIÓN MURIERON 5 PERSONAS» → JTSB → radio → tarjeta 1,2 s → inserto L4 «?» → «Dos de enero…» → **tarjeta de Noto (0:57)** | 1 de 11 | 1 de 16 | Lorena (S08), 0:57-1:03 |
| 1:00-3:00 | Dash 8, A350, controladora, plan de C5, radio, colación | 0 de 10 | 2 de 15 | Álex (S03), 1:28-1:49; Antonio (S19), 2:13-2:30 |
| 3:00-6:00 | **TAPS, tráfico, torre, 107 alertas (3:12-3:53)**, «fundida», 9,7 cd, choque sobrio, 5 muertos + 1 s de silencio, reloj, tarjeta 4 | 2 de 10 | 2 de 13 | Marta (S08), 3:18; Gabriela (S08), 3:43 |
| 6:00-9:21 | Humo, sin megafonía, puertas, L1/R1, **suscripción (7:45)**, megáfonos, sobrecargo, L4, el último | 0 de 8 | 1 de 11 | Diego (S09), 7:45 |

[INTERPRETACIÓN]
- El punto de fuga principal ya no es el minuto ni el choque: es el **bloque técnico del 3:12-3:53** (cuatro planos seguidos de pantallas y figuras), que se lleva a dos de las cuatro de S08. Cuesta el payoff, no el criterio.
- La suscripción en el 7:45 no echa a nadie del objetivo, pero en general sigue costando una persona.
- Después del 6:00 el vídeo retiene a todo el objetivo, como en la v1.9.

## 6. Respeto, rótulos, logos y caras

**Respeto hacia las víctimas (5 muertos del Dash 8): resuelto en lo esencial.**
- Choque (5:12): `impacto_distorsion_02` a −12 dB, sin braam, sin temblor y sin destello («sin destello ni temblor (respeto)», DOC4 fila 57). El silencio de 1,5 s antes se mantiene.
- 1 s de silencio total tras «En el Dash 8 mueren cinco de los seis tripulantes» (`montaje_haneda.py` l. 1597-1599).
- Las muertes se cuentan sobre el mapa esquemático, sin nombres ni detalles médicos. El rótulo «EN EL OTRO AVIÓN MURIERON 5 PERSONAS» sigue en el gancho (0:33).
- La suscripción ya está a 2:22 de las muertes, en un momento positivo (≈ 340 personas salen).
- **Queda un resto menor:** a los 15 y 22 s de las muertes siguen dos golpes fuertes: `impacto_tambor_03` a −4 dB en «17:48:14» (5:39) y el `impacto_tambor_04` a −3 dB de la tarjeta «4 · DIEZ MINUTOS» (5:45). Es un tratamiento de tráiler que ya no pega con el tono del tramo (corrección 4).

**Recreaciones rotuladas: sí en el código, sin poder verlo en las hojas en dos planos.**
- 0:00-0:03 (ventanilla con fuego) y 0:03-0:06 (pasillo con resplandor): `montaje_haneda.py` l. 1446-1449 pone «RECREACIÓN» a todo plano de archivo con capa de fuego (`VENT` y `PAS` están en `ILUSTRATIVA` y en `CAPA_FUEGO`). El rótulo va **arriba a la izquierda** (`escena_prueba.py`, `pintar_capas`), justo donde la hoja de contactos pinta su marca de tiempo amarilla, así que **en las hojas no se ve**. [PENDIENTE] Comprobarlo en el MP4.
- Miniatura A: «RECREACIÓN» visible a tamaño completo; a 168 px no se lee (es normal y aceptable: no hay nada que se presente como foto real).
- Plano de puertas, mapas, TAPS, aproximación: rotulados, como en la v1.9 (se ven en las hojas: «RECREACIÓN · datos JTSB», «… no a escala»).
- **Zona gris:** las texturas de fuego sin rótulo que ilustran el suceso con un dato encima: 5:12 «≈ 220 KM/H», 5:58-6:06 «MOTOR DERECHO: EN MARCHA», 6:17 «FIBRA DE CARBONO + HIDRÁULICO», 7:04. No son una recreación del avión, pero con el dato encima pueden leerse como imagen del suceso (corrección 5).

**Caras: ninguna identificable.**
- Miniatura A y primer plano: silueta de pasajero en penumbra, sin rasgos.
- 7:00 («緊急脱出»): silueta de perfil a contraluz, sin rasgos.
- El pasaje es stock de espaldas con «IMAGEN ILUSTRATIVA».

**Logos: ninguno indebido.**
- Ni JAL ni Guardacostas en material propio ni en las miniaturas.
- El logo de la JTSB sale solo en su documento (0:39), que está permitido.
- `RWY2` (1:17 y 3:43) va sin avión con librea desde la v2.0; en la hoja no se lee ninguna cola. [PENDIENTE] Repaso a 1080p en el MP4.
- La pantalla final lleva la mascota del canal (propia).

**Veracidad:** el título y los textos de las miniaturas están comprobados en la FICHA contra el borrador (p. 84, 131, 132, 133). Siguen vigentes las condiciones de publicación de la v1.9: cortar «hace solo dos semanas» si sale después del ~07/01/2027 y revisar el capítulo 6 si sale después del 20/01/2027.

## 7. Correcciones (5, por orden de impacto)

### 1 · Miniatura A (feed): fuego de la ventanilla como en la maqueta AV-A
- **Problema:** el cristal tiene un remolino de partículas oscuro; a 168 px es una mancha naranja apagada sobre un plano casi negro, y la silueta del pasajero se pierde.
- **Cambio (`mini_a.py`):**
  - llenar el cristal con llamas claras y densas (la textura que sale en el 0:00 de la hoja es mejor que la de la miniatura);
  - subir la exposición del interior un 20-30 % para que se lea la silueta;
  - mantener «10 MINUTOS» y «RECREACIÓN».
- **Efecto estimado:** clic objetivo 73 → 80 % (Ramón, S11) [INTERPRETACIÓN]. Con la foto de Commons, 87 % [INTERPRETACIÓN]. **Ninguna llega al 90 %.**
- La B, si se prueba, con el fondo de fuego o de foto oscura que pedía el laboratorio (67 → 73 % [INTERPRETACIÓN]).

### 2 · 0:57-1:03 · Noto como rótulo y no como tarjeta (afecta al 60 s)
- **Cambio:** «TERREMOTO DE NOTO · 1 ENE» pasa a rótulo pequeño sobre el plano del Dash 8 (fila 15) o sobre `APT`, sin el `braam_cine_02`. La voz no cambia.
- **Por qué:** es la segunda tarjeta a pantalla completa en 10 s, y para S08 parece otra historia.
- **Efecto estimado:** Lorena se queda al minuto → 60 s objetivo 91 → 100 % (11/11) [INTERPRETACIÓN]. Quita la fragilidad del 60 s.

### 3 · 3:12-3:53 · Aligerar el bloque técnico (afecta al payoff)
- **Cambio:**
  - cortar la fila 41 («Había visto al Dash 8 girar hacia C5 y no volvió a seguirlo», 5,3 s); la fila 40 ya dice que no lo ve;
  - en el 3:38, inserto silencioso de 1,4 s del plano de puertas con los 379 puntos quietos (como el PLR del 5:09), para recordar a S08 a qué ha venido.
- **Efecto estimado:** Marta (S08) llega → payoff objetivo 73 → 82 % (9/11) [INTERPRETACIÓN].

### 4 · 5:39-5:48 · Bajar los golpes de después de las muertes (respeto)
- **Cambio:** `impacto_tambor_03` (5:39) de −4 a −12 dB, y quitar el `impacto_tambor_04` de la tarjeta «4 · DIEZ MINUTOS» (5:45), o bajarlo a −12 dB.
- **Efecto:** no cambia las cifras; cierra el tramo de respeto.

### 5 · Rótulos: «IMAGEN ILUSTRATIVA» en las texturas de fuego y comprobación en el MP4
- **Cambio:** añadir `FUEGO` y `FUEGO2` al conjunto `ILUSTRATIVA` de `montaje_haneda.py` (l. 1382). Así llevan rótulo el 5:12, el 5:58-6:06, el 6:17 y el 7:04.
- **Comprobar en el MP4** (no en las hojas: la marca de tiempo tapa la esquina) que «RECREACIÓN» sale en el 0:00-0:06.
- **Efecto:** no cambia las cifras; cierra el etiquetado.

**Fuera de las 5:**
- La suscripción del 7:45 sigue costando a Diego (S09) en el público general. No la vuelvo a mover: aquí no echa a nadie del objetivo y ya está lejos de las muertes.
- El «10:16», con horas aproximadas: aceptable como [INTERPRETACIÓN]; S10 lo comentará.

## 8. Estimación con las 5 correcciones [INTERPRETACIÓN]

| Paquete | Clic | 30 s | 60 s | Payoff (9:21) |
|---|---|---|---|---|
| Objetivo (título + A corregida) | 80 % (12/15) | 100 % (12/12) | 100 % (12/12) | 83 % (10/12) |
| General | 18 % (18/100) | 94 % (17/18) | 94 % (17/18) | 67 % (12/18) |

Todas las cifras de la tabla son [INTERPRETACIÓN]. En el payoff del objetivo, Lorena y Gabriela (S08) se van en el bloque técnico aun con la corrección 3.

→ **Sigue sin pasar, y solo por el clic.** El montaje ya cumple el 30 s y el 60 s. El clic tiene un techo en este tablero (80 % con la recreación, 87 % con la foto real de Commons) que no se rompe sin la imagen real del fuego o de la evacuación, que no podemos usar.
- No cambio el criterio. La decisión de fondo es de Christian: aceptar el techo del clic para este tema o mantener el vídeo parado (D-082/D-083).

## 9. Siguiente paso concreto
1. **Chat de Aviación:** correcciones 1, 2, 4 y 5 (coste bajo, sin tocar la voz) y la 3 (un corte de voz en montaje).
2. **Operaciones:** si se desbloquea Commons, la foto real pasa a la A (87 % [INTERPRETACIÓN]) y la ventanilla corregida a la B.
3. **Christian:** decidir si el vídeo puede salir con el clic en el techo (80-87 % [INTERPRETACIÓN]) o se queda parado; el resto del criterio ya se cumple.
4. Comprobar en el MP4 los rótulos del 0:00-0:06 y el `RWY2` a 1080p.
