# Crítica de dirección y montaje · segunda tanda · 28/12/2026
Canal: Estudio | Proyecto: revisión independiente de montajes (5 canales) | Fase: control de calidad (D-075, D-076, D-078)

Revisor independiente (solo lectura de los canales; este es el único archivo escrito). Fuente: las hojas de contactos que indica cada apartado, más guiones y fichas de cada carpeta. Todo lo que digo sobre retención es **[INTERPRETACIÓN]** a partir de fotogramas fijos: no he visto los vídeos en movimiento ni oído el sonido. Por eso los segundos son los de la marca de tiempo de cada celda.
Las soluciones son todas gratuitas (D-080): ffmpeg, Python (PIL, numpy), three.js, Pixabay, Commons, NASA y LoC.

**Notas: profesional / retención a los 30 s (1-10)**
| Canal | ¿Parece de estudio profesional? | ¿Retendría al 80 % a los 30 s? | Veredicto |
|---|---|---|---|
| Aviación · Haneda JAL 516 (v1) | 6,5 | 5 | **Rehacer el tramo 0:00-0:36** y una pasada global |
| Archivos Sagrados · Shapira (v4) | 5,5 | 4 | **Rehacer el tramo 0:00-0:46** |
| Explica · aviones en línea recta (animática v2/v3) | 6 | 6,5 | **Una pasada más**, con una corrección de veracidad obligatoria |
| Historias Prohibidas · Jubany (solo animaciones) | 5 | no se puede evaluar: no hay montaje | **Rehacer 4 de las 9 animaciones** antes de montar |
| Código Mafia · PCC Bolivia (sin render) | no se puede evaluar: sin render (plan: 6,5) | no se puede evaluar (plan: 6) | **Una pasada más al guion visual** antes de renderizar |

---

## Avisos que afectan a varios canales (lo más grave)

1. **Tres canales con la misma estética de «expediente con sello rojo»** (CLAUDE.md §4):
   - **Archivos** (hoja global, celdas 0:20, 0:50, 3:10, 5:20, 7:40-8:00 y 10:30): papel sepia, carpetas «EXPEDIENTE SHAPIRA» y sellos rojos «FALSO» y «A FAVOR DE AUTÉNTICO».
   - **HP** (`GUION_VISUAL.md`): su identidad es «El expediente», con sepia, lacre `#7A1E1E` y EB Garamond. La hoja de animaciones es papel sepia con acento rojo.
   - **CM** (`FASE3_GUION_VISUAL.md`): el «expediente PCC» en corcho con hilo rojo, fichas sin foto y sellos «ACUSADO» / «CONDENADO» / «PLANIFICADO».
   - Además, el `ESTILO.md` de Archivos dice textualmente que **no** reutiliza «sellos». La v4 lo incumple.
   - **Arreglo:**
     - **Archivos** deja los sellos y el «expediente» visual y pasa a un **lenguaje de museo y scriptorium**: fondo de piedra o vitrina oscura, luz cenital dorada, cartelas de museo en Cormorant/Cinzel (como dice su ESTILO) y anotaciones a tinta en el margen. «FALSO» y «AUTÉNTICO» van como **cartela de catálogo** («Dictamen 1883: falsificación») en dorado sobre negro, no como sello.
     - **HP** se queda con el papel y el lacre: es su identidad registrada.
     - **CM** cambia sellos y fichas de papel por un **lenguaje de noticiario**: pantallas, rótulo inferior de informativo, ficha policial digital (azul y negro, monoespaciada) y mapa táctico. Puede quedarse el corcho con hilo, pero sin sellos de tinta.
   - Coste: cero. Son cambios de plantilla en los scripts de rótulos (`pcc_graf.py`, el motor de Archivos).
2. **La misma mascota en Aviación y en Explica:**
   - Aviación, hoja global, 11:40: avatar de dibujos con cascos, «JAGER AVIACIÓN».
   - Explica: tarjetas de capítulo 3:15 y 8:30 y cierre 10:45, el mismo chico de dibujos.
   - Mezcla las marcas y, en Aviación, rompe el tono Netflix/HBO justo en el último fotograma.
   - **Arreglo:** en Aviación, pantalla final sobria con el logotipo tipográfico del canal sobre un plano nocturno de pista. La mascota se queda solo en Explica, donde encaja con el tono alegre.
