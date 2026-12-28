# Panel de 100 espectadores simulado · Historias Prohibidas · Helena Jubany · MONTAJE v4 · 28/12/2026

Canal: Historias Prohibidas | Proyecto: 2026-12-28_jubany-juicio | Fase: montaje v4 sobre pista guía · prueba D-ESTUDIO-082

> **Todo este documento es [INTERPRETACIÓN]**: un juicio de Claude sobre los mismos 100 perfiles inventados del panel anterior, no una medición ni un dato de YouTube. En el público objetivo, cada persona mueve unos 7-8 puntos sobre quienes pulsan. Sirve para ordenar arreglos, no para prometer resultados.

## 0. Resumen

| Público | Clic | 30 s | 60 s | 3 min | Revelación (6:08 voz · 5:27 en la hoja) |
|---|---|---|---|---|---|
| **Objetivo** (S03, S05, S06, S19 = 20) | **65 %** (13/20) | **92 %** (12/13) | **85 %** (11/13) | 77 % (10/13) | **62 %** (8/13) |
| **General** (100) | 19 % (19/100) | 89 % (17/19) | 79 % (15/19) | 63 % (12/19) | 53 % (10/19) |

Todas las cifras: [INTERPRETACIÓN]. Clic sobre el segmento; el resto, sobre quienes pulsan (mismo método que el panel anterior).

**Veredicto D-ESTUDIO-082 (> 90 % en clic, 30 s y 60 s del público objetivo): NO PASA.**
- Clic 65 % ✗ (el paquete sigue sin cara; la miniatura «ADN: ¿BASTA?» está descrita, no generada).
- 30 s 92 % ✓ (margen de 1 persona).
- 60 s 85 % ✗.

## 1. Material revisado y límites

- `MONTAJE/hoja_montaje_v4_a.jpg` y `_b.jpg` (commit `f032f56`): 1 fotograma cada 3 s, de 0:00 a 10:06. **No hay MP4** en `MONTAJE/` (el render completo espera a la voz real: `montar_jubany.py` → «pendiente de la voz real»). Se juzga el ritmo con fotogramas cada 3 s: lo que pasa entre dos fotogramas no se ve.
- **Tiempos:** la hoja va sobre la pista guía muda (`AUDIO/guia/tiempos_guia.json`, 16,64 caracteres/s): voz 10:03 + cartelas. La revelación («coincidencias con S.L.») cae en el **5:21 de la voz guía / 5:27 de la hoja**; en `GUION.md` (2,45 palabras/s) está en el **6:08**. [INTERPRETACIÓN] Con la voz real los minutos se estiran ~12 %: los minutos de este informe son los de la hoja, con el equivalente aproximado de la voz entre paréntesis.
- `GUION.md` vigente; `FICHA.md` §17: miniatura «ADN: ¿BASTA?» y título «Juicio por Helena Jubany: lo que su jersey NO puede probar».
- Fotograma 1 **provisional** (dibujo del jersey con «PROVISIONAL · AQUÍ VA LA IMAGEN…»): no se penaliza; se asume que la imagen de Christian casará con la miniatura.
- Voz = pista guía: no se juzga la interpretación, solo el reparto de imagen sobre la frase.

## 2. Imagen: ¿sostiene, tiene variedad, parece de estudio?

[INTERPRETACIÓN] sobre los ~200 fotogramas de la hoja.

**Lo que funciona**
- **0:00-0:30:** cambio visual cada ≤3 s y 9 imágenes distintas (jersey, patio, «2027 +26 AÑOS», nota, árbol del cromosoma Y, fachada). Es el mejor tramo de la serie y sostiene el 30 s.
- **0:31-0:56:** ya no hay parada: logo sin pausa, presunción en ficha «PERSONA ACUSADA · SIN SENTENCIA» de 4 s, y entran las botellas a 0:48. Es la causa de que el 60 s pase de 82 a 85 %.
- **Piezas propias con identidad:** notas manuscritas, fichas «SIN IMAGEN», carpeta con sello («SUICIDIO» tachado, «ARCHIVO PROVISIONAL», «REABIERTO · FEB 2023», «DENEGADO»), árbol del cromosoma Y, «PRUEBA / NO PRUEBA» (5:51), cadena de custodia (8:03-8:06), transferencia indirecta (8:09-8:18), calendario «26» (8:57-9:00), cita tecleada con fuente (8:54). Esto ya no parece plantilla.
- Paleta y textura coherentes (papel, sepia, lacre); rótulos tecleados legibles.

