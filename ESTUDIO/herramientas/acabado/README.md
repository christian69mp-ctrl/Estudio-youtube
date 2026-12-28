# Acabado cinematográfico · herramienta común del estudio

Herramientas locales y gratuitas: ffmpeg + Python (numpy, Pillow y, opcionalmente, `opencv-python-headless`). Sin servicios de pago ni IA generativa (D-ESTUDIO-080/081). Sirven para los seis canales de YouTube, cada uno con su propia LUT. Nunca se mezclan los looks entre canales (CLAUDE.md §4).

```bash
pip install numpy pillow opencv-python-headless   # OpenCV es opcional (más rápido y mejores máscaras)
```

| Script | Qué hace |
|---|---|
| `luts.py` | Genera las LUT 3D `.cube` (33³) de cada canal en `luts/`. Se pueden importar también en DaVinci, Premiere o CapCut. |
| `acabado.py` | Aplica a un MP4 la LUT del canal, halation, aberración cromática, viñeta, bandas de cine, grano y loudnorm a −14 LUFS / −1 dBTP en dos pasadas. |
| `kenburns.py` | Convierte una foto en un plano con zoom y paneo, con easing cúbico. No tiembla. Sale en 1080p a 30 fps. |
| `parallax.py` | Convierte una foto en un plano 2,5D: separa primer plano y fondo, rellena el hueco y mueve cada capa a distinta velocidad. |
| `muestras.py` | Prueba todo de punta a punta y genera `muestras/<canal>.jpg`, con el antes y el después. |
| `comun.py` | Easing, carga de imágenes, transformaciones con precisión subpíxel y codificador ffmpeg. |

## Uso rápido: una línea por canal

```bash
cd ESTUDIO/herramientas/acabado
python3 acabado.py bruto.mp4 final.mp4 --canal codigo-mafia      --recomendado --audio
python3 acabado.py bruto.mp4 final.mp4 --canal jager-aviacion    --recomendado --audio   # + --letterbox 2.39 en la apertura
python3 acabado.py bruto.mp4 final.mp4 --canal jager-crime       --recomendado --audio
python3 acabado.py bruto.mp4 final.mp4 --canal jager-explica     --recomendado --audio   # sin grano ni viñeta: limpio
python3 acabado.py bruto.mp4 final.mp4 --canal archivos-sagrados --recomendado --audio
python3 acabado.py bruto.mp4 final.mp4 --canal jager-stickman    --recomendado --audio
```

Alias: `cm`, `aviacion`, `crime`/`hp`/`historias-prohibidas`, `explica`, `archivos`, `stickman`.
`--recomendado` carga los valores de la tabla y cualquier opción explícita los sustituye; por ejemplo, `--recomendado --grano 3`.

## Valores recomendados (`RECOMENDADO` en acabado.py)

| Canal | Look de la LUT | Intensidad | Grano | Viñeta | Halation | Notas |
|---|---|---|---|---|---|---|
| codigo-mafia | Noticia impactante: contraste alto, sombras frías y acentos amarillos o ámbar; conserva el rojo | 0,90 | 6 | 0,30 | 0,22 | No hace falta `--letterbox`: es un canal de noticias. |
| jager-aviacion | Documental: teal-orange contenido, negros levantados ~3 % y altas luces suaves | 0,85 | 5 | 0,22 | 0,28 | `--letterbox 2.39` solo en las aperturas o las recreaciones. |
| jager-crime (HP) | Sobrio y desaturado cálido, con sombras levemente oliva; el lacre se conserva | 0,90 | 7 | 0,28 | 0,18 | Grano visible, como en la guía de edición. |
| jager-explica | Color vivo (vibrance), contraste limpio y blancos neutros | 0,80 | 0 | 0 | 0 | La guía dice «sin grano». |
| archivos-sagrados | «Archivo iluminado»: ámbar y oro viejo, sepia selectivo (el cálido se conserva) y negros profundos | 0,90 | 6 | 0,35 | 0,32 | Es el canal con más viñeta y halation, por la luz de vela. |
| jager-stickman | Cálido vintage de cómic: blancos crema y negros suaves | 0,75 | 4 | 0,15 | 0 | Para animación plana. |

