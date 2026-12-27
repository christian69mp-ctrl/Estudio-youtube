# Escena de prueba · control de calidad (puerta B+) — 27/12/2026
Pieza: `MONTAJE/escena_prueba.py` → `solo_cabina_escena_prueba.mp4`. Son 2:04 sin voz y con subtítulos del guion; cubre las filas 1-35 y 52-56 del doc 4. El enlace va por mensaje a Operaciones, no a git.
Hojas de contactos (1 fotograma cada 3 s): `hoja_contactos_1.png` y `hoja_contactos_2.png`.

## Medidas
- Duración 124,1 s · 39 planos · ningún plano quieto de más de 4 s (auditar.py) · un tramo de más de 8 s sin corte duro: 86,8 s (el reloj de las 10:32:06 seguido del gráfico de la grabadora), que lleva empuje y animación.
- Audio **PROVISIONAL** (síntesis propia: golpes, timbre, teclado, pestillo, impactos, ambientes y una cama de drone y pulso). No sale del banco y **no** ha pasado auditoria_sfx.py. −15,3 LUFS / −1,4 dBTP: no llega a −14 porque el pico lo limita; se corrige con el banco y la mezcla definitiva.
- Créditos en pantalla: solo «RECREACIÓN» (en los vídeos generados con IA o 3D) y la fuente del informe (recreación tipográfica, porque aún no hay PDF).

## B+ frente a Mentour Pilot («Pilot GONE with Captain Locked OUTSIDE!!», 1,27 M)
Limitación: el vídeo de Mentour no se puede ver desde este entorno (YouTube bloquea). La comparación sale de su estructura (capítulos), de su miniatura y de lo conocido de su formato. [INTERPRETACIÓN]

| Punto | Mentour | Nuestra escena | Resultado |
|---|---|---|---|
| Gancho | Intro de 34 s antes de entrar en materia | 0-2 s: «Llamó a la puerta. Y nadie abrió.», con golpes y la puerta con el LED rojo; prólogo con el clímax adelantado | **Mejor** |
| Historia | El vuelo empieza en el 20:06 | El vuelo empieza en el 0:45; el giro de las 10:32:06 llega hacia el 1:30 | **Mejor** |
| Ritmo | Bloques de 6-11 min, explicación larga | Un plano cada 3,2 s de media, empujes, textos que entran y silencio antes del giro | **Igual o mejor** [HIPÓTESIS hasta medirlo] |
| % real | Simulador y animación propios | Fotos y vídeos reales con licencia (cabina, pasillo, paneles), globo con geografía real y documento recreado. Sin el PDF no hay documento real todavía | **Igual o por debajo** |
| Imagen | Animación 3D propia de alto nivel | Fotos etalonadas en 2,5D, gráfico propio de la puerta y tarjetas. Bien acabado, pero repetimos recursos (la puerta 7 veces, el pasillo 4 y las tarjetas de reloj 4) y la recreación del avión con IA sale 2 veces | **POR DEBAJO** |

**Veredicto propio: todavía NO pasa B+.** Superamos a Mentour en gancho e historia, pero quedamos por debajo en imagen y la regla exige no quedar por debajo en ningún punto.

## Qué hace falta para pasar (propuesta)
1. **Más material distinto** (Pixabay, con calma): más vídeos de cabina y de pasaje (cabinas en movimiento, galera, tripulante con el interfono), exteriores nocturnos y nubes. Objetivo: que ningún recurso se repita más de 2 veces en 2 minutos.
2. **El PDF de la CIAIAC**: con las páginas reales del informe (horas y figuras), el % real sube y los relojes dejan de ser tarjetas planas.
3. **Animar el gráfico de la puerta** de verdad (el LED de rojo a ámbar, la cuenta atrás en el panel y un dolly de cámara) en vez de usar dos imágenes fijas con zoom.
4. **El banco de SFX** y la mezcla a −14 LUFS.
5. Sustituir las tarjetas de reloj por relojes integrados en la imagen (sobreimpresos en la foto de cabina o de pasillo).
