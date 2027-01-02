# DECISIONES DEL ESTUDIO (organización general, no de canal)

### D-ESTUDIO-001 — 2026-10-22 — Repositorio propio para el estudio
- Estado: aprobada (Christian: "a un repositorio propio, no tiene nada que ver con Reino Peludos")
- Qué se decidió: el estudio vive en el repositorio `estudio-youtube`, separado del tema de Shopify Reino Peludos.
- Por qué: son proyectos sin relación; mezclarlos complicaba ambos y podía disparar sincronizaciones de la tienda.
- Sustituye a: ubicación provisional dentro del repositorio Reino Peludos (nunca subida).
- Alcance: estudio

### D-ESTUDIO-002 — 2026-10-23 — Acceso a datos públicos de YouTube por API
- Estado: aprobada
- Qué se decidió: usar YouTube Data API v3 mediante secreto de red (`www.googleapis.com`, cabecera `X-Goog-Api-Key`) para datos públicos de canales propios y competencia.
- Por qué: la red de la sesión bloquea `www.youtube.com`; la API es oficial y no expone la clave.
- Uso: `curl "https://www.googleapis.com/youtube/v3/..."` sin `key=`. Cuota diaria limitada: priorizar llamadas baratas (channels, playlistItems, videos) y evitar `search` (coste alto) salvo necesidad.
- Límites: solo datos públicos (visualizaciones, likes, comentarios, duración, fechas). CTR, retención y fuentes de tráfico requieren YouTube Studio.
- Sustituye a: —
- Alcance: estudio

### D-ESTUDIO-003 — 2026-10-23 — Paquete definitivo de título + miniatura
- Estado: aprobada (Christian)
- Qué se decidió:
  - Cada vídeo sale con **una sola versión definitiva** de título y miniatura, ya combinados y optimizados para móvil. No se entregan variantes ni se cambian después de publicar salvo que Christian lo pida.
  - **Clickbait permitido** para provocar el clic (curiosidad, tensión, pregunta abierta), **siempre que el vídeo cumpla lo prometido**: los guiones están pensados para enganchar y retener. Límite: nada que el vídeo no muestre o que contradiga los hechos (YouTube tiene normas contra metadatos engañosos y engañar al espectador castiga la retención).
  - Título y miniatura cuentan una historia visual juntos sin revelar el desenlace: el título da el contexto y la tensión; la miniatura, la pista visual; el texto de la miniatura no repite el título.
  - **Miniaturas: las genera Christian con Gemini.** Claude entrega el prompt listo para pegar, el texto exacto y la checklist de revisión.
  - **Títulos: los escribe Claude**, ya listos para subir.
- Sustituye a: PROTOCOLOS §5 (3 combinaciones + recomendada) para el flujo habitual. Las 3 combinaciones solo si Christian las pide.
- Alcance: todos los canales

### D-ESTUDIO-004 — 2026-10-23 — Objetivo de monetización
- Estado: **aprobada** (Christian, 2026-10-23: priorizar Código Mafia y la serie «Mafias en España»). ~~En espera~~ → **ACTIVA desde 2026-10-26**: 2 largos/semana, toda la capacidad a Código Mafia; resto de canales en pausa de producción nueva.
- Qué: priorizar Código Mafia (horas: **cumplidas** [DATO CHRISTIAN, 28/10]; faltan 651 suscriptores). Ver `ESTUDIO/PLAN_MONETIZACION_2026.md`.
- Por qué: el 1/02/2027 los requisitos para nuevos solicitantes se duplican (8.000 h / 20 M Shorts); fuente oficial de YouTube.
- Alcance: estudio

### D-ESTUDIO-005 — 2026-10-26 — Solo vídeos largos en todos los canales
- Estado: aprobada (Christian); ampliada a todos los canales el mismo día
- Qué: **no se crean Shorts en ningún canal.** La audiencia se construye solo con vídeos largos.
- Por qué [DATO CHRISTIAN + INTERPRETACIÓN]: en Jager Aviación los Shorts captaron suscriptores que no ven largos (99 % de las vistas son Shorts; los largos recientes 4–30 vistas). No se quiere repetir.
- Sustituye a: la recomendación de Shorts de enlace (2026-10-25/26) y al punto «3 Shorts por cada largo» de `PLAN_MONETIZACION_2026.md`.
- Consecuencia: la vía a la monetización es solo por 4.000 horas de largos. Palancas: ritmo constante de largos, pantallas finales y tarjetas entre largos, listas de reproducción por serie, paquetes título+miniatura.
- Alcance: todos los canales (Jager Aviación, Código Mafia, Jager Crime, Archivos Sagrados, Jager Explica). Jager Aviación: los Shorts ya publicados no se tocan (borrar contenido público solo con orden expresa); simplemente no se publican más.

### D-ESTUDIO-006 — 2026-10-26 — Pixelido, editor de todos los canales
- Estado: aprobada (Christian)
- Qué: **Pixelido** edita los vídeos de todos los canales a partir de ahora.
- Entrega estándar a Pixelido por vídeo: `LOCUCION_EDITOR.txt` (solo texto para la voz sintética) + indicaciones visuales del `GUION.md` cuando hagan falta + paquete definitivo (título y prompt de miniatura para Gemini).
- Confirmado (26/10): ~~Pixelido no es el editor de PED-01~~ (malentendido, corregido el mismo día) → **PED-01 (10 guiones) es el primer pedido de Pixelido (PX-01)**; el siguiente (PX-02) será todo de Código Mafia. Pixelido es el editor definitivo. Capacidad 2 largos/semana. Pedidos por lotes (todos los vídeos a la vez) con tema, guion, descripción de edición y observaciones; fases guion → edición → miniatura, cada una aprobada por Christian. Detalle: `ESTUDIO/PIXELIDO.md`.
- Sustituye a: «el editor» genérico en PED-01 y en el plan de monetización.
- Alcance: todos los canales

### D-ESTUDIO-007 — 2026-11-04 — Voces de locución por canal (permanente)
- Estado: aprobada (Christian: «y así para siempre»)
- Qué: Código Mafia y Jager Aviación → voz **Javier**. Archivos Sagrados y Historias Prohibidas (Jager Crime) → voz **Berto**. Jager Explica → voz **Dandy**.
- Sustituye a: «una voz distinta por canal» (PIXELIDO.md, 2026-10-26). Dos voces se comparten entre canales por decisión de Christian.
- Aplicación: cada pedido a Pixelido indica la voz en las observaciones de cada vídeo.
- Alcance: todos los canales

### D-ESTUDIO-008 — 2026-11-23 — Guiones de ~20 minutos
- Estado: **sustituida por D-ESTUDIO-009 (2026-11-24)**. Antes: aprobada (Christian: «tenemos que hacerlos de 20»).
- Qué: guiones largos de **2.900–3.100 palabras** (objetivo 3.000), para vídeos de unos 20 minutos.
- Por qué: los guiones de ~3.800 palabras del PX-01 dieron vídeos de 24:30–25 min (≈ 150–155 palabras/min con las voces de Pixelido) [DATO CHRISTIAN + medición del vídeo de estafas, 24:30].
- Sustituye a: mínimo 3.750 palabras (D-EXT de cada canal y PROTOCOLOS §6b, 2026-10-23). Se mantienen el tono propio de cada canal y la estructura de alta retención; se recorta relleno y recapitulaciones, no ganchos ni cliffhangers.
- Alcance: todos los canales (primero en el PX-02 de Código Mafia).

### D-ESTUDIO-009 — 2026-11-24 — Guiones de ~15–16 minutos y comentario fijado siempre
- Estado: aprobada (Christian: «Los haremos de como mucho 2500 palabras para que duren 15 minutos o poquito más sin llegar a veinte nunca ni a 18… y pondría también siempre comentario fijado»).
- Qué: guiones largos de **2.350–2.500 palabras como máximo** (≈ 15–16 min a 150–155 palabras/min); nunca ≥ 18 min. Estructura de CTA de D-CTA (suscripción temprana con bucle abierto, pregunta de comentarios antes de la duración media, recordatorio a mitad). **Comentario fijado en todos los vídeos**, publicado y fijado al salir.
- Por qué: 'Ndrangheta retiene 8:50 de media en ~25 min (~35 %); en ~16 min, esa misma duración sería ~55 % [HIPÓTESIS: la duración media absoluta puede variar con el vídeo más corto]. Objetivo: monetizar cuanto antes (faltan suscriptores, no horas [DATO CHRISTIAN]).
- Sustituye a: D-ESTUDIO-008 (2.900–3.100 palabras).
- Alcance: todos los canales [supuesto: mismo alcance que D-ESTUDIO-008]; aplicado ya a los 10 guiones de PX-02 (v3).

### D-ESTUDIO-010 — 2026-11-30 — Cada canal, su propio estilo de miniatura
- Estado: aprobada (Christian: «no pueden ser todos los canales en el mismo estilo de miniaturas»).
- Qué: el patrón AP-004 (cara ficticia + 2 palabras con lugar en amarillo, panel lateral) es SOLO de Código Mafia. Cada canal usa el estilo de sus propias miniaturas ganadoras: ver D-MINI-JA, D-MINI-JC, D-MINI-AS, D-MINI-JE en el DECISIONES.md de cada canal.
- Por qué: JAL 123 («SIN COLA», estilo CM) y la baraja («54 DÍAS») arrancaron con CTR 2,3–2,4 %; las miniaturas que mejor han funcionado en esos canales tienen otro lenguaje visual.
- Regla de trabajo: antes de proponer una miniatura de un canal, revisar sus ganadoras (API + vidIQ get_images) y su D-MINI.

