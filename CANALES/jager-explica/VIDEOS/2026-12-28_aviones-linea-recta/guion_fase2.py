"""Guion de la fase 2 («Por qué los aviones no vuelan en línea recta»). Cada frase lleva su fuente (H# de FASE1_INVESTIGACION.md).
Cronómetro: 160 palabras/min (ritmo medido de la voz del piloto) + 0,25 s entre frases + pausa de bloque.
Uso: python3 guion_fase2.py → escribe FASE2_GUION_CRONOMETRADO.md"""
import os, re

WPM = 160   # ritmo real medido en la voz del piloto: 1.848 palabras en unos 687 s ≈ 161 ppm
B = [
 ('Gancho', 0.0, [
  ('Este avión sale de Madrid hacia Tokio.', 'C1'),
  ('Y en vez de ir hacia el este, se va hacia el norte. Hasta el círculo polar.', 'C1'),
  ('No se ha perdido. El que se equivoca es tu mapa.', 'C1, S3'),
  ('Y esa curva, aunque no lo parezca, es el camino más corto.', 'C1'),
  ('La «recta» que dibujarías sobre el mapa sería 1.801 kilómetros más larga.', 'C1'),
  ('Y ese mismo mapa, el que ves cada día en el móvil, te está engañando con algo más.', 'E1, C8'),
  ('Hoy vamos a ver cuánto te engaña desde España. Y, más adelante, por qué.', '—'),
 ]),
 ('1 · De Madrid a Tokio, paso a paso', 0.6, [
  ('Vamos a seguir esa línea curva, paso a paso.', '—'),
  ('Sale de Madrid hacia el noreste. No hacia el este: hacia el noreste.', 'C1'),
  ('Cruza Francia, a unos 70 kilómetros de París. Luego Bélgica, los Países Bajos y Alemania.', 'C2, C16'),
  ('Pasa junto a Copenhague y casi por encima de Estocolmo: a solo cinco kilómetros.', 'C16'),
  ('Cruza Finlandia y entra en Rusia.', 'C2'),
  ('A unos 4.000 kilómetros de Madrid, sobre el mar Blanco, cruza el círculo polar ártico.', 'C16'),
  ('Y sigue subiendo hasta los 68,6 grados de latitud norte, en pleno norte de Rusia.', 'C1, C16'),
  ('Es el punto más al norte del viaje. Estás a unos 5.100 kilómetros de Madrid y, aun así, vas camino de Japón.', 'C16'),
  ('Mil kilómetros después, la línea sale del círculo polar, ya en Siberia.', 'C16'),
  ('Desde ahí, la línea empieza a bajar: atraviesa Rusia, roza China y llega a Japón.', 'C2'),
  ('En total, 10.794 kilómetros.', 'C1'),
  ('Ahora haz lo que haría cualquiera con un mapa: une Madrid y Tokio con una regla.', 'C1'),
  ('Esa línea recta del mapa es la del rumbo fijo: sales mirando casi exactamente al este y no giras nunca.', 'S3, C17'),
  ('Pasa por Italia, Grecia, Turquía, Irán, Asia central, China y Corea, y llega a Japón.', 'C17'),
  ('Esa línea se queda mucho más al sur. Parece más corta. Pero mide 12.595 kilómetros.', 'C1'),
  ('Son 1.801 kilómetros de más. Casi un 17 %.', 'C1'),
  ('Ojo: esto es geometría. La línea más corta posible.', 'C2'),
  ('Los vuelos reales se desvían de ella por otros motivos. Eso es otra historia.', 'nota 3 de Operaciones'),
  ('¿Cómo puede ser más corta una línea que da semejante rodeo? Puedes comprobarlo en casa.', 'RE-GANCHO'),
 ]),
 ('2 · El truco del hilo', 0.6, [
  ('Empecemos por algo que parece obvio: ¿qué es una línea recta?', '—'),
  ('En una hoja de papel, es el camino más corto entre dos puntos.', 'S3'),
  ('Pero la Tierra no es una hoja. Es una bola.', '—'),
  ('Y en una bola, el camino más corto entre dos puntos es un trozo de un círculo máximo.', 'S3'),
  ('Un círculo máximo es el círculo más grande que puedes dibujar en una esfera, como el ecuador.', 'S3'),
  ('Hay un truco para verlo en casa. Coge un globo terráqueo y un hilo.', 'experimento'),
  ('Pon un extremo en Madrid, el otro en Tokio, y tensa el hilo.', 'experimento'),
  ('El hilo tenso siempre busca el camino más corto. Y fíjate por dónde pasa.', 'experimento, C1'),
  ('No va hacia el este. Sube hacia el norte, cruza Europa y baja por Asia.', 'C1, C2'),
  ('Ese hilo es la línea recta de verdad. Y en un mapa plano sale curvado.', 'C1, S3'),
  ('Prueba ahora otra cosa: pon el hilo de Madrid a cualquier punto del ecuador.', 'experimento'),
  ('O de Madrid al Polo Norte, siguiendo un meridiano.', 'experimento, S3'),
  ('En esos dos casos, la línea más corta tampoco se curva en el mapa. Guárdate ese detalle.', 'S3'),
  ('Y hay un sitio al que todas las direcciones son la más corta: tu antípoda.', 'GEOMETRÍA'),
  ('El punto justo al otro lado del planeta. El de Madrid está en Nueva Zelanda.', 'C11'),
  ('Desde ahí, salgas hacia donde salgas, si vas siempre recto llegas a Madrid por el camino más corto.', 'GEOMETRÍA'),
  ('Vale. Pero si el hilo es tan claro, ¿por qué el mapa dibuja otra cosa?', 'RE-GANCHO'),
  ('Antes de responder, mira lo que ese mismo mapa te esconde.', 'RE-GANCHO'),
 ]),
 ('3 · Lo que tu mapa esconde', 0.6, [
  ('Mira Groenlandia en este mapa. Y ahora mira África.', 'C8'),
  ('En este mapa, Groenlandia ocupa incluso más que toda África.', 'C8'),
  ('En la realidad, Groenlandia tiene unos 2,2 millones de kilómetros cuadrados.', 'C7'),
  ('África, unos 30 millones. Unas 14 veces más.', 'C7'),
  ('Para que te hagas una idea: en África caben Estados Unidos, China y la India juntos.', 'C13'),
  ('Y aún sobra sitio para unas 15 Españas.', 'C13'),
  ('Con Rusia pasa lo mismo. En este mapa parece dos veces y media más grande que África.', 'C15'),
  ('En la realidad, Rusia es algo más de la mitad de África.', 'C15'),
  ('Si coges Groenlandia y la bajas hasta el ecuador, encoge delante de tus ojos.', 'C7, C10'),
  ('España tampoco se libra. En el mapa ocupa 1,72 veces su superficie real.', 'C9'),
  ('¿Por qué el mapa infla así todo lo que está al norte? Esa es la clave de todo.', 'RE-GANCHO'),
 ]),
 ('4 · Lo llevas en el bolsillo', 0.6, [
  ('Y este mapa no es solo el del colegio: lo llevas en el móvil.', 'E1'),
  ('Google Maps y OpenStreetMap usan una versión de este mismo mapa.', 'E1'),
  ('Tan estirada que corta el mundo a los 85 grados de latitud, norte y sur.', 'E1'),
  ('Para ir de tu casa a la panadería, es perfecta. Las calles salen con su forma.', 'S4'),
  ('Para mirar el mundo entero, engaña.', 'S4, C8'),
  ('Por eso, cuando ves una ruta curva en una pantalla, tu cerebro piensa que es un rodeo.', 'INTERPRETACIÓN'),
  ('Y es justo al revés.', 'C1, S3'),
 ]),
 ('5 · Depende de adónde vayas', 0.6, [
  ('Ahora, la parte que de verdad te afecta: ¿cuánto engaña el mapa desde España?', '—'),
  ('Hemos calculado la línea más corta y la «recta» del mapa para varios destinos.', 'C1-C6'),
  ('Madrid-Nueva York: la recta del mapa mide 155 kilómetros más. Un 2,7 %.', 'C4'),
  ('Madrid-Los Ángeles: 777 kilómetros más. Y la línea más corta sube hasta Canadá.', 'C3'),
  ('Barcelona-Los Ángeles: 931 kilómetros más.', 'C6'),
  ('Madrid-Sídney, uno de los viajes más largos que puedes hacer: 17.676 kilómetros por la línea más corta.', 'C14'),
  ('Y la recta del mapa, 262 kilómetros más.', 'C14'),
  ('Madrid-Tokio, ya lo sabes: 1.801 kilómetros más.', 'C1'),
  ('Y ahora, la sorpresa: Madrid-Buenos Aires. Solo 38 kilómetros de diferencia.', 'C5'),
  ('Y Madrid-Tenerife: dos kilómetros. Prácticamente nada.', 'C14'),
  ('Y puedes comprobarlo tú. Coge un globo terráqueo y un hilo.', 'experimento'),
  ('Pon un extremo en tu ciudad y el otro en el sitio al que siempre has querido ir.', 'experimento'),
  ('Tensa el hilo y mira por dónde pasa. Luego, busca esa misma línea en un mapa plano.', 'experimento'),
  ('Y ahora sí: ¿por qué pasa todo esto? Para entenderlo hay que viajar a 1569.', 'RE-GANCHO · mitad del vídeo (D-ESTUDIO-073)'),
 ]),
 ('6 · El culpable: un mapa de 1569', 0.6, [
  ('El culpable tiene nombre y fecha: Gerardus Mercator, 1569.', 'S1'),
  ('Ese año presentó un mapa del mundo enorme: 21 hojas, de unos 1,3 por 2 metros.', 'S1'),
  ('Mercator nació en Rupelmonde, en Flandes, en 1512.', 'S14'),
  ('Fue el primero en llamar «atlas» a un libro de mapas.', 'S14'),
  ('Y fue el primero en escribir «América del Norte» en un mapa, en 1538.', 'S14'),
  ('Su título dice para quién era: para uso de navegantes.', 'S1'),
  ('Porque en el siglo XVI, lo difícil no era ir por el camino más corto.', 'S1, S3'),
  ('Lo difícil era no perderse. Y la herramienta era la brújula.', 'S1, S3'),
  ('En el mapa de Mercator, si sigues siempre el mismo rumbo, tu ruta sale recta.', 'S3'),
  ('Así que el marino trazaba una línea con la regla, medía el ángulo y lo seguía.', 'S3'),
  ('Genial para no perderse. Pero esa línea de rumbo fijo no es la más corta.', 'S3'),
  ('El manual de proyecciones del Servicio Geológico de Estados Unidos lo dice así:', 'S3'),
  ('suele ser más larga que el camino por el círculo máximo, la ruta más corta posible.', 'S3'),
  ('¿Y cómo consiguió Mercator que los rumbos salieran rectos? Estirando el mapa.', 'S2'),
  ('Él mismo lo escribió en el mapa: aumentó los grados de latitud hacia cada polo.', 'S2'),
  ('No fue el primero en usar ese truco: un alemán, Erhard Etzlaub, ya lo había hecho en pequeño en 1511.', 'S8'),
  ('Y las matemáticas exactas llegaron después, en 1599, con el inglés Edward Wright.', 'S8'),
  ('Pero el mapa funcionó tan bien que hoy las cartas náuticas de Estados Unidos lo usan desde 1910.', 'S9'),
  ('Cuanto más al norte, más estira. Y eso tiene un precio.', 'S4'),
  ('Imagina el globo envuelto en un tubo de papel que lo toca por el ecuador.', 'S4'),
  ('Ahora desenrolla el papel. En el ecuador, todo encaja. Pero arriba y abajo hay que estirar para que nada se rompa.', 'S4'),
  ('Ojo: no es una simple sombra del globo. Mercator calculó cuánto estirar en cada latitud, para que los ángulos no cambien.', 'S4'),
  ('Y ese estiramiento es el que infla Groenlandia.', 'S4, C8'),
  ('La razón es el estiramiento de Mercator. A la latitud de Madrid, las superficies salen unas 1,7 veces más grandes.', 'C10'),
  ('A la de Groenlandia, más de 10 veces.', 'C10'),
  ('Hay una forma muy bonita de verlo. La inventó un francés, Nicolas Auguste Tissot, en el siglo XIX.', 'S10'),
  ('Dibuja círculos iguales sobre el globo, todos de 500 kilómetros. Y pásalos al mapa.', 'S10, C12'),
  ('En el ecuador, el círculo sale igual. En Madrid, 1,31 veces más ancho.', 'C12'),
  ('En Groenlandia, más de tres veces. Y cerca del polo, casi seis.', 'C12'),
  ('Mismos círculos. Tamaños muy distintos en el papel.', 'C12'),
  ('Y los polos ni siquiera caben: en este mapa están en el infinito.', 'S4'),
  ('El manual del Servicio Geológico lo advierte: esta distorsión lleva a ideas equivocadas.', 'S5'),
  ('Sobre todo cuando es el mapa del mundo que se ve en el colegio.', 'S5'),
  ('Y ahora, el detalle que te pedí que guardaras.', 'S3'),
  ('La línea de rumbo fijo y la más corta solo coinciden si vas por el ecuador o justo de norte a sur.', 'S3'),
  ('Por eso el viaje a Buenos Aires casi no se desviaba: va casi de norte a sur.', 'C5, S3'),
  ('Cuanto más te alejas de eso, y cuanto más al norte pasas, más te engaña el mapa.', 'S3, C10'),
 ]),
 ('7 · ¿Existe un mapa perfecto?', 0.6, [
  ('Entonces, ¿por qué no usamos un mapa que no engañe?', '—'),
  ('Porque no existe.', 'S6'),
  ('Intenta aplanar la piel de una naranja. Se rompe o se estira. Siempre.', 'S6'),
  ('Con la Tierra pasa lo mismo: no se puede pasar a un papel sin deformarla.', 'S6'),
  ('Cada mapa elige qué sacrificar.', 'S6'),
  ('Mercator conserva los ángulos y las formas pequeñas, y sacrifica los tamaños.', 'S4'),
  ('Hay mapas que conservan los tamaños, pero deforman las formas.', 'S6'),
  ('El más famoso lo presentó en 1967 un alemán, Arno Peters, como una revolución.', 'S12'),
  ('Pero, como recuerda el manual del Servicio Geológico, era casi igual que otros mapas de 1855 y de 1910.', 'S12'),
  ('En él, África y Groenlandia tienen su tamaño de verdad. Pero los continentes salen estirados, como chicle.', 'S12, INTERPRETACIÓN'),
  ('Y hay uno, el gnomónico, en el que todas las rutas más cortas salen rectas.', 'S7'),
  ('Es muy antiguo: Tales de Mileto ya lo usaba para dibujar estrellas, hace más de 2.500 años.', 'S11'),
  ('Pero tiene un problema: no puede enseñar ni medio mundo de una vez.', 'S11'),
  ('Y deforma tanto lo demás que casi nunca se ha usado para los atlas.', 'S11'),
  ('La única forma de ver la Tierra sin engaño es esta: una bola.', 'S6'),
  ('Bueno, casi. Porque la Tierra ni siquiera es una bola perfecta.', 'S13'),
  ('Está un poco achatada: del centro al ecuador hay unos 21 kilómetros más que del centro al polo.', 'S13'),
  ('Por eso nuestros cálculos usan la forma real de la Tierra: la misma que usan los mapas web.', 'S13, E1, método · en pantalla: «WGS 84»'),
  ('Pero para entender por qué los aviones no vuelan en línea recta, basta con la naranja.', '—'),
 ]),
 ('Cierre', 0.6, [
  ('Así que la próxima vez que veas una ruta curva en una pantalla, ya sabes lo que estás viendo.', '—'),
  ('No es un rodeo. Es la línea recta de una bola, dibujada en un papel plano.', 'C1, S3'),
  ('Y ahora, tú: ¿cuál es el viaje más largo que has hecho? ¿Por dónde crees que pasaba la línea más corta?', '—'),
  ('Cuéntamelo en los comentarios.', '—'),
  ('Nos vemos en el próximo vídeo de Jager Explica.', '—'),
 ]),
]


