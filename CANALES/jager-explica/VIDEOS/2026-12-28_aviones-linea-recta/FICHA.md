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
