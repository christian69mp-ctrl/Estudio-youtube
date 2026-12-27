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

---
# v2 de la escena (27/12, tarde)
Archivo: `solo_cabina_escena_prueba_v2.mp4` (2:04). Hojas de contactos: `v2_hoja_contactos_1/2.png`. Auditoría: `v2_auditoria_sfx.txt` y `v2_eventos_sfx.csv`.

## Qué cambia
- **Sin vídeos generados con IA:** los dos clips de Pixabay etiquetados «ai generated» (gratis, no de pago) quedan sustituidos por clips reales (alas sobre nubes, nubes al atardecer, ciudad de noche desde la ventanilla).
- **Puerta animada** (`MONTAJE/puerta_anim.py` + `grafico_puerta.py`) con un dolly de cámara real y 3 usos, cada uno con encuadre y estado distintos:
  1. el gancho, plano general que se acerca al teclado con el LED rojo latiendo;
  2. el primer plano del teclado con las teclas iluminándose una a una;
  3. el contraplano desde el otro lado, con el LED parpadeando y «NO ABRE».
- **Relojes integrados en la imagen**: sobre la ciudad de noche, las nubes, el ala y el pasillo, en vez de tarjetas planas.
- **Repeticiones:** la puerta, 3 (leitmotiv); el resto de recursos, como mucho 2 en la escena. Material nuevo de Pixabay: 562590, 2171956, 100624, 5706266 (fotos) y 9761, 32564, 255761, 26569, 22245 (vídeos). Licencia de Pixabay; sin librea ni caras.
- **Sonido del banco ESTUDIO/SFX_BANCO** (sin riser_ruido) más 5 foley propios del gráfico (golpes en la puerta, golpes sordos, timbre de acceso, teclado y sting del logo). Cama musical aún **provisional** (síntesis por bloques: drone, pulso y ostinato); falta un banco de música.
- **Mezcla:** −14,1 LUFS / −4,8 dBTP ✓.

## Auditoría de SFX (auditoria_sfx.py)
- Sin repeticiones (cada archivo, 1 uso), 7 familias ✓ y el 50 % de los cortes en seco ✓ (19 de 38 planos).
- **«NO CUMPLE» por un solo criterio: 27 archivos distintos, y el mínimo es 40.** El mínimo de 40 es para el vídeo largo completo (12-15 min). En una escena de 2 min con 38 planos no se pueden tener a la vez 40 sonidos distintos y la mitad de los cortes en seco. He priorizado el 50 % en seco. En el montaje completo se cumplirán los 40.

## B+ frente a Mentour (v2)
| Punto | Resultado |
|---|---|
| Gancho | Mejor |
| Historia | Mejor |
| Ritmo | Igual o mejor |
| % real | Igual (fotos y vídeos reales; falta el documento real de la CIAIAC) |
| Imagen | **Más cerca, pero creo que aún algo por debajo** de su 3D propio. Ya no hay repeticiones ni planos generados. Puntos débiles: la cabina f100624 de día y en pista, para «la puerta que estaba ahí para protegerles», y el teclado, que de frente se ve plano |

**Veredicto propio: casi.** Lo que falta para pasar con seguridad es el PDF de la CIAIAC (páginas reales y horas exactas) y quitar el plano de cabina de día.

---
# v3 de la escena (27/12) — correcciones de Operaciones sobre la v2
Archivo: `solo_cabina_escena_prueba_v3.mp4` (2:04) · −14,4 LUFS / −4,8 dBTP · ningún plano quieto de más de 4 s.
1. **Fuera la cabina de día y en pista** (f100624). En su lugar, las pantallas de cabina de la NASA (vídeo 242, segundo uso).
2. **Sin tic continuo:** el «tic» de la v2 venía de la cama musical provisional, que tenía puertas cuadradas a 1,6 Hz y 3,2 Hz. Ahora lleva envolventes suaves y lentas. El reloj suena solo en sus planos (como mucho 3,5 s). Hay silencio antes de las 10:32:06. Espectrograma: `v3_espectrograma.png`.
3. **Qué son los «10 minutos»:** sin ningún piloto despierto a los mandos, de 10:32:06 a 10:42:04 (≈ 9 min 58 s). El gráfico (`v3_grafico_minutos.jpg`) separa «el comandante lleva fuera ≈ 8 min» (lo que dice la voz en ese punto) de «sin nadie despierto: ≈ 7 min… y sumando», con las cuatro horas marcadas. Queda anotado en GUION.md como [PENDIENTE PDF].
4. **Teclado en 3/4 con focal larga** y caras laterales con volumen. El enfoque está en el teclado (desenfoque de fondo); ya no se ve de frente y plano.
5. Auditoría: sin cambios respecto a la v2 (27 archivos distintos, 0 repeticiones, 7 familias y 50 % de cortes en seco; el mínimo de 40 es para el largo).