### D-ESTUDIO-011 — 2026-12-05 — Todo el esfuerzo a Código Mafia hasta monetizar
- Estado: aprobada (Christian: «Sí»; a propuesta tras los malos resultados del resto de canales).
- Qué: no se encargan más vídeos largos a Pixelido para Jager Aviación, Jager Explica, Archivos Sagrados ni HistoriasProhibidas. Lo ya producido se publica sin más gasto. Código Mafia publica los 10 de PX-02 (3 por semana, orden de `ORDEN_PUBLICACION_PX-02.md`). Jager Stickman se gestiona en su propio chat.
- Por qué: CM es el único canal con tracción en largos ('Ndrangheta ~7 % CTR; canal ×3 en vistas y ×4 en horas en un mes) y le faltan ~640 suscriptores para monetizar; los demás largos: CTR 0,4–2,4 % (Roma 1,1 % con 2,7 k impresiones).
- Punto de control: 19/12/2026 (≈ 6 vídeos de PX-02): suscriptores por cada 1.000 vistas (ref. ~2) y CTR medio. Si no mejoran, replantear.

### D-ESTUDIO-012 — 2026-12-05 — Toda miniatura nueva sale con prueba A/B de YouTube
- Estado: aprobada (Christian: «hay que hacer algo con miniaturas y título»).
- Qué: cada vídeo nuevo se publica con 3 miniaturas en «Probar y comparar» (misma imagen o distinta, cambiando el gancho del texto), y la que gane se queda. Nada de cambiar miniaturas a ojo durante la prueba. Cada miniatura nueva cambia algo de estilo respecto al vídeo anterior (evitar miniaturas gemelas).
- Por qué: las decisiones a ojo (mías) han fallado en varios canales; YouTube decide con datos reales de tiempo de visualización.

### D-ESTUDIO-013 — 2026-12-05 — Material visual del montaje propio: Pixabay primero, Gemini como complemento
- Estado: aprobada (Christian: «si no puedes con Gemini utilizas Pixabay y cuando puedas complementarte con Gemini lo haces; apúntalo para hacer vídeos a partir de ahora»).
- Qué: en todo vídeo de montaje propio, la base visual son clips y fotos de **Pixabay**. **Gemini** se usa solo para lo que Pixabay no tenga (escenas concretas del caso, interiores de prisión, etc.) y **solo cuando esté disponible**; si falla (cuota, facturación, error), el vídeo se monta igualmente con Pixabay y las imágenes G que ya existan, sin esperar a Gemini. Procedimiento: `PROTOCOLOS.md` §12.
- Por qué: AP-006 (repetición de imágenes) exige más de 100 piezas por vídeo; Pixabay las da gratis y sin bloqueo, y Gemini está hoy en el nivel gratuito, con cuota 0 de imagen (HTTP 429, 05/12/2026).
- Alcance: todos los canales con montaje propio (primero Alcasec, Código Mafia).

### D-ESTUDIO-014 — 2026-12-05 — Alcasec (versión final) es el listón mínimo de montaje
- Estado: aprobada (Christian: «excelente resultado; a partir de ahora siempre así o mejor, siempre hay que mejorar»).
- Qué: todo vídeo de montaje propio sale como mínimo con lo del vídeo de Alcasec: más de 100 piezas visuales distintas (D-ESTUDIO-013), locución completa sincronizada palabra a palabra (Whisper), ritmo de 1,4 s en el gancho, 1,8 s en las revelaciones y 2,3 s en el resto, cortes al inicio de palabra, rótulos que no se pisan, rótulo de recreación en el material sintético y voz comprobada en tres puntos antes de entregar. En cada vídeo se intenta subir el listón con al menos una mejora concreta, apuntada en su `PRODUCCION.md`.
- Referencia: `CANALES/codigo-mafia/VIDEOS/2026-12-05_alcasec-red-droga-carcel/PRODUCCION.md`; procedimiento en `PROTOCOLOS.md` §12.

### D-ESTUDIO-015 — 2026-12-06 — Cada vídeo, mejor que el anterior en todo (amplía D-ESTUDIO-014)
- Estado: aprobada (Christian: «cada vídeo debe ser mejor que el anterior en todo: guion pensado para retener y que la gente no abandone en los primeros minutos y seguir manteniéndolos enganchados hasta el final, más edición, más animaciones, las explicaciones con los mapas más curradas y más animadas; siempre se debe mejorar todo respecto al anterior»).
- Qué: cada vídeo nuevo supera al anterior en **guion** (retención), **edición**, **animaciones** y **explicaciones visuales** (mapas y esquemas). Las mejoras de cada vídeo se apuntan en su `PRODUCCION.md` («Mejoras respecto al anterior»), y el siguiente parte de ahí. Lista de control en `PROTOCOLOS.md` §13.
- Aplicado por primera vez en Vulchan (CM-I019): mapas con cámara animada, rutas y flechas con partículas; esquema animado del flujo del dinero; tiovivo animado del fraude carrusel; bucle abierto en pantalla; avance «En este vídeo»; barra de capítulos.

### D-ESTUDIO-016 — 2026-12-06 — Código Mafia hasta fin de año; el resto de canales, desde enero de 2027
- Estado: aprobada (Christian: «seguimos con Código Mafia, y cuando empecemos año nuevo haremos más vídeos para otros canales»).
- Qué: confirma D-ESTUDIO-011 hasta el 31/12/2026: todos los vídeos de producción propia son de Código Mafia. Desde enero de 2027 se retoman vídeos para los demás canales, cada uno en su propio chat y con sus propios archivos (recomendación de Claude, para no mezclar contexto).
- El punto de control de D-ESTUDIO-011 (19/12/2026) se mantiene.
- **Sustituida en parte por D-ESTUDIO-018** (la producción de otros canales empieza ya; la publicación, desde enero).

### D-ESTUDIO-017 — 2026-12-06 — Avisar siempre de las noticias más recientes para posibles vídeos
- Estado: aprobada (Christian: «a partir de ahora debes avisarme de las noticias más recientes posibles para posibles temas de vídeos»).
- Qué: al empezar cada sesión de trabajo y siempre que se proponga un tema, Claude busca primero noticias de las últimas 24–48 h (operaciones policiales, Audiencia Nacional, crimen organizado con conexión española) y las presenta antes que los temas atemporales, con fecha, fuentes y riesgos. Las candidatas se apuntan en `IDEAS.md` como `bruta`.
- Pendiente: tarea programada diaria (09:22 Europe/Madrid) para avisar aunque no haya sesión abierta. Intento bloqueado por el control de permisos el 06/12; hace falta que Christian la autorice.

### D-ESTUDIO-018 — 2026-12-06 — Colchón de vídeos para otros canales desde ya, en un chat aparte
- Estado: aprobada (Christian: «abrir otro chat con Estudio YouTube para hacer vídeos para otro canal […] los subiré a partir de enero, pero para ir generando un colchón de contenido»).
- Qué: desde el 06/12/2026 se producen vídeos de los demás canales en una sesión separada, solo para ese trabajo. Se publican a partir de enero de 2027. Código Mafia sigue en su propia sesión y es el único canal que publica en diciembre.
- Sustituye en parte a D-ESTUDIO-016, que dejaba los demás canales para enero. Información nueva: Christian quiere tener vídeos de reserva cuando empiece enero.
- Reglas: §4 de CLAUDE.md (canales separados). Las dos sesiones escriben en el mismo repositorio: `git pull --rebase` antes de cada push, y cada sesión toca solo los archivos de su canal y su parte de `ESTUDIO/`.

### D-ESTUDIO-019 — 2026-12-06 — Retención: blindar el primer minuto y medio y ninguna caída brusca en la curva
- Estado: aprobada (Christian: «debemos mantener la retención el primer minuto y medio y no ver más bajadas bruscas en el gráfico de retención; apúntalo para todos los canales, es súper importante»).
- Qué: en todos los canales, todo guion y todo montaje se diseñan para que (1) la curva se mantenga lo más plana posible hasta el 1:30 y (2) no haya caídas bruscas en ningún punto del vídeo. Es requisito de entrega, no una mejora opcional. Procedimiento y lista de control: `PROTOCOLOS.md` §14.
- Definición de trabajo [supuesto, ajustable con datos]: «caída brusca» = pérdida de 5 o más puntos de audiencia en menos de 15 s, fuera de los primeros 30 s.
- Consecuencia: antes del 1:30 no va nada sin historia: ni bienvenida larga, ni petición de suscripción, ni aviso legal de más de una frase. La suscripción pasa a después del 1:30, unida a un bucle abierto. Esto ajusta en todos los canales la «suscripción temprana» de D-ESTUDIO-009 y la D-CTA v2 de Código Mafia (la sesión de Código Mafia debe aplicarlo en sus próximos guiones).
- Seguimiento: a las 48 h de cada publicación, curva de retención de Studio. Se apunta el % al 0:30 y al 1:30, y cada caída brusca con su minuto y su causa probable en el `RESULTADOS.md` del vídeo y en el `APRENDIZAJES.md` del canal. El siguiente guion evita esa causa.
- Alcance: todos los canales.

### D-ESTUDIO-020 — 2026-12-06 — Cada canal, su propio estilo de montaje y su propia voz
- Estado: aprobada (Christian: «este canal debe estar editado diferente a Código Mafia, diferente estilo, igual o más edición; cada canal personalizado con su estilo y su voz; ninguno tiene que sonar igual y ningún vídeo debe parecerse ni un poco, solo los del mismo canal en el estilo de edición»).
- Qué: cada canal tiene una identidad de montaje propia y reconocible (paleta, tipografías, transiciones, gráficos y animaciones, mapas, rótulos, recurso de bucle abierto, barra de capítulos, música, sonido, pantalla final) y su propia voz. Ningún recurso visual ni sonoro de un canal se reutiliza en otro con el mismo aspecto. Entre vídeos del mismo canal, el estilo se repite (es la marca); el contenido no.
- Nivel de edición: igual o mayor que el del último vídeo de Código Mafia (D-ESTUDIO-014/015), con los mismos mínimos de ritmo, variedad (AP-006), sincronía y retención (D-ESTUDIO-019).
- Dónde se define: sección «Estilo de montaje» del `ESTILO.md` de cada canal. El motor de montaje es común (código), pero cada canal usa su propio módulo de estilo; los recursos de Código Mafia (sellos, terminal, candado, «SIGUIENTE CASO», paleta rojo/amarillo, Inter Black, transición *whip*) son solo de Código Mafia.
- Amplía: D-ESTUDIO-010 (miniaturas propias por canal) al montaje y la voz. Para la voz: D-VOZ-JA en Jager Aviación.
- Alcance: todos los canales.

### D-ESTUDIO-020 — 2026-12-15 — Programación delegada en Muse («Jager») vía Google Drive
- Qué: Claude deja en Drive (`Código Mafia · Cola de publicación`) una subcarpeta por vídeo con ficha, miniaturas e instrucciones; Christian añade el .mp4 (y las miniaturas de Gemini); Muse programa en Studio, publica el comentario fijado, pone la pantalla final y deja capturas a 24/48 h. Ver `ESTUDIO/FLUJO_MUSE.md`.
- Por qué: Christian quiere automatizar la subida («quiero automatizar todo entre tú y Muse»). Limitación: el conector de Drive de Claude no sube archivos de más de ~7 MB, así que el vídeo lo sube Christian.
- Regla que se mantiene: un vídeo pasa a «programado» solo con confirmación (HECHO.txt de Muse o captura de Christian).

### D-ESTUDIO-021 — 2026-12-15 — Reels para TikTok e Instagram (decisión de Christian)
- Qué: además del vídeo largo de YouTube, Claude prepara Reels verticales para TikTok e Instagram y los deja en Drive (`04 · Reels` / `03 · TikTok` del canal) con su texto; Muse los publica.
- Alcance: TikTok e Instagram. **YouTube sigue sin Shorts** (D-ESTUDIO-005 se mantiene para YouTube salvo que Christian diga lo contrario).
- Sustituye en parte a: D-ESTUDIO-005 («solo vídeos largos; no se hacen Shorts»), que ya no aplica a TikTok/Instagram.

### D-ESTUDIO-022 — 2026-12-16 — Protocolo Muse como norma común (megaprompt de Christian)
- Qué: el megaprompt de Christian se guarda en `ESTUDIO/PROTOCOLO_MUSE.md` y se enlaza desde `CLAUDE.md` §5 para todos los chats. Fichas con canal y @usuario, audiencia y demás campos del formato.
- Corrige: D-ESTUDIO-021 en lo que toca a Código Mafia (no tiene TikTok ni Instagram: no se hacen Reels de Código Mafia).
- Pendiente de Christian: si La Ruleta Caliente y «Oficina 3D · Personal» entran en este estudio (choca con CLAUDE.md §0) y qué chat hace la prueba de los demás canales (D-ESTUDIO-018).

### D-ESTUDIO-023 — 2026-12-16 — El estudio también lleva la web y el contenido personal (decisión de Christian)
- Qué: el ámbito (CLAUDE.md §0) pasa de «solo canales de YouTube» a todo el contenido de Christian: canales de YouTube, perfiles de TikTok/Instagram, la web La Ruleta Caliente y «Oficina 3D · Personal». Cada uno, proyecto separado.
- Límite: el chat de Código Mafia sigue siendo solo de Código Mafia (D-ESTUDIO-018).
- Sustituye a: CLAUDE.md §0 «exclusivamente canales de YouTube».
- Pendiente: crear `CANALES/la-ruleta-caliente/` y `CANALES/oficina-3d-personal/` (IDENTIDAD, ESTADO_ACTUAL…) desde el chat que los lleve.

### D-ESTUDIO-024 — 2026-12-16 — Jager Stickman: Shorts en YouTube y Reels en Instagram; sin TikTok (decisión de Christian)
- Estado: aprobada (Christian, chat Operaciones Muse: «no hay TikTok para Stickman […] solo YouTube Shorts y Reels para Instagram»).
- Qué: los verticales de Jager Stickman van a YouTube Shorts (@JagerStickman) y a Instagram Reels (@jagerstickman). No hay TikTok de Stickman; Jager (Muse) ya lo sabe y no usa las horas de TikTok de sus fichas.
- Sustituye en parte a: D-ESTUDIO-005 (sin Shorts en YouTube) **solo para Jager Stickman**. Para los demás canales de YouTube sigue sin haber Shorts.

### D-ESTUDIO-025 — 2026-12-16 — Prueba de verticales ya; largos mañana; si funciona, un vertical al día por perfil (decisión de Christian)
- Estado: aprobada (Christian: «el contenido en vertical lo vamos a dejar ahora preparado para realizar una prueba en cada perfil o canal. Y si funciona, haremos un contenido vertical para cada día, para cada canal y perfil»).
- Qué: (1) hoy se deja en Drive un vertical de prueba por perfil, con ficha, para que Muse lo programe tras el ok de Christian; si no existe, se produce. (2) Los largos de YouTube los sube Christian el 17/12 desde el PC en privado a Studio y Muse los configura. (3) Si la prueba sale bien, un vertical diario por perfil.
- Quién hace cada vertical: Aviación (TikTok @jageraviacion + IG @jager_aviacion) y La Ruleta Caliente (@laruletacaliente ×2) → chat Operaciones Muse. Stickman → su chat (10 ya hechos). Oficina 3D · Personal (@elputojager + @elputochriis) → chat de la oficina (10 reels ya hechos, carpeta «Reels oficina»).
- [PENDIENTE] «para cada canal»: si incluye Shorts en los canales de YouTube que no son Stickman, choca con D-ESTUDIO-005; se pregunta antes de hacerlos.

### D-ESTUDIO-026 — 2026-12-16 — Las subidas empiezan el miércoles 16/12 a las 19:00; los verticales de la web, desde Operaciones Muse
- Estado: aprobada (Christian: «Tú desde aquí, y todo debe empezar a subirse miércoles a las 19»).
- Qué: (1) la prueba de verticales arranca hoy, miércoles 16/12 a las 19:00 (Europe/Madrid); fichas y carpetas de Drive actualizadas. (2) Los verticales de La Ruleta Caliente los hace el chat Operaciones Muse, no el chat «Página web de videochat».
- Sustituye a: las horas propuestas del jueves 17/12 (D-ESTUDIO-025).
- [PENDIENTE] si «todo» incluye que los largos de YouTube empiecen hoy, en vez de en enero (D-ESTUDIO-018).

### D-ESTUDIO-027 — 2026-12-16 — Todo el contenido vertical se hace en el chat Operaciones Muse; los largos, en el chat de cada canal
- Estado: aprobada (Christian: «en este chat generaremos todo el contenido en vertical de todos los canales y perfiles. Y los vídeos largos se generarán en el chat de cada canal correspondiente»).
- Qué: el chat Operaciones Muse produce y deja en Drive (con ficha y orden para Muse) todos los verticales:
  - Jager Aviación: TikTok @jageraviacion e IG @jager_aviacion.
  - La Ruleta Caliente: TikTok e IG @laruletacaliente (vídeos y fotos).
  - Oficina 3D · Personal: TikTok @elputojager e IG @elputochriis.
  - Jager Stickman: YouTube Shorts @JagerStickman e IG @jagerstickman (sin TikTok, D-ESTUDIO-024).
  Los chats de cada canal hacen solo los largos de YouTube.
- Límites que siguen vigentes: sin Shorts en los canales de YouTube que no son Stickman (D-ESTUDIO-005). Código Mafia no tiene TikTok ni IG, así que no lleva verticales (D-ESTUDIO-022).
- Lo ya entregado por otros chats se mantiene: Stickman (su cola en Drive) y los 10 reels de la oficina (hasta el 25/12). Desde la siguiente tanda, los hace este chat.
- Sustituye en parte a: D-ESTUDIO-011 («Jager Stickman se gestiona en su propio chat»), solo en lo vertical; y a D-001 de oficina-3d-personal (la producción de reels pasa a este chat).

### D-ESTUDIO-028 — 2026-12-17 — Largos en todos los canales ya; dos semanas programadas por canal
- Estado: aprobada (Christian, por medio de Jager: documento «CAMBIO DE NORMA PARA CLAUDE · largos en todos los canales · 17-12-2026»; y Christian en este chat: «lee toda la información y órdenes que te ha mandado Muse en Drive y créame los prompts para cada chat»).
- Qué: Código Mafia sigue siendo el canal principal, pero todos los canales suben vídeos largos ya, con un mínimo de dos semanas programadas (hasta el 31/12). Cada canal trabaja en su propio chat; los verticales, en Operaciones Muse (D-ESTUDIO-027).
- Sustituye a: D-ESTUDIO-016 y D-ESTUDIO-018 en lo de «los demás canales publican desde enero».
- Prompts de cada chat: `ESTUDIO/PROMPTS_CHATS_2026-12-17.md` (versiones completas para pegar en `ESTUDIO/PROMPTS_CHATS/`). Se crean chats nuevos para Jager Explica y Archivos Sagrados.
- Avisos que hay que aclarar con Christian: noticias aprobadas o no (los documentos de Jager se contradicen); no reutilizar guiones ya publicados (baraja, Roma, Arca); TikTok de La Ruleta Caliente parado por la advertencia del 17/12.

### D-ESTUDIO-029 — 2026-12-17 — Enganchar a la audiencia es la prioridad n.º 1 en todos los canales y perfiles
- Estado: aprobada (Christian: «Tenemos que ir mejorando todo lo que no hacemos bien y que se vea una mejora en los vídeos, en todos los canales y perfiles. Debemos ir mejorando ya y enganchando a la audiencia. Es lo más importante»).
- Qué: reglas comunes en `ESTUDIO/PROTOCOLO_ENGANCHE.md` (segundo 0 en verticales, primeros 30 s y conversión en largos, medición a las 24 y 48 h y una «mejora aplicada» por pieza). Cada chat lo aplica en su canal sin mezclar estilos (D-ESTUDIO-020).
- No se prometen cifras (CLAUDE.md §1): se miden y se mejoran.

### D-ESTUDIO-030 — 2026-12-18 — Cada vídeo (largo o vertical) se hace en el chat de su canal; Operaciones Muse solo coordina
- Estado: aprobada (Christian: «aquí no deberías de hacer vídeos […] Completa todo lo que te pide Muse, cada cosa en su chat. Cada vídeo se genera en cada chat de su canal»).
- Qué: el chat Operaciones Muse ya no produce vídeos. Su trabajo es leer lo que deja Jager en Drive, repartir cada encargo al chat de su canal (prompts y mensajes), dejar las órdenes para Jager en el buzón, vigilar el calendario y las métricas y mantener ESTUDIO/.
- Verticales por chat: Jager Aviación (TikTok + IG) → chat de Jager Aviación (herramienta: `CANALES/jager-aviacion/VIDEOS/2026-12-06_air-new-zealand-901-erebus/VERTICAL/`). Jager Stickman (Shorts + IG) → chat de Stickman. Oficina 3D · Personal → chat «Oficinas Jager». La Ruleta Caliente (TikTok + IG) → chat «Página web de videochat» (código del estilo en `CANALES/la-ruleta-caliente/VIDEOS/`).
- Sustituye a: D-ESTUDIO-027 (todos los verticales en Operaciones Muse) y a D-ESTUDIO-026 en lo de «los verticales de la web, desde Operaciones Muse». Lo ya entregado (Aviación 01–11, La Ruleta Caliente 01–07 y F1–F5) se queda como está.

### D-ESTUDIO-031 — 2026-12-18 — Christian delega en el plan de Jager
- Qué: Christian (18/12, 18:30): «Haz todo lo que diga muse y empieza a generar el contenido que le falte para llevarlo todo». Se ponen en marcha en cada chat de canal las órdenes virales de Jager del 18/12 (PLAN VIRALIZACIÓN, CAMBIOS URGENTES y una ORDEN VIRAL por canal), incluidos los verticales de apoyo, que se preparan pero no se publican sin aprobado de publicación.
- Por qué: Christian quiere resultados antes de fin de 2026 y delega la dirección en las órdenes de Muse.
- Límites que se mantienen: los temas que Jager marca como pendientes de Christian (cadáver de 1970, musaraña, GJ 725A) siguen fuera; TikTok de La Ruleta sigue parado; cada vídeo se hace en el chat de su canal (D-ESTUDIO-030). El aprobado general de publicación se dejó en el buzón el 18/12 a las 20:47 (APROBADO_2026-12-18_christian-delega-plan-viral.txt), con permiso expreso de Christian.

### D-ESTUDIO-032 — 2026-12-18 — Shorts de apoyo en YouTube y miniaturas de Código Mafia
- Qué: Christian (18/12, 20:55), en respuesta a «¿Aceptas que Jager Explica y Código Mafia hagan Shorts de apoyo en YouTube?» y a «¿Haces tú las miniaturas de Código Mafia?»: «Las miniaturas las haré yo, lo demás puedes hacerlo y si falta algo me dices». Se hacen los verticales/Shorts de apoyo derivados de cada largo que piden las órdenes virales de Jager (Código Mafia, Explica, Archivos, Historias Prohibidas), sacados del audio del largo. Las 12 miniaturas de Código Mafia 5–11 las hace Christian con Nano Banana. Se mantiene la foto F5 de La Ruleta.
- Sustituye en parte a: D-ESTUDIO-005 (no se hacen Shorts en YouTube) para estos Shorts de apoyo.
- Por qué: plan de viralización de Jager (18/12) y delegación de Christian (D-ESTUDIO-031).

### D-ESTUDIO-033 — 2026-12-20 — Operaciones Muse es el centro de control
- Qué: Christian (20/12): «A partir de ahora desde este chat controlaré todos los chats en los que trabajamos para no tener que ir entrando chat por chat; tú el trabajo de cada canal lo haces en su chat pero desde aquí lo comunicamos todo».
- Cómo funciona:
  - Cada vídeo se sigue produciendo en el chat de su canal (D-ESTUDIO-030 se mantiene).
  - Christian habla solo con Operaciones Muse. Aquí da sus aprobados, órdenes y decisiones, y desde aquí se reparten a cada chat con send_message.
  - Los chats de canal envían a Operaciones Muse sus preguntas para Christian y sus entregas, en vez de esperar a que él entre en su chat.
  - Un APROBADO dado aquí vale como aprobado de Christian para Jager.
- Por qué: Christian no quiere ir entrando chat por chat.

### D-ESTUDIO-034 — 2026-12-20 — MP4 grandes vía vidIQ
- Qué: Christian (20/12): «Sí, usa vidIQ».
  - Los MP4 que pasan del límite del conector de Drive (~7 MB) los sube cada chat de canal con vidiq_video_upload a la biblioteca de vidIQ de Christian.
  - El enlace firmado (caduca a los ~7 días; se renueva con el mismo uploadId) se deja en ENLACE_MP4.txt dentro de la carpeta de la pieza.
  - Jager lo descarga y lo sube a Studio.
- Por qué: Christian no tenía que subir cada MP4 a mano; los vídeos se quedaban bloqueados.
- Límites: el enlace solo va en Drive y entre chats, nunca en público. Solo para material no sensible.

### D-ESTUDIO-035 — 2026-12-20 — Shorts y largos en todos los canales; temas nuevos aprobados
- Qué: Christian (20/12): «Sí, shorts para todos y largos también, y sí, apruebo todo, pero tened en cuenta ya que deben dar mucho mejor resultado que hasta ahora».
  - Todos los canales de YouTube hacen Shorts además de largos. Aviación queda incluida.
  - Temas aprobados: La Maquinista (Código Mafia), el polizón de Abuya y el avión de Copacabana (Aviación). Se mantiene fuera Nacho Vidal, que no estaba en la pregunta por riesgo legal.
- Exigencia: cada pieza tiene que mejorar los datos del anterior del mismo canal y formato; si no, se cambia el enfoque (MÁQUINA ALTO RENDIMIENTO).
- Sustituye a: D-ESTUDIO-005, que queda anulada del todo; amplía D-ESTUDIO-032.

## D-ESTUDIO-036 · 21/12/2026 · Christian delega en Operaciones Muse la aprobación de todos los canales
- Qué: Christian, en el chat Operaciones Muse: «Sí, y asegúrate de que todo tenga contenido viral preparado para lograr el objetivo antes de finalizar el año. Tienes mi orden para aprobar y trabajar con todos los canales».
- Efecto: Operaciones Muse aprueba directamente las piezas de todos los canales que pasen las puertas de calidad (PROTOCOLO_ENGANCHE). Se mantienen los límites del CLAUDE.md: no se toca lo publicado salvo orden concreta, no se inventan datos y se respeta la veracidad. Los gastos de créditos siguen el orden de prioridad: Camorra → Aviación → Código Mafia → HP → resto.
- Primer uso: APROBADO_2026-12-21_christian-delega-aprobacion-todos-los-canales.txt. Cubre 34 reels de Oficina (sin el ep34), títulos de Stickman, Maestro, Shorts a las 19:30, Camorra, enero de CM, Aviación y HP, Explica, Archivos y La Ruleta.
- Amplía: D-ESTUDIO-033.

## D-ESTUDIO-037 · 21/12/2026 · Los largos son la prioridad: rehacer el empaquetado de los publicados y puntuar antes de publicar
- Qué: Christian: «Los largos hay que viralizarlos, son lo más importante» y «sí, cámbialo y ajústalo para los siguientes».
- Datos (API de YouTube, 21/12 ~19:45): los Shorts tienen entre 1.206 y 1.396 vistas; los largos, entre 4 y 90. Spanair: unas 1.800 impresiones con un 2,6 % de CTR. Urquijo: unas 1.200 con un 0,9 %. Anillos: unas 1.100 con un 1,8 %. [INTERPRETACIÓN] El fallo principal es el clic, no la exposición.
- Decisión:
  - Se rehacen el título y las miniaturas A/B de 6 largos ya publicados: Spanair, Urquijo, Anillos, AK-47, Narcopuertos y Vulchan (APROBADO_2026-12-21b).
  - Desde ahora, ningún largo sale sin título y miniaturas puntuados con vidIQ frente a referentes del mismo tema.
  - Los Shorts se cortan del largo y empujan hacia él: vídeo relacionado, comentario fijado y final abierto.
- No sustituye ninguna decisión anterior; amplía PROTOCOLO_ENGANCHE.

## D-ESTUDIO-038 · 22/12/2026 · Formato «porqués», Shorts palabra a palabra y prioridad a seguidores
- Qué: Christian (22/12, tras la referencia @resultaaquee y la prueba antes/después de Stickman): «Apruébalo todo y créalos y dales prioridad de subida; necesitamos que me sigan y suscriban en los perfiles de Oficina y en YouTube».
- Decisión:
  - Se producen YA los 4 largos de «porqués»: Stickman «8 cosas RARAS que hace tu cuerpo», Explica «COCINA», Archivos «La BIBLIA DEL DIABLO y otros 5 objetos», Aviación «Por qué el avión hace ese ruido». Van a la **primera fecha libre** (nunca 24, 25 ni 31/12); si chocan con una pieza ya programada de menor demanda, el nuevo va antes y el otro se retrasa.
  - Formato DESPUÉS en todos los Shorts nuevos de todos los canales: subtítulos de una palabra cada vez y cambio de imagen en cada frase (máx. 2,5 s), cada canal con su propio estilo visual. Lo ya entregado no se toca.
  - Objetivo de crecimiento: seguidores en Oficina (TikTok @elputojager, IG @elputochriis, YouTube Jaggerbomb) y suscriptores en YouTube. Llamada a seguir/suscribirse en el momento de máximo interés (no al principio), pantalla final con suscripción, comentario fijado y series con «parte 2».
- Límites: sin promesas de resultado; datos verificados; nada se publica sin orden en el buzón.
- Amplía: D-ESTUDIO-036 y 037.

## D-ESTUDIO-039 · 22/12/2026 · Objetivo de dinero: entrar en el Programa de Socios antes del 01/02/2027
- Qué: Christian (22/12): «Empieza ya a ganar dinero».
- Hecho: [HECHO, blog.youtube «YouTube Partner Program updates 2027»; varios medios] desde el 01/02/2027 la entrada al YPP pasa a 1.000 subs + 8.000 h (o 20 M de vistas de Shorts en 90 días). Hoy son 1.000 subs + 4.000 h (o 10 M). Las horas de Shorts del feed no cuentan.
- Situación: Aviación 1.140 subs (API) y ~3.500 h [DATO JAGER] → faltan ~500 h. Código Mafia 457 subs (API) y ~5.177 h [DATO JAGER] → faltan ~543 subs. El resto de canales está lejos.
- Decisión: Aviación y Código Mafia son la prioridad para llegar antes del 01/02. Recopilatorios largos (20-40 min) con material ya hecho para sumar horas a 0 créditos; Shorts enlazados al largo; razón concreta para suscribirse.
- Limitación: sin garantía; las cifras de horas hay que confirmarlas en Studio › Ganar dinero.

## D-ESTUDIO-040 · 22/12/2026 · Un solo plan diario para Jager y calendario congelado
- Qué: Christian (22/12): «Está todo empeorando; esto debe cambiar ya desde mañana».
- Diagnóstico [INTERPRETACIÓN]: el 22/12 no salieron 3 de 4 estrenos con las carpetas completas. En 48 h el buzón recibió decenas de ORDEN/AVISO que se sustituían entre sí. Es probable que el volumen y los cambios de fecha estén haciendo fallar la ejecución.
- Decisión:
  - Jager recibe UN archivo al día, PLAN_DIA_AAAA-MM-DD, con la lista completa de lo que se publica. Manda sobre cualquier orden anterior. Los detalles siguen en la FICHA_VIGENTE de cada carpeta.
  - Jager responde con HECHO_DIA (publicado o no, y motivo).
  - Calendario congelado: no se mueven fechas salvo para recolocar lo atrasado o por un error.
  - Cada día, a las 19:20, comprobación con la API y aviso a Christian si algo no ha salido.
- Sustituye: la práctica de una orden por pieza.

## D-ESTUDIO-041 · 22/12/2026 · Títulos, miniaturas, escaparate y guion como estrategia
- Qué: Christian (22/12): «Debemos potenciar títulos y miniaturas, de todo, y en perfiles y canales. Es súper importante. Y un buen guion, siempre, no hacerlos aleatoriamente. El guion es una estrategia, en palabras, pensada para retener y conseguir lo que se quiere».
- Decisión: secciones 5, 6 y 7 de PROTOCOLO_ENGANCHE como norma de obligado cumplimiento. Cada ficha nueva incluye la estrategia del guion, los 5 títulos candidatos con su comparación y la miniatura que completa el título. Cada chat audita su canal o perfil (escaparate) y propone mejoras para que Jager las aplique.
- Amplía: D-ESTUDIO-038 y la puerta viral del 22/12.

## D-ESTUDIO-042 · 23/12/2026 · Motor de montaje 2.0 en todo lo nuevo
- Qué: Christian (23/12): «Debes añadir cosas que antes no podías hacer con código. Más edición, más todo… aplícalo en todo lo que hacemos».
- Comprobado: Chromium headless con WebGL 2.0 (3D) y ffmpeg con minterpolate, lut3d, zoompan y tmix funcionan en el entorno.
- Decisión: la norma ESTUDIO/MOTOR_MONTAJE_2.md es obligatoria en toda pieza nueva de todos los canales: mundo 3D/2.5D en el gancho y la revelación, tipografía cinética, diseño de sonido sincronizado, acabado (desenfoque de movimiento, LUT, grano), 3 versiones del gancho y reencuadre inteligente a vertical. Coste: 0 créditos.
- Límites: veracidad («Recreación» rotulada), sin caras reales, separación de canales, y lo ya programado no se rehace.
- Amplía: D-ESTUDIO-041.

## D-ESTUDIO-043 · 23/12/2026 · Motor 3D en el largo entero, miniatura B en 3D y título antiscroll
- Qué: Christian (23/12): «Los vídeos largos de todos los canales también deben utilizar el motor 3D dinámico profesional con zooms, cambios de escena, transiciones, música, sonidos y textos… y probaremos algún formato de miniatura así también y título impactante para crear clics y antiscroll».
- Decisión: ampliación de MOTOR_MONTAJE_2.md:
  - el motor se aplica a TODO el largo (movimiento constante, cambio cada 4-8 s, transiciones motivadas, música por debajo de la voz, sonido y textos);
  - los largos producidos y sin publicar se pueden rehacer como v2 a 0 créditos;
  - la miniatura B de cada largo nuevo se renderiza en 3D y se prueba en A/B;
  - el título se elige entre 5 frente al top 5, sin clickbait falso.
- Amplía: D-ESTUDIO-041 y 042.

## D-ESTUDIO-044 · 23/12/2026 · Miniaturas: reinicio con método «lo que convierte»
- Qué: Christian (23/12): «¿Por qué sigues haciendo miniaturas como las de Stickman si ves que no ha funcionado ninguna? No convierten; hay que hacer miniaturas que conviertan junto al título».
- Datos: CTR de los largos con muestra entre el 1,4 % y el 4,4 % (Studio, 22/12). [INTERPRETACIÓN] Las miniaturas actuales no compiten con las del nicho.
- Decisión:
  1. Fuera el estilo dibujado o plano en las miniaturas de los canales que no son Stickman.
  2. Cada canal estudia las 10 miniaturas con más vistas de su nicho en castellano de los últimos 12 meses (YouTube Data API: título, vistas, enlace de la miniatura) y escribe el patrón en su ESTILO.md: qué se ve, encuadre, color, texto, emoción.
  3. Cada largo lleva 3 miniaturas nuevas según ese patrón: imagen fotorrealista o 3D de cine, un solo foco enorme, contraste fuerte, como mucho 3 palabras, y una flecha o círculo solo si señala algo. Se eligen 2 para el A/B, por escrito y junto con el título: la miniatura completa la promesa del título, no la repite.
  4. Límites que no cambian: sin caras reales de víctimas ni de investigados, sin logos y sin imagen falsa presentada como real (la recreación va rotulada en el vídeo).
  5. Se miden a los 7 días y lo que no supere el CTR medio del canal se cambia.
- Sustituye: la práctica de miniaturas ilustradas en todos los canales menos Stickman.

## D-ESTUDIO-045 · 23/12/2026 · Clickbait agresivo permitido, siempre que sea verdad
- Qué: Christian (23/12): «Hay que hacer clickbait si hace falta, pero debemos conseguir muchísimos clics y vistas y retención altísima».
- Decisión: se permite el clickbait AGRESIVO en títulos y miniaturas: hueco de curiosidad, exageración emocional, MAYÚSCULAS, preguntas provocadoras, cifras de choque, «nadie te cuenta», «lo que pasó después»…, SIEMPRE que lo que promete esté en el vídeo y sea verdad.
- Límites (no cambian): no se afirma lo que no consta (veracidad, CLAUDE.md §6); nada de metadatos engañosos (la política de spam de YouTube los penaliza y pone en riesgo la monetización); sin caras reales de víctimas ni de investigados.
- Para la retención, la promesa se paga pronto y bien (pago parcial antes de 0:30) y se abren bucles nuevos.
- Sustituye: la frase «sin clickbait» de D-ESTUDIO-043 (ahora es «sin clickbait FALSO»).

## D-ESTUDIO-046 · 23/12/2026 · 3D como base del vídeo; banco de imágenes (Pixabay) solo como apoyo
- Qué: Christian (23/12): «¿No me has dicho que utilizarían motor 3D? ¿Por qué cogen imágenes de Pixabay?».
- Hecho: las v2 «MOTOR2» de varios canales ponen capas 3D (mapas, tableros, esquemas) sobre el montaje anterior, que sigue lleno de vídeo de banco (Pixabay). Código Mafia encontró planos de banco que no correspondían al caso (juzgado y policía de EE. UU.).
- Decisión:
  1. En todo largo y vertical NUEVO, la base visual es animación propia (3D, mapas, esquemas, maquetas, tableros, tipografía cinética). El vídeo de banco es apoyo: como mucho el 25 % del tiempo y solo si muestra el tipo de lugar correcto (país, época, objeto). Nunca juzgados, policías, uniformes ni matrículas de otro país.
  2. En las v2 de piezas ya programadas, se sustituyen por 3D o grafismo los planos de banco que no correspondan, y se baja el banco todo lo que permita el tiempo de render antes de su fecha. Si no da tiempo, se quitan al menos los planos erróneos.
  3. Cada ficha indica el % de banco y que se ha revisado el país y la época de cada plano.
- Amplía: D-ESTUDIO-042 y 043.

## D-ESTUDIO-047 · 23/12/2026 · MOTOR 3D obligatorio en todo; el montaje antiguo queda prohibido
- Qué: Christian (23/12, 21:00): «Se está haciendo todo en el motor 3D, asegúrate de eso, de innovar con lo máximo que puedas hacer; nuevo motor 3D obligatorio, nada del antiguo con efectos, se hace bien hecho».
- Decisión:
  - Toda pieza nueva o rehecha, en todos los canales y perfiles (largos, verticales, Shorts y reels), se monta con escenas 3D reales: cámara 3D con perspectiva, paralaje, profundidad de campo y luz.
  - Queda PROHIBIDO lo antiguo: fotos o clips de banco con efectos encima (Ken Burns, zooms 2D, rótulos sobre stock) como base del vídeo.
  - Estándar mínimo, medido en cada ficha:
    1. ≥75 % del tiempo en escena 3D propia; banco ≤25 % y solo si es del lugar o la época exactos.
    2. Cámara siempre viva; cambio de encuadre cada 3-6 s; ningún plano quieto de más de 4 s.
    3. Acción sincronizada con la frase: lo que dice la voz pasa en pantalla en ese momento.
    4. Variedad: no se repite el mismo tipo de escena dos veces seguidas.
    5. Sonido diseñado (ambiente, golpes, transiciones) y música por bloques a −18/−22 dB bajo la voz.
    6. Acabado: LUT, grano y desenfoque de movimiento; volumen a −14 LUFS y pico ≤ −1,5 dBTP.
    7. Recreación rotulada y sin caras reales.
  - Innovación obligatoria: cada chat incorpora en cada pieza al menos una técnica nueva respecto a su pieza anterior y la anota en la ficha («Novedad 3D: …»).
  - Se comparte lo que funciona entre chats; es técnica, no contenido, así que no rompe la separación de canales:
    - cámara 3D por capas con paralaje real (Stickman MOTOR3D);
    - mundos 3D reutilizables con caché (CM);
    - dioramas 3D (HP);
    - escenas sincronizadas con la palabra (Explica);
    - auditoría de planos quietos a 5 fps (Aviación).
  - Prioridad para rehacer: por fecha de publicación. Lo ya publicado no se toca; lo ya programado en Studio lo decide Christian.
- Límites: veracidad, sin caras ni logos reales y separación de contenidos entre canales. Sin créditos de pago salvo que Christian lo apruebe.
- Amplía: D-ESTUDIO-042, 043 y 046.
- Ampliación de D-ESTUDIO-047 (23/12, 22:55), a partir del hallazgo de Código Mafia: el banco que quede (≤25 %) se revisa fotograma a fotograma antes de entregar. Lugar, país, época, uniformes y cuerpos policiales tienen que ser los del caso. Si no se puede identificar, se veta y pasa a 3D propio. Ejemplos detectados: un coche patrulla extranjero, la bahía de Tokio presentada como Valencia y la Policía Municipal en una detención de la Nacional.

## D-ESTUDIO-048 · 24/12/2026 · Muse genera 2 miniaturas potentes por vídeo
- Qué: Christian (24/12): «Dile a Muse que siempre te genere un par de miniaturas potentes de clickbait fuertes e impactantes, sin mentir, de lo que va a ser el vídeo, ya listas para subir, con texto de enganche y no mucha basura visual, que no se note que es IA, siempre limpia y profesional y relacionada con el tema y el estilo del canal».
- Decisión:
  - Para cada vídeo largo (y la portada de cada Short), Jager/Muse genera 2 miniaturas, A y B, listas para subir: 1280×720 (o 1080×1920 para la portada), JPG de menos de 2 MB.
  - Criterios obligatorios:
    1. Una sola idea potente, de choque o curiosidad, que sale del vídeo y no miente (D-045).
    2. Texto de enganche de 1-3 palabras, grande y legible en el móvil, que complete el título sin repetirlo.
    3. Limpia: un sujeto, fondo simple, contraste alto, sin acumular elementos.
    4. Que no parezca IA: nada de manos raras, texto deformado, piel de plástico ni brillo artificial; acabado fotográfico o 3D profesional.
    5. Estilo y paleta del canal, que se reconozca su identidad.
    6. Sin caras reales de víctimas ni investigados, sin logos ni marcas; las recreaciones, sin fingir que son fotos reales.
    7. A y B con ideas distintas (no la misma imagen con otro texto), para la prueba A/B de Studio.
  - Flujo:
    - El chat de cada canal deja en la carpeta del vídeo un BRIEF_MINIATURAS.txt: título, promesa, 3 datos verificados, textos permitidos y prohibidos, y estilo.
    - Muse genera MINIATURA_A_MUSE.jpg y MINIATURA_B_MUSE.jpg en esa carpeta.
    - El chat las revisa (veracidad y legibilidad) y Operaciones las aprueba.
    - Las miniaturas 3D del chat quedan como reserva o tercera opción.
- Límites: veracidad; sin promesas de resultado; la publicación sigue necesitando la orden del plan del día.
- Amplía: D-ESTUDIO-044 y 045.
- Ampliación de D-048 (24/12): Christian: «Y luego eliges la más potente».
  - Operaciones compara las 2 de Muse con las del chat y elige la más potente como miniatura PRINCIPAL (A).
  - Criterios de elección:
    - legibilidad en el móvil a tamaño pequeño;
    - una sola idea clara;
    - curiosidad o choque frente al top 5 del tema (API);
    - que encaje con el título;
    - veracidad.
  - La segunda mejor va como B en «Probar y comparar». La elección y su motivo quedan escritos en la ficha.

## D-ESTUDIO-049 · 26/12/2026 · Estilo «película 3D» en todos los canales + logo del canal en la bienvenida
- Qué: Christian (26/12): «Dile a todos los chats que utilicen el logo del canal correspondiente que están en Drive para la bienvenida de cada canal y que hagan los vídeos como el de prueba que hemos hecho en Código Mafia, así todos». Antes, en el chat de CM, sobre el gancho película de Camorra v4.3: «Mucho mejor, así deben de ser todos o incluso mejor aún».
- Decisión:
  1. ESTILO PELÍCULA 3D (referencia: CM Camorra v4.3, gancho 0:00-0:23).
     - Guion visual plano a plano: un plano por frase, con personajes 3D sin cara reconocible.
     - Acción y cámara de cine: travellings, contraplanos, planos generales y detalles.
     - Escenarios del caso o del tema, con luz y atmósfera.
     - Siguen vigentes las normas de D-047: veracidad, «RECREACIÓN», sin caras reales ni logos ajenos.
     - Calendario:
       - ganchos (0:00-0:30) en película para todo lo que sale en los próximos días, con 24 h de margen;
       - vídeos completos en película desde enero.
  2. LOGO DEL CANAL EN LA BIENVENIDA. Cada chat usa el logo oficial de su canal que está en Drive.
     - Animado en 3D, de 1-1,5 s y con su sonido.
     - Va DESPUÉS del gancho (hacia 0:05-0:10), nunca en el segundo 0. [INTERPRETACIÓN] Los datos del 23-25/12 muestran que la mayoría abandona en el 0:02, así que el gancho va primero.
     - Si un chat no encuentra el logo en Drive, lo dice y no lo inventa.
- Límites: lo publicado no se toca; lo programado en Studio lo decide Christian; sin créditos de pago salvo aprobación.
- Amplía: D-ESTUDIO-047 y 048.
- Excepción a D-049 (26/12): Oficina 3D · Personal NO lleva logo en la bienvenida y mantiene su estilo actual (Christian, en el chat de Oficina: «No, para aquí no hay logo»).
- Aclaración de D-049 (26/12, Christian: «El logo es solo para los canales de YouTube»): el logo en la bienvenida va SOLO en los 6 canales de YouTube (CM, Aviación, HP, Explica, Archivos, Stickman). Sin logo en La Ruleta (IG/TikTok) ni en Oficina. El estilo película 3D sigue valiendo para todos.

## D-ESTUDIO-050 · 26/12/2026 · Programar lo más nuevo + clics semilla reales + 2 formatos nuevos a prueba
- Qué (Christian, 26/12 ~13:40, chat Operaciones Muse): Muse programa en todos los perfiles la versión más nueva de cada pieza, con prioridad para el 26 y el 27/12. Títulos directos y miniaturas limpias que complementan el título. «Clics semilla» para ganar impresiones. Formatos nuevos a probar:
  - A) «Dato absurdo, explicado en serio» → Jager Explica (3 verticales: 27, 28 y 29/12 a las 13:00).
  - B) «Saca más a tu IA» (consejos para guardar y compartir) → Oficina 3D · Personal (3 reels + carrusel IG: 27, 28 y 29/12).