3. **Posible clip de stock compartido:** la ventanilla con nubes de Explica (0:05-0:06 y 10:15) y la ventanilla con fuego de Aviación (0:04-0:05) parecen el mismo encuadre de Pixabay.
   - **[HIPÓTESIS]**: hay que comprobarlo comparando el hash perceptual del fotograma con `imagehash` en Python.
   - Si es el mismo clip, sale de uno de los dos canales; mejor de Aviación (ver más abajo).
4. **Tokio de noche en Aviación y en Explica:** Explica usa la foto real de la NASA desde la ISS de Tokio y su bahía (4:30). Aviación no debe usar esa foto ni otras de la ISS sobre Tokio.

---

## 1 · Jager Aviación · Haneda JAL 516 · v1 (`HOJAS/v1_0-36s_1fps.jpg`, `v1_global_20s.jpg`)
**Profesional 6,5 · Retención a los 30 s: 5**

Los esquemas de puertas en azul plano y el reloj fijo funcionan y son la ventaja real del vídeo, como ya dice `CONTROL_BPLUS.md`. El gancho, en cambio, no tiene ni un fotograma del avión y tiene tres bloques de 3-4 s sin cambio visual. Con eso no se llega al 80 % a los 30 s.

### Los 5 problemas más graves
| # | Dónde | Problema | Solución gratuita |
|---|---|---|---|
| 1 | 0:00-0:03 | El primer fotograma es una **textura de partículas de fuego naranja** sin avión, sin pista y sin texto. No es la escena de la miniatura B («5 NO SE ABRÍAN», esquema de puertas), así que **incumple la regla 1 de D-078**. Cuatro segundos de fuego abstracto parecen salvapantallas. | Abrir con **el esquema de la miniatura B**, idéntico: fuselaje con las 8 puertas, las 5 X entrando una a una en 0:00-0:02 con un golpe seco en cada una, y rótulo «5 NO SE ABRÍAN». Después, corte a la ventanilla. El fuego de partículas pasa a ser solo una capa al 30 % sobre el esquema (ffmpeg `blend=screen`) |
| 2 | 0:10-0:13, 0:19-0:22, 0:29-0:32 | Tres bloques de **4 s casi inmóviles**: «379 · 42 · 8» repetido cuatro veces sobre el mismo plano de cabina; el esquema con las tres pastillas MEGAFONÍA / INTERFONO / ORDEN, que apenas cambia; y «≈ 10 MIN» cuatro veces sobre el pasillo. **Incumple la regla 4 de D-078** (un cambio cada 2-3 s). | Partir cada bloque en dos: (a) a los 2 s, empuje del 8 % (`zoompan`) o un corte a otro encuadre; (b) en el esquema, tachar cada pastilla con su propio golpe de sonido a los 0,7 s, con el **3D de la escena C5 en three.js** que ya existe; (c) el «≈ 10 MIN» se convierte en un reloj que corre de 00:00 a 10:00 en 2 s, y corte |
| 3 | 0:10-0:13, 0:29-0:32, hoja global 8:40 y 9:20 | El stock de cabina es **de día, con luz y con pasajeros tranquilos**, y de un pasillo único de fuselaje estrecho (configuración 3-3). La escena es de noche, con humo, en un A350 de dos pasillos (3-3-3). Choca con la voz y con el «estándar Netflix». | Etalonado nocturno en ffmpeg (`eq=brightness=-0.25:saturation=0.4`, `colorbalance` hacia el azul, viñeta) más una capa de humo gris de Pixabay en `blend=screen`. Mejor aún: buscar en Pixabay «wide body cabin dark» y usar solo planos sin caras. Rótulo «IMAGEN DE ARCHIVO» en cada plano de cabina |
| 4 | 0:33-0:35 | La **pregunta abierta del gancho** («¿Cómo salen 379 sin orden de evacuar?») está en un rótulo diminuto, de unos 14 px, arriba del todo, sobre una postal genérica de la bahía de Tokio. Es la frase que retiene y no se lee en el móvil. | La pregunta, a ≥ 64 px y centrada, sobre el **esquema de puertas en negro** con solo L1 y R1 en verde. Fuera la postal |
| 5 | Global 6:00 | **«SUSCRÍBETE» sobre la Skytree justo entre el choque (5:40) y el fuego (6:20)**. Interrumpe el clímax. Además, la Skytree sale 3 veces (5:00, 6:00, 10:20) y la bahía de Tokio otras 2: parecen postales. | Mover la petición de suscripción a **justo después de que se abran L1/R1 (≈ 7:40-8:00)**, que es un «dato fuerte entregado» y sigue dentro del 40-60 % de D-076. En las postales, sustituir 2 de las 3 Skytree por planos de pista o aeropuerto de noche de Pixabay. Para el resto, usar fotos de Haneda de Commons (CC BY-SA) |