**Lo que suena a plantilla**
- **El minuto de la revelación (5:09-6:27):** ~16 de 27 fotogramas son el mismo recurso: microscopio o laboratorio de banco detrás de una tarjeta de papel con 2-3 palabras («HAPLOTIPO Y», «LO QUE PRUEBA», «PRÓXIMO A LA CERTEZA», «NO IDENTIFICA», «SIN CONTACTO DECLARADO», «EN EL LUGAR»). Justo donde el vídeo paga su promesa, la imagen se vuelve una diapositiva repetida.
- **Recursos reciclados:** fachada a línea ~14 veces (0:24-0:27, 6:54-6:57, 7:09, 7:39-7:45, 8:24-8:27, 9:09-9:12); manos de laboratorio (1:39-1:42, 2:57, 4:39-4:46, 6:15-6:18); manos en archivo (1:36, 2:51, 4:12-4:15, 8:00); máquina de escribir (3:36-3:39, 4:06-4:09, 4:48, 7:48-7:51); disco duro (3:06-3:12 y 9:03-9:06, este último con «20·09 – 15·10·2027», que no casa con la imagen).
- **Títulos cortados por el zoom:** el encuadre del movimiento corta el título de arriba en 0:21, 0:27, 4:36, 7:42, 8:06, 8:18 y 9:12. Parece un error de render.
- **Fotogramas muertos:** 0:18 (papel casi vacío), 1:12 (nota en blanco), 3:57 (tarjeta vacía), 7:18 (mapa sin nada), 9:18 (nota en blanco). La animación de tecleo deja 1-3 s sin información.
- **Tramos de una sola idea:** carpeta «PENDIENTE DE JURADO» 4:18-4:27 (4 fotogramas); «JUNIO · 2026» sobre calles nocturnas 9:39-9:51 (5 fotogramas, ~12 s).

## 3. Comprobaciones de norma

| Norma | Resultado | Dónde |
|---|---|---|
| Sin caras reales | ✓ No se ve ninguna cara. Solo manos y, en 8:48, siluetas lejanas de transeúntes sin rasgos. | — |
| Nada insinúa culpabilidad | ⚠ La ficha de S.L. siempre dice «ÚNICO ACUSADO · SIN SENTENCIA» ✓. Pero **8:42-8:48** pone «TESIS DE LA ACUSACIÓN» sobre una calle de noche con siluetas: evoca «alguien en la calle aquella noche». Además, 6:30-6:39: la ficha de S.L. funde con el jersey y su círculo del frotis; es lo que dice la voz (coincidencias), aceptable, pero no se debe alargar. | Corr. 2 |
| Recreaciones etiquetadas | ⚠ Casi todas llevan marca en la esquina («RECREACIÓN · ESQUEMA», «FACHADA GENÉRICA · NO ES EL EDIFICIO REAL», «TEXTO LITERAL DE LA PRENSA»). **Sin etiqueta:** 0:06 («SABADELL · 2001»), 1:54-1:57 («02·12·2001»), 1:06 («09·10·2001»), 8:45-8:48. | Corr. 1-2 |
| Lugares que se confundan con los reales | ✗ **0:06 y 1:54-1:57**: patio interior de edificio fotografiado desde abajo, real, rotulado «SABADELL · 2001» y «02·12·2001» (la fecha en que la encontraron en un patio interior de Sabadell). Se lee como el lugar real. En 2:00 la misma toma sí lleva «LA AZOTEA · IMAGEN ILUSTRATIVA». 1:06: calle de noche real con «09·10·2001» (el zumo se lo bebió en el trabajo). Los mapas OSM son reales y correctos; las fachadas son dibujos rotulados como genéricos ✓. | Corr. 1 |

## 4. Segmento por segmento (paquete §17)

