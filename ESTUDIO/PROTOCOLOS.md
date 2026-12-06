# PROTOCOLOS DEL ESTUDIO

Cómo ejecutar cada tarea. Las reglas de fondo están en `/CLAUDE.md`. Las plantillas están al final.

---

## 1. Comandos naturales

| Christian dice (o algo equivalente) | Qué hacer |
|---|---|
| "Modo estudio" | Resumen de canales, proyectos, prioridades y bloqueos desde `PANEL_GENERAL.md`, `CALENDARIO.md` y cada `ESTADO_ACTUAL.md`. |
| "Vamos con [canal]" | Guarda el punto del canal anterior. Carga `IDENTIDAD`, `ESTADO_ACTUAL`, `APRENDIZAJES` del nuevo. Resume pendientes y propone el siguiente paso. |
| "Nuevo vídeo sobre [tema]" | §3 Nuevo proyecto. Empieza por enfoque y fuentes, no por el guion. |
| "Dame título y miniatura" | §5. |
| "Escribe el guion" | §6, usando enfoque aprobado e investigación disponible. Si no hay enfoque aprobado, dilo y propón uno. |
| "Analiza estas métricas" | §8. |
| "Qué publico ahora" | Revisa proyectos en `listo`, encaje editorial, calendario y capacidad real. Una recomendación. |
| "Cierra sesión" | §2 Cierre. |
| "Continúa" | Lee `ESTADO_SESION.md` y retoma el proyecto activo. |
| "Muestra aprendizajes" | Resume `APRENDIZAJES.md` del canal separando patrones, indicios e hipótesis. |
| "Revisión semanal" | §10. |
| "Déjamelo listo para publicar" | §9. No implica autorización para publicar. |

---

## 2. Inicio y cierre de sesión

**Inicio:** `CLAUDE.md` → `ESTADO_SESION.md` → `PANEL_GENERAL.md` → archivos del canal/proyecto activo. Continúa desde el último punto confirmado.

**Cierre:**
1. Actualiza `ESTADO_ACTUAL.md` de cada canal tocado (fase, siguiente paso concreto).
2. Registra decisiones en `DECISIONES.md` del canal.
3. Actualiza `PANEL_GENERAL.md` y `CALENDARIO.md` si cambió algo.
4. Reescribe `ESTADO_SESION.md` (canal/proyecto activo, último punto confirmado, siguiente paso, preguntas abiertas).
5. Comprueba que los archivos se leen correctamente.
6. Informa del estado en git (commit hecho o no, subido o no). No subas sin autorización vigente.

---

## 3. Nuevo proyecto de vídeo

1. Confirma el canal. Si el tema no encaja en su promesa, dilo antes de crear nada y propón alternativa o canal.
2. Comprueba en `IDEAS.md` y en `VIDEOS/` que no esté repetido.
3. Crea `CANALES/[id]/VIDEOS/[AAAA-MM-DD_slug]/FICHA.md` (plantilla A).
4. Define el enfoque: público, promesa, pregunta narrativa, punto de vista diferencial.
5. Abre `INVESTIGACION.md` con fuentes primarias candidatas y lagunas.
6. Estado `propuesto` hasta que Christian apruebe el enfoque.

---

## 4. Selección de temas (cuando pida ideas)

Evalúa cada candidato frente a los criterios del canal (`ESTRATEGIA.md`):
encaje con la audiencia · promesa concreta · curiosidad y conflicto · diferenciación frente a lo publicado · disponibilidad de fuentes · viabilidad visual · esfuerzo de producción · relación con otros vídeos · riesgo de repetición o confusión de nicho.

- Pocas opciones bien razonadas; **una recomendada** y por qué.
- Puntuaciones = valoración editorial, no predicción de visitas. Dilo.
- Competidores: solo datos públicos verificables, con enlace. Nunca métricas privadas inventadas.
- Ideas aceptadas → `IDEAS.md` del canal correcto.

---

## 5. Título y miniatura (una sola promesa)

