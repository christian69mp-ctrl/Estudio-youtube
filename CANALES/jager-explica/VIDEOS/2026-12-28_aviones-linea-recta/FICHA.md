# FICHA · «Por qué los aviones no vuelan en línea recta (y tu mapa te miente)»

- **Canal:** Jager Explica
- **Estado:** en investigación (fase 1 de D-ESTUDIO-062). Aprobado por Christian en D-ESTUDIO-070 (28/12/2026).
- **Publicación:** viernes 01/01/2027 a las 19:00 (D-ESTUDIO-069/070). El piloto del asteroide sale hoy, 28/12, a las 19:00, y se mide el 29/12 a las 21:00 y el 30/12. El definitivo, sin subtítulos grabados y con su .srt, va a Operaciones antes del 31/12 a las 12:00.
- **Formato:** «el mapa contra el globo», una sola pregunta explicada a fondo, de 12-13 min. Es un formato nuevo en el canal: ni «¿y si…?», ni contrarreloj, ni suceso trasladado a España.
- **Separación de canales:** es un vídeo de mapas y geometría, no de aviación. Sin cabinas, aerolíneas, incidentes ni vientos (eso es terreno de Jager Aviación).
- **Voz:** autorizada por D-ESTUDIO-070 cuando Operaciones apruebe el guion. **Tiene que ser EXACTAMENTE la del piloto del asteroide** (D-ESTUDIO-071, Christian: «las voces deben ser las mismas que en los anteriores»):
  - ElevenLabs, voz **«Pablo – Amigable y Explicativa»**, `voice_id 6X3rSPfxjGvtcD9GxQcW`;
  - modelo **`eleven_v4`**;
  - **ajustes por defecto**: el piloto no pasó `voice_settings`, y aquí tampoco se pasan;
  - una toma por bloque (`generations_count 1`);
  - el texto, en bloques de ~1.000-1.500 caracteres, como `AUDIO/bloques.json` del piloto.
  - Flujo del piloto en ElevenLabs: `aV3W3RwV8pBDIkltSbQz`. No se cambia de voz sin permiso de Christian.
- **Documentos:** `FASE1_INVESTIGACION.md` y `MONTAJE/calculos.py`, que reproduce las cifras con datos abiertos.
- **Fases:** la 1 y la 2 tienen el OK de Operaciones (28/12/2026); la 3 y la 4 están entregadas para revisión. `FASE2_GUION_CRONOMETRADO.md` se genera con `guion_fase2.py`.
- **D-ESTUDIO-073 (dato clave después de la mitad):** el porqué (Mercator y la esfera) empieza en el **minuto 6:52**, el 54 % de un total de unos 12:49. Antes solo se enseña el efecto: el viaje, el hilo, los tamaños y las cifras desde España. Hay un re-gancho de la mitad en el 6:45.

- **28/12 · D-ESTUDIO-074** (Christian, por medio de Operaciones): «el doble y el triple de calidad» y un canal «más alegre y más contento». Propuesta en `PROPUESTA_TONO_ALEGRE.md`, pendiente del OK de Operaciones. La voz sigue esperando el OK de Christian en este chat.
- **28/12 · Tono alegre APROBADO por Operaciones y aplicado** a `AUDIO/bloques.json` (10.136 caracteres). Condiciones: el humor va siempre después del dato; la música la escucha una persona antes del render; el momento de la explicación (≥ 50 %) se mide con la voz real.

## Prueba del clic y de retención (D-ESTUDIO-075) · 28/12

**Supuesto:** la audiencia del canal no está confirmada en `IDENTIDAD.md`. Las dos personas tipo son [HIPÓTESIS] y salen del público que ven los canales de referencia (Bright Side ES, ¿Y si?, Eze Martínez).

**1. Clic (T1 + miniatura A, en el móvil, al lado de Bright Side, ¿Y si? y Eze):**
- **¿Pulsaría yo?** Sí.
- **¿10 y 100 personas del público del canal?** Sí, más del 90 % de quienes vean la miniatura y sean de este público. [INTERPRETACIÓN] Es el mismo tema y el mismo lenguaje visual que vídeos de 2,7 M a 28 M de visitas.
- **Qué llama la atención:** un avión que va de Madrid a Tokio subiendo hacia el Polo, al lado de la línea «recta» del mapa, y la pregunta «¿RECTO?».
- **¿El sujeto se entiende sin contexto?** Sí: «los aviones» y «tu mapa» son cosas que todo el mundo conoce.
- **Veredicto: PASA.** Operaciones lo dio por bueno el 28/12.

