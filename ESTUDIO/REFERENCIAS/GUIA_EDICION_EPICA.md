# Guía de edición «épica» para montaje por código (FFmpeg · Python/MoviePy · Blender)

> Creada el 26/12/2026. Referencia común del Estudio: cada canal la adapta según su `ESTILO.md`, sin mezclar marcas.
> **Etiquetas:** [HECHO] lleva fuente o se ha sacado de la API de YouTube; [ESTIMACIÓN] es una cifra orientativa de trabajo, no medida.
> **Límite:** desde este entorno solo funcionó la búsqueda web. La lectura directa de páginas (aescripts, simonwillison.net, werd.io, alexanderjarvis.com) estaba bloqueada, así que las citas del documento de MrBeast salen de resúmenes de prensa y no del PDF.

## 1. Los primeros 30 segundos

- **MrBeast [HECHO, documento filtrado según la prensa]:** el primer minuto es «el más importante de cada vídeo» y es donde más audiencia se pierde. Perder 21 M de 60 M de clics en ese minuto se considera un resultado bueno. La función del arranque es **demostrar que se va a cumplir lo que prometían la miniatura y el título**. Según esos resúmenes, del minuto 1 al 3 se pasa del gancho a la ejecución.
- **Duración real de la intro en los documentales de referencia** (capítulos de la descripción, API de YouTube) [HECHO]: Mentour Pilot (Concorde, 16,3 M de visualizaciones) 0:36 · Kurzgesagt 0:48–0:51 · LEMMiNO (D. B. Cooper, 24,7 M) 0:50 · MagnatesMedia (Coca-Cola) 0:44 · Johnny Harris (JFK, 18,1 M) 1:58. **Lo habitual es un prólogo de entre 35 y 60 s** y luego la primera tarjeta de capítulo.
- **Especificación aplicable [ESTIMACIÓN]:**
  - 0–3 s: la imagen exacta de la miniatura o la más parecida que tengas. Nada de logotipo, saludo ni cabecera.
  - 3–10 s: el conflicto en una frase, con un dato o un objeto concreto en pantalla.
  - 10–30 s: tres o cuatro imágenes «de tráiler» sacadas de lo mejor del vídeo, con planos de 1,5 a 2,5 s, más la pregunta abierta que el vídeo va a contestar.
  - Hacia los 30–45 s: un golpe sonoro, silencio de 0,5 s y entrada del título o del capítulo 1.
- vidIQ recomienda que la intro dure **10 s o menos** antes de entrar en materia y que se recorte si la curva cae en ese tramo [HECHO]. Paddy Galloway insiste en la miniatura y la primera frase, y desaconseja obsesionarse con microcaídas de la curva [HECHO, resumen de entrevista].

## 2. Retención a lo largo del vídeo

- **MrBeast [HECHO, resúmenes]:** el vídeo se divide en tramos (minuto 1, del 1 al 3, del 3 al 6 y del 6 al final), con **reenganches hacia el minuto 3 y el 6**: un momento que impresiona y encaja en la historia. Es una convención interna para su formato, no una regla de YouTube.
- **Cada cuánto cambian de capítulo los documentales** (API) [HECHO]: Mentour Pilot cada 1–3 min (19–23 capítulos en 37–45 min) · LEMMiNO cada 3–6 min · MagnatesMedia cada 4–8 min · Johnny Harris cada 2–9 min. **Cada capítulo funciona como un reenganche.**
- **Especificación [ESTIMACIÓN]:**
  - Microrreenganche (una pregunta nueva, un «pero…» o una revelación) cada 60–90 s.
  - Reenganche fuerte con tarjeta de capítulo cada 3–5 min.
  - En la mitad, un giro: dato que contradice lo anterior, segundo sospechoso o fallo inesperado.
  - En los últimos 2 min, la respuesta prometida en la intro. Nunca termines con «y eso es todo».
- **Cómo se marca un reenganche:**
  - Imagen: cambio de paleta o de fondo, tarjeta de capítulo con número (LEMMiNO y Magnates usan «Chapter N: …»), mapa que se abre a plano general.
  - Sonido: la música se corta seco, 0,3–0,8 s de silencio, un golpe grave o un *riser* y entra otro tema.
