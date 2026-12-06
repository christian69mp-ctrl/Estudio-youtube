# PRODUCCIÓN — Air New Zealand 901, monte Erebus (JA-I005)

Montaje propio por código, estilo «expediente de vuelo» de Jager Aviación (D-ESTUDIO-020). Iniciado 06/12/2026.

## Voz
- ElevenLabs, **Pepe García** (`7LgubCiTdepr3xQCpZtv`), eleven_v4, con etiquetas; 4 bloques (`AUDIO/bloque_1..4.txt`), 1 toma cada uno.
- Flujo `Nbt0PPD2PRmZZM6MfB1Y`. Generaciones: b1 `ao0BnKj2QChAq3qmMvg8` (223,4 s, sesión `PKJjYNrW0pti36dx15xk`), b2 `JIJREiFHSTD7HaXdbR5u` (187,4 s, `Rap5tMYpHKoObkURx5gM`), b3 `j53b1mtuc9OWzryHMiof` (224,3 s, `SFGh6PtStgtUGXIgop8g`), b4 `Xkme1JvmeLnfIieAoyRm` (199,0 s, `Ro8Mcjw8ydJzXv8SQ1Ca`).
- Total: 834 s (13:54) · **13.315 créditos**. Ritmo real de la voz: ≈ 165 palabras/min (más rápido que las 152 de Pixelido).
- **Bloqueo (06/12):** la descarga de los mp3 desde `elevenlabsusercontent.com` la rechaza el control de permisos de la sesión. Pendiente de que Christian la autorice. Las URL firmadas caducan: se vuelven a pedir con `creative_get_flow_run_status` (flujo y sesiones de arriba) y se guardan como `AUDIO/voz_1..4.mp3`.

## Material
- Pixabay por temas (`MATERIAL/catalogo.json`; clips y fotos no van a git; recuperar con `pixabay.py <carpeta> restaurar`). Descarga en curso.

## Código
- Estilo: `ESTUDIO/herramientas/video/montaje/estilo_ja.py` (carta aeronáutica animada, telemetría, altímetro, caja negra, barra de progreso de vuelo, capítulos con horizonte, informes, ficha del avión, dos rutas, navegación inercial, whiteout, vista de cabina, alarma que mira hacia abajo, espiral de descenso, reloj de la madrugada, balanza, suscripción y «PRÓXIMO VUELO»; transiciones por nubes, horizonte y blanco; gradación fría; golpe sin destello).
- Música y efectos: `audio_ja.py` (mi menor modal, cuerdas agudas, motores, chelo, piano; campanilla, bips, aviso genérico, aire, golpe grave).
- Escenas: `MONTAJE/escenas.py` · montaje: `MONTAJE/montar.py` (linea → reparto → video → audio → final).

## Siguiente paso
1. Descargar `voz_1..4.mp3` → Whisper (`AUDIO/palabras_whisper.json`) → `montar.py linea` y `reparto` (comprobar > 100 piezas, máx. 3 usos, ≥ 90 s).
2. Fotogramas de control, render, música y mezcla; voz comprobada en tres puntos.
3. Miniaturas A/B (D-MINI-JA) y `PUBLICACION.md`.
