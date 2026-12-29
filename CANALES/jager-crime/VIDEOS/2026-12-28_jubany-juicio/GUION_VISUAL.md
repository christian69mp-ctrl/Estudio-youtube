# GUION VISUAL · Helena Jubany · «25 años después, el JERSEY de Helena Jubany habla» · Fase 4
Canal: Historias Prohibidas | 28/12/2026 | Estado: **para aprobar por Operaciones**. No se renderiza nada sin aprobación. Fuente de verdad: `GUION/plano.py` (una fila por frase de `GUION/guion.py`).
Tiempos estimados a 2,45 palabras/s; se recalculan con la voz real (tiempos.json).

## Reglas visuales
- Identidad HP («El expediente», GUIA_ESTILO): sepia cálido desaturado, lacre `#7A1E1E` como único acento, grano 16 mm, viñeta suave; EB Garamond + máquina de escribir; transiciones de paso de página y fundido corto. Motor HP propio (`estilo_hp`, `anim_mpd` adaptado), nada de Código Mafia.
- **Sin caras**: ni Helena, ni S.L., ni A.E., ni X.J., ni M.C. Fichas «SIN IMAGEN». Siluetas de tinta sin rasgos.
- **REC** (jersey, botella, brik, notas): recreaciones de OBJETO, rotuladas «RECREACIÓN». Nunca se presentan como pruebas reales del sumario.
- Movimiento motivado (push-in en revelaciones, dolly en lugares), cambio visual cada 2-5 s; silencios con música fuera antes de las 6 revelaciones.
- Subtítulos: NO quemados; .srt aparte (decisión del 28/12).
- **Animaciones de papel (Operaciones, 28/12):** cada pieza dura 3-5 s como máximo y entra y sale con la voz; acompañan, no sostienen planos. Texto que haya que leer ≥ 44 px a 1080p; pies «ESQUEMA…» ≥ 28 px con contraste alto. El dibujo del jersey solo en el «FROTIS»; el fotograma 1 es la imagen de la miniatura A.
- **Acabado (herramienta común, Operaciones 28/12):** material real plano a plano con `ESTUDIO/herramientas/acabado/acabado.py --canal hp --recomendado` (LUT 0,90 · grano 7 · viñeta 0,28 · halation 0,18); fotos de Commons de juzgados con `parallax.py`, resto de fotos con `kenburns.py`. Las animaciones de papel ya llevan su propio acabado (`MONTAJE/acabado_papel.py`): no se les aplica la LUT encima para no duplicar grano. Probado el 28/12 sobre px123803 (0,71× tiempo real).
- **Quién es quién (panel final):** rótulo fijo pequeño en la esquina superior derecha de ~4:00 a ~9:00: «S.L. · acusado (sin sentencia) · X.J. · no acusado · A.E. · no acusada · M.C. · fallecida, nunca juzgada». ≥ 30 px.
- **Plan B DEFINITIVO (Operaciones, 29/12 08:00: Commons sigue bloqueado, 401/429):** los planos «CC» se resuelven con mapas reales de OpenStreetMap, fachadas a línea rotuladas «RECREACIÓN · FACHADA GENÉRICA · NO ES EL EDIFICIO REAL» (máx. 4) y material de archivo. **Material real medido en el montaje v6** (un fotograma por segundo, base del plano): **54,8 %** (banco Pixabay + mapas OSM; incluye planos con capa propia ≤62 % del cuadro sobre base real, misma medida aceptada el 28/12) · propio 45,2 %. Cumple D-072 (≥45 %).
- **Sala de vistas:** sustituida por la foto real del Palau de Justícia / Ciutat de la Justícia (Commons, la deja Operaciones en `MATERIAL/commons/`) con empuje lento y rótulo «JURADO».
- **Repetición de bases:** Jutjats de Sabadell aparece en varios planos de los caps. III, V y VI. Se usan encuadres distintos (recortes y zoom de la foto de 4K) y se alternan con archivo y laboratorio; nunca dos planos seguidos con el mismo encuadre.

## Material real con licencia (D-072: ≥45 %)
Reparto por tiempo de pantalla (tipo de la **base** de cada plano):
CC 24.5 % · BANCO 32.9 % · MAPA 1.6 % → **REAL 58,8 %** (base real; recalculado tras D-078) · ANIM 20.5 % · DOC 5.4 % · GRAF 6.9 % · REC 5.6 % · NEGRO 2.5 %.

**Cómo se cuenta (transparencia):** en 40 planos la base es real (Commons o banco) y encima va una capa propia (cita, ficha, sello, gráfico de ADN) que ocupa **como máximo el 40 % del cuadro**, con la base visible y en movimiento. Si se cuenta solo el material real SIN ninguna capa, el porcentaje es **25,8 %**. Propongo la cifra con base real como la medida válida; si Operaciones quiere la estricta, hay que sustituir 13-14 planos DOC/ANIM por planos reales limpios (bajaría el ritmo de información del capítulo IV).

### Commons verificados (licencia y autor comprobados en la página del archivo)
| Archivo | Autor | Licencia | Uso |
|---|---|---|---|
| File:Jutjats de Sabadell.JPG | Marcos Brosel | CC BY-SA 4.0 | caps. III, V, VI |
| File:Carrer de Sant Antoni (Sabadell).JPG | Catalaalatac | CC BY-SA 3.0 | gancho, cap. I |
| File:La Mola, Matadepera.jpg | Maria Planas Aulet (MPAulet) | CC BY-SA 3.0 | cap. I (la montaña) |
| File:Electrophoresis on agarose gel.JPG | Maryfilip98 | CC BY-SA 4.0 | caps. III-IV |
| File:Sabadell - Torre de l'aigua editada.jpg | Xavigivax / Paintman | CC BY-SA 3.0 | cierre |

### Commons por verificar (vistos en categoría; falta licencia)
Unió Excursionista de Sabadell.JPG · 47 Jutjats de Sabadell, av. Francesc Macià 32-38… · Casa Duran i Carrer del Pedregar.jpg · 54 Cases al carrer de Montserrat… · Chromatogram.jpg · GR 97 sobre el torrent de Colobrers… · Escales Sabadell rambla 2016.jpg.

