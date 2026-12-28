# «Por qué los aviones no vuelan en línea recta (y tu mapa te miente)» · FASE 1: investigación y sentido

> **Aprobado por Christian** (D-ESTUDIO-070, 28/12/2026). Sale el viernes 01/01/2027 a las 19:00. El definitivo, sin subtítulos grabados y con su .srt, va a Operaciones antes del 31/12 a las 12:00.
> **Separación de canales:** es un vídeo de **mapas y geometría**, no de aviación (nota de Operaciones):
> - nada de cabinas, aerolíneas ni incidentes;
> - el avión es solo un punto que recorre una ruta;
> - **la palabra «ruta» se refiere siempre a la geometría (la línea más corta), nunca a cómo vuela hoy una aerolínea concreta.**
>
> **Fases:** D-ESTUDIO-062, 5 fases, cada una revisada por Operaciones. **Fase 1 con el OK de Operaciones (28/12/2026)** y 4 notas para el guion, aplicadas en la fase 2.

## 1. Enfoque y diferencia con la competencia

**Promesa:** «Este avión no se ha perdido. El que se equivoca es tu mapa». El espectador entiende por qué la línea más corta entre dos ciudades parece una curva, y descubre cuánto le engaña el mapa que ve todos los días.

**Competencia directa** (YouTube Data API, 28/12/2026):

| Vídeo | Vistas | Veces sobre la media del canal | Qué cuenta |
|---|---|---|---|
| Eze Martínez, «¿Por qué los aviones no vuelan recto?» (12/2025, 16 min) | 2,69 M | x3,2 | Por su descripción, el ángulo es «¿por qué no se puede hacer un mapa perfecto?». **Es nuestro competidor más directo** |
| Aero Curiosidades, Atlántico de día (05/2026) y Pacífico (01/2026) | 3,71 M y 1,57 M | x10,2 y x4,3 | Ángulo de **aviación**: aerolíneas, horarios, jet stream y aviones. No es nuestro terreno |
| Un Mundo Inmenso, «¿Por qué tantos aviones evitan cruzar el Pacífico?» (06/2025) | 1,19 M | — | Geografía de rutas |

[LIMITACIÓN] No puedo ver los vídeos. Leo sus títulos, descripciones y duración por la API.

**Dónde podemos ser mejores, sin copiar a Eze:**
1. **Todo medido desde España, con cifras propias:**
   - la «recta» del mapa entre Madrid y Tokio es **1.801 km más larga** que la línea más corta;
   - la línea más corta sube hasta el **círculo polar**;
   - si vas a Buenos Aires, la diferencia **casi desaparece**.

   Son cifras que nadie ha dado y que el espectador comprueba con su propio viaje.
2. **El globo 3D que «se despliega» en directo sobre el mapa plano.** Es nuestra herramienta (motor three.js del piloto), así que el espectador **ve** el engaño en vez de oírlo.
3. **Groenlandia contra África con números calculados** (no copiados de un meme). En el mapa parecen iguales, y en la realidad África es **unas 14 veces** más grande.

## 2. Hechos verificados (cálculo propio con datos abiertos)

**Método:**
- Geodésicas sobre el elipsoide WGS84 con `pyproj` (GeographicLib, Karney).
- Loxodrómica, que es la línea recta en Mercator, con la fórmula de rumbo constante en una esfera de radio medio de 6.371 km.
- Aeropuertos: OurAirports (dominio público), https://github.com/davidmegginson/ourairports-data
- Superficies: polígonos de Natural Earth 1:50 M (dominio público), con el área geodésica de cada polígono.
- Superficie «aparente» en Mercator: el área plana en coordenadas de Mercator.
- El script se guardará en `MONTAJE/calculos.py`, para que cualquiera pueda repetirlo.

