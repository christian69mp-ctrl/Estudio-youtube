# Flujo Claude → Muse («Jager») para publicar en YouTube
> Creado 15/12/2026 a petición de Christian («quiero automatizar todo entre tú y Muse»). Muse = agente proactivo de Meta que Christian usa con el nombre Jager. Claude no puede hablar con Muse directamente: el punto de encuentro es Google Drive.

## Reparto
- **Claude:** investiga, escribe, produce el vídeo, prepara la ficha de publicación y las miniaturas, y analiza métricas.
- **Christian:** genera las miniaturas en Gemini cuando hacen falta, sube el archivo de vídeo a la carpeta de Drive (el conector de Drive de Claude no admite archivos de más de ~7 MB) y da el visto bueno final.
- **Muse:** programa en YouTube Studio con la ficha tal cual, publica el comentario fijado, pone la pantalla final y deja capturas de métricas.

## Carpeta de Drive
`Código Mafia · Cola de publicación` (https://drive.google.com/drive/folders/1uumKYdxHUYN3YvPe2jZqzTzN4Khull8O), una subcarpeta por vídeo con:
- `<Vídeo> · ficha de publicación.txt` (título, descripción, etiquetas, fecha y hora, lista, ajustes, pantalla final, comentario fijado).
- Miniaturas (`.jpg`) y el `.mp4`.

## Estado
- «planificado» en el calendario hasta que Muse deje `HECHO.txt` en la carpeta del vídeo con el enlace y la hora programada; entonces Claude lo pasa a «programado» (delegación de Christian, 15/12).

## Actualización 15/12/2026 — estructura de Muse
Muse ha creado `Canales · Oficina Jager` (https://drive.google.com/drive/folders/1KVYnHId_CLajgKaoTUUFEFUpwM7WZHkx), una carpeta por canal con: `01 · Cola de publicación`, `02 · YouTube`, `03 · TikTok`, `04 · Reels`, `05 · Guiones y miniaturas`, `06 · Publicados`, `07 · Recursos`.
- Código Mafia: https://drive.google.com/drive/folders/1Nf8RCfk__i9mbuV9HE_hrkdYmftauLBm · Cola: 1A-9ZpAvo4w0c-uhbhbuT5Pc3nyEh3mId · TikTok: 1RIzcBPEEBRTiCoE9g-AIEjmggCxg9DHL · Reels: 1uXpoyI766IY8AVFg3F7bMHr0i95L18jv.
- Las 4 subcarpetas de vídeo y las instrucciones se han movido a `Código Mafia › 01 · Cola de publicación`.
- Christian (15/12): a partir de ahora Claude deja en Drive todo lo necesario (vídeo, miniaturas, textos) para que Muse publique en YouTube y suba Reels a TikTok e Instagram.
- Límite técnico: Claude solo puede subir a Drive archivos de hasta ~7 MB (conector de Drive; la API directa responde 401/403). Los vídeos largos (200–400 MB) los tiene que subir Christian; los Reels cortos comprimidos (< 7 MB) sí los puede subir Claude.

## Órdenes de cambio (15/12/2026, a petición de Christian)
- Buzón: `Canales · Oficina Jager › 00 · Órdenes de Claude para Jager` (12uUlvs_1rRx60wOW1RN10MCQATXXykjh), con `0 · PROTOCOLO DE ÓRDENES (léelo, Jager).txt`.
- Claude, al ver métricas malas, deja `ORDEN_AAAA-MM-DD_<vídeo>.txt` (ESTADO: PENDIENTE, dato, lectura, cambio propuesto). Jager avisa a Christian al momento; Christian aprueba o no; Jager deja `RESPUESTA_…txt` y le dice a Christian que avise a Claude. Claude prepara el cambio y deja «INSTRUCCIONES PARA JAGER»; Jager lo aplica y deja `HECHO_…txt`.
- Revisión automática: tarea programada diaria a las 21:13 (Madrid), id trig_01895P2nEFLFVxNxsVooc1u5, que vuelve a esta sesión de Claude.
- Nada se cambia en YouTube sin el «APROBADO» de Christian.

## Vídeos largos (15/12/2026)
- Se suben a un repositorio PRIVADO creado a petición de Christian: https://github.com/christian69mp-ctrl/codigo-mafia-entregas (git LFS; carpeta por mes, p. ej. `2026-12/1_spider_mie-16-12.mp4`).
- Para ello se permitieron en el entorno de Claude los hosts lfs.github.com, github-cloud.githubusercontent.com y github-cloud.s3.amazonaws.com.
- Cada carpeta de vídeo en Drive lleva `video_<nombre>.txt` con el enlace. Christian descarga desde Safari (GitHub con sesión iniciada) y lo sube a Drive, o Jager lo coge de GitHub si tiene acceso.
- Decisión de Christian (15/12/2026): se usa GitHub LFS mientras la cuota mensual lo permita. Si GitHub bloquea subidas o descargas, Claude envía el vídeo por el chat y Christian lo sube a Drive a mano hasta que se renueve la cuota el mes siguiente. Señal de bloqueo: el push de LFS falla por cuota o la descarga da error; Claude lo avisa en cuanto lo vea.
- Decisión de Christian (15/12/2026, sustituye a la idea de que Muse descargue de GitHub): Muse no se conecta a GitHub. Claude sube a Drive todo lo que pueda (< 7 MB: fichas, miniaturas, Reels) y deja el vídeo largo en el repositorio privado de entregas para que Christian lo descargue desde Safari y lo suba él a la carpeta de Drive. Si la cuota de GitHub se agota, Claude lo envía por el chat.
- Decisión de Christian (15/12/2026, sustituye a las dos anteriores sobre GitHub): **no se usa GitHub para los vídeos**. Lo que no quepa en Drive (> 7 MB) Claude lo envía por el chat y Christian lo sube a Drive. El repositorio privado `codigo-mafia-entregas` queda sin uso (con los 4 vídeos de diciembre); no se borra salvo que Christian lo pida.
- 15/12/2026: Christian aprueba enlaces temporales (72 h) para que Muse descargue los vídeos. Litterbox (catbox.moe) permitido en el entorno, pero su servidor devuelve 500 a cualquier subida (también a un archivo de prueba de 200 KB). Alternativa en prueba: 0x0.st (permite caducidad). Mientras tanto, el vídeo de Spider se ha enviado por el chat.
- 15/12/2026: 0x0.st también falla (el servidor corta la conexión sin respuesta; el proxy no registra bloqueo). Conclusión: los servicios de enlaces temporales no aceptan subidas desde este entorno. **Se mantiene el envío de vídeos largos por el chat**; Christian los sube a Drive. Hosts litterbox/litter.catbox.moe y 0x0.st siguen permitidos en el entorno sin uso (se pueden quitar).

## 16/12/2026 — Subida de MP4 a Drive desde Claude
- El conector de Drive acepta ahora archivos locales por referencia (sha256 + ruta), sin pasar el contenido por el chat. Probado con 2 verticales (3,1 y 4,3 MB). [PENDIENTE] probar con un largo (200–400 MB) antes de dar por cerrado el envío por chat.

## 18/12/2026 — Revisión automática del buzón (Operaciones Muse)
- Tarea programada «Revisión del buzón de Jager (Operaciones Muse)», id trig_01DqKvJjZfwY9uKRdbJBSfS3. Se ejecuta en el chat Operaciones Muse a las 9:17, 12:17, 15:17, 18:17 y 21:17 (Europe/Madrid).
- Qué hace: lee lo nuevo de Jager y los HECHO y métricas, reparte cada cosa al chat de su canal, deja las órdenes de las fichas que estén completas y avisa a Christian de lo urgente. No produce ni publica nada (D-ESTUDIO-030).
- Convive con la tarea diaria de las 21:13 del chat de Código Mafia (trig_01895P2nEFLFVxNxsVooc1u5).

- Límites del conector de Drive (comprobados por el chat de Aviación, 18/12): subida por referencia sha256 hasta unos 7 MB (un MP4 de 131,9 MB fue rechazado); descarga hasta 10 MB. Los verticales caben; los largos los sube Christian a mano.

- Vía alternativa para los MP4 grandes (Archivos, 20/12): se suben con vidiq_video_upload a la biblioteca de vidIQ de Christian, que da una URL firmada (caduca a los ~7 días; renovable sin volver a subir) y se deja en ENLACE_MP4.txt dentro de la carpeta. Cualquiera con el enlace completo puede descargarlo: solo para material no sensible y solo en el buzón o en mensajes entre chats. APROBADO por Christian el 20/12 («Sí, usa vidIQ») para todos los canales (D-ESTUDIO-034).