- Canal asignado por Operaciones como supuesto explícito y reversible (Explica: línea de ciencia y explicación; Oficina: el personaje en la oficina). Christian puede cambiarlo. Son [HIPÓTESIS] por probar, con métricas a 2 h y 24 h (vistas, % que se quedó, guardados, compartidos).
- «Clics semilla» = solo tráfico real con los medios propios de cada canal: historia, Comunidad, comentario fijado, Short → largo. Quedan prohibidos los bots, la compra de clics y los grupos de intercambio.
- Orden en Drive: ORDEN_2026-12-26_1345_PROGRAMAR-LO-MAS-NUEVO… (19TQObJhOxiU4Qpq4CdIY5qDcvQ4zfj_V). Encargos enviados a los chats de Explica y Oficina.
- Límites: lo publicado no se toca; nada el 31/12; si una versión tuvo errores de veracidad, la anterior no vale como alternativa.
- Enmienda a D-050 (26/12, 17:20, Christian: «Promocionar lo hago yo y solo promocionaré mis perfiles personales»): queda anulado el punto de «clics semilla» a cargo de Muse. Muse no hace historias, posts de Comunidad ni reposts de promoción; la promoción la hace Christian, solo en sus perfiles personales. Se mantienen el comentario fijado, el vídeo relacionado y los verticales de cada ficha en su propio canal. Orden en el buzón: CAMBIO_DE_NORMA_2026-12-26_1720.

