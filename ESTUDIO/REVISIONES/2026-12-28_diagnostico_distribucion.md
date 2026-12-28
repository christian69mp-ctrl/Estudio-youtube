# Diagnóstico de distribución de los vídeos largos · 6 canales de YouTube (28/12/2026)

Canal: Estudio | Proyecto: diagnóstico de distribución de los largos | Fase: análisis

> Encargo: entender por qué los largos casi no reciben visitas (en particular los 7 largos publicados el 28/12 a las 19:00, con 0-1 vistas públicas a las ~21:40) y qué cambiar. Solo con herramientas gratuitas. Sin vidIQ, sin ElevenLabs, sin Gemini, sin gasto.
> Etiquetas: **[HECHO]** = dato medido (API pública de YouTube Data v3 o páginas públicas, 28/12/2026 ~20:30-21:40 hora de Madrid) o dato de Studio ya registrado en el repo, o declaración oficial de YouTube con URL. **[DATO CHRISTIAN]** = cifras de Studio que pasó Christian (registradas en `CANALES/*/METRICAS/registro_metricas.csv` y `APRENDIZAJES.md`). **[INTERPRETACIÓN]** = lectura razonada. **[HIPÓTESIS]** = por comprobar.
> Límite de las fuentes: el entorno no deja abrir `support.google.com`, `blog.youtube` ni `ppc.land` (el DNS lo bloquea). Las declaraciones oficiales citadas abajo vienen de los resultados del buscador sobre esas páginas, no de haberlas leído enteras. Antes de citarlas fuera, conviene abrirlas.

---

## 0. Resumen en 10 líneas

1. **[HECHO]** En 4 de los 6 canales el público de largos prácticamente no existe: los Shorts suman el 99,2 % de las vistas de Stickman, el 99,3 % de Aviación y el 97,5 % de Explica. Archivos tiene 5 suscriptores.
2. **[HECHO]** Cuando hay datos de Studio, los largos recientes **sí reciben impresiones** (entre 690 y 2.700 en las primeras 24-34 h), pero con un **CTR del 0,9 % al 2,2 %**. YouTube los enseña y la gente no pulsa.
3. **[HECHO]** En CM, en las 2-6 primeras horas, un largo tenía entre 11 y 143 impresiones. Con eso, **0-1 vistas a las 2 h es lo normal en estos canales**: a las 2 h no se puede sacar ninguna conclusión.
4. **[INTERPRETACIÓN]** Las 3 causas más probables son: (a) no hay audiencia semilla de largos (los suscriptores vinieron por Shorts, o hay muy pocos); (b) el empaquetado no gana el clic ante público frío (CTR histórico del 1-2 %); (c) en varios canales el tema o el formato del largo no coincide con lo que trajo a la audiencia.
5. **[HECHO, oficial]** YouTube separa las recomendaciones de Shorts y de largos. Ver Shorts no hace que te recomienden los largos del mismo canal. Un público de Shorts no es una base de lanzamiento para los largos.
6. **[HECHO, oficial]** «Probar y comparar» elige al ganador por **cuota de tiempo de visualización**, no por CTR. Además, YouTube no reparte un vídeo cuando se publica, sino que «tira» de él para cada espectador según su historial y su satisfacción.
7. **El único canal con audiencia de largos propia es CM.** Sus largos superan a sus Shorts (2.798 de media frente a 929) y sus dos grandes éxitos vinieron de Explorar con un CTR del 5,6-8,4 %.
8. Cambios de mayor impacto: un largo cada 7-14 días por canal y temas del mismo hilo que los éxitos; empaquetado probado antes de publicar; cada Short como puente explícito a un largo concreto (enlace «Vídeo relacionado»); no publicar 2 largos el mismo día en un canal; juzgar a las 24-48 h en Studio y nunca por el contador público a las 2 h.
9. Los objetivos de D-ESTUDIO-078 (CTR ≥ 10 % a 24 h) no se apoyan en ningún dato del estudio: el mejor CTR medido es un 11,7 % con 274 impresiones (Sito) y los éxitos rondan el 5,6-8,4 %. Propongo como meta realista para los próximos un **CTR ≥ 4-5 % con más de 1.000 impresiones**.
10. Lo primero que tiene que mirar Christian en Studio el 29-30/12 se detalla en el §4.

