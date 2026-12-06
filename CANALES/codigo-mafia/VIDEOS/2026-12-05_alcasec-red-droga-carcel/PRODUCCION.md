# PRODUCCIÓN — Alcasec (montaje propio por código)

## Reglas de montaje para retener y convertir
1. **0:00–0:08 super gancho:** primera frase sobre negro con golpe de sonido; en el segundo 1 ya hay imagen (cárcel de noche) y rótulo «UN PRESO · UNA RED DE DROGA · DESDE LA CELDA». Nada de logo ni intro.
2. **Cambio visual cada 3–5 s** (imagen nueva, zoom, rótulo, mapa, gráfico). Ninguna imagen fija más de 6 s.
3. **Sin subtítulos incrustados** (los pone YouTube automáticamente; decisión de Christian 05/12/2026). La información clave va en rótulos grandes puntuales.
4. **Zoom de impacto** (+8 % en 0,15 s) en cada cifra o nombre clave: 18 años, 90 %, 28 intoxicaciones, móvil, madre, puerto.
5. **Bucle abierto visible:** a 1:08 aparece un icono de «PUERTO 🔒» en la esquina superior derecha que se queda hasta que se resuelve (≈10:00). Recordatorio a 6:00 («lo del puerto, en breve»).
6. **Suscripción:** animación de botón «SUSCRIBIRSE» + campana a 1:40 (aviso inicial), 7:40 (mitad) y 15:15 (final), siempre sobre imagen en movimiento, nunca pantalla fija.
7. **Comentarios:** a 5:06 la pregunta aparece en pantalla con dos opciones («A: que trabaje para el Estado · B: hay líneas sin vuelta atrás»).
8. **Capítulos** (en descripción y como rótulo breve): 0:00 La detención · 2:07 Quién es Alcasec · 2:46 El Punto Neutro Judicial · 5:24 Operación Borraska · 7:49 Lo que pasaba en Estremera · 9:54 El puerto · 12:41 Lo serio.
9. **Sonido:** música de tensión baja (−20 dB bajo la voz), «whoosh» en transiciones, golpe grave en revelaciones, silencio de 0,5 s antes de «Veintiocho».
10. **Avisos legales en pantalla** («según la investigación», «causa secreta») en texto pequeño cuando la voz lo dice.

## Escenas y visuales (C = animación por código · G = imagen de Gemini)
| Tiempo | Bloque | Visual |
|---|---|---|
| 0:00 | Gancho | G1 + rótulos C (3 palabras) |
| 0:08 | 04/12/2026, Estremera | C mapa de España con punto pulsante + G1 |
| 0:21 | Quién es / 90 % | C terminal «ALCASEC» + G2 |
| 0:44 | En prisión provisional | G3 celda + sello C «EN PRISIÓN» |
| 0:58 | Madre, novia, colaborador TV | C 3 tarjetas «DETENIDA/DETENIDA/DETENIDO» con siluetas (sin caras reales) |
| 1:08 | Tease puerto | G4 puerto de contenedores + icono C |
| 1:31 | Bienvenido + aviso + CTA | G5 + botón suscribirse C |
| 2:07 | Quién es Alcasec | G6 joven ante pantallas (anónimo, de espaldas) |
| 2:46 | Punto Neutro Judicial | C esquema «juzgados ⇄ administraciones» + G7 |
| 3:08 | Cámara acorazada (comparación) | G8 |
| 3:25 | 90 % | C contador 90 % + cascada de datos |
| 3:38 | Por qué valen los datos | C iconos DNI/banco/teléfono → «SE VENDEN» |
| 4:20 | Holaluz | C rótulo «37.000 clientes» sobre G6 |
| 4:32 | Detenciones / carné | C línea de tiempo de detenciones + G9 carné genérico |
| 5:06 | Pregunta comentarios | C encuesta A/B |
| 5:24 | Borraska | G10 Audiencia Nacional (fachada genérica, sin rótulos reales) + C rótulo |
| 5:44 | Francisco Martínez | C tarjeta de texto con nombre y cargo (sin foto) + G11 despacho ministerial vacío |
| 6:25 | Prisión provisional / bases de datos | G12 servidores |
| 7:05 | Se queda dentro | G3 |
| 7:40 | CTA mitad | botón C |
| 7:49 | 28 intoxicaciones | silencio + C «28» grande + G13 enfermería de prisión |
| 8:03 | Droga en folios | G14 folios sobre una mesa de prisión (sin instrucciones) |
| 8:27 | Móvil en la celda | G15 móvil escondido iluminando una celda |
| 8:59 | Operación (5–7 detenidos) | C mapa Madrid–Cantabria + G16 coches de policía de noche |
| 9:18 | Madre / novia / Andaloussi | C tarjetas con siluetas |
| 9:54 | El puerto | G4 + C pantalla de «ACCESO» a una red (genérica) |
| 10:42 | Contenedores y narcotráfico | G17 grúas y contenedores de noche |
| 11:25 | Recapitulación | C cronología completa animada |
| 12:06 | Homenaje al talento | G18 celda con portátil y taller de carpintería al fondo (humor) |
| 12:41 | Lo serio (28 personas) | G13 a cámara lenta, sin música |
| 13:18 | Preguntas al sistema | G15 + G3 |
| 14:09 | Leyenda → caso judicial | G6 desvaneciéndose a G3 |
| 14:47 | Vuelta al inicio | G1 |
| 15:15 | CTA final + pantalla final | botón C + espacio para pantalla final (20 s) |

