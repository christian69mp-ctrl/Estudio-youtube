# Alcasec 2 (WAYRA) · Documento 1 (investigación de referencias y competencia) + Documento 2 (ficha)
Código Mafia · 26/12/2026 · pieza bandera (D-ESTUDIO-060) · estado: **propuesto, pendiente de aprobación de Operaciones**. No se produce nada hasta que se apruebe.

Limitaciones de este análisis:
- vidIQ está a 0 créditos hasta el 07/01 y YouTube devuelve error 429 al descargar subtítulos, así que no he podido transcribir los primeros 30 s de las referencias.
- El análisis sale de la API de YouTube (visualizaciones, duración, capítulos y descripción), de sus miniaturas y de lo que es público sobre el estilo de esos canales [INTERPRETACIÓN].
- De nuestro Alcasec de 15 K sí hay datos reales de retención (RESULTADOS.md).

---

## DOCUMENTO 1 · Investigación

### 1.A · Tres referencias de más de 1 M
| Vídeo | Visualizaciones | Duración | Estructura | Imagen y sonido [INTERPRETACIÓN] |
|---|---|---|---|---|
| Dieck Docs · «¿Cómo lograron ATRAPAR a PABLO ESCOBAR?» (aUMcUbijZug) | 16,4 M | 47:16 | La pregunta del título es el hilo; el vídeo es una persecución con un final conocido pero un «cómo» desconocido | Miniatura: protagonista enorme, flecha roja sobre la acción, tablero de fotos y una franja amarilla con el nombre. Mucho archivo real y música de tensión. |
| MagnatesMedia · «The Disturbing History of Coca-Cola» (ELu8y6eK-0g) | 7,7 M | 33:50 | **Prólogo de 44 s** y capítulos de 4-10 min con títulos de una idea («How it REALLY began», «Secrets») | Archivo real, recortes en capas, música orquestal que cambia por capítulo. Miniatura: el objeto, enorme, y 3 palabras. |
| Johnny Harris · «The Business of Keeping People Poor» (w3nwdRIXGjc) | 5,2 M | 36:18 | Intro de 2 min y luego un caso por bloque de 3-6 min | Mapas con zoom, documentos subrayados en capas, «papel recortado», presentador. Miniatura: lugar + amenaza + cara. |

**5 cosas que funcionan (y copiamos el patrón):**
1. **Una pregunta concreta como hilo** («¿cómo lo atraparon?») que solo se cierra al final.
2. **Un prólogo cinematográfico corto** (menos de 1 min) que enseña el clímax antes de explicar nada.
3. **Capítulos con título de una idea** y cambio de música en cada uno.
4. **Capas sobre el material real:** documento + subrayado + recorte + flecha o círculo, nunca un plano limpio y quieto.
5. **Miniatura de un sujeto enorme + 2-3 palabras + un elemento que señala** (flecha o círculo).

**3 cosas que NO copiamos:**
1. Duraciones de 30-50 min: nuestro formato es de 12-15 min (D-ESTUDIO-059).
2. Presentador a cámara: no tenemos.
3. Caras reales en miniatura: nuestras normas lo prohíben.

### 1.B · Competencia sobre Alcasec (API de YouTube, por visualizaciones; `competencia.py`)
| Vídeo | Visualizaciones | Formato | Qué hace bien |
|---|---|---|---|
| Club 113 · «EPISODIO 5 HACKERS» | 2,19 M | Pódcast, 1:50 h | Él mismo cuenta sus historias; es auténtico y con morbo |
| Alex Hawkers · «Alcasec en Ibiza…» | 1,41 M | Entrevista, 1:47 h | Acceso al personaje y estilo de vida |
| El Club de los Exiliados · Short «Hacker Más Peligroso» | 789 K | Short, 43 s | Una sola anécdota con un gancho brutal |
| TopCuriosfera · Short «Burger King» | 678 K | Short, 40 s | El dato absurdo en el gancho |
| Club 113 · «Cómo HACKEÓ TELECINCO» | 537 K | Clip, 6 min | Una historia concreta con nombre de marca |
| The Wild Project · «DETENIDO ALCASEC…» | 454 K | Clip, 6 min | Actualidad + leyenda |
| **Código Mafia · «El hacker Alcasec, detenido en la cárcel…»** | **15,2 K** | Documental, 14:41 | **Es el largo documental más visto sobre la etapa de la cárcel** |
| Fortuna Criminal · «ALCASEC: EL HACKER QUE DIRIGÍA…» | 972 | Documental, 11:44 | — |
| No Me Cuadra / Nexo Actual / Crímenes de Archivo / otros (WAYRA) | 64-1.400 | 5-17 min | — |

