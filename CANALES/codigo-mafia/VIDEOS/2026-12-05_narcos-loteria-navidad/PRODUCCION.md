# PRODUCCIÓN — Los narcos y la Lotería de Navidad (CM-I018)

Montaje propio por código (D-ESTUDIO-013/014), 05/12/2026.

- **Voz:** ElevenLabs, Santiago – Deep, Warm & Captivating (`E2QlXxgvzGjoBViEdH8g`), eleven_v4, con etiquetas de emoción (`LOCUCION_V4_TAGS.txt`). 4 bloques, 13:47 de voz, 13.894 créditos (flujo `SqpGSue8kxxtFAdWgFzI`). Archivos `AUDIO/voz_1..4.mp3` (en git).
- **Sincronía:** Whisper palabra a palabra → `AUDIO/palabras_whisper.json`. Comprobado en el vídeo final en 0:45, 7:00 y 13:10: la voz dice lo que espera el guion, con menos de 0,15 s de desfase.
- **Material:** 213 piezas de Pixabay (clips y fotos curados a mano en hojas de contactos; 32 genéricas reutilizadas de Alcasec mediante enlaces duros). Gemini: 429 (nivel gratuito, cuota 0), no se usó. Créditos completos en `CREDITOS.md`. Recuperación: `pixabay.py <carpeta> restaurar`.
- **Reglas del encargo, verificadas con `montar.py reparto`:** 497 planos, 213 piezas distintas, **0 planos de más de 2 s**, 0 repeticiones en planos seguidos, 0 reusos a menos de 90 s, máximo 3 usos por pieza. Logo en «Bienvenido a Código Mafia». Sin subtítulos incrustados.
- **Motor (mejoras de este vídeo):** `max_plano` (garantiza la duración máxima de plano, también al pegar cortes a palabra); reglas de reparto configurables; si un tema se agota, tira de temas afines y comodines antes de relajar reglas; nombre de salida por vídeo.
- **Gráficos:** mapas por caso, contadores de cifras, sellos, etiquetas legales cada vez que la voz habla de investigación o acusación, cartas del mecanismo, 7 capítulos, recapitulación, encuesta de comentarios y pantalla final.
- **Salida:** `MONTAJE/SALIDA/loteria_montaje.mp4` (14:09, 1080p; no va a git). Regenerar: `cd MONTAJE && python3 montar.py video && REHACER_MUSICA=1 python3 montar.py audio && python3 montar.py final`.

## Pendiente de mejorar (próximo vídeo)
- Las piezas «comodín» pueden caer fuera de tema: a las 10:50 sale una bandera de España mientras se habla del testigo. Revisar qué temas sirven de comodín.
- Un rollo de tickets (2:40) deja leer «Office Depot»: vetar marcas legibles en la curación.
