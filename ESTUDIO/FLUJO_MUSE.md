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
