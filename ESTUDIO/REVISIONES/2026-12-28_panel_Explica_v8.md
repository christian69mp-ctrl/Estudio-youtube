# Panel de 100 espectadores simulado · Jager Explica · aviones · animática v8 · 28/12/2026

Canal: Jager Explica | Proyecto: 2026-12-28_aviones-linea-recta | Fase: animática v8 (voz sin grabar) · prueba D-ESTUDIO-082

> **Todo este documento es [INTERPRETACIÓN].** Es el juicio de un evaluador independiente (Claude) sobre 100 perfiles inventados. No es una medición ni un dato de YouTube. Uso los mismos perfiles, el mismo método y el mismo tablero que en los paneles v4, v6 y v7, para que las cifras se puedan comparar. En el público objetivo pulsan 13 personas, así que **cada persona mueve unos 7-8 puntos** en el 30 s, el 60 s y el 5:28. Sirve para ordenar arreglos, no para prometer resultados (CLAUDE.md §1). No he usado vidIQ, ElevenLabs ni Gemini (D-080/081).

## 0. Resumen

Paquete evaluado: **P1**, «De Madrid a Tokio, lo más corto es por el círculo polar», con la miniatura `MINIATURAS/A_mas1831km_polar.jpg` (el mismo de la v7).

| Público | Clic | Sigue a los 30 s | Sigue a los 60 s | Sigue hasta la explicación (5:28) |
|---|---|---|---|---|
| **Objetivo** (S01, S02, S03 y S09 = 20 personas) | **65 %** (13/20) [INTERPRETACIÓN] | **92 %** (12/13) [INTERPRETACIÓN] | **92 %** (12/13) [INTERPRETACIÓN] | **77 %** (10/13) [INTERPRETACIÓN] |
| **General** (100) | **23 %** (23/100) [INTERPRETACIÓN] | **91 %** (21/23) [INTERPRETACIÓN] | **91 %** (21/23) [INTERPRETACIÓN] | **74 %** (17/23) [INTERPRETACIÓN] |

El clic se calcula sobre el segmento. El 30 s, el 60 s y el 5:28 se calculan sobre quienes pulsan.

**Veredicto D-ESTUDIO-082 (más del 90 % en las tres medidas del público objetivo): NO PASA. La retención pasa; el clic no.**
- **Clic, 65 % ✗.** El paquete es el mismo de la v7. Ningún retoque de título o miniatura lo lleva al 90 % (§2).
- **30 s, 92 % ✓.** Pasa por una sola persona. El 0:00-0:30 es igual que en la v7.
- **60 s, 92 % ✓.** Pasa por una sola persona. La regla ya no se queda quieta en el 0:54 y Álex se queda.

**Lo que hay que vigilar:** la v8 arregla el 1:37-1:50, pero **crea un tramo nuevo de 12,5 s casi quietos entre el 2:03,5 y el 2:16**. Antes ese tramo tenía movimiento gracias al globo que se desenrollaba, y la v8 lo ha quitado. Por ahí se va Carla (§3). No afecta al veredicto, porque es después del 60 s, pero sí al 5:28.

## 1. Comparación con la v4, la v6 y la v7 (P1 en la v7 y la v8)

| Medida | v4 obj. | v6 obj. | v7 obj. | **v8 obj.** | v4 gen. | v6 gen. | v7 gen. | **v8 gen.** |
|---|---|---|---|---|---|---|---|---|
| Clic | 55 % (11/20) | 60 % (12/20) | 65 % (13/20) | **65 %** (13/20) | 19 % | 22 % | 23 % | **23 %** |
| 30 s | 91 % (10/11) | 92 % (11/12) | 92 % (12/13) | **92 %** (12/13) | 89 % | 91 % | 91 % | **91 %** |
| 60 s | 73 % (8/11) | 83 % (10/12) | 85 % (11/13) | **92 %** (12/13) | 74 % | 86 % | 87 % | **91 %** |
| Hasta 5:28 | no se midió | 58 % (7/12) | 69 % (9/13) | **77 %** (10/13) | no se midió | 59 % | 70 % | **74 %** |

Todas las cifras de la tabla son [INTERPRETACIÓN]. Por primera vez el 30 s y el 60 s del objetivo superan a la vez el 90 %, aunque cada uno con una sola persona de margen.