- **Minutos 1–3:** el contexto mínimo (quién, dónde, qué está en juego) con un mapa o una línea temporal, sin clase magistral. vidIQ sitúa las interrupciones de patrón entre cada 10 s y cada 30–60 s según el autor [HECHO]: cifras orientativas, no medidas.

## 3. Técnicas con números [ESTIMACIÓN, salvo que se indique lo contrario]

| Elemento | Documental serio | Divulgación o entretenimiento |
|---|---|---|
| Duración media de plano | 3–6 s (en momentos de tensión, 1,5–2,5 s) | 2–4 s |
| Movimiento en imagen fija | **Siempre**: zoom del 3 al 8 % por plano, nunca estático más de 4 s | Igual, más rápido |
| *Punch-in* (corte con zoom del 10 al 20 %) | 1 cada 20–40 s, para remarcar | 2–4 por minuto |
| Texto en pantalla | 1–5 palabras; cifras y fechas; altura del 6 al 9 % del cuadro; ≥3 s en pantalla | 1–3 palabras, con golpe |
| Animación del texto | Aparición con desplazamiento de 8–12 px en 6–10 fotogramas o escritura letra a letra; salida por fundido de 6 fotogramas | Escala de 110 a 100 % en 4 fotogramas |
| Transiciones | 90 % corte seco; fundido a negro solo entre capítulos; *whip* o desenfoque de movimiento ocasional | Corte, *whip*, *zoom-through* |
| Efectos sonoros | 4–10 por minuto (golpes de texto, *whooshes* de cámara, ambientes); un SFX = un evento en pantalla | 10–20 por minuto |
| Silencios | 0,3–1 s antes de cada revelación | Breves |
| Música | Un tema por acto, con cambio en cada capítulo; durante la voz a −18/−24 dB y con *ducking* | Más presente |
| Etalonaje | Una sola paleta por vídeo, contraste suave, negros levantados un 2–4 %, grano fino | Saturado y limpio |
| Subtítulos | Archivo SRT aparte para YouTube; quemados solo en frases clave | Opcional |

- Kurzgesagt compone música original para cada vídeo y la sincroniza con la animación terminada [HECHO]. La lección: la música se ajusta a los cortes, no al revés.
- Volumen: masteriza a unos −14 LUFS integrados con picos de −1 dBTP (referencia habitual para YouTube).

```bash
# Voz + música con ducking + normalización
ffmpeg -i voz.wav -i musica.wav -filter_complex \
"[1]volume=0.35[m];[m][0]sidechaincompress=threshold=0.04:ratio=8:attack=20:release=400[md];\
[0][md]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1:LRA=11" -ar 48000 mezcla.wav
```

## 4. Mapas, documentos y fotos fijas «épicos»

**Qué hacen ellos.** Johnny Harris anima sus mapas en After Effects con el complemento GEOlayers. Antes partía de un archivo grande de Illustrator con las fronteras [HECHO]. LEMMiNO combina Premiere, After Effects y Cinema 4D [HECHO]. Lo que tienen en común: **cámara virtual** que se mueve sobre capas, textura de papel, rutas que se dibujan solas, viñeta y grano.

**Recetas sin vídeo generativo:**

1. **Ken Burns sin temblor.** Reescala primero; si no, `zoompan` tiembla.
   ```bash
   ffmpeg -loop 1 -i foto.jpg -t 6 -vf "scale=7680:-1,zoompan=z='min(zoom+0.0005,1.08)':\
   x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=180:s=1920x1080:fps=30,format=yuv420p" kb.mp4
   ```
