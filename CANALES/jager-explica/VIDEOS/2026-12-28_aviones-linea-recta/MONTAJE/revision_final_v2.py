"""Guion v-final 2 (28/12): las 10 mejoras del «script doctor» (ESTUDIO/REVISIONES/2026-12-28_script_doctor_HP_EX.md, §2C, E1-E10).
Se aplica sobre la salida de revision_final.py (pipeline: bloques_v1_aprobado → tono_alegre → revision_final → revision_final_v2).
Datos nuevos: C18 en calculos.py (paralelo de Helsinki 19.985 km; ecuador 40.075 km; WGS 84).
Uso: python3 revision_final_v2.py entrada.json salida.json"""
import json, sys
G = [
 # 01/01/2027 (Operaciones, por AP-004): la «consecuencia para ti en España» también en los primeros 30 s
 ('Si alguna vez has mirado la pantallita en un vuelo largo,', 'Si alguna vez has volado lejos desde España y has mirado la pantallita,'),
 # E3 · gancho más directo, sin risa antes del 0:30
 ('quizá hayas pensado: ¿por qué vamos tan al norte?', 'te lo habrás preguntado: ¿por qué vamos tan al norte?'),
 ('[chuckles] No es un error.', 'No es un error.'),
 ('Al final sabrás por qué, y cuántos kilómetros te esconde.', 'Al final sabrás por qué. Y cuántos kilómetros te esconde en tus propios viajes.'),
 # E4 · sin repetir el círculo polar ni el 68,6°, con la sorpresa
 ('[happy] Sale hacia el noreste y pasa casi por encima de Estocolmo: a solo cinco kilómetros. Cruza el círculo polar ártico y sube hasta los 68,6 grados norte. [laughs] Y sí: va camino de Japón.',
  '[happy] Sale hacia el noreste y pasa rozando Estocolmo. Sí: para ir a Japón, el camino más corto pasa por Suecia. [chuckles]'),
 # E2 · «tampoco» decía lo contrario; el bucle pasa a ser una pista
 ('En esos dos casos, la línea más corta tampoco se curva en el mapa. Guárdate ese detalle. Y el mapa de 1569, ¿recuerdas? Ahí llegaremos.',
  'Y en esos dos casos pasa algo raro: el hilo y la regla coinciden. Guárdate ese detalle. Es la pista que delata al mapa de 1569.'),
 # E8 · antípoda bien dicha
 ('Y hay un sitio al que todas las direcciones son la más corta: tu antípoda. El punto justo al otro lado del planeta. El de Madrid está en Nueva Zelanda.',
  'Y hay un sitio desde el que cualquier dirección es el camino más corto a Madrid: su antípoda, justo al otro lado del planeta, en Nueva Zelanda.'),
 ('Desde ahí, salgas hacia donde salgas, si vas siempre recto llegas a Madrid por el camino más corto.',
  'Salgas hacia donde salgas, si vas siempre recto, llegas a Madrid. [chuckles] Eso sí: pilla lejos.'),
 # E7 · fuera el aplazamiento explícito
 ('Antes de responder, mira lo que ese mismo mapa te esconde. Mira Groenlandia en este mapa. Mira África.',
  'Porque ese mapa no solo te tuerce las rutas. Mira Groenlandia. Mira África.'),
 # E10a · los polos con consecuencia
 ('Tan estirada que corta el mundo a los 85 grados de latitud, norte y sur.', 'Tan estirada que no le caben los polos: corta el mundo a los 85 grados.'),
 # E6 · apuesta en las rutas
 ('Hemos calculado la línea más corta y la «recta» del mapa para varios destinos.',
  'Hemos calculado la línea más corta y la «recta» del mapa para varios destinos. Apuesta antes de verlo: de los viajes largos, ¿cuál engaña menos?'),
 # E9 · la cifra, en algo de casa
 ('Ese año presentó un mapa del mundo enorme: de unos 1,3 por 2 metros.', 'Ese año presentó un mapa del mundo enorme: de unos 1,3 por 2 metros. Más largo de lo que mides tú.'),
 # E5 · pagar el reto de la regla + recortes después de la mitad (D-073)
 ('Así que el marino trazaba una línea con la regla, medía el ángulo y lo seguía.',
  'Así que el marino trazaba una línea con la regla, medía el ángulo y lo seguía. Lo mismo que hiciste tú al principio con Madrid y Tokio.'),
 ('El manual de proyecciones del Servicio Geológico de Estados Unidos lo dice así: suele ser más larga que el camino por el círculo máximo, la ruta más corta posible.',
  'Lo dice el manual de proyecciones del Servicio Geológico de Estados Unidos: suele ser más larga que la del círculo máximo.'),
 ('Mismos círculos. Tamaños muy distintos en el papel. ', ''),
 ('Es muy antiguo: se atribuye a Tales de Mileto, que lo habría usado para dibujar estrellas hace más de 2.500 años. ', ''),
 ('Pero tiene un problema: no puede enseñar ni medio mundo de una vez. Y deforma tanto lo demás que casi nunca se ha usado para los atlas.', 'Pero no puede enseñar ni medio mundo de una vez.'),
 # E1 · el «ajá» que faltaba: por qué la línea más corta sube al norte (C18)
 ('Y no es una simple sombra del globo. Mercator estiró cada latitud lo justo para que los ángulos no cambien. Y ese estiramiento es el que infla Groenlandia. La razón es el estiramiento de Mercator. A la latitud de Madrid, las superficies salen unas 1,7 veces más grandes. A la de Groenlandia, más de 10 veces.',
  'Mercator estiró cada latitud lo justo para que los ángulos no cambien. A la altura de Helsinki, una vuelta al mundo mide unos 20.000 kilómetros: la mitad que en el ecuador. En el mapa, las dos rayas miden lo mismo. [surprised] Por eso la línea más corta sube tanto al norte: arriba, el mundo es más estrecho, y cruzarlo por ahí es un atajo. El mapa lo dibuja igual de ancho, y el atajo parece un rodeo. Y por eso Groenlandia se infla: a su latitud, el mapa multiplica la superficie por más de 10. ¿Y el 1,72 de España? Sale de aquí.'),
 # E10b · pregunta final de dos opciones, atada a la promesa
 ('Te pregunto: ¿qué país te ha sorprendido más de su tamaño real?', 'Te pregunto: ¿qué te ha sorprendido más, Groenlandia o que el camino a Japón pase por Suecia?'),
]
b = json.load(open(sys.argv[1])); antes = sum(len(x['texto']) for x in b)
for o, n in G:
    hits = [x for x in b if o in x['texto']]; assert len(hits) == 1, o[:70]
    hits[0]['texto'] = hits[0]['texto'].replace(o, n)
json.dump(b, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print('caracteres', antes, '→', sum(len(x['texto']) for x in b))