**2. Personas tipo:**
- **Lucía, 17 años, Sevilla.** Hoy ha visto un ¿Y si? y un Short de curiosidades. Va a volar a Londres en Semana Santa. ¿Le interesa? **Sí.** Ha visto rutas curvas en la pantalla del avión y nunca ha sabido por qué. Además, el vídeo le da el «comprueba esto en casa».
- **Andrés, 34 años, Zaragoza.** Hoy ha visto un vídeo de Eze Martínez y otro de geografía y mapas. ¿Le interesa? **Sí,** por el dato concreto desde España (Madrid-Tokio, +1.801 km) y por el porqué histórico (Mercator, 1569), que los vídeos genéricos no cuentan con cifras propias.

**3. Retención: dónde se iría alguien y cómo se arregla.** Los tiempos son de la fase 2 y se reajustarán con la voz real.

| t | Riesgo de que se vaya | Arreglo |
|---|---|---|
| 0:45-1:30 | Lista de países: Francia, Bélgica, Países Bajos… | Lo cuenta el 3D del punto que viaja. Un contador de kilómetros en pantalla. Una foto NASA real en cada parada (no más de 4 s por plano). La broma de Estocolmo a mitad de la lista. |
| **2:17** | «¿Qué es una línea recta?» suena a clase de colegio. **El punto más débil del vídeo.** | El plano del hilo tenso sobre el globo aparece ya en esta frase, no 20 s después, y la definición se dice sobre esa imagen. Si Christian no graba el clip del hilo, va el 3D del hilo. |
| **6:45** | La biografía de Mercator (Rupelmonde, «atlas», «América del Norte»): datos sueltos tras el re-gancho. | **HECHO:** quitadas las frases de Rupelmonde/1512 y «atlas»/1538 (OK de Operaciones, 28/12). Unos 10 s menos. |
| 9:24 | La cita del manual del USGS tras la parte de Tissot: densa. | Tarjeta con la cita corta y un círculo de Tissot que se infla en el polo. Encadena directo con «el detalle que te pedí que guardaras», que es lo que retiene aquí. |
| 10:28 | Peters y la gnomónica: tecnicismo al final. | Mapa real de cada proyección, generado con pyproj, en transformación 3D, más la broma del «chicle». No más de 6 s por proyección. |

**Lo que retiene:**
- el gancho (0-13 s);
- la pista abierta «Guárdate ese detalle», que se paga en el capítulo 6;
- el re-gancho de la mitad («hay que viajar a 1569»);
- la explicación después del 50 % (D-073), que se mide con la voz real.

**4. Competencia (Eze Martínez, 2,69 M, 16:16):**
- **Lo que hace él y nosotros no:** sale el presentador a cámara y demuestra con objetos reales. Lo cubren los 8 clips de móvil de Christian, si llegan.
- **Lo que hacemos mejor:** cifras propias desde España, un 3D que se despliega en vez de dibujos estáticos, 12 min en vez de 16 y la explicación después de la mitad.

## Revisión «¿lo escucharía entero?» (Operaciones) y D-ESTUDIO-076 · 28/12 · aplicado en `AUDIO/bloques.json`
- **Gancho:** ahora empieza por algo vivido: «Si alguna vez has mirado el mapa de la pantallita en un vuelo largo, quizá hayas pensado: ¿por qué vamos tan al norte?». Después viene la línea Madrid-Tokio.
  - **Es genérico a propósito.** No dice que el vuelo real Madrid-Tokio vaya por el norte. [INTERPRETACIÓN] Desde 2022 las aerolíneas de la UE no pueden sobrevolar Rusia, así que la ruta real no sigue la línea más corta. El guion ya lo aclara: «Los vuelos reales se desvían de ella por otros motivos».
- **Itinerario:** queda en 4 frases con lo sorprendente: Estocolmo a 5 km, el círculo polar sobre el mar Blanco, 68,6°N a unos 5.100 km y «Y sí: vas camino de Japón». Los países los enseña el globo en pantalla.
- **«¿Qué es una línea recta?»:** fuera. Entra directo con el hilo, y la definición va en una sola frase después de verlo.
- **Suscripción (una sola, 5:32 de voz, ~51 %):** «Y si te está gustando descubrir cuánto te engaña el mapa, suscríbete. Es gratis y, a diferencia de Groenlandia, no ocupa más de lo que parece.» Va después de las rutas desde España y antes del re-gancho de 1569.
- **Pregunta final, también como comentario fijado:** «¿Qué país te ha sorprendido más de su tamaño real? Te leo en los comentarios.»
- **Texto:** 9.549 caracteres (unos 4.800 créditos). Voz estimada de 10:52 a 160 ppm; con imagen, unos 11:30.
- **D-073:** la explicación empieza en el **5:48 de voz, el 53 %**. Pasa. Se medirá con la voz real.