2. **Paralaje 2,5D.** Recorta la figura (máscara en GIMP o `rembg`) y rellena el fondo con un clonado sencillo. Luego mueve cada capa a una velocidad distinta: el fondo un 2 %, la figura un 6 %.
   ```bash
   ffmpeg -loop 1 -i fondo.png -loop 1 -i figura.png -t 6 -filter_complex \
   "[0]scale=2112:-1,crop=1920:1080:x='96*t/6':y=40,gblur=sigma=3[bg];\
   [1]scale=-1:1000[fg];[bg][fg]overlay=x='500-60*t/6':y=80,format=yuv420p" plx.mp4
   ```
3. **Blender (la mejor calidad con coste cero).** Importa las imágenes como planos (*Import Images as Planes*) en Z = 0, −2 y −6. Cámara de 50 mm con travelling de 0,5–1 unidades en 6 s y curva Bézier suave. Profundidad de campo activada, enfocada a la capa principal, f/2,8. Haz de luz volumétrico: *World > Volume Scatter*, densidad 0,01–0,03, más un foco puntual. Polvo: sistema de partículas con esferas diminutas emisivas o desenfocadas, de 200 a 500, deriva lenta. En EEVEE, de 5 a 20 s de render por fotograma a 1080p [ESTIMACIÓN].
4. **Mapa con ruta que se dibuja.** En Blender, curva con *Bevel* y *Factor End* animado de 0 a 1, mapa con textura de papel como base y cámara que baja del plano general al punto. En Python, dibuja la ruta en PIL hasta el punto `i` en cada fotograma, con sombra paralela de desenfoque 6 px y 40 % de opacidad. Mapas base de dominio público: Natural Earth (vectorial) y Old Maps Online (históricos; revisa la licencia de cada uno).
5. **Documento «de archivo».** Página escaneada con inclinación de 2–4°, sombra, foco en una línea concreta (el resto a −60 % de brillo con `gblur`) y subrayado animado que se dibuja en 12 fotogramas.
6. **Acabado común** (al final de la cadena):
   ```bash
   -vf "eq=contrast=1.05:saturation=0.9,vignette=PI/5,noise=alls=6:allf=t+u,\
   crop=iw-16:ih-16:x='8+3*sin(t*1.3)':y='8+3*cos(t*1.1)',scale=1920:1080"
   ```
   El último `crop` añade una deriva de cámara en mano de ±3 px. Fugas de luz y polvo: vídeo de textura con licencia libre encima en modo `blend=all_mode=screen:all_opacity=0.25`.

## 5. Qué evitar (suena amateur o a IA)

- Imagen fija sin movimiento durante más de 4 s, o el mismo zoom lento con la misma velocidad en todos los planos.
- Voz sintética monótona sin pausas; música de biblioteca a volumen constante durante 10 min.
- Una transición distinta en cada corte, o efectos estrella (giros, cubos, brillos).
- Texto que repite literalmente la locución; bloques de más de 7 palabras; tipografías mezcladas.
- Imágenes generadas presentadas como fotografías reales (prohibido, §6 de CLAUDE.md), manos o rótulos deformes, estética «plástico brillante».
- Plantilla idéntica entre vídeos: YouTube desmonetiza el contenido repetitivo o producido en serie (ver `INVESTIGACION_DOCUMENTALES_VIRALES_2026-12-26.md`).
- Saltos de volumen, picos por encima de 0 dBTP y SFX que no se corresponden con nada en pantalla.
- Intros con logotipo, «hola, bienvenidos» o resumen de lo que vas a contar.

## 6. Lista de comprobación antes de entregar (20 puntos)

1. El segundo 0–3 muestra lo que prometen la miniatura y el título.
2. El conflicto queda claro antes del segundo 10.
3. El prólogo dura ≤60 s y termina con una pregunta abierta.
4. Hay un microrreenganche cada 60–90 s.
5. Cada capítulo tiene tarjeta y cambio de música, cada 3–5 min.
6. Hay un giro en la mitad del vídeo.
7. La pregunta de la intro se responde explícitamente al final.
8. Ningún plano supera los 6 s sin cambio visual.
9. Toda imagen fija se mueve, con al menos tres tipos de movimiento distintos.
10. Los textos tienen ≤5 palabras, se leen en móvil y no repiten la voz.
11. Una sola familia tipográfica y una sola paleta.
12. Los SFX son coherentes y cada uno corresponde a un evento.
13. Hay silencio antes de las revelaciones clave.
14. Hay *ducking*: la voz se entiende siempre por encima de la música.
15. Loudness de unos −14 LUFS y pico ≤ −1 dBTP.
16. Grano, viñeta y etalonaje son uniformes; no hay planos «crudos».
17. No hay imágenes sintéticas presentadas como reales y las dramatizaciones están rotuladas.
18. Todas las fuentes de imagen y música tienen licencia anotada.
19. Hay un archivo SRT revisado (nombres propios, cifras).
20. Visionado completo a 1× en móvil, sin saltos ni fotogramas negros, y la duración coincide con la ficha.

