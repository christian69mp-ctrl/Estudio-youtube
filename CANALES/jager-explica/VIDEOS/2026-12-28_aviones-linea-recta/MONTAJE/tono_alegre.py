"""D-ESTUDIO-074 · pasada de «tono alegre» sobre AUDIO/bloques.json → AUDIO/bloques_alegre.json.
Aprobado por Operaciones el 28/12: sustituye al guion aprobado (copia previa en AUDIO/bloques_v1_aprobado.json). Misma voz y modelo (D-071): la energía va con
etiquetas de eleven_v4 (no se leen en voz alta) y unas pocas frases de humor ligero, sin datos nuevos."""
import json, sys
R = [  # (bloque, texto original, texto nuevo)
 (2, 'En este mapa, Groenlandia ocupa incluso más que toda África.', '[surprised] En este mapa, Groenlandia ocupa incluso más que toda África.'),
 (2, 'Unas 14 veces más.', 'Unas 14 veces más. [chuckles] Ni parecido.'),   # humor después del dato, nunca en medio (condición de Operaciones)
 (2, 'España tampoco se libra.', '[mischievously] España tampoco se libra.'),
 (3, 'Para ir de tu casa a la panadería, es perfecta.', '[warmly] Para ir de tu casa a la panadería, es perfecta.'),
 (3, 'Y ahora, la sorpresa:', '[excited] Y ahora, la sorpresa:'),
 (3, 'Prácticamente nada.', 'Prácticamente nada. Ahí sí puedes usar la regla.'),
 (4, 'El culpable tiene nombre y fecha:', '[dramatically] El culpable tiene nombre y fecha:'),
 (4, 'Mercator nació en Rupelmonde, en Flandes, en 1512. Fue el primero en llamar «atlas» a un libro de mapas. Y fue el primero en escribir «América del Norte» en un mapa, en 1538. ', ''),   # D-075: datos sueltos tras el re-gancho de la mitad; OK de Operaciones 28/12
 (4, 'Genial para no perderse.', '[happy] Genial para no perderse.'),
 (5, 'Hay una forma muy bonita de verlo.', '[warmly] Hay una forma muy bonita de verlo.'),
 (5, 'en este mapa están en el infinito.', 'en este mapa están en el infinito. [chuckles] Literalmente.'),
 (6, 'Se rompe o se estira. Siempre.', 'Se rompe o se estira. Siempre. [laughs] Y encima te pringas los dedos.'),
 (6, 'Bueno, casi.', '[chuckles] Bueno, casi.'),
 (7, 'Así que la próxima vez', '[happy] Así que la próxima vez'),
 # --- Revisión de Operaciones «¿lo escucharía entero?» y D-ESTUDIO-076 (28/12) ---
 (0, 'Vamos a seguir esa línea curva, paso a paso. Sale de Madrid hacia el noreste. No hacia el este: hacia el noreste. Cruza Francia, a unos 70 kilómetros de París. Luego Bélgica, los Países Bajos y Alemania. Pasa junto a Copenhague y casi por encima de Estocolmo: a solo cinco kilómetros. Cruza Finlandia y entra en Rusia. A unos 4.000 kilómetros de Madrid, sobre el mar Blanco, cruza el círculo polar ártico. Y sigue subiendo hasta los 68,6 grados de latitud norte, en pleno norte de Rusia. Es el punto más al norte del viaje. Estás a unos 5.100 kilómetros de Madrid y, aun así, vas camino de Japón. Mil kilómetros después, la línea sale del círculo polar, ya en Siberia.',
     '[happy] Vamos a seguir esa línea. Sale hacia el noreste y pasa casi por encima de Estocolmo: a solo cinco kilómetros. Si vives allí, saluda. A unos 4.000 kilómetros de Madrid, sobre el mar Blanco, cruza el círculo polar ártico. Y sigue subiendo, hasta los 68,6 grados norte, a unos 5.100 kilómetros de Madrid. [laughs] Y sí: vas camino de Japón.'),
 (1, 'Empecemos por algo que parece obvio: ¿qué es una línea recta? En una hoja de papel, es el camino más corto entre dos puntos. Pero la Tierra no es una hoja. Es una bola. Y en una bola, el camino más corto entre dos puntos es un trozo de un círculo máximo. Un círculo máximo es el círculo más grande que puedes dibujar en una esfera, como el ecuador. Hay un truco para verlo en casa. Coge un globo terráqueo y un hilo. Pon un extremo en Madrid, el otro en Tokio, y tensa el hilo. El hilo tenso siempre busca el camino más corto. Y fíjate por dónde pasa. No va hacia el este. Sube hacia el norte, cruza Europa y baja por Asia.',
     '[excited] Coge un globo terráqueo y un hilo. Pon un extremo en Madrid, el otro en Tokio, y tensa el hilo. [curious] Mira por dónde pasa. No va hacia el este. Sube hacia el norte, cruza Europa y baja por Asia. El hilo tenso siempre busca el camino más corto: en una bola, ese camino es un trozo de círculo máximo, el más grande que cabe en la esfera, como el ecuador.'),
 (3, 'Luego, busca esa misma línea en un mapa plano. ',
     'Luego, busca esa misma línea en un mapa plano. [happy] Y si te está gustando descubrir cuánto te engaña el mapa, suscríbete. Es gratis y, a diferencia de Groenlandia, no ocupa más de lo que parece. '),
 (7, 'Y ahora, tú: ¿cuál es el viaje más largo que has hecho? ¿Por dónde crees que pasaba la línea más corta? Cuéntamelo en los comentarios.',
     '[excited] Y ahora, tú: ¿qué país te ha sorprendido más de su tamaño real? Te leo en los comentarios.'),
 # D-ESTUDIO-078: prohibido «Hoy vamos a ver»; antes del 0:30 se dice qué gana el espectador al quedarse, sin destripar
 # D-ESTUDIO-078 · reglas del primer segundo: promesa del título en 0-3 s, dato que asombra y pregunta antes del 0:30, «al final sabrás…», sin «Hoy vamos a ver»
 (0, 'Este avión sale de Madrid hacia Tokio. Y en vez de ir hacia el este, se va hacia el norte. Hasta el círculo polar. No se ha perdido. El que se equivoca es tu mapa. Y esa curva, aunque no lo parezca, es el camino más corto. La «recta» que dibujarías sobre el mapa sería 1.801 kilómetros más larga. Y ese mismo mapa, el que ves cada día en el móvil, te está engañando con algo más. Hoy vamos a ver cuánto te engaña desde España. Y, más adelante, por qué.',
     '[excited] Este avión no vuela en línea recta. Y aun así, va por el camino más corto. [curious] Si alguna vez has mirado la pantallita en un vuelo largo, quizá hayas pensado: ¿por qué vamos tan al norte? [excited] Mira: de Madrid a Tokio, la línea sube hasta el círculo polar. [chuckles] No se ha perdido. [mischievously] El que se equivoca es tu mapa. Su «recta» sería 1.801 kilómetros más larga. Y ese mapa, el de tu móvil, te engaña con algo más. [happy] Al final sabrás cuánto te engaña desde España… y por qué.'),
]
src, dst = sys.argv[1], sys.argv[2]
b = json.load(open(src)); antes = sum(len(x['texto']) for x in b)
for i, o, n in R:
    assert b[i]['texto'].count(o) == 1, (i, o)
    b[i]['texto'] = b[i]['texto'].replace(o, n)
json.dump(b, open(dst, 'w'), ensure_ascii=False, indent=1)
despues = sum(len(x['texto']) for x in b)
print('caracteres', antes, '→', despues, f'(+{despues - antes})', '· máx. bloque', max(len(x['texto']) for x in b))
