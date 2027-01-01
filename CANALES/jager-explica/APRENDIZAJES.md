# APRENDIZAJES — Jager Explica

Solo evidencias de este canal. Formato: plantilla B de `ESTUDIO/PROTOCOLOS.md`.
Niveles: hipótesis · indicio · patrón repetido.

## Patrones repetidos
(ninguno)

## Indicios
### AP-001 — Los hipotéticos funcionan mejor que las finanzas personales en shorts
- Canal / vídeo(s): ver `METRICAS/ANALISIS_PUBLICO_2026-10-23.md`
- Nivel: indicio
- Evidencia: Hipotéticos feb–abr: mediana mensual ~1.430–1.480; finanzas may–jun: medianas 103 y 38.
- Fecha y periodo observado: consulta 2026-10-23; vídeos desde su publicación hasta 2026-10-23 (vistas acumuladas).
- Interpretación: ver análisis.
- Limitaciones: Coincide con un periodo de menos actividad; no se puede separar tema y momento.
- Qué lo confirmaría o refutaría: Nuevos shorts hipotéticos al reactivar.

## Hipótesis por probar
(ninguna)

### AP-002 — 20/12/2026 — Largo de 22 min con miniatura de paisaje: CTR muy bajo y caída en el primer minuto
- Canal / vídeo: Anillos (yvmPei7E2Es), datos a 24 h.
- Nivel: indicio (un solo vídeo, 24 h).
- Evidencia: 978 impresiones, CTR 1,6 %, 27 % visto de media y la mitad se va antes del 1:00; 73 % de sugeridos.
- Interpretación: el problema principal es el paquete (título y miniatura). Las miniaturas eran composiciones con el anillo dibujado por código, con dos focos y texto de pregunta. El segundo problema es el arranque y la duración: el montaje de Pixelido mete contexto y una bienvenida antes del dato, y dura 22 minutos.
- Qué se aplica desde ahora: un solo objeto enorme y 2–3 palabras en la miniatura; título con la consecuencia concreta; el dato más raro y la promesa del final dentro de los primeros 30–60 s; vídeos de 6 a 9 minutos; pregunta para comentar a mitad.
- Qué lo confirmaría: Lewisuchus (20/12) con un CTR claramente más alto y menos caída en el 0:30 y el 1:00.

## AP-003 · 23/12/2026 · Volumen de los vídeos (fallo técnico propio)
- Evidencia: medido con ebur128, todos los vídeos del canal hechos con el motor propio estaban entre −30 y −33 LUFS (Lewisuchus, Tierra, Dinosaurios, COCINA, Shorts y vertical de Starship). La voz de ElevenLabs eleven_v4 llega a unos −32 LUFS y la mezcla no la normalizaba.
- Interpretación: unos 17 dB por debajo de la referencia habitual de YouTube (unos −14 LUFS). YouTube baja lo que está alto pero no sube lo que está bajo, y un vídeo que apenas se oye pierde retención.
- Corrección: MARCA/normalizar_audio.sh (loudnorm en dos pasadas, −14 LUFS y −1,5 dBTP, sin recodificar la imagen). Todo lo pendiente se ha resubido con «AUDIO OK». vshort.py y montar.py ya normalizan al exportar.
- Regla: medir el volumen (ebur128) de TODO MP4 antes de entregarlo.
- Nivel: patrón comprobado.

## AP-004 · 29/12/2026 · Asteroide (rdbKjmvePP0): 53 vistas públicas a las 24 h
- Canal / vídeo: «Un asteroide va a caer en España. Tienes 20 horas», publicado el 28/12 a las 18:00 UTC.
- Evidencia: 53 vistas públicas, 0 «me gusta» y 0 comentarios. Dato de Operaciones, comprobado por mí con la YouTube Data API el 29/12 a las 20:07 UTC (≈26 h).
- Nivel: indicio. Es un solo dato público y todavía no hay datos de Studio (impresiones, CTR, retención).
- Interpretación: **ninguna todavía.** No se compara con los largos anteriores, porque no tenemos sus vistas a las 24 h (Operaciones corrigió su primera comparación con «Anillos»).
- **≈ 48 h (30/12 a las 20:22 UTC, comprobado con la API):** 119 vistas públicas (53 a las 24 h), 0 «me gusta» y 0 comentarios.
  - En total acumulado ya supera a «Anillos» (yvmPei7E2Es): 78 vistas en 12 días.
  - No es una comparación en la misma ventana de tiempo, y siguen sin datos de Studio. Nivel: indicio.
  - [INTERPRETACIÓN de Operaciones] Lo que diferencia al asteroide es la promesa de consecuencia concreta para ti, en España. Para Aviones se mantiene esa promesa en el título.
  - El título propuesto, «De Madrid a Tokio, lo más corto es por el círculo polar», ya ancla en España. Está pendiente de Christian.
- **01/01/2027 a las 20:21 UTC (≈ 4 días, comprobado con la API):** 304 vistas, 2 «me gusta» y 0 comentarios. Antes: 53 a las 24 h, 119 a las 48 h y 166 el 31/12.
  - Es el único largo de la tanda que acelera al cuarto día.
  - [INTERPRETACIÓN de Operaciones] Apunta a tráfico de búsqueda o de sugeridos, pero sin datos de Studio no se puede confirmar. Nivel: indicio.
