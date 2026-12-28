# 06 · Fase 4 · Guion sonoro y auditoría de SFX · Shapira

Tiempos estimados sin voz. Con la locución se recalculan, y la auditoría definitiva sale del montaje (`AUDITORIA_SFX.md`).

## Capas

- **Voz:** Rodrigo (ElevenLabs, eleven_v4). Presente narrativo y tono de archivo, sin dramatizar. Pausas `[pause]` antes de cada sello y de cada revelación. Cifras y fechas escritas en letra en el texto de la voz.
- **Música:** propia (sintetizada en `musica.py`), un tema por capítulo y una variación cada 60 s. Se aparta bajo la voz (unos −8 dB, sin bombeo) y cae a casi cero en cada silencio marcado.
- **SFX:** un banco propio (whoosh, impacto, golpe inverso, riser, braam, foley de papel, viento…). Regla de variedad: el mismo archivo con ≥ 90 s de separación y ≤ 3 usos, y al menos el 50 % de los cortes en seco.
- **Marca:** sintonía del logo tras el gancho. En cada carpeta de capítulo, un stinger de 0,7 s con sonido distinto cada vez (11 variantes) y el gran logo final con braam.
- **Sellos:** el golpe suena cuando el sello toca el papel (+0,27 s), no al empezar el plano.

## Música por capítulo

| capítulo | inicio | tema | intención |
|---|---|---|---|
| PROLOGO | 0:00 | 50 | Re frigio, dron y pulso: intriga |
| CAP1 | 0:45 | 45 | La menor, pad y arpa: retrato del vendedor |
| CAP2 | 1:42 | 41 | Fa mayor, campana: el hallazgo |
| CAP3 | 2:44 | 52 | Mi frigio, susurro: el texto sagrado (respeto) |
| CAP4 | 3:44 | 48 | Do menor, ostinato: el juicio de 1883 |
| CAP5 | 5:08 | 43 | Sol menor, SOLO pad muy bajo: la caída. En la frase de la muerte, silencio |
| CAP6 | 5:53 | 47 | Si mayor, arpa: Qumrán reabre la puerta |
| CAP7 | 6:58 | 45 | La, cuerdas: el descubrimiento de 2021 |
| CAP8 | 8:00 | 46 | Si bemol menor, ostinato: los críticos |
| CAP9 | 8:50 | 52 | Mi frigio, dron: el vacío (las tiras no están) |
| CIERRE | 9:36 | 50 | Re menor → mayor: el expediente sigue abierto |

## Silencios (la música cae a casi cero)

| t | frase |
|---|---|
| 0:18 | Y pide por ellas un millón de libras. |
| 0:26 | Seis meses después, su dueño está muerto. |
| 1:28 | Y publica que son falsas. Todas. |
| 2:41 | Sello del expediente: sin resolver. |
| 3:18 | Y aparece un mandamiento que no está en ninguna Biblia: |
| 3:23 | «No odiarás a tu hermano en tu corazón: yo soy Dios, tu Dios». |
| 3:57 | Veredicto unánime: falsas. |
| 5:04 | Sello del expediente: a favor de falso. |
| 5:23 | El nueve de marzo de 1884 muere en un hotel de Rotterdam. Las fuentes lo describen como un suicidio. |
| 5:50 | Del millón… a diez libras. |
| 6:23 | De pronto, la pregunta vuelve: ¿y si sí era posible? |
| 6:51 | Sello del expediente: a favor de auténtico. O, al menos, ya no es imposible. |
| 7:56 | Sello del expediente: a favor de auténtico. |
| 8:47 | Sello del expediente: a favor de falso. |
| 8:54 | Entonces… ¿por qué no lo comprobamos y ya está? |
| 9:13 | Y después… nada. |
| 10:18 | Mientras tanto, el expediente sigue abierto. |

## Momentos sorpresa (tres por vídeo)

1. **0:18 (estimado) · el precio.** «Y pide por ellas un millón de libras»: silencio y después un impacto seco sobre la ficha de 1.000.000 £.
2. **CAP6 · Qumrán, 1947.** Riser hasta «Es exactamente la historia que nadie quiso creer a Shapira», silencio y sello A FAVOR DE AUTÉNTICO.
3. **CAP7 · los tachones de 2021.** Impacto en «tres páginas» y foley de papel en los tachones: el giro del caso.

## Tratamientos sensibles

- **Muerte de Shapira (CAP5):** sin SFX, silencio de música, fundido oscuro y un único rótulo de fechas. Sin riser ni golpe antes ni después.
- **El mandamiento (CAP3):** la cita va en silencio, sin efectos.
- **Punch (CAP5):** solo foley de papel, sin efecto cómico.

## Auditoría previa de SFX (estimada)