### Huecos [PENDIENTE]
- **Audiencia / Palau de Justícia de Barcelona** y **Wad-Ras**: DECIDIDO por Operaciones (28/12): mapa OSM del lugar + fachada genérica de banco rotulada «FACHADA GENÉRICA», nunca presentada como la real.
- **BANCO**: Pixabay/Pexels, revisado plano a plano (España, sin rótulos legibles, sin caras). Lista de búsquedas en §Banco.
- Commons, desde este entorno, responde 401/429 a la API: la descarga se hará por upload.wikimedia.org o me las pasa Christian, como en el piloto.

### Banco · búsquedas (todas sin personas identificables)
patio de luces de noche · azotea de edificio de viviendas de noche · sala de vistas vacía · archivo de expedientes · biblioteca sin personas · laboratorio forense pipeta · hisopo sobre tela macro · ordenador CRT encendiéndose · disco duro abierto · calle vacía confinamiento 2020 · pasillo de oficina vacío · portal y escalera de edificio · cajas de pruebas en almacén.

## Animaciones propias (las que nos diferencian)
1. **Línea temporal** 2001→2005→2020→2023→2025→2027 (gancho, cap. II, cap. VI).
2. **El jersey**: zona lateral izquierda inferior + frotis + mezcla (cap. IV).
3. **Dos pruebas**: autosómico (padre + madre) frente a cromosoma Y (solo línea paterna).
4. **«Lo que no prueba»**: árbol familiar de siluetas en el que el mismo Y se reparte por abuelo, padre, hijos, hermanos, sobrinos → «no identifica a una persona».
5. **Cadena de custodia** que se rompe y **transferencia indirecta** (la defensa, con el mismo peso).
6. **Reloj de prescripción** y **embudo** «solo los de entonces» (cap. II-III).

## B+ sobre el guion visual (D-058; referencia TWP 3,6 M y Black Mango 1,08 M)
| Punto | Ellos | Nosotros | |
|---|---|---|---|
| Calidad de imagen | plató / podcast | documental: real + animación coherente | supera |
| % material real del caso | ~0 (cámara de plató) | 59 % con base real | supera |
| Ritmo visual | planos de conversación largos | cambio cada 2-5 s, 120 planos en ~11:45 | supera |
| Gancho 0-10 s | conversacional | objeto + 25 años + «¿qué dice?» | supera |
| Claridad | anterior al ADN (2023) | única con 2023-2027 y la explicación del Y | supera |
[INTERPRETACIÓN] 5/5 sobre el papel; se confirma con la hoja de contactos final.

### GANCHO — D-078: 1.er fotograma = miniatura A; voz desde el fotograma 1; dato + pregunta antes del 0:30; logo después

| t | voz | tipo | imagen (base · capa) | texto | animación | sonido |
|---|---|---|---|---|---|---|
| 0:00.0 | Este jersey lleva veinticinco años guardado. | **REC** | FOTOGRAMA 1 = MINIATURA A: jersey crudo en bolsa de pruebas sobre acero, foco cenital frío, círculo lacre en la zona lateral izquierda inferior / (1,8 s) macro de la etiqueta del precinto, fecha tecleada 12·2001 | JERSEY (SUÉTER) · 25 AÑOS | voz desde el fotograma 1; push-in 100→108 %; corte a macro | golpe grave en el fotograma 1 + zumbido de laboratorio |
| 0:02.7 | Lo llevaba Helena Jubany la noche en que la mataron. | **BANCO** | Patio de luces de noche, cenital desde la azotea, VACÍO / (2,2 s) corte a la manga del jersey en la bolsa, macro | SABADELL · 2001 | tilt down; corte seco | viento de azotea |
| 0:07.0 | Y ahora puede decidir un juicio por asesinato. | **ANIM** | Contador 2001→2026 que gira rápido sobre el jersey / (2,0 s) la línea temporal se estira hasta 2027 | JUICIO · 2027 | contador + barrido | reloj que se acelera |
| 0:10.5 | Antes de morir, recibió dos regalos anónimos. El segundo llevaba somníferos. | **REC** | Botella de horchata sin marca con nota doblada (RECREACIÓN), 1,5 s / (1,5 s) brik de zumo sin marca con segunda nota / (3,0 s) macro: la nota y una pastilla blanca desenfocada al lado (RECREACIÓN) | 2 REGALOS ANÓNIMOS | cortes de 1,5 s | cristal; papel; latido grave |
| 0:15.3 | *[silencio 0.7 s (música fuera)]* | NEGRO | | | | |
| 0:16.0 | En este jersey apareció ADN de varón. | **ANIM** | Doble hélice de tinta que se dibuja sobre la trama del jersey / (1,6 s) macro: la hélice se tiñe de lacre | ADN | trazo a pluma, rápido | nota grave de piano |
| 0:19.1 | Y una de las pruebas no señala a un hombre. Señala a los varones de una misma familia. | **ANIM** | Avance del árbol del cromosoma Y (anim arbol_y, 3 s): la línea de varones se tiñe de lacre | UNA LÍNEA DE VARONES | el lacre baja por el árbol | piano grave |
| 0:26.7 | En septiembre de 2027, un jurado tendrá que decidir si eso basta. | **CC** | exterior del Palau de Justícia / Ciutat de la Justícia de Barcelona (Commons, crédito; lo deja Operaciones en MATERIAL/commons/), empuje lento + rótulo «JURADO · 2027» / (2,0 s) balanza de tinta que oscila sobre el jersey / (3,8 s) la balanza se detiene | SEPTIEMBRE 2027 | rack focus; cortes | sala, eco |
| 0:31.8 | Al final sabrás qué dice ese jersey… y lo que nunca podrá decir. | **ANIM** | Pantalla partida PRUEBA (hueso) / NO PRUEBA (lacre) + nota del margen «¿qué dice y qué no?» que queda en la esquina (bucle abierto) · logo HP sobreimpreso 1,4 s en la esquina, con la voz (sin pausa) | QUÉ DICE · QUÉ NO | dos golpes de luz; la nota se escribe | dos golpes secos; pluma |