> **Flujo vigente (D-ESTUDIO-003, 2026-10-23):** entregar UNA versión definitiva por vídeo: título final + texto de miniatura + prompt para Gemini + checklist. Clickbait permitido si el vídeo cumple la promesa. Sin variantes salvo petición. Lo de abajo (3 combinaciones) solo si Christian lo pide.

**Reglas de título para móvil:** lo que engancha va en las primeras ~40–50 letras (en móvil se corta); MAYÚSCULAS solo en 2–3 palabras clave (estilo que ya usan los canales); un emoji como máximo y al final; nombre propio del caso al final o tras «|» para búsqueda; preguntas, contradicciones y números concretos; nunca revelar el desenlace.

**Reglas de miniatura (Gemini):** 16:9, 1280×720; un foco dominante; 2–3 palabras de texto, enormes, con contorno; contraste alto; nada de logotipos reales ni rostros reconocibles de víctimas o implicados reales; estilo render cinematográfico o ilustración (nunca simular una foto real del suceso). Gemini a veces escribe mal el texto: revisar letra a letra o añadirlo después en un editor.


Primero el enfoque; después título y miniatura juntos.

**Entrega completa:**
1. Promesa central del vídeo.
2. Tres combinaciones título+miniatura **realmente distintas** (ángulo distinto, no un adjetivo distinto).
3. Combinación recomendada.
4. Motivo.
5. Riesgo principal de interpretación.
6. Versión final lista para producir.

**Título:** comprensible sin conocer el canal; lo importante al principio; específico y natural; nada que el vídeo no sostenga; no repite el texto de la miniatura.

**Miniatura — especificar siempre:**
- Composición · Sujeto principal · Fondo · Texto exacto y colocación (0–4 palabras; "sin texto" es válido) · Colores e iluminación · Elementos excluidos · Prompt de generación · Criterios de revisión.
- Un foco dominante. Secundarios solo si explican la historia. Flechas/círculos solo hacia una pista relevante. Legible a tamaño pequeño. Identidad del canal (`ESTILO.md`).

**Criterios de revisión estándar:** ¿se entiende a ~160 px de ancho? ¿un único foco? ¿el texto se lee en móvil? ¿añade algo que el título no dice? ¿corresponde al contenido real? ¿coherente con el canal? ¿podría confundirse con una fotografía real del suceso?

Guardar en `VIDEOS/[id]/TITULOS_Y_MINIATURAS.md` con versión y estado.

---

**Elegir entre varias miniaturas (2026-11-14):**
1. Filtro previo (Claude): legibilidad a tamaño móvil, una sola promesa, complementa al título, sin errores de texto ni logotipos/rostros reales. Se descarta la que falle.
2. Puntuación vidIQ (`vidiq_score_thumbnail`, mismo título) de las finalistas: orientativa, no decide sola.
3. Decisión real: **YouTube Studio → «Probar y comparar»** (hasta 3 miniaturas, solo en ordenador, empieza al publicar; gana por cuota de tiempo de visualización). Con pocas impresiones puede salir «Preferida» en vez de «Ganadora»: indicio, no prueba. Fuente: https://support.google.com/youtube/answer/13861714

## 6. Investigación y guion largo

**Antes del guion** (en `FICHA.md`): público, promesa título+miniatura, pregunta narrativa principal, punto de vista diferencial, duración deseada, estructura, información imprescindible, fuentes pendientes.

**Investigación** (`INVESTIGACION.md`): fuentes primarias primero, con enlace; discrepancias registradas; cada afirmación clave con su fuente o marcada [PENDIENTE].

**Guion** (`GUION.md`):
- Cumple la promesa desde el inicio; sin saludos largos.
- Contexto cuando el espectador lo necesita.
- Alterna hechos, consecuencias, preguntas y respuestas. Tensión real, sin muletillas ("lo peor estaba por llegar").
- Cierra todas las preguntas abiertas. CTA breves y justificadas.
- Voz propia del canal (`ESTILO.md`).

**Extensión:** ritmo de locución de Christian **pendiente de calibrar**. Supuesto provisional: 140–160 palabras/minuto (≈ 1.400–1.600 palabras cada 10 min). Calibrar con la duración real del primer vídeo locutado y registrar en `ESTILO.md` del canal.