Además:
- **Global 11:40:** la mascota de dibujos en la pantalla final rompe el tono (ver el aviso 2).
- **Global 3:20:** la figura de la JTSB es ilegible en miniatura. Hay que hacer zoom al recuadro que se cita (`crop` + `zoompan`), no enseñar la página entera.

### Veracidad
- **0:04-0:05:** la composición de ventanilla con fuego es una **imagen sintética del suceso**. Necesita el rótulo «RECREACIÓN» (CLAUDE.md §6) y no lo veo en la hoja.
- **Global 1:00:** un plano diurno de la bahía de Tokio con «TERREMOTO DE NOTO · 1 ENE» **sitúa el terremoto en Tokio**. Noto está a unos 300 km. Hay que cambiarlo por un mapa propio de Japón (Natural Earth) con Noto y Haneda.
- **Global 7:20:** ««緊急脱出!»» en pantalla como cita. Solo puede ir entre comillas si es la palabra literal del borrador de la JTSB (p. 134). Si no lo es, se rotula en castellano y sin comillas de cita.
- **Global 3:00:** el panel de cabina de stock («NO CONSTAN») no es de un A350 ni de un Dash 8. Necesita «IMAGEN DE ARCHIVO».
- **Primer fotograma real:** en Commons hay fotos del avión matrícula **JA13XJ** antes del accidente. Una foto real de ese avión, con su crédito, sube la autenticidad sin coste y sin caras, que es la carencia que señala `CONTROL_BPLUS.md`. **[PENDIENTE]** confirmar la licencia de cada foto.

**Veredicto: rehacer el tramo 0:00-0:36** (los problemas 1, 2 y 4) y una pasada global (3, 5, mascota y veracidad). El resto del vídeo está bien estructurado.

---

## 2 · Archivos Sagrados · Pergamino de Shapira · v4 (`hoja_contactos_0a36s.jpg`, `hoja_contactos_global_10s.jpg`)
**Profesional 5,5 · Retención a los 30 s: 4**

El archivo de época (fotocromos del British Museum, *The Athenaeum*, Bonfils) es excelente y es la mejor materia prima de la tanda. El montaje del gancho la desaprovecha: hay marcas de trabajo en pantalla, fotos repetidas, fotogramas casi vacíos y un sistema de rótulos que copia a HP y a CM.