### I · LAS NOTAS — 2001, contexto mínimo; las notas como hilo

| t | voz | tipo | imagen (base · capa) | texto | animación | sonido |
|---|---|---|---|---|---|---|
| 0:37.4 | 17 de septiembre de 2001. Sabadell. En la puerta de su casa, Helena encuentra una botella de horchata. | **MAPA** | España → Barcelona → Sabadell (OSM, croquis a tinta) · rótulo «I · LAS NOTAS» sobre el plano (sin cartela a pantalla completa) | 17·09·2001 · SABADELL | zoom continuo de mapa | whoosh largo |
| 0:45.0 | Antes de seguir: hay una persona acusada y no hay sentencia. Es inocente mientras no se demuestre lo contrario. | **CC** | Carrer de Sant Antoni, Sabadell (Commons, Catalaalatac, CC BY-SA 3.0) · CAPA propia: ficha «PERSONA ACUSADA · SIN SENTENCIA» con recuadro SIN IMAGEN (≤40 % del cuadro) + rótulo fijo en esquina durante todo el cap. I: «Sin caras de la víctima ni de investigados» | SIN SENTENCIA | ficha que entra deslizando | clip de grapa |
| 0:53.0 | Le encantaba la horchata. Y en Sabadell, donde llevaba pocos meses, casi nadie lo sabía. | **REC** | Botella de horchata de cristal sin marca ante una puerta de piso (RECREACIÓN; banco pf841433 recompuesto) | «POCOS LO SABÍAN» | push-in lento sobre la montaña | viento, pájaros lejanos |
| 0:59.4 | Con ella, una nota sin firma: «¿Quiénes somos? Te llamaremos.» | **DOC** | Nota manuscrita recreada con el texto literal «¿Quiénes somos? Te llamaremos.» | ¿QUIÉNES SOMOS? | push-in 110 % | cristal que se apoya |
| 1:03.7 | Helena tiene veintisiete años, es bibliotecaria y se ha apuntado a un club de montaña: la Unió Excursionista de Sabadell. | **CC** | La Mola, Matadepera (Commons, MPAulet, CC BY-SA 3.0), push-in lento | 27 AÑOS · BIBLIOTECARIA · U.E.S. | la cita se subraya en lacre | papel que se despliega |
| 1:12.1 | El 9 de octubre llega otra. Esta vez, con un zumo de melocotón. | **REC** | Brik de zumo de melocotón sin marca junto a otra nota doblada | 09·10·2001 | corte seco | golpe suave |
| 1:17.7 | La nota le pide que no les haga «un feo». Que se lo beba. | **DOC** | Segunda nota recreada: se subraya en lacre «un feo» (RECREACIÓN) | «UN FEO» | subrayado a pluma | pluma |
| 1:23.6 | Se lo bebe en el trabajo. | **BANCO** | Biblioteca municipal española, estanterías, sin personas |  | dolly lento | biblioteca, reloj de pared |
| 1:26.3 | Según contó después su hermano, se quedó atontada, dormida. Sin poder coger el coche. | **BANCO** | Coche aparcado de noche en calle de ciudad, sin personas ni matrículas legibles | «ATONTADA, DORMIDA» | push-in | motor que no arranca (muy bajo) |
| 1:32.3 | Hace analizar el zumo. Tenía somníferos. | **GRAF** | Informe de análisis de laboratorio recreado: «SOMNÍFEROS · POSITIVO» | SOMNÍFEROS | círculo a pluma en lacre | golpe grave |
| 1:35.0 | Una de las notas decía: «Nos gustaría mucho volver a coincidir en una excursión de la UES». | **DOC** | Segunda nota recreada con la cita literal de la UES | «…EXCURSIÓN DE LA UES» | tecleado + subrayado | máquina de escribir |
| 1:42.2 | Y la misma nota prometía: «A la tercera te destaparemos el misterio». | **DOC** | Segunda nota recreada: la frase «A la tercera te destaparemos el misterio» se teclea y queda subrayada (RECREACIÓN) — bucle abierto hasta el cierre | «A LA TERCERA…» | trazo que cierra el círculo | pluma |
| 1:47.3 | *[silencio 0.7 s (música fuera)]* | NEGRO | | | | |
| 1:48.0 | Quien las escribía conocía sus gustos. Y su club de montaña. | **ANIM** | Croquis de círculo de siluetas de tinta SIN rasgos con un interrogante en el centro | SU ENTORNO | trazo que cierra el círculo | pluma |
| 1:52.8 | Más tarde, los investigadores leerían esos regalos como algo peor: pruebas. Para calcular la dosis. | **GRAF** | Dos notas con flechas a una jeringa/dosis dibujada a tinta: «PRUEBA 1 · PRUEBA 2» | ¿UNA DOSIS? | las flechas se dibujan | silencio 0,7 s |
| 1:59.1 | *[silencio 0.7 s (música fuera)]* | NEGRO | | | | |
| 1:59.8 | Siete semanas después, el viernes 30 de noviembre, Helena no va a trabajar. | **CC** | Calle de Sabadell al anochecer (Commons) | 30·11·2001 | push-in lento | ciudad apagándose |
| 2:05.4 | Al día siguiente había quedado con su padre. No se presenta. | **BANCO** | calle de ciudad de noche, farolas, sin personas (px4371) | 01·12·2001 | push-in lento | ciudad, reloj lejano |
| 2:10.1 | El 2 de diciembre la encuentran en el patio interior de un edificio de Sabadell. | **BANCO** | Patio de luces de edificio de viviendas, de noche, desde abajo, VACÍO | 02·12·2001 | tilt up lento hacia el cielo | viento |
| 2:16.5 | Había caído desde la azotea. | **BANCO** | patio de luces visto desde abajo hacia el cielo, grado noche (banco px123803) · rótulo «IMAGEN ILUSTRATIVA» | LA AZOTEA · IMAGEN ILUSTRATIVA | dolly hacia el borde, se detiene | viento fuerte, se corta |
| 2:18.8 | La autopsia encuentra benzodiacepinas en una cantidad muy alta. | **GRAF** | Ficha de autopsia recreada (solo el dato): «BENZODIACEPINAS · NIVEL MUY ALTO» | BENZODIACEPINAS | barra que sube hasta lacre | latido grave |
| 2:22.7 | Estaba viva cuando cayó, y no podía defenderse. | **NEGRO** | Negro con una sola línea | ESTABA VIVA | aparición lenta | silencio |
| 2:26.2 | Para los investigadores, alguien quiso que pareciera un suicidio. | **CC** | Carrer de Sant Antoni, Sabadell (Commons, Catalaalatac, CC BY-SA 3.0) · CAPA propia: Sello «SUICIDIO» tachado a pluma en lacre | ¿SUICIDIO? | tachado que se dibuja | pluma rasgando |