| # | Afirmación | Estado | Dato |
|---|---|---|---|
| C1 | **Madrid-Tokio (Narita):** la línea más corta mide 10.794 km, sale de Madrid hacia el **noreste** (29°) y sube hasta **68,6° N**, dentro del círculo polar ártico (66,6° N). La «recta» del mapa plano mide 12.595 km: **1.801 km más (+16,7 %)** | [CÁLCULO PROPIO] | Geodésica y loxodrómica entre MAD y NRT |
| C2 | Esa línea más corta pasa sobre Francia, el Benelux, Alemania, Dinamarca, Suecia, Finlandia, Rusia y China antes de llegar a Japón. **No es la ruta que vuelan hoy los aviones** (eso es aviación y no entra), sino la geometría | [CÁLCULO PROPIO] | Cruce de la geodésica con los países de Natural Earth |
| C3 | **Madrid-Los Ángeles:** 9.406 km frente a 10.183 en el mapa (+777 km, +8,3 %). La línea más corta sube hasta 54,9° N y cruza Canadá | [CÁLCULO PROPIO] | Ídem |
| C4 | **Madrid-Nueva York:** 5.775 km frente a 5.930 (+155 km, +2,7 %) | [CÁLCULO PROPIO] | Ídem |
| C5 | **Madrid-Buenos Aires:** 10.062 km frente a 10.099 (+38 km, +0,4 %). En rutas casi norte-sur, el engaño apenas se nota | [CÁLCULO PROPIO] | Ídem |
| C6 | **Barcelona-Los Ángeles:** +931 km (+9,6 %); sube hasta 57,5° N | [CÁLCULO PROPIO] | Ídem |
| C7 | **Superficies reales:** Groenlandia, 2,17 millones de km²; África (suma de sus países), 29,9 millones de km², **unas 14 veces más** | [CÁLCULO PROPIO] | Natural Earth 1:50 M. La resolución da diferencias de alrededor del 1 % con las cifras oficiales: en pantalla, «unos 2,2 millones» y «unos 30 millones» |
| C8 | **En Mercator,** Groenlandia ocupa **más papel que toda África** (35,3 frente a 33,5 millones de km² «aparentes») | [CÁLCULO PROPIO] | Área plana en coordenadas de Mercator (latitud recortada a ±85°, como en los mapas web) |
| C9 | **España** ocupa en Mercator 1,72 veces su superficie real (unos 507.000 km² en Natural Earth) | [CÁLCULO PROPIO] | Ídem. **[PENDIENTE]** Cifra oficial del INE o del IGN para rotular |
| C10 | En Mercator, la superficie se infla según la latitud: a 40° N (Madrid), unas 1,7 veces; a 72° N (Groenlandia), unas 10,5 veces | [CÁLCULO] | Factor de escala de área sec²φ. **[PENDIENTE]** Citarlo en Snyder (USGS) |
| C11 | La antípoda de Madrid cae en Nueva Zelanda (40,4° S, 176,3° E). Hacia la antípoda, cualquier dirección es un camino más corto: todos los círculos máximos que pasan por un punto pasan también por su antípoda | [CÁLCULO PROPIO] + [GEOMETRÍA] | Natural Earth |
| C12 | Un círculo de Tissot se ensancha en Mercator 1,00 veces en el ecuador, 1,31 en Madrid, 3,24 a 72° N y 5,76 a 80° N | [CÁLCULO] | Factor de escala lineal sec φ (S10: Tissot, 1859 y 1881, pág. 20) |
| C13 | EE. UU. + China + India suman 22,0 millones de km² en superficie. El resto de África (7,9 millones de km²) equivale a unas 15 Españas | [CÁLCULO PROPIO] | Natural Earth. En pantalla, siempre «en superficie», no «en forma» |
| C14 | Madrid-Sídney: 17.676 km por la línea más corta, y la del mapa mide 262 km más. Madrid-Tenerife: solo 2 km más | [CÁLCULO PROPIO] | Ídem C1 |
| C15 | Rusia: en la realidad, 0,57 veces África. En Mercator, 2,47 veces África | [CÁLCULO PROPIO] | Ídem C8 |
| C16 | La línea Madrid-Tokio: | [CÁLCULO PROPIO] | Natural Earth (`ne_50m_geography_marine_polys` para el mar Blanco) |
| | – pasa a 71 km de París, a 33 km de Copenhague y a 5 km de Estocolmo | | |
| | – cruza el círculo polar a unos 4.000 km de Madrid, **sobre el mar Blanco** | | |
| | – llega a su punto más al norte (68,6° N, Rusia) a unos 5.100 km | | |
| | – sale del círculo polar a unos 6.200 km, en Siberia | | |
| C17 | La «recta» del mapa (loxodrómica) Madrid-Tokio sale con rumbo de 92° (casi exactamente al este) y pasa por Italia, Grecia, Albania, Turquía, Irán, Azerbaiyán, Turkmenistán, Uzbekistán, Tayikistán, Afganistán, China y Corea del Sur | [CÁLCULO PROPIO] | Natural Earth |

