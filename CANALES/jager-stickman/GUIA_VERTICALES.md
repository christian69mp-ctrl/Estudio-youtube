# Jager Stickman — guía de verticales (Shorts de YouTube + Reels de IG; sin TikTok)

> Pasada por el chat de Jager Stickman el 16/12/2026. Desde D-ESTUDIO-027 los verticales los hace el chat Operaciones Muse y los largos, el chat de Stickman.

## Cola heredada (hecha por el chat de Stickman)
- Programados: 16, 17, 18, 19, 20, 21, 22 y 24/12, 28/12 y 1/01 (el 10 es «Sin dormir», el 1/01).
- **Huecos libres: 23/12, del 25 al 27/12 y del 29 al 31/12.**
- Drive: Jager Stickman › 02 · YouTube / 04 · Reels (MP4), con una ficha por vídeo en 01 · Cola de publicación. Las copias de 03 · TikTok no se usan.

## Formato
- 1080x1920, 37–40 s (siempre < 60 s), audio a −14 LUFS.
- Loop perfecto: la última frase se corta y enlaza con la primera; crossfade de la música en el punto de loop.

## Guion (100–115 palabras)
- Primer segundo: un dato imposible. Después, 3–4 datos en escalada, con humor y bromas de Jager.
- Pregunta para comentarios y frase final cortada que enlaza con el principio.
- Referencias (repo `christian69mp-ctrl/reino-peludos`, carpeta `jager-stickman/`): `guiones/guia_humor_retencion.md`, `guiones/shorts_nativos/n01…n10.txt`, `para_muse.md`, `para_muse_2.md`.

## Personaje
- Stickman vectorial animado por código (Python + pycairo). Nada de imágenes de IA.
- Pelo castaño con mechas rubias; camiseta negra «NATOS Y WAOR» #69; pantalón corto negro; zapatillas tipo Jordan.

## Voz
- ElevenLabs, «Manu Arias – Español Viral», voice_id `cfU714yVeokYQrpdyev5`, eleven_v4, una sola toma. Los tiempos por palabra se guardan en `guiones/shorts_nativos/_tiempos.json`.

## Producción (repo reino-peludos)
- Motor: `tools/shorts_nativos.py`. Mundo de 1920x1080 con cámara vertical por escena; cortes con punch-zoom, flash y whoosh; subtítulos palabra a palabra en y≈1230; stickers y tarjetas de comentario arriba.
- Un módulo por short: `tools/sn_<id>.py` (MUSIC, escenas, overlays, sfx). Pruebas: `python3 tools/shorts_nativos.py <id> --stills t1 t2…`. Render: `python3 tools/shorts_nativos.py <id>` → `salida/shorts/<id>.mp4`.
- Fondos y objetos: los módulos de los largos (jager.v3, v6, v7, v8, v9, v13). Música sintetizada por código, una por vídeo.

## Entrega
- MP4 de ~6,5 MB (x264 en dos pasadas, AAC 128k, +faststart).
- Ficha con horarios, título y descripción de YouTube, texto de IG con hashtags, vídeo largo como «Vídeo relacionado» y comentario fijado.

## Pendiente para producir desde aquí
- Adjuntar a esta sesión el repo `christian69mp-ctrl/reino-peludos` (motor y personaje). [PENDIENTE: confirmación de Christian al chat de Stickman.]

## Orden de Christian · 19/12/2026
«Los vídeos de stickman deben ser completamente animaciones usando al personaje, no debes hacer los vídeos como en los demás canales deben ser como todos los anteriores». Aplica a todo el contenido de Stickman: Shorts, Reels y largos. Nada de montaje de stock ni de estilo documental.