Significado de cada parámetro:
- **intensidad**: cuánto se mezcla la LUT con el original (0 a 1).
- **grano**: fuerza del ruido de luma (0 a 20). Es temporal, gaussiano y suavizado. Se funde en modo *overlay*, así que pesa más en los medios tonos que en los negros. `--tam-grano` va de 1 (fino) a 2 (tipo 16 mm).
- **viñeta**: cuánto se oscurecen las esquinas (0,25 = −25 %). La máscara es elíptica y sigue la forma del cuadro.
- **halation**: opacidad de un brillo cálido que sale de las altas luces. Se calcula a ¼ de resolución, se desenfoca y se mezcla en modo *screen* en RGB de coma flotante. `--umbral-halation` (0,72 por defecto) fija desde qué luminancia empieza a brillar y `--radio-halation` multiplica el radio.
- **aberración** (`--aberracion`, 1,2 ‰ por defecto): desplazamiento radial del rojo respecto al azul. Úsala solo en recreaciones o en planos de «cámara de testigo». No forma parte de los valores recomendados.

## Otras opciones de acabado.py

- `--intensidad 0.6`: rebaja la LUT, útil en planos que ya vienen etalonados.
- `--lut mi.cube`: usa otra LUT.
- `--previa 10`: procesa solo los primeros 10 s para revisar.
- `--preset veryfast`: genera borradores. El valor final es `medium` con `--crf 18`.
- `--escalar`: reencuadra a 1920×1080 con un recorte centrado.
- `--mostrar`: imprime el comando de ffmpeg.
- Sin `--audio`, el audio se copia tal cual. Con `--audio`, se mide (1.ª pasada) y se normaliza en modo lineal (2.ª pasada) a −14 LUFS / −1 dBTP / LRA 11, en AAC 256k a 48 kHz. Al terminar se vuelve a medir y se imprime el resultado.

Cómo se procesa el color: la entrada YUV se convierte a RGB con la matriz correcta (BT.709 en HD; el error BT.601 de swscale está evitado). El trabajo se hace en `gbrpf32le` (coma flotante) y la salida es H.264 yuv420p con las etiquetas BT.709.

## Ken Burns

```bash
python3 kenburns.py foto.jpg plano.mp4                                             # acercar 1.0→1.12, 6 s
python3 kenburns.py foto.jpg plano.mp4 --zoom 1.15 1.0                             # alejar
python3 kenburns.py foto.jpg plano.mp4 --zoom 1.12 1.12 --desde 0.35,0.5 --hasta 0.65,0.5   # paneo
python3 kenburns.py mapa.png plano.mp4 --zoom 1.0 1.6 --hasta 0.42,0.38 --duracion 8       # entrar a un punto
```

- Easing por defecto: `cubica` (ease-in-out cúbico). También hay `seno` y `lineal`.
- El zoom es geométrico: la velocidad de acercamiento se percibe constante.
- La foto se preescala una sola vez y nunca se amplía en tiempo real. Cada fotograma es una transformación afín subpíxel.

## Paralaje 2,5D

```bash
python3 parallax.py foto.jpg plano.mp4 --guardar-mascara m.png                  # automático: REVISA m.png
python3 parallax.py foto.jpg plano.mp4 --caja 0.15,0,0.85,0.55 --mov derecha    # caja aproximada del sujeto
python3 parallax.py foto.jpg plano.mp4 --mascara sujeto.png --desenfoque-fondo 2
```