## 7. Adaptación por estilo de canal [HIPÓTESIS por probar en cada canal]

- **Aviación (investigación):** modelo de Mentour Pilot, con capítulos cortos de 1–3 min que siguen la cronología del vuelo. Diagramas de cabina y del avión en Blender, mapa de la ruta con altitud, cronómetro en pantalla, documentos oficiales con foco en una línea. Música contenida y ambiente de cabina. Sin dramatizar transcripciones: cita literal y fuente.
- **Mafias (reportaje):** modelo de MagnatesMedia, con «Capítulo N: …», fotos de archivo en paralaje, organigramas que crecen, mapas de rutas. Etalonaje frío y desaturado, grano medio, golpes graves en las revelaciones.
- **Crimen español (thriller sepia):** modelo de LEMMiNO, con ritmo pausado (planos de 4–6 s) y silencios largos. Sepia y ámbar (`colorbalance=rs=.08:bs=-.08`, `eq=saturation=0.6`), grano visible, recortes de prensa con foco y desenfoque, mapas de calles en papel.
- **Ciencia «¿qué pasaría si?»:** modelo de Kurzgesagt y CdeCiencia, con escalas y comparaciones animadas en Blender (cámara que se aleja), contadores numéricos, paleta saturada y limpia, y música que crece por fases del escenario. Sin grano.
- **Misterios bíblicos o arqueológicos:** mapas antiguos con textura de pergamino, luz volumétrica y polvo en Blender sobre fotos de yacimientos, separación de capas en relieves. Distingue en pantalla qué es fuente textual, qué es hallazgo y qué es hipótesis.
- **Comedia histórica animada:** planos cortos de 1,5–3 s, *punch-in* para el remate, SFX cómicos con sentido del tempo, mapas caricaturizados y silencio de 0,5 s antes de cada chiste.

## Fuentes

- Documento filtrado de MrBeast (PDF): https://gwern.net/doc/economics/advertising/2024-mrbeast-howtosucceedinmrbeastproduction.pdf
- Resúmenes del documento: https://www.dexerto.com/youtube/leaked-mrbeast-pdf-reveals-youtubers-secrets-to-video-success-2900841/ · https://passionfru.it/mrbeast-leaked-document-81151/ · https://omr.com/de/daily/mrbeast-doc-pdf-leak · https://news.ycombinator.com/item?id=41549649 · https://www.tubefilter.com/2024/09/17/mrbeast-internal-production-guide-leaked-key-points/
- Johnny Harris y GEOlayers: https://aescripts.com/learn/how-johnny-harris-makes-maps · https://rosetta.to/u/johnnyharris/how-i-make-my-maps
- Proceso de Kurzgesagt: https://kurzgesagt.org/youtube/ · https://rosetta.to/u/kurzgesagt/how-to-make-a-kurzgesagt-video-in-1200-hours
- Preguntas y respuestas de LEMMiNO: https://rosetta.to/u/lemmino/3-000-000-q-a
- vidIQ (intros, interrupciones de patrón, retención): https://vidiq.com/blog/post/youtube-video-intros/ · https://vidiq.com/blog/post/youtube-watch-time-secret-more-youtube-views-subscribers/ · https://vidiq.com/blog/post/increase-youtube-watch-time-any-video
- Paddy Galloway: https://www.colinandsamir.com/resources/the-new-rules-of-youtube-from-paddy-galloway · https://podcast.creatorscience.com/paddy-galloway/
- Paralaje y efecto Ken Burns: https://en.wikipedia.org/wiki/Ken_Burns_effect · https://motionarray.com/learn/premiere-pro/edit-documentary-in-premiere-pro/
- Duraciones, capítulos y visualizaciones: API de YouTube Data v3 (consulta del 26/12/2026), vídeos `C-nALYF73hU`, `CbUjuwhQPKs`, `ELu8y6eK-0g`, `2r5eKpptixo`, `S7TUe5w6RHo`, `2d9B9RN5quA`.
- Pendiente: no se encontraron fuentes verificables sobre el proceso de edición de Mentour Pilot, Memorias de Pez, Historias Innecesarias, The Wild Project ni 1of10. Lo que se dice de ellos sale de la estructura de capítulos o es [HIPÓTESIS].

