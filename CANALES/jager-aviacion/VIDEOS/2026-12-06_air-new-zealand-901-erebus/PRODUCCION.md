# PRODUCCIÓN — Air New Zealand 901, monte Erebus (JA-I005)

Montaje propio por código, estilo «expediente de vuelo» de Jager Aviación (D-ESTUDIO-020). Iniciado 06/12/2026.

## Voz
- ElevenLabs, **Pepe García** (`7LgubCiTdepr3xQCpZtv`), eleven_v4, con etiquetas; 4 bloques (`AUDIO/bloque_1..4.txt`), 1 toma cada uno.
- Flujo `Nbt0PPD2PRmZZM6MfB1Y`. Generaciones: b1 `ao0BnKj2QChAq3qmMvg8` (223,4 s, sesión `PKJjYNrW0pti36dx15xk`), b2 `JIJREiFHSTD7HaXdbR5u` (187,4 s, `Rap5tMYpHKoObkURx5gM`), b3 `j53b1mtuc9OWzryHMiof` (224,3 s, `SFGh6PtStgtUGXIgop8g`), b4 `Xkme1JvmeLnfIieAoyRm` (199,0 s, `Ro8Mcjw8ydJzXv8SQ1Ca`).
- Total: 834 s (13:54) · **13.315 créditos**. Ritmo real de la voz: ≈ 165 palabras/min (más rápido que las 152 de Pixelido).
- Descarga autorizada por Christian (06/12). `AUDIO/voz_1..4.mp3` y `AUDIO/palabras_whisper.json` en git. Coincidencia voz-guion (Whisper): 96–99 % por bloque.

## Material
- Pixabay por temas (`MATERIAL/catalogo.json`; clips y fotos no van a git; recuperar con `pixabay.py <carpeta> restaurar`). Descarga en curso.

## Código
- Estilo: `ESTUDIO/herramientas/video/montaje/estilo_ja.py` (carta aeronáutica animada, telemetría, altímetro, caja negra, barra de progreso de vuelo, capítulos con horizonte, informes, ficha del avión, dos rutas, navegación inercial, whiteout, vista de cabina, alarma que mira hacia abajo, espiral de descenso, reloj de la madrugada, balanza, suscripción y «PRÓXIMO VUELO»; transiciones por nubes, horizonte y blanco; gradación fría; golpe sin destello).
- Música y efectos: `audio_ja.py` (mi menor modal, cuerdas agudas, motores, chelo, piano; campanilla, bips, aviso genérico, aire, golpe grave).
- Escenas: `MONTAJE/escenas.py` · montaje: `MONTAJE/montar.py` (linea → reparto → video → audio → final).

## Resultado (06/12/2026)
- Vídeo: `MONTAJE/SALIDA/erebus_montaje.mp4` (no va a git) · 14:16 · 1080p · **enviado a Christian**.
- 486 planos, 188 piezas distintas (Pixabay, revisadas en hoja de contactos: 282 descartadas en `MATERIAL/revision.json`), 0 planos > 2 s, 0 repeticiones seguidas, 0 reusos a < 90 s, máx. 3 usos.
- Voz comprobada en el vídeo final en tres puntos (1:00, 7:00, 13:00): dice lo que espera el guion, en su sitio.
- Suscripción en el 1:41 (después del 1:30, D-ESTUDIO-019). Capítulos: 1:50, 3:44, 5:22, 6:51, 9:04, 10:36, 11:33.

## Mejoras respecto al anterior (D-ESTUDIO-015) — primer vídeo con el estilo propio de Jager Aviación
Todo el paquete visual y sonoro es nuevo (D-ESTUDIO-020): cartas aeronáuticas con cámara, telemetría, caja negra, progreso de vuelo, informes, esquemas animados (inercial, whiteout, vista de cabina, alarma, espiral), transiciones por nubes/horizonte/blanco, música y efectos propios.

## Pendiente de mejorar (próximo vídeo del canal)
- Contornos de costa más detallados en las cartas (ahora esquemáticos).
- Revisión de material: el descargador sobrescribe el catálogo; los descartes van en `revision.json` (no tocar el catálogo a mano).
- Recreaciones propias (Gemini) cuando haya cuota: avión en vuelo bajo las nubes, cabina de los 70.

