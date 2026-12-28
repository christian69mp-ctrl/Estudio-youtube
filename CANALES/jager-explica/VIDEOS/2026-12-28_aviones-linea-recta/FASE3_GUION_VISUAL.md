# «Por qué los aviones no vuelan en línea recta» · FASE 3: guion visual plano a plano

> La fase 2 la aprobó Operaciones (65473c7). Condición para esta fase: en el bloque 5 se puede **nombrar** Google Maps y OpenStreetMap, pero **en pantalla no va ningún logo ni ninguna captura de una app**. Se usa un mapa propio con la cuadrícula EPSG:3857, rotulado «proyección web, la que usan las apps de mapas».
> **Sin coste:** globo 3D propio (three.js, el motor del piloto), mapas propios, material real gratuito.
> **Numeración:** las frases son las de `FASE2_GUION_CRONOMETRADO.md` (0-134), contadas en orden.
> **Tipos de plano:**
> - **REAL:** documento o foto real;
> - **STOCK:** Pixabay;
> - **PROPIO:** gráfico o animación nuestra, con datos de `calculos.py`;
> - **REC:** recreación.

## ⚠ Reordenado por D-ESTUDIO-073 (28/12/2026): «no revelar el dato clave hasta pasar la mitad»
Nuevo orden de capítulos (los planos de cada capítulo de la tabla C no cambian; solo cambian el orden y la numeración de las frases):
1. Gancho.
2. Madrid-Tokio.
3. El truco del hilo: hilo, antípoda.
4. Lo que el mapa esconde: Groenlandia, Rusia, España.
5. En tu bolsillo.
6. Desde España.
7. **Re-gancho de la mitad.**
8. **Mercator 1569, el estiramiento, Tissot y la regla del ecuador y los meridianos: la explicación, desde las 6:52 (54 %).**
9. ¿Mapa perfecto?
10. Cierre.

La numeración exacta de las frases se rehace en el montaje con `guion_fase2.py`.

## A. Piezas propias (todas sin coste)

| Pieza | Qué es | Datos |
|---|---|---|
| **GLOBO** | El globo 3D del piloto (textura NASA Blue Marble), con la línea geodésica dibujada encima. Un punto blanco la recorre: «el avión» es solo un punto, sin modelo de avión ni marcas | Puntos de `g.npts` (pyproj) de C1-C6 |
| **DESPLIEGUE** | La pieza estrella. El globo se «desenrolla» en continuo, animando la proyección de esfera a Mercator, y la línea recta del globo se curva ante el espectador. Al revés para la loxodrómica | Interpolación entre las coordenadas 3D de la esfera y las de Mercator en un *shader* (como `ast_peninsula.html`) |
| **MERCATOR** | Mapa plano propio en Mercator web (±85,06°), con la cuadrícula visible y el rótulo **«en este mapa»** siempre que se comparen tamaños | Natural Earth (dominio público), EPSG:3857 (E1) |
| **HILO** | Experimento: un hilo tenso sobre el globo de Madrid a Tokio, que «busca» el camino más corto | Geodésica C1. **[PENDIENTE]** Si se encuentra en Pixabay un clip real de un globo terráqueo girando, se usa como fondo y el hilo se dibuja encima (REC) |
| **TUBO** | Un cilindro de papel alrededor del globo que se desenrolla: arriba y abajo se estira | S4 |
| **TAMAÑO REAL** | Groenlandia, Rusia y España recortadas que se deslizan sobre el mapa hasta el ecuador y encogen o crecen. África se rellena con EE. UU., China, India y 15 Españas (en superficie) | C7, C8, C13, C15. Rótulos: «en este mapa» / «en la realidad» |
| **TISSOT** | Círculos iguales de 500 km sobre el globo que pasan al mapa: 1,00 / 1,31 / 3,24 / 5,76 | C12, S10 |
| **TABLA-RUTAS** | Desde Madrid, las 7 rutas en el globo y en el mapa a la vez, cada una con su «+X km»: NY, LA, BCN-LA, Sídney, Tokio, Buenos Aires y Tenerife | C1-C6, C14 |
| **NARANJA** | Una piel de naranja que se intenta aplanar y se rompe (REC) | S6. **[PENDIENTE]** Clip real en Pixabay de pelar una naranja |
| **PROYECCIONES** | El mismo mundo en Mercator, en cilíndrica de áreas iguales (tipo Peters) y en gnomónica (centrada en Madrid, con la ruta a Tokio recta) | S7, S11, S12. Con pyproj, propio |
| **ELIPSOIDE** | La Tierra achatada, exagerada a propósito, con el rótulo «21 km» y «WGS 84» | S13 |

## B. Material real