Leyenda: personas de 5 que pulsan / siguen a los 30 s / 60 s / 3 min / llegan a la revelación. [INTERPRETACIÓN]

| Seg. | Clic | 30 s | 60 s | 3 min | Revel. | Por qué |
|---|---|---|---|---|---|---|
| **S03** Jóvenes ES, prisa | 2 | 1 | 1 | 1 | 0 | Aitana se va en 0:18 (papel casi vacío tras el «2027»: «se ha parado»). Paula aguanta el primer minuto (ya sin logo parado), se va en 3:00-3:15 (tarjeta «EL MURO» + disco duro + «MÁS ANÓNIMOS»: «es todo papel»). |
| **S05** True crime ES | 5 | 5 | 5 | 4 | 4 | «ADN: ¿BASTA?» + «Juicio» recupera a Iván. Noelia se va en 2:40 («esto ya me lo sé»); con la imagen no cambia. Sergio comenta: «el minuto del ADN es todo microscopio con cartelito». |
| **S06** True crime AM | 3 | 3 | 2 | 2 | 1 | Entra Andrea por «Juicio». Sofía se va hacia 0:57-1:03: tres fotogramas del mismo mapa con «27 AÑOS · BIBLI…». Marisol se pierde en 4:12-4:30 (archivo + cuatro veces «PENDIENTE DE JURADO»). |
| **S19** Mayores ES | 3 | 3 | 3 | 3 | 3 | Pacientes; las fichas con iniciales les ayudan («así sé quién es quién»). |
| **Objetivo** | **13** | **12** | **11** | **10** | **8** | |
| S10 Escépticos | 2 | 2 | 2 | 2 | 1 | |
| S09 Ciencia | 1 | 1 | 1 | 0 | 0 | Entra por «ADN»; se va en 2:15-2:45 (pasado de los sospechosos, «¿y el ADN?»). |
| S11 Historia | 1 | 1 | 1 | 1 | 1 | |
| S14 Misterio | 1 | 0 | – | – | – | Se va en 0:21: árbol genético «parece clase». |
| S20 Salud | 1 | 1 | 1 | 1 | 1 | |
| Resto (S01-02, S04, S07-08, S12-13, S15-18) | 0 | – | – | – | – | Sin cara ni titular de detención. |
| **General** | **19** | **17** | **15** | **12** | **10** | (2 de los 4 que caen entre 3:00 y la revelación son de fuera del objetivo.) |

## 5. Comparación con el panel anterior (`2026-12-28_panel_HP_final.md`, guion final)

| Público objetivo | Panel guion final | Estimación tras correcciones (ese panel) | **Montaje v4** |
|---|---|---|---|
| Clic | 55 % | 70 % | **65 %** |
| 30 s | 91 % | 93 % | **92 %** |
| 60 s | 82 % | 86 % | **85 %** |
| 3 min | 73 % | 71 % | **77 %** |
| Revelación | 55 % (6:13) | 57 % | **62 %** (6:08) |

[INTERPRETACIÓN]
- El clic sube 10 puntos con «Juicio» + «ADN: ¿BASTA?», 5 menos de lo estimado: la miniatura sigue sin generarse y el tablero sigue lleno de caras.
- El 60 s mejora 3 puntos: el arreglo 0:31-0:56 se nota en imagen. Queda corto de 90 % por fotogramas vacíos y repeticiones del minuto 1, no por el guion.
- 3 min y revelación mejoran: las fichas de iniciales y los sellos de carpeta resuelven el «quién es quién» que perdía a S06 y S19.
- Lo que más frena ahora es la imagen del tramo técnico (5:09-6:27), no el texto.

## 6. Abandonos por tramo (público objetivo, 13 que pulsan) [INTERPRETACIÓN]