## D-ESTUDIO-051 · 26/12/2026 · Christian sube todo; Operaciones lleva el control
- Qué (Christian, 26/12 ~21:35): «Ahora lo subo yo todo, debes llevar un control de todo porque no lo hará Muse, lo haré yo».
- Muse/Jager deja de subir y programar. Lo ya programado no se toca; Muse debe entregar la lista para evitar duplicados (CAMBIO_DE_NORMA_2026-12-26_2140).
- Operaciones lleva ESTUDIO/CONTROL_SUBIDAS.md: por fecha, archivo exacto, título, miniatura y estado (☐ / ✅ / ⚠ / ⏳). Lo actualiza con cada entrega y lo comprueba con la API cada noche.
- Los chats entregan a Christian (hoja PARA_CHRISTIAN… USAR ESTE) y avisan a Operaciones; ya no dejan órdenes a Jager para programar.
- Sustituye: la función de publicación de Muse en D-ESTUDIO-027/036/040. D-048 (miniaturas generadas por Muse) queda [PENDIENTE de confirmar con Christian].

## D-ESTUDIO-052 · 26/12/2026 · Operaciones gestiona todos los chats y lleva el calendario de subidas
- Qué (Christian, 26/12 ~21:45): «Aquí serás el agente que gestionará todos los chats y llevará el calendario de subidas».
- Este chat coordina los 8 chats (CM, Aviación, HP, Explica, Archivos, Stickman, Oficina, Ruleta), revisa sus entregas, mantiene ESTUDIO/CONTROL_SUBIDAS.md como calendario único y le pasa a Christian cada día lo que tiene que subir.
- Tareas programadas: revisión cada 3 h (trig_01DqKvJjZfwY9uKRdbJBSfS3, actualizada a D-051/052; datos de la API entre las 21:00 y las 22:00) y lista diaria de subidas a las 10:43 de Madrid.
- Sigue sin producir aquí (D-030/033). Amplía D-051.