| Clave | Qué es | Licencia | Para |
|---|---|---|---|
| NASA Blue Marble | Textura del globo | Dominio público (ya usada en el piloto) | GLOBO y DESPLIEGUE |
| NASA ISS | Escandinavia, el mar Blanco, Siberia, Groenlandia, África, Nueva Zelanda y la península | Dominio público. **[PENDIENTE]** Buscarlas en images-api.nasa.gov (gratis) | Insertos de 2-3 s cuando la línea pasa por cada sitio |
| Mapa de Mercator de 1569 | Hoja en la Library of Congress (ítem 2010592481) | **[PENDIENTE]** La LoC respondió 429; reintentar. Se usa si dice «No known restrictions»; si no, la URL va a Operaciones | Frases 44-49 y 58 |
| Pixabay | Globo terráqueo real girando, brújula, naranja, un mapa de papel desplegado sobre una mesa, ventanilla de avión con nubes (sin marcas ni aerolínea) | Pixabay | Gancho, 12-16, 51-53, 113, 130 |
| Snyder (USGS PP 1395) | Página real del manual con la frase citada | Dominio público | 55-56 y 85 (cita en pantalla) |

**Sin logos ni capturas de Google Maps u OpenStreetMap** (condición de Operaciones). **Sin aerolíneas, cabinas ni aeropuertos con marca** (separación de canales).

## C. Plano a plano