### Mapa de retención (estimado a 160 ppm; se rehace con la voz real)
| t | Re-gancho o bucle |
|---|---|
| 0:00 | Pregunta vivida: «¿por qué vamos tan al norte?» |
| 0:41 | Promesa: «cuánto te engaña desde España… y, más adelante, por qué» (bucle A, se cierra en el 5:48) |
| 1:12 | Reto: «une Madrid y Tokio con una regla» |
| 1:49 | Pregunta: «¿cómo puede ser más corta…?» |
| 2:26 | Experimento: «Prueba ahora otra cosa» |
| 2:40 | Bucle B: «Guárdate ese detalle» (se cierra en el 8:27) |
| 3:00 | Pregunta: «¿por qué el mapa dibuja otra cosa?» |
| 3:11 | Giro visual: Groenlandia frente a África |
| 3:54 | Pregunta: «¿por qué el mapa infla así…?» (bucle C, se cierra en el 6:39-7:18) |
| 4:32 | Promesa personal: «la parte que de verdad te afecta» |
| 5:06 | «Y ahora, la sorpresa»: Buenos Aires |
| 5:32 | Suscripción |
| 5:42 | Re-gancho de la mitad: «hay que viajar a 1569» |
| 5:48 | Se cierra A y se abre «el culpable» |
| 6:39 | Pregunta: «¿cómo consiguió…?» |
| 7:12 | Imagen: «Imagina el globo envuelto en un tubo» |
| 7:47 | Promesa: «una forma muy bonita de verlo» (Tissot) |
| 8:11 | Giro: «los polos están en el infinito» |
| 8:27 | Se cierra B: «el detalle que te pedí que guardaras» |
| 8:51 | Pregunta: «¿por qué no usamos un mapa que no engañe?» |
| 9:19 | Giro: Peters «como una revolución» |
| 9:37 | Promesa: el mapa donde todas las rutas más cortas son rectas |
| 10:04 | Giro: «Bueno, casi» (la Tierra achatada) |
| 10:41 | Pregunta para comentar |

**Hueco máximo entre re-ganchos: 51 s** (del 5:48 al 6:39). Ninguno pasa de 60 s.
**Del minuto 1 al 3:** sin listas ni lección; solo el reto de la regla, el hilo y el experimento.

## Criterio de aprobación (D-ESTUDIO-077, 28/12)
**Objetivos tras publicar, medidos en YouTube Studio:**
- CTR ≥ 8 % a las 24 h;
- retención ≥ 70 % a los 30 s;
- duración media vista ≥ 40 %.

Son objetivos que nos ponemos, no algo que se pueda prometer (CLAUDE.md §1). Si no se alcanzan, se anota en RESULTADOS.md la causa probable y qué se cambia. El plan B de la miniatura y el título (T2 a las 48 h) ya está en TITULOS_Y_MINIATURAS.md.

**Qué tiene que demostrar el montaje antes de entregarlo:**
- **Miniatura:** la A tiene que ser la que antes se ve en la comparativa de móvil frente a Bright Side, ¿Y si? y Eze. Ya está hecha (COMPARATIVA_movil.jpg) y se repite con la versión final.
- **De 0 a 30 s:**
  - la imagen del avión y la «pantallita» desde el primer fotograma, sin logo ni presentación;
  - la línea que sube hacia el Polo antes del segundo 6;
  - «El que se equivoca es tu mapa» antes del segundo 15;
  - el logo, después del gancho;
  - ningún plano estático de más de 3 s antes del segundo 30.
- **Duración media ≥ 40 %:** el mapa de retención de arriba, con un re-gancho como mucho cada 60 s, y la explicación después del 50 %.

## D-ESTUDIO-078 (28/12) · sustituye a los objetivos de D-077
**Objetivos:** CTR ≥ 10 % a las 24 h · ≥ 80 % a los 30 s · duración media ≥ 50 %. Son metas, no promesas.
**Este vídeo solo se publica si pasa TODAS las pruebas:** D-075, D-076, D-077 y D-078.

