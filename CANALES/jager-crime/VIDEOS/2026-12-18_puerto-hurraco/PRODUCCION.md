# PRODUCCIÓN — Puerto Hurraco (plan de montaje)
Estado: plan hecho; montaje a la espera de la voz (ElevenLabs a 0 créditos).

## Voz
- Carmen (ElevenLabs, 8gK5gnQBZnJWm1ta8R8X), castellano grave y pausado; 4 bloques (`GUION.md`); ≈ 10.300 caracteres.
- Tras grabar: Whisper palabra a palabra → `AUDIO/palabras_whisper.json`; comprobar la voz en 3 puntos.

## Estilo (GUIA_ESTILO.md, módulo nuevo `estilo_hp.py`)
- Gradación sepia cálida con grano y viñeta; acento rojo lacre; serif + máquina de escribir.
- Recursos nuevos (no existen en el motor; se programan en `estilo_hp.py`):
  1. **Rótulo tecleado** (lugar/fecha, letra a letra, sonido de máquina).
  2. **Pestañas de archivo** para los capítulos (Partes I–V), ≤ 2 s, sin parar la voz.
  3. **Nota en el margen** (bucle abierto) que queda fija en una esquina y se tacha y completa al final.
  4. **Croquis a tinta** que se dibuja solo (fincas que lindan; ruta pueblo → sierra → Castuera).
  5. **Hoja «Lo que consta / Lo que no consta»** mecanografiada.
  6. **Recorte de prensa recreado** sin cabeceras reales.
  7. Cierre: carpeta que se cierra.
- Transiciones: fundido corto, destello de proyector, paso de página. Nada de *whip*, sellos, terminal ni candado (son de Código Mafia).

## Material (Pixabay, curado)
Tramos y búsquedas: aldea/campo extremeño al atardecer, callejón, dehesa, sierra de noche, linternas, escopeta/cartuchos (sin personas), casa quemada/humo, tribunal/mazo, prisión, psiquiátrico (pasillo vacío), carretera rural, Guardia Civil (solo de espaldas o vehículos, sin logotipos de otros países), televisores antiguos/cámaras de TV de los 90.
- Mínimos AP-006: > 100 piezas, ≤ 3–4 usos, nunca seguidas; plano ≤ 1,4 s en los primeros 90 s.
- Prohibido: caras reconocibles de particulares en contexto delictivo; sangre; cualquier imagen que se pueda tomar por las víctimas o los autores.

## Riesgos a revisar en el montaje
- Cambios de pestaña (no deben sonar a final), tramo del juicio (explicativo), cambio de música en el Bloque 4.

## Mejoras respecto al anterior
- Primer vídeo de montaje propio del canal: estilo nuevo completo (ver arriba).

## Hecho (18/12/2026)
- Voz: ElevenLabs eleven_v4, voz 8gK5gnQBZnJWm1ta8R8X (aparece como «Alma - Soothing & Warm»), 4 bloques, una toma cada uno: 1.087 + 1.409 + 1.415 + 1.125 = **5.036 créditos**; 11:41 de voz.
- Whisper palabra a palabra (`AUDIO/palabras_whisper.json`, 1.813 palabras).
- Material: 234 piezas de Pixabay descargadas, 89 descartadas en hojas de contacto (`MATERIAL/revision.json`: paisajes de otros países, coches de policía de EE. UU., textos legibles en otros idiomas, caras, dibujos/IA, cosas que no corresponden). **145 piezas distintas en 400 planos**, máximo 4 usos, nunca en planos seguidos, ningún plano de más de 2,4 s.
- Estilo nuevo completo: `ESTUDIO/herramientas/video/montaje/estilo_hp.py` (rótulo tecleado, pestañas de archivo, nota en el margen que se resuelve al final, croquis a tinta de las fincas y de la ruta sierra → Castuera, hojas «lo que consta / no consta», recorte recreado con el titular real de Servimedia, transiciones de proyector, negro y página, gradación sepia con grano y parpadeo). Música y efectos propios en `audio_hp.py` (fa menor, piano grave, cuerdas graves, máquina de escribir, página, proyector, pluma). Fuentes EB Garamond, Special Elite y Courier Prime (licencias en `fuentes/`).
- Render 20 min · vídeo final `MONTAJE/SALIDA/puerto_hurraco_montaje.mp4`, 12:03, 1080p, 285 MB.
- Verificación: voz comprobada con Whisper en 1:00, 6:00 y 11:00 (coincide con el guion); sin silencios > 0,6 s; fotogramas revisados.

## Pendiente de mejorar (siguiente vídeo)
- El pie rojo de las preguntas («DÉJALO EN LOS COMENTARIOS») se lee poco sobre fondo oscuro: subir tamaño o pasarlo a hueso con subrayado rojo.
- Faltan recursos propios de mapa real (solo croquis); valorar un croquis de España con el punto del caso.