## Siguiente paso
1. Christian revisa el vídeo.
2. Miniaturas: Christian genera las imágenes con `MINIATURAS/PROMPT_GEMINI.txt`; revisión y, si hace falta, texto por código (`MONTAJE/miniaturas.py`).
3. Con su visto bueno: estado `listo` (reserva para enero de 2027). Fecha: la decide Christian.

## v2 (07/12/2026) — tras la valoración de Christian (AP-JA-001, D-MONTAJE-JA-2)
- Animación propia por código (`vuelo_ja.py`): avión de perfil (trirreactor de los 70, librea genérica) volando con paralaje sobre océano, mar de nubes y llanura de nieve bajo techo gris, con volcán y whiteout regulables; vista por el parabrisas con «rayos X» que dibujan el volcán escondido (3.794 m); cabina con horizonte artificial, altímetro, alerta de terreno y las alturas cantadas (500, 400, potencia); terminal ámbar de los 70 con la ruta y el cambio de madrugada; mapa en la mesa de casa trazado a lápiz (y tachado); ventanilla con fotos (obturador); palabras clave con golpe.
- Logo del canal (`MARCA/logo_piloto.png`, recortado del avatar): el piloto vuela su avión y «pasa página» en cada capítulo (transición `logo`, con pasada de avión en sonido) y remolca la pancarta «JAGER AVIACIÓN» en la bienvenida (1:41).
- Hook (0:00–0:31) plano a plano: vuelo bajo las nubes con fecha y datos → vista de cabina «PLANA / SEGURA» → rayos X del volcán → «NO LO VEN» → ventanilla con fotos → terminal con la ruta cambiada → «NADIE SE LO DIJO».
- 63 % del vídeo con animación a pantalla completa; el material real solo donde enseña lo que se dice (135 piezas visibles distintas, 0 repeticiones seguidas, 0 reusos a < 90 s, máx. 3 usos). El fondo tapado por animaciones ya no gasta material (MotorJA).
- Sonido nuevo: pasada de avión (Doppler), obturador, tecleo, motores bajo cada escena de vuelo, avisos en cabina.
- Render v2 terminado (07/12): `MONTAJE/SALIDA/erebus_montaje.mp4` (14:16, 1080p; la v1 queda como `erebus_montaje_v1.mp4`, fuera de git). Voz comprobada en el vídeo final en tres puntos (0:20, 7:00, 13:10): correcta y en su sitio. **Enviado a Christian.**
- Siguiente paso: valoración de Christian de la v2; miniaturas (Gemini); con su visto bueno, estado `listo` (reserva para enero de 2027).
- **07/12: v2 aprobada por Christian** → estado `listo`. Para los siguientes: D-MONTAJE-JA-3 (ninguna pantalla de código quieta más de 3–4 s).

## Vertical 01 para TikTok/Instagram (16/12/2026, chat Operaciones Muse)
- `VERTICAL/montar_vertical.py`: gancho 0–43,4 s («…acusó a la aerolínea de mentir») en 9:16, con título, subtítulos palabra a palabra (B612, palabra activa en ámbar) y cierre «¿Quién tenía razón?» → `VERTICAL/SALIDA/aviacion_01_erebus.mp4` (47 s, 4,3 MB; no va a git).
- Para renderizar solo el gancho se descargaron las piezas de Pixabay de ese tramo. Las fotos de Pixabay (`/get/`) dieron 429 de Cloudflare durante un rato. Dos piezas sin restaurar (px32975, px142647) se sustituyeron **solo en el vertical** por fotos de la Antártida del propio catálogo (pf17129…). El montaje largo no cambia.
- Ojo: `pixabay.py restaurar` borra la entrada del catálogo antes de bajar; si la descarga falla, el catálogo pierde la entrada. Se restauró desde git. Mejora pendiente: no tocar el catálogo hasta que la descarga termine bien.
- Drive: Jager Aviación › 01 · Cola de publicación › «1 · Erebus (vertical) · jue 17-12 19h» (MP4 + ficha). Propuesta: jue 17/12, TikTok 19:00 · IG 19:15. Pendiente del ok de Christian.
