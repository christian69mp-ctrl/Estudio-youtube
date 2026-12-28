"""Guion v-final (28/12): segunda pasada sobre la salida de tono_alegre.py.
  1. Correcciones de veracidad (OK de Operaciones, comprobadas por las dos partes; Snyder p. 39: el rumbo fijo solo
     coincide con el círculo máximo «if it follows the Equator or a meridian»):
     - frases del hilo: solo por un meridiano (Madrid → justo al sur) o sobre el propio ecuador;
     - Buenos Aires: no va «de norte a sur» (rumbo 222°); se desvía poco porque nunca sube hacia el polo y cruza el ecuador.
  2. Revisión independiente de Operaciones (editor veterano, 7/10): menos listas y muletillas, bucle de Mercator hacia el 2:40.
Uso: python3 revision_final.py entrada.json salida.json"""
import json, sys
R = [
 # --- veracidad ---
 (1, 'Prueba ahora otra cosa: pon el hilo de Madrid a cualquier punto del ecuador. O de Madrid al Polo Norte, siguiendo un meridiano.',
     'Prueba ahora otra cosa: pon el hilo desde Madrid justo hacia el sur, siguiendo un meridiano, hasta el ecuador. O ponlo sobre el propio ecuador, de un punto a otro.'),
 (5, 'Por eso el viaje a Buenos Aires casi no se desviaba: va casi de norte a sur.',
     'Por eso el viaje a Buenos Aires casi no se desviaba: nunca sube hacia el polo y cruza el ecuador, donde el mapa casi no estira.'),
 # --- gancho ---
 (0, 'Al final sabrás cuánto te engaña desde España… y por qué.',
     '¿El culpable? Un mapa de 1569, dibujado así a propósito. Al final sabrás por qué, y cuántos kilómetros te esconde.'),   # panel de espectadores 28/12: bucle de Mercator antes del 0:30
 (0, '[happy] Vamos a seguir esa línea. Sale hacia el noreste', '[happy] Sale hacia el noreste'),
 (0, 'A unos 4.000 kilómetros de Madrid, sobre el mar Blanco, cruza el círculo polar ártico. Y sigue subiendo, hasta los 68,6 grados norte, a unos 5.100 kilómetros de Madrid.',
     'Cruza el círculo polar ártico y sube hasta los 68,6 grados norte.'),
 # --- retención ---
 (1, 'Pasa por Italia, Grecia, Turquía, Irán, Asia central, China y Corea, y llega a Japón. ', ''),
 (1, 'Guárdate ese detalle.', 'Guárdate ese detalle. Y el mapa de 1569, ¿recuerdas? Ahí llegaremos.'),
 (3, 'Barcelona-Los Ángeles: 931 kilómetros más. Madrid-Sídney, uno de los viajes más largos que puedes hacer: 17.676 kilómetros por la línea más corta. Y la recta del mapa, 262 kilómetros más. ', ''),
 (3, 'Y puedes comprobarlo tú. Coge un globo terráqueo y un hilo. Pon un extremo en tu ciudad y el otro en el sitio al que siempre has querido ir. Tensa el hilo y mira por dónde pasa. Luego, busca esa misma línea en un mapa plano. ', ''),
 (4, 'No fue el primero en usar ese truco: un alemán, Erhard Etzlaub, ya lo había hecho en pequeño en 1511. Y las matemáticas exactas llegaron después, en 1599, con el inglés Edward Wright. Pero el mapa funcionó tan bien que hoy las cartas náuticas de Estados Unidos lo usan desde 1910. ', ''),
 (5, 'El manual del Servicio Geológico lo advierte: esta distorsión lleva a ideas equivocadas. Sobre todo cuando es el mapa del mundo que se ve en el colegio. ', ''),
 (6, 'Pero, como recuerda el manual del Servicio Geológico, era casi igual', 'Pero era casi igual'),
 # --- plantilla y muletillas ---
 (2, 'Y ahora mira África.', 'Mira África.'),
 (2, ' Esa es la clave de todo.', ''),
 (3, 'Ahora, la parte que de verdad te afecta:', 'La parte que de verdad te afecta:'),
 (3, '[excited] Y ahora, la sorpresa:', '[excited] La sorpresa:'),
 (5, 'Ojo: no es una simple sombra del globo.', 'Y no es una simple sombra del globo.'),
 (5, '[warmly] Hay una forma muy bonita de verlo. La inventó un francés, Nicolas Auguste Tissot, en el siglo XIX.',
     '[warmly] Un francés, Nicolas Auguste Tissot, encontró en el siglo XIX una forma de verlo de un vistazo.'),
 (5, 'Y ahora, el detalle que te pedí que guardaras.', '¿Te acuerdas del detalle que te pedí que guardaras?'),
 (6, 'Es muy antiguo: Tales de Mileto ya lo usaba para dibujar estrellas, hace más de 2.500 años.',
     'Es muy antiguo: se atribuye a Tales de Mileto, que lo habría usado para dibujar estrellas hace más de 2.500 años.'),
 (7, '[excited] Y ahora, tú:', '[excited] Te pregunto:'),
 # --- veracidad: que nada dé a entender que el VUELO real Madrid-Tokio sube al norte (desde 2022 los vuelos Europa-Japón evitan el espacio aéreo ruso);
 #     lo que sube a 68,6° N es la LÍNEA más corta (informe de empaquetado de Operaciones, 28/12)
 (0, '[chuckles] No se ha perdido. [mischievously] El que se equivoca es tu mapa.', '[chuckles] No es un error. [mischievously] El que se equivoca es tu mapa.'),
 (0, 'a solo cinco kilómetros. Si vives allí, saluda. ', 'a solo cinco kilómetros. '),
 (0, '[laughs] Y sí: vas camino de Japón.', '[laughs] Y sí: va camino de Japón.'),
 (0, 'Y ese mapa, el de tu móvil, te engaña con algo más. ', ''),   # el bucle de 1569 lo sustituye; logo antes del ~0:33
]
# --- verificación de hechos (Operaciones, 28/12): TODO sobre WGS 84 (antes: círculo máximo en WGS 84 y rumbo fijo en esfera, mezclados).
#     calculos.py ahora mide el rumbo fijo sobre el elipsoide; cifras nuevas: Tokio +1.831 (12.625), NY +170 (3,0 %), LA +801, Buenos Aires +13, Tenerife +1.
#     Además: «21 hojas» fuera (fuentes discrepantes), Peters «propuso» (Snyder p. 76: «offered … in 1967»), sin «Google Maps» (el escritorio enseña un globo desde 2018),
#     sin «la misma que usan los mapas web» (Web Mercator proyecta sobre esfera) y sin «calculó» (las cuentas exactas son de Wright, 1599).
GLOBAL = [
 ('Su «recta» sería 1.801 kilómetros más larga.', 'Su «recta» sería 1.831 kilómetros más larga.'),
 ('Pero mide 12.595 kilómetros. Son 1.801 kilómetros de más. Casi un 17 %.', 'Pero mide 12.625 kilómetros. Son 1.831 kilómetros de más. Un 17 %.'),
 ('Madrid-Nueva York: la recta del mapa mide 155 kilómetros más. Un 2,7 %.', 'Madrid-Nueva York: la recta del mapa mide 170 kilómetros más. Un 3 %.'),
 ('Madrid-Los Ángeles: 777 kilómetros más.', 'Madrid-Los Ángeles: 801 kilómetros más.'),
 ('Madrid-Tokio, ya lo sabes: 1.801 kilómetros más.', 'Madrid-Tokio, ya lo sabes: 1.831 kilómetros más.'),
 ('Solo 38 kilómetros de diferencia.', 'Solo 13 kilómetros de diferencia.'),
 ('Y Madrid-Tenerife: dos kilómetros.', 'Y Madrid-Tenerife: un kilómetro.'),
 ('Por eso nuestros cálculos usan la forma real de la Tierra: la misma que usan los mapas web.', 'Por eso nuestros cálculos usan la forma real de la Tierra.'),
 ('Google Maps y OpenStreetMap usan una versión de este mismo mapa.', 'Los mapas del móvil usan una versión de este mismo mapa.'),
 ('Ese año presentó un mapa del mundo enorme: 21 hojas, de unos 1,3 por 2 metros.', 'Ese año presentó un mapa del mundo enorme: de unos 1,3 por 2 metros.'),
 ('El más famoso lo presentó en 1967 un alemán, Arno Peters,', 'El más famoso lo propuso en 1967 un alemán, Arno Peters,'),
 ('Mercator calculó cuánto estirar en cada latitud, para que los ángulos no cambien.', 'Mercator estiró cada latitud lo justo para que los ángulos no cambien.'),
]
b = json.load(open(sys.argv[1])); antes = sum(len(x['texto']) for x in b)
for i, o, n in R:
    assert b[i]['texto'].count(o) == 1, (i, o[:60])
    b[i]['texto'] = b[i]['texto'].replace(o, n)
for o, n in GLOBAL:
    hits = [x for x in b if o in x['texto']]; assert len(hits) == 1, o[:60]
    hits[0]['texto'] = hits[0]['texto'].replace(o, n)
json.dump(b, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print('caracteres', antes, '→', sum(len(x['texto']) for x in b))