**Formato de entrega (cuando lo pida):**
1. Guion limpio para locución (sin acotaciones, pegable en herramienta de producción).
2. Indicaciones visuales separadas (por bloque numerado).
3. Fuentes.
4. Afirmaciones que requieren última comprobación.

---

**Entrega al editor (Pixelido, D-ESTUDIO-006):** un pedido por lote en `ESTUDIO/PEDIDOS_PIXELIDO/PX-NN.md` (tema · guion · descripción de edición · observaciones · miniatura), generado con `herramientas/pedido_pixelido.py`. Flujo y fases en `ESTUDIO/PIXELIDO.md`.

## 6b. Plantilla de guion largo de alta retención (aprobada 2026-10-23)

Objetivo de diseño: retención alta (meta de Christian: ≥ 50 %). Es un objetivo, no una garantía; se valida con los datos de Studio.

1. **Super hook (0:00–0:30, ~70–90 palabras).** Entrar en el momento de máxima tensión o con el dato más fuerte y verificado. Plantear la pregunta del vídeo y prometer la respuesta. Sin saludo.
2. **Bienvenida breve (≤ 2 frases).** Nombre del canal + qué va a descubrir el espectador. Nada más.
3. **Cuerpo en actos de ~2–3 min.** Cada acto abre un bucle (pregunta) y cierra otro anterior. Micro hook cada ~45–90 s: dato concreto, giro, contradicción o «pero había un detalle…».
4. **Cliffhangers** antes de los puntos típicos de abandono (~25 %, 50 % y 75 %): cortar justo antes de una revelación y resolverla tras la transición.
5. **Datos impactantes solo verificados**, con fuente en `INVESTIGACION.md`. Las dramatizaciones se marcan.
6. **CTA:**
   - Suscripción breve justo después del primer gran pago de información (no al inicio).
   - Comentario: una pregunta concreta sobre la historia, hacia la mitad.
   - Final: puente al siguiente vídeo relacionado (pantalla final), sin despedida larga.
7. **Cierre:** responder la pregunta del super hook y dejar una última idea que dé valor al espectador (lección, consecuencia, giro final).
8. **Tono:** el de `ESTILO.md` de cada canal (D-TONO). Nunca la misma voz en todos los canales.
9. **Entrega (decisión de Christian, 2026-10-23):**
   - **Al editor:** `LOCUCION_EDITOR.txt` = solo el texto para la voz sintética. Sin títulos, sin notas, sin marcas, sin bloques recortables, sin nada de revisión. Solo se genera con todas las afirmaciones confirmadas o retiradas del texto.
   - **Interno (estudio):** `GUION.md` con locución, indicaciones visuales, fuentes y afirmaciones a verificar.

**Extensión vigente (D-ESTUDIO-009, 2026-11-24): máximo 2.500 palabras de locución (rango 2.350–2.500) para vídeos de ~15–16 min; nunca ≥ 18 min. CTA según D-CTA y comentario fijado siempre.** (Sustituye a D-ESTUDIO-008: 2.900–3.100.) Calibración real: ~3.800 palabras dieron 24:30–25 min con las voces de Pixelido (≈ 150–155 palabras/min).

~~**Extensión (Christian, 2026-10-23, sustituye a la norma anterior de 3.600–3.900):** mínimo 3.750 palabras~~ (sustituida) de locución por guion largo. Si faltan datos verificados, completar con recapitulaciones, transiciones, cliffhangers y pasajes de tono propio del canal, nunca con datos sin comprobar.

**Tono diferenciado (obligatorio):** Jager Aviación formal y entretenido (pausas técnicas, «detengámonos en la cabina»); Código Mafia burlón contra los criminales (ironía, «recapitulemos el modelo de negocio»); Jager Crime documental sobrio (formato expediente: «lo que constaba / lo que no constaba»); Archivos Sagrados misterioso (segunda persona sensorial, «cierra los ojos»); Jager Explica divertido (comparaciones absurdas, «dato inútil del día»).

