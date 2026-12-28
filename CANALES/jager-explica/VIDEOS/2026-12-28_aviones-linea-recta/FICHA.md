# FICHA · «Por qué los aviones no vuelan en línea recta (y tu mapa te miente)»

- **Canal:** Jager Explica
- **Estado:** en investigación (fase 1 de D-ESTUDIO-062). Aprobado por Christian en D-ESTUDIO-070 (28/12/2026).
- **Publicación:** viernes 01/01/2027 a las 19:00 (D-ESTUDIO-069/070). El piloto del asteroide sale hoy, 28/12, a las 19:00, y se mide el 29/12 a las 21:00 y el 30/12. El definitivo, sin subtítulos grabados y con su .srt, va a Operaciones antes del 31/12 a las 12:00.
- **Formato:** «el mapa contra el globo», una sola pregunta explicada a fondo, de 12-13 min. Es un formato nuevo en el canal: ni «¿y si…?», ni contrarreloj, ni suceso trasladado a España.
- **Separación de canales:** es un vídeo de mapas y geometría, no de aviación. Sin cabinas, aerolíneas, incidentes ni vientos (eso es terreno de Jager Aviación).
- **Voz:** autorizada por D-ESTUDIO-070 cuando Operaciones apruebe el guion. **Tiene que ser EXACTAMENTE la del piloto del asteroide** (D-ESTUDIO-071, Christian: «las voces deben ser las mismas que en los anteriores»):
  - ElevenLabs, voz **«Pablo – Amigable y Explicativa»**, `voice_id 6X3rSPfxjGvtcD9GxQcW`;
  - modelo **`eleven_v4`**;
  - **ajustes por defecto**: el piloto no pasó `voice_settings`, y aquí tampoco se pasan;
  - una toma por bloque (`generations_count 1`);
  - el texto, en bloques de ~1.000-1.500 caracteres, como `AUDIO/bloques.json` del piloto.
  - Flujo del piloto en ElevenLabs: `aV3W3RwV8pBDIkltSbQz`. No se cambia de voz sin permiso de Christian.
- **Documentos:** `FASE1_INVESTIGACION.md` y `MONTAJE/calculos.py`, que reproduce las cifras con datos abiertos.
- **Fases:** la 1 y la 2 tienen el OK de Operaciones (28/12/2026); la 3 y la 4 están entregadas para revisión. `FASE2_GUION_CRONOMETRADO.md` se genera con `guion_fase2.py`.
- **D-ESTUDIO-073 (dato clave después de la mitad):** el porqué (Mercator y la esfera) empieza en el **minuto 6:52**, el 54 % de un total de unos 12:49. Antes solo se enseña el efecto: el viaje, el hilo, los tamaños y las cifras desde España. Hay un re-gancho de la mitad en el 6:45.

- **28/12 · D-ESTUDIO-074** (Christian, por medio de Operaciones): «el doble y el triple de calidad» y un canal «más alegre y más contento». Propuesta en `PROPUESTA_TONO_ALEGRE.md`, pendiente del OK de Operaciones. La voz sigue esperando el OK de Christian en este chat.
- **28/12 · Tono alegre APROBADO por Operaciones y aplicado** a `AUDIO/bloques.json` (10.136 caracteres). Condiciones: el humor va siempre después del dato; la música la escucha una persona antes del render; el momento de la explicación (≥ 50 %) se mide con la voz real.

## Prueba del clic y de retención (D-ESTUDIO-075) · 28/12

**Supuesto:** la audiencia del canal no está confirmada en `IDENTIDAD.md`. Las dos personas tipo son [HIPÓTESIS] y salen del público que ven los canales de referencia (Bright Side ES, ¿Y si?, Eze Martínez).

**1. Clic (T1 + miniatura A, en el móvil, al lado de Bright Side, ¿Y si? y Eze):**
- **¿Pulsaría yo?** Sí.
- **¿10 y 100 personas del público del canal?** Sí, más del 90 % de quienes vean la miniatura y sean de este público. [INTERPRETACIÓN] Es el mismo tema y el mismo lenguaje visual que vídeos de 2,7 M a 28 M de visitas.
- **Qué llama la atención:** un avión que va de Madrid a Tokio subiendo hacia el Polo, al lado de la línea «recta» del mapa, y la pregunta «¿RECTO?».
- **¿El sujeto se entiende sin contexto?** Sí: «los aviones» y «tu mapa» son cosas que todo el mundo conoce.
- **Veredicto: PASA.** Operaciones lo dio por bueno el 28/12.

**2. Personas tipo:**
- **Lucía, 17 años, Sevilla.** Hoy ha visto un ¿Y si? y un Short de curiosidades. Va a volar a Londres en Semana Santa. ¿Le interesa? **Sí.** Ha visto rutas curvas en la pantalla del avión y nunca ha sabido por qué. Además, el vídeo le da el «comprueba esto en casa».
- **Andrés, 34 años, Zaragoza.** Hoy ha visto un vídeo de Eze Martínez y otro de geografía y mapas. ¿Le interesa? **Sí,** por el dato concreto desde España (Madrid-Tokio, +1.801 km) y por el porqué histórico (Mercator, 1569), que los vídeos genéricos no cuentan con cifras propias.

**3. Retención: dónde se iría alguien y cómo se arregla.** Los tiempos son de la fase 2 y se reajustarán con la voz real.

| t | Riesgo de que se vaya | Arreglo |
|---|---|---|
| 0:45-1:30 | Lista de países: Francia, Bélgica, Países Bajos… | Lo cuenta el 3D del punto que viaja. Un contador de kilómetros en pantalla. Una foto NASA real en cada parada (no más de 4 s por plano). La broma de Estocolmo a mitad de la lista. |
| **2:17** | «¿Qué es una línea recta?» suena a clase de colegio. **El punto más débil del vídeo.** | El plano del hilo tenso sobre el globo aparece ya en esta frase, no 20 s después, y la definición se dice sobre esa imagen. Si Christian no graba el clip del hilo, va el 3D del hilo. |
| **6:45** | La biografía de Mercator (Rupelmonde, «atlas», «América del Norte»): son datos sueltos justo después del re-gancho de la mitad. | **Propuesta a Operaciones:** quitar las 2 frases sobre Rupelmonde, «atlas» y 1538 (unos 10 s) y dejar solo nombre, fecha y para quién era el mapa. Mientras no haya respuesta: una tarjeta rápida con 3 datos y un ritmo de 2 s por dato. |
| 9:24 | La cita del manual del USGS tras la parte de Tissot: densa. | Tarjeta con la cita corta y un círculo de Tissot que se infla en el polo. Encadena directo con «el detalle que te pedí que guardaras», que es lo que retiene aquí. |
| 10:28 | Peters y la gnomónica: tecnicismo al final. | Mapa real de cada proyección, generado con pyproj, en transformación 3D, más la broma del «chicle». No más de 6 s por proyección. |

**Lo que retiene:**
- el gancho (0-13 s);
- la pista abierta «Guárdate ese detalle», que se paga en el capítulo 6;
- el re-gancho de la mitad («hay que viajar a 1569»);
- la explicación después del 50 % (D-073), que se mide con la voz real.

**4. Competencia (Eze Martínez, 2,69 M, 16:16):**
- **Lo que hace él y nosotros no:** sale el presentador a cámara y demuestra con objetos reales. Lo cubren los 8 clips de móvil de Christian, si llegan.
- **Lo que hacemos mejor:** cifras propias desde España, un 3D que se despliega en vez de dibujos estáticos, 12 min en vez de 16 y la explicación después de la mitad.