### Las 5 correcciones del panel v7, comprobadas una a una [INTERPRETACIÓN]

Lo he comprobado en las tres hojas, en fotogramas propios, con `freezedetect` y midiendo el movimiento entre fotogramas (diferencia media de luminancia, a 2 fps).

| # (v7) | Corrección | Estado en la v8 | Prueba |
|---|---|---|---|
| 1 | 0:54,8-0:58,2 · la regla quieta | **Resuelta.** El rotulador traza hasta ≈0:55,5 y la cámara empuja hasta «RUMBO FIJO» (0:58). | `freezedetect` ya no encuentra nada entre el 0:23 y el 1:00,8. En la v7 había un plano quieto de 4,1 s en el 0:54. |
| 2 | Paquete P1 con la miniatura polar | **Aplicada.** | Es el mismo paquete. |
| 3 | 3:17-3:25 · Groenlandia quieta 7,9 s | **Resuelta.** Ahora hay un cambio de plano cada 2-4 s: Groenlandia real desde el transbordador (3:07), África desde el Apolo 17 (3:11), «ÁFRICA = 13,8 × GROENLANDIA» (3:13), los chips EE. UU./China/India (3:15), «+ UNAS 15 ESPAÑAS» sobre la península desde la ISS (3:21), Rusia ×2,5 y Barnaúl (3:25-3:33), y Groenlandia que encoge (3:37). | El plano quieto del 3:17 (7,9 s) desaparece de `freezedetect`. |
| 4 | 4:31-4:38 · ciudad nocturna oscura | **Resuelta en lo que importa.** Dura unos 3 s (4:31-4:34) y después viene el globo con las rutas. | La luminancia sigue en 46-52 sobre 255, pero 3 s no echan a nadie. Siguen los pósits «¿Por qué en 1569?» y «Ecuador y meridiano» encima, porque es un plano de stock y no de la NASA. Es un fallo leve. |
| 5 | 1:37,6-1:50,6 · el hilo casi quieto | **Resuelta en parte, pero con dos efectos secundarios.** El tramo del 1:42,5 al 1:50,5 (escena `viaje`) tiene mucho movimiento: unos 20-25 de diferencia por fotograma, frente a menos de 1 en la v7. Sin embargo: (a) el globo dibujado del 1:51 **repite el mismo clip** que el del 1:37 (§4); (b) al quitar el globo a medio desenrollar, el tramo del 2:03,5 al 2:16 se queda sin movimiento (§3). Tampoco se marca dónde cruza la curva el círculo polar, que es la imagen de la miniatura. | Diferencia por fotograma en el 2:03,5-2:16: entre 0,00 y 0,13, salvo en los dos cortes. En la v7, en ese mismo tramo, el desenrollado daba 12-47. |

**Lo que la v8 trajo además y funciona** [INTERPRETACIÓN]:
- **El antípoda (2:28) empieza con el globo iluminado.** Ya no hay pantalla negra.
- **El tubo del 6:49 va frase a frase.** El plano quieto de 10,9 s se queda en 4,5 s (6:50,9). Está fuera de las medidas del panel.

## 2. Clic

Tablero: `ESTUDIO/REFERENCIAS_TANDA2/Explica_aviones_mapas.md` y `.jpg` (12 vídeos: Bright Side 28,2 M, ¿Y si? 11,7 M, Eze Martínez 2,69 M, GENIAL 661 K…). [HECHO] según ese archivo.

Como el título y la miniatura son los mismos de la v7, pulsan las mismas personas [INTERPRETACIÓN]:
- **S01:** Lucía, Hugo, Carla e Izan (4).
- **S02:** Santiago y Brian (2).
- **S03:** Dani, Álex y Rubén (3).
- **S09:** Andrés, Julia, Martín y Diego (4).

Son **13 de 20 (65 %)** en el objetivo. Del resto pulsan Toni, Marta (S08), Gabriela, Pablo, Marta (S10), Fernando, Manuel, Adrián, Camila y Jorge (10), así que en el general son **23 de 100 (23 %)**.