| Tramo (hoja · ≈ voz real) | Se van | Causa visual |
|---|---|---|
| 0:00-0:30 | 1 (S03) | Fotograma casi vacío en 0:18 |
| 0:30-1:00 | 1 (S06) | Mismo mapa tres fotogramas (0:57-1:03) |
| 1:00-3:00 | 0 | Notas, botellas, coche, «SOMNÍFEROS», carpeta: el tramo con más variedad |
| 3:00-4:30 (≈3:20-5:00) | 2 (S03, S06) | Tarjetas de papel + disco duro + «PENDIENTE DE JURADO» ×4 |
| 4:30-5:27 (≈5:00-6:08) | 1 (S05, Noelia, decidido en 2:40 por contenido; cae aquí) | Laboratorio de banco repetido |
| **Llegan a la revelación** | **8 de 13 (62 %)** | |

## 7. Correcciones (máximo 5, por impacto)

1. **0:06 y 1:54-1:57 (≈0:07 y ≈2:08 en voz) · lugares confundibles · obligatoria.** El patio fotografiado con «SABADELL · 2001» y «02·12·2001» se lee como el patio real. Cambiar por el dibujo a línea de un patio (mismo estilo que las fachadas) con «RECREACIÓN · NO ES EL LUGAR REAL», o, si se mantiene la foto, rótulo «IMAGEN ILUSTRATIVA» y fuera la fecha del rótulo de esa imagen. Igual en 1:06: calle nocturna con «09·10·2001» → nota del zumo o botella (lo que dice la voz).
2. **8:42-8:48 (≈9:45) · presunción · obligatoria.** Fuera «TESIS DE LA ACUSACIÓN» sobre calle de noche con siluetas. Pieza propia simétrica a la de la defensa (8:03-8:18): carpeta «CASO JUBANY» con dos columnas «ACUSACIÓN / DEFENSA», sin personas y con «SIN SENTENCIA».
3. **5:09-6:27 (≈5:45-7:15) · el minuto de la revelación · retención y «estudio».** Máximo 1 de cada 3 fotogramas puede ser «banco + tarjeta». Sustituir el resto por piezas propias que ya existen o casi: barras de «COINCIDENCIAS» animándose (5:27), árbol del Y encendiendo la línea de varones (5:15-5:24, ya hecho), jersey con el círculo (6:06-6:12), «PRUEBA / NO PRUEBA» (5:51), y una lista tecleada que tacha «IDENTIFICA» → «NO IDENTIFICA». Es la corrección con más efecto en revelación y en comentarios.
4. **0:21, 0:27, 4:36, 7:42, 8:06, 8:18, 9:12 · títulos cortados.** Limitar el zoom para que el título quede dentro del área segura (o bajar el título 60-80 px). Coste bajo, quita la sensación de error.
5. **0:18, 0:57-1:03, 1:12, 3:57, 4:18-4:27, 9:18, 9:39-9:51 · huecos y repeticiones.** El tecleo empieza con el texto ya a medias (nunca papel vacío > 1 s); en 0:57-1:03 un solo mapa y luego una ficha «27 AÑOS · BIBLIOTECARIA · UES»; «PENDIENTE DE JURADO» una vez y luego otra imagen; «JUNIO · 2026» ≤ 4 s. Además, 9:03-9:06: quitar el disco duro bajo «20·09 – 15·10·2027» (fechas del juicio → calendario o carpeta).

## 8. Estimación tras las 5 correcciones [INTERPRETACIÓN]

| Público objetivo | Clic | 30 s | 60 s | Revelación |
|---|---|---|---|---|
| Con las 5 | 65 % (sin cambios: no tocan el paquete) | 92-100 % | 92 % (12/13) | 69-77 % |

- El montaje puede llegar a pasar el **30 s y el 60 s**. El **clic no**: depende de la miniatura generada y de la decisión, ya planteada a Christian, de si el 90 % de clic se exige igual a un paquete sin caras frente a un tablero con 10 de 12 caras **[PENDIENTE]**.
- Al llegar la voz real hay que repetir el panel sobre el MP4: con ~12 % más de duración, los tramos repetidos pesarán más.

## 9. Siguiente paso concreto
1. Chat de HP: aplicar correcciones 1 y 2 (norma) antes de cualquier otra cosa; después 3-5 → hoja v5.
2. Generar la miniatura «ADN: ¿BASTA?» (o recibir la imagen de Christian para el fotograma 1) y repetir solo el clic.
3. Con la voz (cuando Christian dé el OK), render MP4 y panel final sobre vídeo.