**Gancho nuevo** (aplicado en `AUDIO/bloques.json`; tiempos de voz estimados a 160 ppm):
| t | Voz | Imagen |
|---|---|---|
| 0,0 | «Esta línea no es recta. Y aun así, es el camino más corto.» (la promesa del título, más fuerte; cambiada por veracidad: los vuelos reales no siguen la línea más corta, Operaciones 28/12) | **Fotograma 1 = miniatura A** (mapa, curva amarilla al Polo, recta roja, avión) sin el texto «¿RECTO?». Pasa a la pantallita del avión |
| 6,0 | «Si alguna vez has mirado la pantallita en un vuelo largo… ¿por qué vamos tan al norte?» (**pregunta abierta**) | Pantallita con la ruta curva |
| 13,5 | «Mira: de Madrid a Tokio, la línea sube hasta el círculo polar.» | 3D: el globo y el punto que sube |
| 19,5 | «El que se equivoca es tu mapa.» | Mapa plano, pop |
| 22,1 | «Su "recta" sería 1.801 kilómetros más larga.» (**dato que asombra**) | Recta roja y contador +1.801 km |
| 24,8 | «Y ese mapa, el de tu móvil, te engaña con algo más.» | Groenlandia «inflándose», de un vistazo |
| 29,2 | «Al final sabrás cuánto te engaña desde España… y por qué.» (**qué gana el espectador**) | Rutas desde Madrid en abanico |
| ~33 | **Logo** (1,5 s), justo después del gancho | |

**Reglas del montaje (de 0 a 30 s):**
- voz y sonido desde el fotograma 1, sin fundido de entrada;
- un cambio visual cada 2-3 s, con «pop» en cada corte;
- nada de «Hola», «Bienvenidos», «Hoy vamos a ver» ni el nombre del canal antes del 0:30 (comprobado en el texto).

**Corrección a la lista de D-077:** «El que se equivoca es tu mapa» queda en el segundo ~20, no antes del 15. El dato que asombra llega en el 22.

**Cifras:** texto de 9.439 caracteres (unos 4.720 créditos). Voz estimada en 10:42; la explicación empieza en el 5:38, el 53 %.
- **28/12 · Guion CERRADO por Operaciones** (pasa la prueba del espectador). Solo falta contrastarlo esta noche con los ganchos de la competencia.

## Notas para el montaje, de las revisiones de piezas de Operaciones (28/12)
- **NARANJA:** durante el pulso del 4,5 s, la etiqueta breve «NO ENCAJA» sobre un hueco.
- **ELIPSOIDE:** el rótulo «EXAGERADO» siempre en pantalla, con los datos reales: 6.378 km al ecuador y 6.357 km al polo (S-p.12).
- **Insertos NASA:** la capa va fija y la foto se mueve debajo con Ken Burns. El punto del minimapa marca dónde se hizo la foto, no dice que la ruta pase por ahí: Barnaúl, por ejemplo, queda al sur de la ruta.

## GUION v-FINAL (28/12) · `AUDIO/bloques.json` (8.554 caracteres; unos 4.280 créditos si Christian autoriza la voz)
Lo generan `MONTAJE/tono_alegre.py` y `MONTAJE/revision_final.py` a partir de `AUDIO/bloques_v1_aprobado.json`.

**Veracidad (OK de Operaciones; comprobado por las dos partes con pyproj/esfera).** Snyder, p. 39: el rumbo fijo «is usually longer than the great circle path» y tiene la misma longitud «only if it follows the Equator or a meridian».
- **El hilo:** antes decía «de Madrid a cualquier punto del ecuador». Era FALSO: de Madrid a (0°, 40°E), por ejemplo, el rumbo inicial es de 124° por el círculo máximo y de 135° por el rumbo fijo. Ahora dice: «justo hacia el sur, siguiendo un meridiano, hasta el ecuador», o «sobre el propio ecuador».
- **Buenos Aires:** antes decía «va casi de norte a sur». Era FALSO: el rumbo es de 222° por el círculo máximo y de 214° por el rumbo fijo. Ahora dice: «nunca sube hacia el polo y cruza el ecuador, donde el mapa casi no estira».

**Revisión independiente (editor veterano, 7/10), aplicada:**
- Gancho con «Al final sabrás cuántos kilómetros te esconde el mapa en tus propios viajes… y por qué Groenlandia, en realidad, cabe 14 veces en África». La cifra es C7: 29,9 frente a 2,17 millones de km², 13,8 veces.
- Fuera:
  - «Vamos a seguir esa línea»;
  - las cifras de 4.000 y 5.100 km;
  - la lista de países de la «recta»;
  - Barcelona-Los Ángeles y Sídney;
  - el segundo experimento del hilo;
  - Etzlaub, Wright y 1910;
  - 2 de las 3 citas del USGS (queda la del rumbo fijo);
  - «Esa es la clave de todo».