---

## 1. Datos por canal (historial público completo, API de YouTube, 28/12/2026)

Método: lista completa de subidas públicas por la API (`playlistItems` + `videos`). Se ha marcado como Short lo que aparece en la pestaña /shorts del canal o dura 60 s o menos. Son vistas públicas acumuladas, así que los vídeos más antiguos han tenido más tiempo. **[HECHO]**

| Canal | Subs | Creado | Shorts (n · media · mediana) | Largos (n · media · mediana) | % de vistas en Shorts |
|---|---|---|---|---|---|
| Jager Stickman | 31 | 01/12/2026 | 14 · 1.383 · 1.397 | 9 · 18 · 11 | 99,2 % |
| JagerAviación | 1.140 | 25/07/2025 | 75 · 7.924 · 3.464 | 19 · 206 · 43 | 99,3 % |
| Código Mafia | 461 | 14/03/2026 | 18 · 929 · 1.004 | 26 · 2.798 · 413 | 18,7 % |
| Historias Prohibidas | 193 | 26/07/2025 | 21 · 853 · 867 | 18 · 852 · 234 | 53,9 % |
| Archivos Sagrados | 5 | 26/07/2025 | 1 · 188 | 5 · 83 · 8 | 31 % |
| JagerExplica | 76 | 25/07/2025 | 38 · 933 · 1.269 | 9 · 102 · 76 | 97,5 % |

Comprobación técnica de los largos del 28/12 **[HECHO, API]**: los 7 son públicos, `madeForKids = false`, sin restricción de edad (`contentRating` vacío), sin bloqueo por región, en español, con descripción (de 1.000 a 3.600 caracteres) y etiquetas. **No hay ningún bloqueo técnico visible desde fuera.** Releídos a las 21:37 (2 h 37 min después): 0 vistas públicas en 6 de ellos y 1 en el de CM.

### 1.1 Jager Stickman
- **[HECHO]** Los 14 Shorts tienen entre 1.230 y 1.523 vistas, un rango muy estrecho. Los 9 largos, entre 0 y 85. Desde el 16/12 sale un Short cada día a las 12:00 y, además, 6 largos en 10 días. **El 28/12 salieron 2 largos en el mismo minuto** (Tratamientos y Cavernícolas), aunque D-ESTUDIO-078 dice «uno por canal».
- **[HECHO]** Anomalía: el largo «En 1950 regalaban URANIO…» (18/12) tiene **0 vistas en 10 días**, mientras que el Short del mismo tema (21/12) tiene 1.308.
- **[INTERPRETACIÓN]** Que los Shorts se queden todos en torno a 1.400 vistas apunta a que superan la prueba inicial del feed de Shorts pero no se amplían. Los 31 suscriptores llegaron, como mucho, por Shorts: no hay audiencia de largos. Los largos dependen del 100 % de público frío y no tienen todavía ninguna señal de satisfacción.

### 1.2 JagerAviación
- **[HECHO]** Los largos que funcionaron son casos-película de 45-50 min con un personaje o suceso famoso: Helios 522 (1.972 vistas), 9525/Germanwings (655) y Andes (351), entre junio y julio de 2026. Desde agosto, ningún largo pasa de 136. Los recientes, de 6-24 min: JAL123 84, Spanair 94, Ruidos 136, easyJet 4.
- **[HECHO]** El público llegó con Shorts virales genéricos de curiosidad o miedo en mayúsculas y con emoji, publicados de marzo a julio: 65 K, 47 K, 27 K… Desde agosto los Shorts bajan a 1-2 K.
- **[DATO CHRISTIAN / Studio]** JAL123: CTR del 2,4 % a 11 h. Ruidos: 690 impresiones, CTR del 2,2 %, 19 % visto de media y 67 % desde Explorar a las 24 h.
- **[INTERPRETACIÓN]** Los 1.140 suscriptores son sobre todo de Shorts («¿qué pasa si…?»), y en YouTube ese historial no alimenta los largos (§2). YouTube sí enseña los largos (Explorar) a gente nueva, pero el CTR del 2 % no deja ampliar.

