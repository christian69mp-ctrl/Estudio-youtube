# GUÍA DE ESTILO DIFERENCIADA — HistoriasProhibidas (PROPUESTA)
> Estado: **propuesta, pendiente de aprobación de Christian** (16/12/2026). Mientras no se apruebe, no se produce ningún vídeo con montaje propio para este canal.
> Motivo: regla de Christian (16/12): los vídeos de este canal nunca pueden parecerse a los de otros canales, sobre todo a Código Mafia (D-ESTUDIO-020). `ESTILO.md` no definía montaje, voz nueva, tipografía ni música, y la miniatura D-MINI-JC comparte el amarillo y la «cara + 2 palabras» de Código Mafia (AP-004).

## Concepto: «El expediente»
Cada vídeo es un expediente de archivo que se abre: papel, hemeroteca, máquina de escribir, luz de flexo, grano de película. Casos cerrados o con sentencia, contados como reconstrucción documental, con las víctimas como personas y no como reclamo.

| | Código Mafia | **HistoriasProhibidas** |
|---|---|---|
| Temas | crimen organizado y narco de actualidad («cómo pillan a quien lo hace») | casos individuales: crímenes, desapariciones, la España rural; casos cerrados o con sentencia |
| Tono | burlón contra el criminal, noticiario | sobrio, cercano, pausado; «lo que consta / lo que no consta» |
| Estructura | operación policial paso a paso | una noche concreta → el antes → la investigación → el juicio → lo que sigue sin respuesta |
| Voz | Santiago (masculina, ritmo de informativo) | **femenina**, castellano de España, registro medio-grave, ~135–145 palabras/min |
| Paleta | negro, rojo, **amarillo** | negro carbón cálido `#141110`, papel `#E6DAC3`, ámbar sepia `#A97C45`, un solo acento **rojo lacre** `#7A1E1E`. **Nunca amarillo ni azul tecnológico** |
| Tipografía | Inter Black (palo seco) | **serif** para títulos (EB Garamond / Cormorant, peso fuerte) + **máquina de escribir** para datos (Special Elite / Courier Prime) |
| Mapas | satélite, cámara, rutas con partículas | **croquis a tinta sobre papel** (plano del pueblo o de la casa, trazo que se dibuja solo) |
| Datos en pantalla | fichas policiales, sellos, terminal | **rótulo tecleado** (lugar, fecha, hora, letra a letra con sonido de máquina) y **recortes de hemeroteca recreados** (sin cabeceras reales) |
| Bucle abierto | candado | **nota manuscrita en el margen** («¿Quién abrió la puerta?») que queda en una esquina hasta resolverse |
| Capítulos | barra de capítulos | **pestañas de carpeta de archivo** («Expediente · Parte II») |
| Transiciones | *whip* | fundido corto a negro, destello de proyector, paso de página |
| Gradación | contraste duro | cálida desaturada, grano 16 mm, viñeta suave |
| Música | tensión de noticiario | piano grave, cuerdas, drones lentos; sin percusión electrónica |
| Sonido | — | máquina de escribir, papel, reloj, viento, radio antigua (muy bajo) |
| Pantalla final | «SIGUIENTE CASO» | la carpeta se cierra y se abre la del siguiente expediente |

## Lo que no cambia (requisitos comunes)
- Ritmo y retención de D-ESTUDIO-014/019 y PROTOCOLOS §13–§14: cambio de plano ≤ 1,4 s en los primeros 90 s, nada sin historia antes del 1:30, suscripción después del 1:30 unida a un bucle abierto, sin silencios > 0,6 s. La calma se consigue con movimiento lento dentro del plano, no con planos largos.
- Material: Pixabay curado como base; Gemini solo como complemento y siempre con rótulo «RECREACIÓN · IMAGEN GENERADA». Nunca imágenes sintéticas presentadas como fotos del caso, ni rostros que imiten a personas reales.
- Variedad (AP-006), Whisper palabra a palabra, voz comprobada en tres puntos, verificación de croma y fotogramas.
- Duración: 15–16 min (D-ESTUDIO-009). Comentario fijado siempre.

## Código
Módulo propio `ESTUDIO/herramientas/video/montaje/estilo_hp.py` (como `estilo_ja.py` en Aviación), con rótulos, transiciones, croquis y pestañas propios. No se reutilizan `escenas.py`, rótulos ni plantillas de Código Mafia; solo el motor común (reparto anti-repetición, sincronía, render).

## Miniatura (ajuste de D-MINI-JC)
Se mantiene lo que ganó (Viuda Negra, España Maldita): rostro ficticio grande, escena española reconocible y frase de 2–3 palabras sobre secreto, mentira o silencio. Cambia:
- Sin amarillo y sin panel lateral (es de Código Mafia): texto en hueso/blanco roto con **una palabra en rojo lacre**, tipografía serif gruesa o de máquina, algo desgastada.
- Gradación sepia fría con grano, como foto de archivo.
- Rostro siempre ficticio y sin parecido con autores ni víctimas reales.

## Títulos
Nombre o apodo del caso + contradicción o pregunta (AP-001). Serie «LA ESPAÑA MALDITA» para los casos rurales. Mayúsculas en 2–3 palabras como mucho y un emoji como máximo (Código Mafia usa más).