- Nuevo bucle hacia el 2:40: «Y el mapa que te lo dibuja torcido lo hizo así un señor, a propósito, hace más de 450 años. Llegaremos.» Es correcto: 1569.
- Muletillas: queda un solo «Y ahora…» («Y ahora sí: ¿por qué…?») y un solo «Ojo:».
- Tissot: «Un francés… encontró en el siglo XIX una forma de verlo de un vistazo». Tales: «se atribuye a…».

**Pista guía:** unos 10:45 de vídeo más 18 s de pantalla final. La explicación empieza en el **5:48, el 53,9 %**: pasa D-073. Hay que volver a medirlo con la voz real.

- **28/12 · Rótulo «HOY, ESTOS VUELOS RODEAN RUSIA (DESDE 2022)»** (Operaciones). Va solo en pantalla, sin voz nueva, sobre el clip del despegue, con la frase «Los vuelos reales se desvían de ella por otros motivos». Fuente (la buscó Operaciones; [DATO OPERACIONES], no lo he podido consultar porque eur-lex y EASA están bloqueados): el 28/02/2022 Rosaviatsia prohibió su espacio aéreo a las aerolíneas de 36 países, entre ellos los 27 de la UE. Aviation Week, «Russia Bans European Carriers In Response To EU Sanctions»; The Moscow Times, 28/02/2022; Baker McKenzie Sanctions News. Texto para la descripción: «Desde el 28/02/2022, Rusia prohíbe su espacio aéreo a las aerolíneas de la UE (Rosaviatsia; Aviation Week)». El avión de la miniatura se queda: lo ha decidido Operaciones.
- **28/12 · Gancho con el bucle de Mercator antes del 0:30** (panel de espectadores). «¿El culpable? Un mapa de 1569, dibujado así a propósito. Al final sabrás por qué, y cuántos kilómetros te esconde.» Se ha quitado «Y ese mapa, el de tu móvil, te engaña con algo más», y el bucle del 2:40 queda como recordatorio corto: «Y el mapa de 1569, ¿recuerdas? Ahí llegaremos.» El logo entra en el 0:34. La explicación empieza en el 5:35,5, el 53,0 %.
  - **Para D-073:** el gancho dice QUIÉN (un mapa de 1569 hecho así a propósito), pero no POR QUÉ: navegar con rumbo fijo y estirar las latitudes. El porqué sigue después de la mitad. 8.396 caracteres.
- **28/12 · VERIFICACIÓN DE HECHOS aplicada** (ver FASE1, «CORRECCIÓN 28/12»).
  - Cifras sobre WGS 84: Tokio +1.831 (12.625), Nueva York +170 (3 %), Los Ángeles +801, Buenos Aires +13 y Tenerife +1.
  - «21 hojas» fuera: queda «de unos 1,3 por 2 metros» (Snyder p. 38).
  - Peters «propuso» en 1967 (Snyder p. 76).
  - Fuera «Google Maps y OpenStreetMap»: ahora dice «Los mapas del móvil».
  - Fuera «la misma que usan los mapas web».
  - «Mercator calculó» pasa a «estiró… lo justo».
  - Miniatura A: «+1.831 KM».
  - Texto: 8.324 caracteres. La explicación empieza en el 5:35, el 53,3 %. Material real: 30,2 %.

## GUION v-final 2 (28/12) · las 10 mejoras del «script doctor» (nota 7,5 → 8,8) · `MONTAJE/revision_final_v2.py`
Pipeline: `bloques_v1_aprobado` → `tono_alegre.py` → `revision_final.py` → `revision_final_v2.py` → `AUDIO/bloques.json` (8.357 caracteres).
- **E1 · la respuesta que faltaba a «¿por qué vamos tan al norte?».** A la altura de Helsinki, una vuelta al mundo mide unos 20.000 km, la mitad que en el ecuador. En el mapa, las dos rayas miden lo mismo; por eso la línea más corta sube: arriba, el mundo es más estrecho.
  - Dato C18 (calculos.py, WGS 84): Helsinki 19.985 km; ecuador 40.075 km; 60° N, 20.088 km.
  - Imagen: escena 3D nueva `paralelos`.
- **E2:** «tampoco se curva» pasa a «el hilo y la regla coinciden… Es la pista que delata al mapa de 1569».
- **E3:**
  - sin la risa antes del 0:30;
  - «te lo habrás preguntado»;
  - «Y cuántos kilómetros te esconde en tus propios viajes».
