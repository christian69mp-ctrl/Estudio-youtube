# ESTADO DE SESIÓN

## Última sesión
- Fecha: 2026-10-24
- Trabajo realizado: creación del sistema; canales activos confirmados; estudio separado de Reino Peludos a repositorio propio (D-ESTUDIO-001).
- Canal activo: Estudio. Tarea: PED-01 entregado.
- Proyecto activo: PED-01 — 10 guiones listos; archivo único enviado a Christian.
- Último punto confirmado: 10 guiones v2 (≥3.750) + títulos y miniaturas definitivos (ESTUDIO/PEDIDO_01_TITULOS_Y_MINIATURAS.md). Norma D-ESTUDIO-003.

## Siguiente paso concreto
- 25/10 19:00: se publican Trojan Shield (Código Mafia) y Caso Sala (Jager Crime). Confirmar con Christian que salieron → estado «publicado».
- 27/10 (48 h): capturas de Studio (impresiones, CTR, retención) de ambos; comparar Trojan Shield con «La POLICÍA descubrió los mensajes SECRETOS» (mismo tema, 17/10).
- Preparar paquete de Tor (Jager Crime) para ~1/11 si Christian lo pide.
- Plan de monetización: en espera hasta nueva orden.

## Preguntas abiertas
Ver `BANDEJA_ENTRADA.md` → "Dudas abiertas del arranque".

## Estado en git
Repositorio: github.com/christian69mp-ctrl/estudio-youtube (privado), rama `main`. Comprobar con `git status` / `git log origin/main` antes de afirmar que algo está subido.

## 2026-10-31
- PX-01 (10 guiones) enviado a Pixelido por Christian. Briefing de canales y hoja de solicitudes entregados; guiones en Drive (carpeta «Guiones Pixelido PX-01»).
- 2026-11-23: escritos los 10 guiones v1 de PX-02 (2.900–3.000 palabras). Sustituciones aprobadas: Sito Miñanco → Garbanzos negros (CM-I015); Castañas → Narcosubmarino (CM-I016).
- 2026-11-24: PX-02 preparado (guiones v3 ≤2.500 palabras en Drive, carpeta 15zISixbh2Ms2SxJZ3e6-LGDQkkBXZLHy; solicitudes, miniaturas y comentarios fijados). Pantoja (21/11/2014) verificado; Emperador: juicio iniciado 30/04/2026 [HECHO], conformidad solo en prensa andorrana (atribuido así).
- Siguiente: cuando Christian pase el briefing de Pixelido, rellenarlo con `SOLICITUDES_PX-02.md` como en PX-01; Christian debe activar «cualquiera con el enlace» en la carpeta de Drive; métricas de Trojan Shield tras miniatura v4 y curva de retención del caso Sala; voces asignadas por Pixelido a cada canal.
- Limpieza pendiente de confirmar: página de Claude «Guiones PX-01» y documento vacío «Guiones PX-01 — Pixelido» (ya no se usan).

## 2026-12-05 — Alcasec (Código Mafia), montaje propio
- Hecho: vídeo montado por código con voz ElevenLabs (14:41) → `CANALES/codigo-mafia/VIDEOS/2026-12-05_alcasec-red-droga-carcel/`. Título, miniatura v2 y `PUBLICACION.md` listos. **No programado** (Christian decide; fecha objetivo lunes 07/12 19:00 tras rectificar).
- Problema (AP-006): se repiten demasiado las imágenes (18 imágenes / 318 planos). Se deja de trabajar con Pixelido: a partir de ahora, montaje propio.
- Plan aprobado por Christian: clips e imágenes de **Pixabay** (clave en variable de entorno `PIXABAY_API_KEY`, va en la URL `?key=`) + **Gemini API** solo para lo que no haya en Pixabay (ahorrar; clave en variable de entorno `GEMINI_API_KEY`, se pasa como `?key=` — el formulario seguro no admite su cabecera). Pexels: cuenta API suspendida. Wikimedia: 429 desde la nube.
- Hosts ya permitidos en el entorno: commons.wikimedia.org, upload.wikimedia.org, pixabay.com, cdn.pixabay.com.
- **Siguiente paso concreto:** comprobar `PIXABAY_API_KEY` y `GEMINI_API_KEY` (guardadas en el entorno, verificado 05/12; se cargan al reiniciar la máquina). Motor YA tiene clips + reparto anti-repetición (`asignar`, `Banco(clips=...)`, escenas con `tema=`) y descargadores en `ESTUDIO/herramientas/video/material/` (pixabay.py, gemini.py → `MATERIAL/catalogo.json`). Falta: descargar clips/fotos por tramos del guion (cárcel, policía, servidores, puerto, papeles, móvil, ciudad de noche); pasar escenas.py a `tema=` + pool del catálogo; re-montar (misma voz y música: `AUDIO/voz_1..4.mp3`, música se recompone con `REHACER_MUSICA=1 python3 montar.py audio`) y presentar el vídeo.

## 2026-12-05 (tarde) — Alcasec re-montado sin repetición
- Hecho: re-montaje con 101 clips y fotos de Pixabay (curados) + imágenes G → 119 piezas distintas en 318 planos, máx. 4 usos (antes 18 imágenes). Vídeo final de 14:41 en `MONTAJE/SALIDA/alcasec_montaje.mp4` (no va a git), **enviado a Christian** en el chat. Detalle en `PRODUCCION.md` del vídeo.
- Norma nueva: D-ESTUDIO-013 + PROTOCOLOS §12 (Pixabay es la base; Gemini complementa cuando funcione). Gemini: hoy cuota 0 de imagen (nivel gratuito, falta activar facturación).
- **Siguiente paso concreto:** que Christian revise el vídeo (o se lo enseñe otra vez a su padre). Si da el visto bueno, decide si se programa el lunes 07/12 a las 19:00 (miniatura v2 y `PUBLICACION.md` listos; A/B de 3 miniaturas según D-ESTUDIO-012). Si el contenedor se ha reciclado: `pixabay.py <carpeta> restaurar` y luego `montar.py video/audio/final`.
- Estado del proyecto: `en producción` → pasa a `listo` cuando Christian lo apruebe.

## 2026-12-05 (noche) — Alcasec terminado
- Hecho: versión final con locución completa (reconstruida desde voz_1..4), sincronía palabra a palabra con Whisper y ritmo más rápido. Comprobado en 3 puntos (1:00, 7:10, 13:20): la voz dice lo que espera el guion, con menos de 0,1 s de desfase. 14:40, 1080p. **Enviado a Christian** (sustituye al de las 20:16, que no tenía voz después de los 26 s).
- **Siguiente paso concreto:** Christian revisa y decide si se programa el lunes 07/12 a las 19:00 (A/B de 3 miniaturas, D-ESTUDIO-012). Estado: `en producción` → `listo` cuando lo apruebe.
- Si el contenedor se recicla: `pixabay.py <carpeta> restaurar`; luego `montar.py video`, `REHACER_MUSICA=1 montar.py audio`, `montar.py final` (la sincronía está en git, en `AUDIO/palabras_whisper.json`).

## 2026-12-05 (cierre) — Alcasec programado
- Christian confirma: Alcasec **programado** para el dom 06/12 a las 19:00, con A/B de 3 miniaturas. Nécora pasa al jue 10/12 a las 19:00.
- **Siguiente paso concreto:** el 06/12 a las 19:00, publicar y fijar el comentario (`PUBLICACION.md`). El 08/12 (48 h), datos de Studio: impresiones, CTR, retención (sobre todo los 3 primeros minutos, por AP-006) y miniatura ganadora de la A/B. Con eso se actualiza AP-006 (¿desaparece el «es todo lo mismo»?) y se registra el resultado en `RESULTADOS.md`.
- Para el próximo vídeo de montaje propio: D-ESTUDIO-013/014 y PROTOCOLOS §12.

## 2026-12-05 (noche) — Código Mafia: Lotería de Navidad (CM-I018)
- Tema aprobado por Christian («haz el de la lotería»). Proyecto: `CANALES/codigo-mafia/VIDEOS/2026-12-05_narcos-loteria-navidad/` con `FICHA.md`, `INVESTIGACION.md`, `GUION.md` (v1, ~1.700 palabras ≈ 11–12 min).
- **Guion v1 pendiente de aprobación.** Dudas abiertas: vídeo de pantalla final (propuesto «ASÍ LIMPIABAN EL DINERO», confirmar título; ajustar la última frase marcada [PENDIENTE]); ¿ampliar a ~14 min con otro caso?
- Fecha propuesta: dom 13/12/2026 19:00 (sin confirmar).
- Siguiente paso: aprobación del guion → voz ElevenLabs (Santiago, eleven_v4, ~10.000 créditos) → montaje con Pixabay + Gemini y reglas anti-repetición.

## 2026-12-05 (madrugada) — Lotería de Navidad terminada (CM-I018)
- Hecho, autorizado por Christian de principio a fin: guion v2 (más Ceuta y el ertzaina; pantalla final del policía antidroga), voz ElevenLabs Santiago v4 (13.894 créditos), 213 piezas de Pixabay, montaje con sus reglas (0 planos de más de 2 s, máx. 3 usos, al menos 90 s entre usos, nunca en planos seguidos), logo, sin subtítulos. Vídeo de 14:09, voz comprobada en 3 puntos. **Entregados** el vídeo, las 3 miniaturas A/B y `PUBLICACION.md`.
- **Siguiente paso concreto:** Christian revisa y decide la fecha (propuesta: dom 13/12 a las 19:00). No publicar ni programar sin su confirmación.
- Mejoras pendientes para el próximo vídeo: ver «Pendiente de mejorar» en `PRODUCCION.md` del proyecto.

## 2026-12-06 — Vulchan (CM-I019), en producción
- Guion v1 aprobado (bloques en `AUDIO/bloque_1..4.txt`, con la locución ya corregida). Material de Pixabay descargándose.
- **Bloqueo:** ElevenLabs sin créditos (quedan 2.215; hacen falta unos 13.500). Flujo `sjh5W13xdeSaiUqwAKdp`, voz Santiago `E2QlXxgvzGjoBViEdH8g`, eleven_v4. En cuanto haya créditos: generar los 4 bloques (1 toma cada uno), y seguir con Whisper, montaje, miniaturas y publicación, como en la Lotería.

## 2026-12-06 (tarde) — Vulchan terminado y Lotería corregida
- Alcasec **publicado** el 06/12 solo con la miniatura «DESDE SU CELDA» (sin A/B). Contiene un clip con croma (4:05 y 8:35): Christian decide dejarlo.
- Clip con croma (px276520) quitado de los tres catálogos; `pixabay.py` veta cromas por análisis de fotogramas. **Lotería re-renderizada y re-entregada** (14:09; sin croma, voz comprobada).
- **Vulchan entregado:** vídeo de 13:38 con las animaciones nuevas (D-ESTUDIO-015), 3 miniaturas A/B y `PUBLICACION.md`. No publicado ni programado.
- Norma nueva: D-ESTUDIO-015 + PROTOCOLOS §13 (cada vídeo mejor que el anterior; lista de retención y animación).
- **Siguiente paso concreto:** Christian revisa Lotería y Vulchan y decide las fechas (Lotería: propuesta dom 13/12, 19:00). 08/12: datos de Alcasec a las 48 h (sin A/B).

## 2026-12-07 — Código Mafia · Sito Miñanco (CM-I020) · listo
- Guion v1.1 aprobado («Sigue con el de Sito Miñanco»), actualizado con EFE 07/12 (detenido en el astillero de A Guarda; 5 registros; otros 10 detenidos; secreto de sumario) y sin «hoy».
- Producido: voz (4 bloques, 13:25), Whisper, 233 piezas de Pixabay curadas, 470 planos / 208 piezas sin repeticiones; animaciones nuevas `mapa3` (costa real, Natural Earth) y `ficha`; dos candados. Vídeo `MONTAJE/SALIDA/sito_montaje.mp4` (13:56), verificado (voz en 3 puntos, sin croma). Miniaturas A «5 TONELADAS» / B «¿JUBILADO?» / C «17 AÑOS Y EN LA CALLE». `PUBLICACION.md`, `CREDITOS.md`, `PRODUCCION.md`.
- Alcasec a 19,5 h: 1,7 K vistas, CTR 5,8 %, 5:41 de media (registrado en `METRICAS/registro_metricas.csv`).
- Chat aparte creado para los demás canales (D-ESTUDIO-018).
- **Siguiente paso concreto:** Christian revisa Sito y decide fecha (después del 10/12, porque la pantalla final lleva a la Nécora). Antes de publicar: comprobar si los detenidos pasaron ante la jueza y completar el comentario fijado. 08/12 ≥ 19:00: capturas de Alcasec a 48 h (fuentes, retención, impresiones).
- 2026-12-08: aplicar **AP-008** al guion de la Lotería antes de grabar la voz: bienvenida en una frase, sin bloque de aviso + suscríbete en el primer minuto (suscripción tras ~3–4 min), historia antes de 1:00, promesa abierta del gancho cumplida al final (los 500 décimos de La Bañeza).

## 2026-12-10 — Código Mafia · CM-I021 (falsos policías AK-47) y CM-I022 (Operación Maestro) · listos
- Guiones v2.1 aprobados («Si»), ajustados a AP-008 (curva de Alcasec). Producidos y verificados: `falsos_policias_montaje.mp4` (10:50) y `operacion_maestro_montaje.mp4` (9:29). Megaprompts de miniatura (G1/G2) en `TITULOS_Y_MINIATURAS.md`; `PUBLICACION.md` y `CREDITOS.md` en cada proyecto. Nueva animación `evidencias` en el motor.
- Calendario propuesto (sin confirmar): Vulchan mar 15/12; AK-47 jue 17/12; Maestro sáb 19 o dom 20/12; todo 19:00.
- **Siguiente paso concreto:** Christian revisa los dos vídeos, genera las miniaturas con Gemini y confirma fechas. 11/12: tras publicar la Nécora, cambiar la pantalla final de Sito a la Nécora.

## 2026-12-13 — Lotería programada
- Lotería (CM-I018) **programada** por Christian para hoy dom 13/12, 19:00. Título v2 «La POLICÍA buscaba MARIHUANA y encontró DÉCIMOS de LOTERÍA (a 2 semanas del GORDO) 🎟️», miniatura B «ASÍ LAVAN EL DINERO» sin A/B (iPad), comentario fijado v2, etiquetas v2. Guion anterior a AP-008: sirve de comparación frente a AK-47 y Maestro.
- **Siguiente paso concreto:** lun 14/12 ~19:00 → captura de CTR e impresiones a 24 h; si CTR claramente < ~5 %, añadir prueba con la A desde Studio escritorio. Pendiente que Christian confirme fechas: Vulchan mar 15/12, AK-47 jue 17/12, Maestro sáb 19 o dom 20/12; y miniaturas Gemini de AK-47/Maestro.
- 13/12: CM-I024 Operación Spider aprobado como tema; proyecto `CANALES/codigo-mafia/VIDEOS/2026-12-13_operacion-spider-estibadores/` con FICHA, INVESTIGACION y GUION v1 (~1.850 palabras). **Siguiente paso:** Christian aprueba o corrige el guion; después voz (3 bloques), material, montaje.
- 13/12 (tarde): **CM-I024 Operación Spider listo** (vídeo 9:20 entregado; guion v2; voz 3 bloques; 139 piezas Pixabay curadas, sin logotipos de navieras; verificado). Paquete en PUBLICACION.md; megaprompts G1/G2 en TITULOS_Y_MINIATURAS.md. **Siguiente:** Christian decide fecha (propuesta mar 15/12 19:00, desplazando Vulchan) y genera miniaturas en Gemini. Lun 14/12: CTR de Lotería a 24 h.
- 13/12: calendario 15–21/12 decidido por delegación (D-CAL-DIC): Spider 15, AK-47 17, Vulchan 19, Maestro 21. Pendiente de Christian: miniaturas Gemini de Spider (antes del 15), AK-47 y Maestro; programar en Studio.
- 14/12: Christian usará Studio web en modo escritorio desde el iPad para pruebas A/B y pantallas finales (no necesita ordenador).
- 15/12: calendario retrasado un día por Christian (D-CAL-DIC v2): Spider mié 16, AK-47 vie 18, Vulchan dom 20, Maestro mié 23.
- 15/12: flujo con Muse/Jager montado en Drive (D-ESTUDIO-020). Spider: título acortado a 77 caracteres (el anterior pasaba de 100). Pendiente de Christian: subir los 4 .mp4 a sus carpetas y las miniaturas Gemini de Spider (hoy), AK-47 y Maestro.
- 15/12: Muse creó «Canales · Oficina Jager» en Drive; cola de Código Mafia movida allí. Reels TikTok/IG aprobados por Christian (D-ESTUDIO-021). Pendiente: Christian sube los 4 .mp4 largos (Claude no puede subir > 7 MB); Claude prepara Reels.
- 15/12 21:13 (revisión programada): los 4 .mp4 largos ya están en Drive › Código Mafia › 02 · YouTube (subidos por Christian/Jager a las 21:09–21:12). Aún sin HECHO.txt de Jager ni capturas de métricas; ninguna orden creada. Notas de GitHub en las carpetas de vídeo renombradas como OBSOLETO.
- 16/12: creado el chat «Operaciones Muse · Oficina Jager» (session_015JFJBADpqTkyW8MBA2NBnS) para la prueba de los demás canales, la web y lo personal.