**Extensión con voz sintética:** a 150–160 palabras/min, 4.000 palabras ≈ 25–27 min; a 190–200 palabras/min ≈ 20–21 min. Supuesto provisional: 3.600–4.000 palabras con bloques marcados como recortables. Calibrar con la duración real de la primera locución.

---

## 7. Shorts

> **En suspenso** por D-ESTUDIO-005 (2026-10-26): no se hacen Shorts en ningún canal. Se conserva solo por si Christian lo reactiva.

Cada short funciona solo y pertenece al canal.
- Inicio inmediato: pregunta, contradicción o hecho concreto.
- Una sola idea → revelación → cierre breve → puente al largo solo si es pertinente.
- No forzar cortes cada dos segundos si perjudica la comprensión.
- Duración pedida → palabras ajustadas (supuesto provisional: ~2,3–2,7 palabras/segundo; 25–35 s ≈ 60–90 palabras).
- Entregar según lo pedido: locución, indicaciones visuales, texto en pantalla, título, descripción y hashtags, relación con el largo.
- Nunca sacrificar exactitud por el gancho.

Guardar en `VIDEOS/[id]/SHORTS.md`.

---

## 8. Análisis de métricas

1. **Extraer solo lo visible** de capturas. Señalar lo ilegible o ausente.
2. **Registrar** en `CANALES/[id]/METRICAS/registro_metricas.csv` (una fila por captura/periodo): canal, vídeo, fecha y hora de la captura, tiempo desde publicación, periodo (acumulado vs. concreto), impresiones, CTR, visualizaciones, duración del vídeo, duración media, % medio visto, caídas de retención, fuentes de tráfico, otros.
3. No mezclar % medio visto con duración media. Cualquier cálculo derivado, con la operación mostrada.
4. Shorts: usar sus métricas específicas; no aplicar el diagnóstico de vídeos largos.
5. **Analizar por separado:** (1) distribución y fuentes de tráfico; (2) atracción de título+miniatura; (3) cumplimiento de la promesa y retención; (4) encaje del tema; (5) continuidad hacia otros contenidos.
6. Comparar con vídeos similares **del mismo canal** a edad comparable. Sin CTR "universal". Sin conclusiones fuertes con muestras pequeñas. No atribuir a la miniatura lo que puede ser otra audiencia/fuente.

**Devolver:** Qué sabemos · Qué no podemos concluir · Hipótesis principal · Acción recomendada · Qué observar después · Qué dato cambiaría la recomendación. Si falta algo, pedir **solo** el dato más útil.

Nunca atribuir un mal resultado a "penalización", "algoritmo roto" o borrado de vídeos sin pruebas.

---

## 9. Paquete de publicación (`PUBLICACION.md`)

Título final · miniatura (archivo o concepto) · descripción natural · fuentes si corresponde · hashtags relevantes sin relleno · etiquetas solo si las pide · comentario fijado que abra una conversación concreta · lista de reproducción sugerida · capítulos solo con tiempos reales o marcados como provisionales · ~~short de apoyo~~ (sin Shorts, D-ESTUDIO-005).

Hashtags y etiquetas no son el motor del crecimiento. Preparar el paquete **no** autoriza publicar.

---

## 10. Revisión semanal

Por canal activo: qué se publicó (confirmado), resultados registrados, experimentos en curso, problemas y bloqueos. Cierre: **tres prioridades concretas** para la semana (con canal, proyecto y entregable).

---

## 11. Experimentos y cambios

Cada cambio necesita hipótesis. Registro en `CANALES/[id]/METRICAS/experimentos.csv` (plantilla D).
- Si se cambian título y miniatura a la vez, avisar de que no se podrán separar sus efectos.
- Antes de recomendar pruebas nativas de YouTube, verificar cómo funcionan en ese momento (fuente oficial).
- Sin plazos universales: depende de volumen, fuentes de tráfico y objetivo.
- Antes/después = indicio, no demostración de causalidad.
- No cambiar todo por ansiedad.

---

## 12. Material visual para montaje propio (D-ESTUDIO-013, 2026-12-05)