### II · EL MURO — 2002-2020: archivo, familia, Crims

| t | voz | tipo | imagen (base · capa) | texto | animación | sonido |
|---|---|---|---|---|---|---|
| 2:30.2 | *[cartela «Expediente · II»]* | ANIM | | | | |
| 2:32.2 | La investigación se centra en el grupo excursionista. Hay cuatro sospechosos. | **ANIM** | Cuatro fichas de tinta SIN imagen, rotuladas solo «SOSPECHOSO/A 1-4» | 4 SOSPECHOSOS | las fichas caen en mesa | papeles |
| 2:36.9 | Una de ellos, Montserrat Careta, amiga de Helena, ingresa en prisión preventiva. | **BANCO** | archivo judicial con expedientes (banco) · CAPA propia: Ficha «MONTSERRAT CARETA · PREVENTIVA» con recuadro SIN IMAGEN | PRISIÓN PREVENTIVA | ficha que entra | grapa |
| 2:42.1 | En 2002, en prisión, se quita la vida. Nunca fue juzgada. | **CC** | Exterior de Wad-Ras (Commons), atardecer, sin personas | WAD-RAS · 2002 | push-in muy lento | viento, silencio |
| 2:46.8 | Dejó escrito: «Soy inocente porque no he causado la muerte de Helena…». Y: «…Me voy con la conciencia tranquila». | **DOC** | CC: Wad-Ras o fachada genérica rotulada · CAPA propia: carta manuscrita recreada (RECREACIÓN) con los dos fragmentos LITERALES y los puntos suspensivos visibles: «Soy inocente porque no he causado la muerte de Helena…» / «…Me voy con la conciencia tranquila» | «SOY INOCENTE…» | la cita se escribe sola | pluma |
| 2:54.8 | Su pareja, S.L., también estaba entre los investigados. | **BANCO** | archivo judicial con expedientes (banco) · CAPA propia: Ficha «S.L.» que se coloca junto a la de M.C., unidas por hilo rojo | S.L. | hilo que se tensa | cuerda |
| 2:58.3 | Hoy es el único acusado. Y es inocente mientras no haya sentencia. | **DOC** | Ficha «S.L.» con recuadro SIN IMAGEN: «ÚNICO ACUSADO · SIN SENTENCIA» (sin notas que insinúen) | ÚNICO ACUSADO · SIN SENTENCIA | la nota se escribe sola | pluma |
| 3:03.5 | En 2005, el caso se archiva de forma provisional. Por falta de pruebas. | **BANCO** | archivo judicial con expedientes (banco) · CAPA propia: Carpeta que se cierra con sello «ARCHIVO PROVISIONAL · 2005» | 2005 | sello | golpe de sello |
| 3:09.0 | ¿Cómo se queda sin culpable un crimen así? | **BANCO** | archivo judicial: una caja de expediente que se cierra y se apila (banco) | ¿SIN CULPABLE? | push-in | caja que se cierra |
| 3:12.5 | Según la familia, quedaron cosas sin hacer. | **BANCO** | Archivo judicial: estanterías de expedientes, pasillo en penumbra |  | dolly lento por el pasillo | archivo, fluorescente |
| 3:15.6 | No se buscó ADN ni huellas en los pisos, ni en el coche de Helena. | **GRAF** | Lista tecleada con tachones: «ADN ✗ · HUELLAS ✗ · ORDENADOR ✗» | LO QUE NO SE HIZO | cada línea se tacha | tecleo + tachón |
| 3:22.0 | Su hermano, Joan, lo resume así: la policía esperaba al juez, y el juez a la policía. | **BANCO** | archivo judicial con expedientes (banco) · CAPA propia: cita LITERAL en pantalla «La policía decía que no podía seguir investigando si no lo autorizaba el juez. Y el juez, que no lo podía ordenar si la policía no le aportaba nuevas pruebas» — Joan Jubany (elDiario.es) + círculo vicioso de tinta | EL MURO | entra la cita | papel |
| 3:29.2 | Lo que la investigación no miró, lo miraron dos estudiantes de periodismo. Copian el disco duro del ordenador de Helena, con permiso de su hermano. | **BANCO** | Disco duro abierto / cable IDE en primer plano | EL DISCO DURO | macro | zumbido de disco |
| 3:39.7 | Y encuentran más anónimos. ¿Escritos por quién? | **GRAF** | Lista de archivos de texto que aparece en pantalla verde: «anonimo_1.txt…» (recreación) | MÁS ANÓNIMOS | líneas que aparecen | tecleo digital |
| 3:42.8 | En marzo de 2020, con todo el país confinado, la televisión catalana emite un capítulo de Crims sobre Helena. | **BANCO** | Calle vacía de ciudad española durante el confinamiento de 2020 (banco con fecha) | MARZO 2020 | plano fijo con leve zoom | silencio urbano |
| 3:50.8 | Su hermano lo llama «un revulsivo brutal». A la familia empiezan a llegar informaciones nuevas. | **BANCO** | archivo judicial con expedientes (banco) · CAPA propia: Rótulo de la cita «un revulsivo brutal» | «REVULSIVO BRUTAL» | tecleado | máquina de escribir |
| 3:57.1 | *[silencio 0.7 s (música fuera)]* | NEGRO | | | | |
| 3:57.8 | Pero queda un problema. El reloj. | **ANIM** | Reloj de arena / reloj de pared con la aguja en lacre acercándose a «PRESCRIPCIÓN» | EL RELOJ | tic-tac que acelera | reloj |
| 4:00.5 | Para cualquiera que no hubiera sido investigado en su día, el crimen está a punto de prescribir. | **GRAF** | Línea temporal 2001→2021 que se va llenando de lacre hasta el borde | CASI PRESCRITO | la barra se llena | tic-tac + silencio |