### 1.3 Código Mafia (el canal sano en largos)
- **[HECHO]** Éxitos: «El POLICÍA ANTIDROGAS que PROTEGÍA a los NARCOS» 27.210 · «Alcasec, detenido en la cárcel» 15.163 · «LADO OSCURO de Telegram» 11.856 · «BÚNKER DIGITAL del mayor estafador» 5.514 · «'Ndrangheta» 3.310 · «Cripto en Marbella» 2.704.
- **[HECHO]** Del 13/12 al 26/12, 9 largos: 15, 24, 34, 57, 80, 87, 95, 96… Mediana 68,5. En diciembre se han publicado **12 largos en 25 días**, algunos de 3-4 min (Camorra 3:29, Narcopuertos 3:56).
- **[DATO CHRISTIAN]** Alcasec: Explorar 89,6 %, CTR 5,8 %, 74 % a los 30 s. 'Ndrangheta: CTR 6,5-8,4 %. Los que fallan: Trojan (CTR 0,5 %) y estafas (1,3 %). En las primeras horas: 11 impresiones a 6 h (Narcopuertos) y 143 a 2 h (Vulchan).
- **[INTERPRETACIÓN]** Lo que funciona aquí es la actualidad con un personaje conocido o una contradicción (policía/narco, hacker/cárcel), y el tema digital (Telegram, búnker digital). Lo que falla son las notas de prensa de operaciones («19 DETENIDOS», «107 DETENIDOS»). Redsys (28/12) toca el tema digital, que encaja con los éxitos, pero el canal llega tras 2 semanas de largos con pocas vistas.

### 1.4 Historias Prohibidas
- **[HECHO]** Éxitos: «La VIUDA NEGRA de VALENCIA» 8.570 (dic. 2025) y «LA ESPAÑA MALDITA» 3.175. Después: entre 31 y 555. Últimos: viuda de la CAM 32, Baraja 57 y Urquijo 31. Ritmo de 1 largo cada 3-4 semanas.
- **[DATO CHRISTIAN / Studio]** Urquijo: unas 1.200 impresiones, CTR 0,9 %, 21 % visto, 94 % desde sugeridos. Viuda de la CAM: 254 impresiones, CTR del 1,6-3,1 %.
- **[INTERPRETACIÓN]** YouTube sí lo enseña (sugeridos), pero no lo pulsan. El caso del 28/12 (Valencia, de actualidad) encaja con el mayor éxito del canal. El título publicado, «Asesinado en VALENCIA por DEFENDER a una desconocida», **no coincide** con el del control de subidas («Se metió a defender a una desconocida… y no volvió»): hay que comprobar cuál es el bueno y que la miniatura sea la aprobada.

### 1.5 Archivos Sagrados
- **[HECHO]** 5 suscriptores y 6 vídeos. Los que funcionaron: Rapto 189 y «Objeto más sagrado» (Arca) 214. Los que no: Gigantes 8 y Piedra 5. El 28/12 cambia de tema a Egiptología (Ramsés II y el toro Apis).
- **[INTERPRETACIÓN]** No hay audiencia y el canal no tiene todavía una «identidad de tema» para el sistema. El tema egipcio se aleja de lo que funcionó (profecía y objeto bíblico famoso).

### 1.6 JagerExplica
- **[HECHO]** De marzo a mayo, Shorts de «¿y si…?» y del fin del mundo (1,3-2,3 K cada uno). En mayo-junio, Shorts de finanzas personales (4-472). Después, **6 meses sin publicar** (de junio a diciembre) y 3 largos (Latín 244, Anillos 76, Asteroide 0).
- **[DATO CHRISTIAN]** Latín: 2.700 impresiones a 34 h y un **CTR del 1,1 %** (68 % sugeridos). Anillos: 978 impresiones, CTR del 1,6 % y la mitad se va antes del 1:00.
- **[INTERPRETACIÓN]** El tema «¿y si…?» de los largos sí encaja con los Shorts que funcionaron, pero ese público es de Shorts. Tras medio año parado, el canal no tiene espectadores habituales de largos.