## REGLA DE VARIEDAD SONORA (Christian, 27/12/2026: «escucho en la transición todo el rato el mismo sonido… no vale usar todo el rato los mismos efectos o sonidos»)
1. Banco mínimo por vídeo largo: 40 SFX distintos y al menos 6 familias (whoosh, golpe o impacto, riser, reverse o succión, braam o drone, foley ligado a la imagen: papel, cámara, viento, motor, cristal…).
2. El mismo archivo de SFX no se repite antes de 90 s y no sale más de 3 veces en todo el vídeo. Prohibido usar el mismo sonido para todas las transiciones.
3. No todos los cortes llevan SFX: al menos el 50 % van en seco o sobre un golpe de la música. El silencio también es un recurso (antes de una revelación).
4. Foley motivado: el sonido sale de lo que se ve (un sello que golpea, el obturador de una cámara, un teletipo), no de un whoosh genérico.
5. Música: un tema distinto por capítulo, sin bucles audibles; si un tema dura más de 2 min, lleva variación.
6. AUDITORÍA OBLIGATORIA antes de entregar: listado de SFX con su marca de tiempo (archivo → nº de usos → intervalo mínimo entre usos). Si algún archivo incumple la regla 2, no se entrega. La auditoría se adjunta a la puerta B+.

## REGLA DE CRÉDITOS DE IMAGEN (Christian, 27/12/2026: «no pongas en la esquina inferior derecha el destino de las imágenes, no queda profesional»)
1. Prohibido el rótulo de fuente o licencia sobre cada plano (esquina inferior derecha ni en ninguna otra).
2. La atribución que exigen las licencias (CC BY, CC BY-SA, NASA…) va en:
   a) la DESCRIPCIÓN del vídeo: bloque «Créditos de imagen», con autor, licencia y enlace por imagen;
   b) un rótulo final de créditos de 3-5 s en el cierre, tras la pantalla final, con letra pequeña y desplazamiento.
3. Se mantienen en pantalla solo los rótulos que afectan a la veracidad: «RECREACIÓN» (discreto, en la esquina superior) y la fuente de una CITA o DOCUMENTO cuando forma parte de la narración (p. ej., «BOE · Real Decreto 593/2017» sobre la captura del BOE).
4. La lista de créditos se entrega junto al vídeo (CREDITOS_IMAGEN.txt) para pegarla en la descripción.

## REGLA DE MARCA (Christian, 27/12/2026: «no utiliza el logo del canal ni como transición alguna vez ni cuando sale el nombre del canal»)
1. Animación de logo después del gancho (~1,5 s), nunca una imagen fija.
2. Stinger de logo de 0,6-0,8 s en cada tarjeta de capítulo: siempre el mismo diseño y un SFX distinto cada vez.
3. Tarjeta final con el logo grande animado y el nombre debajo. Nunca el nombre solo en texto.
4. ~~Marca de agua en el vídeo~~ NO: la marca de agua la pone Christian desde YouTube Studio (corrección de Christian, 27/12/2026).
5. «Momentos de sorpresa»: al menos 3 por vídeo, planos memorables trabajados a fondo, como haría un canal grande.