- **E4:** «para ir a Japón, el camino más corto pasa por Suecia». Fuera la repetición del círculo polar y el 68,6°.
- **E5:**
  - se paga el reto de la regla: «Lo mismo que hiciste tú al principio con Madrid y Tokio»;
  - cita del USGS abreviada;
  - fuera «Mismos círculos…», Tales y la frase de los atlas.
- **E6:** apuesta: «de los viajes largos, ¿cuál engaña menos?», con un pósit que cae en «La sorpresa».
- **E7:** fuera «Antes de responder…». Ahora: «Porque ese mapa no solo te tuerce las rutas».
- **E8:** antípoda bien dicha, más «Eso sí: pilla lejos».
- **E9:** «Más largo de lo que mides tú».
- **E10:**
  - «no le caben los polos»;
  - pregunta final de dos opciones, también como comentario fijado: «¿Qué te ha sorprendido más, Groenlandia o que el camino a Japón pase por Suecia?».

**Pista guía:** 10:51 en total. La explicación empieza en el **5:33,7, el 52,7 %**: pasa. Hay que volver a medirlo con la voz real; si queda por debajo del 52 %, se corta «Pero era casi igual que otros mapas de 1855 y de 1910».

## v6 de la animática (28/12) · cambios del panel v4 («NO PASA»: clic 55 %, 30 s 91 %, 60 s 73 %)
- **(a) Estocolmo:** el guion dice ahora «pasa rozando Estocolmo» (antes «a solo cinco kilómetros»). La distancia depende de los extremos: 4,7 km con los aeropuertos MAD-NRT (los de todas nuestras cifras) y 21-25 km con los centros de las ciudades (calculos.py C16b). «Rozando» es cierto en los dos casos. Rótulo: «ROZA ESTOCOLMO».
- **(b) 0:33,5-0:38:** fuera la página del logo (1,5 s) y la página del capítulo 1 (2,6 s). El logo sale 0,8 s en la esquina sobre el globo en movimiento y «Capítulo 1 · De Madrid a Tokio» es un rótulo de cuaderno sobre ese plano. La voz no se para: la pausa desaparece (de 0:33,5 a 0:36,2 sigue hablando).
- **(c) Aurora del 0:41:** fuera (demasiado oscura incluso aclarada). Se queda el globo. También sale la foto ISS de la frase de Suecia: era Bélgica y Países Bajos de noche, oscura y engañosa junto a «POR SUECIA». En su lugar, la foto NASA del mar Blanco (Arcángel, Rusia) en «atraviesa Rusia».
- **(d) 0:52-1:10:** nueva pieza `PIEZAS/regla_madrid_tokio.mp4` (`MONTAJE/pieza_regla.py`): una regla graduada baja sobre el mapa de Mercator (encuadre de la miniatura) y un rotulador traza la recta roja mientras la voz dice «une Madrid y Tokio con una regla». Fuera el mapa sepia de stock (mapa_asia). Cortes nuevos: «Esa línea recta del mapa…» (3 planos: zoom a Madrid, 3D de la regla, zoom a la recta), «Esa línea se queda mucho más al sur» («MÁS AL SUR»), «Parece más corta» («¿MÁS CORTA?»).
- **(e) Globo↔mapa (0:12-0:13 y 0:19-0:21):** sin fotogramas a medio desenrollar. Pantallita → corte seco al globo; «Mira» → el punto que viaja; «No es un error» → globo con la tierra DIBUJADA (nuevo render `avi4_despliegue_dib`, la misma textura que el mapa) → corte seco con pop → mapa dibujado.
- **(f) Pósits:** no salen cuando el plano es una pieza con texto propio (ficha de Mercator, Snyder, proyecciones, mapa de 1569). Tampoco salen junto al rótulo de capítulo.
- **(g) Paquete:** en TITULOS_Y_MINIATURAS.md, como propuesta pendiente de Christian.
- Tabla v6: 10:45 · D-073 en 5:28 = 52,3 % · 0-30 s 13 cortes (hueco máx. 3,4 s) · material real 26,3 % estricto.

## Acabado (Operaciones, 28/12) · preparado en el motor
- LUT de Jager Explica (`ESTUDIO/herramientas/acabado/luts.py`, receta «jager-explica») al **0,80**, aplicada **solo** a las fotos NASA (antes del inserto gráfico) y a los clips de stock de `MATERIAL/clips/`. El 3D, las piezas propias, los insertos y los rótulos no se tocan. Sin grano ni viñeta (ESTILO).
- En `montaje_avi.py`: función `acabado()`, activada por defecto (`ACABADO=0` la apaga para comparar). Usa una tabla 256³ calculada una sola vez (`MONTAJE/.lut_explica_080.npy`, 50 MB, fuera del repo por .gitignore). Coste de render: inapreciable.
- Arreglo de paso: en los insertos NASA salía un «▯» delante de «dónde es la foto» (Fredoka no tiene «●»). Ahora el punto se dibuja; insertos regenerados.