**Lectura [INTERPRETACIÓN]:**
- La demanda es enorme (pódcasts de más de 1 M y Shorts de 700-800 K).
- No hay ningún documental cuidado de 12-15 min que cuente **la historia completa con el final del puerto**. Los largos documentales sobre la cárcel tienen menos de 1.000 visualizaciones, salvo el nuestro.
- **No está quemado:** 0 documentales largos de más de 200 K.

### 1.C · Lo que nos enseña nuestro Alcasec de 15 K (datos reales de Studio)
- CTR 5,6-6,1 %. El 89,6 % del tráfico vino de Explorar.
- Retención: 74 % a los 0:30, ~66 % a 1:00, ~50 % a 2:10, y después cae suave hasta ~35 %.
- **Fallo detectado:** de 1:12 a 1:50, 38 s sin historia (bienvenida, aviso legal, petición de suscripción). Ahí está la caída fuerte.
- **Acierto:** la promesa del puerto, anunciada en el gancho, repunta en el 9:10. Un bucle abierto retiene.
- Miniatura que funcionó: «DESDE SU CELDA», con una figura encapuchada de espaldas y barrotes.

---

## DOCUMENTO 2 · Ficha

### Prueba de atractivo masivo (ELIMINATORIA)
Frase para alguien que no sabe nada:
> «Un chaval de veintidós años, encerrado en la cárcel, con un móvil escondido, se metió en el sistema de un puerto español para ayudar a los narcos, según la policía.»

Reacción esperada: «¿Y eso cómo pasó?» ✔. Emociones: injusticia («¿cómo puede pasar eso en una cárcel?»), miedo («si entra en un puerto, ¿qué sistema es seguro?») y «te puede pasar a ti» (presumía de tener los datos del 90 % de los españoles). Sin jerga.

### Demanda y no quemado
- **Demanda:** ✔ (ver 1.B).
- **No quemado:** ✔ (0 documentales largos de más de 200 K).
- **Reciente:** noticia del 04/12 y de los días siguientes (El Independiente 12/12).

### Ángulo único
**«La historia completa, contada como un thriller, con un único hilo: ¿cómo puede alguien seguir entrando en sistemas del Estado con 9 detenciones a la espalda y encerrado en una celda?»**
1. Primer documental que une **toda la carrera** (Punto Neutro Judicial con 18 años → Holaluz → el carné que se habría expedido él mismo → Borraska con el ex n.º 2 de Interior → prisión → WAYRA y el puerto) con el **final nuevo**: el puerto y el plan que, según El Independiente, nunca llegó a funcionar.
2. **Pregunta-hilo:** ¿cómo, desde una celda? Se responde por capas: móvil escondido → servidor en el extranjero → intranet del puerto → logística → por qué falló.
3. **Veredicto propio al final:** qué dice esto de la seguridad de cárceles y puertos (sin manual técnico: «aquí contamos cómo los pillan»).
- **Diferencia con nuestro vídeo del 06/12:** aquel terminaba con el puerto como sospecha. Este empieza por el puerto y lo explica, con los datos publicados después (siete detenidos en Madrid y Cantabria, servidor extranjero, logística, blanqueo con criptomonedas al 3 %, plan frustrado, pieza separada de la jueza Tardón).
- Verificación: a la investigación del 21/12 se suman las fuentes de la del 05/12. **[PENDIENTE]** Las anécdotas de Telecinco y Burger King solo salen de su propio relato en pódcasts. Si no las confirma una fuente de prensa, entran como «según contó él mismo» o se quedan fuera.