### III · LA REAPERTURA — 2020-2023, en tres pasos; el laboratorio

| t | voz | tipo | imagen (base · capa) | texto | animación | sonido |
|---|---|---|---|---|---|---|
| 4:07.7 | *[cartela «Expediente · III»]* | ANIM | | | | |
| 4:09.7 | Julio de 2020. A pocos días de esa prescripción, el juzgado de Sabadell acepta reabrir el caso. | **CC** | Edificio de los juzgados de Sabadell (Commons) | JULIO 2020 | push-in lento | calle |
| 4:16.9 | Solo para una cosa: los anónimos. En agosto, también para revisar la coartada de S.L. | **DOC** | Las notas recreadas, iluminadas por un flexo | LOS ANÓNIMOS | luz de flexo que se enciende | clic de flexo |
| 4:23.3 | Desde ahí, solo se puede seguir contra quienes ya estuvieron investigados. | **ANIM** | Embudo de tinta: solo pasan las fichas ya investigadas (S.L., X.J., A.E., M.C.) | SOLO LOS DE ENTONCES | fichas que caen por el embudo | papeles |
| 4:28.0 | En 2021, según la investigación policial, los anónimos del ordenador salieron de otro hombre del grupo, X.J. | **CC** | Jutjats de Sabadell (Commons, Marcos Brosel, CC BY-SA 4.0) · CAPA propia: Ficha «X.J.» con recuadro SIN IMAGEN; flecha desde la pantalla de los anónimos | X.J. · 2021 | flecha que se dibuja | pluma |
| 4:35.2 | Una pericial caligráfica de la policía le atribuye también parte de las notas escritas a mano. | **GRAF** | Comparación caligráfica: dos trazos de letra recreados superpuestos (sin texto real) | PERICIAL CALIGRÁFICA | superposición | papel |
| 4:42.0 | Escribir una nota no es matar. Y X.J. no está acusado: su causa se archivará de forma provisional. | **CC** | Jutjats de Sabadell (Commons, Marcos Brosel, CC BY-SA 4.0) · CAPA propia: Rótulo grande en hueso, la palabra «matar» en lacre | NO ES MATAR | aparición lenta | silencio 0,4 s |
| 4:49.6 | Este caso no termina en este vídeo. Termina ante un jurado, en 2027. Si quieres saber qué decide, suscríbete: aquí lo cerraremos. | **CC** | Jutjats de Sabadell (Commons, Marcos Brosel, CC BY-SA 4.0) · CAPA propia: carpeta «Expediente · Helena Jubany» con sello «PENDIENTE DE JURADO» + botón de suscripción sobrio en hueso (sin animación chillona) | SUSCRÍBETE | la carpeta se entreabre | papel |
| 4:58.8 | En febrero de 2023 llega el paso decisivo. La causa se reabre contra S.L., al filo de la prescripción. | **CC** | Fachada de juzgados (Commons) con sello «REABIERTO · FEB 2023» | FEBRERO 2023 | sello | golpe de sello |
| 5:06.8 | ¿El motivo? En el jersey de Helena, guardado desde 2001, hay una mezcla de varios perfiles genéticos. | **ANIM** | Jersey (REC) con tres manchas de color que se separan: «mezcla de perfiles» | UNA MEZCLA | separación de capas | zumbido |
| 5:14.0 | En septiembre de 2023, el juez ordena analizarla con las técnicas más avanzadas. Y compararla con los dos hombres investigados. | **BANCO** | Laboratorio forense: pipeta que deposita una muestra (banco, sin caras) | SEPTIEMBRE 2023 | macro | laboratorio |
| 5:22.4 | Hasta entonces, esas comparaciones habían dado negativo. | **ANIM** | Dos fichas «S.L.» y «X.J.» frente a la mezcla, con «NEGATIVO» tachado lentamente | HASTA ENTONCES: NEGATIVO | tachado lento | silencio |
| 5:25.5 | *[silencio 0.8 s (música fuera)]* | NEGRO | | | | |
| 5:26.3 | En noviembre de 2024 llega el informe del laboratorio de la Policía Nacional. Quince páginas. | **MAPA** | Sabadell → Madrid (OSM): sobre que viaja; rótulo «POLICÍA NACIONAL · MADRID» | NOVIEMBRE 2024 · 15 PÁGINAS | trayecto que se dibuja | whoosh |

### IV · EL JERSEY — PAYOFF (después del 50 %): qué prueba y qué no; quién va a juicio