**Con este tema, el clic no llega al 90 % con ningún retoque de título o miniatura.** Es la conclusión de los cuatro paneles. Compite con vídeos de 28 M y 11,7 M que hacen la misma pregunta, y las 7 personas del objetivo que no pulsan dicen «otro de mapas» o «círculo máximo, ya lo sé», no «no lo entiendo». Si el 90 % se aplica tal cual al clic, lo que hay que decidir es si se mantiene el tema o se cambia el criterio para este vídeo. Esa decisión es de Christian y no la toma este panel.

Sigue abierto el riesgo de veracidad del avión sobre la curva amarilla (desde 2022 los vuelos reales evitan Rusia). Está apuntado en TITULOS_Y_MINIATURAS.md, y el vídeo lo aclara en el 1:30 con «HOY, ESTOS VUELOS RODEAN RUSIA (DESDE 2022)».

## 3. Dónde abandona la gente (P1, quienes pulsan)

| Tramo | Objetivo (de 13) | General (de 23) | Quién se va, cuándo y por qué [INTERPRETACIÓN] |
|---|---|---|---|
| 0:00-0:30 | **12 siguen (92 %)** | 21 (91 %) | **Izan (S01), en el 0:27:** las manos con el móvil (0:26) y después el grabado de 1569 durante unos 4 s (0:27-0:30). No cambia desde la v6. En el general se va también **Toni (S07), en el 0:24:** la ruta polar ya la conocía. |
| 0:30-0:60 | **12 siguen (92 %)** | **21 (91 %)** | **No se va nadie.** Álex (S03) se queda: la regla traza y la cámara empuja hasta «RUMBO FIJO». Queda un plano quieto de 2,5 s en el 1:00,8, que está justo en el límite. |
| 1:00-2:30 | 11 siguen | 19 | **Carla (S01), en el 2:14:** del 2:03,5 al 2:16 ve tres planos casi quietos seguidos. Primero el globo NASA con las dos líneas (2:03,5-2:05,5), luego el mapa plano (2:05,5-2:08,5) y después el globo con el hilo verde, que tarda en dibujarse y se queda quieto hasta el 2:16. Son 12,5 s sin movimiento. Es el mismo tipo de tramo que la echaba en la v6 (10,9 s en el 2:15). La regla que se mueve llega en el 2:16, tarde para ella. En el general se va también **Jorge (S18), en el 2:12**, por lo mismo: es el perfil que se iba con los planos quietos de la v6. **Dani (S03) aguanta**, aunque el globo repetido del 1:51 es su punto de riesgo (§4). |
| 2:30-4:00 | 10 siguen | 17 | **Santiago (S02), en el 3:16:** «en África caben EE. UU., China y la India», con los chips sobre la foto del Apolo 17. Ya lo vio en ¿Y si?, y lo de «15 Españas» (3:21) no va con él. En el general se va también **Adrián (S14), en el 3:16**, por lo mismo. **Rubén (S03) ya no se va:** con el cambio de plano cada 2-4 s llega al 3:21, y «+ UNAS 15 ESPAÑAS» sobre la foto real de la península es un dato que no había visto. |
| 4:00-5:28 | **10 siguen (77 %)** | **17 (74 %)** | **No se va nadie.** **Camila (S17) se queda:** la ventanilla nocturna dura 3 s y después viene el globo con las rutas. La apuesta y lo de Buenos Aires (+13 km) sostienen el tramo. |

Llegan al 5:28 en el objetivo: Lucía, Hugo, Brian, Dani, Álex, Rubén, Andrés, Julia, Martín y Diego. En el general, además: Marta (S08), Gabriela, Pablo, Marta (S10), Fernando, Manuel y Camila.

## 4. El globo dibujado repetido en el 1:37 y el 1:51: ¿cansa?

**Respuesta: cansa poco, y es porque el segundo plano es literalmente el primero repetido. Ahora no echa a nadie, pero con la voz real es el siguiente punto de riesgo.** [INTERPRETACIÓN]