## 3. Pendientes cerrados (28/12/2026, con pubs.usgs.gov y epsg.io abiertos)

**Fuente S:** Snyder, J. P. (1987), *Map Projections: A Working Manual*, USGS Professional Paper 1395 (dominio público), https://pubs.usgs.gov/pp/1395/report.pdf. Páginas impresas:

| # | Afirmación | Estado | Dónde |
|---|---|---|---|
| S1 | Mercator presentó su proyección **en 1569**, en un gran mapa del mundo de **21 hojas de unos 1,3 por 2 m**, titulado «*Nova et Aucta Orbis Terrae Descriptio ad Usum Navigantium…*» («… para uso de navegantes»). La desarrolló **para ayudar a navegar** | [HECHO] | S, pág. 38 |
| S2 | Cita del propio Mercator en el mapa: «hemos aumentado algo los grados de latitud hacia cada polo» | [HECHO] | S, pág. 38 |
| S3 | En Mercator, una ruta de **rumbo constante** (loxodrómica) sale **recta**, y «suele ser más larga que la del círculo máximo, que es la ruta más corta posible en la esfera». **Solo mide lo mismo si va por el ecuador o por un meridiano** (de ahí que la de Buenos Aires casi no se desvíe, C5) | [HECHO] | S, pág. 39 |
| S4 | Mercator es conforme (conserva los ángulos); **los polos están en el infinito**, con gran distorsión de las áreas en las zonas polares | [HECHO] | S, pág. 38 |
| S5 | Esa distorsión «lleva a ideas equivocadas cuando es la base principal de los mapas del mundo que ven los estudiantes» | [HECHO] | S, pág. 39 |
| S6 | No se puede representar la Tierra en un plano **sin distorsión**: el cartógrafo elige qué conserva a costa de lo demás | [HECHO] | S, pág. 3 |
| S7 | En la proyección **gnomónica**, todas las rutas de círculo máximo, las más cortas, salen **rectas** (pero deforma lo demás) | [HECHO] | S, pág. 4 |
| S8 | Antes de Mercator, Erhard Etzlaub ya había usado esta proyección en mapas pequeños de 1511 y 1513. Edward Wright publicó sus matemáticas en 1599 | [HECHO] | S, pág. 38 |
| E1 | Los mapas web (Google Maps, OpenStreetMap, Bing…) usan la «WGS 84 / Pseudo-Mercator» (EPSG:3857), **solo entre 85,06° S y 85,06° N** | [HECHO] | https://epsg.io/3857 |
| S9 | La proyección de Mercator es la estándar desde 1910 en las cartas náuticas del antiguo U.S. Coast and Geodetic Survey (hoy National Ocean Service) | [HECHO] | S, pág. 39 |
| S10 | Nicolas Auguste Tissot publicó en 1859 y en 1881 su análisis de la distorsión: un círculo pequeño en la Tierra se ve como una elipse en el mapa (la «indicatriz»). En un mapa conforme sigue siendo un círculo, pero cambia de tamaño | [HECHO] | S, pág. 20 |
| S11 | La gnomónica es conocida desde hace unos 2.000 años: Tales de Mileto (¿636?-¿546? a. C.) la usó para mapas de estrellas. Con ella no se puede mostrar ni un hemisferio entero | [HECHO] | S, págs. 164-165. **Ojo:** Snyder da 636-546 a. C.; en el guion va «hace más de 2.500 años» (la vida de Tales), no «2.000» |
| S12 | Arno Peters (Alemania, 1967) presentó como revolucionaria una proyección cilíndrica de áreas iguales muy parecida a las de Gall (1855) y Behrmann (1910) | [HECHO] | S, pág. 76 |
| S13 | Elipsoide GRS 80 / WGS 84: radio ecuatorial de 6.378.137 m y radio polar de 6.356.752,3 m, es decir, unos 21 km de diferencia | [HECHO] | S, pág. 12, tabla 1 |
| S14 | Mercator nació en Rupelmonde (Flandes), fue el primero en llamar «atlas» a una colección de mapas y el primero en nombrar «América del Norte» en un mapa (1538) | [HECHO] | S, pág. 38 |