### 1.7 Patrón común
- **[HECHO]** Siempre que hay datos de Studio, el arranque de un largo es de entre 250 y 2.700 impresiones en 24-48 h, con un CTR del 0,5-2,4 % (salvo CM en sus éxitos, con un 5,6-8,4 %).
- **[INTERPRETACIÓN]** El problema no es que YouTube «no los distribuya»: los distribuye un poco, y el resultado (clic y retención) no justifica ampliar. Con un 2 % de CTR, 100 impresiones dan unas 2 vistas.

---

## 2. Qué dice YouTube oficialmente (fuentes)

> Las URL son oficiales. El contenido viene de los fragmentos que devolvió el buscador, porque el entorno no deja abrir esos dominios. Lo que no sea de YouTube va marcado aparte.

1. **El sistema «tira», no «empuja».** Publicar un vídeo no lo envía a ninguna audiencia: el sistema busca, para cada espectador, lo que es probable que vea y que le satisfaga. Lo dijo Todd Beaupré, director sénior de Growth & Discovery, en su conversación con Rene Ritchie; la fuente es un resumen de ppc.land con transcripción automática, así que hay que verificar las citas: https://ppc.land/subscribers-skip-90-of-uploads-in-their-feed-youtube-director-says/ — En el mismo resumen: los suscriptores ignoran la mayoría de lo que aparece en su feed, y los sugeridos pesan más que el feed de suscripciones como fuente de tráfico.
2. **Satisfacción, no solo tiempo de visualización.** YouTube mide la satisfacción con encuestas a los espectadores (de 1 a 5 estrellas; solo los vídeos de 4-5 cuentan como «tiempo de visualización valorado») y con señales como «No me interesa», además del CTR y el tiempo. Fuentes: https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/ · https://support.google.com/youtube/answer/16089387 · https://www.youtube.com/howyoutubeworks/recommendations/
3. **Shorts y largos son sistemas separados.** En el blog oficial «Debunking common myths about YouTube Shorts» (06/05/2025), YouTube dice que tiene sistemas de recomendación distintos para cada formato y que no ha visto que los Shorts perjudiquen a los largos: https://blog.youtube/creator-and-artist-stories/debunking-common-myths-about-youtube-shorts/ — En el Q&A de 2023 añadió que el historial de Shorts no se usa para recomendar largos: https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/ (prensa, no oficial). En la Ayuda, «Good to know about recommendations»: alguien que ve tus largos puede ver tus Shorts, pero «depende del espectador» pasar de un formato a otro: https://support.google.com/youtube/answer/16559651
   - **Consecuencia [INTERPRETACIÓN]:** los Shorts no castigan a los largos, pero **tampoco les dan público**. Un canal con 1.140 suscriptores de Shorts arranca sus largos como si fuera un canal nuevo.
   - No oficial y a tomar con cautela: según ytgrowth.io, un estudio académico de 2024 con 250 canales grandes registra una caída de los largos tras empezar con Shorts. No he podido comprobar el estudio original (https://ytgrowth.io/blog/shorts-vs-long-form). Metricool encuentra que los canales con más de 35 Shorts al mes tienen menos vistas en sus largos, pero es una correlación (https://metricool.com/mistakes-on-youtube/).
4. **CTR e impresiones (Ayuda).** El CTR depende del tipo de contenido, de la audiencia y del lugar donde se muestra la impresión. Solo debe compararse cuando hay muchas impresiones, y los datos aparecen en Studio a las pocas horas: https://support.google.com/youtube/answer/7628154 · https://support.google.com/youtube/answer/16767369 · https://support.google.com/youtube/answer/9314486
   - **[INTERPRETACIÓN]** Es normal que el CTR baje cuando un vídeo pasa de los suscriptores a Explorar. Un CTR alto con pocas impresiones (el 11,7 % de Sito con 274) no se puede comparar con un 5,6 % sobre 27.500 impresiones (Alcasec).
5. **«Probar y comparar».** Hasta 3 títulos, miniaturas o combinaciones. **El ganador es el que logra más cuota de tiempo de visualización**, no más CTR. Si no hay diferencia clara, se queda la primera: https://support.google.com/youtube/answer/16391400 · https://support.google.com/youtube/answer/13861714
   - **[INTERPRETACIÓN]** Con 100-300 impresiones diarias la prueba casi nunca llega a «Ganador». No sustituye a probar el empaquetado antes de publicar.
6. **Del Short al largo.** Cada Short puede llevar un «Vídeo relacionado» de tu canal, que aparece como enlace bajo el nombre del canal (Studio → Contenido → Short → Vídeo relacionado): https://support.google.com/youtube/answer/14075157 — Además, la guía oficial de tráfico de vídeos relacionados recomienda que el largo **empiece con el mismo tema, pregunta o gancho que prometía el Short**: https://blog.youtube/creator-and-artist-stories/youtube-related-videos-traffic-guide/
7. **Audiencia (Studio → Analytics → Audiencia).** Espectadores nuevos, ocasionales (de 1 a 5 de los últimos 12 meses) y habituales (6 o más). Desde julio de 2025 sustituye a «espectadores recurrentes». Los segmentos no afectan al alcance: https://support.google.com/youtube/answer/10246996 · https://support.google.com/youtube/answer/13615784 · https://support.google.com/youtube/answer/9314416
8. **Hora y frecuencia.** No he encontrado una declaración oficial primaria. Según fuentes secundarias, Creator Insider ha dicho que la hora de subida importa poco a largo plazo frente a la respuesta del público (https://uppbeat.io/blog/creator-questions/when-is-the-best-time-to-post-your-videos). El estudio de frecuencia de vidIQ es de un tercero y solo se cita como contexto, sin usar la herramienta: https://vidiq.com/blog/post/How-Often-Post-on-Youtube/ **[PENDIENTE de fuente oficial]**.
9. **«Audiencia semilla».** YouTube no publica un mecanismo con ese nombre. **[INTERPRETACIÓN]** Por el punto 1, en las primeras horas el vídeo se recomienda sobre todo a quien ya ve largos del canal o del tema (suscripciones, notificaciones, Inicio de espectadores habituales). Si esa base no existe, las primeras horas son casi vacías, y el vídeo depende de que el sistema lo pruebe en Explorar y sugeridos con público frío, que es más lento.

---

## 3. Hipótesis priorizadas: por qué los largos del 28/12 tienen casi 0 vistas a las 2 h

| # | Hipótesis | Peso | Por qué [evidencia] | Comprobación en Studio |
|---|---|---|---|---|
| H1 | **A las 2 h es pronto: es el arranque normal de estos canales**, y el contador público, además, puede ir con retraso | Muy alta | [HECHO] Los largos de CM tenían 11 impresiones a 6 h (Narcopuertos) y 143 a 2 h (Vulchan). Con un CTR del 2 % eso da 0-3 vistas. | Studio → Contenido → vídeo → **Analytics → Alcance**: «Impresiones» y «Porcentaje de clics de las impresiones» a 24 h y a 48 h. Tarjeta «Tiempo real» (48 h): si marca vistas que el contador público no muestra, era retraso. |
| H2 | **No hay audiencia de largos (público de Shorts o casi sin suscriptores)** | Muy alta en Stickman, Aviación, Explica y Archivos; media en HP; baja en CM | [HECHO] Entre el 97 % y el 99 % de las vistas son de Shorts en 3 canales; Archivos tiene 5 suscriptores. YouTube separa los sistemas de recomendación de Shorts y largos (§2.3). | Analytics del canal → **Audiencia**: espectadores **nuevos / ocasionales / habituales** de los últimos 90 días. Analytics → **Contenido** → «Vídeos» frente a «Shorts»: vistas y **suscriptores obtenidos** por tipo. **Modo avanzado** → Tipo de contenido × «Suscriptores obtenidos» (365 días). En el largo: **Alcance → Fuentes de tráfico**, filas «Feed de suscripciones» y «Notificaciones»: si están casi a 0, se confirma. |
| H3 | **El empaquetado no gana el clic ante público frío** | Alta | [DATO CHRISTIAN] CTR del 0,9-2,4 % en Urquijo, JAL123, Ruidos, Latín y Anillos con 690-2.700 impresiones. | En el largo → **Alcance**: CTR con 500 impresiones o más. Por debajo del 3 % con más de 1.000 impresiones = problema de empaquetado. Después, **Probar y comparar** (en la ficha del vídeo): «cuota de tiempo de visualización» de A frente a B y si dice «Ganador» o «Preferido». |
| H4 | **El tema o el formato no encaja con el historial del canal** (y el sistema no sabe a quién enseñárselo) | Alta en Archivos (Biblia → Egipto) y Aviación (Shorts de curiosidades → largos de caso); media en Stickman; baja en HP y CM | [HECHO] Los éxitos de cada canal están en el §1. | Largo → **Alcance → Fuentes de tráfico → Vídeos sugeridos**: ¿junto a qué vídeos sale? Si son de otros temas o idiomas, el sistema no ha encontrado su nicho. Audiencia → «**Lo que ve tu audiencia**» / «Canales que ve tu audiencia»: ¿son canales de largos del mismo tema? |
| H5 | **El primer minuto expulsa y el sistema deja de probar** | Media-alta | [DATO CHRISTIAN] Anillos: la mitad se va antes del 1:00. Ruidos: 53,8 % a 0:31. Alcasec: ~50 % a 2:10. | Largo → **Interacción → Retención de la audiencia** → «Momentos clave»: % de «**Visualizaciones iniciales**» / «se quedaron» a los 30 s y **duración media**. Con menos de 20 vistas no se juzga. |
| H6 | **Canibalización dentro del canal**: 2 largos el mismo minuto en Stickman, 12 largos en diciembre en CM y 1 Short al día en Stickman | Media | [HECHO] Las fechas están en el §1. | Stickman: comparar en Alcance las impresiones de Tratamientos y de Cavernícolas a 48 h. Si una se queda casi a 0, se confirma. CM: Analytics del canal → **Alcance**, impresiones totales del canal a 28 días frente a los 28 anteriores: si suben las subidas y no las impresiones, se confirma. |
| H7 | **La historia reciente pesa**: muchos largos seguidos con poca satisfacción hacen que los espectadores no elijan el siguiente | Media-baja | [INTERPRETACIÓN] YouTube evalúa por vídeo y por espectador. No hay castigo «al canal», pero quien se fue pronto de los anteriores es menos probable que pulse el siguiente. | Audiencia → espectadores **habituales**: si bajan mes a mes, se confirma. Comentarios y «No me interesa» no se ven en Studio; mirar «**Me gusta / No me gusta**» en Interacción. |
| H8 | **Fechas y día**: 28/12, semana entre fiestas, lunes | Baja | [HIPÓTESIS] No hay ningún dato propio. | Analytics del canal → Audiencia → «**Cuándo están conectados tus espectadores**» (si hay datos). |
| H9 | Bloqueo técnico (hecho para niños, restricción de edad o de región) | Descartada en el 28/12 | [HECHO, API] Todo «público», sin restricciones. | Solo en Stickman «URANIO» (0 vistas en 10 días): Contenido → columna **Restricciones** y estado de **Derechos de autor**. |

---

## 4. Las 5 comprobaciones de Studio que Christian debe hacer (orden de prioridad)

1. **Alcance de cada largo del 28/12 a las 24 h y a las 48 h** (Contenido → vídeo → Analytics → Alcance): impresiones, CTR de impresiones y fuentes de tráfico. Anotarlo en `METRICAS/registro_metricas.csv` de cada canal. Regla: con menos de 300 impresiones el problema es de audiencia y distribución; con más de 1.000 impresiones y un CTR por debajo del 3 %, es de empaquetado.
2. **Tipo de audiencia** (Analytics del canal → Audiencia): espectadores nuevos, ocasionales y habituales (90 días). Y en **Modo avanzado**, Tipo de contenido (Vídeos / Shorts) × Suscriptores obtenidos (365 días). Así se confirma o descarta que los suscriptores vengan de los Shorts.
3. **Retención** (Interacción → Retención de la audiencia): % de «se quedaron» a los 30 s y duración media, cuando cada largo pase de 20 vistas.
4. **Probar y comparar**: cuota de tiempo de visualización de A frente a B y su etiqueta (Ganador / Preferido / sin resultado) en Explica, Stickman, Archivos y HP.
5. **Puente del Short al largo**: en un Short con enlace «Vídeo relacionado», mirar las fuentes de tráfico del largo enlazado y buscar la fila que corresponda al feed o al enlace de Shorts (**[INTERPRETACIÓN]**: comprobar en Studio cómo aparece). Y en el Short, la retención («se quedaron»).
   - Extra: Stickman «URANIO» (18/12) con 0 vistas en 10 días → mirar en Contenido las restricciones y el aviso de derechos de autor.

---

## 5. Plan de acción por canal (próximos largos)

### Reglas comunes (todos los canales)
1. **Juzgar a las 24 h y a las 48 h, en Studio, nunca por el contador público a las 2 h.** El seguimiento de 2 h de D-077 solo sirve para ver impresiones, no vistas.
2. **Como máximo 1 largo por canal y día, y en canales sin audiencia de largos, 1 cada 7-14 días.** Cada largo necesita varios días de prueba sin competir con otro largo del mismo canal. Nunca 2 largos en el mismo minuto (lo pasó en Stickman el 28/12).
3. **El tema dentro del hilo de los éxitos de cada canal** (§1): mismo tipo de personaje, de conflicto y de lugar. Lo que se salga del hilo se marca como experimento, uno de cada cuatro como mucho.
4. **El empaquetado se prueba antes de publicar**, con la prueba del clic de D-075 frente a 3-4 miniaturas de la competencia en el móvil. Después, «Probar y comparar» con 2-3 miniaturas, sabiendo que gana la que da más tiempo de visualización.
5. **Cada largo con 2-3 Shorts que hagan de puente:** el Short cuenta una parte cerrada y deja la pregunta del largo; lleva «Vídeo relacionado» = el largo, y el **primer plano del largo continúa exactamente donde lo deja el Short** (guía oficial). Publicar el Short **1-2 días antes y después** del largo, no antes de tenerlo público para poder enlazarlo.
6. **Primer minuto según D-078**, más una medida concreta: la promesa del título se paga en parte antes del 0:30, y la suscripción no se pide antes del primer pago (~3 min, AP-008 de CM).
7. **Pantalla final** (últimos 20 s): un vídeo del mismo hilo con mejor retención y «Suscribirse». **Lista de reproducción por hilo** (por ejemplo, «Accidentes que cambiaron la aviación», «Narcos en España»), y el vídeo nuevo, en la primera posición.
8. **Pestaña Comunidad** (si el canal la tiene activa): encuesta 24 h antes con la pregunta del vídeo y, al publicar, una publicación con la miniatura. No hay dato oficial de impacto: **[HIPÓTESIS]**.
9. **Metas realistas** (sustituirían a las de D-078 si Christian lo aprueba): **CTR ≥ 4-5 % con más de 1.000 impresiones, ≥ 70 % a los 30 s y duración media ≥ 35-40 %.** Son las cifras de los éxitos reales del estudio (Alcasec, 'Ndrangheta). Un CTR del 10 % no se ha visto nunca con muchas impresiones.

### Código Mafia (prioridad 1: el único con base real)
- **Tema:** personaje conocido + contradicción + España + actualidad de los últimos 2-3 días (Alcasec, el policía y los narcos), o lo digital (Telegram, búnker digital). Evitar las notas de prensa con cifras de detenidos.
- **Ritmo:** bajar de 12 largos al mes a **1-2 por semana**, solo con temas que pasen el filtro de actualidad.
- **Duración:** de 12 a 20 min. Los de 3-4 min no son buenos largos para Explorar: piezas así, mejor como Shorts.
- **Empaquetado:** cara ficticia + 2 palabras + lugar español (AP-004), sin «19 DETENIDOS», como mucho 1-2 palabras en mayúsculas y sin emoji al final.

### JagerAviación
- **Tema:** casos-película famosos con nombre conocido (tipo Helios, Germanwings, Andes, Tenerife). Nada de «porqués» ni de incidentes menores (easyJet Palma: 4 vistas).
- **Formato:** volver al largo-documental (los éxitos eran de 45-50 min; los de 20-25 min no funcionaron mejor). **[HIPÓTESIS]** 20-30 min con una estructura de película.
- **Shorts:** dejar los Shorts genéricos de curiosidades (su público no ve largos). Cada Short, un fragmento del caso del largo con «Vídeo relacionado».
- **Ritmo:** 1 largo cada 1-2 semanas. Antes de que el sistema encuentre audiencia de largos, hacen falta varios largos seguidos del mismo hilo (casos famosos).

### Historias Prohibidas
- **Tema:** crimen español con nombre o apodo y lugar (Viuda Negra de Valencia, la España Maldita). El 28/12 (Valencia, actualidad) va por buen camino. Revisar que el título publicado sea el aprobado.
- **Empaquetado:** el CTR del 0,9 % de Urquijo pide miniaturas con lugar u objeto en 3 palabras como mucho, sin «| Caso X».
- **Ritmo:** 1 largo cada 1-2 semanas; Shorts solo como puente.

### JagerExplica
- **Tema:** «¿y si…?» y el fin del mundo con consecuencia para el espectador («tú/España»), el hilo que mejor funcionó en Shorts. No volver a las finanzas.
- **Empaquetado:** el 1,1 % de Latín y el 1,6 % de Anillos piden una miniatura con un objeto o una amenaza concreta (no paisajes) y un título con la consecuencia personal.
- **Ritmo:** 1 largo cada 2 semanas durante 2 meses, siempre del mismo hilo, para crear historial. Un canal que estuvo 6 meses parado no tiene espectadores habituales.

### Jager Stickman
- **Parar los 2 largos simultáneos** y bajar a **1 largo por semana**. Los Shorts diarios se pueden mantener, pero **cada Short debe enlazar a un largo concreto** con «Vídeo relacionado» y anunciar «la historia completa en el canal».
- **Tema:** las series que más retienen en Shorts (dato raro histórico + «¿sobrevivirías?»). Comprobar en Studio si los Shorts que pasan de 1.500 vistas tienen algo en común y hacer el largo de ese tema.
- **Revisar el largo «URANIO»** (0 vistas en 10 días).

### Archivos Sagrados
- **Tema:** objetos y profecías bíblicas famosas (el Arca, el Rapto), los dos únicos que funcionaron. La Egiptología, como mucho, de forma ocasional.
- **Ritmo:** 1 largo cada 2 semanas, más 2 Shorts puente por largo (el único Short del canal tuvo tantas vistas como el mejor largo).
- **Expectativas:** con 5 suscriptores, todo depende de Explorar y sugeridos: los primeros 3-5 largos de un mismo hilo son siembra.

---

## 6. Qué evitar
- Juzgar o cambiar la miniatura antes de tener 500-1.000 impresiones (a las 2 h no hay muestra).
- Volver a subir o borrar vídeos para «reactivar» el canal: no hay base oficial de que sirva.
- Publicar 2 largos del mismo canal el mismo día, o muchos largos flojos seguidos.
- Usar a los suscriptores de Shorts como argumento de que «hay audiencia» para los largos.
- Títulos de nota de prensa (cifras de detenidos, nombres de operaciones o vuelos con «|»).
- Metas de CTR imposibles que lleven a tirar empaquetados correctos.

## 7. Siguiente paso concreto
- **29/12 a las 19:00 y 30/12 a las 19:00:** Christian pasa las 5 comprobaciones del §4 de los 7 largos. Operaciones las anota en `registro_metricas.csv`, confirma o descarta H1-H6 y ajusta la segunda tanda (01/01) por canal.
- **Pendiente de decisión de Christian:** las metas realistas (§5.9) y el ritmo por canal (§5). No se aplican hasta que las apruebe.

Archivos y scripts usados: `ESTUDIO/scripts/vistas_canales.py` (API), lista completa por la API (`playlistItems` + `videos`, con `status` y `contentRating`), pestaña /shorts pública de cada canal, `CANALES/*/METRICAS/registro_metricas.csv`, `CANALES/*/APRENDIZAJES.md`, `ESTUDIO/CONTROL_SUBIDAS.md`, `ESTUDIO/AUDITORIA_CANALES_2026-12-28.md` y `ESTUDIO/DECISIONES_ESTUDIO.md` (D-077, D-078).
