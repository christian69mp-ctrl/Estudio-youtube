# Laboratorio de paquetes · HP (Helena Jubany) y Jager Explica (aviones) · 29/12/2026

Canal: Estudio (HP + Jager Explica, cada uno por separado) | Proyecto: título + miniatura de 2026-12-28_jubany-juicio y 2026-12-28_aviones-linea-recta | Fase: laboratorio de paquetes (propuesta, sin aprobar)

> **Qué es y qué no es este documento.**
> - Es una **propuesta de Operaciones**: nada de aquí está aprobado por Christian ni sustituye lo que consta en las FICHA o en TITULOS_Y_MINIATURAS (no se ha tocado ningún archivo de los proyectos de canal).
> - **Todas las cifras de clic son [INTERPRETACIÓN]**: el juicio de Claude sobre los mismos 100 perfiles inventados de los paneles D-082 (`2026-12-28_panel_espectadores.md` §2), con el mismo método y el mismo tablero. No son CTR ni una predicción de YouTube. Con segmentos de 5, cada persona mueve 5 puntos en el clic del público objetivo.
> - Las maquetas están hechas **en local con Python/PIL** (0 créditos, sin IA, sin servicios de pago), con las fuentes de cada canal que hay en el repositorio. Son **maquetas de composición y lectura**: sirven para decidir la idea y comprobar el móvil. La imagen final de HP la hace Christian con Gemini (prompts en §3.5 y §4.5). En Explica la maqueta ya es casi la pieza final, porque en ese tema gana el gráfico plano.

## 0. Resumen

| Vídeo | Paquete actual (último panel) | **A recomendada** | Clic A | **B recomendada** | Clic B |
|---|---|---|---|---|---|
| HP · Jubany | «Juicio por Helena Jubany: lo que su jersey NO puede probar» + «ADN: ¿BASTA?» (descrita): **65 %** | **HP1 · la nota anónima + «HELENA JUBANY»** · «Le dejaban notas anónimas. 25 años después, hay juicio» (54) | **75 %** (15/20) [INTERPRETACIÓN] | HP2 · jersey en bolsa + «ADN: ¿BASTA?», ahora renderizada · título actual (58) | 65 % (13/20) [INTERPRETACIÓN] |
| Explica · aviones | «De Madrid a Tokio, lo más corto es por el círculo polar» + «+1.831 KM» polar: **65 %** | **EX1 · «¿A o B?»** · «¿Qué línea es más corta? Tu mapa te engaña» (42) | **75 %** (15/20) [INTERPRETACIÓN] | EX2 · «MAPA: CURVA / GLOBO: RECTA» · «Por qué los aviones no vuelan recto (y tu mapa MIENTE)» (54) | 70 % (14/20) [INTERPRETACIÓN] |

**Veredicto honesto:** las dos A suben 10 puntos, pero **ninguna llega al 90 % de D-082**. En HP, el techo sin caras frente a un tablero con 10 de 12 caras sigue en torno al 75 %. En Explica, el techo lo pone el «ya lo vi» de un tema con vídeos de 28 M y 11,7 M. Esa decisión (si el 90 % de clic se exige igual en estos temas) sigue siendo de Christian **[PENDIENTE]**, como ya dejaron escrito los paneles del 28/12.

Archivos:
- Maquetas: `ESTUDIO/REVISIONES/paquetes_2026-12-29/HP/` (HP1, HP2, HP3) y `.../Explica/` (EX1, EX2, EX3), 1280×720.
- Prueba a 168 px junto a 5 miniaturas del tablero: `.../HP/PRUEBA_168px_1x.png` (tamaño real) y `_x3.png` (ampliada sin suavizar); lo mismo en `.../Explica/`.
- Scripts para regenerarlas: `.../scripts/maquetas_hp.py`, `maquetas_explica.py`, `prueba_168.py`.

---

## 1. Método