**Cifra C8 rehecha con el recorte exacto de EPSG:3857 (±85,06°):** no cambia, porque Groenlandia no pasa de 83,6° N. **En pantalla irá: «en este mapa (Mercator web, hasta 85° de latitud)».**

**Gauss:** Snyder no cita el *Theorema Egregium*, así que **no se nombra a Gauss**. La idea de S6 se enseña con la piel de una naranja.

**Mapa de 1569 en la Library of Congress** (ítem 2010592481): la ficha aún no la he podido leer, porque la LoC respondió 429 por exceso de peticiones. **[PENDIENTE]** Si dice «No known restrictions», se usa; si no, se pasa la URL a Operaciones.

## 4. Qué aprende el espectador en cada minuto (12-13 min, borrador)

| Min. | Qué aprende | Fuente | Imagen |
|---|---|---|---|
| 0:00-0:40 | **Gancho:** sobre el mapa plano, la ruta Madrid-Tokio hace una curva absurda hacia el Polo. «Este avión no se ha perdido: el que se equivoca es tu mapa». La «recta» del mapa sería 1.801 km más larga | C1 | Mapa plano con la curva; el globo 3D gira y la curva se vuelve recta |
| 0:40-2:30 | **La recta en una esfera:** el círculo máximo, explicado con un hilo tenso sobre un globo (experimento casero) | C1, P3 | Globo 3D propio con el hilo |
| 2:30-4:30 | **El viaje a Tokio paso a paso:** hacia el noreste, sobre Escandinavia y Siberia, hasta el círculo polar. Por qué sube tanto | C1, C2 | Globo 3D que sigue la línea. Etiqueta «línea más corta (geometría)» |
| 4:30-6:00 | **Por qué tu mapa la dibuja curva:** Mercator, 1569, un mapa para navegar con brújula. La línea de rumbo constante sale recta en el mapa, pero no es la más corta | P1, P2 | El mapa de 1569 (si se confirma) y una animación del globo que se «desenrolla» sobre un cilindro |
| 6:00-8:00 | **Lo que no ves:** Groenlandia contra África; España, 1,72 veces más grande; la deformación crece hacia los polos | C7-C10 | Recortes propios de los países que se deslizan a su latitud real y encogen o crecen |
| 8:00-9:30 | **Depende de adónde vayas:** Nueva York (+2,7 %), Los Ángeles (+8,3 %), Tokio (+16,7 %), Buenos Aires (+0,4 %). La regla: cuanto más al este u oeste y más al norte, más engaña | C1-C6 | Mapa-tabla propio con las cuatro rutas desde Madrid y una desde Barcelona |
| 9:30-11:00 | **¿Hay un mapa perfecto?** No: aplanar una esfera siempre deforma algo (piel de naranja). Otros mapas cambian una deformación por otra | P4 | Experimento con la naranja (recreación propia) y comparación de proyecciones |
| 11:00-12:30 | **Cierre:** «La próxima vez que veas una ruta curva en una pantalla, ya sabes que es la recta». Pregunta a los comentarios: «¿Cuál es tu viaje más largo?» | — | Globo 3D con la ruta del espectador |