## v7 de la animática (28/12) · cambios del panel v6 («NO PASA»: clic 60 %, 30 s 92 %, 60 s 83 %, hasta 5:28 58 %)
1. **5:20, veracidad:** el clip de stock del mapa antiguo de África ya **no** lleva el sello «1569»: no es el mapa de Mercator. El sello «1569» solo aparece sobre el mapa real de 1569 (Commons).
2. **0:50-1:16:** «Esa línea se queda mucho más al sur» y «Parece más corta» pasan al globo con las dos líneas (amarilla y roja). «12.625 km» dura lo que su frase (≈1,5 s). «Son 1.831 de más» y «Un 17 %» van sobre el globo dibujado («+1.831 KM», «+17 %»). «GEOMETRÍA» va sobre el globo nuevo, que gira.
3. **1:51-2:02 «CÍRCULO MÁXIMO»:** escena 3D nueva `circulo`, con el globo dibujado girando. La curva Madrid-Tokio está desde el principio. Cuando la voz dice «círculo máximo», se dibuja el resto del anillo en blanco (sigue de Tokio hacia el Pacífico sur y da la vuelta). Con «como el ecuador», se dibuja el ecuador en coral.
4. **2:14-2:26:** la escena de las excepciones se corta en dos planos. En «el hilo y la regla coinciden» entra la pieza `PIEZAS/regla_excepciones.mp4` (`MONTAJE/pieza_regla_excepciones.py`): la regla se posa sobre el meridiano y después sobre el ecuador, con el rótulo «COINCIDEN» las dos veces (Snyder 1987, p. 39).
5. **Paquete:** miniatura con el círculo polar y título alternativo (TITULOS_Y_MINIATURAS.md, propuesta).
- La v7 lleva también el LUT de acabado al 0,80 (solo NASA y stock) y el «●» de los insertos arreglado.

## Preparado para la v8 (28/12, mientras corre el panel v7) · puntos que quedaron fuera de las 5
- **2:30 antípoda:** ya no empieza en negro. Arranca con el globo 3D con luz, pasa 2 s por la Tierra nocturna real (NASA) y vuelve al 3D.
- **3:17 Groenlandia quieta:** «ÁFRICA = 13,8 × GROENLANDIA» se queda solo en «Unas 14 veces más. Ni parecido.». Después, «en África caben EE. UU., China y la India» va sobre la foto real de África del Apolo 17 (salen tres chips) y «unas 15 Españas», sobre la foto de la península ibérica de la ISS (C13: 21,98 M km²; lo que sobra son 7,91 M km² ≈ 15,6 Españas) [CÁLCULO PROPIO].
- **4:36 ventanilla nocturna:** de unos 7,5 s a 3 s; después, el globo con rutas.
- **6:49 tubo:** va frase a frase. «Imagina…» con el globo y el tubo; «desenrolla»; «En el ecuador, todo encaja» («ENCAJA»); «arriba y abajo hay que estirar» («ESTIRA»); «Mercator estiró…» sobre la pieza de la proyección de Mercator. Ya no hay plano quieto.
- **Pósits:** ya no salen sobre las fotos NASA (tapaban el minimapa). Los chips sobre las fotos NASA bajan para no tapar la etiqueta.
- Material real: 27,6 % estricto.

## v8 de la animática (28/12) · panel v7 (NO PASA: clic 65 %, 30 s 92 %, 60 s 85 %, hasta 5:28 69 %) + lo preparado
1. **Regla (0:54,8-0:58,2):** el rotulador traza la recta hasta el 5,1 s de la pieza (antes, el 4,2) y la cámara empuja despacio todo el plano. freezedetect sobre la pieza ya no encuentra ningún tramo quieto de 1 s o más.
2. **1:37-1:50:** «Pon un extremo en Madrid… tensa el hilo» va con el globo dibujado girando con el hilo (escena `circulo`). «Mira por dónde pasa», «No va hacia el este» y «Sube hacia el norte…» van con el hilo recorriendo su camino (escena `viaje`), en tres cortes.
3. **Fotogramas a medio desenrollar:** eliminados todos los usos del globo a medio desenrollar (gancho, despliegue y excepciones). Ahora hay corte seco globo ↔ mapa en «Ese hilo es la línea recta / Y en un mapa plano sale curvado», en las excepciones (2:08 y 8:04, el mapa final con acercamiento a la L), en «Pero esa línea de rumbo fijo», en «Y es justo al revés», en «Por eso la línea más corta sube» y en «No es un rodeo». El motor admite ahora `('3d', escena, t0, t1, ('foco', fx, fy, z0, z1))`.
- Y lo preparado antes: antípoda con luz, Groenlandia partida, ventanilla nocturna de 3 s, tubo frase a frase y pósits fuera de las fotos NASA.