| Frases | t | Plano | Tipo | Por qué |
|---|---|---|---|---|
| 0-1 | 0:00 | MERCATOR: aparece una ruta Madrid-Tokio curvada hacia el norte; un punto blanco la recorre y sube hasta el «círculo polar» | PROPIO | El gancho: lo raro, en los primeros 3 s |
| 2-3 | 0:09 | DESPLIEGUE inverso: el mapa se enrolla en GLOBO y la curva se vuelve recta | PROPIO | La revelación del gancho, en los primeros 10 s (nota 2 de la fase 1) |
| 4 | 0:19 | Vuelve el mapa: la regla roja «+1.801 km» | PROPIO | El dato que engancha |
| 5 | 0:24 | MERCATOR con Groenlandia resaltada «¿?» y rótulo «en este mapa» | PROPIO | Adelanta el segundo engaño |
| 6 | 0:31 | Globo real girando (Pixabay) y título | STOCK | Promesa |
| — | 0:35 | Logo (1,5 s) | marca | Norma de marca |
| 7-11 | 0:36 | Tarjeta del capítulo 1. Hoja de papel con una recta, que se curva sobre una esfera; el ecuador se ilumina como círculo máximo | PROPIO | Qué es una recta en una bola |
| 12-16 | 1:04 | HILO sobre el globo: Madrid → Tokio, el hilo se tensa y sube | REC + STOCK | Experimento que se puede hacer en casa |
| 17-19 | 1:31 | El hilo Madrid → ecuador y Madrid → polo; las dos líneas se ven rectas también en el mapa | PROPIO | Las dos excepciones (S3) |
| 20-22 | 1:48 | GLOBO: Madrid y su antípoda (Nueva Zelanda); de la antípoda salen 12 líneas en todas direcciones y todas llegan a Madrid. Inserto: Nueva Zelanda desde la ISS | PROPIO + REAL | Geometría sorprendente con lugar real |
| 23-24 | 2:07 | **RE-GANCHO:** el mapa curvo frente al hilo recto, con «¿?» | PROPIO | Retención |
| 25-35 | 2:19 | Tarjeta del capítulo 2. GLOBO siguiendo el punto: chinchetas de París (71 km), Copenhague (33 km) y Estocolmo (5 km); el círculo polar se ilumina sobre el **mar Blanco** (4.000 km); «68,6° N» en el punto más al norte; Siberia; Japón. Insertos ISS: Escandinavia, mar Blanco, Siberia | PROPIO + REAL | El viaje real, paso a paso, con lugares que se ven |
| 36-40 | 3:14 | MERCATOR: una regla une Madrid y Tokio («rumbo fijo 92°»); la línea recorre Italia, Grecia, Turquía, Irán, Asia central, China y Corea, y aparece el contador «12.595 km / +1.801» | PROPIO | La «recta» del mapa, calculada (C17) |
| 41-43 | 3:44 | Las dos líneas juntas en el globo, con el rótulo «GEOMETRÍA: la línea más corta posible» | PROPIO | La frase honesta (nota 3): sin aviones ni vientos |
| 44-49 | 3:59 | Tarjeta del capítulo 3. Mapa de 1569 (LoC, si se confirma); si no, una ficha propia «Mercator · 1569 · 21 hojas · 1,3 × 2 m · *ad usum navigantium*». Rupelmonde y «atlas» en una línea del tiempo | REAL o PROPIO | El documento original |
| 50-54 | 4:26 | Brújula real (Pixabay) → en MERCATOR, un barco-punto sigue un rumbo fijo en línea recta; al lado, el GLOBO con su espiral | STOCK + PROPIO | Para qué servía: navegar con brújula |
| 55-56 | 4:54 | Página real de Snyder (USGS) con la frase resaltada | REAL | Fuente literal en pantalla |
| 57-61 | 5:05 | Animación de los paralelos que se separan hacia los polos; línea del tiempo: Etzlaub 1511, Mercator 1569, Wright 1599, cartas náuticas 1910 | PROPIO | Cómo estiró el mapa y quién vino antes y después |
| 62-66 | 5:36 | TUBO: el cilindro de papel se desenrolla; el rótulo «no es una sombra: es un cálculo»; Groenlandia se hincha arriba | PROPIO | Intuición de la proyección (S4) |
| 67-74 | 6:08 | Tarjeta del capítulo 4. TAMAÑO REAL: Groenlandia frente a África «en este mapa» → «en la realidad»; África rellena con EE. UU., China, India y 15 Españas; Rusia «2,47×» → «0,57×». Inserto: Groenlandia desde la ISS | PROPIO + REAL | El engaño de los tamaños con cifras propias (nota 1) |
| 75-77 | 6:44 | Groenlandia se desliza hacia el ecuador y encoge; factor «×1,7 en Madrid · ×10,5 en Groenlandia» | PROPIO | La razón, a la vista |
| 78-82 | 7:00 | TISSOT: los círculos iguales en el globo pasan al mapa y crecen | PROPIO | La forma más clara de ver la distorsión (S10) |
| 83 | 7:26 | El mapa se estira hacia arriba sin fin; «85,06°» y «∞» | PROPIO | Los polos no caben |
| 84-86 | 7:31 | La península real (ISS) y luego España en el mapa, «×1,72»; un pupitre o un mapa escolar genérico (Pixabay, sin marcas) | REAL + STOCK | Nos toca a nosotros y al colegio (S5) |
| 87-93 | 7:48 | Tarjeta del capítulo 5. MERCATOR con la **cuadrícula EPSG:3857** y el rótulo «proyección web, la que usan las apps de mapas». Zoom a una calle genérica dibujada (sin capturas ni logos); al alejarse, Groenlandia enorme | PROPIO | Cumple la condición de Operaciones |
| 94 | 8:21 | **RE-GANCHO:** España iluminada en el globo, «¿cuánto te engaña a ti?» | PROPIO | Retención |
| 95-107 | 8:27 | Tarjeta del capítulo 6. TABLA-RUTAS: cada ruta aparece en el globo y en el mapa a la vez, con su «+X km». Tokio en rojo, Buenos Aires y Tenerife en verde. Regla final: «solo coinciden por el ecuador o un meridiano» | PROPIO | El dato personal, desde España |
| 108-110 | 9:30 | Globo real (Pixabay) con un hilo dibujado de «tu ciudad» a un destino | STOCK + REC | Llamada a probarlo, que da participación |
| 111-117 | 9:49 | Tarjeta del capítulo 7. NARANJA que se rompe; tres mapas del mundo distintos, cada uno con «sacrifica: …» | STOCK/REC + PROPIO | No existe un mapa perfecto (S6) |
| 118-120 | 10:16 | PROYECCIONES: el mapa de áreas iguales (tipo Peters), con África y Groenlandia a su tamaño real y los continentes «estirados como chicle»; fechas 1855 · 1910 · 1967 | PROPIO | Snyder, pág. 76 |
| 121-124 | 10:36 | PROYECCIONES: gnomónica centrada en Madrid, con la ruta a Tokio **recta** y los bordes deformados; no cabe medio mundo | PROPIO | S7 y S11 |
| 125-129 | 10:59 | GLOBO limpio y luego ELIPSOIDE exagerado, «21 km · WGS 84»; vuelta a la naranja | PROPIO | Cierre conceptual |
| 130-134 | 11:29 | GLOBO con la ruta a Tokio otra vez recta; ventanilla con nubes (Pixabay, sin marca) y la pregunta «¿cuál es tu viaje más largo?» | PROPIO + STOCK | Cierre en círculo con el gancho |
| — | 11:55 | Pantalla final de 18 s: logo grande animado y créditos en los últimos 4,5 s | marca | Norma de marca |

## D. Comprobaciones
- **Material real (D-055, al menos 40 %).** Riesgo alto: es un vídeo de mapas. El plan:
  - el globo usa la foto real de la NASA (Blue Marble);
  - en cada lugar que nombra la línea entra un inserto de la ISS de 2-3 s (París, Escandinavia, el mar Blanco, Siberia, Japón, Groenlandia, Nueva Zelanda, África, la península);
  - el documento de 1569 y la página de Snyder;
  - y stock real: globo, brújula, naranja y ventanilla.

  [PENDIENTE] Medir el porcentaje sobre el montaje. Si no llega al 40 %, se alargan los insertos de la ISS.
- **Repeticiones:** el GLOBO y el MERCATOR son el hilo del vídeo, pero cada vez enseñan algo nuevo; ningún clip de stock sale más de 2 veces.
- **Separación de canales:** sin aerolíneas, cabinas, aeropuertos con marca ni vientos.
- **Condición de Operaciones:** sin logos ni capturas de apps.
- **RECREACIÓN** en el hilo dibujado y en la naranja si es animación.