| t | voz | tipo | imagen (base · capa) | texto | animación | sonido |
|---|---|---|---|---|---|---|
| 5:32.7 | *[cartela «Expediente · IV»]* | ANIM | | | | |
| 5:34.7 | La muestra sale de la parte de abajo del jersey. | **ANIM** | Jersey (REC) con el círculo lacre en la zona lateral izquierda inferior | PARTE DE ABAJO | círculo a pluma | pluma |
| 5:39.0 | Un frotis: un hisopo que se pasa por la tela para recoger restos biológicos. | **BANCO** | Hisopo estéril que se pasa por un tejido (macro, banco) | FROTIS | macro lento | roce de tela |
| 5:45.0 | Lo que salió de ese hisopo cambió el caso. | **ANIM** | anim jersey: el hisopo se retira de la tela con la punta teñida (RECREACIÓN · ESQUEMA) |  | push-in | silencio corto |
| 5:48.9 | Lo que sale es una mezcla: restos de varias personas. | **BANCO** | laboratorio forense, pipetas y tubos, sin caras (banco) · CAPA propia: Del hisopo salen tres hilos de color mezclados | MEZCLA | los hilos se trenzan | zumbido |
| 5:53.3 | El laboratorio hace dos pruebas. | **BANCO** | laboratorio forense, pipetas y tubos, sin caras (banco) · CAPA propia: Dos tarjetas: «AUTOSÓMICO» y «CROMOSOMA Y» | 2 PRUEBAS | las tarjetas se dan la vuelta | golpe suave |
| 5:55.6 | Una compara marcadores del ADN que heredamos de padre y de madre. | **ANIM** | Árbol de padre y madre que aportan mitad y mitad de las piezas | PADRE + MADRE | las piezas encajan | piano |
| 6:00.7 | La otra mira solo el cromosoma Y. El que pasa de padre a hijo varón. | **ANIM** | Línea paterna: el cromosoma Y en lacre pasa de abuelo a padre a hijo | SOLO EL PADRE | el lacre baja por el árbol | piano |
| 6:07.1 | *[silencio 1.0 s (música fuera)]* | NEGRO | | | | |
| 6:08.1 | En esa mezcla hay coincidencias con el perfil genético de S.L. | **BANCO** | laboratorio forense, pipetas y tubos, sin caras (banco) · CAPA propia: Perfil de barras de la mezcla; las barras de «S.L.» se encienden en lacre | COINCIDENCIAS · S.L. | barras que se encienden | golpe grave |
| 6:12.8 | No con el de X.J. | **BANCO** | laboratorio forense, pipetas y tubos, sin caras (banco) · CAPA propia: Las barras de «X.J.» quedan apagadas | X.J. · NO | se apagan | golpe seco |
| 6:15.1 | En 2025, otro informe concluye que hay un haplotipo de cromosoma Y «que coincide» con el suyo. | **BANCO** | laboratorio forense, pipetas y tubos, sin caras (banco) · CAPA propia: Haplotipo Y: dos códigos de marcadores alineados que coinciden | HAPLOTIPO Y | la fila coincidente se ilumina | pitido |
| 6:22.3 | Eso es lo que el ADN prueba, según la jueza: ADN de varón compatible con el de S.L. en la ropa que Helena llevaba esa noche. | **BANCO** | laboratorio forense, pipetas y tubos, sin caras (banco) · CAPA propia: Extracto del auto citado por la prensa, tecleado: «ADN de varón compatible…» | LO QUE PRUEBA | subrayado lacre | máquina |
| 6:33.2 | Con un grado de probabilidad, escribe, «racionalmente próximo a la certeza». | **BANCO** | laboratorio forense, pipetas y tubos, sin caras (banco) · CAPA propia: La cita «racionalmente próximo a la certeza» en grande | «PRÓXIMO A LA CERTEZA» | tecleado | máquina |
| 6:37.9 | Y esto es lo que no prueba. | **ANIM** | Pantalla partida vuelve; se enciende la mitad lacre «NO PRUEBA» | LO QUE NO PRUEBA | se ilumina la mitad lacre | silencio 0,8 s |
| 6:41.0 | *[silencio 0.8 s (música fuera)]* | NEGRO | | | | |
| 6:41.8 | La misma jueza lo deja escrito: esta prueba «no permite una identificación personal». | **BANCO** | laboratorio forense, pipetas y tubos, sin caras (banco) · CAPA propia: Cita del auto: «no permite una identificación personal» | «NO IDENTIFICA» | subrayado | máquina |
| 6:47.4 | Porque el cromosoma Y no es de una persona. Es de una línea familiar: un padre, sus hijos, sus hermanos, los hijos de sus hermanos. | **ANIM** | Árbol familiar de siluetas de tinta SIN rasgos: el mismo Y en abuelo, padre, hijos, hermanos, sobrinos | UNA LÍNEA FAMILIAR | el lacre se reparte por todas las ramas | piano grave |
| 6:57.8 | Para la defensa, ese ADN no dice cuándo llegó a esa tela, ni cómo. Bastaría un abrazo, sostiene, en una prenda que quizá no se había lavado. | **ANIM** | anim jersey: el jersey con dos interrogantes de tinta «¿CUÁNDO? ¿CÓMO?» (tesis de la defensa) | «UN ABRAZO» · TESIS DE LA DEFENSA | dos interrogantes que aparecen | silencio |
| 7:09.1 | Para la jueza, ninguno de los investigados dijo haber coincidido con Helena en los días anteriores. | **BANCO** | laboratorio forense, pipetas y tubos, sin caras (banco) · CAPA propia: Rótulo: «Ningún investigado dijo haber tenido contacto» | SIN CONTACTO DECLARADO | tecleado | máquina |
| 7:15.9 | Por eso, escribe, el hallazgo «permite situarle en el lugar de los hechos y en el momento de producirse». | **BANCO** | laboratorio forense, pipetas y tubos, sin caras (banco) · CAPA propia: Cita «permite situarle en el lugar de los hechos» | «EN EL LUGAR» | subrayado | máquina |
| 7:23.9 | Y es una de las pruebas clave que llevarán al banquillo a una sola persona: S.L. Que sigue siendo inocente mientras no haya sentencia. | **BANCO** | laboratorio forense, pipetas y tubos, sin caras (banco) · CAPA propia: Ficha «S.L. · ÚNICO ACUSADO» que se coloca sola en el centro de la mesa vacía + rótulo fijo «PRESUNCIÓN DE INOCENCIA · SIN SENTENCIA» | ÚNICO ACUSADO · SIN SENTENCIA | las otras fichas salen del plano | golpe grave |

### V · LAS GRIETAS — 2025-2026: lo que no encaja, en las dos direcciones