## v9 de la animática (28/12) · panel v8: la retención PASA (30 s 92 %, 60 s 92 %, hasta el 5:28 77 %), el clic no (65 %)
1. **2:03-2:16, regresión de la v8:** «Ese hilo es la línea recta» → la roja se dibuja en el globo con un acercamiento. «Y en un mapa plano sale curvado» → el mapa con un acercamiento. «Prueba ahora otra cosa…» → el hilo verde se dibuja en dos planos, cada uno con su propio acercamiento.
2. **1:50,5:** «El hilo tenso…» continúa el giro del 1:37 (escena `circulo` del 5 al 15 s, renderizada de nuevo a 15 s). El anillo empieza a dibujarse desde el primer segundo. **El cruce del círculo polar ya sale en el vídeo:** la escena `circulo` dibuja el círculo polar ártico en blanco y dos marcas coral donde la curva lo cruza (C16: 41,5° E y 92,2° E, calculados sobre la propia geodésica). En «Pon un extremo… tensa el hilo» aparece el rótulo «CRUZA EL CÍRCULO POLAR».
3. **0:26-0:30:** el mapa de 1569 va en dos planos de unos 1,6 s (entero y un detalle).
4. **3:13-3:19:** EE. UU./China/India ocupan 1,5 s sobre la foto de África. Después entra la foto de la península con «+ UNAS 15 ESPAÑAS», que sigue en la frase siguiente. La voz no cambia.
5. **Pósits:** ya no salen sobre los clips de stock (ventanilla nocturna incluida).

## v10 de la animática (28/12) · remates finales de Operaciones, sin otro panel · ANIMÁTICA CERRADA
- **Ningún plano quieto de más de 2,5 s.** El motor aplica una «respiración», un empuje lento y continuo del 1,6 %/s (máximo 30 %), a todo plano 3D o de stock de más de 2,5 s y a cualquier plano que se congele en su último fotograma. Las piezas propias pasan de 0,2 a 0,45 de Ken Burns.
- freezedetect (n=0,002, ≥2,5 s, sin la banda GUÍA) sobre toda la v10: **un único tramo quieto, los créditos finales (10:40,9, 2,8 s)**, que se dejan así porque hay que poder leerlos. Las dos pausas buscadas (0:02,7 y 0:20,3) ya no salen: el empuje también las mueve un poco.
- Archivos: `SALIDA/ANIMATICA_GUIA_v10_540p.mp4`, `HOJA_v10_0-75s_1fps.jpg` y `HOJA_v10_cada10s.jpg`.
- Queda pendiente de Christian: el OK a la voz (en persona, en este chat) y el OK al paquete (P1 + miniatura polar). Con la voz se rehacen los tiempos (AUDIO/tiempos.json), el render final, el SRT y PUBLICACION.md.

## Registro de cambios · 01/01/2027 · frase 3 del gancho (aprobada por Operaciones, por AP-004)
- Antes: «Si alguna vez has mirado la pantallita en un vuelo largo, te lo habrás preguntado: ¿por qué vamos tan al norte?»
- Ahora: «Si alguna vez has volado lejos desde España y has mirado la pantallita, te lo habrás preguntado: ¿por qué vamos tan al norte?»
- Motivo: reforzar la «consecuencia para ti en España» en los primeros 30 s, el patrón que comparte con el asteroide (AP-004, indicio).
- Dónde está: `MONTAJE/revision_final_v2.py` (lista G) → `AUDIO/bloques.json` (8.352 caracteres). La pista guía se recalcula sola: 10:46,1 y D-073 en 5:28,9 (52,4 %). Voz sin grabar, así que coste 0.

## Aprobación · 02/01/2027 · montaje v12 aprobado por Christian
- [DATO OPERACIONES] Christian vio la animática v12 (`SALIDA/ANIMATICA_GUIA_v12_540p.mp4`, commit 32ade1a) en el chat de Operaciones y escribió textualmente: «Aprobado el de explica». Es el OK al montaje.
- No cubre la voz (ElevenLabs, Pablo) ni el paquete (título P1 + miniatura `A_mas1831km_polar.jpg`): ambos siguen pendientes de su OK en persona en el chat del canal.