### Dónde superamos a la competencia (2 de 5) y cómo
1. **Historia:** pódcasts y clips cuentan anécdotas sueltas y sin orden. Nosotros, un arco cerrado de 12-15 min con pregunta-hilo, giro al 1:30 («y entonces le detienen… estando ya en la cárcel»), segundo gancho a mitad (el puerto) y clímax (por qué falló).
2. **Ritmo:** contra 1:50 h de pódcast, un bloque cada 60-90 s, una interrupción visual cada 3-7 s y cero tramo muerto. Se corrige el fallo de 1:12-1:50 de nuestro vídeo: sin bienvenida ni petición de suscripción antes del 2:00.
- **Imagen** (no la prometo como superior): sin caras reales, montamos documentos oficiales en capas (nota de Interior, si su aviso legal permite reutilizarla [PENDIENTE]), mapa de España → Estremera → puerto, fotos CC de Wikimedia de lugares reales (rotuladas como lugar, no del caso), banco con licencia revisado plano a plano y recreación sin maniquíes (silueta, fuera de plano o assets CC0).
- **% real:** no superamos a los pódcasts (allí sale él). **Gancho:** igualamos el de los Shorts («desde una celda, con un móvil, entró en un puerto»).

### Promesa en una frase
«Vas a entender cómo un chaval acabó, según la policía, dentro del sistema de un puerto sin salir de su celda, y por qué el plan falló.»

### Título y miniaturas (skill titulos-miniaturas)
- T1 (56) · **Encerrado y con un móvil: así entró ALCASEC en un puerto** ← recomendado [con «según la policía» al principio de la descripción y en el vídeo]
- T2 (53) · Acusan a ALCASEC de entrar en un puerto desde prisión (el más prudente)
- T3 · descartado: «ALCASEC: del Poder Judicial a un puerto, sin salir de la cárcel» (63 caracteres, pasa del máximo)
- **Miniatura A · «DESDE LA CELDA»:** silueta encapuchada de espaldas entre barrotes, con la luz de un móvil en la cara oculta; al fondo, desenfocada, una terminal de contenedores de noche, y una flecha roja del móvil al puerto. Patrón de nuestra miniatura ganadora + flecha de Dieck Docs.
- **Miniatura B · «9 DETENCIONES» [PENDIENTE de comprobar la cifra; si no se confirma, «OTRA VEZ»]:** tablero de corcho con las 5 etapas en fotos-documento (CGPJ, Holaluz, Borraska, Estremera, puerto) unidas con hilo rojo y un círculo rojo en el puerto.
- Por qué gana A: completa el título con el «dónde» (la celda) sin repetirlo, y el «desde la celda» ya dio un 5,6-6,1 % de CTR en nuestro vídeo.

### Shorts (de menos de 40 s, sacados del largo)
1. «Desde una celda, con un móvil, entró en un puerto» (gancho del largo).
2. «Con 18 años entró en el Poder Judicial» (origen).
3. «El plan del puerto falló por esto» (clímax sin destripar del todo).

### Riesgos y cómo los cubro
- **Presunción de inocencia y causa secreta:** todo lo de WAYRA se atribuye; nada de «culpable».
- **Repetir el vídeo del 06/12:** el primer vídeo se resume en 60 s y el resto es nuevo o se cuenta con otra estructura.
- **Imagen:** si el material real con licencia no llega al nivel, lo digo antes del montaje y no se monta.

### Calendario
- Doc 3 (guion de 12-15 min): 27/12 a las 14:00.
- Doc 4 (guion visual con interrupción, capa y sonido en cada fila): 28/12.
- Escena de prueba: 29/12.
- Vídeo completo sin voz: 30/12.
- Puerta B+: 31/12 antes de las 13:00.

## Competencia: caso del puerto de Amberes (dato de Operaciones, Noticias 30/12/2026)
- [DATO Operaciones] La búsqueda «hackeo puerto Amberes cocaína» solo devuelve un largo en español (28:31) con 97 vistas. La búsqueda «hacker cárcel puerto cocaína» devuelve un Short con 66 vistas. En inglés, el caso de Amberes no pasa de 4.708 vistas. Fuente: `ESTUDIO/NOTICIAS/2026-12-30.md`.
- [INTERPRETACIÓN] Apenas hay competencia en español para el ángulo «hacker que abre el puerto a la droga». Eso es una ventaja para diferenciarse, pero no prueba que haya demanda.