## 2026-12-16 — Chat Operaciones Muse: prueba de verticales
- Christian: los largos de YouTube los sube él el 17/12 desde el PC (privado en Studio; Muse configura). Ahora, un vertical de prueba por perfil; si funciona, un vertical al día por perfil (D-ESTUDIO-025). Stickman: Shorts + Reels IG, sin TikTok (D-ESTUDIO-024).
- Hecho y subido a Drive (MP4 + ficha): Aviación «Erebus» y La Ruleta Caliente «Gira la ruleta» (TikTok+IG, mié 16/12 19:00, D-ESTUDIO-026). Orden para Jager: `00 · Órdenes… › ORDEN_2026-12-16_prueba-verticales.txt`.
- Stickman: sus verticales ya están en Drive (chat de Stickman). Oficina 3D: 10 reels del chat de la oficina; su cola de Drive está vacía. El vertical de oficina que hice por error, retirado (a la papelera).
- Creadas `CANALES/la-ruleta-caliente/` y `CANALES/oficina-3d-personal/`.
- 16/12 01:50: Oficina 3D, reels 1–5 en la cola (uno al día 16–20/12 a las 19:00). Orden única para Muse: ORDEN_2026-12-16_programar-verticales.txt (solo verticales: Aviación, Ruleta, Oficina, Stickman).
- **Siguiente paso concreto:** el «APROBADO» de Christian a Muse → Muse programa. 17/12: fichas de los 5 largos (Spanair o Erebus, Urquijo, Anillos, Manuscritos; Stickman su chat) cuando Christian confirme qué MP4 sube. 18–19/12: HECHO.txt y capturas a 24/48 h.
- 16/12 (madrugada): segunda tanda de verticales en Drive con ficha → Aviación 02–06 (17–21/12) y La Ruleta Caliente 02–07 (17–22/12), todos a las 19:00. Orden: `ORDEN_2026-12-16_verticales-tanda-2.txt`. Oficina 3D: 10 reels hasta el 25/12 (chat de la oficina). Stickman: su chat.
- Restauración completa del material de Erebus en marcha (para tener el largo entero si Christian lo quiere subir). Si el contenedor se recicla: `python3 ESTUDIO/herramientas/video/material/restaurar_lento.py <carpeta del vídeo>` (no toca el catálogo y reintenta los 429).
- **Siguiente paso concreto:** el «APROBADO» de Christian a las dos órdenes. Siguiente tanda: Aviación desde el 22/12 (MH370 o capítulos de otro largo) y La Ruleta Caliente desde el 23/12, después de ver cómo funcionan el 01 y el 02 (24/48 h).
- 16/12: D-ESTUDIO-027. El chat Operaciones Muse hace todos los verticales (Aviación, La Ruleta Caliente, Oficina 3D, Stickman Shorts e IG); los largos, cada canal en su chat. Cobertura actual: Aviación hasta el 21/12, La Ruleta Caliente hasta el 22/12 (vídeos) y el 21/12 (fotos), Oficina hasta el 25/12, Stickman según su cola.
- 16/12: creado el chat dedicado «Historias Prohibidas (Jager Crime) · producción de vídeos» (session_015JFJB92PyGMaaGDshr2jTX). Regla de Christian: los vídeos de cada canal nunca pueden parecerse entre sí (especial cuidado con Código Mafia, también crimen en España).
- 16/12 21:13 (revisión programada): HECHO.txt de Jager en Spider → programado 16/12 19:00 (https://youtu.be/6goC_-DVr_8, A/B, lista y pantalla final según ficha). Sin capturas de métricas aún (24 h: jue 17/12 ~19:00). Órdenes nuevas en el buzón son de Operaciones Muse (ruleta, verticales), no de Código Mafia. Sin órdenes de Código Mafia.
- 17/12 noche: leídos todos los documentos de Jager en Drive (cambio de norma, lista de dos semanas, 20 fichas que faltan, 7 órdenes de noticias, advertencia de TikTok, métricas de 24 h). Prompts para cada chat en `ESTUDIO/PROMPTS_CHATS/` (D-ESTUDIO-028). Métricas de verticales: Aviación 250 visualizaciones en TikTok, la mayoría se va en el segundo 1 (el 2,3 % lo ve entero); Oficina 230 en TikTok y 192 en IG; Stickman Short 1.417; La Ruleta Caliente IG 2 y TikTok borrado por advertencia. Spider: CTR 7,8 %, media 5:25 de 9:21.

## 2026-12-17 (noche) — Chat Jager Explica (nuevo)
- Anillos (borrador de Studio «Tierra Anillos Pixelido», 20/12 19:00): ficha en borrador en `CANALES/jager-explica/VIDEOS/2026-10-23_si-la-tierra-tuviera-anillos/PUBLICACION.md` y miniaturas A «¿YA PASÓ?» y B «¿DESDE ESPAÑA?» (Pixabay más anillo dibujado por código; Gemini sigue con error 429). **No está en Drive todavía.**
- Pendiente de Christian: duración exacta del borrador (para los capítulos), lista de reproducción, visto bueno de las miniaturas; si Lewisuchus está aprobada o no (la orden de Drive de las 20:31 dice que sí; la de las 22:00 dice «sin decidir»); 2 temas largos; estilo de montaje y voz (D-ESTUDIO-020).
- Bloqueo: este entorno no llega a monash.edu, doi.org, nasa.gov, eso.org ni crossref, así que no puede verificar fuentes científicas nuevas (Lewisuchus).

## 2026-12-17 (noche) — Historias Prohibidas (chat del canal)
- Ficha de «01 Urquijo» en Drive (Historias Prohibidas › 01 · Cola › «1 · Urquijo · sáb 19-12 19h»): ficha + miniatura A (Pixelido). Miniatura B pendiente: Gemini responde 429; prompt en la ficha para Christian. Sin capítulos (no hay marcas de tiempo del montaje de Pixelido).
- Propuestos 3 largos nuevos (23, 27 y 30/12): Puerto Hurraco (JC-I003), Fago (JC-I006) y El Arropiero (JC-I007). Pendiente del ok de Christian a cada tema y a la guía de estilo «El expediente».
- 18/12: Christian aprueba la guía «El expediente» (D-ESTILO-HP) y los 3 temas (D-TEMAS-DIC). Puerto Hurraco: FICHA, INVESTIGACION y GUION v1 (~1.740 palabras, ~12 min) en `CANALES/jager-crime/VIDEOS/2026-12-18_puerto-hurraco/`. Pendiente: aprobación del guion y de la voz (propuesta Carmen, ElevenLabs 8gK5gnQBZnJWm1ta8R8X). El conector de ElevenLabs no deja consultar el saldo (pide reconectar con más permisos).

## 2026-12-18 (madrugada) — Operaciones Muse
- 18/12 madrugada: encargos enviados a los 7 chats; creados los chats de Jager Explica y Archivos Sagrados; D-ESTUDIO-029 y ESTUDIO/PROTOCOLO_ENGANCHE.md. Verticales de Aviación 07–11 (22–26/12, formato nuevo) en Drive con orden para Jager. Orden de Urquijo (Historias Prohibidas, 19/12) para Jager. Respuestas de los chats: Archivos Sagrados («02 Pastor» = Manuscritos; propone Sábana Santa y Evangelio de Judas), Jager Explica (ficha de Anillos en el repositorio; le faltan la duración y la lista) e Historias Prohibidas (ficha de Urquijo en Drive; propone Puerto Hurraco, Fago y El Arropiero). Todo pendiente de Christian.
- 18/12: D-ESTUDIO-030. Operaciones Muse deja de producir: cada vídeo se hace en el chat de su canal. Verticales pendientes repartidos: Aviación 27–31/12 → chat de Aviación; Stickman 23, 25, 26, 27, 29, 30 y 31/12 → chat de Stickman; Oficina 27–31/12 → chat «Oficinas Jager»; La Ruleta Caliente 23–31/12 (solo IG; TikTok parado) → chat «Página web de videochat».

## 2026-12-18 (madrugada) — Chat Jager Aviación
- Hecho: ficha de «02 Alarma» (Spanair, borrador ya en Studio) para el sáb 19/12 a las 19:00, con miniaturas A (la de Christian) y B «FALTABA ESTO», en Drive › 01 · Cola › «12 · YouTube largo · 02 Alarma (Spanair) · sáb 19-12 19h». Propone otro título («154 VÍCTIMAS por un error que NADIE VIO») porque la miniatura repetía el registrado. Va sin capítulos (no hay marcas de tiempo). Ficha de Erebus para el mar 22/12 a las 19:00, con miniaturas A/B hechas por código, en «13 · YouTube largo · Erebus…». El MP4 (131,9 MB) no cabe por el conector (límite de unos 7 MB): se ha enviado a Christian por el chat para que lo suba él a Studio. Operaciones Muse avisada de las dos.
- Límites del conector de Drive: descarga hasta 10 MB y subida hasta unos 7 MB. Por eso no se pueden sacar verticales de 02_Alarma.mp4 (1,9 GB).
- easyJet EZY8083: investigación, guion v1 y bloques de voz hechos. **Bloqueado: ElevenLabs tiene 0 créditos** (no se cobró nada). Sin voz no hay montaje ni verticales del 27 al 31/12.
- **Siguiente paso concreto:** que Christian recargue ElevenLabs (o decida otra voz). Después: voz → montaje → ficha → verticales. Christian tiene que confirmar el tercer tema (A220 / Aena / MH370).
- 18/12 03:45 · BLOQUEO COMÚN: ElevenLabs a 0 créditos (cuota de 213.844 agotada; lo detectó el chat de Aviación con easyJet, que necesita unos 3.400). Avisados todos los chats que usan voz: que no lancen locuciones, que adelanten todo lo demás y que digan cuántos créditos necesitan. Pendiente de Christian: recargar (una sola vez, sumando lo que pida cada chat) u otra voz. Afecta a los verticales de Aviación del 27 al 31/12 (salen de easyJet), a los largos nuevos de todos los canales, a los Shorts de Stickman y a los reels de la oficina con voz.

## 2026-12-18 — Historias Prohibidas: créditos de voz
- 18/12 03:45: ElevenLabs a 0 créditos (aviso de Operaciones Muse). Historias Prohibidas necesita: Puerto Hurraco ≈ 9.800 caracteres (≈ 10.000 créditos); Fago y El Arropiero, estimados ≈ 10.000–12.000 cada uno; total ≈ 32.000 + 20 % de margen para retomas ≈ **38.000–40.000 créditos**. No se lanza ninguna locución hasta que Christian recargue y apruebe el guion.
- 17-18/12 (revisión programada, Código Mafia): Spider publicado; 24 h: 192 impr., CTR 7,8 %, 43 vis., 57 % visto, 0 subs → sin orden. AK-47, Vulchan y Maestro programados por Jager (HECHO.txt). Encargo recibido vía Operaciones Muse (ESTUDIO/PROMPTS_CHATS/1_codigo-mafia.txt): 7 fichas de borradores PX-02 + Lágrima; ElevenLabs a 0 créditos.

- 18/12 09:18 (revisión programada del buzón, Operaciones Muse): 11 documentos nuevos de Jager (02:50–03:10Z): PLAN VIRALIZACIÓN, CAMBIOS URGENTES DE GUION PARA VIRALIZAR, 8 «ORDEN VIRAL PARA CLAUDE» (una por canal/cuenta) y ESTILO verticales Oficina (referencias sinhumo.real, viralis.ai, d3trasdelmundo). Sin HECHO.txt ni métricas nuevas. Repartido a los 8 chats por send_message con las notas de abajo. Ninguna ficha nueva sin orden (Aviación 07–11, Spanair, Erebus y Urquijo ya la tienen).
  - Contradicciones avisadas a Christian: (1) Jager da por aprobados Redsys, Lágrima y Nemiña (antes en duda); (2) pide Shorts derivados en Código Mafia, Explica, Archivos e HP → choca con D-ESTUDIO-005, no se producen sin ok expreso; (3) vuelve a proponer Baraja y Arca (ya publicados); (4) quiere vídeo en todos los canales hoy a las 19:00, pero ElevenLabs está a 0 créditos; solo pueden llegar Anillos (ya montado, falta ficha) y quizá 02 Pastor.
  - Créditos de ElevenLabs reportados: Aviación ≈3.400 (easyJet) · HP ≈38–40k · Explica ≈45k · faltan Código Mafia, Stickman, Archivos y Oficina.
- 18/12 09:22: Archivos Sagrados dejó la ficha de «02 Pastor» (Manuscritos del Mar Muerto, ya montado, sin voz) en la cola. ORDEN_2026-12-18_archivos-largo-02-pastor.txt en el buzón, PENDIENTE del APROBADO (hoy 19:00 si llega antes de las 18:35; si no, 19/12). Faltan: confirmar que el borrador de Studio es ese vídeo, ok al título nuevo (58 caracteres) y las 2 miniaturas (¿las genera el chat o Christian?). Créditos de Archivos para 3 largos nuevos: ≈60–75k caracteres.
- 18/12 09:23: Jager Explica dejó la ficha de Anillos con miniaturas A y B (el borrador ya está en Studio). ORDEN_2026-12-18_explica-largo-anillos.txt en el buzón, PENDIENTE del APROBADO (hoy 19:00 si llega antes de las 18:35; si no, dom 20/12). Falta que Christian diga la lista de reproducción. Lewisuchus bloqueado: el entorno del chat no llega a las webs científicas (Christian tiene que permitir esos hosts).
- 18/12 09:24: Aviación lleva easyJet (guion v2) y A220 (TSB 16/12, guion v1), con las fichas en borrador. Créditos de ElevenLabs: unos 6.600 (9.600 con Aena). Propone dejar Aena solo en un vertical, porque el gancho «nadie lo vio» no se sostiene: Aena detectó el acceso el 14/12. Decide Christian. Calendario si hay voz: easyJet el 26/12, A220 el 29/12 y verticales del 27 al 31/12. La recreación de los controladores va rotulada (sin derechos sobre el vídeo real).
- 18/12 09:26: Stickman dejó en Drive las fichas de los 8 largos (video03 y 06–12), con miniaturas A y B y los borradores ya en Studio. ORDEN_2026-12-18_stickman-largos-03-12.txt en el buzón, PENDIENTE del APROBADO. Calendario: 18/12 (o 19/12), 22, 26, 28 y 30/12, 02, 05 y 08/01. Video02 no repite el vídeo del 9/12, aunque comparte formato y temas con los Shorts de esta semana; Christian decide si sale el 23/12 o en 2027. Verticales del 23 al 31/12: unos 5.000 créditos.
### 18/12 (mañana) — Código Mafia
Fichas de los 7 borradores PX-02 en Drive (carpetas 5–11 de la Cola); Charlines bloqueado. Serie «Operaciones»: estructuras v0 listas, guiones completos esperan la aprobación de Christian; voz bloqueada (0 créditos, harían falta ~15.000). Siguiente: OK de Christian a fechas y estructuras; miniaturas con Nano Banana.
- 18/12 09:30: Código Mafia dejó las fichas de los borradores 5 a 11 en la cola. ORDEN_2026-12-18_codigo-mafia-largos-05-11.txt en el buzón, PENDIENTE del APROBADO y de las miniaturas (las genera Christian con Nano Banana). Fechas: 25/12 Troika, 28/12, 30/12, 02/01, 05/01 y 08/01. «12 85 Años» BLOQUEADO porque anuncia el Narcosubmarino, que no está publicado. Serie «Operaciones» (Redsys, Lágrima, Nemiña): estructura v0 pendiente de aprobar; voz ≈15k créditos.
  - Créditos totales de ElevenLabs reportados: Aviación 6,6k (9,6k con Aena) · HP 38–40k · Explica 45k · Archivos 60–75k · Stickman 5k · Código Mafia 15k ≈ 170–190k. Falta Oficina.
- 18/12 09:33: La Ruleta dejó 9 reels para Instagram (R01–R09, serie «¿Te quedas o giras?», del 23 al 31/12 a las 19:00) con MP4, portada y ficha. ORDEN_2026-12-18_ruleta-ig-reels-R01-R09.txt en el buzón, PENDIENTE del APROBADO. Nota sobre la advertencia de TikTok en «02 · TikTok» para Christian; TikTok sigue parado. Ojo: R03 afirma que «quien te ve no sabe tu IP»; Christian debe confirmar que la web lo cumple (afirmación técnica). El chat de La Ruleta no puede escribir en este repo: su trabajo está en otro repositorio.
- 18/12 12:20 (revisión programada): nada nuevo en Drive desde las 09:32 (ni documentos de Jager, ni HECHO.txt, ni métricas). Siguen pendientes del APROBADO de Christian para hoy a las 19:00, con límite a las 18:35: Anillos, 02 Pastor (sin miniaturas) y Stickman «Regalos peligrosos».
- 18/12 15:20 (revisión programada): sin novedades en Drive desde las 12:20. Siguen sin APROBADO para hoy a las 19:00 (límite 18:35): Anillos, 02 Pastor y Regalos peligrosos.
- 18/12 16:21: APROBADO de Christian («Si») para hoy a las 19:00: Anillos (sin lista), 02 Pastor y Stickman «Regalos peligrosos». Archivo APROBADO_2026-12-18_hoy-19h_anillos-pastor-regalos.txt en el buzón. 02 Pastor solo sale hoy si sus miniaturas están en la carpeta a las 18:35 (pedidas con urgencia al chat de Archivos); si no, pasa al 19/12. Los otros 7 largos de Stickman, Código Mafia 5–11 y La Ruleta R01–R09 siguen pendientes.

- 18/12 (mañana) · Historias Prohibidas: órdenes de viralización de Jager aplicadas. Urquijo: ficha v2 en Drive (comentario fijado de dos bandos y nota sobre el hook); la v1 queda marcada OBSOLETO. No se usa el hook «NO fue un robo» porque el vídeo no habla de robo. Puerto Hurraco: guion v2 con hook «NO iban de caza» en 0–2 s, re-hooks cada 60–90 s, CTA de compartido y anuncio del siguiente expediente. Sigue pendiente de la aprobación de Christian y de créditos de ElevenLabs.
- 18/12 16:22: Historias Prohibidas: ficha v2 de Urquijo (comentario de dos bandos; se mantiene el título «Lo CONDENARON… ¿pero estaba SOLO?»; descartado el hook «NO fue un robo», que no está en el vídeo ni en la sentencia). ANEXO a su ORDEN en el buzón. Sale el sábado 19/12 a las 19:00, PENDIENTE del APROBADO. Puerto Hurraco v2 pendiente del ok y de la voz.
- 18/12 16:24: Las miniaturas A y B de 02 Pastor ya están en su carpeta (vidIQ ha gastado 24 créditos y le quedan 21). He dejado un ANEXO al APROBADO en el buzón: 02 Pastor se programa hoy a las 19:00 junto a Anillos y Regalos peligrosos.
- 18/12 16:25: Explica (Lewisuchus): no hay publicación nueva (la última es Agnolín et al., 2021). El hook de Jager es falso (es un dinosauriforme silesáurido) y el chat propone «Se llama "cocodrilo"… y NO es un cocodrilo». He dejado en el buzón PREGUNTA_2026-12-18_explica-lewisuchus-fuente.txt pidiendo a Jager el enlace de la «noticia del 17/12».
- 18/12 17:06: Oficina: 7 verticales (27/12–02/01, serie «La oficina de IA») con guion, montaje y ficha; falta grabar las voces (≈5.000 créditos). Total de créditos de ElevenLabs que piden todos los chats: ≈175–195k.
- 18/12 17:20: El «segundo reel» de Oficina 11 Navidad es una frase de Jager (CAMBIOS URGENTES y ORDEN VIRAL Oficina); solo existe el vídeo de 44 s. Dejada la PREGUNTA_2026-12-18_oficina-11-segundo-reel.txt en el buzón y avisado el chat de Oficina. El 11 sigue pendiente del ok de Christian.
- 18/12 17:25: Aclarado por Christian: el «segundo reel» es el 12, «Así trabaja Claude con Muse» («mientras duermo»), no una segunda pieza de Navidad. Oficina 11 es independiente (sábado 26/12), pendiente solo de su ok. Serie 12–18 del 27/12 al 02/01, a la espera de voz (≈5.000 créditos). RESPUESTA dejada a Jager en el buzón.
- 18/12 18:20 (revisión programada): HECHO de Jager. Programados para hoy a las 19:00 con A/B: Archivos «Una PIEDRA en una cueva…» https://youtu.be/FAIg2_ER7Io · Explica «Si la TIERRA tuviera ANILLOS…» https://youtu.be/yvmPei7E2Es · Stickman «En 1950 regalaban URANIO…» https://youtu.be/8wdpeM_ZQbI (lista nueva «Navidad oscura»; la ficha citaba un título que no existe en el canal). Comentarios fijados a las 19:10. Avisados los 3 chats. Sin respuesta aún de Jager a las PREGUNTAS (Lewisuchus).
- 18/12 18:30: Christian: «Haz todo lo que diga muse y empieza a generar el contenido que le falte» (D-ESTUDIO-031). Enviada la orden de producción a los 8 chats. Código Mafia genera las 12 miniaturas; La Ruleta verifica R03 (IP). La voz sigue bloqueada (ElevenLabs a 0). El APROBADO general de publicación para Jager (Urquijo, Stickman 06–12, Código Mafia 5–11, Ruleta R01–R09, Oficina 11 y órdenes de Aviación) quedó bloqueado por el control de permisos; pendiente de confirmar.
- 18/12 20:47: Con permiso expreso de Christian, se deja en el buzón el APROBADO_2026-12-18_christian-delega-plan-viral.txt: Urquijo 19/12, Stickman 06–12, Código Mafia 5–11 (solo con miniaturas), Ruleta R01–R09 en IG (R03 condicionado a verificar la IP), Oficina 11 el 26/12 y las órdenes de Aviación (Erebus, cuando haya MP4 en Studio). Siguen sin aprobar: el cadáver de 1970, la musaraña, GJ 725A y el TikTok de La Ruleta.
- 18/12 20:48: Código Mafia: guiones v1 de Redsys, Lágrima y Nemiña completos (4,5–6,5 min cada uno; voz ≈6.800 créditos, corrige los 15k). No genera las 12 miniaturas: Christian dijo que las hace él con Nano Banana, y hacerlas en el chat gastaría créditos de vidIQ sin su sí. Tampoco hace verticales de YouTube: pide un sí directo para cambiar D-ESTUDIO-005.
- 18/12 20:50: La Ruleta: R03 (IP) comprobado y cierto (TURN, solo relé). Arreglado un hueco en reino-peludos (704b2ce): Christian tiene que desplegarlo en el servidor antes del 25/12. Fotos F3, F4 y F5 rehechas con texto grande → ORDEN_2026-12-18_ruleta-fotos-F3-F5-con-texto.txt en el buzón (F5 es la más insinuante; Christian puede quitarla). Tanda de enero en curso.
- 18/12 20:51: Explica: sí hay estudio nuevo de Lewisuchus (Ezcurra et al., Nature Ecol. Evol., 16/12/2026). Guion v1, miniaturas A y B y ficha en borrador; faltan voz y montaje. PREGUNTA a Jager sustituida por RESPUESTA. El chat no hace el vertical de apoyo sin el sí expreso de Christian (D-ESTUDIO-005).
- 18/12 20:55: Christian: las miniaturas de Código Mafia las hace él; Shorts de apoyo en YouTube aprobados; F5 se mantiene (D-ESTUDIO-032). Avisados los chats.

- 18/12 (noche) · Historias Prohibidas: Puerto Hurraco con ficha BORRADOR, miniaturas A/B (por código, Pixabay) y plan de montaje; en Drive «2 · Puerto Hurraco · mié 23-12 19h (BORRADOR, falta MP4)». Guiones v1 de Fago (~6 min) y El Arropiero (~5,5 min): cortos porque solo usan hechos contrastados. Verticales no (el canal no tiene perfiles verticales, D-ESTUDIO-005). Créditos de voz revisados: ≈ 23.500 con margen.
- 18/12 20:56: Archivos: Burgos (22/12) con ficha en borrador y miniatura A. Faltan la B (vidIQ tiene 9 créditos; se genera tras la recarga diaria), la voz (≈9k) y el montaje. El guion v1 espera el ok de Christian. La propuesta de ESTILO.md choca con D-ESTUDIO-007 (Berto también en Historias Prohibidas): decide Christian. Aclarado al chat que los verticales/Shorts los hace él (D-ESTUDIO-030 y 032).
- 18/12 22:20 (revisión programada, con retraso): Christian dice que ya hay créditos de ElevenLabs [DATO CHRISTIAN; no verificable desde aquí, el conector pide reconectar]. Avisados los 7 chats con voz, con prioridad por fecha.
  - Doc nuevo de Jager: «MÁQUINA ALTO RENDIMIENTO · ANTI-SCROLL Y ANTI-CAÍDA RETENCIÓN» (las puertas que debe cumplir cada ficha). Repartido a los 8 chats.
  - Métricas: Spider 48 h: 58 vistas, 326 impr., CTR 7,1 %, 56 %. Gato 48 h: 1.422 vistas, 54,2 % se quedan. Perchta 24 h: 1.153 vistas, 62,8 % se quedan. Erebus vertical 48 h: TikTok 252, IG 7. Oficina 1 48 h: TikTok 231, IG 192. Oficina 2 24 h: TikTok 258 (media 3,25 s), IG 132. Gira la ruleta 48 h: IG 2; TikTok no disponible. Pasadas a cada chat con la lectura y la mejora.
  - HECHO de Jager: verticales de Aviación 07–11 programados en IG (TikTok pendiente, desde navegador); reels de la Ruleta programados en IG hasta el 31/12.
  - Han aparecido miniaturas G1/G2 en carpetas de Código Mafia (troika, emperador, mocro, hells, garbanzos, malaya, charlines): el chat comprueba a qué vídeo corresponde cada una. Urquijo B y Burgos B subidas.
  - Pendiente de Christian: mandar al chat de Explica el MP3 de Anillos (o un recorte de 0:00 a 0:40) para el Short; desplegar el arreglo de IP de la Ruleta antes del 25/12; subir el MP4 de Erebus a Studio.
- 18/12 22:24: Aviación ha grabado las locuciones (voz Pepe García): easyJet 3.546, A220 3.130 y vertical de Aena 336 créditos; 7.012 en total. Ya hay créditos, confirmado de hecho. Montaje en curso.
- 18/12 22:28: La Ruleta ha entregado la tanda de enero, R10–R18, para Instagram del 01/01 al 09/01. He dejado en el buzón la ORDEN_2026-12-18_ruleta-ig-reels-R10-R18.txt, PENDIENTE del APROBADO, porque el aprobado del 18/12 solo cubre R01–R09.
- 18/12 22:30: Código Mafia: voz grabada (voz Santiago) para Redsys (2.989), Lágrima (2.059) y Nemiña (2.363), 7.409 créditos en total; empiezan los montajes. Christian ha subido las 14 miniaturas de los borradores 5–11, así que Jager puede programarlos según el aprobado. Para los Shorts de 5–11 hacen falta los MP4 de Pixelido (están en Studio): Christian tiene que pasar recortes de ≤10 MB por el chat (el conector no descarga más).
- 18/12 22:40: Stickman ha terminado los 7 verticales del 23 al 31/12 (Shorts a las 13:00 e IG a las 20:00), con unos 2.047 créditos de voz. Dejada en el buzón la ORDEN_2026-12-18_stickman-shorts-V1-V7.txt, PENDIENTE del APROBADO, porque el aprobado del 18/12 solo cubre los largos. Créditos de voz gastados hoy: unos 16.500 (Aviación 7.012, Código Mafia 7.409 y Stickman 2.047).
- 18/12 22:42: Archivos: 2 Shorts de apoyo de 02 Pastor (19/12 y 21/12 a las 13:00), sacados del audio del largo. Dejada la ORDEN_2026-12-18_archivos-shorts-pastor.txt en el buzón, PENDIENTE del APROBADO. A vidIQ le quedan 3 créditos. La voz de Burgos (22/12) sigue sin grabar porque Christian aún no ha elegido entre Berto y una voz propia (choca con D-ESTUDIO-007).
- 18/12 22:43: Archivos: Berto no existe en ElevenLabs (es una voz de Pixelido). El chat propone como voz propia del canal «José Bionada – Cinematic Narrator» (no la usa ningún otro canal); Burgos (≈9.000 créditos) espera el ok de Christian. La miniatura B de Burgos la subió Christian y exagera el hallazgo (muchos sarcófagos frente a una cripta pequeña con dos conjuntos de huesos): decide Christian si se queda. Las puertas de MÁQUINA ya están aplicadas a Burgos.
- 18/12 22:45: Código Mafia: las miniaturas 5–11 están comprobadas (el nombre de archivo es el slug del proyecto) y he dejado un ANEXO a Jager en el buzón para que programe. Serie «Operaciones»: fichas 12–14 subidas con el anexo de MÁQUINA; fechas propuestas: Redsys 21/12, Nemiña 22/12 y Lágrima 27/12, pendientes del ok de Christian. Faltan las 6 miniaturas (las hace Christian) y los MP4, que pesan más de 7 MB: Christian tendrá que subirlos.
- 18/12 22:47: Aviación: easyJet montado (7:31, 62 MB), con ficha y miniaturas A/B en la cola. El MP4 se le ha pasado a Christian por el chat para que lo suba en privado a Studio. Dejada en el buzón la ORDEN_2026-12-18_aviacion-largo-easyjet.txt (26/12 a las 19:00), PENDIENTE del APROBADO. Se están renderizando A220 y Aena.
- 18/12 22:48: Explica: Lewisuchus terminado (6:37, voz propia «Pablo», 2.919 créditos), con ficha y miniaturas A/B en la cola. Christian tiene que subir el MP4 (129 MB) a Studio. Dejada en el buzón la ORDEN_2026-12-18_explica-largo-lewisuchus.txt (dom 20/12 a las 19:00), PENDIENTE del APROBADO. Créditos de ElevenLabs gastados hoy: unos 19.400.
- 18/12 22:49: Historias Prohibidas: voz de Puerto Hurraco grabada (5.036 créditos, 11:41) con la voz femenina aprobada en ese chat (D-ESTILO-HP). D-ESTUDIO-007 (Berto) queda sustituida para HP; montaje en curso. Shorts de Urquijo inviables, porque su MP4 pesa 2 GB; se sacarán los de Puerto Hurraco. Créditos de ElevenLabs gastados hoy: unos 24.400.

## 2026-12-18 (noche) — Chat Jager Aviación
- Con los créditos ya recargados se grabaron las voces de easyJet (3.546 créditos), A220 (3.130) y el vertical de Aena (336): 7.012 en total, una toma de cada bloque.
- En Drive › 01 · Cola: «14 · YouTube largo · easyJet sin flaps (Palma) · sáb 26-12 19h» y «15 · YouTube largo · airBaltic A220 software · mar 29-12 19h», cada uno con ficha y miniaturas A/B. Los MP4 (62 y 48 MB) se le han pasado a Christian por el chat, porque el conector solo sube unos 7 MB.
- Verticales: V12 Aena (dom 27/12), V13 y V14 easyJet (lun 28 y mar 29/12), V15 y V16 A220 (mié 30 y jue 31/12), todos a las 19:00 y cada uno con su MP4 y su ficha.
- Herramientas nuevas: tecnica_ja.py (ala con flaps, curva, pistas, N1, pseudocódigo, redundancia, Mallorca), bimotores en vuelo_ja.py, vertical_ja.py (recorta verticales del MP4 final con el gancho a pantalla completa) y miniaturas_ja.py.
- **Siguiente paso concreto:** ok de Christian a las fichas (02 Alarma 19/12, Erebus 22/12, easyJet 26/12, A220 29/12 y verticales V12–V16). Subir los largos a Studio. Leer las métricas de Jager a las 24 y 48 h.
- 18/12 23:07: Aviación entrega el largo A220 (29/12; MP4 de 48 MB que debe subir Christian) y los verticales V12–V16 (27–31/12, en TikTok e IG). Dejada en el buzón la ORDEN_2026-12-18_aviacion-A220-y-verticales-V12-V16.txt, PENDIENTE del APROBADO.
- 18/12 23:18: Código Mafia ha terminado la serie «Operaciones»: Redsys (6:54), Nemiña (5:26) y Lágrima (4:55), cada largo con 2 Shorts de apoyo. Dejada en el buzón la ORDEN_2026-12-18_codigo-mafia-operaciones-redsys-nemina-lagrima.txt, PENDIENTE del APROBADO, de las 6 miniaturas (las hace Christian) y de los MP4 (los sube Christian). Fechas propuestas: 21/12, 22/12 y 27/12.
- 19/12 01:22: La Oficina ha entregado los reels 19–26 (del 03/01 al 10/01) y ha sustituido el 17, que colaba 1 s de La Ruleta. ORDEN_2026-12-19_oficina-reels-12-26.txt en el buzón, PENDIENTE del APROBADO; cubre los reels 12–26.
- 19/12 09:20 (revisión programada): nada nuevo en Drive desde las 01:22. URGENTE para hoy: Urquijo (HP, 19:00) está aprobado desde el 18/12 a las 20:47, pero aún no hay HECHO de Jager. El Short «SE VENDEN» de Archivos (hoy a las 13:00) sigue sin APROBADO y no saldrá.
- 19/12 12:20 (revisión programada): Jager ha programado los reels 11–18 de la Oficina (26/12–02/01, TikTok e IG) con «aprobado por christian el 18-12-2026». Nuestro APROBADO escrito solo cubría el 11, así que el aprobado de 12–18 está pendiente de que Christian lo confirme (puede venir del «haz todo lo que diga muse»). Avisado el chat de Oficina, que comprobará que el 17 es el vídeo nuevo. Sigue sin HECHO de Urquijo para hoy a las 19:00.
- 19/12 15:20 (revisión programada): nada nuevo en Drive desde las 12:21. Sigue sin HECHO de Urquijo, que sale hoy a las 19:00. Christian avisado.
- 19/12 17:04: Oficina subió 6 piezas nuevas sin fecha (C1–C6) grabadas con el clip real del escritorio de Christian y su voz «Jager» (aprobada por él), con etiqueta de IA. Pendientes del APROBADO y de que Christian ponga las fechas. Christian confirmó en ese chat que el reel 26 puede decir «Muse, la nueva IA de Meta» y que la frase de ingresos (como meta) se queda.
- 19/12 17:25: El chat de la Oficina dice que Christian aprobó allí los reels 19–26 y C1–C6, intercalados del 03/01 al 16/01 a las 19:00. El aviso de APROBADO para Jager NO se ha dejado: el control de permisos lo bloqueó porque el aprobado llega por otra sesión. Falta que Christian lo confirme aquí.
- 19/12 17:30: Christian confirma aquí («Si») el aprobado de los reels 19–26 y C1–C6 de la Oficina. APROBADO_2026-12-19_oficina-19-26-y-C1-C6.txt dejado en el buzón para Jager.
- 19/12 17:30: Código Mafia: Christian aprobó en ese chat las fechas de «Operaciones»: Redsys el 21/12, Nemiña el 22/12 y Lágrima el 27/12. La orden propia del chat ya está en el buzón; los Shorts de apoyo quedan sin aprobar. Choque detectado: Troika el 25/12 contradice la regla de no publicar el 24–25 (D-CAL-DIC v2). Aviso a Jager para que la retenga hasta que Christian confirme fecha.

- 18–19/12 · Historias Prohibidas: **Puerto Hurraco terminado** (12:03, 1080p), verificado (voz en 1:00/6:00/11:00, sin silencios > 0,6 s, fotogramas). ElevenLabs: 5.036 créditos. Estilo nuevo `estilo_hp.py` + `audio_hp.py`. Ficha v2 con capítulos y miniaturas A/B en Drive («2 · Puerto Hurraco · mié 23-12 19h (falta subir MP4)»). El MP4 (285 MB) no cabe por el conector: enviado a Christian por el chat para que lo suba. Pendiente: APROBADO de Christian; Fago y El Arropiero (guiones v1 cortos) a la espera de ok.
- 19/12 17:30: HP: Puerto Hurraco terminado (12:03, 285 MB; Christian tiene que subir el MP4), con ficha v2 y miniaturas A y B. Dejada la ORDEN_2026-12-19_historias-prohibidas-puerto-hurraco.txt (mié 23/12 a las 19:00), PENDIENTE del APROBADO. Lewisuchus ya tiene ficha v2 (ANEXO dejado en el buzón).

- 19/12 · Historias Prohibidas: Short de apoyo «No iban de caza» (47 s, 9:16, subtítulos palabra a palabra; `VERTICAL/short_1.py`) en Drive «3 · Short «No iban de caza» · jue 24-12 13h (tras el largo)» con ficha y portada. Ficha v3 del largo con la puerta anti-caída (0–30 s exactos, rehooks con minuto). Short de Urquijo: no se puede (el MP4 y los audios de Pixelido superan el límite de descarga del conector).
- 19/12 18:03: Oficina: C7 (19/01) y C8 (23/01) aprobados por Christian en ese chat. ORDEN_2026-12-19_oficina-C7-C8.txt en el buzón, pendiente de que Christian lo confirme aquí. Los capítulos 27–34 se están renderizando y aún no están aprobados.
- 19/12 18:20 (revisión programada): Jager no ha dejado documentos, HECHO ni métricas nuevos desde las 15:20. URGENTE: Urquijo (hoy a las 19:00, aprobado) sigue sin HECHO; avisado Christian.
- 19/12 19:59: Oficina tiene en la cola los capítulos 27–34 (del 17/01 al 26/01, intercalados con C7 y C8), sin aprobar. No se pasa ninguna orden a Jager hasta que Christian los apruebe.
- 19/12 20:30: Orden de Christian para Stickman (la escribió en el chat de Explica): todo con animación del personaje, como los vídeos anteriores, sin montaje como el de otros canales. La he pasado al chat de Stickman para que revise V1–V7 y la he anotado en la GUIA_VERTICALES.
- 19/12 20:30: Stickman confirma que V1–V7 y los largos 03 y 06–12 son 100 % animación del personaje (motor propio, sin imágenes externas). No hay que rehacer nada.

### 19/12 21:13 — Código Mafia · revisión diaria
Sin HECHO.txt ni métricas nuevas de Jager en Código Mafia (AK-47 a 24 h aún no subido). Buzón: AVISO de Operaciones (retener Troika del 25/12 hasta que Christian fije fecha) y mi ORDEN_2026-12-19_codigo-mafia_operaciones (Redsys 21, Nemiña 22, Lágrima 27, aprobadas). No se crean órdenes nuevas.
- 19/12 21:20 (revisión programada): métricas nuevas. Perchta 48 h: YT 1.433, 62,6 % se quedan, +4 subs; IG 1.249. Oficina 3 24 h: TikTok 237, media 3,03 s; IG 85. Oficina 2 48 h: TikTok 258; IG 132. El archivo de métricas de 24 h de Krampus está vacío. Repartidas a Stickman y Oficina. Urquijo: no hay HECHO en la cola de HP (estaba aprobado para hoy a las 19:00); estado desconocido, avisado Christian.
- 20/12 01:05: D-ESTUDIO-033: Christian gestiona todo desde Operaciones Muse. Avisados los 8 chats de que envíen aquí todas sus preguntas, entregas y peticiones de aprobado.
- 20/12 02:50: Los 5 chats han enviado lo que necesitan de Christian. Juntado en ESTUDIO/PENDIENTE_CHRISTIAN.md.
- 20/12 03:00: Christian responde «Lo que mejor funcione hay que viralizar ya». Decisiones de producción comunicadas a los chats:
  - Archivos: voz José Bionada; seguir con Burgos, que tiene que rehacer la miniatura B.
  - HP: Fago y El Arropiero.
  - Explica: voz Pablo, estilo «cuaderno» y próximos largos.
  - Stickman: sin «sígueme» dentro del vídeo.
  El aviso de APROBADO general de publicación para Jager quedó bloqueado por el control de permisos; falta que Christian lo confirme.
- 20/12 02:49: Con permiso expreso de Christian, he dejado en el buzón el APROBADO_2026-12-20_christian-todo-pendiente.txt. Cubre:
  - Lewisuchus (hoy)
  - Shorts de Pastor
  - Aviación completa (Spanair pasa al 02/01 con título nuevo)
  - Puerto Hurraco y su Short; Urquijo el 27/12 si no salió
  - Stickman V1–V7 y video02 el 23/12
  - Troika el 26/12 y los Shorts de «Operaciones»
  - Ruleta R10–R18 (solo IG)
  - Oficina C7, C8 y 27–34
  Se publica cuando estén los MP4 y las miniaturas.
- 20/12 02:52: Christian, de forma expresa: «Apruébalo». Avisados los 8 chats del aprobado de su tanda.
- 20/12 02:55: CM: los Shorts B de Redsys y Nemiña pasan al 26/12 y al 27/12 a las 13:00, para respetar la regla de no publicar el 24 ni el 25 (D-CAL-DIC v2), igual que Troika. Decisión reversible tomada por Operaciones; Christian está informado. Stickman tiene marcados como aprobados los largos 06–12.
- 20/12 03:00 · Historias Prohibidas: Fago (5:46) y El Arropiero (5:29) montados y verificados (Whisper en 3 puntos, sin silencios, fotogramas revisados). Fichas v1 y miniaturas A/B en Drive, carpetas «4 · Fago · dom 27-12 19h» y «5 · El Arropiero · mié 30-12 19h» (falta subir MP4). MP4 enviados por el chat. Créditos de voz: Fago 2.358, Arropiero 2.172. Aviso: si Urquijo pasa al 27/12, coincide con Fago ese mismo día; hay que separar uno de los dos.
- 20/12 04:00: HP: Fago (5:46) y El Arropiero (5:29) montados; voz 4.530 créditos. Fago pasa al 28/12 para no chocar con Urquijo (27/12). Dejada en el buzón la ORDEN_2026-12-20_historias-prohibidas-fago-arropiero.txt, PENDIENTE del APROBADO y de los MP4. Stickman: refuerzo de Instagram (ORDEN_2026-12-20_stickman-refuerzo-instagram.txt), PENDIENTE del APROBADO porque toca contenido ya publicado.
- 20/12 09:25 (revisión programada):
  - Spanair y Urquijo se PUBLICARON el 19/12 a las 19:00 (sin HECHO; lo dicen las alertas de Jager). Corregido el aprobado del 20/12: queda anulado el paso de Spanair al 02/01 y no se toca lo publicado.
  - Docs nuevos de Jager:
    - CAMBIOS URGENTES CTR/RETENCIÓN (alertas a las 2, 6 y 24 h).
    - ALERTA 6H de Spanair y Urquijo: 4 impresiones y 0 vistas cada uno.
    - ORDEN URGENTE de vertical de apoyo para Spanair y de Short para Urquijo.
  - Métricas a 24 h:
    - Pastor: 0 vistas y 5 impresiones.
    - Regalos: 0 vistas y 4 impresiones.
    - Anillos: 30 vistas, 978 impresiones, CTR 1,6 %.
    - AK-47: 17 vistas, CTR 4,1 % (peor que Spider).
    - Krampus: 1.331 vistas, el 64 % se queda (el mejor Short).
  - Lectura general: los largos casi no reciben impresiones y los Shorts sí. Cada largo debe salir con su Short el mismo día.
  - Todo repartido a los chats.
- 20/12 09:30: Stickman:
  - Vikingos ya tiene Short el mismo día (22/12 a las 13:00). Jager le añadirá el largo como vídeo relacionado y el comentario fijado.
  - V4, V5 y V7 se quedan el día después de su largo.
  - Títulos y miniaturas A de 06–12 pasan a la fórmula de amenaza (aún no son públicos); el título actual queda como B.
  - Hay fichas duplicadas en las carpetas 03 y 07–12 (vale la del 20/12); el chat las limpia.
  - Lewisuchus revisado por Explica: ya cumple, no se toca.
- 20/12 12:20 (revisión programada): sin documentos, HECHO ni métricas nuevos de Jager desde las 09:21. Para hoy: Lewisuchus a las 19:00 (falta el MP4 de Christian) y el Short «SE VENDEN» de Archivos a las 13:00 (sin HECHO).
- 20/12 15:25 (revisión programada): documentos de Jager.
  - Nuevos: «ORDEN URGENTE EJECUCIÓN HOY · apuesta viral por canal»; «URGENTE CM recuperar exploración» (con datos: Alcasec 59k impresiones; desde el 13/12 los largos de CM no reciben exploración); «URGENTE CM narcopuertos antes de las 18:00, regla de las 18:30 sobre Vulchan».
  - APROBADOS de Christian por voz a las 13:57 (vía Jager): narcopuertos (CM) y Starship Flight 16 (Explica).
  - HECHO: verticales de Aviación V12 y V15 programados en IG.
  - Repartido a los 8 chats. RESPUESTA a Jager en el buzón: lo ya listo ya estaba aprobado; los MP4 los tiene que subir Christian (no los bloquea ElevenLabs); choque narcopuertos/Redsys el 21/12.
  - Pendientes del ok de Christian: La Maquinista, Nacho Vidal, Abuya y Copacabana.
- 20/12 03:05 · Historias Prohibidas: Muse transmite el APROBADO de Christian (Puerto Hurraco 23/12 19:00, Short 24/12 13:00, Urquijo 27/12 19:00). Comprobado en la API de YouTube que Urquijo YA se publicó el 19/12 19:00 (70rBC21ZM8c, público), así que no ocupa el 27/12: Fago se queda el domingo 27/12 19:00. Leída la ALERTA 6H de Urquijo en Drive (4 impresiones, 0 vistas a las 6 h): sus 6 cambios se aplican desde el próximo largo.
- 20/12 15:30: Código Mafia: Short de Vulchan (21/12 a las 13:00) y miniaturas de Redsys hechos. Narcopuertos casi terminado (render hacia las 16:15). Según la regla de Jager, sale hoy a las 19:00 y Vulchan pasa al 21/12 a las 19:00, si Christian sube el MP4 antes de las 18:30. Propuesta de calendario: Redsys el 22/12, Nemiña el 28/12, Compañeros el 29/12. Explica: Short de Starship listo para hoy a las 20:30 (ORDEN en el buzón). Stickman: Short de la Cabra el 21/12 a las 16:00 (ORDEN). La Ruleta: E1 Navidad, sin fecha. Todo pendiente del APROBADO.
- 20/12 14:40 · Historias Prohibidas: Short de Urquijo «¿Estaba solo?» LISTO. Montaje propio vertical (`VIDEOS/2026-10-23_marqueses-urquijo/VERTICAL/short_1.py`), 45,7 s, voz nueva (288 créditos), ficha y portada aparte en Drive, carpeta «0 · Short «¿Estaba solo?» (Urquijo) · lun 21-12 13h»; MP4 enviado por el chat. Cambios de la ALERTA 6H aplicados a Puerto Hurraco (ficha v4), Fago y El Arropiero (fichas v2): título con el caso delante, miniaturas de ≤ 3 palabras con promesas distintas, caso + lugar al principio de la descripción. Fago se queda el 27/12 (Urquijo ya salió el 19/12).
- 20/12 15:40:
  - Código Mafia: narcopuertos TERMINADO (3:56, 106 MB) → ORDEN_2026-12-20_codigo-mafia-narcopuertos.txt (regla de las 18:30 y reordenación), PENDIENTE del APROBADO y de que Christian suba el MP4.
  - HP: Short «¿Estaba solo?» listo para el 21/12 a las 13:00; nuevas fichas de Puerto Hurraco (v4), Fago (v2, vuelve al 27/12) y El Arropiero (v2) → ORDEN en el buzón, pendiente del APROBADO.
- 20/12 16:47: Archivos: Burgos montado (9:12, 131 MB; el MP4 se descarga desde el enlace de ENLACE_MP4.txt, válido hasta el 27/12) con miniatura B rehecha, y Short del 21/12 a las 19:00. ORDEN_2026-12-20_archivos-burgos-largo-y-short.txt en el buzón, PENDIENTE del APROBADO. Siguientes: Sábana Santa (26/12) y Judas (29/12) con guion v1; falta la voz.
- 20/12 17:00: D-ESTUDIO-034: los MP4 grandes se pasan por enlace de vidIQ. Comunicado a los chats y a Jager.
- 20/12 17:05: Christian: «Apruébalo todo. Pero hay que ir rectificando y ajustando lo que no funciona y hacer viralizar vídeos». He dejado en el buzón el APROBADO_2026-12-20b_christian-todo-pendiente.txt, que cubre:
  - Código Mafia: narcopuertos y la reordenación.
  - Jager Explica: Short de Starship y Lewisuchus.
  - Stickman: la Cabra y el refuerzo de IG.
  - Historias Prohibidas: Short de Urquijo, Puerto Hurraco v4, Fago (27/12) y El Arropiero.
  - Archivos: Burgos y su Short.
  - La Ruleta: E1, el 21/12.
  Siguen sin aprobar La Maquinista, Nacho Vidal, Abuya y Copacabana. Avisados los 7 chats.
- 20/12 16:52: Narcopuertos (paquete completo, MP4 por vidIQ) y Lewisuchus (MP4 por vidIQ) listos para hoy a las 19:00. Aviso URGENTE a Jager en el buzón; Vulchan pasa al 21/12.
- 20/12 16:55: MP4 por vidIQ ya listos: Lewisuchus, narcopuertos, Puerto Hurraco, Erebus, easyJet y A220 (todos con ENLACE_MP4.txt). Pendiente de Christian: extender los Shorts de YouTube (D-ESTUDIO-032) a Aviación (vertical de apoyo de Spanair) y aprobar los temas nuevos (La Maquinista, Abuya, Copacabana; Nacho Vidal desaconsejado).
- 20/12 15:55 · Historias Prohibidas (D-ESTUDIO-034): MP4 subidos a la biblioteca de vidIQ, todos en estado «ready»; el enlace firmado (caduca hacia el 27/12) está en ENLACE_MP4.txt dentro de cada carpeta de Drive. uploadId:
  - Puerto Hurraco 90719b78-7a35-4c5f-9d5f-116fe99a9020
  - Fago c3f05ae0-f526-4942-9321-01f0ca8b57a8
  - El Arropiero 207f8ac9-f437-4b27-8c0c-de931695ec5d (sale el 30/12: renovar el enlace antes)
  - Short Urquijo HD f02f0b6d-1357-48cb-9490-7778366a0799
- 20/12 17:00: D-ESTUDIO-035. Shorts y largos en todos los canales. Aprobados La Maquinista, Abuya y Copacabana. Exigencia de mejores resultados.
- 20/12 17:05: Christian aprueba cambiar el título de AK-47 (el CTR estaba en 4,1 %) y vigilar La Maquinista 48–72 h antes de producir nada. APROBADO_2026-12-20d en el buzón. Calendario CM (D-CAL-DIC v5): 20 narcopuertos · 21 Vulchan · 22 Redsys · 23 Maestro · 26 Troika · 27 Lágrima · 28 Nemiña · 29 Compañeros · 30 Princesa.
- 20/12 17:10: Christian pide mejorar las métricas de todo y preguntar a Jager por el algoritmo para hacer contenido anti-scroll. He dejado en el buzón la PREGUNTA_2026-12-20_algoritmo-antiscroll-por-plataforma.txt (señales, prueba inicial, duración y ritmo, horarios, qué frena a nuestras cuentas y 3 cambios por canal). Con su respuesta actualizo PROTOCOLO_ENGANCHE.
- 20/12 16:10 · Historias Prohibidas (D-ESTUDIO-035, un Short por largo el mismo día):
  - Shorts de Fago «No fue un desconocido» (58,5 s) y de El Arropiero «48 confesiones» (58,1 s), hechos con la herramienta nueva `ESTUDIO/herramientas/video/montaje/short_hp.py`: arranque del largo en vertical sin recortar rótulos, sin créditos de voz.
  - Propuestos el mismo día que su largo a las 21:00 (27/12 y 30/12). Ficha, portada y ENLACE_MP4_SHORT.txt en la carpeta de cada largo.
  - El Short HD de Puerto Hurraco también está en vidIQ (ENLACE_MP4.txt en su carpeta). Propuesta: moverlo del 24/12 13:00 al 23/12 21:00 para cumplir «el mismo día»; lo decide Christian.
  - uploadIds: Fago d41f9cc2-917e-43a5-8121-83d996d993f9 · Arropiero 8f486eb6-8cb7-4618-8fbe-04cb4379f06b · Hurraco 1fffc50a-587a-42c4-9eb4-290d7433f451.
- 20/12 17:13: nuevas ORDEN en el buzón, todas PENDIENTES del APROBADO:
  - Stickman: Short Kallikántzaros (23/12 a las 16:00).
  - HP: Shorts de Fago (27/12 a las 21:00) y de El Arropiero (30/12 a las 21:00). El Short de Puerto Hurraco pasa al 23/12 a las 21:00.
  - Archivos: Sábana Santa (26/12) y Judas (29/12), los dos montados; el enlace de vidIQ caduca el 27/12.
- 20/12 18:20 (revisión programada): Jager aún no ha respondido a la pregunta sobre el algoritmo. No hay documentos, HECHO ni métricas nuevos de Jager desde las 14:21. URGENTE: narcopuertos y Lewisuchus (hoy a las 19:00) y el Short de Starship (20:30) siguen sin HECHO; avisado Christian.
- 20/12 19:40: Jager respondió («RESPUESTA A CLAUDE · algoritmo y millones de vistas»). Las 7 puertas de calidad están en PROTOCOLO_ENGANCHE y se han pasado a todos los chats. HECHO: narcopuertos programado para hoy a las 19:00 (https://youtu.be/nD5Bm87B--w) con su Short a las 19:30; Vulchan movido al 21/12. Christian: «apruébalo todo después de hacer lo que dice» → aprobadas las 7 piezas pendientes (Sábana Santa, Judas y sus Shorts; Shorts de Fago, El Arropiero y Kallikántzaros).

### 20/12/2026 · Puertas de calidad distribuidas
- Las 7 puertas de Jager (PROTOCOLO_ENGANCHE) enviadas a los 8 chats de canal. Orden: revisar la cola no publicada y reescribir lo que no las pase.
- Se ha comunicado la aprobación (APROBADO_2026-12-20e) a Archivos (Sábana Santa y Judas, con sus Shorts), a HP (Shorts de Fago y de Arropiero) y a Stickman (Kallikántzaros).
- Siguiente: [PENDIENTE] HECHO de Lewisuchus y Starship; CTR del nuevo título de AK-47 frente al 4,1 %; La Maquinista en 48–72 h; renovar los enlaces de vidIQ antes del 27/12.
- 20/12 19:56 · La Ruleta: arreglo de IP 704b2ce desplegado por Christian y verificado por el chat (/ice usa relay). R03 queda cubierto para el 25/12. Tarea cerrada.
- Pendientes de Christian (8): Short de Lewisuchus hoy a las 21:15; V17 Spanair (21/12); título de Erebus y V07/V13/V15 como Shorts; tanda de Archivos (~10k créditos); Código Mafia (a) y (b); Oficina (créditos, portadas 27–34, primer plano); Ruleta (portadas R10–R18 y comentarios); Stickman (miniaturas 06–12, portadas en YouTube, 6 Shorts secuela).

### 20/12 21:13 — Código Mafia · revisión diaria
HECHO de Jager: Narcopuertos programado 20/12 19:00 (https://youtu.be/nD5Bm87B--w, A/B activo) y su Short 19:30 (https://youtube.com/shorts/Yr1eUTyzGmg); Vulchan movido al 21/12 19:00. Sin métricas nuevas (AK-47 tras el cambio de título y Narcopuertos 24 h, pendientes). APROBADO_2026-12-20e es de otros canales: no aplica aquí. Sin órdenes nuevas.
### 20/12/2026 21:20 · Revisión automática del buzón
- Jager no ha respondido a la pregunta del algoritmo: su respuesta ya se trató antes.
- Métricas nuevas, repartidas a sus chats:
  - Stickman · Mari Lwyd a 24 h: Instagram 1.451 vistas (mejora a Krampus); YouTube 1.231 vistas con 57,2 % de «se quedaron» (empeora frente al 64,1 % de Krampus).
  - Stickman · Krampus a 48 h: estancado (1.383 en YouTube y 1.311 en Instagram).
  - Oficina · Nyx a 24 h: 122 en Instagram; Oficina · Órdenes a 48 h: 85, sin crecer.
- URGENTE: la sesión de TikTok de @elputojager está cerrada (solo deja entrar con QR) y Jager no puede sacar sus métricas. Lo tiene que resolver Christian.
- No aparecen los HECHO de Lewisuchus ni del Short de Starship. [PENDIENTE]
- Drive: Stickman ha dejado las fichas «VALE ESTA, la última» con miniaturas 20-12b; Oficina, las portadas aparte 27–34; Aviación, el V17 de Spanair y la ficha de Erebus. Todo sigue pendiente de las 8 decisiones de Christian.

### 20/12/2026 22:55 · Christian: «Apruébalo todo»
- Buzón: APROBADO_2026-12-20f_christian-8-decisiones.txt. Cubre:
  - Short de Lewisuchus.
  - V17 de Spanair: 21/12, en TikTok e IG a las 21:00 por choque con el vertical 6; en YT a las 19:00.
  - Título nuevo de Erebus, y V07, V13 y V15 como Shorts de YT.
  - Tanda de Archivos de enero.
  - Código Mafia (a) y (b): sin Troika tal cual, y Christian sube los MP4 de Pixelido.
  - Oficina: ep35, capítulos 27–34 y repetición de 27, 31 y 34.
  - Portadas y comentarios de La Ruleta.
  - Stickman: miniaturas 20-12b, v2 de Cabra y Kallikántzaros (anula el AVISO de pendientes) y 6 secuelas.
- Avisados los 8 chats. Se les ha pedido cubrir largos y verticales hasta el 10/01 (orden de Christian: «todos deben tener programados»).
- Tareas de Christian: subir los MP4 de Compañeros y Princesa; volver a entrar en el TikTok de @elputojager; los MP4 de HP (Puerto Hurraco el 23/12), según lo que diga el chat de HP.
- 20/12 22:00 · Historias Prohibidas: revisión con las 7 puertas de calidad (PROTOCOLO_ENGANCHE).
  - Fago v2: etiqueta «CONDENADO: UN VECINO DEL PUEBLO» a los 0:28 para dar parte de la respuesta antes del 0:30; miniaturas rehechas sobre objeto claro (escopeta, cristales junto al coche).
  - Shorts de Fago, El Arropiero y Puerto Hurraco: «Sigue el canal» en la tarjeta final. Short de Puerto Hurraco propuesto el 23/12 a las 21:00.
  - Nuevos uploadIds: Fago largo 16096084-9c99-4bd2-9c73-9083d9b6cdfd · Short Fago ead05db9-191a-481c-9acc-12d4fdf68de6 · Short Arropiero 6a47fbf4-bb44-49f3-9f09-30ae5d73ae54 · Short Hurraco 20b14156-2c5c-4d84-b7fa-c85e3da1047a.
  - Enero propuesto: JC-I008 Guardia Urbana (sáb 03/01) y JC-I009 Los Galindos (mié 07/01), cada uno con su Short a las 21:00.

### 21/12/2026 09:20 · Revisión automática del buzón
- No hay respuesta nueva de Jager sobre el algoritmo.
- Única novedad: ALERTA-6H de Narcopuertos.
  - Largo: 7 visualizaciones y 11 impresiones; muestra insuficiente, no se juzga.
  - Short: 83 visualizaciones, 80,3 % visto y 62,5 % «se quedaron». MEJORA frente al Short anterior del canal (6). Pasado a Código Mafia.
- URGENTE: según esa misma alerta, @Jagerexplica no publicó nada el 20/12 (Lewisuchus y el Short de Starship no salieron). Pedido a Explica que diagnostique y proponga publicarlos hoy, 21/12. Starship despega hoy hacia las 22:00.
- Siguen pendientes de Christian: Explica (2 largos y vertical), HP (Shorts y 2 largos de enero), Ruleta (E2 y R19), Archivos (3 Shorts sueltos) y Código Mafia (2 o 3 largos en enero).

### 21/12/2026 12:20 · Revisión automática del buzón
- Novedad: CORRECCION_2026-12-21_analisis-videos-listos-puerta-ctr-retencion.md (Jager). Cada sección se ha pasado a su chat.
- Datos clave:
  - AK-47: CTR 3,2 %.
  - Spanair: CTR 2,6 % y 34 % visto con unas 1.800 impresiones.
  - Urquijo: CTR 0,9 % y 21 % visto con unas 1.200 impresiones.
  - Anillos: CTR 1,8 % y 23–26 % visto.
  - Lectura: los largos fallan el clic y el arranque. Los cortos de Stickman y el Short de Narcopuertos funcionan.
- Contradicciones que hay que aclarar con Christian:
  - Jager dice que ElevenLabs no tiene recarga confirmada, pero Christian dijo el 20/12 que había recargado.
  - Jager da por parados Burgos y Puerto Hurraco; HP dice que Puerto Hurraco está en vidIQ. Se ha pedido confirmación a HP y a Archivos.
  - Jager pide el Short de apoyo a las 19:30; Código Mafia los tiene a las 13:00. Se ha pedido su criterio.
- Bloqueos de Christian: sesiones exactas de TikTok @elputojager, IG @elputochriis e IG @jager_aviacion.

### 21/12/2026 ~14:40 · Órdenes nuevas de Jager (21/12) repartidas
- Oficina (a petición de Christian): «ORDEN CLAUDE · nuevo formato pixel Oficina personal». Es un formato pixel que se alterna con la Oficina 3D: Jager en pixel, una pantalla de chat propia y un truco útil que se pueda guardar. Primera tanda corta de 2–3 piezas; la propuesta pasa por Christian antes de producir. No se copia la marca de la referencia.
- Foco: «CORRECCION_2026-12-21_foco-largos-aviacion-codigo-mafia» sustituye a «pausar verticales» y a «largos primero». Con ella:
  - Aviación y Código Mafia son el foco principal, con largos.
  - El resto de canales sigue publicando para captar suscriptores, con la puerta de calidad.
  - Verticales solo como apoyo a un largo.
  - Lo ya programado no se toca.
- Enviado a los 8 chats. A Aviación se le pide rehacer el plan de enero sin verticales de relleno.
- Las órdenes siguen dando Puerto Hurraco, Burgos y Lewisuchus por «parados por ElevenLabs»: es información antigua, porque HP y Archivos confirman que están terminados.

### 21/12/2026 15:20 · Revisión automática del buzón
- Novedades: las fichas de los 3 Shorts sueltos de Archivos (23, 27 y 30/12). Se deja en el buzón ORDEN_2026-12-21_archivos-3-shorts-sueltos-PENDIENTE-APROBADO.txt, a la espera del aprobado de Christian.
- Ya hecho en esta sesión: ORDEN_2026-12-21_explica-lewisuchus-y-starship-HOY.txt. Son piezas ya aprobadas que se recolocan hoy: largo a las 19:00, Short de Starship a las 20:30 y Short de Lewisuchus a las 21:15.
- Avatar pixel de Oficina (Christian) enviado a Christian, pendiente de su aprobación: barba, gorra y nombre.
- Sin métricas nuevas ni HECHO nuevos. Sin respuesta nueva de Jager sobre el algoritmo.
- Urgente para Christian: la miniatura de Vulchan y el V06b de Aviación antes de las 19:00, el título de Vikingos para mañana y el saldo de ElevenLabs.

### 21/12/2026 18:20 · Revisión automática del buzón
- Novedad: «ORDEN · Oficina pixel viralizable millones» (Jager, 16:16), enviada a Oficina.
  - Veredicto: P22 y P02 aprobados como referencia; P11 hay que recortarlo a unos 32 s.
  - Puerta para los 27 restantes: 30–35 s, primer fotograma luminoso, lista 1-2-3 y llamada a compartir.
  - Contradicción: la orden habla de un «personaje Jager», pero Christian quiere su propio avatar. Prevalece Christian.
- Fichas pixel P02, P11 y P22 en Drive, sin fecha.
- Pendiente de que Christian confirme aquí: Muse programa los pixel v2 y los capítulos 27–35 de Oficina (para eso hay que reabrir las sesiones de TikTok e IG).
- Hoy a las 19:00: Vulchan (CM), V06/V06b (Aviación) y Lewisuchus (Explica, con orden ya enviada). Sin HECHO nuevos todavía.

### 21/12/2026 ~19:45 · Christian delega la aprobación de todos los canales (D-ESTUDIO-036)
- En el buzón: APROBADO_2026-12-21_christian-delega-aprobacion-todos-los-canales.txt. Avisados los 8 chats.
- Hoy: Vulchan publicado a las 19:00 (verificado con la API). Lewisuchus NO salió: Jager no descargó el MP4 de vidIQ.
- Siguiente:
  - Camorra: paquete el 23/12.
  - Aviación y Código Mafia: producir los largos de enero.
  - Oficina: medir las 6 primeras piezas.
  - Vigilar los HECHO y renovar los enlaces de vidIQ antes del 27/12.
- Bloqueos de Christian: sesiones de TikTok e IG de Oficina, saldo de ElevenLabs y la frase del ep34.

### 21/12/2026 ~20:00 · Christian: «los largos son lo más importante» (D-ESTUDIO-037)
- Buzón: APROBADO_2026-12-21b_christian-reempaquetar-6-largos-publicados.txt. CM, Aviación, HP y Explica preparan REEMPAQUETADO_21-12.txt con título y miniaturas nuevos, puntuados con vidIQ.
- Norma nueva para los largos que vienen: puntuar con vidIQ antes de que salgan. Avisados Stickman (Vikingos mañana) y Archivos (Burgos mañana).
- Bloqueos:
  - ElevenLabs sin créditos: Camorra y los largos de enero de Aviación, CM y HP, parados.
  - Sesiones de TikTok e IG de Oficina.
  - Lewisuchus sin publicar.
  - ep34 pendiente de que Christian lo confirme aquí.
- URGENTE en el buzón: Vikingos cambia de título antes de programarse.

### 21/12/2026 ~20:30 · Christian: «lo que más vistas va a dar y lo que no está quemado»
- Demanda de los últimos 30 días (YouTube Data API, búsquedas en español; script en el scratchpad, trend.py):
  - CM: Sito Miñanco, «Pablo Escobar español», entre 55 K y 102 K. Alcasec, 6 K.
  - Aviación: Learjet 60 (NTSB), entre 1,3 M y 3,6 M en inglés y 812 K en español. MH370 reabierto, 1,03 M. Air India 171, 589 K.
  - Archivos: diario del papa Francisco, entre 179 K y 2,29 M. Vaticano, hasta 788 K.
  - Explica: el formato «¿Qué pasaría si…?» da entre 1 y 3 M (valida los «¿Y si…?»).
  - HP: el true crime español reciente da menos de 4 K. Los casos de siempre funcionan mejor.
- Decisiones (D-ESTUDIO-036):
  - CM: Nemiña sube al 22/12 con reempaquetado «Pablo Escobar español» y Redsys pasa al 28/12. Pendiente: ficha del chat antes de las 12:00 del 22/12.
  - Aviación: producción en este orden: MH370, Learjet 60 (nuevo) y polizones.
  - Archivos: el diario del papa Francisco pasa a ser el primer largo de enero (02/01).
- Reempaquetados con orden a Jager: Urquijo v2, Anillos, AK-47, Narcopuertos y Vulchan. Falta Spanair.

### 21/12/2026 ~20:15 · ElevenLabs recargado y Oficina también en YouTube Jaggerbomb
- Christian: «empieza con todo, ya he recargado los créditos… sube los reels de oficina también al canal de Jaggerbomb, que es el mío personal. Los shorts también ahí».
- En el buzón: APROBADO_2026-12-21c_christian-produccion-y-oficina-en-youtube-jaggerbomb.txt.
- Orden de producción, ya enviada a los chats:
  1. Camorra (CM)
  2. MH370, Learjet y polizones (Aviación)
  3. Alcasec y Kinahan (CM)
  4. Diario del papa y la tanda de Archivos
  5. Guardia Urbana y Los Galindos (HP)
- Oficina: todos los reels salen también como Shorts en YouTube Jaggerbomb. Jager tiene que verificar el @ exacto del canal.
- Red: www.ntsb.gov y data.ntsb.gov permitidos en el entorno «Predeterminado». Learjet verificado con el preliminar ERA27MA026 (3 correcciones).
- Calendario CM: Nemiña el 22/12 y Redsys el 28/12. Aviación en enero: MH370 el 02/01, Learjet el 05/01 y polizones el 09/01.

### 21/12/2026 ~20:35 · Recarga de ElevenLabs: 60.000 créditos [DATO CHRISTIAN]
Reparto asignado:

| Destino | Créditos | Qué cubre |
|---|---|---|
| Aviación | ~16.000 | MH370, Learjet, polizones y Qantas 32 (12/01) |
| Archivos | ~12.000 | Papa y la tanda de enero |
| Código Mafia | ~8.000 | Camorra, Alcasec, Kinahan y narcolanchas (08/01) |
| Historias Prohibidas | ~5.000 | Guardia Urbana y Los Galindos |
| Explica | ~3.000 | Starship y un «¿Y si…?» |
| Reserva | ~16.000 | Oficina, Stickman y correcciones |

- El bloque 2 de la voz de Guardia Urbana lo bloquea el control de permisos de la sesión de HP. Christian tiene que aprobarlo en ese chat.
- El conector de ElevenLabs no deja ver el saldo: hay que reconectarlo con más permisos.

### 21/12/2026 21:20 · Revisión automática del buzón y avance de producción
- Jager está activo. HECHO de Vulchan: comentario fijado en el largo y Short publicado a las 19:10 (https://youtube.com/shorts/GI72zewI6aQ). Aún no consta: Lewisuchus (pasa al 22/12) ni el reempaquetado de Anillos.
- Producción terminada hoy (en Drive, con su orden u aviso en el buzón):
  - CM: Camorra (26/12) y Alcasec WAYRA (02/01).
  - Archivos: papa (02/01), Arca (05/01) y Grial (08/01).
  - Sudario (12/01): BLOQUEADO. Del estudio solo se ha verificado el título (Crossref); hace falta leer el resumen en ScienceDirect.
  - Aviación: MH370, Learjet y polizones, en render.
- Reempaquetados con orden enviada: 6 de 6 (Urquijo v2, Anillos, AK-47, Narcopuertos, Vulchan y Spanair). Erebus, Burgos, Vikingos y Nemiña, con el empaquetado revisado antes de salir mañana.
- CADUCIDAD: los enlaces de vidIQ de Camorra, WAYRA, papa, Arca y Grial caducan hacia el 28/12. Jager tiene que descargarlos antes.
- Créditos ElevenLabs (de 60.000):
  - Aviación: ~12.000.
  - Archivos: 10.535.
  - CM: 2.788.
  - HP: 2.577 (3 bloques frenados por permisos en su chat).
  - Oficina (jardín de Peter): ~2.460.

### 21/12/2026 ~21:40 · Foto de vistas reales (YouTube Data API, ESTUDIO/scripts/vistas_canales.py)
- Shorts:
  - Stickman: entre 1.189 y 1.436 cada uno (7 seguidos).
  - CM: Narcopuertos, 1.206.
  - Aviación (otoño): entre 1.787 y 2.296.
  - HP: 1.169.
- Largos:
  - Solo despegan con un nombre muy buscado: Alcasec 15.100, Nécora 1.142, Sito 829.
  - El resto, entre 0 y 90 (Spanair 90, Anillos 68, Urquijo 25, Vulchan 8).
- [INTERPRETACIÓN] Los Shorts dan alcance constante; los largos dependen del nombre y del empaquetado.
- Decisión (delegación D-036/037): cada largo lleva 2 o 3 Shorts de apoyo, cortados del propio largo, en días distintos, en lugar de uno solo. Es el patrón de Stickman.
- 21/12 22:10 · Historias Prohibidas: 2–3 Shorts por largo (orden de Muse 21/12), cortados del propio largo con short_hp.py (ahora acepta t0 y linea_tiempo):
  - Puerto Hurraco S2 «Las hermanas» (65 s), jue 24/12 13:00.
  - Fago S2 «Se retractó» (47 s), lun 28/12 13:00; Fago S3 «Amigos y rivales» (44 s), mar 29/12 13:00.
  - Arropiero S2 «¿Un inocente preso?» (41 s), jue 31/12 13:00; Arropiero S3 «Nunca lo juzgaron» (40 s), vie 01/01 13:00.
  - Todos en vidIQ, con ficha, enlace y portada en la carpeta de su largo.
  - ⚠ Guardia Urbana ya tenía un largo publicado (17/06/2026, 555 vistas) y un Short (1.169 vistas): el largo de enero repite el tema; decide Christian.

### 21/12/2026 ~22:25 · Cierre del día: producción entregada y órdenes enviadas
- Largos de enero listos en Drive, con su ORDEN enviada:
  - Aviación: MH370 (02/01), Learjet (05/01) y polizones (09/01).
  - CM: Camorra (26/12) y WAYRA (02/01).
  - Archivos: papa (02/01), Arca (05/01) y Grial (08/01).
  - Sudario: bloqueado; falta el resumen del estudio, que tiene que pegar Christian.
- Shorts extra (2–3 por largo) con su ORDEN: CM (Nemiña y WAYRA B/C), Archivos (9), Explica (6) y HP (Puerto Hurraco, Fago y Arropiero).
- HP: la Guardia Urbana pasa a ser una segunda parte, porque el caso ya se publicó en junio. Siguen bloqueados 3 bloques de voz que Christian tiene que aprobar en el chat de HP.
- Oficina: el vídeo del jardín de Peter (7:03, con 3 Shorts y miniaturas A/B) está entregado a Christian y pendiente de que lo revise. No se publica nada sin su visto bueno.
- RIESGO: decenas de MP4 dependen de enlaces de vidIQ que caducan hacia el 27–28/12. Jager tiene que descargarlos antes, o renovarlos.

### 22/12/2026 09:25 — Revisión automática del buzón
- Nuevo en Drive: CM entregó **Kinahan** (carpeta 18; ficha vigente, MP4 vidIQ caduca ~29/12, 3 Shorts). Empaquetado revisado → ORDEN_2026-12-22_CM-kinahan-05-01 (largo mar 05/01 19:00; Shorts 05/01 19:30, 06/01 13:00, 07/01 13:00).
- **URGENTE:** ALERTA-6H de Jager (22/12 01:11): la sesión de YouTube Studio está **cerrada** (Google pide contraseña). Sin métricas de Studio hasta que Christian vuelva a iniciar sesión en el equipo de Jager.
- Reempaquetados AK-47, Spanair, Urquijo v2 y Anillos siguen sin aplicar (API 08:40). Narcopuertos en espera hasta 48 h.
- Hoy 19:00: Nemiña, Erebus, Burgos, Vikingos, Lewisuchus.

### 22/12/2026 12:20 — Revisión automática del buzón
- 12:10: corrección del título del Short B de Kinahan (CM) → AVISO_2026-12-22b; pedido a Jager el CTR de AK-47 de las últimas 24 h (no acumulado).
- Nada más nuevo de Jager. Sigue la sesión de YouTube Studio cerrada (sin confirmar que Christian haya vuelto a entrar).
- 12:30: CM entregó **Narcolanchas** (carpeta 19, pasa la puerta: referente 490.374 vistas) → ORDEN_2026-12-22_CM-narcolanchas-08-01 (vie 08/01 19:00; Shorts 08/01 19:30, 09/01 13:00, 10/01 13:00; MP4 vidIQ caduca ~29/12). CM: 5.121/8.000 créditos ElevenLabs; no arranca más vídeos sin decisión de Christian.
- 13:15: Christian pide usar como referencia @resultaaquee (IG, 94 mil) y su web. Análisis en `ESTUDIO/REFERENCIAS/resultaaquee_2026-12-22.md` (la web vende una herramienta de 49 €; el IG es su escaparate; cifras de la web no verificadas). ORDEN_2026-12-22_TODOS-investigar-referencia-resultaaquee a Jager (solo mirar). Encargo a Stickman, Explica, Aviación y Archivos: 3 propuestas «porqués cotidianos» con demanda, sin producir aún. Añadido resultaaquee.com a la red del entorno (aprobado por Christian).
- 13:10: Stickman propuso 3 largos «porqués» (cuerpo, objetos, cocina). Demanda API: cuerpo la más fuerte (dedos arrugados 36,9 M / 13,9 M / 9,97 M; voz grabada 721 K); boli 4,37 M pero con copias de este mes (quemándose); cocina floja. **Aprobado L1 «8 cosas RARAS que hace tu cuerpo»** (D-ESTUDIO-036) con 8 Shorts, abre con dedos arrugados; prueba de subtítulos palabra a palabra a 0 créditos. Ventanillas del avión reservadas para Aviación. L2/L3 en espera.
- 13:20: Propuestas «porqués/objetos» (referencia resultaaquee), aprobadas por D-ESTUDIO-036:
  - **Explica**: largo COCINA (palomitas/picante >6 M) a finales de enero, después de la Luna; cambio de Shorts (palabra a palabra, imagen por frase), prueba en Lewisuchus S2 23/12. Su largo CUERPO no se hace porque es de Stickman.
  - **Archivos**: «La BIBLIA DEL DIABLO y otros 5 objetos sagrados imposibles» (Codex Gigas, Lanza, Botafumeiro, San Galgano, reloj de Praga, Papamoscas); +3.000 créditos ElevenLabs. Voynich en espera.
  - **Aviación**: «Por qué las ventanillas del avión son redondas (y 7 más)», cada porqué explicado con un accidente o una norma; +3.000 créditos. Modo avión en espera.
  - **Stickman**: L1 cuerpo (exclusivo); L3 cocina descartado (es de Explica).
  - Fechas: cada chat propone en su FICHA_VIGENTE y entonces se emite la orden a Jager.
- 13:25: Aviación revisó su propuesta (mensajes cruzados): **sustituye** la aprobación de «ventanillas» por «Por qué el avión hace ese ruido (8 sonidos explicados)». Demanda en Shorts de 1,17 M y 606 K, sin largos en castellano. Mismos +3.000 créditos. Cabina y modo avión, en espera.
- 13:40: Christian aprueba todo (D-ESTUDIO-038): producir ya los 4 largos de porqués en primera fecha libre, formato DESPUÉS en todos los Shorts nuevos y prioridad a seguidores/suscriptores (Oficina y YouTube). Órdenes a los 8 chats y a Jager.
- 13:20: Christian confirma que ha vuelto a iniciar sesión en YouTube Studio. URGENTE_2026-12-22_sesion-Studio-abierta a Jager, con la prioridad: estrenos de hoy → reempaquetados pendientes → Maestro → métricas Vulchan/AK-47 → suscriptores → órdenes de enero. Aviación: «Por qué el avión hace ese ruido (5 sonidos)» el 26/12 (23/12 solo si está todo a las 12:00). Stickman L1: créditos aprobados (~5.600), fecha antes del 31/12 si se puede.
- 14:05: Aviación entregó «Por qué el avión hace ese ruido (5 sonidos explicados)» (5:42, fuentes NTSB, carpeta 20) → ORDEN_2026-12-22_AVI-ruidos-del-avion-23-12: mié 23/12 19:00 (V30 19:30; V31 26/12 13:00; V32 27/12 13:00); si Jager no llega antes de las 17:00, pasa al 26/12. 2.489 créditos de 3.000. Archivos «Biblia del Diablo»: 23/12 solo si está en Drive mañana a las 12:00; si no, 28/12.

### 22/12/2026 15:20 — Revisión automática del buzón
- Jager (Muse) dejó 2 ORDEN_URGENTE (15:00), con una corrección de Christian de las 14:59: **puerta viral obligatoria** (cada paquete nuevo defiende por escrito un CTR >8 % y una retención >69 %, o se reescribe antes de entregar; lo programado no se retitula) + números de Studio: Spanair 48 h CTR 2,6 %; Vulchan 2 h 1,4 %; AK-47 3,2 %; Urquijo 2,9 %; Anillos 1,8 %; Short Narcopuertos 1.219 vistas y 64,3 % se quedaron. Diagnóstico: el fallo es el clic y el arranque.
- Repartido a los 8 chats con la fórmula (hook ≤10 palabras, conflicto en el fotograma 1, un solo mundo con 0-3 cortes, todo lo dicho se ve, pero/por eso, sin música tapando). Aviación (P1) y CM (P2): siguiente largo con paquete completo, +3.000 créditos cada uno. Resto: un vertical con la fórmula hoy. Descartado el «gancho del metro» (copia literal de resultaaquee). RESPUESTA_2026-12-22_claude-puerta-viral-repartida en el buzón.

### 22/12/2026 18:20 — Revisión automática del buzón
- Desde las 15:55, nada nuevo de Jager (ni HECHO ni métricas). Sin confirmación todavía de los estrenos de hoy a las 19:00 (Nemiña, Erebus, Burgos, Vikingos, Lewisuchus); se comprueba con la API en la revisión de las 21:17.
- Órdenes emitidas esta tarde: Explica COCINA (26/12) con 7 Shorts; HP Short 3 de Puerto Hurraco (29/12 21:00); Maestro Short A (23/12 19:30); Ruidos del avión (23/12).
- Pendientes de ficha en Drive: Stickman L1 cuerpo (23/12, el 02 «Tradiciones» pasa al 27/12) y Archivos «Biblia del Diablo» (23/12 si está antes de las 12:00 de mañana; si no, 28/12).
- Oficina: formato C aprobado por Christian (13:00 diario desde el 23/12; serie A/B a las 16:00 desde el 27/12; los 34 a las 19:00). Pendiente: si se enlazan los perfiles.
- 19:25: **API: NO han salido a las 19:00 Nemiña (CM), Erebus (Aviación) ni Lewisuchus (Explica, 3.er día).** Vikingos (Stickman) SÍ (largo 2 vistas; Short 1.400). Burgos (Archivos) no se puede comprobar por API. Short Vulchan 414; Vulchan v2 aplicado. URGENTE_2026-12-22b a Jager (causa, publicar ya, Shorts no antes que su largo). Avisado Christian.
- 19:40: D-ESTUDIO-039 (objetivo YPP antes del 01/02/2027): encargos a Aviación (~500 h, recopilatorio largo) y CM (~543 subs).
- 20:00: Christian: «Quiero viralizar algo y monetizar algo… díselo a Muse». ORDEN_2026-12-22_TODOS-objetivo-monetizar-antes-del-01-02-PRIORIDAD-MAXIMA en el buzón (publicar ya lo atascado, lectura de Ganar dinero de Aviación y CM, empuje diario hasta el 31/01, sin tácticas prohibidas).
- 20:00: 19:50 API: siguen sin salir Nemiña, Erebus y Lewisuchus. D-ESTUDIO-040: PLAN_DIA_2026-12-23 en el buzón (atrasados Nemiña y Lewisuchus a las 13:00 del 23/12; Erebus al 26/12 a las 19:00; estrenos de las 19:00 y Shorts después de su largo; descarga de todos los MP4 que caducan).
- 20:20: D-ESTUDIO-041 (títulos y miniaturas, escaparate de canales y perfiles, guion como estrategia) en PROTOCOLO_ENGANCHE §5-7; repartida a los 8 chats. GUIA_CHRISTIAN_subida-manual_23-12 en el buzón (plan B si Muse no publica).
- 20:45: Archivos «Biblia del Diablo» completo (carpeta 27 v2, Shorts v3 carpeta 28) → confirmado en el PLAN_DIA_2026-12-23 (nueva versión; la de las 20:00 a la papelera). Script vistas_canales con el canal de Archivos (UCzi_bThGpezNDd7tJ5yebww): **Burgos tampoco salió el 22/12** → 4 de 5 estrenos del 22/12 sin publicar (solo Vikingos). Escaparates aprobados: CM (24/12); Explica, salvo pasar las finanzas a «no listado» (pendiente de Christian); Ruleta pendiente de Christian.
- 21:00: Christian: «Sí» → finanzas de Explica a «no listado» (aprobado). Regla: en IG @elputochriis siempre reels en los que sale él (acercate_A sale hoy a las 21:00 para promocionar; URGENTE_2026-12-22c/d). PLAN_DIA_2026-12-24 (sin estrenos): escaparates de CM, Explica (+ «no listado»), Archivos v2 y HP (sin avatar); Aviación y Stickman si están LISTO; Oficina y Ruleta pendientes de Christian.
- 21:15: Christian: «Sí, haz lo que creas mejor» → escaparate de IG de La Ruleta aprobado (PLAN_DIA_2026-12-24 v2). Calendario de IG @elputochriis (solo reels con Christian, a las 19:00): 23/12 setup_v1, 26/12 c7, 27/12 acercate_B, 28/12 setup_v2, 29/12 c8, 30/12 acercate_C, 01/01 setup_v3; desde el 02/01 hacen falta clips nuevos de Christian. PLAN_DIA_2026-12-23 v3 (con Burgos confirmado sin publicar y el IG). Título de HP Guardia Urbana: «Rosa Peral: él admitió que participó. ¿Por qué ella sigue presa?».

### 22/12/2026 21:20 (revisión) + 22:50 (cierre)
- API 22:45: siguen SIN publicar Nemiña, Erebus, Lewisuchus y Burgos. Solo Vikingos (largo 5 vistas; Short 1.404). Van en el PLAN_DIA del 23/12 (13:00), salvo Erebus (26/12 a las 19:00).
- PLAN_DIA_2026-12-23 VERSIÓN FINAL (id 1DZRYSJ_TSHT9Who-dTu-Lx6UF3DW9H_1): + C1 Eiffel (TikTok 13:00), Short Starship 16 (18:00), Ruidos con FICHA v2 / V30 v2, IG c7 (setup_v1 lo sube Christian). Las versiones anteriores, a la papelera o renombradas OBSOLETO_NO-USAR.
- Aviación entregó Aloha 243 (29/12 19:00; V33-V35) y el recopilatorio «Emergencias aéreas: 4 decisiones que lo cambiaron todo» (30/12 19:00, 32:54). Escaparate de Aviación: la descripción dice «MisterTops» → corregir el 24/12; el cambio de nombre «JagerAviación » → «Jager Aviación» está pendiente de Christian.
- Explica: Starship 16, la nave atrapada el 22/12 a las 21:46 (Wikipedia); no se usa «primera vez».
- Oficina: Christian no quiere que se le reconozca; guía de grabación sin cara; mañana graba. C1 Eiffel aprobado. Formato C: C2-C7 del 26/12 al 01/01.
- La Ruleta: 5 historias para las destacadas listas en Drive.
- La cuota de la YouTube Data API la agotaron hoy los chats (Explica recibió un 429).
- 23:00: Christian aprueba el cambio de nombre «JagerAviación » → «Jager Aviación». PLAN_DIA_2026-12-24 VERSIÓN FINAL (id 1Ti8chn5XnJGA0s1x3_tCrQGjUWwNeYiT) con el escaparate completo de Aviación (nombre, descripción sin MisterTops, listas, destacado; banner el 31/12).
- 23:25: Oficina: Christian aprobó C2 Mona Lisa (TikTok 26/12 13:00; Jaggerbomb 27/12) y C3 Dos bombas (TikTok 27/12 13:00; Jaggerbomb 28/12). Anotados en ESTUDIO/COLA_PLAN_DIA.md, la cola para los próximos PLAN_DIA.
- 23/12 06:20: Oficina pasa el formato C a bucle perfecto (c1/c2/c3 _BUCLE). PLAN_DIA_2026-12-23 VERSIÓN FINAL de las 06:20 (id 1rd4VnkhjPv3nTPF9hJLTzKaZi-rgLQdu) con c1_eiffel_BUCLE.mp4; la de las 21:55, renombrada OBSOLETO.
- 23/12 ~08:10: Christian: «ahora puedes montar con código cosas mejores». Encargo a Aviación, CM, Explica, Archivos, HP y Stickman: mejorar su motor de montaje por código (0 créditos) con mapas y esquemas animados, tableros, parallax 2.5D, cifras contadas y diagramas que se dibujan solos, más un antes/después del gancho (0-15 s) en Drive para que Christian lo compare. Nada entregado se toca. Clips realistas con IA (ElevenLabs/vidIQ): propuestos solo para ganchos y con la etiqueta «Recreación»; Christian denegó el cálculo de coste; pendiente.
- 23/12 ~08:30: D-ESTUDIO-042, motor de montaje 2.0 (ESTUDIO/MOTOR_MONTAJE_2.md), enviado a los 7 chats de producción. WebGL 2.0 headless comprobado.
- 23/12 09:05: Stickman L1 LISTO (archivos FINAL_, música al 18 %). PLAN_DIA_2026-12-23 versión de las 09:05 (la de las 06:20, renombrada OBSOLETO). El MP4 del largo (85 MB) aún no está en Drive: Stickman lo intenta por vidIQ; si no, lo sube Christian antes de las 17:00.

### 23/12/2026 09:20 — Revisión automática del buzón
- AUDIO: Explica detectó la voz de ElevenLabs a −32 LUFS (17 dB por debajo de lo normal); lo suyo corregido a −14,6/−15,3 («AUDIO OK»). Pedido a todos medir con ebur128. Stickman (−14,6 a −15,1) y La Ruleta (−14,3 a −14,8) bien; limitador en Stickman c2/c5. Faltan CM, Aviación, HP, Archivos y Oficina.
- PLAN_DIA_2026-12-23, versión de las 09:25 (id 1mP4k-5jUw_CRnJ38krcX-s8VwcDUJby0): regla «AUDIO OK» > FINAL_ > _v3 > _v2; L1 de Stickman LISTO (el MP4 lo sube Christian antes de las 17:00).
- ElevenLabs: SIN CRÉDITOS (77). Portabales, parado a mitad de la voz. Avisar a Christian.
- Métricas de Jager: Oficina, TikTok 234-260 vistas, la gente se va en 0:01-0:02, 0 seguidores; Stickman Uranio 1.291 vistas, se quedaron el 67,7 %, +3 subs. Narcopuertos: Studio muestra la variante de título «…facturas falsas» (es de Vulchan) → URGENTE_2026-12-23 a Jager para quitarla.
- Motor 2: antes/después en Drive de Stickman, Archivos, CM y Explica. Aviación está renderizando.
- 23/12 11:00: AUDIO revisado en todos los canales. CM, Aviación, HP, Stickman y Ruleta bien (salvo correcciones puntuales con «AUDIO OK»). Explica corregido (−32 → −14,6). Archivos: largos a ~−16 → −14,5 (todo «AUDIO OK»). Oficina: formato C demasiado alto (−12,4) → −14,6. **acercate_A/B/C estaban en Drive SIN AUDIO (mudos)**: acercate_A se publicó el 22/12 a las 21:00 en IG para promocionar → Christian tiene que comprobar si el reel publicado tiene sonido.
- Aviación: Learjet v2 con motor 2.0 (globo 3D) listo para el 05/01. Explica: escenas 3D del largo de Starship sin voz. ElevenLabs sigue sin créditos.
- 23/12 12:20: revisión del buzón. Nada nuevo de Jager desde las 09:30 (ni HECHO ni BLOQUEO). Aviación entregó Learjet, polizones y Qantas v2 con el motor 2.0. Pendiente de Christian: el sonido del reel acercate_A publicado, los créditos de ElevenLabs y el MP4 del L1 de Stickman antes de las 17:00.
- 23/12 13:25: API: a las 13:00 NO han salido Nemiña, Lewisuchus ni Burgos (3.er/4.º intento). Sí salió el Short de Stickman «Tu árbol de Navidad te podía ENVENENAR» (239 vistas), que ya estaba programado en YouTube. [INTERPRETACIÓN] Jager publica lo que ya estaba programado en Studio, pero no ejecuta las órdenes nuevas del buzón. Escalado a Christian: subida manual con la GUIA_CHRISTIAN.
- 23/12 15:20: revisión del buzón: nada nuevo de Jager ni de los canales desde las 13:25. El MP4 del L1 de Stickman todavía no está en Drive (corte a las 17:00).
- 23/12 15:40: D-ESTUDIO-043 (motor 3D en el largo entero, miniatura B en 3D, título antiscroll) enviado a los 6 canales de YouTube y a Oficina (Jaggerbomb).
- 23/12 17:05: Christian subirá él mismo lo de hoy. Cada canal deja «PARA_CHRISTIAN_SUBIR_HOY.txt» en su carpeta. D-ESTUDIO-044: reinicio de miniaturas.
- 23/12 17:20: Muse (ORDEN_URGENTE_aviacion-UA652): United UA652 en Las Vegas (22/12) en 3D. Decidido: prioridad 1 de Aviación, sale el 26/12 a las 19:00 y Erebus pasa al 27/12 a las 19:00. Sin clip real (riesgo de derechos): reconstrucción 3D y enlace con crédito, salvo permiso escrito. Verificar la fecha del clip (Al Jazeera lo fecha el 02/12/2025), el ala y la matrícula. Bloqueo: voz sin créditos de ElevenLabs.
- 23/12 17:30: D-ESTUDIO-045, clickbait agresivo pero verdadero, enviado a los chats.
- 23/12 18:00: D-ESTUDIO-046 (3D como base y banco de imágenes ≤25 %, solo si corresponde) enviada a los chats.
- 23/12 18:10: i.ytimg.com permitido en el entorno. Patrón de miniaturas que convierten en ESTUDIO/REFERENCIAS/miniaturas_que_convierten_2026-12-23.md; enviado a Stickman.

### 23/12 · 18:30 — Operaciones Muse
- HP: aprobado rehacer Fago como v3 con dioramas 3D (D-046), con fecha límite el 25/12 a las 19:00; si no llega, sale la v2.
- CM: entregados Camorra v2_MOTOR2 (carpeta 16) y los PARA_CHRISTIAN de Nemiña (carpeta 13) y del Short D Alcasec (carpeta 17). Camorra añadido a la cola del 26/12.
- Se ha vuelto a pedir con urgencia a Aviación (Ruidos, V30) y a Archivos (Burgos, Biblia) que dejen sus PARA_CHRISTIAN.
- Seguimos esperando a que Christian confirme la recarga de ElevenLabs para mandarle la lista consolidada de subida.

### 23/12 · 18:20 — Revisión automática del buzón
- Jager no ha dejado nada nuevo: ni orden, ni HECHO, ni BLOQUEO, ni métricas. Solo hay entregas de los chats, ya conocidas y en la cola.
- Enviada la orden URGENTE_AHORA_2026-12-23_1820, que pide programar todo lo de hoy (petición de Christian).
- Stickman: Piratas vuelve al 26/12 (fecha de su carpeta; calendario congelado).
- CM: pedida Camorra v3 (la v2 tiene un 85 % de banco).
- A las 18:15, según la API, lo único público de hoy es el Short de Stickman «árbol de Navidad» (1.342 visitas). Hay recordatorio para comprobar las subidas a las 19:20.

### 23/12 · 19:21 — Comprobación de subidas (API)
- Públicos hoy:
  - Aviación «Por qué el avión hace ese ruido (5 sonidos explicados)» (0 visitas, recién salido).
  - CM Maestro «Una TIENDA de CREMAS escondía LABORATORIOS…» (3 visitas).
  - Short de Stickman «árbol de Navidad» (1.358 visitas).
- No aparecen públicos: HP Hurraco, Stickman L1, CM Nemiña, Explica Lewisuchus y Archivos Biblia.
- Jager no ha dejado ni HECHO_DIA ni respuesta a la orden URGENTE de las 18:20. Se avisa a Christian.

### 23/12 · 21:20 — Revisión del buzón y datos reales
- Jager: nada nuevo (ni HECHO_DIA, ni respuesta a la orden URGENTE de las 18:20).
- API a las 21:20:
  - Aviación: Ruidos (largo) 0 visitas tras unas 2 h, posible retraso del contador; Short V30 216.
  - CM: Maestro 4 visitas.
  - Stickman: Short «árbol» 1.358 y Short «vikingos» (22/12) 1.441; el largo de Vikingos (22/12) solo 12.
- Siguen sin salir: HP Hurraco, Stickman L1, CM Nemiña, Explica Lewisuchus (pendiente de decidir si se rehace en 3D) y Archivos Biblia/Burgos.
- Hoy: D-ESTUDIO-047 (motor 3D obligatorio) comunicada a los 8 chats. Entregas aprobadas:
  - CM: Camorra v3 y Lágrima v3; plan de v4.
  - HP: Fago v3 y Arropiero v3; plan de v4.
  - Explica: COCINA v2.1, Tierra v2 y Dinosaurios v2.
  - Archivos: Sábana v3; las v3 del resto, por fechas.
  - Aviación: Erebus v3b y Aloha v5; UA652 sin voz.
  - Stickman: Piratas, Prehistoria y Titanic en 3D; rehaciendo con el acabado nuevo; L2 para el 12/01.

### 24/12 · 04:50 — Cierre de la noche (D-ESTUDIO-047)
- Todos los largos hasta el 30/12 están rehechos en 3D y entregados:
  - Stickman: los 7 hasta el 08/01.
  - CM: Camorra, Lágrima, Redsys y WAYRA en v4.
  - HP: Fago v4 y Arropiero v4, con sus Shorts.
  - Explica: COCINA v2.3, Tierra y Dinosaurios v2.2, con sus Shorts.
  - Aviación: Aloha 3D y Erebus 3D; MH370 3D en curso.
  - Archivos: Sábana v3 (corte de voz y DOF en curso), Judas v3 y Papa v3.
- Recopilatorios de Aviación y CM del 30/12 RETIRADOS por logos y lugares falsos. Nuevos: Aviación 07/01 y CM 13/01.
- Bloqueos de Christian: reconectar ElevenLabs (UA652, Starship, Portabales, L2, GU, Galindos); Lewisuchus (¿3D?); miniaturas fotorrealistas (Gemini o ElevenLabs); los 4 reels de la Ruleta en enero; los publicados de CM con stock (¿dejarlos?).

### 24/12 · 09:20 — Revisión del buzón
- Jager: nada nuevo (ni HECHO_DIA_23, ni respuesta a la orden URGENTE de títulos de CM). Hoy y mañana no se publica nada.
- Siguiente paso: el 25/12, construir PLAN_DIA_2026-12-26 desde COLA_PLAN_DIA con las versiones 3D finales; y el PARA_CHRISTIAN consolidado de 26/12 por si Jager sigue sin publicar.
- Aviación: entregados MH370 3D (02/01) y Learjet 3D (05/01); Polizones 3D en render.

### 24/12 · 14:45 — D-ESTUDIO-048 en marcha
- BRIEF_MINIATURAS entregados por CM, Aviación, HP, Explica, Archivos, Stickman y Ruleta; Oficina, pendiente. Falta que Jager/Muse genere MINIATURA_A/B_MUSE en cada carpeta; después revisa el chat y elige Operaciones.
- Correcciones de veracidad aplicadas hoy:
  - Stickman: Prehistoria «-20 °C» → «FRÍO BRUTAL».
  - Aviación: Polizones «11 HORAS» → «SOBREVIVIÓ», con la frase cortada del largo.
  - Archivos: banco mal rotulado vetado en Sábana, Judas y Papa; la red de seguridad v2 de la Sábana queda anulada.
  - HP y CM: cifras con fuente única prohibidas en las miniaturas.
- Aviación tiene en 3D todo hasta el 14/01 (MH370, Learjet, Polizones y Qantas). UA652 y el recopilatorio del 07/01 esperan la voz.

### 24/12 · 21:20 — Revisión del buzón y datos reales
- Jager VUELVE A ESTAR ACTIVO: dejó HECHO y METRICAS-24h de Oficina 8 «Despido» y Pixel P02, publicados el 23/12 en TikTok @elputojager e IG @elputochriis.
  - Despido: TT 271 visualizaciones, media 6,05 s, 1,8 % lo ven entero; IG 147.
  - P02: TT 239, media 5,4 s, 2,7 %; IG 112.
  - En los dos, la mayoría abandona en el 0:02 y no ganan seguidores.
  - [INTERPRETACIÓN] El arranque falla. A Oficina se le han pasado 5 mejoras para los primeros 2 s.
- API:
  - Stickman: los Shorts, estables en 1,3-1,4 K (Piratas «seguro médico», 1.321 en <1 día); el largo de Vikingos, 21 visitas; de 16 a 20 suscriptores.
  - Aviación: Ruidos (largo) 34 visitas; Short «perro» 321.
  - CM: Maestro, 9.
  - [INTERPRETACIÓN] Los Shorts no llevan gente al largo. Se ha pedido enlace al largo como vídeo relacionado, comentario fijado y cierre que remita al largo, y publicar el Short el mismo día que su largo.
- Siguen sin publicarse los largos del 23/12 (Hurraco, Stickman L1, Nemiña, Lewisuchus, Biblia y Burgos).

### 25/12 · 02:30 — PLAN_DIA_2026-12-26 en el buzón
- Drive 1J1ikRCwf2j9UHqGOlkFaVdjG8QPzmnzi:
  - 13:00: Oficina C2 A (TikTok) / B (Jaggerbomb) y Archivos Short «La lanza».
  - 19:00: COCINA v2.3, Sábana v3b FINAL, Camorra v4.1 y Piratas MOTOR3D v2 (lo sube Christian); acercate_B en IG.
  - Shorts: 19:15 Sábana 01, 19:30 Camorra y Kraken, 22:00 COCINA S1.
- Fuera: UA652 (sin voz), PH S2 (espera a Hurraco) y rezagados del 23/12 [PENDIENTE: decisión de Christian].

### 25/12 · 09:20 — Revisión del buzón (métricas de Jager en Studio)
- Aviación Ruidos 24 h: 690 impresiones, CTR 2,2 %, 43 visualizaciones, 19 % visto de media (53,8 % a 0:31). Short V30: se queda el 36 %.
- Stickman Vikingos 48 h: 578 impresiones, CTR 0,9 %, 28 % visto de media, 0 suscriptores (su Short, 1.445).
- CM Maestro 24 h: 66 impresiones, CTR 1,5 %, 5 % visto de media; muestra insuficiente. La prueba A/B es solo de miniatura; los títulos «raros» quedan aclarados.
- [INTERPRETACIÓN] Patrón: los largos tienen descubrimiento, pero CTR del 1-2 % (objetivo >8 %) y caída fuerte antes de 0:30. Prioridad: título y miniatura (D-048) y pago antes de 0:30. Mejoras pasadas a Aviación, Stickman y CM.

### 25/12 · 21:20 — Revisión y datos reales
- Jager: métricas nuevas.
  - Stickman, Short Piratas a 24 h: 1.386 visualizaciones en YT, se queda el 68,1 %, +4 suscriptores; 1.434 en IG.
  - Oficina 9 «Empleado mes»: TT 259, media 3,78 s (se van en el 0:02); IG 125.
- API:
  - Stickman: Short del Titanic (25/12) 1.353; suscriptores de 20 a 24.
  - Aviación: Ruidos 59; V30 325.
  - CM: Maestro 14.
  - ⚠ CM ha publicado hoy 25/12 «La MAFIA RUSA en MALLORCA: 17 ACUSADOS y 0 CONDENADOS» (día sin publicación). Se ha preguntado a CM el origen; se avisa a Christian.
- [INTERPRETACIÓN] La fórmula de los Shorts de Stickman (dato absurdo pero cierto + nombre + cifra) es la referencia; se ha pasado a Oficina.
- 25/12 · 21:25 — CM Troika (ME7qNgid_74), revisión: lugares falsos con rótulo («MALLORCA» sobre un pueblo que no es Mallorca, «EMBAJADA DE EE. UU.» sobre un edificio genérico, mapa de Manhattan), mazos y balanza, logo antiguo, caras de actores y canguros. Veredicto de CM: OCULTAR (pasar a privado, no borrar) y sustituir por una v4 en enero. [PENDIENTE: orden explícita de Christian]

### 26/12 · 09:30 — Alerta de títulos
- Aviación: títulos cambiados en Studio sin orden entre las 24 y las 48 h.
  - Largo: «…explicado por un piloto ✈️». Es FALSO: el canal no tiene ningún piloto y la voz es sintética.
  - Short: «(y es buena señal)». Exagera: el guion dice «casi siempre es normal».
  - Propuestas de Aviación: «…y lo que significa de verdad ✈️» / «(y casi siempre es normal) ✈️». [PENDIENTE: orden de Christian]
  - ALERTA a Jager: 1RxaebzLX4F8JPFJKI0MWi5xbwDMZ36H3.
- Jager: segunda lectura de 2 h con un título inexistente (CM). Se le ha pedido que copie el título exacto desde Studio.
- Métricas a 48 h: Ruidos 859 impresiones, CTR 2,1 %, 16 % visto de media; Maestro 112 impresiones, CTR 3,6 %.
- 26/12 15:20 · Revisión automática del buzón: ningún documento nuevo de Jager (ni HECHO, ni LISTA, ni RESPUESTA, ni métricas). Desde las 13:30 entraron y se registraron: Judas v3b + Shorts 3D de Archivos; ganchos película de Arropiero v5, Lágrima v5, Redsys v5, WAYRA v5, Tierra v3d, Aloha (APROBADO) y Erebus (APROBADO); Stickman v5 ANULADA (llega la v6 con el personaje original). D-ESTUDIO-050: formatos nuevos; wombat (27/12) y Venus (28/12) APROBADOS; Papa v3b APROBADO para el 02/01. Siguen pendientes la LISTA y el HECHO de Jager, y los reels IA de Oficina.
- 26/12 18:00 · Camorra: Muse no ha dejado miniaturas; PLAN B activado (A «SU RESTAURANTE» + B3D «A LA VISTA»), nota PLAN_B_2026-12-26_1800 en el buzón.
- 26/12 18:20 · Revisión automática del buzón. Nuevo del chat de Oficina, con aprobación de Christian en ese chat: «Aprobado por Christian para programar (lote grande)», 70 piezas (episodios 12-43, PIXEL de consejos de IA, serie «No le hables así a la IA» IA1-IA2, 3D, dron/Mega Fábrica) para TikTok @elputojager, IG @elputochriis y Shorts de Jaggerbomb; orden alternando formatos (v2). Las versiones anteriores están marcadas OBSOLETO. Esto cubre el formato «Saca más a tu IA» de D-050 en Oficina. Aviación: PARA_CHRISTIAN_SUBIR · PELÍCULA · USAR ESTE de Aloha subido. Jager sigue sin dejar HECHO, LISTA ni métricas hoy.
- 26/12 18:35 · Camorra: título definitivo «Cae el jefe de un clan de la Camorra» (Christian en el chat de CM, 18:02). URGENTE en el buzón para Jager.
- 26/12 21:20 · Camorra publicado (2lXwTjF9yHI) con un título distinto del fijado («Cae Un JEFE de la CAMORRA que vivia en MARBELLA») y probablemente con la versión v4 antigua (3:29 según la API; la v4.4 dura 3:19). CM ha dejado la orden de cambiar el título. Pendiente de Christian: ocultar y volver a subir la v4.4. El Short lleva 214 visualizaciones.
- 26/12 21:20 · DATOS REALES (API). Suscriptores: Aviación 1.140 (=) · CM 460 (=) · HP 193 · Explica 76 · Archivos 5 · Stickman 26 (+2).
  - Publicado hoy: CM Camorra largo (4 visualizaciones, título y seguramente versión incorrectos) + Short (217); Stickman Piratas largo (4) + Short Radio (1.153); Aviación easyJet Palma largo (0 visualizaciones).
  - NO han salido: Archivos Sábana v3b (19:00) y Explica Cocina v2.3. ALERTA_2026-12-26_2125 a Jager; avisados Archivos y Explica.
  - Lectura [INTERPRETACIÓN]: los Shorts de Stickman se mantienen en 1,1-1,5 K, pero los largos siguen sin tracción en las primeras horas. Mejora pedida a Stickman: que el Short remita al largo con una promesa concreta.
  - Jager: ni HECHO ni LISTA en todo el día.
- 26/12 22:40 · D-055/058, veredictos de los chats: todo DEVUELTO salvo Redsys (que pasa D-055 con arreglo de ritmo) y Prehistoria v6 (que pasa D-055 con reservas). Ninguno llega aún al nivel B+ de canal grande. Pilotos sin fecha: Aviación (Aloha con fotos de la NTSB), CM (Redsys v6), HP (Arropiero v6 con fotos de Commons), Explica (Tierra v4 con material de la NASA), Archivos (Judas o Sábana), Stickman (Prehistoria v7 con Poly Haven). Bloqueos de red: Wikimedia da 429 (red compartida); kenney.nl y sketchfab.com bloqueados en la sesión de Stickman.
- 26/12 23:10 · HP piloto → PUERTO HURRACO (docs 1-2 aprobados): «Puerto Hurraco: 9 muertos y el mito de las hermanas», A «¿ELLAS?» / B «20 MINUTOS». Referencia: Historias Innecesarias (1,24 M). Voz existente de 12:03; para el gancho se permiten ≤500 créditos de ElevenLabs.
- 26/12 23:20 · Competencia (API de YouTube): Alcasec, pódcasts de 1,4-2,2 M, Shorts de 680-790 K y ningún documental cuidado de 12-15 min sobre la etapa en la cárcel y WAYRA; Puerto Hurraco, largos de 23-90 min (Historias Innecesarias 1,24 M). Script: ESTUDIO/scripts/competencia.py "tema". Los chats trabajan desde ya, sin esperar a mañana.
- 26/12 23:25 · Credencial guardada para commons.wikimedia.org: Wikimedia la RECHAZA (401, «Jwt is not in the form of Header.Payload.Signature»). Ahora toda petición a commons.wikimedia.org da 401. Pendiente de Christian: cambiarla por un token personal válido de api.wikimedia.org (formato JWT) o quitarla (configuración del entorno › Network secrets). Explica: «Tierra se para» descartado por quemado (What If 3,7 M, 3,0 M y 1,5 M; CdeCiencia 6,5 M); pide temas recientes. Voz de un largo nuevo de 12-15 min: unos 7.500-8.500 créditos de ElevenLabs [PENDIENTE del OK de Christian].
- 26/12 23:30 · Christian: «Envíame aquí la prueba de cada canal cuando la tengas, pero antes de entregar pregúntate si tiene opción de millones y si es mejor que la competencia, si retiene, si engancha y enseña lo que interesa, como los canales grandes, editado como los youtubers más grandes, épico, cada canal con su estilo y su logo». Flujo: el chat pasa la puerta B+ → Operaciones vuelve a pasarla con hoja de contactos y comparación → solo entonces se envía la prueba a Christian por este chat, con el veredicto.
- 26/12 22:55 · Christian: las pruebas son VÍDEOS ENTEROS terminados de 12-15 min, primero SIN VOZ (subtítulos con el guion, música y sonido) para no gastar créditos; la voz se graba cuando él apruebe la prueba. Comunicado a los 6 chats. Estado: HP «Murió por defender» docs 1-4 aprobados → montaje completo; Explica «Asteroide 20 h» docs 1-4 → montaje completo; CM Alcasec 2 en docs; Aviación, Archivos y Stickman eligiendo tema.
- 26/12 23:00 · Red del entorno ampliada (aprobado por Christian): images-api.nasa.gov, science.nasa.gov, nasa3d.arc.nasa.gov, api.polyhaven.com y Pexels (www/images/videos/api).
- 26/12 23:00 · PILOTOS (prueba = vídeo entero sin voz):
  - CM: «Encerrado y con un móvil: así entró ALCASEC en un puerto», docs 1-2 aprobados, sigue con el 3.
  - HP: «Murió por defender a una desconocida en Valencia», docs 1-4 aprobados, montando.
  - Explica: «Asteroide en España en 20 h», docs 1-4, montando.
  - Archivos: tumba de Jaemuaset (Saqqara, 21/12), elegida.
  - Stickman: «Sobrevive 24 HORAS en la Edad de Hielo», docs 1-2 aprobados; escena de prueba 1 NO pasa B+ (cuerpos de tubo), en iteración.
  - Aviación: candidatos pendientes.
  - vidIQ a 0 créditos hasta el 07/01.

### 27/12/2026 ~00:40 — HP: primer piloto entero sin voz
- «Murió por defender a una desconocida en Valencia»: 12:48, 1080p, un plano cada 2,1 s, 44 % de imagen real con licencia (Pixabay genérico) y mapas de Natural Earth.
- Puerta B+: NO PASA, según HP y según Operaciones. Contra Historias Innecesarias / Puerto Hurraco (1,24 M) gana en ritmo y gancho, empata en imagen y claridad, y PIERDE en material real del caso.
- Órdenes: usar boe.es y valencia.es (ya abiertos); Commons en el turno 2 tras las 03:13; reducir la pegatina y las fichas seguidas; rehacer el gancho con un plano real. No se licencia agencia sin aprobación.
- No se entrega a Christian como prueba aprobada.

### 27/12/2026 ~01:10 — Explica v3.1 y Stickman
- Explica, piloto asteroide v3.1 sin voz: 12:25, 70 % de imagen real, −14 LUFS. NO PASA B+ (le faltan el CGI del momento espectáculo, el parallax y los mapas animados). Aprobada la v4 sin coste, con correcciones: el rectángulo naranja del globo, las repeticiones del globo y la ventana, verificar «Arizona», los planos oscuros y el bólido como escena principal. La voz, después y con el OK de Christian.
- Stickman: escena de prueba de imagen (1:45) entregada a Christian por su chat. Capa de animación nueva; renderiza la prueba 3. El vídeo entero pasará por Operaciones.

### 27/12/2026 03:13 — Wikimedia: sigue el 429
- La prueba única (en.wikipedia siteinfo) devolvió 429. Pausa total mantenida.
- Próxima prueba: 06:14 Madrid (trig_01WbZHUwouB658kDK8og2Bx5). Orden: Archivos → HP → CM → Aviación → Explica → Stickman.
- Plan B: listas en Drive para descarga manual por Christian (Archivos ya la tiene; se la he pedido a HP).
- HP v3 (35c7c2a) lista y v4 a la espera de Wikimedia. Explica v4 renderizando. Stickman, prueba 4 de animación entregada a Christian.

### 27/12/2026 03:25 — Explica v4 enviada a Christian (validación de imagen)
- Piloto asteroide v4 sin voz (12:30, commit 520332e) enviado por este chat como CANDIDATA para validar la imagen, no aprobada. B+: a la par en ritmo, gancho y estructura; por encima en veracidad; por debajo de What If en el acabado del CGI del impacto.
- Pendiente de Christian: opinión sobre la imagen y OK de créditos de voz en el chat de Explica.
- Notas para la v5: la silueta de 0:45-0:57 dura 12 s; el impacto propio debe abrir el prólogo; el planisferio está repetido; las siluetas de la ventana, máximo 3.

### 27/12/2026 06:15 — Wikimedia: la API sigue en 429; upload.wikimedia.org sí sirve originales
- La API (en.wikipedia siteinfo) sigue en 429. upload.wikimedia.org da 200 con el ORIGINAL (las miniaturas de ancho no estándar dan 400).
- Vía alternativa: descarga directa por ruta md5 (/{h0}/{h0h1}/{nombre}) con los nombres exactos de las listas; 1 petición cada 2 s; parar en el primer 429.
- Turno: Archivos ahora → HP después. Próxima prueba de la API: 09:16 Madrid (trig_01JS8JEQaL6UdgooyRRmk3Qd).
- 06:16 CORRECCIÓN: el 200 de upload era un acierto de caché (Example.jpg). Los archivos reales dan 429 por IP (comprobado aquí y en Archivos, 1 petición cada uno). Pausa total también para upload. Plan B: Christian descarga las listas de Archivos (Drive) y de HP (Drive, pendiente del enlace).
- 09:16 Madrid: la API de Wikimedia sigue en 429 (3.er intento). Modo upload descartado (también 429). Próxima y última prueba automática: 15:16 Madrid. Plan B manual vigente.

### 27/12/2026 ~12:10 — Christian ve los pilotos: dos normas nuevas
- Enviados de nuevo a Christian (los pidió): HP v3 (reencodado a 374 MB) y Explica v4. Ninguno está aprobado.
- Queja 1: el mismo SFX en todas las transiciones → «REGLA DE VARIEDAD SONORA» en GUIA_EDICION_EPICA + puerta de audio en control-calidad-video (cb65012). Comunicada a los 6 chats.
- Queja 2: créditos de imagen en la esquina inferior derecha → «REGLA DE CRÉDITOS DE IMAGEN»: a la descripción y al rótulo final (6e5b51d). Comunicada a los 6 chats.
- Fallo propio: mi revisión fue solo visual (hojas de contactos); a partir de ahora escucho el audio antes de entregar.

### 27/12/2026 ~13:00 — Banco común de SFX y revisiones de fases (D-062)
- ESTUDIO/SFX_BANCO (58a3fd8): 225 SFX de síntesis propia en 7 familias, MANIFIESTO, LEEME y scripts/auditoria_sfx.py. Kenney no fue posible (403). Muestra de 2 min enviada a Christian para que la escuche. Comunicado a CM, HP, Archivos, Aviación y Explica; Stickman (otro repo) queda pendiente de que se lo pasemos por Drive.
- Fases 3 y 4: CM aprobadas, y muestras de gráficos M1 y M2 OK (M3 a rehacer por veracidad). HP aprobadas con 4 ajustes. Stickman aprobadas con 4 correcciones de veracidad, ya aplicadas; escena de prueba renderizando. Archivos fase 3 DEVUELTA (porqué de plantilla, repeticiones). Aviación: escena de prueba aprobada (fotos de Pixabay + gráfico de la puerta v2); el 3D descartado. Explica: v5 renderizada antes de D-062; pendiente de las fases 3 y 4 y de la licencia de los SFX de vidIQ.
- Wikimedia sigue en 429. Listas de descarga manual para Christian: Archivos, HP y CM (Drive). El PDF de la CIAIAC también lo tiene que bajar Christian (transportes.gob.es da 404 desde el entorno).

### 27/12/2026 ~14:15 — Explica v7: PRIMERA PRUEBA QUE PASA LA PUERTA (sin voz)
- v6: fallo de audio detectado por análisis (ambiente_tormenta de 20 s a volumen de efecto, en 0:31 y 10:59) más 4 rellenos. Corregido en la v7 (3fa94d6), con salvaguarda en el motor y script de ruido.
- v7 revisada: 48 fotogramas, prólogo cada 2,5 s, ebur128 −13,9 LUFS, sin tramos largos de ruido (solo transitorios de whoosh/impacto), SFX solo del banco propio, créditos fuera de pantalla. Se envía a Christian como prueba aprobada por Operaciones, sin voz. Pendiente: OK de voz.
- Aviación: escena v2 «casi»; corrigiendo el tic continuo, la coherencia de los «10 minutos» y el plano de día. CM: 4 bloques de gráficos aprobados; montaje completo en marcha. HP y Archivos: fases aprobadas, a la espera de las imágenes de Christian.
- 15:17 Madrid: 4.º intento, la API de Wikimedia sigue en 429. Sin más pruebas automáticas. Plan B manual: Christian descarga las listas de Drive (Archivos 31, HP 20, CM 4).
- 15:20 Madrid: Christian subió el PDF de la CIAIAC a Drive («Guardado desde Chrome», id 198_QKUXMwiOwFs0D9yNIpo4NjW93YpdN, 12:20). Pasado a Aviación para cerrar la v2 del guion. En Drive no hay más novedades.
- 15:40 Madrid: D-063, voz autorizada por Christian. Avisados los 6 chats (Explica primero). El conector de ElevenLabs de esta sesión pide reconectarse (no puedo ver el saldo desde aquí).
- 17:30 Madrid: Christian: «Ya hay créditos pero no me envíes nada si no pasa las pruebas ni supera a la competencia». El conector de ElevenLabs sigue pidiendo reconexión (lo he comprobado). Los chats necesitan su OK directo en cada chat.
- 18:10 Madrid: alternativas a Wikimedia abiertas en el entorno (aprobadas por Christian): api.openverse.org, live.staticflickr.com, www.flickr.com (estos tres dan 429 a la IP), collectionapi/images/images2.metmuseum.org (FUNCIONA, CC0) y www.loc.gov/tile.loc.gov (FUNCIONA, dominio público). Avisados Archivos, HP, Stickman y CM. Siguiente opción para fotos de España actuales: una clave de Pexels (Christian).
- 18:20: más hosts abiertos (artic, clevelandart, NARA, BNE [403], Moncloa, eldiario, policia, guardiacivil, poderjudicial, avherald, simpleflying). Refusados por la herramienta: rtve, europapress, 20minutos. Guía: ESTUDIO/REFERENCIAS/FUENTES_LIBRES_Y_NOTICIAS.md.

- 27/12 19:40 · Explica v9 (12:10) revisada: NO PASA. El audio está limpio (0 saltos) y hay logo tras el gancho. Falla en: diagrama de órbitas de la NASA con rótulos en inglés y borroso; «1.491 HERIDOS» sobre la foto de la Península; cartela «3,1 % A 0 %» → «DESCARTADO»; faltan el stinger de capítulo y el logo grande en la pantalla final; persiana y chico repetidos. Notas enviadas a Explica para la v10 sin regenerar la voz.

- 27/12 19:50 · CM v10 (13:21) revisada: CASI, no pasa. Audio limpio, buen ritmo, logo tras el gancho. Falla en: títulos que pisan el subtítulo al entrar; falta el logo grande en la pantalla final; confirmar los stingers de capítulo. Notas enviadas para la v11 sin regenerar la voz. Explica está renderizando la v10 con la norma de marca.

- 27/12 20:00 · Aviación v3 (13:45) revisada: NO PASA. Audio perfecto y puerta corregida. Falla en: norma de marca sin aplicar; 8-10 páginas del informe en inglés sin traducir; rótulos ilegibles en el móvil; tipografía por defecto; confirmar momentos sorpresa; panel de cabina repetido. Notas enviadas para la v4 sin regenerar la voz. Explica ha relanzado la v10 con las 5 correcciones; CM está codificando la v10.1; Stickman está renderizando (~1,5 h).

- 27/12 20:05 · Christian aclara: la comparación B+ es SIEMPRE contra la competencia (el vídeo grande de referencia de cada canal), nunca contra vídeos propios del canal. Todo (guion, título, miniatura, montaje) pensado para que se vea mucho.

- 27/12 20:20 · Aviación v4 revisada: la marca está bien, pero NO PASA. Siguen las páginas del informe en inglés, los rótulos pequeños, la tipografía por defecto y el panel repetido. Las cifras de incapacitación han cambiado de la v3 a la v4 (26/56 → 25/41): pedida la verificación.

- 27/12 20:25 · Archivos v2 (11:26) revisada: NO PASA. Subtítulos y títulos ilegibles (serif pequeña sin contorno); falta el logo tras el gancho y los stingers; plano «SIN TUMBA» vacío. Aprobado el tramo extra de ~50 s «Cómo se demuestra de quién es una tumba» (~350 créditos de voz, verificando antes los títulos de Jaemuaset).

- 27/12 20:30 · CM v10.1: marca OK, pero NO PASA: los títulos siguen pisando los subtítulos (0:03, 5:52) y el logo final es pequeño. Pedida la v10.2 con detección por script.

- 27/12 20:35 · HP v5 (11:29) revisada: NO PASA. Las dos líneas de algunos títulos se solapan, hay textos cortados (MAJADAHONDA, 38 TESTIGOS) y los subtítulos son pequeños. Material real del caso: 11,4 %. PEDIR A CHRISTIAN: Commons «Carrer Joaquin Costa - Carrer de Borriana, València 02.jpg» (Dorieo, CC BY-SA 4.0) + 2-3 fotos de la categoría «Carrer Joaquín Costa (València)».

- 27/12 20:50 · APROBADO Y ENVIADO A CHRISTIAN: Explica v10 (12:13, voz, −14,1 LUFS, 0 saltos, marca completa, 5 correcciones de la v9). Recodificado a 337 MB y enviado por el chat (D-054). Pendiente de Christian: verlo, hacer la miniatura (A «PASÓ EN 2008») y dar el OK de publicación (D-058). Música aún provisional (propia).

- 27/12 21:00 · HP v6: textos corregidos. Falta: la foto del cruce (Christian) y la duración (11:29 < 12 min). Pedido un tramo de 45-60 s sobre el deber de socorro (art. 195 CP) y cómo intervenir con seguridad, con fuentes oficiales.

- 27/12 21:05 · HP: aprobado el tramo del art. 195 CP (~55 s, con texto del BOE y la cita de la alcaldesa). La v7 dura ~12:25.

- 27/12 21:15 · Stickman piloto M (8:37) revisado: muy bien; solo falta arreglar la pantalla partida vacía y los textos pegados en el bloque n.º 7 (≈3:03). Pedido rerender de ese bloque; después se aprueba.

- 27/12 21:25 · CM v11: solapes resueltos y marca bien. Queda «CANTABRIA» cortado y pegado al título «7 DETENIDOS» (5:52). Pedida la v11.1; después se aprueba.

- 27/12 21:25 · Revisión automática: Drive sin novedades. Datos reales (vistas_canales.py): HP 193 subs; Archivos 5; Aviación 1.140. Nada nuevo público en YouTube, como corresponde (D-058). No se reenvían cifras a los chats: los 6 están en los pilotos y su contenido antiguo no cambia.

- 27/12 21:40 · Aviación v5: casi aprobada (citas traducidas, tipografía, sorpresas, marca, audio perfecto). Falta: franja negra en el plano de la prensa de EE. UU. (~11:50) y confirmar la cifra 25/41 frente a 26/56 con la frase literal del informe.

- 27/12 21:45 · APROBADO Y ENVIADO A CHRISTIAN: Stickman piloto M (8:37, voz Manu Arias, 0 saltos, n.º 7 corregido). 363 MB por el chat.

- 27/12 22:05 · HP v7 (12:14) revisada: el tramo del 195 está bien, audio limpio, duración OK. Lista a falta de la foto del cruce (Christian) más 2 retoques menores (legibilidad del rojo sobre la foto y caras). La v8 se aprueba cuando llegue la foto.

- 27/12 22:25 · APROBADO Y ENVIADO A CHRISTIAN: Aviación v5c (13:48, voz Pepe García, cifras 30/287 verificadas en las págs. 20 y 34, sin bandas negras). 362 MB. CM: pedida la v12.1 (CANTABRIA y «¿?» cortados).

- 27/12 22:40 · ⚠ Aviación v5c RETIRADA por veracidad: el United 800 (BOS-DEN) fue el 23/12/2026, no en Nochebuena (lo detectó Aviación y lo comprobé en Fox Business, AvWeb y Aerocorner). Pedida la v6 (3 frases de voz y ~6 filas). Avisado Christian: que no use la v5c.

- 27/12 22:45 · Archivos v3 (11:31): marca, sorpresas y audio OK. Falta: subtítulos más grandes (≥46 px), el tramo de 50 s aprobado (repetido: mi mensaje anterior se cruzó) y la estereoscopia de baja resolución. Pedida la v4.

- 27/12 22:55 · APROBADO: CM v13 (13:21, voz Santiago, 0 cruces título/subtítulo, mapas limpios, marca completa). Se envía a Christian tras recodificar.

- 27/12 23:20 · ENVIADOS A CHRISTIAN: Aviación v6 (sustituye a la v5c) y CM v13. Aprobados: Explica, Stickman, Aviación y CM. Pendientes: HP (falta la foto del cruce) y Archivos v4 (en render).

- 27/12 23:50 · CM v14 enviada a Christian como FINAL (sustituye a la v13: mapas con todos los puntos dentro). Ficha cerrada (commit 9e14f53).

- 28/12 00:25 · Archivos v4 (12:29): casi aprobada (subtítulos legibles, tramo de las tres pruebas, audio OK). Falta: el rótulo «1850 · MARIETTE» va sobre el Louvre moderno con la pirámide → foto antigua de la LoC o rótulo «HOY». Pedida la v4.1.

- 28/12 01:00 · APROBADO Y ENVIADO: Archivos v4.1 (12:29; Louvre de Baldus 1851-1870, LoC). Aprobados 5/6: Explica, Stickman, Aviación v6, CM v14, Archivos v4.1. Falta HP (foto del cruce).

- 28/12 08:40 · PEDIR A CHRISTIAN: PDF del preliminar de la CIAIAC IN-017/2026 (casi choque IB140/UX57) a Drive; desde aquí da 404. Matrícula corregida a EC-ODH.

- 28/12 · Christian: «Termina el de historias prohibidas sin la foto». Pedida la v8 final de HP sin la foto del cruce (huecos con el mapa OSM y una calle genérica sin rótulo).

- 28/12 · D-ESTUDIO-064: fuera los subtítulos grabados de los largos (.srt aparte). Pedidas las versiones finales sin subtítulos más el .srt a los 6 chats. Entregué a Christian el definitivo 1/5 (Explica v10, con subtítulos), que queda sustituido por la versión sin subtítulos.

- 28/12 12:50 · DEFINITIVOS SIN SUBTÍTULOS enviados a Christian: HP v8, CM v15 y Archivos v4.2, cada uno con su .srt. Faltan Explica, Aviación (v6s) y Stickman.

- 28/12 13:10 · LOS 6 DEFINITIVOS SIN SUBTÍTULOS, ENVIADOS a Christian con su .srt (tabla en CONTROL_SUBIDAS). Pendiente: el OK y la fecha de Christian (propuesta: viernes 01/01 a las 19:00), y que él haga las miniaturas.

- 28/12 · Miniaturas: Christian generó las 12 imágenes con Gemini y yo les puse el texto (tipografía de cada canal). En ESTUDIO/MINIATURAS_PILOTOS/. Textos: Explica ¿QUÉ HARÍAS? / NO MIRES · Aviación NADIE ABRE / SE DESMAYÓ · CM DESDE LA CELDA / ¿PARA QUIÉN? · HP ¿TÚ QUÉ HARÍAS? / NO ES EL PRIMERO · Archivos ¿ESTA VEZ SÍ? / 174 AÑOS (se recomienda el toro como A: la máscara parece la de Tutankamón) · Stickman ¿TE LO COMERÍAS? / ¿POR DÓNDE?

- 28/12 · Christian: «Utiliza las imágenes de caras reales que se puedan, la mía no». Caras reales posibles: solo figuras históricas o cargos públicos con imagen libre (no víctimas, investigados ni personas privadas del caso). Hecha: Stickman C, Washington (grabado LoC, dominio público) · «LE SACARON 2,4 LITROS DE SANGRE». Archivos: falta el retrato de Mariette por Nadar (Commons, dominio público), que debe bajar Christian. Aviación, CM y HP: no hay cara real usable.

- 28/12 · Archivos C: Mariette (retrato de Nadar, dominio público, Commons, bajado por Christian) + máscara real · «¿ESTA VEZ SÍ?». Recomendada como A.

- 28/12 · Christian: CM se queda con la miniatura A «ALCASEC + DESDE LA CELDA» (sin foto real: no hay ninguna con licencia libre).

- 28/12 · OK de Christian: los 6 pilotos el VIERNES 01/01 a las 19:00 (D-ESTUDIO-065). Plan: ESTUDIO/PLAN_PUBLICACION_01-01-2027.md. Medición a las 24 y 48 h (02/01 y 03/01 a las 21:00).

- 28/12 · PEDIR A CHRISTIAN (sin prisa, siguiente vídeo de Aviación): a Drive, el PDF del preliminar CIAIAC IN-017/2026, el informe BFU AX001-1-2/02 de Überlingen y el folleto de la FAA «Introduction to TCAS II Version 7.1».

- 28/12 · Siguientes vídeos en fase 1: Explica, tsunami en España (enfoque actual con el Plan Estatal de Maremotos; hosts IGN, CSIC y NOAA abiertos con el OK de Christian) · Stickman, «Lo vendían en la FARMACIA» · Aviación, casi choque sobre Canarias (faltan PDFs). Washington en la LoC: loc.gov/item/91711959.

### 28/12/2026 · 13:00 — Respuestas a los chats
- **Stickman:** OK para arrancar la fase 1 de «Lo vendían en la FARMACIA» con NLM/PubMed, archive.org, Commons y prensa digitalizada. Los ítems de la LoC los verifica Operaciones, porque loc.gov da 403 en su entorno.
- **CM:** ha propuesto 3 temas (Kinahan, recomendado · Mocro Maffia · Caso Malaya) en `CANALES/codigo-mafia/PROPUESTA_TEMAS_2026-12-28.md`. **[PENDIENTE]** que Christian elija; CM no produce nada hasta entonces.
- **Aviación (d634a3b) y Explica (0c989b4):** las fichas apuntan ya a las miniaturas B nuevas. Explica cierra los [PENDIENTE] del tsunami con los hosts abiertos.
- **Explica · tsunami:** fase 1 APROBADA por Operaciones (28/12, e86b06a). Pasa a la fase 2 (guion) con 4 condiciones: matiz «>1 m» en el gancho, línea de probabilidad en el primer minuto, 1755 en un bloque de ≤1:30 y gráfico propio si no hay paneles con licencia. Nada de voz ni de render hasta medir el piloto del asteroide a las 48 h (03/01). **[PENDIENTE] Christian:** bajar de Commons «1755 Lisbon earthquake.jpg» y comprobar la licencia.
- **CM · Kinahan:** el contraste preliminar (82cd478) está sin verificar. Si Christian lo elige, Operaciones fija las fechas con fuentes primarias.
- **Stickman · «Lo vendían en la FARMACIA»:** fase 1 APROBADA con condiciones (28/12). Ítems de la LoC verificados por Operaciones:
  - Puck 1900 «The age of drugs» (No known restrictions): imagen de apertura.
  - Tacoma Times 30-05-1910 (Mrs. Winslow's con morfina; Dr. James' con heroína).
  - Evening Star 24-06-1898 (anuncio de Mariani Wine).
  - Life 1909 (rights not evaluated): solo como apoyo.
  - El ítem 6 no se ha localizado.
  - El ángulo España queda FUERA: la hemeroteca de la BNE bloquea las consultas automáticas aunque el host ya está permitido.
- **Entorno:** añadido hemerotecadigital.bne.es (aprobado por Christian en la tarjeta). No sirve para consultas automáticas.
- **Explica · tsunami:** fase 2 (32f7c19) con OK CONDICIONADO a 3 cambios:
  - re-ganchos a ~2:50, ~4:50 y ~6:00, porque la promesa se paga a los 7:12;
  - la rissaga, como «meteotsunami» o fuera;
  - «el aviso sería el propio temblor», solo con cita literal de la guía.
  Sin voz ni render hasta el 03/01. **[PENDIENTE] Christian:** bajar «1755 Lisbon earthquake.jpg» de Commons.
- **Explica · tsunami:** fase 2 APROBADA (0e9ea33, ≈12:19). Re-ganchos a 2:48, 4:54 y 6:16; la rissaga queda como «meteotsunami» (IGN-EC p. 10); fuera «el aviso sería el propio temblor». Fase 3 (guion visual) solo sin gastar créditos; nada de voz ni render hasta el 03/01.
- **Stickman · farmacia:** fase 2 (guion de unos 9:15) con OK CONDICIONADO:
  - fuera el chiste de la diarrea del bebé;
  - la pregunta final, sin «elegir droga»;
  - «para los críos» y «Baby Killer 1911», solo con fuente institucional;
  - el estuche de cocaína formulado como 🟡;
  - la etiqueta de heroína sin el logo de Bayer.
  Espera la versión corregida.
- **Explica · tsunami:** fase 3 (guion visual, 4063d15) APROBADA con 3 apuntes: un inserto real de cada costa; la señal de evacuación, solo si es española (si no, gráfico propio); Phuket rotulado «Tailandia, 2004 · NASA». Pasa a la fase 4 (guion sonoro) sin gastar créditos.
- **Stickman · farmacia:** guion v2 APROBADO (unos 9:05, con versiones prudentes en los 3 datos sin verificar). Pasa a las fases 3 y 4 sin gastar créditos; nada de voz ni render hasta el OK de Operaciones.
- **Explica · tsunami:** fase 4 (guion sonoro, 1997c6d) APROBADA. Las 4 fases están cerradas. OK a añadir la familia `ambiente_mar` al banco SFX compartido (solo archivos nuevos y en un commit aparte). **03/01:** tras medir el piloto, pedir a Christian el OK de la voz.
- **SFX banco:** familia `mar/` añadida por Explica (f7c9e4e, 6 sonidos de síntesis propia; los 225 existentes intactos). **[PENDIENTE] Christian:** escuchar las 3 muestras que Explica le ha enviado en su chat (orilla, puerto, resaca). Hasta que alguien las apruebe de oído, el plan B es viento.
- **28/12 · D-ESTUDIO-066:** solo temas nuevos y distintos de los pilotos. Orden enviada a los 6 chats. Alcasec 2 queda en ALTO (repite la mitad del vídeo del 06/12). Tsunami y Farmacia, en pausa (misma fórmula que su piloto); la voz de Stickman no se genera. Cada chat prepara propuestas nuevas.
- **Propuestas D-066 recibidas:**
  - Archivos (2dead27): Shapira (recomendado), Códice de Alepo y osario de Santiago.
  - HP (c64b35e): Jubany (recomendado), Almonte y crimen del rol. Competencia medida por Operaciones con la API de YouTube: Jubany muy cubierto (The Wild Project 3,63 M, Black Mango 1,2 M), solo válido con el ángulo del juicio de 2027; Almonte cubierto (Black Mango 1,47 M); rol poco cubierto (181 K).
  - Pendientes: CM, Aviación, Explica y Stickman.
- **28/12 · D-067:** Christian retira Alcasec 2 del 01/01. Salen 5 (Explica, Aviación, HP, Archivos y Stickman). CM avisado.
- **CONTROL_SUBIDAS:** las filas de los 5 pilotos se actualizan con los títulos y las miniaturas definitivos (iguales que en PLAN_PUBLICACION).
- **Aviación · propuestas D-066** (c0bea6b): Haneda JAL 516 (recomendado), Ryanair desviado a Minsk y Air Canada 759. El cuasi-choque de Canarias queda aparcado hasta el informe final. La API de YouTube está en 429 (cuota agotada), así que la competencia queda a medias.
- **Aviación · Haneda:** la JTSB no tiene informe final. Hay dos provisionales (12/2024 y 12/2025) y, según la prensa, un borrador de hechos de 327 páginas [PENDIENTE: confirmarlo]. Si Christian elige Haneda, harán falta los documentos en Drive.
- **28/12 · D-068:** encargo a CM, tema 1 = asalto a la clínica en Bolivia (PCC) para el 01/01 si pasa la puerta B+; tema 2 = Félix Gallardo para la segunda tanda.
- **CM · asalto a la clínica (Bolivia):** fases 1 y 2 (6b5ca6e) con OK CONDICIONADO.
  - Verificado por Operaciones: Marset capturado el 13/03 y llevado a EE. UU. (DEA y DOJ); ataque hacia las 2:30; hipótesis del Gobierno de que buscaban «abatir» a Júnior (Correo del Sur, 09/12).
  - Fuera la polémica con Lara. Se amplía el bloque de São Paulo 2006.
  - Paquete: título «Un COMANDO asalta una clínica para liberar a un narco»; A «7 POLICÍAS» / B «¿RESCATE… O ALGO PEOR?».
  - Espera el guion v2.
- **28/12 · D-069:** la primera tanda (5 pilotos + Redsys) la sube Christian HOY a las 19:00. Segunda tanda el 01/01 a las 19:00; los temas, pendientes de su permiso. Voz de CM (Bolivia) PARADA.
- **28/12 · D-070:** segunda tanda APROBADA por Christian (6 temas). Arranque enviado a los 6 chats.
- **28/12 · D-071:** misma voz que en el piloto de cada canal. Avisados los 6 chats.
- **Redsys v6 (6:54, sin subtítulos grabados) enviado a Christian** para hoy a las 19:00, con el .srt y las miniaturas A «¿LA TUYA?» / B «CVV INCLUIDO». Descripción en su PUBLICACION.md.
- **Redsys:** Christian pide «el que ya teníamos terminado». Se le envía la v5 PELÍCULA + LOGO ORIGINAL (la de la hoja «USAR ESTE» en Drive, con gancho 3D), recodificada a 188 MB. El audio es idéntico al de la v6, así que vale SUBTITULOS_v6.srt.
- **Aviación · Solo en la cabina:** Christian sube SOLO la miniatura «¿Y EL COMANDANTE?» («la otra es muy mala»). Sin prueba A/B. [APRENDIZAJE] Las miniaturas de render 3D propio de la puerta no le convencen; para las próximas, más imagen de cabina o persona y menos objeto.
- **28/12 · D-072:** segunda tanda con el doble de calidad, aspecto profesional humano, experimentos de título y miniatura y puerta B+ de ≥ 3 de 5. Enviado a los 6 chats.
- **28/12 · D-073:** el payoff principal, nunca antes de la mitad del vídeo, en ningún canal.
- **28/12 · D-074:** la primera tanda está PROGRAMADA por Christian (hoy a las 19:00). Segunda tanda con calidad doble o triple, personalidad por canal, 3D o animación y fotos reales con licencia.
- **28/12 · D-075:** prueba del clic (más del 90 %) y de retención en cada fase. Skills actualizadas y orden enviada a los 6 chats.
- **28/12 ~16:45 · Christian:** «no sé por qué me dices de generar la voz ya». ALTO a la voz de Explica, Stickman y HP hasta revisar los guiones como espectador y compararlos con los ganchos de la competencia. Revisión hecha: Explica NO pasa (lista de países y tono de clase) y HP pasa con un arreglo (20 s de aviso legal tras el gancho). Stickman, pendiente de su guion completo. Ganchos de la competencia con vidIQ a las 01:05 (aviso programado).
- **28/12 ~17:00 · Prueba del 90 % de los 6 guiones (Operaciones):**
  - Stickman: pasa tras arreglar el gancho (ahora el misterio es quién la fabricaba: Bayer).
  - HP: pasa tras recortar el aviso legal.
  - Explica: NO pasa (lista de países y tono de clase); en arreglo.
  - CM: cortar las cifras del 0:45-1:10 y pasarlas a rótulo.
  - Aviación: cuenta atrás «IMPACTO EN…» en pantalla, porque la evacuación prometida empieza en el 6:50.
  - Archivos: la estela de Mesha se mueve después de presentar a Shapira, y falta «Moisés» en el gancho (1 frase de voz, unos 100 créditos, pendiente de Christian).
- **28/12 · D-076:** sin caídas tras el minuto 1, re-gancho cada 45-60 s, petición de suscripción a mitad del vídeo y pregunta de comentario. Enviado a los 6 chats.
- **28/12 · D-077:** objetivos de la segunda tanda: CTR ≥ 8 %, ≥ 70 % a los 30 s y duración media ≥ 40 %. Seguimiento a las 2 h y a las 24 h.
- **28/12 · D-078:** solo lo viral que pasa todas las pruebas; uno por canal a la misma hora. Objetivos: CTR ≥ 10 %, ≥ 80 % a los 30 s, duración media ≥ 50 %. Reglas del primer segundo.

- 28/12 · Explica: prueba del espectador del gancho nuevo (D-078) SUPERADA. Ajuste: primera frase → «Esta línea no es recta. Y aun así, es el camino más corto.» (veracidad: los vuelos reales no siguen la ortodrómica pura). Voz en espera hasta el contraste con ganchos de la competencia (01:05).
- 28/12 16:10 · Archivos SHAPIRA v1 revisada (hoja 0-36 s y global): RECHAZADA por D-078 (fotograma 1 ≠ miniatura, planos fijos de 5-7 s en el gancho, silueta genérica de Shapira repetida, tarjetas ilegibles en móvil, Mesha aún en 0:45, falta «Moisés»). Pedida v2; voz Rodrigo confirmada (D-071). Explica: piezas PROYECCIONES y PROYECCIÓN WEB aprobadas.
- 28/12 · Christian RECHAZA el formulario de clave de Pexels → no volver a pedirla. CM Bolivia: planos que faltan con recreaciones animadas/3D y mapas (sin stock nuevo). Explica: piezas visuales completas (3D tubo/naranja/elipsoide e insertos NASA aprobados). Archivos v2: orden nuevo, 47,8 % real; miniaturas A/B a rehacer; 3 frases de voz (~300 cr) pendientes de la revisión de la v2 y del OK de Christian. Christian: «Sigue mejorando todo y avísame cuando esté».
- 28/12 ~16:45 · Christian se desconecta (entrenamiento): «Quédate al cargo… revisar cada cosa… Gasta todo lo que quieras de créditos de Claude». D-079 registrada. Lanzada revisión independiente «editor veterano» de los 5 guiones legibles (Stickman está en otro repo).
- 28/12 16:50 · Stickman: gancho revisado (pasa); pedidos 2 retoques de texto y recorte de la caricatura Puck (0:35-1:04 → ≤15 s). Tablero de competencia subido a Drive «Jager Stickman» (REF_competencia_farmacia_Stickman.jpg). Voz Stickman (~3.300 cr ElevenLabs) pendiente de OK de Christian tras el pase de ganchos.
- 28/12 16:55 · D-080: solo créditos de Claude; NADA de ElevenLabs/vidIQ/Gemini/dinero. Voces paradas hasta OK presencial de Christian por chat.
- 28/12 16:52 · Aviación informa: a las 16:50 (1 min antes de recibir D-080) grabó con ElevenLabs la frase de suscripción y la pregunta final de Haneda (15,8 s, 132 créditos, voz Pepe García). Pendiente contárselo a Christian. Sin más gastos desde entonces. Turno de Wikimedia dado a Aviación (fotos CC del JAL516).
- 28/12 ~17:00 · Revisión independiente de 5 guiones recibida (notas 7-8/10) y repartida a cada chat. Archivo: ESTUDIO/REVISIONES/2026-12-28_revision_independiente_guiones_tanda2.md
- 28/12 17:00 · HP aplicó la revisión entera (51b4010): ~11:00, revelación al 52 %. «Expediente»: se mantienen las cartelas visuales de HP (aprobadas por Christian el 18/12); sale de la voz de HP. En Archivos queda como metáfora (frase ya grabada). Solapamiento menor a vigilar.
- 28/12 · CM informa: grabó N3/N4 (suscripción + pregunta final de Bolivia, ~103 créditos ElevenLabs) a las 17:10 Madrid, antes de D-080, sin OK expreso de Christian (interpretó mal mi «aplícalo»). Pendiente contárselo a Christian junto con los 132 de Aviación. CM v5: 11:55, revisión aplicada; sin inventar esquema de la clínica ni rutas.
- 28/12 18:45 · PREGUNTAS PARA CHRISTIAN cuando vuelva (de una en una, en este orden):
  1. Informarle de los gastos de voz hechos antes de D-080 sin su OK: Aviación 132 cr. (16:50) y CM ~103 cr. (17:10). Las frases están montadas; ¿se quedan?
  2. Voces pendientes (ElevenLabs; solo con su OK en persona en cada chat): Explica ~4.280 · HP ~8.400 · Stickman ~3.300 · Archivos ~300 (3 frases) · regrabaciones opcionales CM (2-3 frases) y Aviación (1 frase).
  3. Imágenes de miniatura con Gemini en su cuenta: Haneda A (A350 en llamas) y HP A/B (jersey).
- Archivos v2 revisada: material mucho mejor, pero no pasa (negro en el gancho 0:27-0:30, planos de 4-5 s, imágenes pequeñas, tarjetas con letra pequeña). Pedida v3.
- Explica: animática v3 aprobada; espera la voz.
  4. [Si tras Commons sigue en 2/5] Aviación Haneda: el B+ frente a WSJ da 2/5 (falta imagen del suceso real, que no podemos usar). Opciones: (a) retrasar y hacer más 3D, (b) ajustar el criterio B+ cuando la competencia tenga imágenes del suceso que no podemos usar, (c) publicar con su OK explícito.
- Aviación v1.5: gancho y legibilidad aprobados; v1.6 en render.
  5. Commons bloqueado: el entorno «Predeterminado» tiene guardado un secreto de red para commons.wikimedia.org que no es válido (da 401 «Jwt is not in the form…»). Pedir a Christian que lo borre en la configuración del entorno (secretos de red). Sin eso no hay fotos libres del JAL516 (primer fotograma de Haneda).
- 28/12 20:57 · Commons: 401 (secreto inválido); en.wikipedia y Openverse, 429. Conseguido solo Mercator_1569.png (PD) para Explica, vía upload.wikimedia.org. Reintento programado para el 29/12 a las 08:00.
- 28/12 21:20 · Datos públicos a las 2 h 20 min de la primera tanda: los 6 vídeos están públicos con 0-1 vistas en el contador público (Explica 0, Aviación 0, HP 0, Archivos 0, Stickman M 0, CM Redsys 1). [INTERPRETACIÓN] El contador público de un vídeo recién publicado suele ir con retraso; la cifra fiable es la de Studio (tiempo real). Pedir capturas a Christian. Stickman publicó además ese día «Los cavernícolas NO vivían en cuevas…» (fuera de nuestro control de subidas).
- 28/12 ~21:30 · Verificación CM/HP recibida y repartida: en CM, 1 dato falso (la emergencia se declaró el mismo día, no «al día siguiente»), más varios matices, y 3 citas sin fuente primaria para cortar; todo con cortes y rótulos. En HP no hay datos falsos, pero sí 2 cambios legales obligatorios («presunta» en Careta y atribución/«parte de» en X.J.) y equilibrio (comparaciones previas negativas). Gemini: el vídeo por URL funciona con gemini-3.5-flash-lite; la búsqueda con Google da 429. Stickman: propuesta A=v6, B=v4.
  6. [RESUELTO: nota en la descripción, Christian 28/12] Aviación: el audio grabado da sexo femenino a la controladora, la sobrecargo jefe y la tripulante de L4, y no hay fuente (JTSB no lo dice). ¿Aceptarlo con nota en la descripción o regrabar en neutro (créditos de ElevenLabs)?
  7. Criterio del 90 % del panel simulado: hoy no pasa ninguno salvo Stickman (corregido); ni los vídeos ganadores de la competencia pasarían. Informar con honestidad; la regla la mantiene o ajusta Christian.
- 28/12 ~21:50 · Panel de 100 espectadores y verificación AV/AS/EX recibidos y repartidos. Explica: cifras de rutas mal calculadas (mezcla de elipsoide y esfera) → recalcular. Archivos: 3 frases grabadas falsas (Levítico 19,17; «Moisés en primera persona»; carta de 1878) → cortar o regrabar. Aviación: 1.740 m y 17:47:26.
- 28/12 ~21:40 · Christian: «El canal de Stickman puede ir ya preparando la tanda de 10 reels siguientes, pensados para aumentar las vistas de los anteriores. Mejor retención, más super hook de guión y mejor miniatura y mejor encuadre de tamaños en las miniaturas.» → Stickman produce los 10 hasta la voz (OK de voz pendiente). Portadas con el contenido clave en los 1080×1440 centrales (en la cuadrícula de IG se cortaba el banner superior).
- 28/12 · Christian decide sobre Haneda (voz con «la controladora/sobrecargo/tripulante» sin fuente): «Déjalo con una nota en la descripción». No se regraba; nota en la descripción y rótulos neutros.
- 28/12 ~21:45 · Christian se ausenta un par de horas: Operaciones supervisa todo (D-086).
- 28/12 ~22:00 · Stickman, tanda de 10 reels «LO QUE NO TE CONTARON» (PARTE 2): propuesta, portadas, feed y antes/después revisados. Feed en COLUMNAS (ciclo amarillo→azul→menta). Voz aprobada (D-085) para los n.º 1, 2, 3, 5, 6, 7 y 8, y para los 4, 9 y 10 con correcciones de veracidad (remate del Titanic falso, «investigación del Senado», San Nicolás, Grýla).
- 28/12 ~22:05 · Christian RECHAZA la serie «PARTE 2»: «Los 10 nuevos reels de Stickman deben ser temas completamente nuevos, mucho más virales… Auméntalo todo de calidad.» Anuladas las aprobaciones de voz anteriores. Stickman propone 20 temas nuevos con evidencia; investigación de temas virales en paralelo. Christian: «Cuando vuelva, quiero ver aquí los 10 reels de Stickman ya listos.» El chat de Stickman pide el OK de voz a Christian en persona en su chat.
- 28/12 ~22:10 · Diagnóstico de distribución (ESTUDIO/REVISIONES/2026-12-28_diagnostico_distribucion.md): 1) sin público de largos (los Shorts suman el 97-99 % de las vistas en Stickman, Aviación y Explica); 2) CTR bajo en largos (0,9-2,4 %); 3) el tema no encaja con el historial. Propone Shorts puente (requiere que Christian levante D-005 por canal) y CTR objetivo del 4-5 % (frente al 10 % de D-078): decisiones de Christian.
- 28/12 ~22:15 · Stickman, 10 reels nuevos: elegidos pingüino general, emús, plastilina, niños por correo, ratas que ríen, kétchup medicina, 7 rayos, guisantazos, plástico de burbujas y cuervos. Voz aprobada (por Operaciones) para 3, 4 y 9 tal cual, y para 1, 2, 5, 6 y 8 con correcciones de veracidad (rango del pingüino y remate inventado; ratas: la rata asustada, no el científico). Faltan los guiones de burbujas y cuervos. Stickman espera el sí de Christian en su chat para grabar.
- 28/12 ~22:20 · Panel final HP: NO PASA (clic 55 %, 30 s 91 %, 60 s 82 %); con correcciones, estimado 70/93/86 %. Sin caras no supera el 70-75 % de clic frente a un tablero donde todos usan la cara de Helena. Aplicadas en HP: miniatura «ADN: ¿BASTA?», título «Juicio por Helena Jubany: lo que su jersey NO puede probar» y gancho sin pausa.
- 28/12 ~22:30 · Reels Stickman: revisados los 10 guiones (v2 en Drive). Aprobados para voz por Operaciones si aplican las correcciones: pingüino (rango), emús (cita), plastilina («masa de modelar»), correo (centavos), guisantes, cuervos (máscara de cavernícola). Estudio de demanda (STICKMAN_TEMAS_VIRALES.md) cruzado; reservas: osito de peluche, perros del asador, palomas de Skinner. El chat de Stickman está bloqueado esperando una respuesta en su propio chat: falta el «sí» de Christian allí para grabar la voz.
- 28/12 ~22:05 · Panel Explica v4: NO PASA (clic 55 %, 30 s 91 %, 60 s 73 %). Correcciones enviadas: título «De Madrid a Tokio, lo más corto es por el círculo polar», hueco en el 0:34, aurora, regla en el 0:54 y transiciones del globo. Estocolmo: la geodésica pasa a 24,7 km, no a 5. Patrón: HP y Explica se quedan en un 55 % de clic → el umbral del 90 % es una decisión para Christian.
- 28/12 ~22:45 · Panel HP montaje v4: NO PASA (65/92/85 %). Fallos de veracidad mandados corregir: patio real con la fecha del hallazgo; «TESIS DE LA ACUSACIÓN» con siluetas. Panel Explica v6: NO PASA (60/92/83 %); correcciones para la v7, entre ellas un sello «1569» sobre un mapa que no es el de Mercator. CM: título PROPUESTO «Asaltaron una clínica por UN detenido. ¿Quién era?» (50). Explica: «roza Estocolmo» (4,7-25 km según los extremos). Patrón: sin caras el clic queda en 60-65 %; pregunta a Christian sobre el umbral del 90 %.
- 28/12 ~22:55 · Panel Archivos v5: NO PASA (85/94/88 %; payoff 76 %), el mejor de la tanda. Se mantiene el título vigente. Corrección obligatoria en el 8:35: «NO ARDIERON» → «¿ARDIERON? · S. Guil (2017)». HP v5: obligatorias resueltas; retoques menores enviados.
- 28/12 ~23:10 · Panel Explica v7: NO PASA (65/92/85 %; hasta el 5:28, 69 %). Paquete propuesto: P1 «De Madrid a Tokio, lo más corto es por el círculo polar» (comprobado: máx. 68,2-68,6° N). Panel Aviación v1.9: NO PASA (60/89/78 %). Obligatoria por respeto: bajar el choque y llevar la suscripción al 7:51 (autorizado por Operaciones; sustituye a la del 50 % de la v1.8). Corregido acabado/parallax.py para que funcione sin OpenCV. HP v6 listo para la voz.
- 28/12 ~23:35 · Panel Explica v8: la retención PASA (30 s 92 %, 60 s 92 %), el clic no (65 %); correcciones para la v9 enviadas. Panel CM v9: la retención PASA (94,7/94,7 %), el clic no (76 %); correcciones para la v10 (fuente del 7:25 solo si está comprobada). Aviación v2.0 en render. Pendiente decisión de Christian: el umbral del 90 % de clic.
- 29/12 ~00:35 · Explica: animática v10 CERRADA (ningún plano quieto >2,5 s). Espera el OK de Christian a la voz (~4.180 créditos) y al paquete P1. Aviación v2.0 terminada; espera la foto de Commons (08:00) para el panel. CM v10 en render: quitada la frase «puerta de salida» (fuente The Economist no comprobada).
- 29/12 ~01:05 · [DATO CHRISTIAN] «Sigue revisando cada vídeo y mejóralo en todo, me voy a dormir, sigue trabajando al máximo». Lanzados dos laboratorios de paquetes (HP+Explica; CM+Aviación+Archivos): maquetas locales y panel para subir el clic sin caras. Archivos v6.1 en render. Pendiente: Commons a las 08:00.
- 29/12 ~02:20 · Panel Archivos v6.1: con las frases (a)-(e) grabadas, clic 90 / 30 s 94 / 60 s 94 / payoff 89 % (el clic se queda en el umbral; hay que superarlo). Sin (a)-(e), el 30 s cae al 83 %, así que la regrabación es imprescindible. Aviación: confirmados en la JTSB los 379 a bordo, la megafonía inoperativa, los 10 min y «3 de 8». Resumen para Christian en REVISIONES/2026-12-29_RESUMEN_PARA_CHRISTIAN.md.
- 29/12 08:00 · Reintento de Commons: sigue bloqueado (commons 401 por el secreto de red inválido; en.wikipedia y Openverse 429). Aviación pasa al plan B (miniatura ventanilla «10 MINUTOS», RECREACIÓN). HP: el plan B queda como definitivo. Stickman Bayer y Explica Tissot: sin imagen.
- 29/12 09:30 · URGENTE para Christian: los enlaces de vidIQ de unas 25 piezas de Archivos (largos de Sábana, Judas, Papa, Biblia y Burgos; Shorts 3D) caducan entre el 30/12 y el 02/01. No se han renovado (D-080 prohíbe vidIQ). Hay que decidir si se renuevan o si basta con Drive. Revisión de Drive de las 08:20 UTC: nada nuevo. Aviación v2.2: miniatura A con fuego real y prompt de Gemini en la FICHA.
- 29/12 11:50 · La sesión Oficina 3D transmite una petición de Christian: un módulo Blender de «calidad cine» para planos de apoyo en los largos. Es un mensaje entre sesiones, no una aprobación: pendiente de que Christian lo confirme aquí. Límites: D-084 (Stickman solo 2D), 3D poco creíble en Aviación, rótulo RECREACIÓN.
- 29/12 ~12:00 · D-087 (cine 3D en todos los canales) en marcha. Los seis chats han entregado su lista de planos (Aviación PLANOS_3D.md, CM PLANOS_3D_v10.md, HP MONTAJE/LISTA_3D.md, Explica PLANOS_3D_CINE.md, Archivos PLANOS_BLENDER.md; Stickman, lista de fondos por reel, pendiente del formato). Todo pasado a Oficina 3D, que prepara el módulo en el repo. Límites de respeto: el choque de Haneda solo lejano; el hotel de Róterdam, fuera; patio y azotea de HP sobrios.
- 29/12 12:10 · Enlaces de vidIQ: renovar cuesta 0 créditos (comprobado por Explica, que ya renovó los suyos; caducan hacia el 05/01). Autorizado a Archivos, con prueba previa de coste 0. D-080 prohíbe gastar, no las acciones sin coste.
- 29/12 12:20 · Revisión de Drive: Explica renovó sus enlaces de vidIQ (COCINA, Lewisuchus, Starship, Dinosaurios S1, Tierra S1/S3; caducan el 05/01 12:00), en .txt «RENOVADO 29-12 · USAR ESTE». Stickman: guiones v3, portadas v2 y lista de fondos. Nada que incumpla normas. Pendiente urgente: largos de Archivos (enlaces hasta el 30/12), en espera del OK de Christian en su chat o de que los descargue.
- 29/12 12:56 · CM se queda sin disco (1,4 GB) para los planos 3D. Propone borrar los MP4 locales de proyectos ya publicados en YouTube (Lotería, Alcasec 1, Redsys: ~5,4 GB). PENDIENTE del OK de Christian. Stickman: el reel del pingüino 100 % Blender no se aprueba (parece de juguete); propuesta de vídeo real para lo vivo pendiente de Christian.
- 29/12 14:35 · Oficina 3D transmite (mensaje entre sesiones, no confirmado aquí) que Christian decidió que «los reels ya en marcha se quedan como están» (incluidos los de Stickman), y que Oficina no hará los fondos de los otros canales. Choca con lo que Christian dijo directamente a Stickman («nueva versión visual más profesional»). PENDIENTE: que Christian lo aclare. Mientras, Stickman sigue con lo que Christian le pidió en su chat. Bajadas 12 placas reales de Pixabay para Stickman (Drive, «Placas reales (Pixabay)»).
- 29/12 15:20 · Revisión de Drive: Oficina 3D ha subido a su carpeta (1_9GX…) un lote de reels y portadas de Oficina/Personal (oficina_35-43, IA1-IA6, D1-D4, K1-K4, F2/F5, C8 Hachiko…), menos de 7 MB cada uno. Es contenido de Oficina, fuera de los 6 canales de YouTube; no requiere ninguna acción de Operaciones. Nada urgente.
- 29/12 18:20 · Revisión de Drive: ORDEN_MUSE_programar_75_piezas_TikTok_IG_29-12.md (Oficina/Personal, @elputojager y @elputochriis): 2 al día, a las 11:00 y las 20:00, del 30/12 al 06/02; el 31/12 se salta (cumple la norma). Etiqueta IA activada. Hay C6 y C7 ya programadas a las 13:00. CM ha subido E1, E3 y E4 (3D) a Drive. Nada urgente.
- 29/12 21:05 · MEDICIÓN 24 h, primera tanda (vistas públicas): Stickman «10 tratamientos médicos» 73 · Explica asteroide 53 · Aviación «205 personas…» 41 · CM Redsys 11 · HP Valencia 0 · Archivos Ramsés-toro 0. Sin datos de Studio (impresiones y % de clics): hay que pedírselos a Christian para aplicar la regla de §5. Los Shorts del mismo periodo están entre 1.000 y 1.500 (Stickman, CM). Lectura [INTERPRETACIÓN]: los largos casi no reciben impresiones; esto confirma el diagnóstico de distribución del 28/12.
- 29/12 21:25 · Stickman ha subido a Drive los 10 reels (P01-P10, ~6 MB) y MAQUETA_FEED_T4. El feed queda ordenado por columnas de color y las portadas juegan al misterio. Pero el P01 sigue con pingüinos y guardias 3D de juguete y no usa las placas reales; el MP4 no tiene audio (falta la voz). Se lo he dicho a Stickman; manda el criterio de Christian en su chat. URGENTE: los enlaces de vidIQ de los largos de Archivos caducan el 30/12.

### 29/12 ~23:45 · Operaciones
- Stickman R2 en la cola de Muse: «01 · Cola de publicación › R2 · Reels de datos P01→P27», 1 al día del 09-01 al 04-02, ambos YouTube Shorts (13:00) e Instagram (20:00). Correcciones de Operaciones aplicadas: P11 IG (no «nadie lo denunció»), P20 («tres desastres en el mar»), P13 (memorias de un general). Ñ y tildes de las portadas comprobadas por Stickman (el error era del OCR).
- P01-P10: Stickman confirma con ffprobe h264+AAC en los 10. El P01 sin audio era un borrador fuera de la cola. Animales 3D en verticales: según Stickman, decisión directa de Christian en su chat («lo de las fotos reales es para los vídeos largos, no para contenido vertical») [DATO relayado, no confirmado aquí].
- Archivos Shapira: A5 y A3 v2 aprobados; A6 v2 aprobado con ajustes (basalto, sin brasas); render A4 v2 → A6 en curso (~5-6 h).
- Aviación Haneda: 3D cerrado (3 planos), v1 11:28 −14,6 LUFS; espera voz + OK de Christian.

### 30/12 21:25 · Operaciones · datos públicos ~48 h (vistas_canales.py)
- Primera tanda: Explica asteroide 119 (24 h: 53) · Stickman tratamientos 81 (73) · Aviación «205 personas» 57 (41) · CM Redsys 18 (11) · HP Valencia 1 (0) · Archivos Ramsés toro 0 (0) → posible incidencia de distribución en Archivos y HP: revisar en Studio.
- Nuevos públicos 30/12: CM «La MAFIA que hizo ESCONDERSE a una PRINCESA…» (2) y Stickman «Estuve 7 DÍAS SIN DORMIR…» (0). Shorts de Stickman: 1.243-1.572.
- [INTERPRETACIÓN] Los Shorts tienen alcance (~1-1,5 K), pero no llevan gente a los largos (<120). Mejora enviada a cada chat: Short de apoyo con «Vídeo relacionado» al largo y pregunta abierta.
- Drive: nueva ORDEN de Christian para Oficina (10 reels con la mecánica solución→problema para @elputochriis/@elputojager), en la carpeta del perfil personal. La lleva Oficina.
- Explica: 5 Shorts 3D revisados → NO pasan (sus largos no están publicados; figuras primitivas en S3/S6; fotograma 0 roto en S2/Atlántico).
- Archivos Shapira v7: imagen cerrada (10:13,5), rótulo «RECREACIÓN 3D» legible. Pendiente de Christian: frases (a)-(e) y enlaces de vidIQ (caducan 30/12).

### 31/12 21:25 · Operaciones · datos públicos (~72 h primera tanda)
- Explica asteroide 166 · Aviación «205 personas» 107 (de 57 a 107 en 24 h) · Stickman tratamientos 84 · CM Redsys 20 · CM princesa (30/12) 17 · HP Valencia 2 · Archivos Ramsés toro 0.
- Stickman: el largo «7 DÍAS SIN DORMIR» (30/12) sigue en 0 a las ~24 h → posible fallo de configuración, igual que el de Archivos. Hay que revisarlo en Studio. Ha salido un Short de Stickman el 31/12 («…GATITOS», 1.190), aunque la norma es no publicar ese día.
- Drive sin novedades en todo el día. Noticias 31/12: Aviación (A220, que ya existe → se propone rehacerlo como largo, decide Christian), Explica (Gaia DR4, IDEA) y Stickman (445 días). El desajuste de Jubany en el informe ya está corregido.

### 01/01 21:20 · Operaciones · datos públicos (~96 h primera tanda)
- Explica asteroide 304 (ayer 166): se acelera · Aviación «205 personas» 137 · Stickman tratamientos 84 · CM Redsys 27 · CM princesa 21 · HP Valencia 2 · Archivos toro 0.
- Stickman: largo «7 DÍAS SIN DORMIR» en 0 a las ~48 h con 2 Shorts del mismo tema (~2.470) → casi seguro fallo de configuración; que Christian lo revise en Studio. Nuevo Short 01/01 «17 horas sin dormir = conducir BORRACHO» (1.278).
- Drive sin novedades en todo el día. Noticias 01/01: CM (hacker DGT → IDEA, CM desaconseja producirlo) y Explica (cohete chino sobre Galicia → IDEA).