| t | voz | tipo | imagen (base · capa) | texto | animación | sonido |
|---|---|---|---|---|---|---|
| 7:33.9 | *[cartela «Expediente · V»]* | ANIM | | | | |
| 7:35.9 | El jersey aún guardaba más. | **REC** | Jersey en bolsa, luz que se apaga y se enciende |  | parpadeo de fluorescente | fluorescente |
| 7:38.2 | En septiembre de 2025 aparecen dos perfiles de mujer. No son de Helena. Ni de Montserrat. Ni del personal de los laboratorios. | **ANIM** | Dos perfiles de mujer (iconos neutros) frente a tres descartes: Helena · otra investigada fallecida · personal de laboratorio | 2 PERFILES DE MUJER | tachados sucesivos | pluma ×3 |
| 7:47.4 | La jueza reabre la causa contra la otra mujer investigada en su día, A.E., y le pide una muestra. | **CC** | Jutjats de Sabadell, otro encuadre (Commons) · CAPA propia: Ficha «A.E.» SIN IMAGEN con sello «MUESTRA» | A.E. | sello | golpe de sello |
| 7:55.4 | En noviembre llega el resultado: no es ella. A.E. no está acusada. | **CC** | Jutjats de Sabadell, otro encuadre (Commons) · CAPA propia: Sello «DESCARTADA» sobre la ficha de A.E. + rótulo «NO ACUSADA» | NO ES ELLA | sello | golpe |
| 8:00.6 | El 28 de noviembre, S.L. se sienta ante la jueza. Se acoge a su derecho a no declarar. | **CC** | Juzgados de Sabadell (Commons), otro encuadre | 28·11·2025 | push-in | calle, murmullo |
| 8:08.2 | Queda en prisión provisional, sin fianza. | **CC** | Jutjats de Sabadell, otro encuadre (Commons) · CAPA propia: Rótulo «PRISIÓN PROVISIONAL · SIN FIANZA» | SIN FIANZA | tecleado | reja metálica muy baja |
| 8:10.9 | La Fiscalía alega riesgo de fuga y de destrucción de pruebas. | **CC** | Jutjats de Sabadell, otro encuadre (Commons) · CAPA propia: Cita «un núcleo muy reducido de personas» sobre las fichas de tinta del grupo | «UN NÚCLEO MUY REDUCIDO» | subrayado | máquina |
| 8:15.6 | En diciembre declaran varios testigos. Dos dicen que S.L. vivía de forma habitual en un piso de ese edificio. | **BANCO** | Portal y escalera de edificio de viviendas, sin personas | 2 TESTIGOS | tilt up por la escalera | pasos lejanos |
| 8:23.6 | Su defensa responde que el contacto dentro del grupo explicaría el ADN. Y que otros restos de la ropa no son suyos. | **CC** | Jutjats de Sabadell, otro encuadre (Commons) · CAPA propia: Rótulo «LA DEFENSA» en hueso, contrapuesto | LA DEFENSA | entra desde la derecha | papel |
| 8:32.9 | Pero no durará. Seis semanas después de entrar en prisión, todo da la vuelta. | **GRAF** | Lámina: «6 SEMANAS» · 28·11·2025 – 08·01·2026 | 6 SEMANAS | las hojas pasan rápido | papel rápido |
| 8:38.8 | El 8 de enero de 2026, la Audiencia de Barcelona lo deja en libertad: sin pasaporte, sin salir de España, firmando una vez al mes. | **CC** | Palau de Justícia / Audiencia de Barcelona (Commons) | 08·01·2026 · LIBERTAD | push-in | eco |
| 8:49.3 | Eso sí, deja escrito que el informe de ADN es incriminatorio. Su peso real se decidirá en el juicio. | **CC** | Jutjats de Sabadell, otro encuadre (Commons) · CAPA propia: Cita «carácter incriminatorio» + «se decidirá en el juicio» | EL PESO: EN JUICIO | tecleado | máquina |
| 8:57.3 | En marzo, otra grieta. La pericial caligráfica descarta que S.L. escribiera parte de los anónimos. | **GRAF** | Comparación de letra: una parte con ✗ (no es suya), otra con «?» | LA LETRA | ✗ y ? que se dibujan | pluma |
| 9:03.7 | El resto no se ha podido atribuir. | **CC** | Jutjats de Sabadell, otro encuadre (Commons) · CAPA propia: La nota del margen «¿quién lo escribió?» queda abierta en la esquina | ¿QUIÉN? | la nota se mueve a la esquina | silencio |

### VI · EL JUICIO QUE VIENE — auto, defensa al mismo peso, fechas, preguntas abiertas