Lo que se ve (fotogramas a 1 fps y diferencia por fotograma a 2 fps):
- **1:37,5-1:42,5 (5 s):** globo dibujado que gira despacio, con la curva amarilla. La diferencia entre fotogramas va de 1,3 a 4,2.
- **1:42,5-1:50,5 (8 s):** globo NASA con el hilo recorriendo su camino, en tres cortes. La diferencia sube a 19-26: es el tramo con más movimiento del primer tercio.
- **1:50,5-1:57 (6,5 s):** vuelve el globo dibujado, **con el mismo encuadre, la misma curva y el mismo giro desde el principio**. La serie de diferencias (1,27 · 2,39 · 3,31 · 3,75…) calca la del 1:37,5 (1,31 · 2,36 · 3,26 · 3,59…). Es el mismo clip.
- **1:57-2:02 (5 s):** se dibuja el anillo de «CÍRCULO MÁXIMO» y luego el ecuador. Aquí vuelve a pasar algo.

Por qué no echa a nadie: entre las dos apariciones hay 8 s de mucho movimiento, y el 1:51 es un plano que gira, no está quieto (`freezedetect` no lo marca). Por qué sí cansa: durante 6,5 s el espectador ve algo que ya vio hace 9 s, sin información nueva hasta el 1:57. Para S03, que mira a las 23:00 y se fue aquí en la v6 (Dani), es un «esto ya lo he visto» dentro del propio vídeo. Si la voz real alarga la frase «El hilo tenso siempre busca el camino más corto…», ese tramo crece.

Arreglo: corrección 2 del §5.

## 5. Correcciones, por orden de impacto (máximo 5)

1. **2:03,5-2:16 · 12,5 s casi quietos (5:28; protege el 60 s si la voz real desplaza el tramo).** Corresponde a «Ese hilo es la línea recta de verdad / Y en un mapa plano sale curvado / Prueba ahora otra cosa…».
   - Que el globo NASA con las dos líneas gire o que la cámara se acerque (2:03,5-2:05,5).
   - Que la cámara empuje despacio sobre el mapa plano (2:05,5-2:08,5).
   - Que el hilo verde se dibuje al ritmo de la voz: el meridiano con «justo hacia el sur» y el ecuador con «sobre el propio ecuador». Ahora se queda quieto del 2:11 al 2:16, y como mucho debería estarlo 1 s.
   - Regla para todo el tramo: ningún plano quieto de más de 2,5 s, como se pidió en la v6.
   
   [INTERPRETACIÓN] Recupera a Carla, y a Jorge en el general: **el 5:28 del objetivo pasa del 77 % al 85 %** y el del general, del 74 % al 83 %.
2. **1:50,5-1:57 · el globo dibujado repetido.** No hay que volver a poner el clip desde el principio.
   - Que el plano del 1:51 empiece donde terminó el del 1:42 (con el globo ya girado hacia el Pacífico) y que el anillo blanco empiece a dibujarse en el primer segundo.
   - Otra opción: quitar el globo dibujado del 1:37 y dejar «Pon un extremo en Madrid… tensa el hilo» sobre el globo real del 1:30, para que el dibujado aparezca una sola vez.
   - Aprovechar para marcar, con «Mira por dónde pasa», dónde cruza la curva el círculo polar. Es la imagen de la miniatura y todavía no sale en el vídeo.
   
   [INTERPRETACIÓN] No recupera a nadie, pero protege a Dani y a S03 cuando entre la voz real.
3. **0:26-0:30 · las manos con el móvil y 1569 quieto 4 s (30 s).** Es el único abandono del objetivo antes del 30 s, y la v8 no lo ha tocado. El grabado no debería estar quieto más de 2 s: hay que acercarse a un detalle (Groenlandia enorme en el grabado) o dibujar encima la curva Madrid-Tokio. [INTERPRETACIÓN] Si Izan se queda, **el 30 s del objetivo pasa del 92 % al 100 %** y deja de colgar de una sola persona.
4. **Antes del 0:00 · el clic (65 %).** Se mantiene P1 con la miniatura polar, que es la combinación que más clic da sin ambigüedad. No hay retoque de paquete que llegue al 90 %. Christian tiene que decidir si mantiene el tema o fija otro criterio para el clic de este vídeo.
5. **3:13-3:19 · «ÁFRICA = 13,8 × GROENLANDIA» y EE. UU./China/India.** Es justo lo que ya contó ¿Y si? Hay que poner primero lo que es de este canal, «+ UNAS 15 ESPAÑAS» (3:21), y dejar EE. UU./China/India en un solo plano de 1,5 s. [INTERPRETACIÓN] Impacto de 0 a 1 persona (Adrián, en el general). Santiago (S02) no vuelve, porque la referencia a España no va con él.