def pal(s): return len(re.findall(r"[\wáéíóúüñÁÉÍÓÚÑ0-9.,]+", s))


def main():
    t = 0.4; out = ['# «Por qué los aviones no vuelan en línea recta» · FASE 2: guion definitivo cronometrado', '',
                    '> Aplica las 4 notas del OK de la fase 1 (Operaciones, 28/12/2026):',
                    '> - **Groenlandia y África:** siempre «en este mapa», con el recorte de 85° de Mercator web (E1).',
                    '> - **Gancho:** Madrid-Tokio y el círculo polar en los primeros 10 s, con el globo 3D.',
                    '> - **Vuelos reales:** ni vientos ni espacios aéreos. Una sola frase honesta: «Los vuelos reales se desvían de ella por otros motivos. Eso es otra historia».',
                    '> - **Voz:** la misma del piloto (D-ESTUDIO-071).',
                    '>',
                    '> **D-ESTUDIO-073:** el porqué (Mercator y la esfera) empieza en el **6:52, el 54 %** del vídeo. Antes solo se enseña el efecto.',
                    '> **Voz:** la misma del piloto (D-ESTUDIO-071), pendiente del OK de Christian en el chat de Explica. El plazo del definitivo es el 31/12 a las 12:00.',
                    '> Cronómetro: 160 palabras/min, el ritmo real de la voz del piloto, más pausas. Ninguna frase pasa de 21 palabras.', '']
    tabla = []
    for nombre, pausa, frases in B:
        t += pausa; t0 = t; out += [f'## {nombre}', '', '| t | Frase | Fuente |', '|---|---|---|']
        for f, src in frases:
            n = pal(f); d = max(1.2, n * 60 / WPM)
            out.append(f'| {int(t) // 60}:{int(t) % 60:02d} | {f} | {src} |'); t += d + 0.25
        tabla.append((nombre, t0, t)); out.append('')
    total = t + 18
    out += ['## Resumen de tiempos', '', '| Bloque | Empieza | Dura |', '|---|---|---|']
    out += [f'| {n} | {int(a) // 60}:{int(a) % 60:02d} | {b - a:.0f} s |' for n, a, b in tabla]
    npal = sum(pal(f) for _, _, fr in B for f, _ in fr); nfr = sum(len(fr) for _, _, fr in B)
    mx = max(pal(f) for _, _, fr in B for f, _ in fr)
    out += ['', f'**Total con voz: {int(t) // 60}:{int(t) % 60:02d}** ({npal} palabras, {nfr} frases, la más larga de {mx} palabras).',
            f'Con logo, tarjetas de capítulo (unos 3 s cada una) y pantalla final de 18 s: **unos {int(total + 7 * 3 + 1.5) // 60}:{int(total + 7 * 3 + 1.5) % 60:02d}**.', '',
            '**Leído en voz alta:** cuando haya voz, se cronometra con la locución real, igual que en el piloto.', '',
            '**Interpretaciones** (no son hechos; van en tono de conclusión): «tu cerebro piensa que es un rodeo»; «los continentes salen estirados, como chicle».']
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'FASE2_GUION_CRONOMETRADO.md'), 'w').write('\n'.join(out) + '\n')
    print('total voz', round(t, 1), 's · con extras', round(total + 7 * 3 + 1.5, 1), 's · palabras', npal, '· frases', nfr, '· máx', mx)
    for n, a, b in tabla: print(f'{n:40s} {a:6.1f} {b - a:5.1f}')


if __name__ == '__main__': main()