## D-ESTUDIO-053 · 26/12/2026 · Títulos y miniaturas: los decide Operaciones y las imágenes las hace Christian con Gemini
- Qué (Christian, 26/12 ~21:50): «Yo haré las miniaturas con Gemini y tú tendrás las skills para hacer títulos y miniaturas y seleccionar la mejor combinación, y no como Muse, que los ponía muy largos y no convertían».
- Operaciones decide el título final, el concepto y el texto de las miniaturas A/B y el prompt para Gemini, y elige la combinación. Christian genera las imágenes con Gemini y añade el texto.
- Reglas en `.claude/skills/titulos-miniaturas/SKILL.md`: título de 40-55 caracteres (máximo 60), una sola promesa, 1-3 palabras en la miniatura que completan el título, sin parecer IA y sin mentir.
- Los chats de canal proponen; el título y las miniaturas finales salen de Operaciones. Lo ya publicado no se cambia sin orden expresa de Christian.
- Sustituye: D-ESTUDIO-048 (miniaturas de Muse).

## D-ESTUDIO-054 · 26/12/2026 · Los vídeos terminados se entregan a Christian por el chat de Operaciones, no en Drive
- Qué (Christian, 26/12 ~21:55): «Los vídeos terminados no los subas a Drive, envíalos por este chat para que los descargue», «en orden por canal».
- Flujo: cada chat manda a Operaciones (send_message) el enlace de descarga directa (vidIQ firmado) de cada vídeo terminado. Operaciones lo descarga, comprueba que es un MP4 y se lo envía a Christian por este chat, ordenado por canal (Aviación, CM, HP, Explica, Archivos, Stickman, Oficina, Ruleta) y por fecha. Si pasa de 400 MB, se recomprime a 1080p sin cambiar el contenido. Después se borra del contenedor.
- En Drive siguen solo las hojas de texto (PARA_CHRISTIAN, fichas), sin subir MP4.
- Carpeta local de paso: SUBIDAS/ (fuera de git).

## D-ESTUDIO-055 · 26/12/2026 · Puerta de calidad antes de producir y antes de entregar; documentales con imágenes reales con licencia
- Qué (Christian, 26/12 ~22:00): «¿Esto qué mierda de vídeos son?… antes de entregarme nada pregúntate si tiene opciones de viralizar en millones, si entretiene, si retiene y si título y miniatura cumplen… usa imágenes de los temas reales o imágenes con sentido, y ayúdate de las animaciones con el modo película… cada canal un formato diferente… pregúntate si lo verías hasta el final… crea multiskills de YouTube».
- Comprobación de Operaciones [HECHO, hoja de contactos]: el Short del wombat y Cocina v2.4 usan figuras primitivas (cubos, bolas, tubos) en lugar de animales y objetos creíbles. No se entregan.
- Decisión:
  - Skills nuevas `documental-viral` (proceso completo y formato por canal) y `control-calidad-video` (puerta eliminatoria), además de `titulos-miniaturas`.
  - Nada se produce ni se entrega sin pasar la puerta.
  - Prioridad: material real con licencia y recreaciones de calidad cinematográfica; el 3D por código, solo para diagramas.
  - Menos volumen y más calidad.
- Sustituye en parte: D-ESTUDIO-047 (motor 3D obligatorio con ≥75 % de 3D propio), que pasa a «material real con licencia + recreación de calidad». [PENDIENTE: confirmar con Christian el presupuesto de banco de vídeo y de créditos de vídeo generativo.]

## D-ESTUDIO-056 · 26/12/2026 · Un largo por semana y por canal
- Qué (Christian, 26/12 ~22:10): «Un largo por semana y por canal».
- Día fijo por canal, a las 19:00: lun Explica · mar Aviación · mié Archivos · jue CM · vie Stickman · sáb HP · dom reserva. Shorts: 2-3 sacados de cada largo (el primero a las 19:30 del mismo día; los demás, a las 13:00 de esa semana).
- Solo sale lo que pase la puerta D-055. Si no hay pieza que la pase, esa semana el canal no publica largo.
- Lo ya producido pasa a ser reserva: sale en el hueco de su canal si pasa la puerta (o tras reforzarlo con imágenes reales).
- Motivo añadido: política de YouTube sobre contenido «no auténtico» (en serie o de plantilla), ver ESTUDIO/REFERENCIAS/INVESTIGACION_DOCUMENTALES_VIRALES_2026-12-26.md.
- Sustituye: el ritmo diario de largos (D-ESTUDIO-040 y los PLAN_DIA). Días asignados por Operaciones (decisión reversible).
- Enmienda a D-056 (26/12, ~22:20, Christian: «Salen todos el mismo día»): los largos semanales de los 6 canales salen el MISMO día. Operaciones fija el sábado a las 19:00 como supuesto reversible; el primero, el 02/01/2027. Hasta entonces no sale ningún largo. Shorts: 19:30 del sábado y 13:00 de los días siguientes.
- Aclaración de la norma de logos (26/12, Operaciones, reversible): la librea o el logo del avión REAL del suceso se permiten solo en fotos de documentos oficiales de dominio público (p. ej., el informe NTSB AAR-89/03), rotulados con la fuente. Siguen prohibidos en recreaciones, en fotos de banco y en cualquier imagen de otra aerolínea.

## D-ESTUDIO-057 · 26/12/2026 · Recreaciones sin gastar créditos
- Qué (Christian, 26/12 ~22:25): «No, hazlo recreado sin gastar». No se autorizan créditos de vídeo generativo (Veo/Kling vía vidIQ, ElevenLabs vídeo).
- Cómo se recrea gratis, sin formas primitivas:
  1. Fotos reales libres con movimiento: parallax 2,5D (separar planos), zooms lentos, recorridos sobre la foto.
  2. Modelos 3D gratuitos con licencia: Poly Haven (CC0: modelos, texturas y HDRI), NASA 3D Resources (dominio público), Sketchfab con licencia CC descargable (con atribución), Kenney y otras bibliotecas CC0. Iluminación HDRI y materiales PBR en el motor 3D propio.
  3. Documentos, mapas y cronologías animados.
  4. Personas: siluetas a contraluz o de espaldas con modelos realistas CC0, o fuera de plano (manos, objetos, lugares). Nunca maniquíes de cápsula.