## Prompts para Gemini (16:9, fotorrealista, SIN TEXTO, sin personas reconocibles)
- **G1** Exterior de una prisión moderna española en un páramo de Madrid, de noche, focos blancos, valla con concertina, coches de policía con luces azules en la entrada, cinematográfico.
- **G2** Monitor en una habitación oscura con líneas de código verdes reflejadas en una pared, teclado iluminado, ambiente de hacker, sin persona.
- **G3** Interior de una celda de prisión con litera, luz fría de fluorescente, barrotes en primer plano, cinematográfico y frío.
- **G4** Puerto de contenedores español de noche visto desde arriba, grúas iluminadas, miles de contenedores de colores, niebla ligera.
- **G5** Pasillo largo de una prisión con puertas de celdas numeradas, luz verdosa, perspectiva central.
- **G6** Joven de unos 20 años de espaldas, con sudadera con capucha, frente a varias pantallas con código en una habitación oscura; rostro no visible.
- **G7** Sala de servidores gubernamental con racks azules y luces parpadeantes, un candado holográfico rojo abierto en el centro.
- **G8** Cámara acorazada de banco con la puerta circular abierta, interior iluminado, ambiente de golpe maestro.
- **G9** Carné de conducir genérico inventado sobre una mesa con una lupa, sin datos legibles.
- **G10** Fachada de un edificio judicial moderno en Madrid de noche, sin letreros legibles, escalinata y luces.
- **G11** Despacho oficial vacío con bandera genérica sin escudo, mesa de madera, carpetas de «expediente», luz tenue.
- **G12** Pasillo de servidores con discos duros apilados como pruebas, etiquetas de evidencia sin texto legible.
- **G13** Enfermería de prisión de noche, camilla vacía, luz de emergencia, tono serio y frío.
- **G14** Folios blancos y sobres sobre una mesa metálica de prisión, luz cenital, sin ninguna indicación de método.
- **G15** Teléfono móvil escondido bajo un colchón en una celda oscura, la pantalla ilumina la escena.
- **G16** Varios coches patrulla de la Policía Nacional (sin matrículas ni logotipos legibles) en una calle de noche con luces azules.
- **G17** Grúas pórtico cargando un contenedor de noche en un puerto, haz de luz, sensación de vigilancia.
- **G18** Celda de prisión convertida en «oficina»: portátil, cables y un cartel de «abierto» improvisado, tono irónico y cinematográfico.

## Estado de imágenes Gemini (05/12/2026)

Carpeta: `IMAGENES/` (procesadas, listas para montaje) · `IMAGENES/originales/` (tal cual llegaron de Gemini). 1408x768; en montaje se escalan a 1920x1080 con movimiento lento (Ken Burns), lo que oculta la falta de resolución.

| # | Estado | Notas |
|---|---|---|
| G1 | ✅ recibida | Letrero inventado «CENTRO PENITENCIARIO…» difuminado. Coches con librea policial: rótulo «Recreación» en pantalla. |
| G2 | ✅ | — |
| G3 | ✅ | — |
| G4 | ✅ | — |
| G5 | ✅ | Números de celda repetidos (C-103 ×2); irrelevante en movimiento. |
| G6 | ✅ | Rostro no visible. |
| G7 | ✅ | — |
| G8 | ✅ | — |
| G9 | ✅ con retoque | Campos en inglés inventados difuminados; cara ya borrosa. Rótulo «Recreación — carné genérico». |
| G10 | ✅ | Sin letreros. |
| G11 | ✅ | Bandera con escudo deformado; en penumbra no se lee. |
| G12 | ✅ | Etiquetas «EVIDENCE» inventadas: usar con desenfoque de profundidad en montaje. |
| G13 | ✅ | — |
| G14 | ✅ | Sin indicación de método. |
| G15 | ✅ con retoque | Texto inventado de la pantalla del móvil difuminado. |
| G16 | ✅ | Matrícula ya difuminada; rótulos «POLICÍA NACIONAL» visibles → «Recreación» en pantalla. |
| G17 | ✅ | Grúa con haz de luz; sin texto. |
| G18 | ✅ con retoque | Cartel «ABIERTO/OPEN» se deja (es el chiste). Palabra inventada «FILES» bajo «EXPEDIENTES» difuminada. |

## Montaje por código (05/12/2026)

Herramienta genérica: `ESTUDIO/herramientas/video/montaje/` (`linea_tiempo.py`, `motor.py`, `audio.py`). Específico del vídeo: `MONTAJE/escenas.py` y `MONTAJE/montar.py`.