Cortes: 150 · con SFX: 70 (47 %) · en seco: 80 · stingers de capítulo: 9

| archivo | usos | marcas | intervalo mínimo |
|---|---|---|---|
| braam_01 | 1 | 10:26 | — |
| est_impacto_cine_01 | 1 | 0:18 | — |
| est_impacto_cine_02 | 1 | 0:22 | — |
| est_impacto_cine_03 | 1 | 1:29 | — |
| est_impacto_cine_04 | 1 | 1:38 | — |
| est_impacto_cine_05 | 1 | 2:15 | — |
| est_impacto_cine_06 | 1 | 2:41 | — |
| est_impacto_cine_07 | 1 | 3:40 | — |
| est_impacto_cine_08 | 1 | 3:57 | — |
| est_impacto_cine_09 | 1 | 4:17 | — |
| est_impacto_cine_10 | 1 | 4:50 | — |
| est_impacto_cine_11 | 1 | 5:05 | — |
| est_impacto_cine_12 | 1 | 5:50 | — |
| est_impacto_distorsion_01 | 1 | 6:09 | — |
| est_impacto_distorsion_02 | 1 | 6:23 | — |
| est_impacto_distorsion_03 | 1 | 6:52 | — |
| est_impacto_distorsion_04 | 1 | 7:14 | — |
| est_impacto_distorsion_05 | 1 | 7:56 | — |
| est_impacto_distorsion_06 | 1 | 8:18 | — |
| est_impacto_metal_01 | 1 | 8:24 | — |
| est_impacto_metal_02 | 1 | 8:31 | — |
| est_impacto_metal_03 | 1 | 8:47 | — |
| est_impacto_metal_04 | 1 | 8:59 | — |
| est_impacto_metal_05 | 1 | 10:18 | — |
| est_riser_shepard_01 | 1 | 0:11 | — |
| est_riser_shepard_02 | 1 | 0:30 | — |
| est_riser_shepard_03 | 1 | 1:11 | — |
| est_riser_shepard_04 | 1 | 1:45 | — |
| est_riser_tension_01 | 1 | 3:18 | — |
| est_riser_tension_02 | 1 | 4:13 | — |
| est_riser_tension_03 | 1 | 4:45 | — |
| est_riser_tension_04 | 1 | 6:19 | — |
| est_riser_tension_05 | 1 | 8:03 | — |
| est_riser_tension_06 | 1 | 10:03 | — |
| est_whoosh_aire_01 | 1 | 0:32 | — |
| est_whoosh_aire_02 | 1 | 0:55 | — |
| est_whoosh_aire_03 | 1 | 3:47 | — |
| est_whoosh_aire_04 | 1 | 5:56 | — |
| est_whoosh_aire_05 | 1 | 7:01 | — |
| foley_papel_01 | 2 | 0:05, 8:06 | 482 s |
| foley_papel_02 | 2 | 1:21, 9:01 | 459 s |
| foley_papel_03 | 1 | 1:50 | — |
| foley_papel_est_foley_papel_arrugar_01 | 1 | 2:17 | — |
| foley_papel_est_foley_papel_arrugar_02 | 1 | 2:22 | — |
| foley_papel_est_foley_papel_arrugar_03 | 1 | 3:00 | — |
| foley_papel_est_foley_papel_arrugar_04 | 1 | 4:32 | — |
| foley_papel_est_foley_papel_arrugar_05 | 1 | 5:12 | — |
| foley_papel_est_foley_papel_hoja_01 | 1 | 5:45 | — |
| foley_papel_est_foley_papel_hoja_02 | 1 | 6:28 | — |
| foley_papel_est_foley_papel_hoja_03 | 1 | 6:40 | — |
| foley_papel_est_foley_papel_hoja_04 | 1 | 7:03 | — |
| foley_papel_est_foley_papel_hoja_05 | 1 | 7:21 | — |
| foley_papel_est_foley_papel_hoja_06 | 1 | 7:50 | — |
| foley_viento_01 | 1 | 0:00 | — |
| foley_viento_02 | 1 | 2:05 | — |
| foley_viento_03 | 1 | 5:59 | — |
| reverse_01 | 2 | 0:41, 5:54 | 313 s |
| reverse_02 | 2 | 0:45, 6:58 | 373 s |
| reverse_03 | 2 | 1:43, 8:01 | 378 s |
| reverse_04 | 2 | 2:45, 8:51 | 366 s |
| reverse_05 | 2 | 3:45, 9:36 | 351 s |
| reverse_06 | 1 | 5:09 | — |

Regla 2 (≥ 90 s, ≤ 3 usos): CUMPLE · Regla 3 (≥ 50 % en seco): CUMPLE
Eventos sin variante libre, que se quedan en seco: 0