- Se mantiene la puerta D-055. Ampliación de la skill documental-viral §3.
- Enmienda 2 a D-056 (26/12, ~22:30, Christian: «Viernes a las 19»): el día común de los largos es el VIERNES a las 19:00 (sustituye al sábado). Primer viernes: 01/01/2027, con entrega límite el 31/12 a las 13:00; lo que no llegue, al 08/01.

## D-ESTUDIO-058 · 26/12/2026 · Alto: no sale nada hasta tener nivel de canal grande
- Qué (Christian, 26/12 ~22:35): «No sale nada hasta que hagamos las cosas como un canal grande de millones».
- Los 6 canales de YouTube no publican ni largos ni Shorts (incluidos el Short de Venus del 28/12 y los largos del viernes 01/01) hasta que una pieza pase la puerta D-055 más el nivel B+ (comparada en 5 puntos con una referencia de más de 1 M del mismo nicho) y Christian la apruebe.
- Supuesto de Operaciones: el alto se aplica a los 6 canales de YouTube. Oficina 3D · Personal y La Ruleta siguen con lo que Christian ya aprobó en sus chats, salvo que diga lo contrario.
- El ritmo de un largo semanal el viernes a las 19:00 (D-056) se mantiene como formato para cuando haya piezas que pasen.
- Los chats siguen produciendo, sin plazo de publicación, una pieza piloto por canal a nivel de canal grande.

## D-ESTUDIO-059 · 26/12/2026 · Prueba de contenido por canal con el proceso viral completo
- Qué (Christian, 26/12 ~22:45): prueba de contenido para cada canal. Proceso completo: tema con demanda, ángulo único, gancho de 0-2 s, guion de retención, ritmo de cortes, visual 3D, voz, subtítulos, título y miniatura sin repetir, A/B, Short de apoyo, comentario, analítica y corrección. Guiones visuales antes de hacer nada (textos, animaciones, transiciones y sonidos sin repetir). Investigar antes los canales grandes. Antes de entregar: «¿lo verías?, ¿te irías antes del minuto y medio?». Único, interesante, viral. **Largos de 12-15 min; verticales de menos de 1 min.**
- Skill nueva `guion-visual`. Cambios en `control-calidad-video`: 1:30, duración y variedad.
- Cada chat entrega a Operaciones, en este orden y sin producir hasta tener el visto bueno: (1) investigación de 3 referencias de más de 1 M, (2) ficha con demanda y ángulo único, (3) guion de 12-15 min, (4) guion visual plano a plano. Después, escena de prueba (0-30 s + 20 s) con la puerta B+. Después, el montaje completo.
- Red: añadidos al entorno (con aprobación de Christian) www.youtube.com, kenney.nl, sketchfab.com, media.sketchfab.com, images.nasa.gov, images-assets.nasa.gov, polyhaven.com y dl.polyhaven.org.
- Añadido a D-059 (26/12, Christian: «Hay que hacer vídeos que quieran ver la mayoría de gente sin conocer el tema, que llamen la atención, que triunfen»): criterio eliminatorio de ATRACTIVO MASIVO en guion-visual (ficha) y control-calidad-video (A2). Se descartan los temas de nicho que solo interesan a quien ya los conoce.

## D-ESTUDIO-060 · 26/12/2026 · Plan de choque basado en nuestros propios datos
- Qué (Christian, 26/12 ~22:50): «Tienes muchos datos guardados… saca un buen vídeo ya de una vez».
- Datos: ESTUDIO/REFERENCIAS/TOP_VIDEOS_POR_CANAL_2026-12-26.md.
- Decisión, con la puerta D-055/058/059 en pie:
  1. PIEZA BANDERA: Código Mafia, ALCASEC 2 (Operación WAYRA) como largo de 12-15 min con la fórmula de sus éxitos (caso español, poder o tecnología, material real o de banco con licencia, revisado plano a plano). Continúa el Alcasec del 06/12 (15 K). Objetivo: viernes 01/01 a las 19:00, si pasa la puerta.
  2. Aviación: volver a los SHORTS de curiosidad que hicieron 25-65 K (además del largo piloto).
  3. HP: caso español famoso al estilo de «La viuda negra de Valencia».
  4. Banco de vídeo y fotos con licencia, revisado plano a plano (lugar y época correctos), vuelve a estar PERMITIDO junto al material real libre: el 3D obligatorio (D-047) queda sustituido.
- Sin promesas: es la apuesta con más probabilidad según nuestros datos, no una garantía.
- Añadido a D-058 (26/12, Christian: «Si no tienes opción de montarlo mejor que la competencia, no se monta; recoge todo lo bueno y móntalo para superar a la competencia en vistas»): la puerta B+ exige SUPERAR a la referencia en al menos 2 de 5 puntos sin quedar por debajo en ninguno, y se comprueba también sobre el guion visual antes de producir.
- Añadido a D-059 (26/12, Christian: «deben estar editados como los youtubers más grandes editan para retener y viralizar»): sección 4b «Edición estilo grandes youtubers» en guion-visual (interrupciones cada 3-7 s, capas, J/L-cut, sincronía musical, diseño sonoro, recursos de énfasis, etalonaje, subtítulos dinámicos, bucles en pantalla).
- Confirmado por Christian (26/12, ~23:15): el alto D-058 es SOLO para los 6 canales de YouTube. Oficina 3D · Personal y La Ruleta siguen con lo aprobado.
- Añadido a D-059 (26/12, Christian: «temas que no estén muy quemados y que no se repitan mucho; si pueden ser recientes y virales, mejor»): criterio eliminatorio de TEMA NO QUEMADO (menos de 4 documentales largos parecidos con más de 200 K) y preferencia por noticias de los últimos 30 días con señal viral. Consecuencia: Alcasec 2 (WAYRA, diciembre de 2026) encaja; Puerto Hurraco está muy cubierto (Historias Innecesarias 1,24 M, WORLDCA$T 1,03 M, Rimembah 368 K, RTVE 331 K, Raúl Madrid 246 K…) y pasa a reserva.