### Los 5 problemas más graves
| # | Dónde | Problema | Solución gratuita |
|---|---|---|---|
| 1 | 0:00-0:03 (y global 0:40, 5:20) | **Etiqueta roja «FRASE NUEVA (a) PENDIENTE DE GRABAR» quemada en la imagen**. Además, el fotograma 1 es una textura de cuero sin el sello «¿FALSO?» y sin «1883». La FICHA (punto 93) pide que sea la miniatura A, así que **incumple la regla 1 de D-078**. Hoy el gancho no dice «Moisés» en los primeros 3 s (lo reconoce la FICHA, punto 94: «no cumple la regla 2»). | No exportar nada con esa marca. Grabar la frase nueva (a). El fotograma 0 = la miniatura A exacta («¿FALSO?» + «1883» sobre la tira), con sonido desde el fotograma 1. Si la voz no está, **no se entrega**: un hueco temporal con marca de trabajo no es un montaje |
| 2 | 0:13-0:15, 0:21-0:23 | Dos bloques de **3 s sobre la misma textura de cuero** sin cambios, y el dato más fuerte del gancho («1.000.000 £») en una serif fina y pequeña sobre esa textura, mal contrastado. | «1.000.000 £» a ≥ 120 px en Cinzel, con un conteo de 0 a 1.000.000 en 0,8 s con «tic» de máquina, y un empuje del 6 %. A los 1,5 s, corte al grabado del British Museum. Nunca más de 2 s sobre la textura |
| 3 | 0:31-0:34 | **Fotogramas casi vacíos**: las 15 tiras «desaparecen» y quedan 2-3 s de papel liso. En el móvil, eso parece un fallo de render, y es el punto donde más gente se va. | La desaparición dura 1 s como mucho: las tiras se apagan una a una a 4 fps con un golpe de sonido grave. Corte inmediato a «2021» con un empuje. Si el papel liso es intencionado, que tenga **algo que mirar**, como la sombra de la vitrina vacía con la cartela «PARADERO DESCONOCIDO» |
| 4 | 0:06-0:10 y en toda la hoja global | **Repeticiones**: el fotocromo del British Museum 2 s seguidos dos veces; el dibujo de la sala de lectura **3 s idénticos** (0:08-0:10); el retrato de Shapira **6 veces** (global 1:00, 3:10, 5:30, 6:10, 7:00 y 10:10); la calle de Jerusalén 3 veces. | Cada repetición, con otro encuadre (recorte 2× de la foto en alta, primero la mano, luego el sombrero, luego la mirada) y un movimiento distinto (`zoompan` hacia otro punto). Máximo 2 usos del retrato a cara completa. LoC (colección Matson) tiene más fotos de Jerusalén de 1880-1900 con «No known restrictions» |
| 5 | Global: más de 20 de 72 celdas son tarjetas de texto | **Demasiadas tarjetas de texto** de 3-4 líneas en serif de unos 26-30 px (global 1:40, 2:00, 2:40, 3:20, 4:40, 5:40, 7:30-8:00, 9:40-10:00…). Es un ensayo leído, no un documental. Los pies («resumen · fuente: Wikipedia…») miden menos de 14 px y no se leen. | Fijar un tope del 15 % de tarjetas (la regla de CM es buena). Cada cita de experto pasa a ser **una línea grande sobre su objeto** (la opinión de Lemaire sobre el facsímil de las letras, con un subrayado que se dibuja). Pies de fuente a ≥ 28 px |

### Veracidad
- **La tira de la miniatura A y del gancho:** la FICHA habla de la «tira real» y de «la foto de una tira»; los créditos dicen que las 15 tiras son una reconstrucción hecha con esa textura.
  - **[PENDIENTE]** confirmar la procedencia exacta de `foto_tira1`.
  - Si no es una fotografía documentada de un original de 1883, no se puede presentar como «la tira real» en la miniatura ni en el gancho, que hoy van **sin rótulo**.
  - Si es una reconstrucción, debe llevar «RECONSTRUCCIÓN» visible, a ≥ 28 px; hoy, en 0:27-0:35, mide unos 12 px.
- **Voz y imagen:** la voz dice «dos tiras» (0:05) y la imagen enseña 15. Hay que rotular «se exponen 2 de 15» o enseñar solo dos.
- **Estela de Mesha:** sale cerca de la cerámica falsa (global 0:60 y 10:06, «1 · LAS LETRAS»). Necesita el rótulo «AUTÉNTICA · Louvre AO 5066» para que nadie la tome por una de las falsificaciones.
- **Separación:** sellos y «expediente», ver el aviso 1.

**Veredicto: rehacer el tramo 0:00-0:46.** Además, una pasada global para repeticiones, tarjetas y rótulos (cambiar los sellos por cartelas de museo).

---

## 3 · Jager Explica · aviones en línea recta · animática v2 y v3 (`HOJA_v2_0-36s_1fps.jpg`, `HOJA_v3_cada15s.jpg`)
**Profesional 6 · Retención a los 30 s: 6,5**

Es el gancho mejor escrito de la tanda: «esta línea no es recta», luego la pantallita del avión, la curva sobre el globo, +1.801 km, Groenlandia y «al final sabrás…» antes del 0:32. Cumple sobre el papel las reglas 2, 4 y 5 de D-078. El globo 3D es el mejor recurso visual de las cinco piezas. Lo que falla es la coherencia de estilo y un error de proyección.

