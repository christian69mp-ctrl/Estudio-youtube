# MOTOR DE MONTAJE 2.0 — norma para todos los canales (D-ESTUDIO-042, 23/12/2026)

Christian (23/12): «Debes añadir cosas que antes no podías hacer con código. Más edición, más todo… aplícalo en todo lo que hacemos».

## Lo que hay disponible (comprobado el 23/12 en el entorno)
- **Chromium con WebGL 2.0 en modo headless** → escenas **3D de verdad** renderizadas fotograma a fotograma: three.js (npm), cámara que vuela, luces, sombras, niebla y partículas.
- **ffmpeg** con `minterpolate` (cámara lenta suave), `lut3d` (etalonaje por LUT), `zoompan`, `tmix` (desenfoque de movimiento) y el resto de filtros.
- **Python** (numpy, PIL) para generar fotogramas, máscaras y efectos.
- Créditos: **0** para todo lo anterior. La voz es lo único que gasta (ElevenLabs).

## Qué tiene que llevar cada pieza NUEVA (mínimo)
1. **Un mundo 3D o 2.5D continuo** en el gancho y en la revelación, con la cámara viajando (sin cortes secos):
   - Aviación: avión 3D low-poly sobre un globo o mapa 3D con la ruta real y altitud/hora contadas.
   - Código Mafia: mapa 3D de España con relieve; rutas que se iluminan; tablero de investigación en 3D.
   - Explica: el escenario hipotético en 3D (planetas, órbitas a escala, Starship y la torre).
   - Archivos: templo o biblioteca en 3D con luz volumétrica y polvo; el objeto sobre su pedestal.
   - HP: maqueta 3D del lugar (cortijo, calle o pueblo) con las posiciones marcadas; nunca caras.
   - Stickman / Oficina: su mundo con cámara 3D y profundidad por capas.
2. **Tipografía cinética**: subtítulo palabra a palabra con la palabra clave en color, más cifras que «cuentan» y rótulos que se dibujan.
3. **Diseño de sonido sincronizado al corte**: whoosh en cada transición, golpe en cada revelación, ambiente continuo y silencio de 0,4-0,8 s tras la frase clave. Fuentes con licencia libre (Pixabay o generados) y la música por debajo de la voz.
4. **Acabado de cine**: desenfoque de movimiento en los movimientos rápidos, etalonaje propio de cada canal (un LUT fijo), grano y viñeteado suaves, y sacudida de cámara en los impactos.
5. **3 versiones del gancho (0-3 s)** renderizadas: se elige la mejor por escrito en la ficha (puerta viral) y las otras dos quedan para la prueba A/B de Shorts.
6. **Reencuadre automático** del largo (16:9) al vertical (9:16) para los Shorts, siguiendo el foco de la acción, no un recorte fijo al centro.

## Límites que no cambian
- Veracidad: lo animado ilustra el dato; no lo inventa. Las reconstrucciones van rotuladas «Recreación».
- Sin caras reales de víctimas ni de investigados, y sin logos de marcas o aerolíneas.
- Separación de canales: cada uno con su estética; no se comparten escenas entre canales.
- Lo ya entregado y programado NO se rehace (calendario congelado, D-ESTUDIO-040). El motor 2.0 se aplica a lo nuevo.

## Entrega
- El antes/después del gancho (0-15 s) en Drive para que Christian compare.
- La primera pieza completa con el motor 2.0, en la fecha ya prevista de cada canal.
- El motor se guarda como herramienta reutilizable en el repositorio de cada canal.

## Ampliación D-ESTUDIO-043 (23/12/2026): el largo ENTERO y prueba de miniaturas 3D
Christian (23/12): «Ahora los vídeos largos de todos los canales también deben utilizar el motor 3D dinámico profesional, con zooms, cambios de escena, transiciones, música, sonidos y textos, para que quede más entretenido; y probaremos algún formato de miniatura así también, y título impactante para crear clics y antiscroll».

### Largo completo (no solo el gancho y la revelación)
- **Todo bloque** del largo lleva movimiento: escena 3D/2.5D, mapa, esquema, tablero o documento animado. Ningún plano quieto de más de 4 s.
- **Cambio de escena o de encuadre cada 4-8 s** (zoom, travelling, cambio de escena), y **transición motivada** entre bloques (barrido, zoom a través, raccord de forma). Nada de fundidos genéricos repetidos.
- **Música** de fondo con licencia libre, con cambio de tema en cada bloque y subida en las revelaciones, siempre por debajo de la voz (−18 a −22 dB respecto a la voz).
- **Sonido**: whoosh en las transiciones, golpes en las cifras y revelaciones, ambiente por escena.
- **Textos**: titular de bloque, cifras contadas, palabra clave en pantalla y subtítulo cinético en los momentos clave.
- **Rehook visual** cada 60-90 s: un cambio de mundo o un golpe gráfico.
- Audio final: −14 LUFS y pico ≤ −1,5 dBTP, medido antes de entregar.

### Largos ya producidos y sin publicar
Se pueden rehacer con el motor 2.0 **sin voz nueva (0 créditos)**, como hizo Aviación. Se entregan como `_v2_MOTOR2` con «AUDIO OK», al menos 48 h antes de su fecha. La v1 se queda como respaldo. El calendario no cambia.

### Prueba de miniaturas 3D (A/B)
- En cada largo nuevo, la **miniatura B se renderiza con el motor 3D**: el objeto o la escena clave en 3D, con iluminación dramática, como mucho 3 palabras y legible en el móvil. La A se queda en el estilo actual.
- Se sube como «Probar y comparar» y se anota el resultado a 7 días en `APRENDIZAJES.md` del canal.

### Título impactante (antiscroll)
- 5 candidatos comparados con el top 5 de la API (D-ESTUDIO-041). El elegido tiene que llevar el término buscable delante, un conflicto o una cifra concreta y una pregunta abierta que el vídeo responde.
- Prohibido el clickbait falso: el vídeo cumple lo que promete el título.