- **Movimientos** (`--mov`): `acercar` (por defecto), `alejar`, `derecha`, `izquierda`, `arriba` y `abajo`. El ajuste fino se hace con `--zoom-fondo`, `--zoom-frente`, `--pan` y `--ratio-pan` (2,2 por defecto).
- **Máscara automática**: se calcula un mapa de «cercanía» con cinco señales (contraste de color con los bordes, enfoque local, saliencia espectral y priors de centro y parte baja). Con él se lanzan dos arranques de GrabCut y se elige el que mejor sigue los bordes reales. Después, una segunda pasada a más resolución afina el contorno.
- **Relleno del hueco**: por difusión piramidal, que es suave y no deja vetas. Con `--relleno telea` usa el inpainting de OpenCV.
- `--guardar-fondo` guarda la placa de fondo para revisarla.

## Pruebas realizadas (28/12/2026, contenedor de 4 núcleos, ffmpeg 6.1.1)

- `python3 muestras.py` recorre los seis canales: plano (Ken Burns o paralaje), acabado `--recomendado --audio` y una muestra JPG de menos de 300 KB por canal en `muestras/`. Las fotos de prueba son del propio repo. La de Stickman es un dibujo plano generado con PIL, porque no hay material del canal.
- **Loudnorm**: las entradas estaban a ≈ −30 LUFS y las salidas quedaron entre −14,06 y −14,12 LUFS, con picos de −1,1 a −2,8 dBTP.
- **Ken Burns**: en 20 s (600 fotogramas), el cambio máximo de velocidad entre fotogramas es de 0,10 px, medido con correlación de fase. No hay saltos.
- **Velocidad de acabado.py** en 1080p30 con `--recomendado`: ≈ 0,31× tiempo real con `medium` y ≈ 0,41× con `veryfast`. Un vídeo de 12 min tarda unos 30–40 min. Lo limita el grafo de filtros, que es casi monohilo, y el grano, que encarece la codificación. Sin grano ni halation va bastante más rápido.
- **kenburns.py**: ≈ 34 fps con `veryfast` y ≈ 11 fps con `medium` (20 s se renderizan en 17,6 s con `veryfast`). **parallax.py**: 4 s se renderizan en ≈ 15 s con `veryfast`, máscara incluida.

## Limitaciones conocidas

1. **Las LUT son de autor, no son la emulación de una película concreta.** Se hicieron sobre material Rec.709 de display. En material LOG o HDR hace falta una conversión previa.
2. **La máscara automática del paralaje es heurística** (visión clásica, sin IA). Funciona bien con un sujeto claro sobre un fondo distinto (avión en el cielo, objeto sobre una mesa). Falla con siluetas contra el sol, con escenas sin sujeto y con estructuras muy finas: puntas de ala, cables, pelo. Revísala siempre con `--guardar-mascara`. Si falla, pasa `--caja` o una `--mascara` PNG (blanco = primer plano). Lo que se quede fuera de la máscara se mueve con el fondo y puede «despegarse» del sujeto.
3. **El relleno del hueco es desenfocado a propósito.** Con desplazamientos grandes entre capas se ve una mancha suave detrás del sujeto. Los movimientos predefinidos son pequeños por eso.
4. **Coste del grano**: el grano hace que la codificación sea más lenta y el archivo más pesado. YouTube lo recomprime y suaviza parte, así que no subas de 8.
5. **Halation y viñeta se calculan sobre el fotograma ya graduado.** Si un plano viene muy quemado, baja `--umbral-halation` o la opacidad.
6. Al renderizar no se comprueba la etiqueta de color del archivo de entrada más allá de lo que dice ffprobe. Si no hay etiqueta, se supone BT.709 en ≥720p y BT.601 por debajo.
7. **Bugs de ffmpeg 6.1 que se esquivan aquí** (útil si alguien toca el grafo):
   - `blend` en modo *screen* con `gbrp16le` da colores psicodélicos, por eso se usa `gbrpf32le`.
   - `extractplanes` saca los planos en orden r, g, b aunque se pidan en otro orden.
   - Convertir `gray16` a `gbrpf32le` directamente deja la imagen verde; hay que pasar antes por `rgb48le`.
   - La viñeta nativa con `aspect` ennegrece las esquinas.