### Los 5 problemas más graves
| # | Dónde | Problema | Solución gratuita |
|---|---|---|---|
| 1 | 0:20-0:25 («TU MAPA», «+600 km», «+1.801 km») | **El «mapa del móvil» es una textura de satélite en proyección equirectangular**, con una cuadrícula de celdas iguales y Groenlandia sin inflar. No es Mercator web. La recta roja sobre ese mapa **no es la loxodrómica** de 12.595 km de la que sale el +1.801 (C17). El `FASE3_GUION_VISUAL.md` pide «MERCATOR, EPSG:3857» para este plano. **Es un error de veracidad.** | Reproyectar la textura de la NASA (Blue Marble, dominio público) a EPSG:3857 con `pyproj` + `numpy` (remapeo por filas) o directamente en el *shader* de three.js. Recortar a ±85,06°. La recta roja = rumbo fijo de 92° calculado. Mientras tanto, usar el mapa plano de dibujos, que sí es Mercator |
| 2 | 0:00-0:12 | **Tres estilos en 12 s**: mapa plano de dibujos (0:00) → satélite plano (0:03) → foto de ventanilla (0:05) → dibujos en tableta (0:07) → satélite (0:11) → globo (0:13). El ojo no sabe cuál es «el mapa». | Dos lenguajes y nada más: **DIBUJOS = el mapa que te engaña (Mercator)** y **GLOBO SATÉLITE = la realidad**. Fuera el satélite plano. La regla se dice una vez con un rótulo («tu mapa» / «la Tierra de verdad») y se mantiene en todo el vídeo |
| 3 | 0:28-0:30 y 3:30 | Las cifras de Groenlandia y África se cruzan: en 0:28, «En el mapa: 35,3 M km²» (Groenlandia) y en 3:30, «33,5 M km²» junto a «ÁFRICA = 13,8 × GROENLANDIA». Son dos cifras casi anagramas que significan cosas distintas, en el mismo cuadro y sin decir de quién es cada una. En 0:23-0:24, «+600 km» y «+1.801 km» seguidos se leen como dos datos. | Cada cifra, pegada a su forma y con su color: «Groenlandia: 35,3» en verde sobre Groenlandia y «África: 33,5» en naranja sobre África. La cifra real va en otra línea, marcada «de verdad: 2,17». El contador de km no se muestra hasta que se para en 1.801 (`enable='gte(t,X)'` en drawtext) |
| 4 | Global 1:00, 1:45, 4:15, 6:00, 6:15 | **Stock de relleno sin intención**: un mapa antiguo de textura (dos veces), un globo terráqueo de escritorio, unas manos con un móvil y una brújula sobre gris. Bajan el nivel a «vídeo de banco de imágenes» en los minutos 1-6, el tramo crítico de D-076. | Cambiar cada uno por una pieza propia: el mapa de Mercator de 1569 (LoC/Commons, ya en disco) con zoom a su leyenda; el móvil, por un marco de teléfono dibujado con el mapa de dibujos dentro (como la tableta de 0:07); la brújula, por la animación del barco que sigue un rumbo fijo (FASE3, 4:26) |
| 5 | Toda la animática | **Barra «GUÍA n: …» quemada abajo, cronómetro rojo arriba a la izquierda** y la página del manual del USGS (6:30) ilegible. Todo esto es normal en una animática, pero **no puede salir así**. La página del USGS en miniatura no aporta nada. | Exportación final sin capas de guía. Del USGS, solo la frase subrayada, ampliada a ≥ 48 px con el resto en desenfoque (`boxblur` + `overlay`) |

### Veracidad y separación
- **Proyección:** el problema 1 es obligatorio. Si un espectador comprueba que «su mapa» no es así, el vídeo pierde la credibilidad del canal.
- **Mascota:** compartida con Aviación (aviso 2). En Explica sí encaja.
- **Tema y fotos:** el tema es de aviación, pero el enfoque es la geometría de los mapas, así que la separación está bien. Hay que vigilar que no comparta clips de ventanilla con Aviación (aviso 3).
- **Imágenes reales:** las fotos de la NASA (ISS 2024 y 2025, Apolo 17) llevan «Foto real · NASA». Bien rotuladas.

**Veredicto: una pasada más**, con el problema 1 como condición para entregar.

---

## 4 · Historias Prohibidas · Jubany (`MONTAJE/hoja_animaciones.png`, la única hoja que hay)
**Profesional 5 · Retención a los 30 s: no se puede evaluar (no hay montaje ni hoja de 0-36 s)**

La paleta (papel, negro y lacre) es seria y adecuada para un *true crime* humano. Pero las animaciones son dibujos lineales planos, sin profundidad ni textura de trazo, y cuatro de ellas comunican mal o, peor, comunican algo falso.

