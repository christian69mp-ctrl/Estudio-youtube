"""D-ESTUDIO-074 · pasada de «tono alegre» sobre AUDIO/bloques.json → AUDIO/bloques_alegre.json.
Aprobado por Operaciones el 28/12: sustituye al guion aprobado (copia previa en AUDIO/bloques_v1_aprobado.json). Misma voz y modelo (D-071): la energía va con
etiquetas de eleven_v4 (no se leen en voz alta) y unas pocas frases de humor ligero, sin datos nuevos."""
import json, sys
R = [  # (bloque, texto original, texto nuevo)
 (0, 'Este avión sale de Madrid', '[excited] Este avión sale de Madrid'),
 (0, 'No se ha perdido. El que se equivoca es tu mapa.', '[chuckles] No se ha perdido. [mischievously] El que se equivoca es tu mapa.'),
 (0, 'Vamos a seguir esa línea curva, paso a paso.', '[happy] Vamos a seguir esa línea curva, paso a paso.'),
 (0, 'a solo cinco kilómetros.', 'a solo cinco kilómetros. Si vives allí, saluda.'),
 (0, 'vas camino de Japón.', 'vas camino de Japón. [laughs] Sí, de Japón.'),
 (1, 'Hay un truco para verlo en casa.', '[excited] Hay un truco para verlo en casa.'),
 (1, 'Y fíjate por dónde pasa.', '[curious] Y fíjate por dónde pasa.'),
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
 (7, 'Y ahora, tú:', '[excited] Y ahora, tú:'),
]
src, dst = sys.argv[1], sys.argv[2]
b = json.load(open(src)); antes = sum(len(x['texto']) for x in b)
for i, o, n in R:
    assert b[i]['texto'].count(o) == 1, (i, o)
    b[i]['texto'] = b[i]['texto'].replace(o, n)
json.dump(b, open(dst, 'w'), ensure_ascii=False, indent=1)
despues = sum(len(x['texto']) for x in b)
print('caracteres', antes, '→', despues, f'(+{despues - antes})', '· máx. bloque', max(len(x['texto']) for x in b))