- **Todo va anclado a frases del guion**, no a minutos. Al llegar la voz se regenera la línea de tiempo y escenas, rótulos, música y efectos se recolocan solos.
- **Línea de tiempo actual:** primeros 26 s medidos sobre la muestra «Santiago»; resto estimado (≈15,9 min de voz). [PENDIENTE] sustituir por la alineación de ElevenLabs.
- **Música original compuesta por código** (re menor, sin derechos de terceros): gancho con latido y pulso, sintonía en «Bienvenido», relato, tensión (PNJ y Borraska), cárcel (latido lento + metal), silencio de 0,9 s antes de «Veintiocho», revelación del puerto con metales e impacto, humor (pizzicato) en el «homenaje al talento», serio sin música 14 s y luego piano, cierre.
- **Efectos sintetizados:** barrido en cada cambio de escena, golpe + sello, clics de contador, tecleo en terminal, clic + campana en suscribir, subida antes de cada capítulo, latido en el «28».
- **Mezcla:** música baja bajo la voz y sube en los huecos (ducking automático), normalizado a −14 LUFS.

### Pasos cuando llegue la voz de ElevenLabs
1. Guardar el audio como `AUDIO/locucion.mp3` y la alineación por caracteres como `AUDIO/alineacion.json`.
2. `cd MONTAJE && python3 montar.py linea && REHACER_MUSICA=1 python3 montar.py audio && python3 montar.py video && python3 montar.py final`.
3. Revisar y entregar `MONTAJE/SALIDA/alcasec_montaje.mp4`.

## Re-montaje anti-repetición (05/12/2026, AP-006)

- **Material nuevo:** `MATERIAL/catalogo.json` → 101 piezas de Pixabay (58 clips de vídeo + 43 fotos), elegidas a mano sobre hojas de contactos; descartadas las que no encajaban (Alcatraz, vacas, cromas, librea «POLICE» legible, dólares, dibujos, y caras reconocibles de particulares en contexto delictivo, que la licencia de Pixabay no permite). Clips y fotos **no van a git**; se recuperan con `python3 ESTUDIO/herramientas/video/material/pixabay.py <carpeta_vídeo> restaurar`.
- **Sintético marcado:** 9 clips de Pixabay etiquetados por su autor como «ai generated» llevan `sintetico: true` y salen con el rótulo «RECREACIÓN · IMAGEN GENERADA», igual que las G. El descargador ya veta material IA, cromas y dibujos en búsquedas nuevas.
- **Reparto:** `escenas.py` traduce cada G a una familia de temas (cárcel, celda, digital, justicia, policía, puerto, móvil, papeles, hospital) y el motor elige del pool sin repetir en planos seguidos, ≥ 90 s entre usos (mínimo real 45 s en 3 tramos) y ≤ 4 usos. G8, G9 y G18 siguen fijas, pero solo en el primer plano de su escena.
- **Resultado:** 318 planos con **122 imágenes/clips distintos** (antes: 18); máximo 4 apariciones por pieza (antes: G3 ×38).
- **Corregido de paso:** gráficos centrales que se pisaban (p. ej. sello «EN PRISIÓN» sobre el contador del 90 %). Ahora el motor corta el anterior cuando entra el siguiente; se quita el rótulo «más capas que una cebolla», que caía encima de la cronología.
- **Gemini:** la clave funciona, pero la cuenta está en el nivel gratuito con cuota 0 para modelos de imagen (HTTP 429, «check your plan and billing»). Este montaje no lo ha necesitado.

## Sincronización exacta y ritmo (05/12/2026, noche)

- **Fallo detectado:** el vídeo entregado a las 20:16 **no tenía locución** después de los primeros 26 s. `AUDIO/locucion.wav` no está en git (los .wav se excluyen) y se perdió al reciclarse la máquina; la mezcla usó en silencio la muestra «Santiago». Corregido: `montar.py final` reconstruye la locución desde `voz_1..4.mp3` y se para con error si no hay voz.
- **Sincronía palabra a palabra:** transcripción local con Whisper (`faster-whisper`, modelo small) → `AUDIO/palabras_whisper.json` (en git). El guion empareja con la transcripción en el 97,6 % de las palabras; el resto se interpola. La línea de tiempo anterior (por silencios) se desviaba más de 1,35 s en el 10 % de las frases, y hasta 8,7 s.
- **Ritmo:** planos de 1,4 s en el gancho, 1,8 s en las revelaciones (28 intoxicaciones, el puerto) y 2,3 s en el resto (antes 2,6 s); cortes pegados al inicio de palabra. 374 planos, 119 piezas distintas, máximo 5 usos.
- Entorno: se permitieron los hosts de Hugging Face para descargar el modelo (aprobado por Christian).

## Clip con croma (06/12/2026)
- El vídeo publicado contiene un clip de Pixabay (px276520, siluetas de una detención) con el fondo verde de croma sin recortar, en 4:05 y 8:35 (≈ 2–3 s cada vez).
- **Decisión de Christian (06/12): se deja como está** (no se recorta ni se vuelve a subir). El clip se ha quitado del catálogo y `pixabay.py` ya veta los cromas automáticamente.