### Los 5 problemas más graves
| # | Dónde | Problema | Solución gratuita |
|---|---|---|---|
| 1 | Fila «arbol_y», 3.ª celda | **El árbol del cromosoma Y pinta en rojo a TODA la descendencia**, con siluetas sin sexo. Da a entender que hijas, hermanas y sobrinas comparten el Y. Es falso: es un error científico en el punto central del caso. Además, en la 2.ª celda la última generación sale en negro y en la 3.ª en rojo, sin explicarlo. | Siluetas con dos formas (hombre / mujer, sin rasgos). Las mujeres siempre en gris, con «sin cromosoma Y». Solo la línea masculina se tiñe de rojo, de padre a hijo, y el rótulo final «señala una línea familiar masculina, no a una persona». Es un cambio en `anim_jubany.py` |
| 2 | Fila «custodia», 2.ª celda | La **cadena rota aparece sin atribución** y «TESIS DE LA DEFENSA» solo llega en la 3.ª celda. Durante 1-2 s se afirma como hecho que la custodia se rompió. | «TESIS DE LA DEFENSA» entra **en el mismo fotograma** en que se abre el primer eslabón, y la cadena entera se queda en gris discontinuo («según la defensa») hasta que se acabe la frase |
| 3 | Pies «ESQUEMA · …» de todas las filas | Los pies («ESQUEMA · NO SON LOS DATOS DEL INFORME», «RECREACIÓN · ESQUEMA») miden a ojo unos 10-14 px a 1080p. La regla de Operaciones en `GUION_VISUAL.md` exige ≥ 28 px con contraste alto. En «barras», ese pie es lo único que evita que se lea como un electroferograma real. | Pies a 30 px, en negro al 85 % sobre una banda de papel más clara, abajo a la izquierda y fuera de la franja de subtítulos. En «barras», además, el rótulo «ILUSTRATIVO» arriba, a 44 px |
| 4 | Filas «reloj» y «sala» | El **reloj de prescripción no tiene años ni cifras**: la aguja va de las 9 a las 12 y no dice nada. La **«sala genérica»** son cinco líneas y dos rectángulos, demasiado pobre. Además, el propio `GUION_VISUAL.md` la sustituye por la foto real del Palau de Justícia. | Reloj → regla del tiempo «2001 ······ 2021 (20 años)», con el tramo que se consume en lacre y la cifra del plazo legal con su fuente (**[PENDIENTE]**: que la confirme el guion). Quitar la animación «sala» del montaje: se usa la foto de Commons con empuje lento y el rótulo «JURADO», como ya se decidió |
| 5 | Todas las filas | **Animación plana, sin acabado**: trazo uniforme, sin grano en movimiento, sin sombra de papel y sin trazos que se dibujen. Así parece una diapositiva, no un documental de HBO. La «mezcla» (tres ondas) no explica nada, y su rótulo «restos de varias personas» casi no se ve en la 1.ª celda. | En `acabado_papel.py`: (a) los trazos se dibujan progresivamente (máscara por longitud de trayecto, 0,6 s); (b) grano de 16 mm animado por fotograma y una leve vibración del papel (±1 px); (c) un poco de profundidad: el papel sobre la mesa con sombra y un empuje lento de 3 %. «Mezcla»: tres siluetas de perfil cromático que se superponen sobre el jersey, en vez de ondas abstractas |

Además:
- **Jersey:** «LATERAL IZQUIERDO INFERIOR» está marcado a la derecha del espectador. Es correcto si el jersey se ve de frente, pero hay que rotular «vista frontal» para que nadie lo lea al revés.

### Veracidad y separación
- **Problemas 1 y 2:** son de veracidad y son obligatorios.
- **Caras:** sin caras. Bien.
- **Separación:** la identidad de papel y lacre es de HP. Son Archivos y CM los que deben apartarse de ella (aviso 1).

**Veredicto: rehacer las animaciones «arbol_y», «custodia», «reloj» y «sala»** (esta última se elimina), y añadir acabado a todas. Para juzgar el ritmo y el gancho, falta la hoja de 0-36 s a 1 fps del montaje.

---

## 5 · Código Mafia · PCC / Clínica Las Américas (sin hoja de contactos ni render)
**Profesional: no se puede evaluar (plan: 6,5) · Retención: no se puede evaluar (plan: 6)**

Busqué «hoja», «contact» y archivos .mp4 en la carpeta: **no hay montaje renderizado**. Reviso `FASE3_GUION_VISUAL.md` y `MINIATURAS/COMPARACION_MOVIL_v3.png`. El plan tiene buenas ideas propias (el contador «7 contra 30» como motivo y el mapa como columna vertebral), pero tiene riesgos.