1. **Diagnóstico** sobre los tableros `ESTUDIO/REFERENCIAS_TANDA2/HP_Jubany.*` y `Explica_aviones_mapas.*` (12 vídeos más vistos, búsqueda pública del 28/12; vistas [HECHO] según esos archivos), `00_PATRONES.md` y `PAQUETES_VIRALES_01-01.md`. He listado palanca por palanca, no solo «tienen caras».
2. **8 conceptos por vídeo**, cada uno con una estrategia distinta. Títulos contados con código (tildes y signos incluidos), todos ≤ 60.
3. **3 maquetas por vídeo** de los 3 mejores conceptos, con los límites: sin caras, sin logos, sin nada falso, presunción de inocencia en HP, tipografía y paleta del ESTILO.md de cada canal:
   - **HP:** EB Garamond ExtraBold en hueso con contorno negro y la palabra clave en lacre, círculo a pluma en lacre, sello «LA ESPAÑA MALDITA», mesa oscura con sombras frías y luz cálida (ESTILO.md, D-044; GUIA_ESTILO). Ni amarillo ni Inter.
   - **Explica:** Fredoka Bold (MARCA/fuentes), amarillo de subrayador, rojo coral, mar azul y tierra crema, el mismo lenguaje de la miniatura vigente; rutas reales calculadas con pyproj (WGS 84) sobre Natural Earth.
   - **Material:** en HP no hay clips en el repositorio (`MATERIAL/clips` no está en git) y los fotogramas de las hojas de montaje son de 384 px y de dibujo a línea, así que todo se ha generado por código (punto del jersey, bolsa, nota con letra Caveat, papeleta). En Explica he usado los datos del proyecto (geodésica y loxodrómica de `calculos.py`), he comprobado fotogramas de la animática v10 con ffmpeg y he dibujado el globo en proyección ortográfica propia.
4. **Prueba a 168 px**: las 3 maquetas mezcladas con 5 miniaturas del tablero, cada una con su título en dos líneas, como un feed de móvil.
5. **Panel**: mismos 100 perfiles, mismos segmentos objetivo que los paneles anteriores (HP: S03, S05, S06 y S19; Explica: S01, S02, S03 y S09), misma situación (feed o sugeridos en móvil junto al tablero). Base de comparación: panel HP montaje v4 (65 %) y panel Explica v8 (65 %).

---

## 2. Diagnóstico: por qué la competencia gana el clic

### 2.1 HP · Helena Jubany
La cara de Helena aparece en 10 de 12, sí. Pero debajo hay otras palancas, y varias SÍ las podemos usar:

| Palanca | Quién la usa | ¿La podemos usar? |
|---|---|---|
| **El nombre en grande, «HELENA JUBANY»** (reconocimiento: quien vio Crims o TWP lo reconoce antes de leer el título) | 6 de 12 (Black Mango, Criminalista Nocturno, Martha Caballero, Animales Humanos, Lada, Francesca) | **Sí, y no lo hacemos.** Ninguna de nuestras miniaturas lleva el nombre. Es el fallo más barato de arreglar. |
| **El objeto raro y humano: la nota manuscrita** («Helena ¡sorpresa!» bajo la foto, con círculo rojo) | Criminalista Nocturno (547 K), Martha Caballero (219 K, título «cartas anónimas, engaño…») | **Sí.** Es el sustituto natural de la cara: letra a mano = una persona detrás, sin enseñar a nadie. Tenemos citas literales verificadas en el guion. |
| **Novedad y noticia: «¡HAY JUICIO!»** | Animales Humanos (146 K en 1 mes, la mejor velocidad del tablero) | Sí: el juicio con jurado de sept. 2027 está verificado (FICHA §10). |
| **Tiempo transcurrido: «25 AÑOS DESPUÉS»** | Francesca (58 K en 2 meses) | Sí, pero el marco «25 años + jersey» ya está saturado (PAQUETES_VIRALES §3). Mejor en el título que en la miniatura. |
| **Misterio sin resolver / «¿quién?»** | TWP («caso sin resolver décadas después», 3,6 M), Lada, Félix Ríos | Solo como pregunta que el vídeo cierra. «¿Quién lo hizo?» no lo podemos prometer (no hay sentencia). |
| **Emoción leída en una cara** (presentadora con las manos en la cara, Carles Porta) | TWP, Martha Caballero, Animales Humanos | No (ni víctimas ni investigados, y no tenemos presentador). |
| **Acusación visual: «SOSPECHOSO» con círculo sobre una foto** | Lada (89 K) | **No:** rompe la presunción de inocencia. |
| **Código visual de suceso** (cinta amarilla, «TOP SECRET», carpeta) | Martha, Lada | Parcial: el sello, el precinto lacre y la carpeta ya son nuestro equivalente. |

**Por qué nuestro paquete actual se queda en el 65 %** [INTERPRETACIÓN]:
1. «ADN: ¿BASTA?» habla a quien ya conoce el caso y la genética (S05, S10). A quien no lo conoce (S06) le da una pregunta técnica sobre una prenda, sin persona ni misterio.
2. El nombre no está en la miniatura, que es justo lo que hace reconocible a 6 de las 12 del tablero; S19 (mayores) busca «la foto de la chica o el titular» y no encuentra ni lo uno ni lo otro.
3. El jersey es el objeto correcto para el payoff, pero en el feed compite con el jersey de Francesca, que además lleva cara y «25 AÑOS DESPUÉS».