**Puntos menores, que no cambian ninguna medida** [INTERPRETACIÓN]:
- Los pósits sobre la ventanilla nocturna (4:31-4:34).
- El globo con las rutas quieto 4 s en el 4:35.
- El plano quieto de 2,5 s en el 1:00,8.
- Los planos quietos del 5:55-6:12 y del 7:43-8:30, que están fuera del 5:28 pero cuentan para la retención final.

## 6. Estimación tras aplicar las correcciones 1-3 (objetivo)

[INTERPRETACIÓN] Clic 65 % · 30 s 100 % (13/13) · 60 s 100 % (13/13) · hasta el 5:28 ≈ 92 % (12/13).
- La retención pasaría con margen.
- **Seguiría sin pasar, por el clic.**
- Hay que confirmarlo con la voz real.

## 7. Material y método

- **Animática:** `SALIDA/ANIMATICA_GUIA_v8_540p.mp4` (10:45,3, 960×540, voz sin grabar; la frase guía va como rótulo «GUÍA n»).
- **Hojas:** `SALIDA/HOJA_v8_0-75s_1fps.jpg`, `HOJA_v8_1m30-2m30_1fps.jpg` y `HOJA_v8_cada15s.jpg`.
- **Fotogramas propios** (en el scratchpad, no en el repositorio):
  - 0:50-1:06 a 2 fps.
  - 1:36-2:08 a 1 fps.
  - 2:02-2:26 a 1,5 fps.
  - 2:28-2:34 a 1 fps.
  - 2:55-3:59 a 0,5 fps.
  - 4:26-4:42 a 1 fps.
- **Planos quietos:** `freezedetect` de ffmpeg (umbral 0,002, al menos 2,5 s, sin la banda del rótulo), en la v7 y en la v8.
  - **Desaparecen:** 0:54,1 (4,1 s), 1:37,6 (5,1 s), 1:44,7 (5,9 s), 2:16,3 (4,1 s), 3:17,0 (7,9 s), 7:14,6 (5,5 s) y 8:10,5 (5,8 s).
  - **Se acortan:** 6:49,3 (10,9 s), que pasa a 6:50,9 (4,5 s).
  - **Se alargan:** 8:04,4, que pasa de 3,0 s a 5,8 s.
  - **Aparecen o crecen:** 2:03,1 (2,6 s), 2:05,7 (2,9 s), 2:08,6 (de 3,3 s a 7,4 s), 4:35,3 (4,0 s), 7:11,4 (4,2 s) y 10:11,8 (3,2 s).
  - **Siguen igual:** 0:02,7, 0:20,3, 1:00,8, 1:06,4, 1:12,5, 2:23,0 y 3:02,2.
- **Movimiento:** diferencia media de luminancia entre fotogramas seguidos (`tblend=difference` + `signalstats`, a 2 fps), del 1:36 al 2:02 en la v8 y del 2:02 al 2:28 en la v7 y la v8.
- **Luminancia** de la ventanilla nocturna (4:31-4:34): 46-52 sobre 255.
- **Cambios evaluados:** FICHA §«v8 de la animática» y §«Preparado para la v8».
- **Perfiles:** los 100 de `2026-12-28_panel_espectadores.md` §2, en el feed de inicio o en sugeridos del móvil, junto al tablero de la competencia.

## 8. Límites

- **Voz sin grabar.** Los tiempos del 0:26-1:05, del 1:37-2:20 y del 5:28 cambiarán con la voz real. Hay que repetir el panel con ella.
- **Margen mínimo.** El 30 s y el 60 s pasan con una persona de margen (92 % = 12/13). Basta con que una persona más se vaya para que no pasen.
- **Calidad de imagen.** A 540p no se pueden juzgar ni la nitidez ni la fluidez finales.
- **Tamaño del panel.** Es simulado: 20 personas en el objetivo y 13 que pulsan. No es una predicción del CTR ni de la retención de YouTube Studio.