### Los 5 problemas más graves (del plan)
| # | Dónde | Problema | Solución gratuita |
|---|---|---|---|
| 1 | Gancho, filas 0-14 (0:00-0:31) | **13 de los 17 planos del gancho son stock de Pixabay** (siluetas tácticas, todoterrenos, linternas) con «RECREACIÓN **discreto**». La competencia del tablero (Latina, Mirror, DNews) enseña **las cámaras reales**. El espectador de un noticiario esperará metraje real y, con un rótulo discreto, el stock de un comando armado se leerá como metraje del asalto. | «RECREACIÓN» a ≥ 28 px y fijo durante todo el bloque de la noche, no plano a plano. Y otro lenguaje para la noche: **el monitor de vigilancia genérico con 4 cuadros y marca de tiempo «02:30:14»** (ya previsto en la fila 24), con siluetas dibujadas en tinta azul. Se lee como «reconstrucción de cámaras», es propio y no se confunde con el metraje real |
| 2 | Fila 7 (0:14) | El **nombre real «Clínica Las Américas · Santa Cruz» va sobre todoterrenos de stock**. Así se ata un lugar real a una imagen que no es de allí. | El nombre va sobre el **mapa** (pin en Santa Cruz, fila 6) y no sobre el stock. Los todoterrenos se quedan sin rótulo de lugar y con «RECREACIÓN» |
| 3 | Fila 0 | El primer fotograma es una «fachada de clínica de noche» de stock. La miniatura A3 es un **operador táctico con «7 CONTRA 30»** y la B2 es un monitor con «¿RESCATE?». Si se elige la A3, la regla 1 de D-078 obliga a abrir con ese operador. | Decidir la miniatura antes de montar y abrir con su misma escena. Recomiendo la **B2** (monitor y «¿RESCATE?»): es ambigua sin engañar y su escena ya está en el gancho (fila 3) |
| 4 | Miniatura A3 | El operador con equipo táctico **no se sabe si es policía (uno de los 7) o atacante (uno de los 30)**. Además, es stock presentado en el contexto de un suceso real: un riesgo de veracidad en la portada. | Si se usa la A3, el sujeto debe ser una silueta sin rasgos o claramente «ilustrativo». Mejor el gráfico propio «7 escudos azules contra 30 siluetas rojas», que es el motivo del vídeo y se lee a 246 px |
| 5 | Plan, filas 15-16, 21-26, 47-53, 63-70 | **El sistema de tablero, fichas y sellos se parece al de HP** (fichas sin foto con sello «ACUSADO») y al de Archivos (expediente). El tono de noticiario impactante pide pantallas, no papel. | Ver el aviso 1: ficha policial digital, rótulo inferior de informativo con fuente («Fiscalía, según la prensa») y texto monoespaciado. El corcho se queda solo como mapa de relaciones, sin sellos de tinta |

### Veracidad
- **Atribución:** bien resuelta en el plan («según la Fiscalía», «HIPÓTESIS DEL GOBIERNO», «APODO DE PRENSA», «ACUSACIÓN»). Hay que mantener esa atribución en el render, a un tamaño legible.
- **Lugares reales sobre imagen genérica:** «muro de prisión genérico (no es Carandiru)» necesita ese rótulo **en pantalla**, igual que «FACHADA GENÉRICA» en HP.

**Veredicto: una pasada más al guion visual** (problemas 1, 2, 3 y 5) antes de renderizar. Después, la hoja de 0-36 s a 1 fps para revisarla.

---

## Orden de trabajo recomendado (todo gratis)
1. **Explica, problema 1:** reproyectar a EPSG:3857 (veracidad, 1-2 h de código).
2. **HP, problemas 1 y 2:** árbol Y y custodia (veracidad).
3. **Aviación 0:00-0:36:** abrir con el esquema de la miniatura B y partir los bloques de 4 s.
4. **Archivos 0:00-0:46:** grabar la frase (a), quitar las marcas de trabajo y los fotogramas vacíos.
5. **Separación visual (aviso 1):** Archivos pasa a museo y CM a noticiario, antes de renderizar CM.
6. **Mascota (aviso 2) y comprobación del hash de la ventanilla (aviso 3).**

Cada montaje corregido necesita una hoja nueva de 0-36 s a 1 fps con el segundo de cada posible caída anotado (D-076, regla 6).