### 2.2 Explica · aviones y mapas
Aquí no gana la cara (solo 2 de 12 la llevan). Gana el gráfico plano, y estas son sus palancas:

| Palanca | Quién la usa | ¿La usamos? |
|---|---|---|
| **La pregunta de la búsqueda escrita en la miniatura** («¿POR QUÉ LOS AVIONES NO VUELAN EN LÍNEA RECTA?», «WHY AIRPLANES DON'T FLY STRAIGHT?») | GENIAL (661 K), Bright Side (1,8 M) | No; ya la lleva el título, y en la miniatura sería repetirlo. |
| **Prohibición o ausencia: lo que NO pasa** («NO PLANES OVER THE PACIFIC», «PROHIBIDO EL PASO» con señal) | Bright Side (28,2 M), Aero Curiosidades (1,6 M) | No aplica literal (sería falso), pero el mecanismo («algo raro que no cuadra») sí. |
| **Contraste binario con ✓/✗** («RECTO ✗ / CURVO ✓») | Eze Martínez (2,7 M) | **No, y es lo que más falta.** Nuestro «+1.831 KM» obliga a saber a qué línea se refiere; a 168 px el ojo lo pega a la curva amarilla (la más llamativa, con el avión) y se lee al revés: «la curva es 1.831 km más larga». |
| **Revelación del mapa tramposo** («TAMAÑO REAL», «¡LOS MAPAS MIENTEN!») | ¿Y si? (11,7 M), General Knowledge (2,8 M), Un Mundo Inmenso (2,0 M) | Solo en el título («tu mapa MIENTE»). |
| **Dato concreto y raro de hora o lugar** («¿POR QUÉ DE NOCHE?» + «3AM») | Aero Curiosidades (3,7 M) | Tenemos uno mejor y nadie lo usa: la línea más corta Madrid-Tokio pasa **a ~5 km de Estocolmo**. |
| **Avión realista grande** | Aero Curiosidades | No: llevaría logo de aerolínea y, además, el avión sobre la ruta sugiere un vuelo real que hoy no existe (desde 2022 evitan Rusia). |
| **Implicar al espectador** (pregunta directa, «¿cuál?») | Nadie en el tablero | **Hueco.** Un quiz visual de dos líneas es lo único que no hace ninguno. |

**Por qué nuestro paquete actual se queda en el 65 %** [INTERPRETACIÓN]: las 7 personas del objetivo que no pulsan dicen «otro de mapas» o «círculo máximo, ya lo sé» (panel v8 §2). El paquete actual responde en la propia miniatura (curva + cifra) en vez de hacer que el espectador se moje, y la cifra se lee ambigua.

---

## 3. Historias Prohibidas · Helena Jubany

### 3.1 Ocho conceptos (título + miniatura)

| # | Estrategia | Título (car.) | Miniatura | Riesgos / veracidad |
|---|---|---|---|---|
| **1** | **Objeto humano + nombre** | **Le dejaban notas anónimas. 25 años después, hay juicio** (54) | Nota manuscrita real (cita literal F21: «A la tercera te destaparemos el misterio») con círculo lacre en «A la tercera»; botella de cristal blanca desenfocada detrás; **«HELENA» hueso / «JUBANY» lacre** | Cita literal de la prensa, rotulada RECREACIÓN. Las notas salen en el 0:59 y el 1:42; el gancho dice «dos regalos anónimos» en el 0:10. No nombra ni insinúa a nadie. |
| **2** | Objeto prueba + pregunta (actual, ahora renderizado) | Juicio por Helena Jubany: lo que su jersey NO puede probar (58) | Jersey extendido dentro de la bolsa de pruebas, etiqueta «PRUEBA · DIC 2001», círculo lacre «zona aprox.»; **«ADN:» / «¿BASTA?»** | El de la FICHA §17. Cumple presunción. |
| **3** | Pregunta al espectador | 25 años después, un jurado juzgará el caso Helena Jubany (56) | Jersey en bolsa + papeleta con «¿BASTA ESTA PRUEBA?» y dos casillas vacías SÍ / NO; **«¿TE BASTARÍA?»** | Es la pregunta del cierre del vídeo. Casillas vacías, sin nombres. Jurado: [HECHO] F14. |
| 4 | Dato absurdo y cierto | Una horchata, dos anónimos y un juicio: Helena Jubany (53) | Botella de cristal con bebida blanca y nota atada al cuello, «CON SOMNÍFEROS» | Ojo: los somníferos iban en el ZUMO del 9/10, no en la horchata (F20/F21). El texto tendría que ser «2.º REGALO: SOMNÍFEROS» o cambiar la botella por un brik. Riesgo de mezclar. |
| 5 | Contraste antes/después | Helena Jubany: de caso archivado a juicio por asesinato (55) | Carpeta partida en dos: «ARCHIVO PROVISIONAL · 2005» en sepia / «JUICIO · SEPT 2027» en lacre | Cierto (F14). Pero a 168 px son dos sellos de papel: poco objeto. |
| 6 | Número / tiempo | El ADN de un jersey guardado 25 años llega a juicio (51) | Etiqueta de pruebas en macro con «DIC 2001» enorme y la fecha del juicio tachando encima | Es el marco saturado de Francesca (PAQUETES_VIRALES §3). |
| 7 | Cita como título | «A la tercera te destaparemos el misterio»: Helena Jubany (57) | Jersey en bolsa con «¿QUÉ MISTERIO?» | Muy intrigante, pero el vídeo dice en el 10:43 que nadie sabe qué misterio prometían: riesgo de decepción en quien pulsa por eso. |
| 8 | Mapa / lugar | Helena Jubany: 25 años esperando este juicio (44) | Mapa OSM de Sabadell en sepia con chincheta lacre y «SABADELL · 2001» | Débil a 168 px (mapa = ruido), y el panel v4 ya penalizó los lugares confundibles con el real. |

**Las 3 que se maquetan:** 1 (la palanca nueva más fuerte), 2 (el control, ahora visible) y 3 (la estrategia de pregunta, distinta de las otras dos).

### 3.2 Maquetas

| | Archivo | Qué comprobar |
|---|---|---|
| HP1 | `paquetes_2026-12-29/HP/HP1_nota_HELENA_JUBANY.jpg` | Nota + círculo a la izquierda, nombre enorme abajo a la derecha, sello arriba. Rótulo «RECREACIÓN · TEXTO LITERAL DE LA PRENSA». |
| HP2 | `paquetes_2026-12-29/HP/HP2_jersey_ADN_BASTA.jpg` | El jersey ya se lee como jersey (silueta en T y punto visible), dentro de la bolsa con precinto lacre «EVIDENCIA · NO ABRIR». |
| HP3 | `paquetes_2026-12-29/HP/HP3_papeleta_TE_BASTARIA.jpg` | Jersey en bolsa + papeleta SÍ/NO; texto a la derecha. |

[LIMITACIÓN] El punto del jersey y la mesa son procedurales: sirven para la composición y la lectura, no como imagen final (D-072 pide que no parezca IA ni render; la final, con Gemini o foto de Christian).

### 3.3 Prueba a 168 px (`HP/PRUEBA_168px_x3.png`)
Feed mezclado: TWP (3,6 M), HP1, Criminalista Nocturno, HP2, Martha Caballero, HP3, Animales Humanos, Francesca.
- **HP1 · se lee.** «HELENA JUBANY» es lo segundo más legible de la fila, después del nombre de Criminalista; la nota con el círculo se ve como «papel escrito a mano», y «A la tercera» casi se lee. Es la única nuestra que «rima» con las ganadoras (nombre + objeto con círculo) sin cara.
- **HP2 · se lee, pero es frío.** «ADN: ¿BASTA?» se lee bien y el jersey se reconoce. Al lado de 5 caras, es la más apagada: no hay persona ni misterio.
- **HP3 · se lee el texto, no la papeleta.** «¿TE BASTARÍA?» se lee; las casillas SÍ/NO, apenas. Sin el título no se sabe de qué va.

### 3.4 Panel (mismos perfiles, mismo objetivo: S03, S05, S06, S19) · todas las cifras [INTERPRETACIÓN]

| Paquete | S03 | S05 | S06 | S19 | **Clic objetivo** | General* |
|---|---|---|---|---|---|---|
| Base: panel montaje v4 (descrita) | 2 | 5 | 3 | 3 | 65 % | 19 % |
| **HP1** nota + nombre · «Le dejaban notas anónimas…» | 3 | 4 | 4 | 4 | **75 %** (15/20) | 21 % |
| **HP2** jersey · «Juicio por Helena Jubany: lo que su jersey…» | 2 | 5 | 3 | 3 | **65 %** (13/20) | 19 % |
| **HP3** papeleta · «25 años después, un jurado juzgará…» | 1 | 5 | 3 | 3 | **60 %** (12/20) | 18 % |

\* General: los 100 perfiles; además del objetivo, pulsan sobre todo S10, S11, S14 y S20 (S14 sube con HP1 por las notas; S09 baja sin «ADN»).

**Quién cambia y por qué** [INTERPRETACIÓN]:
- **HP1:**
  - S03: Paula (ve TWP) pulsa por el nombre + «hay juicio»; Aitana y Rubén, por la nota («esto da mal rollo»). Dani y Álex siguen sin pulsar: sin cara ni acción.
  - S05: Sergio, Laura, Marina e Iván pulsan («hay juicio» es la novedad). **Noelia NO**: «lo de las notas ya me lo sé». Pierde 1 frente a la base, porque HP1 no lleva el ángulo nuevo del ADN.
  - S06: es donde más sube. Valeria, Marisol y Andrea siguen; **Sofía entra** («notas anónimas» es un misterio universal, no necesita saber quién es Helena, y desaparece el problema de «jersey» = camiseta en América). Camilo sigue eligiendo la cara.
  - S19: Pilar, Antonio y Carmen siguen; **Maribel entra** por el nombre grande («ese caso lo vi en la tele»). José Luis sigue buscando la foto.
- **HP2:** mismas personas que en el panel v4. Renderizada confirma la descripción: el jersey se reconoce (le quita la duda a Valeria), pero no gana a nadie nuevo.
- **HP3:** S05 pulsa entero (les encanta juzgar; Noelia vuelve). Pero en S03 solo Paula: Aitana y Rubén ven «un formulario». Y el título sin objeto pierde a quien no conoce el caso.

**30 s del público que entra con HP1** [INTERPRETACIÓN]: el gancho da en el 0:10 «dos regalos anónimos… el segundo llevaba somníferos» y en el 0:26 el jurado de 2027, así que la promesa del título se cumple antes del 0:30. La nota exacta de la miniatura llega en el 1:42 (no rompe D-073: no es el payoff, es una pista). Estimo el 30 s en 93 % (14/15), igual que ahora. Mejora opcional para el chat de HP, **sin tocar nada aquí**: que el 0:10 diga «dos regalos anónimos, con notas sin firma», para que la palabra del título suene antes del 0:30.

### 3.5 Recomendación HP

```
Historias Prohibidas · Helena Jubany (juicio) · fecha de salida pendiente (D-083: sale cuando pase las pruebas)
TÍTULO A: Le dejaban notas anónimas. 25 años después, hay juicio (54 caracteres)
TÍTULO B: Juicio por Helena Jubany: lo que su jersey NO puede probar (58 caracteres)
MINIATURA A · texto «HELENA» (hueso) / «JUBANY» (lacre) · nota «A la tercera te destaparemos el misterio» con círculo lacre
MINIATURA B · texto «ADN:» (hueso) / «¿BASTA?» (lacre) · jersey en bolsa de pruebas (FICHA §17)
Por qué gana A: sustituye la cara por la única otra cosa humana del tablero (letra a mano + nombre) y es la que más sube a quien no conoce el caso (S06, S19).
```

- **Cómo probar:** A = título A + miniatura A; B = título B + miniatura B. Si el canal tiene Probar y comparar de títulos, se prueban como dos paquetes completos. Regla de las 48 h sin cambios (D-072).
- **Por qué B y no HP3:** B es una idea distinta de A (prueba contra persona), mide la hipótesis del «ángulo nuevo» para el público experto, y es el paquete que ya llevan el guion y el fotograma 1. HP3 queda de reserva.
- **Búsqueda:** el título A no lleva el nombre; la miniatura sí. El B sí lo lleva. [INTERPRETACIÓN] En el arranque, este vídeo vive del feed y de sugeridos, donde la miniatura lleva el nombre; en búsqueda, el nombre va en la descripción y en las etiquetas.

**Prompt Gemini · A (Christian hace la imagen; el texto de la nota y los rótulos los pongo yo encima con `maquetas_hp.py`, para que la cita sea exacta):**
```
Fotografía cinematográfica en formato horizontal 16:9, 1280x720.
Sujeto único: una hoja pequeña de papel pautado, doblada por la mitad y ya amarillenta, escrita a mano con bolígrafo azul en tres renglones de trazo ilegible, apoyada sobre una mesa de madera oscura; detrás, desenfocada, una botella de cristal sin etiqueta con una bebida blanca, años 2000.
Encuadre: plano medio corto cenital ligeramente inclinado, la hoja en el tercio izquierdo ocupando la mitad del alto; deja espacio libre oscuro en la mitad derecha y abajo a la derecha para texto.
Luz: lámpara de escritorio cálida desde la izquierda sobre el papel, el resto en penumbra azul fría; contraste alto; sombras frías y luces cálidas, un único acento rojo oscuro (un hilo o un lápiz rojo junto a la hoja).
Fondo: simple y desenfocado, sin elementos que distraigan.
Estilo: foto real con cámara réflex, 50 mm, grano fino, sin aspecto de IA, sin texto legible, sin logotipos, sin marcas, sin personas, sin manos, sin caras.
```

**Prompt Gemini · B (actualiza el de FICHA §3 al diseño de §17):**
```
Fotografía editorial cinematográfica en formato horizontal 16:9, 1280x720.
Sujeto único: un jersey de punto grueso de mujer, color crudo y envejecido, extendido de frente dentro de una bolsa de pruebas policial de plástico transparente con cierre, con una manga y el cuello asomando fuera de la bolsa; cinta de precinto rojo oscuro en diagonal; etiqueta blanca impresa en blanco, sin texto.
Encuadre: plano cenital ligeramente inclinado; la bolsa ocupa dos tercios del alto en el tercio izquierdo; deja libre y oscura la mitad derecha para texto.
Luz: un solo foco frío desde arriba a la izquierda, reflejo suave en el plástico, resto en penumbra azul-gris; contraste alto; la textura del punto muy visible.
Fondo: mesa de laboratorio de acero desenfocada, casi negra.
Estilo: foto real con cámara réflex, 50 mm, grano fino, sin aspecto de IA, sin texto legible, sin logotipos, sin marcas, sin personas, sin manos, sin caras.
```

---

## 4. Jager Explica · por qué los aviones no vuelan recto

### 4.1 Ocho conceptos (título + miniatura)

| # | Estrategia | Título (car.) | Miniatura | Riesgos / veracidad |
|---|---|---|---|---|
| **1** | **Pregunta al espectador (quiz)** | **¿Qué línea es más corta? Tu mapa te engaña** (42) | Mapa de Mercator; recta roja discontinua con la etiqueta **A** y curva amarilla con la **B**; «¿CUÁL ES MÁS CORTA?» pequeño y **«¿A o B?»** enorme | Sin avión sobre la ruta (quita el riesgo de «este es el vuelo real»). Respuesta en el 0:00-0:22 (B, +1.831 km la A); el porqué, en el 6:52 (D-073 ✓). |
| **2** | **Contraste antes/después (mapa ↔ globo)** | **Por qué los aviones no vuelan recto (y tu mapa MIENTE)** (54) | Pantalla partida: **MAPA** (la ruta sale «CURVA») / **GLOBO** ortográfico centrado en la ruta (la misma ruta sale «RECTA» y la del mapa se curva) | Es geometría exacta: en proyección ortográfica, un círculo máximo visto de frente es una recta. Captura la búsqueda de 2,7 M. |
| **3** | **Dato absurdo y cierto + objeto en el mapa** | **De Madrid a Tokio, lo más corto pasa por Suecia** (47) | Mapa de Madrid a Tokio, círculo rojo sobre Estocolmo, **«¿POR AQUÍ?»** | [CÁLCULO PROPIO, pyproj WGS 84] La geodésica MAD-NRT pasa a 4,7 km de Estocolmo (coincide con C16 y con la voz: «pasa rozando Estocolmo»). Solo cierto desde Madrid (por eso el título lo nombra). |
| 4 | Revelación del tamaño | Groenlandia NO es tan grande: tu mapa te miente (47) | Groenlandia y África del mismo tamaño en Mercator, «¿IGUALES?» | **Rompe D-073:** Groenlandia se resuelve en el ~3:00 (25 %). Y desplaza la promesa del vídeo. |
| 5 | Contradicción pura | Esta curva es MÁS CORTA que la línea recta (42) | El mismo gráfico con «✓ MÁS CORTA» señalando la curva | Ya estaba como alternativa (PAQUETES_VIRALES). Da la respuesta en la miniatura: abre menos. |
| 6 | Objeto histórico | El mapa de 1569 que todavía te engaña en el móvil (49) | Mapa de Mercator 1569 (Commons, dominio público) con «EL CULPABLE» y un móvil encima | Cierto (payoff en el 6:52). A 168 px el grabado es ruido; Christian ya rechazó «grabado pequeño sin contexto». |
| 7 | Número imposible por comparación | Madrid-Tenerife: 1 km. Madrid-Tokio: 1.831 km de engaño (55) | Dos rutas en dos paneles con «1 KM» / «1.831 KM» | Cierto (bloque 4). Título-lista y cifras duplicadas con la miniatura: se repiten. |
| 8 | Sin cambios (control) | De Madrid a Tokio, lo más corto es por el círculo polar (55) | `A_mas1831km_polar.jpg` | Es el P1 vigente (65 %). La cifra se lee pegada a la curva. |

**Las 3 que se maquetan:** 1, 2 y 3 (pregunta, contraste y dato raro: tres palancas distintas y ninguna rompe D-073).

### 4.2 Maquetas

| | Archivo | Qué comprobar |
|---|---|---|
| EX1 | `paquetes_2026-12-29/Explica/EX1_A_o_B.jpg` | Las letras A/B en círculos de color sobre cada línea; «¿A o B?» en amarillo, Fredoka. |
| EX2 | `paquetes_2026-12-29/Explica/EX2_MAPA_GLOBO.jpg` | Izquierda, Mercator con la curva; derecha, globo ortográfico donde la amarilla es recta y la roja se curva. Pastillas «MAPA»/«GLOBO», textos «CURVA»/«RECTA». |
| EX3 | `paquetes_2026-12-29/Explica/EX3_POR_AQUI_Estocolmo.jpg` | Círculo rojo a pluma sobre Estocolmo, etiqueta pequeña, «¿POR AQUÍ?». |

### 4.3 Prueba a 168 px (`Explica/PRUEBA_168px_x3.png`)
Feed mezclado: Bright Side (28 M), EX1, ¿Y si? «TAMAÑO REAL», EX2, Eze Martínez, EX3, Un Mundo Inmenso, GENIAL.
- **EX1 · se lee de un golpe.** «¿A o B?» es el texto más grande de toda la fila y las dos letras de color se ven sobre sus líneas. «¿CUÁL ES MÁS CORTA?» se lee justo. Es la única que hace una pregunta al espectador.
- **EX2 · se lee la idea.** «CURVA | RECTA» y las dos pastillas se leen; el globo se entiende como globo. Es la que más «demuestra». La silueta del continente en el globo no se reconoce a este tamaño (es Eurasia vista desde el norte); no hace falta.
- **EX3 · se lee el texto, el sitio no.** «¿POR AQUÍ?» y el círculo se leen; «ESTOCOLMO», no. Necesita el título para funcionar (el título dice «Suecia», así que funciona como pareja).

### 4.4 Panel (mismos perfiles, mismo objetivo: S01, S02, S03, S09) · todas las cifras [INTERPRETACIÓN]

| Paquete | S01 | S02 | S03 | S09 | **Clic objetivo** | General |
|---|---|---|---|---|---|---|
| Base: panel v8 (P1 + `A_mas1831km_polar`) | 4 | 2 | 3 | 4 | 65 % | 23 % |
| **EX1** «¿A o B?» · «¿Qué línea es más corta?…» | 5 | 4 | 3 | 3 | **75 %** (15/20) | 26 % |
| **EX2** «MAPA/GLOBO» · «Por qué los aviones no vuelan recto (y tu mapa MIENTE)» | 4 | 3 | 3 | 4 | **70 %** (14/20) | 24 % |
| **EX3** «¿POR AQUÍ?» · «De Madrid a Tokio, lo más corto pasa por Suecia» | 3 | 2 | 4 | 5 | **70 %** (14/20) | 24 % |

**Quién cambia y por qué** [INTERPRETACIÓN]:
- **EX1:**
  - S01: entra **Nerea** («es como un acertijo»); Lucía, Hugo, Carla e Izan siguen.
  - S02: entran **Valentina y Mateo**: el quiz no depende de Madrid ni de Tokio, que era su objeción («Madrid-Tokio no me dice nada»). Ximena sigue con «No planes over the Pacific».
  - S03: Dani, Álex y Rubén; Aitana y Paula siguen sin pulsar.
  - S09: **pierde a Diego** («es la B, obvio; quiz para niños»). Andrés, Julia y Martín pulsan (Martín: «lo pongo en clase»).
- **EX2:** S02 gana a Valentina (la imagen se entiende sin conocer las ciudades). En S09 se quedan los 4 de la base: la prueba del globo es lo que les gusta. Catalina sigue con «ya lo sé».
- **EX3:** es la mejor para S09 (**entra Catalina**: «sabía lo del círculo máximo, no lo de Estocolmo») y para S03 (**entra Aitana**: «¿por Suecia? venga ya»). Pero en S02 no gana a nadie (Madrid no les dice nada) y en S01 pierde a Izan (a 168 px no ve qué hay dentro del círculo).

**30 s del público que entra con EX1** [INTERPRETACIÓN]: el quiz se responde en el 0:00 («Esta línea no es recta. Y aun así, es el camino más corto») y en el 0:19 («Su "recta" sería 1.831 kilómetros más larga»). Quien pulsó para adivinar recibe la respuesta enseguida y, a la vez, la pregunta mayor («El que se equivoca es tu mapa… ¿El culpable? Un mapa de 1569»). Estimo el 30 s en 93 % (14/15): Nerea es el riesgo («ya lo sé, era la B»). El payoff (Mercator) sigue en el 6:52 (D-073 ✓).

### 4.5 Recomendación Explica

```
Jager Explica · aviones y mapas · fecha de salida pendiente (D-083)
TÍTULO A: ¿Qué línea es más corta? Tu mapa te engaña (42 caracteres)
TÍTULO B: Por qué los aviones no vuelan recto (y tu mapa MIENTE) (54 caracteres)
MINIATURA A · texto «¿A o B?» (+ «¿CUÁL ES MÁS CORTA?» pequeño) · mapa con la recta A roja y la curva B amarilla
MINIATURA B · texto «CURVA» / «RECTA» (+ pastillas «MAPA» / «GLOBO») · pantalla partida mapa ↔ globo
Por qué gana A: es la única del tablero que hace jugar al espectador y no depende de conocer Madrid ni Tokio (sube S01 y S02, el grueso del objetivo).
```

- **Cómo probar:** A = título A + EX1; B = título B + EX2. B mide la búsqueda (2,7 M con esa consulta) frente al quiz para sugeridos. EX3 queda de reserva para la 3.ª variante de Probar y comparar.
- **Pieza final:** en este tema gana el gráfico plano (excepción a D-072 ya registrada en `00_PATRONES.md`), así que **EX1 y EX2 pueden salir tal cual del script** (`python3 maquetas_explica.py <carpeta>`), sin Gemini. Ajuste recomendado antes de cerrar: subir «¿CUÁL ES MÁS CORTA?» de 62 a 70 px para que aguante la miniatura más pequeña de la barra lateral.
- **Fotograma 1 (D-078):** si gana EX1, el primer plano del vídeo tendría que enseñar las dos líneas A/B. Es un cambio del chat de Explica, no de aquí.

**Prompts Gemini (solo si Christian quiere una versión ilustrada; la recomendada es la de código):**

A:
```
Ilustración vectorial plana en formato horizontal 16:9, 1280x720.
Sujeto único: un mapa del mundo en proyección de Mercator, de Europa occidental a Japón, con dos rutas entre Madrid y Tokio: una línea recta roja discontinua y un arco amarillo grueso con contorno negro que sube hacia el norte de Rusia; en cada ruta, un círculo grande con una letra (A en la roja, B en la amarilla).
Encuadre: el mapa a sangre; las dos rutas en la mitad superior; deja libre el tercio inferior para texto.
Luz: plana, sin sombras; contraste alto; colores: mar azul #2478D6, tierra crema #ECE6D6, amarillo #FFD400, rojo #E82A2A, contornos negros.
Fondo: solo el mapa, sin cuadrícula ni elementos que distraigan.
Estilo: gráfico limpio de divulgación, líneas nítidas, sin aspecto de IA, sin más texto que las letras A y B, sin logotipos, sin marcas, sin aviones, sin personas.
```

B:
```
Ilustración vectorial plana en formato horizontal 16:9, 1280x720.
Sujeto único: pantalla partida en dos mitades separadas por una línea negra. Izquierda: mapa plano de Mercator con un arco amarillo de Madrid a Tokio y una recta roja discontinua. Derecha: un globo terráqueo visto desde encima del norte de Rusia, sobre fondo crema, donde la misma ruta amarilla es una línea recta y la roja discontinua se curva.
Encuadre: cada mitad centrada; deja una franja libre arriba y otra abajo en cada mitad para texto.
Luz: plana, con una sombra muy suave en el borde del globo; contraste alto; colores: mar azul #2478D6, tierra crema #ECE6D6, fondo crema #F6F1E4, amarillo #FFD400, rojo #E82A2A, contornos negros.
Fondo: simple, sin elementos que distraigan.
Estilo: gráfico limpio de divulgación, sin aspecto de IA, sin texto, sin logotipos, sin marcas, sin aviones, sin personas.
```

---

## 5. Límites y pendientes
- **[PENDIENTE] Christian:** aprobar o no cada A/B; decidir si el 90 % de clic de D-082 se aplica igual a estos dos temas (los dos paneles del 28/12 ya lo plantearon).
- **[LIMITACIÓN]** Las cifras salen de un panel simulado con 20 personas por objetivo. Una persona = 5 puntos. Los 10 puntos de subida son 2 personas.
- **[LIMITACIÓN]** HP se ha juzgado sobre maquetas procedurales. Si la imagen de Gemini sale con aspecto de IA, HP1 pierde lo que gana: hay que volver a pasar la prueba de 168 px con la imagen final.
- **Presunción (HP):** ninguna de las tres maquetas nombra, insinúa ni señala a nadie; solo aparece el nombre de la víctima, como en 6 de las 12 del tablero.
- **No tocado:** ningún archivo de `CANALES/`. Si se aprueban, el chat de cada canal actualiza su FICHA / TITULOS_Y_MINIATURAS y Operaciones lo apunta en `ESTUDIO/CONTROL_SUBIDAS.md` (skill §5).