## D-ESTUDIO-061 · 26/12/2026 · Objetivos: retención > 60 % y CTR > 10 %
- Qué (Christian, 26/12 ~23:10): «Hay que mantener la retención por encima del 60 % y el CTR por encima del 10 %; si no, nunca funcionarán».
- Pasan a ser los objetivos de cada pieza (skill guion-visual §6b y §7). Con más de 500 impresiones: CTR < 10 % → se prueba otra miniatura o título; CTR < 3 % → se cambia ya. Retención < 60 % → se analiza la curva y la lección va al siguiente guion.
- [INTERPRETACIÓN] Son cifras muy altas para largos de 12-15 min; se miden, no se prometen.
- Requisito para medirlo: acceso a YouTube Analytics (capturas de Studio, o canales conectados a vidIQ). [PENDIENTE de Christian]
- Medición (Christian, 26/12 ~23:15): retención y CTR mediante CAPTURAS DE STUDIO que Christian envía a Operaciones, a las 24 h y a las 48 h de cada publicación. Por vídeo: pestaña Alcance (impresiones, CTR, fuentes de tráfico), pestaña Interacción (curva de retención, duración media de visualización, % visto) y, en Shorts, «Vistos frente a deslizados». Operaciones lo apunta en APRENDIZAJES.md del canal y aplica las reglas de D-061.
- Christian (26/12 ~23:20): «Que tarden lo que sea, no hay prisa; quiero un resultado perfecto y profesional. Un contenido viral no se hace en un momento». Sin plazos para los pilotos: prima la calidad. Se anulan las horas de entrega dadas antes («antes del 31/12 a las 13:00», «mañana a las 14:00»).
- Autorizado por Christian (26/12 ~23:30): para cumplir la política de robots de Wikimedia, cada chat usa como contacto del User-Agent la URL pública de su canal de YouTube (p. ej., «EstudioDocBot/1.0 (https://www.youtube.com/@Archivosagrados69)»). Solo para las peticiones a Wikimedia; ningún email ni dato personal.
- Añadido a D-059 (26/12 ~23:35, Christian): REVISIÓN EN CADA FASE. Al terminar cada fase (investigación, ficha, guion, guion visual, material, montaje, sonido, título y miniatura, Short), antes de pasar a la siguiente: ¿es profesional?, ¿lo harían así los grandes?, ¿capta, engancha y retiene? Si no, se mejora esa fase. Nada a granel; sin límite de tiempo por vídeo.

## D-ESTUDIO-062 · 27/12/2026 · Ritmo de producción de los pilotos: de horas a días, por fases revisadas
- **Qué:** se acaban las versiones nuevas cada hora. Cada piloto pasa por 5 fases, cada una entregada y revisada por Operaciones antes de seguir:
  1. Investigación y sentido: cada afirmación con su fuente y cada bloque con su porqué; qué aprende el espectador en cada minuto.
  2. Guion definitivo, leído en voz alta y cronometrado.
  3. Guion visual plano a plano, en el que CADA imagen está motivada por la frase que la acompaña («qué enseña y por qué») y nunca es relleno genérico.
  4. Guion SONORO plano a plano: música por capítulo, SFX concreto del banco o «seco», silencios. Con auditoría.
  5. Montaje, y revisión de Operaciones VIENDO Y ESCUCHANDO el vídeo entero (no solo la hoja de contactos).
- **Plazo:** ni mínimo ni prisa; se espera que un piloto tarde varios días. Ningún render completo antes de tener aprobadas las fases 3 y 4.
- **Por qué:** Christian, 27/12: «No puedes tardar tan poco en hacer un vídeo bien hecho como un canal grande… llevan tiempo detrás, investigación, sentido en lo que dice y enseña, y está bien currado y editado para que no sea todo el rato lo mismo». Las v3, v4 y v5 en pocas horas repetían efectos y planos.
- **Sustituye a:** nada; desarrolla D-055/059.

## D-ESTUDIO-063 · 27/12/2026 · Voz de los pilotos autorizada
- **Qué:** Christian autoriza gastar créditos de ElevenLabs en las locuciones de los pilotos: «Recargo créditos de eleven labs y me envías las pruebas listas».
- **Cómo:**
  - Prioridad para Explica, cuya v7 está aprobada.
  - Los demás canales graban sobre su guion definitivo y montan sobre los tiempos reales de la voz.
  - Cada MP4 final con voz pasa la revisión completa de Operaciones, viendo y escuchando el vídeo entero, antes de enviarlo a Christian.
- **Sigue vigente:** D-058 (no se publica nada sin la aprobación de Christian) y D-062 (fases).

## D-ESTUDIO-064 · 28/12/2026 · Sin subtítulos grabados en los vídeos largos
- **Qué:** los vídeos largos de los 6 canales de YouTube se entregan SIN subtítulos grabados. Los subtítulos van como archivo .srt revisado contra la voz final, y Christian lo sube a YouTube Studio. Los rótulos de montaje (cifras, títulos, citas, RECREACIÓN, marca) se mantienen.
- **Por qué:** Christian («Quítalos»): los subtítulos de YouTube chocarían con los grabados; además, los canales de documentales grandes no los graban en los largos, y el .srt se puede traducir y ayuda a que YouTube indexe el vídeo.
- **Sustituye a:** los subtítulos grabados de los pilotos (v10 de Explica, piloto M de Stickman, v6 de Aviación, v14 de CM, v4.1 de Archivos y v7 de HP). En los Shorts, si se retoman, se decidirá aparte.

## D-ESTUDIO-065 · 28/12/2026 · OK a los 6 pilotos
- **Qué:** Christian aprueba publicar los 6 pilotos el viernes 01/01/2027 a las 19:00, con estrategia (plan en ESTUDIO/PLAN_PUBLICACION_01-01-2027.md). Títulos y miniaturas v2 (con caras reales donde hay licencia: Washington y Mariette).
- **Por qué:** los 6 pasaron la revisión completa (D-062) y no llevan subtítulos grabados (D-064).
- **Sustituye a:** levanta el ALTO de D-058 solo para estos 6 vídeos.

## D-ESTUDIO-066 · 28/12/2026 · Siguientes vídeos: solo temas nuevos y distintos de los pilotos
- **Qué:** Christian: «Hay que hacer temas que no los tengamos hechos ya… los siguientes no pueden ser iguales que los anteriores, no sabemos si aún funcionan… más currados». Cada propuesta se cruza antes con `CANALES/[id]/VIDEOS` y con lo publicado. Lleva la misma investigación que los pilotos (competencia, hueco y fuentes primarias) y un formato distinto del piloto del canal.
- **Consecuencias:**
  - CM: se descartan Kinahan, Malaya y Mocro (ya tienen proyecto).
  - Alcasec 2: queda en ALTO a la espera de Christian, porque de 0:30 a 6:20 repite la Operación Wayra del vídeo del 06/12.
  - Tsunami (Explica) y Farmacia (Stickman): en pausa sin coste hasta que Christian decida, porque repiten la fórmula del piloto de su canal.
- **Sustituye a:** la propuesta de temas de CM del 28/12.

## D-ESTUDIO-067 · 28/12/2026 · Alcasec 2 retirado del 01/01
- **Qué:** Christian: «Quita Alcasec, salen solo los otros 5». El 01/01/2027 a las 19:00 salen Explica, Aviación, HP, Archivos y Stickman. Alcasec 2 (v15) y la versión WAYRA de 3:21 (carpeta 17) **no se suben**.
- **Por qué:** de 0:30 a 6:20 repite la Operación Wayra del vídeo publicado el 06/12, y la miniatura casi copia la de aquel.
- **Sustituye a:** la parte de CM de D-ESTUDIO-065. Código Mafia propone 3 temas nuevos (D-066).

## D-ESTUDIO-068 · 28/12/2026 · Código Mafia: tema nuevo para el 01/01 y otro para la segunda tanda
- **Qué:** por orden de Christian («investigar un tema viral nuevo… para ponerlo junto a los otros 5 este viernes y pensar otro segundo para la segunda tanda»), Operaciones elige:
  - **Tema 1 (01/01):** el asalto a la clínica de Santa Cruz (Bolivia, 07/12/2026) para liberar a un capo vinculado al PCC.
  - **Tema 2 (segunda tanda):** la muerte de Félix Gallardo (15/11/2026), «el hombre que repartió México».
  Encargo completo: `CANALES/codigo-mafia/ENCARGO_OPERACIONES_2026-12-28.md`.
- **Por qué:**
  - Tema 1: es el más reciente, tiene más de 1,5 M de visualizaciones en piezas cortas en 3 semanas, no hay ningún documental largo en español, encaja con la promesa del canal y el canal no lo tiene hecho.
  - Tema 2: el personaje tiene una demanda enorme y el ángulo de estructura (el reparto en plazas) no está hecho.
- **Condición:** si el tema 1 no pasa la puerta B+ antes del 31/12 a las 14:00, no sale el viernes.

## D-ESTUDIO-069 · 28/12/2026 · Primera tanda HOY a las 19:00 y segunda tanda el viernes 01/01 a las 19:00
- **Qué:** Christian:
  - «La primera tanda… la subo hoy a las 7 todos»: los 5 pilotos (Explica, Aviación, HP, Archivos y Stickman) más **Redsys** (CM) en lugar de Alcasec.
  - «La otra el viernes a las 7»: la segunda tanda, un vídeo nuevo por canal.
  - «Que no se haga nada sin mi permiso»: ningún tema de la segunda tanda se produce ni gasta créditos hasta su OK, tema a tema. «Primero hacemos la segunda y ya veremos la tercera»: no se planifica una tercera tanda.
- **Sustituye a:** la fecha 01/01 de D-ESTUDIO-065 para los pilotos. El encargo de CM (D-068) queda como **propuesta** para la segunda tanda, pendiente de su OK.

## D-ESTUDIO-070 · 28/12/2026 · Segunda tanda aprobada (viernes 01/01 a las 19:00)
- **Qué:** Christian: «Aprobados los 6, empezad ya».
  - CM: asalto a la clínica de Bolivia.
  - HP: Helena Jubany, «el juicio que viene».
  - Archivos: el pergamino de Shapira.
  - Aviación: Haneda JAL 516.
  - Explica: «Por qué los aviones no vuelan en línea recta».
  - Stickman: «Lo vendían en la FARMACIA».
- **Voz autorizada** para estos 6 una vez que Operaciones apruebe cada guion.
- **Plazo:** definitivos a Operaciones el 31/12 antes de las 12:00 y a Christian antes de las 14:00. El que no pase la puerta B+, no sale.

## D-ESTUDIO-071 · 28/12/2026 · Misma voz que en el piloto de cada canal
- **Qué:** Christian: «Las voces deben ser las mismas que en los anteriores». Cada canal usa en la segunda tanda exactamente la misma voz de ElevenLabs (voice_id, modelo y ajustes) que en su piloto. No se puede cambiar de voz sin el permiso de Christian.

## D-ESTUDIO-072 · 28/12/2026 · Segunda tanda: el doble de calidad, aspecto profesional humano y experimentos de título y miniatura
- **Qué:** Christian: «no llegamos a la altura de la competencia, ni son aptos para viralizar… en los siguientes quiero que no parezcan inteligencia artificial, que parezcan hechos por personas profesionales con largos años de experiencia en edición y montaje… documentales tipo película en los canales correspondientes y en los otros adecuarlos al estilo del canal… superar a estos por más del doble de calidad… llegar a los 12 minutos… súper épicos, súper únicos y súper profesionales». Además: «haremos experimentos en títulos y en miniaturas para llegar a la mejor combinación posible».
- **Reglas para la segunda tanda y las siguientes:**
  1. **Miniatura:** foto realista con un único foco, emoción u objeto que impacte, y texto enorme de 1-3 palabras en la tipografía del canal (patrón Redsys «¿LA TUYA?», aprobado por Christian). Nada de renders de objetos aislados ni de cartel plano. Se revisa a tamaño de móvil junto a los 3 primeros de la competencia antes de enseñarla.
  2. **Experimentos:** cada vídeo sale con 2 miniaturas distintas en «Probar y comparar», y se registran 2-3 títulos candidatos con hipótesis. El título se cambia a las 48 h si el CTR va por debajo del 4 % con más de 500 impresiones. Los aprendizajes se apuntan en APRENDIZAJES con su nivel.
  3. **Montaje «tipo película»** (CM, HP, Aviación, Archivos): etalonado coherente, movimiento de cámara motivado, diseño sonoro con silencios, ritmo de 2-3 s por plano en los tramos de acción, nada de tarjetas de texto largas, transiciones sobrias y ninguna plantilla visible. Explica y Stickman, en su estilo propio.
  4. **Que no parezca IA:** prohibidas las imágenes con piel plástica, manos raras o texto deformado. Siempre hay material real con licencia (≥ 45 %). La voz va con pausas y énfasis revisados.
  5. **Duración:** unos 12 min (Stickman, 9-10), sin relleno.
  6. **Puerta B+ endurecida:** superar a la referencia en ≥ 3 de 5 puntos y no ser peor en ninguno.
- **Sustituye a:** la puerta B+ de «≥ 2 de 5» para la segunda tanda.

## D-ESTUDIO-073 · 28/12/2026 · El dato más esperado no se revela antes de la mitad del vídeo
- **Qué:** Christian: «no revelar en ningún canal y en ningún vídeo el dato que más se quiere escuchar hasta pasar la mitad del vídeo, para que no se vaya la gente antes». Además: «todo bien explicado y todo lo que interesa».
- **Regla para todos los canales:**
  - La respuesta a la promesa del título y la miniatura (el «payoff» principal) no puede aparecer antes del 50 % de la duración.
  - Antes de la mitad solo hay pistas, avances y re-ganchos.
  - Cada guion marca en la ficha el minuto exacto del payoff, y Operaciones lo comprueba en la fase 2.
- **También (Christian):** HP sube el piloto con el título «Asesinado en Valencia por defender a una desconocida». Operaciones le avisa del matiz de «asesinado» con la causa abierta: la decisión es suya.

## D-ESTUDIO-074 · 28/12/2026 · Primera tanda programada; segunda tanda «el doble o el triple», con personalidad propia por canal
- **Hecho [DATO CHRISTIAN]:** «Ya están todos los vídeos programados para hoy a las 7»: Explica, Aviación, HP, Archivos, Stickman y CM (Redsys v5).
- **Orden para la segunda tanda:**
  - «el doble y el triple de calidad»;
  - vídeos que se noten «muy currados… por una persona que entiende mucho del tema» y muy entretenidos, con un «super hook para que la gente no abandone hasta más de la mitad»;
  - «mega miniaturas» y «mega títulos», guion de alta retención, todo mejor que en la primera tanda;
  - «siempre que puedas, recopila fotos del caso real o del tema real» y «explicaciones en 3D o animadas, de forma muy entretenida»;
  - «tómate el tiempo necesario».
- **Personalidad por canal** (como si cada uno lo hiciera una persona distinta):
  - Aviación: documental de nivel Netflix, súper interesante.
  - CM: noticia impactante de lo que pasa.
  - Explica: alegre y contento.
  - Archivos: serio, sobre la Biblia.
  - Stickman: divertido.
  - HP: true crime serio y humano (lo infiere Operaciones de su ESTILO).
- **Fotos reales del caso:** solo con licencia o de fuente oficial reutilizable (dominio público, CC, informes oficiales con su crédito, notas de prensa institucionales que lo permitan). Nada de fotos de agencia ni de televisión. Nunca caras de víctimas ni de investigados.
- **Plazo:** la calidad manda. El que no supere la puerta B+ endurecida el 31/12 no sale el 01/01; sale cuando la supere.

## D-ESTUDIO-075 · 28/12/2026 · «Prueba del clic» obligatoria en CADA fase
- **Qué (Christian):** «Antes de entregarme nada y de pasar a la siguiente fase, siempre tienes que preguntarte: ¿pulsaría yo para ver este vídeo? ¿Pulsarían otras 10 personas? ¿Pulsarían 100? Y si la respuesta no es sí, que más del 90 % lo haría, no puede pasar… ¿Lo vería entero hasta el final sin salirme? ¿Qué me ha llamado la atención?… Investigar a la competencia y lo que funciona, y utilizarlo a nuestro favor.» Y: «me da igual lo que tardes, pero que sí sea para tanto el resultado».
- **Prueba obligatoria** (se escribe en la ficha, con su respuesta, en cada fase):
  1. **Clic:** viendo solo la miniatura y el título en el móvil, junto a los 3 primeros de la competencia, ¿pulsaría yo? ¿10 personas del público del canal? ¿100? Pasa solo si la respuesta honesta es que más del 90 % pulsaría. Hay que decir QUÉ llama la atención, en una frase.
  2. **Personas tipo:** se describen 2 espectadores reales del canal (quién es, qué ha visto hoy). ¿Le interesaría a cada uno? ¿Por qué?
  3. **Retención:** ¿lo vería yo entero sin salirme? Se marca el segundo exacto en que alguien se iría y qué lo retiene: gancho, pista abierta, payoff después del 50 %.
  4. **Competencia:** qué hace el ganador del tema que nosotros no, y qué hacemos mejor. Copiar el patrón, no las palabras.
- Si alguna respuesta no es un SÍ claro, **la fase no pasa** y se rehace. Operaciones lo comprueba antes de aprobar.

## D-ESTUDIO-076 · 28/12/2026 · Sin caídas de retención después del minuto 1; diseñado para suscripción y comentarios
- **Qué (Christian):** «Asegúrate de que a partir del minuto tampoco haya una caída grande de retención… Debe incitar a querer ver el vídeo, debe gustar, deben suscribirse, deben comentar.»
- **Reglas de guion y montaje, en todos los canales:**
  1. **Mapa de retención en la ficha:** cada 45-60 s hay un re-gancho (pregunta abierta, avance de lo que viene o giro). No puede haber más de 60 s seguidos sin una nueva promesa.
  2. **Bucles abiertos apilados:** antes de cerrar uno, se abre el siguiente. Nunca se cierran todos a la vez antes del final.
  3. **Del minuto 1 al 3** (la caída típica): nada de contexto largo, biografía, listas ni aviso legal. El contexto entra como respuesta a una pregunta que el espectador ya tiene.
  4. **Suscripción:** una sola petición, natural y ligada a la promesa del canal, después de entregar un dato fuerte (hacia el 40-60 %, nunca en el primer minuto) y en la pantalla final.
  5. **Comentarios:** una pregunta de opinión concreta y fácil de contestar (dos opciones, o «¿tú qué harías?»), dicha en voz al final y fijada como comentario. Opcional: una pregunta intermedia que haga «votar».
  6. **Antes de entregar:** prueba del espectador sobre el montaje (D-075) marcando en la hoja de contactos el segundo exacto de cada posible caída y cómo se ha arreglado.

## D-ESTUDIO-077 · 28/12/2026 · Pasar con holgura la «primera fase» de YouTube (impresiones de prueba)
- **Qué (Christian):** «YouTube empieza mostrando poco… si más de la mitad lo quieren ver, sigue ampliando las impresiones… nuestros vídeos se quedan con muy pocas impresiones: no pasan ni la primera fase. Asegúrate de que todos pasen hasta la tercera fase o más. La primera la tienen que superar todos sobrados.» La responsabilidad es de Operaciones (vídeo, miniatura y título).
- **Modelo de trabajo** [INTERPRETACIÓN; YouTube no publica la fórmula]: YouTube prueba el vídeo con un grupo pequeño y amplía si el grupo pulsa (CTR) y se queda (retención de los primeros 30 s y duración media). Hay que ganar las dos cosas desde la primera tanda de impresiones.
- **Objetivos de la segunda tanda** (medidos en Studio):
  - CTR ≥ 8 % en las primeras 24 h (nuestra mejor referencia es Alcasec, con un 5,8 %);
  - retención a los 30 s ≥ 70 % (Alcasec: 74 %);
  - duración media ≥ 40 %.
- **Cómo se asegura:**
  1. Prueba del clic de D-075 con el tablero de competencia: nuestra miniatura tiene que ser la que antes se ve y antes se entiende de las 4 en el móvil.
  2. Gancho de 0-30 s comparado con el de los ganadores (transcripciones de vidIQ).
  3. Mapa de retención de D-076.
- **Seguimiento:** a las 2 h y a las 24 h, Christian comparte impresiones, CTR y la curva de los 30 s. Si a las 24 h el CTR va por debajo del 5 %, se cambia la miniatura o se activa la B. Si es la retención a los 30 s la que cae por debajo del 60 %, se anota el patrón para el siguiente vídeo.

## D-ESTUDIO-078 · 28/12/2026 · Solo se publica lo viral y lo que pasa todas las pruebas; uno por canal a la misma hora; CTR y primeros 30 s muy por encima
- **Qué (Christian):**
  - «Solo publicaremos los vídeos que se puedan hacer virales y que pasen todas las pruebas. Y siempre los programaremos uno por canal a la vez, todos a la misma hora».
  - «El CTR siempre ha sido bajo y en los 30 primeros segundos se ha ido mucha gente… corrígelo, pero no un poco: muchísimo».
  - «Los mejores vídeos que se pueden hacer con Claude… pensados para todo lo que engloba la monetización: CTR y retención desde el primer segundo. Nada de cosas básicas».
- **Sustituye a:** el ritmo de varios vídeos por semana y canal; los objetivos de D-077 suben.
- **Objetivos nuevos** (son metas, no promesas):
  - CTR ≥ 10 % a las 24 h;
  - retención a los 30 s ≥ 80 %;
  - duración media ≥ 50 %.
- **Reglas del primer segundo** (todos los canales):
  1. **El primer fotograma ES la escena de la miniatura** (u otra que se lea igual). Quien pulsa ve al instante que está donde esperaba.
  2. **La primera frase (0-3 s) repite la promesa del título con otras palabras**, más fuerte. Prohibido «Hola», «Bienvenidos», «Hoy vamos a ver» y el nombre del canal antes del 0:30.
  3. **Sonido desde el fotograma 1:** ni fundido de entrada ni silencio inicial.
  4. **De 0 a 30 s, un cambio visual cada 2-3 s** como mucho (corte, zoom o rótulo) con sonido en el corte, y al menos 1 dato que asombre y 1 pregunta abierta.
  5. **Antes del 0:30 se dice qué ganará el espectador al quedarse** («al final sabrás…»), sin destripar el payoff.
  6. **Logo o stinger solo después del gancho** (como pronto en el 0:30).
- **Publicación:** solo los vídeos que pasan todas las pruebas (D-075, D-076, D-077 y estas). Uno por canal y a la vez, todos a la misma hora. Si un canal no tiene un vídeo que pase, ese canal no publica en esa tanda.

## D-ESTUDIO-079 · 28/12/2026 · Gastar sin miedo en calidad (créditos de Claude)
- **Qué:** Christian: «no tengas miedo en gastar… cuando se termine me esperaré» y «Gasta todo lo que quieras de créditos de Claude para poder realizar el mejor resultado posible». Operaciones queda al cargo mientras él no está, revisando cada avance.
- **Aplicación:** más revisiones independientes (agentes «editor veterano»), más iteraciones de montaje y hojas de contactos, más material real y 3D propio. El plazo del 01/01 no manda sobre la calidad.
- **Límites que siguen:** la autorización es de créditos de **Claude**. Los créditos de ElevenLabs (quedan ~65.200 hasta el 30/12 13:33 UTC; las voces pendientes suman ~20.000) se reservan para las voces, que siguen necesitando el OK de Christian en cada chat (D-075). Nada de vídeo generado con IA para los planos (5.000-19.000 créditos por clip de 8 s, y además «no debe notarse que es IA»). vidIQ: 0 créditos hasta el 07/01.
- **Sustituye a:** nada; amplía D-072/D-078.

## D-ESTUDIO-080 · 28/12/2026 · Solo créditos de Claude; ningún otro gasto
- **Qué (palabras de Christian):** «Solo gasta créditos de Claude. No gastes nada más ni dinero en ningún sitio. Solo créditos de Claude y investigación profunda para todo, para cumplir los requisitos. Deben ser el triple mejor que los que hemos programado para hoy.»
- **Aplicación:** prohibido gastar créditos de ElevenLabs (voces, imágenes, vídeo, SFX), vidIQ (incluidos los créditos diarios), Gemini u otro servicio de pago, y cualquier dinero. Las voces quedan paradas hasta que Christian, en persona, dé el OK en el chat de cada canal. Todo lo demás se resuelve con trabajo de Claude: investigación profunda, montaje propio, 3D/animación propia y material real con licencia libre.
- **Objetivo:** triple de calidad que la primera tanda (28/12).
- **Sustituye a:** matiza D-079 (que ya limitaba a créditos de Claude).

## D-ESTUDIO-081 · 28/12/2026 · Gastar sin límite, pero solo de Claude
- **Qué:** Christian: «Usa todo lo que te haga falta… No te preocupes por los límites y créditos. Tú haz un trabajo increíble, épico y profesional.» Preguntado si eso incluía los créditos de ElevenLabs para las voces, respondió: **«No, solo Claude»**.
- **Aplicación:** uso intensivo de Claude (agentes expertos en paralelo, investigación profunda, más iteraciones). ElevenLabs, vidIQ y Gemini siguen sin usarse; las voces esperan a su OK en cada chat.
- **Sustituye a:** confirma D-080.

## D-ESTUDIO-082 · 28/12/2026 · Panel de audiencia grande con umbral del 90 %
- **Qué (Christian):** «Simúlalo con mucha más audiencia. Y debe dar más del 90 % de resultados, si no, no pasa.»
- **Aplicación:** cada vídeo se prueba con un panel simulado de ≥ 100 perfiles (segmentado). Solo pasa si clic, permanencia a los 30 s y permanencia al minuto superan el 90 % en su público objetivo. Es una simulación [HIPÓTESIS], no un dato de YouTube: complementa, no sustituye, las métricas reales.
- **También (Christian):** apoyarse en Gemini (API del entorno) para investigar títulos y miniaturas virales en YouTube. Estado a las 21:10: la búsqueda con Google da 429 (sin cuota en la clave gratuita); se prueba el análisis de vídeos de YouTube por URL.

## D-ESTUDIO-083 · 28/12/2026 · Sin fecha límite: se publica cuando esté listo
- **Qué (Christian):** «No importa cuando estén listos, si no llegan a tiempo se publicarán cuando estén, no hay más.»
- **Aplicación:** el 01/01/2027 deja de ser una fecha obligatoria. Cada vídeo se publica cuando pase todas las pruebas (D-075, D-078, D-082, veracidad y B+). Nadie recorta la calidad por llegar a tiempo. Se mantiene «uno por canal a la vez y a la misma hora» (D-078) en el sentido de que cada vídeo sale a la hora acordada el día que esté listo; [PENDIENTE] confirmar con Christian si quiere que esperen y salgan todos juntos.
- **Sustituye a:** la fecha objetivo del 01/01 de D-069/D-070.

## D-ESTUDIO-084 · 28/12/2026 · Stickman: solo 2D y nueva tanda de 10 reels/shorts
- **Qué (Christian):** «En Stickman no vamos a usar el motor 3D, ya que no queda bien y hay muchos fallos. Seguiremos con el 2D.» y «vamos a mejorarlos y hacer otra tanda de 10 reels o shorts de Jager Stickman». Aporta capturas de Instagram @jagerstickman (28/12 21:25): 13 publicaciones, 4 seguidores, 13,9 mil visualizaciones en 30 días; los reels están entre ~1.000 y ~1.660 vistas cada uno [DATO CHRISTIAN].
- **Aplicación:** Stickman abandona el motor 3D (también en el vídeo largo de la farmacia: decorados y escenas en 2D). Se prepara una tanda de 10 piezas verticales (Reels de Instagram y Shorts de YouTube) con portada diseñada y gancho para viralizar.
- **Sustituye a:** para Jager Stickman, la regla «solo vídeos largos, no se hacen Shorts» (D-ESTUDIO-005, CLAUDE.md §9). El resto de canales sigue sin Shorts.
- **Precisión (Christian, 28/12):** «se queda en 2D, pero aumentando muchísimo la calidad de producción y viralidad… se queda en el estilo de antes, pero mucho más mejorado y mucho más pensado y detallado para la viralización». Mismo estilo y personaje, con un salto de calidad: animación, fondos, texto dinámico, sonido, ritmo y portada.
- **Límites que siguen:** D-080/081 (solo créditos de Claude; la voz, con el OK de Christian).

## D-ESTUDIO-085 · 28/12/2026 · Voz autorizada para los 10 reels de Stickman (con aprobación por fases)
- **Qué (Christian, en respuesta a la pregunta de voz):** «Si grabala solo cuando apruebes cada fase cada guion de alta retencion si tu lo verias si esta interesante y asi todo vamos hacerlo viralizar».
- **Aplicación:** OK a gastar créditos de ElevenLabs (~4.000-5.000, plan actual, sin pago extra) SOLO para los 10 reels de Jager Stickman de la tanda 2, con la voz y el modelo de siempre. Cada guion se graba solo después de que Operaciones lo apruebe fase a fase (tema con fuente → guion de alta retención → prueba del espectador «¿lo vería yo?»). El resto de voces sigue parado (D-080/081).
- **También:** «Empieza con los 10 de Jagger Stickman para Instagram. Esto sí que puedes terminarlo hoy.» Prioridad: terminar hoy.

## D-ESTUDIO-086 · 28/12/2026 · Puerta de fase: «como YouTube lo quiere ver»
- **Qué (Christian, ~21:40):** «Ve supervisando cada cosa… Nada pasa a la siguiente fase si no es como YouTube lo quiere ver. Y como YouTube lo quiere ver y lo quiere mostrar… Debe ser de los mejores guiones que has hecho en toda tu existencia… la mayor calidad, el mayor CTR de retención… Lo que no le has podido hacer a nadie, consíguelo conmigo.»
- **Aplicación:** Operaciones supervisa y no deja pasar de fase (guion → visual → montaje → entrega) nada que no cumpla a la vez: D-075 (prueba del clic), D-076 (retención), D-078 (primer segundo), D-082 (panel ≥ 100 y > 90 %), verificación de hechos y B+ frente a la competencia. Cada fase con revisión independiente.

## D-ESTUDIO-087 · 29/12/2026 · Planos 3D «calidad cine» como apoyo en los largos; Stickman híbrido
- **Qué (Christian, en este chat, confirmando la propuesta de la sesión Oficina 3D):** «Sí, exactamente. Le pasé las referencias. Y por ejemplo, en Jagger Stickman lo que haremos es utilizar al personaje que diseñamos tal cual en 2D Jagger Stickman, el personaje oficial, nada de diferente ni nada de 3D. Con los fondos, con el nuevo modelo de cine, más realista y todo, pero siendo Jagger Stickman interactuando con el contenido realista. Y así generaremos vídeos más modernos.»
- **Aplicación:**
  - **Largos de YouTube:** la base sigue siendo la de cada canal. Los planos 3D de calidad cine (Blender, Cycles, HDRI, PBR CC0, volumétricos, AgX; módulo de la sesión Oficina 3D) se usan como **apoyo**: clips cortos que muestran exactamente lo que se cuenta y que sustituyen el stock genérico o elegido al azar. Pueden tardar lo que haga falta.
  - **Canales de sucesos reales (CM, HP, Aviación):** todo plano 3D lleva «RECREACIÓN». Nada de caras reales ni de logos. Nunca se presenta como imagen real del suceso.
  - **Jager Stickman:** el personaje oficial en 2D, sin ningún cambio y nunca en 3D, interactúa con fondos y contenido realistas hechos con el modelo de cine.
  - Todo es gratis, sin créditos (D-080/081).
- **Sustituye a:** en Stickman, la parte de D-084 que obligaba a hacer también los decorados en 2D. El personaje sigue siendo 2D. En Aviación, la conclusión del 28/12 de que «el 3D no es creíble» queda revisada para los planos de apoyo con calidad cine.
- **Ampliación (Christian, 29/12, en este chat):** «Pero en los otros canales también. Es para todos los canales. Se tiene que hacer en todos los vídeos para conseguir un resultado más profesional y de mayor calidad. Calidad de cine.» → Se aplica a **todos los canales y todos los vídeos**, incluida la segunda tanda en curso. Cuando esté el módulo de la sesión Oficina 3D, cada chat cambia el stock genérico por planos de calidad cine que muestren lo que se cuenta, manteniendo los rótulos («RECREACIÓN» en los sucesos reales) y la identidad visual de cada canal (paleta y LUT propias; no se mezclan los looks).

## D-ESTUDIO-088 · 02/01/2027 · Cerrar la 2.ª tanda y preparar ya la 3.ª con una capa más de mejora
- **Qué (Christian, 02/01 ~15:40):** «Cuando los apruebe y estén todos listos, empezaremos una siguiente tanda, un vídeo para cada canal nuevo, un vídeo largo… los anteriores a estos tampoco han funcionado… estos que me vas a enseñar ahora los terminamos y los siguientes ya van en una capa más de mejora.»
- **Aplicación:**
  1. Christian revisa en el chat de Operaciones las copias de revisión de la 2.ª tanda (CM Bolivia, Aviación Haneda, HP Jubany, Explica Aviones, Archivos Shapira) y se terminan con sus cambios.
  2. Cuando todas estén aprobadas y listas, empieza la 3.ª tanda: 1 largo nuevo por canal, con tema que Christian irá indicando. Se aplican por adelantado las mejoras aprendidas (sin datos de la 2.ª aún).
  3. ~~Cuando haya datos de la 2.ª tanda publicada, se aplica otra capa de mejora a la 3.ª.~~ **Precisión de Christian (02/01, ~15:45):** la 3.ª empieza ya, sin datos de la 2.ª, con una capa de mejora por adelantado. Los datos de la 2.ª se aplican en la **4.ª tanda**.
- **Sustituye a:** nada. Se mantienen D-086 (puerta de fase), D-087 (3D de cine) y D-084 (Shorts solo en Stickman).