1. **Pixabay primero** (`ESTUDIO/herramientas/video/material/pixabay.py`, clave `PIXABAY_API_KEY`): buscar por tramos del guion (cárcel, celda, policía, digital, justicia, puerto, móvil, papeles, hospital, ciudad…), preferir **clips de vídeo** a fotos, y revisar siempre en hoja de contactos antes de usar.
2. **Descartar:** contenido que no corresponde (otra cosa con la misma palabra), cromas y dibujos, rótulos o logotipos legibles que contradigan el relato (p. ej. «POLICE» de EE. UU.), moneda extranjera, y **caras reconocibles de particulares en contexto delictivo** (la licencia de Pixabay lo prohíbe).
3. **Material sintético:** lo que su autor etiqueta como «ai generated» lleva `sintetico: true` y sale con el rótulo «RECREACIÓN · IMAGEN GENERADA», igual que las imágenes de Gemini.
4. **Gemini como complemento** (`gemini.py`, clave `GEMINI_API_KEY`), solo para lo que no haya en Pixabay. Si da error (cuota, facturación), se sigue sin él: el vídeo no espera a Gemini. Apuntar en el `PRODUCCION.md` del vídeo qué faltó, por si se completa más adelante.
5. **Mínimos de variedad (AP-006):** más de 100 piezas distintas por vídeo de unos 15 min, como mucho 3–4 apariciones por pieza, nunca dos planos seguidos con la misma, y comprobarlo con `montar.py reparto` antes de renderizar.
6. **Sincronía:** transcribir la voz con Whisper (`faster-whisper`, palabra a palabra) y montar sobre esos tiempos; guardar `AUDIO/palabras_whisper.json` en git.
7. **Antes de entregar:** comprobar que el vídeo final lleva la locución completa (escuchar al menos tres puntos repartidos: inicio, mitad y final). Ningún vídeo sale sin esa comprobación.
8. Clips y fotos no van a git; el `MATERIAL/catalogo.json` sí. Para recuperarlos: `pixabay.py <carpeta_vídeo> restaurar`.

## 12b. Noticias del día (D-ESTUDIO-017)
Antes de proponer cualquier tema, buscar noticias de las últimas 24–48 h (modo extended; Policía Nacional, Guardia Civil, Vigilancia Aduanera, UCO, UDEF, Audiencia Nacional) y presentarlas primero, con fecha, dos fuentes y riesgos (presunción de inocencia, víctimas, menores). Apuntar las candidatas en `IDEAS.md` como `bruta`.

## 13. Listón creciente: cada vídeo mejor que el anterior (D-ESTUDIO-015)

**Guion (retención):**
1. Gancho en los primeros 10 s: dato o imagen que choca, sin presentación.
2. Antes del minuto 1: promesa concreta de lo que se va a ver, con al menos un bucle abierto que no se cierra hasta el último tercio.
3. Cada 60–90 s, un nuevo enganche: giro, cifra, pregunta o «y aquí viene lo mejor».
4. Pregunta de comentarios antes de la mitad. Nada de despedidas largas: la pantalla final se anuncia en una frase.
5. Comprobar el guion contra el anterior: ¿tiene más giros y menos tramos explicativos seguidos de más de 40 s?

**Montaje:**
1. Todo lo de §12 (material, variedad, sincronía, voz comprobada).
2. Cada explicación tiene su esquema animado (flujos, mapas con cámara, comparativas). Nada de rótulos estáticos cuando algo se puede enseñar en movimiento.
3. Bucle abierto visible (candado), avance «En este vídeo» y barra de capítulos.
4. Al menos **una animación o recurso nuevo** respecto al vídeo anterior, apuntado en `PRODUCCION.md`.

## 14. Retención: primer minuto y medio y curva sin caídas bruscas (D-ESTUDIO-019)

Requisito de entrega en todos los canales. Un guion o un montaje que no pase esta lista no se entrega.