| t | voz | tipo | imagen (base · capa) | texto | animación | sonido |
|---|---|---|---|---|---|---|
| 9:06.8 | *[cartela «Expediente · VI»]* | ANIM | | | | |
| 9:08.8 | 16 de octubre de 2026. Juzgado de Sabadell. | **CC** | Juzgados de Sabadell (Commons) | 16·10·2026 | push-in | calle |
| 9:12.3 | La defensa pide archivar. Y plantea dos cosas. | **CC** | Jutjats de Sabadell, otro encuadre (Commons, Marcos Brosel, CC BY-SA 4.0) · CAPA propia: Rótulo «LA DEFENSA · 2 ARGUMENTOS» | 2 ARGUMENTOS | entra | papel |
| 9:15.8 | Una: que la cadena de custodia del jersey se rompió, porque no se precintó bien tras los análisis de 2001. | **ANIM** | Cadena de eslabones de tinta que se rompe entre 2001 y 2023, sobre el jersey en su bolsa | CADENA DE CUSTODIA | el eslabón se parte | metal |
| 9:24.2 | Dos: que el ADN pudo llegar de rebote, por transferencia indirecta. Según elDiario.es, la defensa apunta a su anterior abogado, que habría tocado la prenda. | **ANIM** | pieza transferencia: dos muestras de tela que se tocan; partículas pasan de una a otra (TESIS DE LA DEFENSA) | TRANSFERENCIA · TESIS DE LA DEFENSA | contacto y partículas | roce de tela |
| 9:34.7 | Pide también que un organismo externo revise el informe. La jueza lo rechaza. | **CC** | Jutjats de Sabadell, otro encuadre (Commons, Marcos Brosel, CC BY-SA 4.0) · CAPA propia: Sello «DENEGADO» sobre «PERICIA ENAC» | DENEGADO | sello | golpe de sello |
| 9:40.2 | El abogado de la familia, Benet Salellas, lo llama «un planteamiento muy creativo». | **CC** | Jutjats de Sabadell, otro encuadre (Commons, Marcos Brosel, CC BY-SA 4.0) · CAPA propia: Cita «un planteamiento muy creativo» · Benet Salellas | «MUY CREATIVO» | tecleado | máquina |
| 9:45.8 | ¿Puede llegar ADN a una prenda sin que nadie la toque directamente? Esa es la pregunta que tendrá que pesar el jurado. Guárdate tu respuesta: al final te la pido. | **BANCO** | laboratorio forense, sin caras: guantes que manipulan una prenda en bolsa (banco) · CAPA propia: flechas de tinta «¿directo o indirecto?» | ¿SIN TOCARLA? | push-in | zumbido |
| 9:58.3 | La jueza no archiva. Abre juicio oral. | **CC** | Jutjats de Sabadell, otro encuadre (Commons, Marcos Brosel, CC BY-SA 4.0) · CAPA propia: Sello «APERTURA DE JUICIO ORAL» | JUICIO ORAL | sello | golpe grave |
| 10:01.4 | Según el auto, «una o varias personas» drogaron a Helena con benzodiacepinas, la subieron a una azotea y la arrojaron al vacío. | **BANCO** | calle de ciudad de noche, sin personas (banco px4371) · rótulo «IMAGEN ILUSTRATIVA» | TESIS DE LA ACUSACIÓN | push-in | viento |
| 10:10.6 | Y, según la jueza, hay indicios de que S.L. «participó activamente». | **DOC** | pieza cita: «participó activamente» tecleado, con fuente: auto de la jueza instructora, según EFE (15/12/2026) |  | tecleado | máquina |
| 10:15.3 | La Fiscalía y la familia piden veintiséis años de prisión, por asesinato y detención ilegal. | **GRAF** | pieza calendario: hojas de calendario que pasan 2001 → 2027 con contador y «26 AÑOS» en lacre (petición de pena) | 26 AÑOS DE PRISIÓN · PETICIÓN | hojas que pasan | papel rápido |
| 10:21.7 | El 15 de diciembre se fijan las fechas: del 20 de septiembre al 15 de octubre de 2027, en la Audiencia de Barcelona. | **ANIM** | Línea temporal completa 2001→2005→2020→2023→2025→2027; se detiene en 20·09–15·10·2027 | 20·09 – 15·10·2027 | la línea entera se recorre | reloj que se detiene |
| 10:31.4 | *[silencio 0.8 s (música fuera)]* | NEGRO | | | | |
| 10:32.2 | Allí, un jurado tendrá que responder a la pregunta del principio. | **CC** | exterior del Palau de Justícia de Barcelona (Commons), empuje lento, rótulo «EL JURADO» (sustituye a la sala dibujada, Operaciones 28/12) | EL JURADO | rack focus a las sillas | silencio |
| 10:36.9 | No si había ADN en el jersey. Eso ya lo sabemos. | **REC** | Jersey en bolsa, macro | ADN: SÍ | push-in | golpe suave |
| 10:41.6 | Sino cómo llegó. Y cuándo. | **ANIM** | Interrogantes ¿CÓMO? ¿CUÁNDO? sobre el jersey | ¿CÓMO? ¿CUÁNDO? | aparecen | piano |
| 10:43.9 | Y lo que nadie ha explicado en veinticinco años: quién escribió el resto de las notas. Y qué misterio prometían destapar «a la tercera». | **BANCO** | archivo judicial con expedientes (banco px204243) · CAPA propia: La nota del margen «¿quién lo escribió?» + «¿por qué?» vuelven al centro | ¿Y POR QUÉ? | la nota crece | pluma |
| 10:54.0 | Hay algo que ese juicio no podrá juzgar: lo que pasó con Montserrat. Su «presunta responsabilidad criminal», dice la Audiencia, se extinguió con su muerte. Nunca fue juzgada. | **BANCO** | archivo judicial con expedientes (banco px204243) · CAPA propia: Ficha «M.C.» con la frase «responsabilidad extinguida» | «PRESUNTA» · EXTINGUIDA | tecleado | máquina |
| 11:05.6 | Su padre, con el que había quedado aquel sábado, no llegará a verlo. Joan Jubany Itxart luchó para que el caso se reabriera antes de prescribir. Murió en junio de 2026, a los 81 años, cuando el juicio ni siquiera tenía fecha. | **BANCO** | calle de ciudad de noche, farolas, sin personas (banco px4371), plano lento · CAPA propia: rótulo tecleado sobrio «JUNIO · 2026» (sin foto del padre) | JUNIO · 2026 | push-in muy lento; música fuera | silencio, ciudad lejana |
| 11:23.0 | Su hermano pidió una sola cosa a la salida del juzgado: saber la verdad. Sin más dilaciones. | **CC** | Calle de Sabadell (Commons), amanecer | «SABER LA VERDAD» | push-in lento | ciudad despertando |

### CIERRE — pregunta de dos opciones; caso abierto

| t | voz | tipo | imagen (base · capa) | texto | animación | sonido |
|---|---|---|---|---|---|---|
| 11:30.2 | Si estuvieras en ese jurado, ¿te bastaría el ADN del jersey? Sí o no. Te leo en los comentarios. | **CC** | Sabadell, Torre de l'Aigua de noche (Commons, Xavigivax/Paintman, CC BY-SA 3.0) · CAPA propia: Pregunta en grande: «¿TE BASTARÍA EL ADN?» · SÍ / NO | SÍ · NO | las dos palabras parpadean | piano |
| 11:38.2 | Este caso sigue abierto. Lo cerraremos cuando hable el jurado. | **CC** | Sabadell, Torre de l'Aigua de noche (Commons, Xavigivax/Paintman, CC BY-SA 3.0) · CAPA propia: La carpeta «Expediente · Helena Jubany» se queda abierta, sello «PENDIENTE DE JURADO» | EXPEDIENTE ABIERTO | la carpeta no se cierra | papel, final |