**Por qué este orden:**
- primero se ve el engaño;
- después se entiende la geometría;
- luego el «culpable» (Mercator);
- luego lo que esconde (los tamaños);
- y al final, una regla que el espectador se lleva.

**Nada de aerolíneas, cabinas ni vientos.** Se dice una vez, sin fuentes de aviación: «En la vida real, otras cosas también cambian la ruta; eso es otra historia».

## 5. Material real (D-055, al menos 40 %)
- **NASA, dominio público:**
  - Blue Marble para el globo (ya usada en el piloto);
  - fotos de la ISS sobre Groenlandia, Escandinavia y Siberia (para la ruta a Tokio) y África.
  - **[PENDIENTE]** Buscarlas en images-api.nasa.gov (gratis).
- **Library of Congress:** el mapa de 1569 (P6).
- **Pixabay:** una ventanilla de avión con la tierra abajo y un aeropuerto genérico (sin marcas ni aerolíneas), solo para el gancho y el cierre. Además, la naranja y el globo terráqueo real.
- **Riesgo para el 40 %:** el vídeo es muy gráfico (mapas propios). Se compensa con fotos reales de la NASA de los lugares por los que pasa la línea y con el experimento real (hilo, globo y naranja) filmado o en stock.

## 6. Siguiente paso
1. Operaciones revisa la fase 1.
2. Se abre pubs.usgs.gov para cerrar P1-P4.
3. Fase 2: guion cronometrado.

**Gasto:** ninguno. La voz queda autorizada por D-ESTUDIO-070 una vez que Operaciones apruebe el guion.

## CORRECCIÓN 28/12 · rumbo fijo sobre WGS 84 (verificación de hechos de Operaciones)
**Qué estaba mal.** Antes, `calculos.py` medía la geodésica sobre el elipsoide WGS 84 y el rumbo fijo sobre una esfera (R = 6.371 km). Luego los restaba, mezclando dos modelos. Ahora los dos se miden sobre WGS 84: el rumbo fijo con la latitud isométrica elipsoidal y el arco de meridiano. Se reproducen con `python3 MONTAJE/calculos.py …`.

| Ruta | Geodésica | Rumbo fijo | Diferencia |
|---|---|---|---|
| Madrid-Tokio | 10.794 km | 12.625 km | **+1.831 km (17,0 %)** (antes, +1.801) |
| Madrid-Nueva York | 5.775 km | 5.945 km | **+170 km (3,0 %)** (antes, +155 y 2,7 %) |
| Madrid-Los Ángeles | 9.406 km | 10.206 km | **+801 km (8,5 %)** (antes, +777) |
| Madrid-Buenos Aires | 10.062 km | 10.075 km | **+13 km (0,1 %)** (antes, +38) |
| Barcelona-Los Ángeles | 9.696 km | 10.652 km | +956 km (ya no sale en el guion) |
| Madrid-Sídney | 17.676 km | 17.944 km | +267 km (ya no sale en el guion) |
| Madrid-Tenerife | 1.771 km | 1.772 km | **+1 km** (antes, +2) |

**Contraste.** Coincide con el cálculo independiente de Operaciones: +1.831 (12.624) todo en WGS 84, y +1.797 todo en esfera.
**No cambian:** las áreas (geodésicas sobre WGS 84), los factores de Tissot ni el 68,6° N.
