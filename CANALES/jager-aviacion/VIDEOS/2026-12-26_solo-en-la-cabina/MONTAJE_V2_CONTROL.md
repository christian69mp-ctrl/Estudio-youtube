# Montaje v2 completo sin voz: control antes de enviarlo
Canal: Jager Aviación | Proyecto: «10 MINUTOS sin piloto despierto rumbo a Sevilla» | Fase: 5 · montaje (sin voz) · Estado: **en producción**, pendiente de revisión por Operaciones
Fecha: 27/12/2026. Archivo: `MONTAJE/SALIDA_V2/solo_cabina_v2_sin_voz.mp4`, solo en local (no va a git). Enlace privado de vidIQ: se envía a Operaciones.

## Cómo se ha hecho
- Fuente única: `MONTAJE/plan_v2.py`, el mismo plan aprobado en las fases 3 y 4. Compositor: `MONTAJE/montaje_v2.py`. Planos de la puerta: `MONTAJE/puerta_v2.py` sobre `grafico_puerta.py`, que ahora admite rendija de luz y anillo de espera.
- 168 filas del DOC4 v2, 876 s (14:36) con la pantalla final. Los subtítulos llevan el texto exacto del guion v2.
- Páginas reales del informe con marcador animado sobre la cita literal: la frase se localiza con las coordenadas del propio PDF. Fuente en pantalla.
- Condición de Operaciones (fase 3), cumplida: CIFRAS lleva «Informe CIAIAC, págs. 20 y 34», los 3 casos «pág. 21» y CUATRO «pág. 22 (estudio para EASA, 2019)».
- Cambio respecto al DOC4: el globo de GOTOR se sustituye por la fig. 6 real del informe (pág. 15). Así no se inventa la geometría del giro.

## Comprobaciones (medidas)
- Sonoridad: −14,4 LUFS integrados y pico real −5,7 dBTP en la versión anterior a la corrección de dos planos. Se vuelve a medir en el archivo final: ver abajo.
- Auditoría SFX (`auditoria_sfx.py`): CUMPLE. 79 archivos distintos de 7 familias. El 50,6 % de las filas va sin efectos y el 76,6 % de los cortes va en seco.
- Imagen quieta más de 4 s: solo la pantalla final (856-876 s; tarjeta de créditos y hueco de las pantallas finales de YouTube). 326 cortes en total.
- Tramos de más de 8 s sin corte duro: 19. Son gráficos animados o páginas del informe con la cámara en movimiento, no imagen quieta.
- Revisado por hojas de contacto plano a plano. Corregido antes de entregar:
  - la foto de cabina con dos pilotos ahora se recorta al asiento que toca;
  - «10:42» ya no aparece como «10:42:00»;
  - el inserto de radio con el indicativo del vuelo de 2024 salía en el bloque de Nochebuena;
  - un texto se salía de la pantalla;
  - un fallo en el plano de los indicativos.

## Control B+ honesto (5 puntos frente a la referencia Mentour «Pilot GONE…»)
- **Imagen:** igual o por debajo. Mentour tiene 3D propio de simulador. Nosotros, foto real etalonada, puerta propia y documento real. Ventaja nuestra: el informe en pantalla como prueba.
- **% real:** por encima. Páginas reales del informe y datos con su página.
- **Ritmo:** por encima [INTERPRETACIÓN; no se han contado los cortes de Mentour]. Aquí hay un corte cada 2,7 s de media.
- **Gancho:** por encima. Historia desde el segundo 0; Mentour la empieza en el 20:06.
- **Historia:** igual o por encima. Incluye detalles que no se suelen contar: 488 N frente a 450-500 N, la confusión de indicativos y que la aerolínea había quitado la regla.
- **Por debajo:** la música (provisional) y la ausencia de voz (llega tras la aprobación). Sin voz ni música definitivas no se declara nivel «canal grande». Lo decide la revisión de Operaciones y Christian.

## Revisión de fase (norma de Christian)
- **¿Es profesional?** Sí en estructura, veracidad, ritmo y créditos. **A medias** en la música, provisional y sintética.
- **¿Lo harían así los grandes?** Sí en el uso del documento y en los gráficos de datos. A medias en la imagen 3D, que no tenemos y sustituimos por foto y puerta propia.
- **¿Capta, engancha y retiene?** Hay un giro con imagen propia cada 45-75 s.
  - **Riesgo:** las filas 145-146 (≈25 s sobre la pág. 25) llevan insertos. Si se hacen largas, se recorta una frase.

## Pendiente
- OK de Operaciones al montaje → aprobación de Christian → voz (ElevenLabs) y ajuste de tiempos a la voz real.
- Música definitiva: decide Christian.
- Miniatura B: falta una idea nueva.