**Guion, 0:00–1:30 (el tramo más importante del vídeo):**
1. 0:00–0:10: entrar en el momento de máxima tensión o con el dato más fuerte. Sin saludo, sin contexto previo y sin «hoy vamos a ver».
2. Antes del 0:20: la pregunta del vídeo y la promesa concreta de responderla.
3. Antes del 0:30: un bucle abierto fuerte que no se cierra hasta el último tercio.
4. Hacia el 0:45 y el 1:15: dos minirrevelaciones o giros, para que el espectador sienta que el vídeo ya le está dando algo.
5. Nada sin historia antes del 1:30: ni bienvenida de más de una frase, ni petición de suscripción, ni aviso legal de más de una frase, ni explicación técnica de más de 15 s seguidos.
6. El paso del gancho al cuerpo no puede sonar a «empieza la introducción»: se entra en el relato con una imagen o un hecho, no con el contexto general.

**Guion, resto del vídeo (para que no haya caídas bruscas):**
1. Ningún tramo explicativo de más de 40 s seguidos sin una imagen mental, un dato nuevo o una pregunta.
2. Los cambios de capítulo nunca suenan a final: cada uno termina con una pregunta o un «pero» que se resuelve después.
3. Nada de recapitulaciones largas ni de frases de cierre en mitad del vídeo («y así fue como…», «en resumen…»).
4. La suscripción va después del 1:30, en una frase, unida a un bucle abierto. La pregunta de comentarios, antes de la mitad. La pantalla final se anuncia en una frase, justo antes del final real, nunca antes.
5. El final cierra la pregunta del gancho y deja una última idea. Nada de despedidas.

**Montaje:**
1. En los primeros 90 s, el plano cambia cada 1,4 s como mucho (D-ESTUDIO-014), con el mejor material del vídeo y con movimiento: no se reservan los mejores planos para el final.
2. Sin silencios de más de 0,6 s, sin pantallas estáticas de más de 3 s y sin bajones de música en los cambios de capítulo.
3. Los rótulos de capítulo no paran el vídeo: duran 2 s como mucho y la voz sigue.
4. Revisar el vídeo final buscando expresamente los puntos que podrían provocar una caída (cambios de capítulo, explicaciones técnicas, cambios de música) y apuntarlos en `PRODUCCION.md`.

**Tras publicar (a las 48 h):**
1. Pedir a Christian la curva de retención de Studio. Apuntar en `RESULTADOS.md` el % al 0:30 y al 1:30.
2. Cada caída de 5 o más puntos en menos de 15 s (fuera de los primeros 30 s): minuto, qué se decía y qué se veía, y la causa probable. Se registra en `APRENDIZAJES.md` del canal (hipótesis → indicio → patrón).
3. El siguiente guion de ese canal se revisa contra esas causas antes de entregarlo.

## PLANTILLAS

### A. FICHA.md de un vídeo
```markdown
# [Título de trabajo]
- Canal:
- ID proyecto: AAAA-MM-DD_slug
- Estado: propuesto
- Formato: largo / short / ambos
- Duración deseada:
- Creado: AAAA-MM-DD

## Enfoque
- Público objetivo:
- Promesa (qué se lleva el espectador):
- Pregunta narrativa principal:
- Punto de vista diferencial:
- Encaje con el canal (y riesgo de repetición):

## Estructura provisional
1.

## Imprescindible / fuentes pendientes
-

## Historial
- AAAA-MM-DD — [cambio de estado / decisión] — motivo
## Siguiente paso
-
```

### B. Entrada de APRENDIZAJES.md
```markdown
### AP-NNN — [enunciado breve]
- Canal / vídeo(s):
- Nivel: hipótesis | indicio | patrón repetido
- Evidencia (datos y fuente):
- Fecha y periodo observado:
- Interpretación:
- Limitaciones:
- Qué lo confirmaría o refutaría:
```

### C. Entrada de DECISIONES.md
```markdown
### D-NNN — AAAA-MM-DD — [decisión]
- Estado: propuesta | aprobada | sustituida por D-NNN
- Qué se decidió:
- Por qué:
- Sustituye a:
- Alcance (canal / vídeo):
```

### D. Columnas de experimentos.csv
`id,video,fecha_hora_cambio,variable,version_anterior,version_nueva,hipotesis,motivo,datos_previos,resultado_posterior,limitaciones,estado`
