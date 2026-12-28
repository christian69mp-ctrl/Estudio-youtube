"""Guion de la fase 2 (tsunami en España). Cada frase lleva su fuente (H# de FASE1_INVESTIGACION.md).
Cronómetro: 160 palabras/min (ritmo medido de la voz del piloto) + 0,25 s entre frases + pausa de bloque.
Uso: python3 guion_fase2.py → escribe FASE2_GUION_CRONOMETRADO.md"""
import os, re

WPM = 160   # ritmo real medido en la voz del piloto: 1.848 palabras en unos 687 s ≈ 161 ppm
B = [
 ('Gancho', 0.0, [
  ("Imagina que estás en una playa de Cádiz. Lejos, en el mar, tiembla el fondo.", 'escenario'),
  ("Si llega un tsunami, tendrías unos 55 minutos.", 'H3'),
  ("En Málaga, unos 20.", 'H4'),
  ("Y en algunos puntos del Mediterráneo, la llegada sería instantánea, con olas de más de un metro.", 'H5'),
  ("No lo digo yo. Lo dice el Plan Estatal de Maremotos, publicado en el Boletín Oficial del Estado.", 'H1'),
  ("Es raro. Pero ya ha pasado.", 'H20'),
  ("En 2003, un terremoto en Argelia mandó a Baleares olas de alrededor de un metro.", 'H18'),
  ("Hoy vamos a ver cuánto tiempo tendrías tú, según tu playa. Y qué tendrías que hacer.", '—'),
 ]),
 ('1 · Qué es un tsunami', 0.6, [
  ("26 de diciembre de 2004. Un terremoto de magnitud 9,1 frente a Sumatra.", 'H23'),
  ("El agua llegó a subir 50,9 metros. Murieron 227.899 personas.", 'H23'),
  ("Es el tsunami que todos recordamos. Pero ¿qué es exactamente un tsunami?", '—'),
  ("Lo primero: no se parece a las olas de la playa.", 'H17'),
  ("Casi siempre lo provoca un terremoto bajo el mar, que desplaza de golpe una enorme masa de agua.", 'H25'),
  ("También pueden provocarlo un volcán o un deslizamiento de tierra.", 'H25'),
  ("En 1958, en Alaska, un deslizamiento en la bahía de Lituya lanzó el agua a 530 metros de altura.", 'H25'),
  ("Pero lo normal es el terremoto. Y lo que viene después es física pura.", 'H25'),
  ("En alta mar, el tsunami viaja a la velocidad de un avión: unos 900 kilómetros por hora.", 'H17'),
  ("Entre una cresta y la siguiente puede haber de 20 a 300 kilómetros.", 'H17'),
  ("Por eso casi no se nota. Una ola de un metro pasa bajo un barco sin que nadie se dé cuenta.", 'H17'),
  ("En 1908, en Messina, los barcos a varios kilómetros solo notaron una sacudida.", 'H26'),
  ("Mientras, en la costa de Sicilia, el agua subió 11,7 metros.", 'H26'),
  ('Lo mismo pasó en Japón en 1896, en Sanriku: en el mar casi nada, en la costa 28.000 muertos.', 'H26'),
  ("Porque el problema llega en la costa. Con poca profundidad, el tsunami frena hasta unos 30 kilómetros por hora.", 'H17'),
  ("Es la velocidad de una bicicleta. Parece poco. Pero puede ser más rápido que una persona corriendo.", 'H17'),
  ("Y al frenar, crece. Ese metro de alta mar puede convertirse en decenas de metros junto a la orilla.", 'H17'),
  ("Además, no llega una sola ola. Llegan varias, separadas por entre 5 y 60 minutos.", 'H17'),
  ("A veces, antes de la primera, el mar se retira y deja el fondo al descubierto.", 'H17'),
  ("Pero no siempre pasa. Así que no esperes a verlo.", 'H17'),
  ("En la costa, el peligro es triple: el agua que entra de golpe, la corriente y todo lo que arrastra.", 'H17'),
  ("Y el agua puede subir por los ríos, tierra adentro.", 'H17'),
  ("Con esto ya puedes entender por qué Málaga tendría unos 20 minutos… y Cádiz unos 55.", 'RE-GANCHO · H3, H4, H17'),
  ("Lo veremos costa a costa.", 'RE-GANCHO'),
 ]),
 ('2 · Ya pasó: 1755', 0.6, [
  ("¿Y en España? Ya pasó. El 1 de noviembre de 1755.", 'H14'),
  ("Un terremoto de magnitud estimada 8,5 sacudió el fondo del océano, al suroeste de la península.", 'H14'),
  ("Lisboa quedó arrasada. Pero el tsunami siguió su camino.", 'H24'),
  ("En el golfo de Cádiz llegaron olas de más de 10 metros.", 'H14'),
  ("En Ayamonte, el mar subió cinco veces y se llevó más de 300 chozas de la playa.", 'H16'),
  ("En Huelva, el mar se retiró más de un kilómetro. Después, inundó las calles.", 'H16'),
  ("En Cádiz se contaron seis olas. Las dos primeras fueron las peores.", 'H16'),
  ("En Conil se ahogaron 24 personas.", 'H16'),
  ('En Sanlúcar de Barrameda, el mar dejó barcos tierra adentro.', 'H16'),
  ('En Sevilla, el río se agitó tanto que arrastró todas las embarcaciones a la orilla.', 'H16'),
  ('En Marbella, el mar entró y salió durante 24 horas seguidas.', 'H16'),
  ("En Tarifa, las olas pasaron por encima de una isla de más de 10 metros.", 'H16'),
  ("Llegó hasta A Coruña, donde el mar subió y bajó cuatro veces en menos de una hora.", 'H16'),
  ('Y cruzó el océano hasta Las Palmas de Gran Canaria, donde inundó una ermita.', 'H16'),
  ("Solo en España, el tsunami mató a más de mil personas.", 'H14'),
 ]),
 ('3 · ¿Por qué aquí?', 0.6, [
  ("¿Por qué el golfo de Cádiz?", '—'),
  ("Porque ahí cerca se tocan dos placas: la euroasiática y la africana.", 'H27'),
  ("Casi todos los terremotos que han provocado tsunamis en España nacen en ese borde.", 'H27'),
  ("Y la costa atlántica de Cádiz es, con diferencia, la región más afectada.", 'H27'),
  ("Y no fue la primera vez.", 'H28'),
  ("Los estudios geológicos encuentran al menos cinco grandes tsunamis en el suroeste peninsular, en los 7.000 años anteriores a 1755.", 'H28'),
  ('Y después de 1755 siguió pasando, en pequeño.', 'H15'),
  ('En 1761 llegó otro tsunami a Ayamonte y a Cádiz.', 'H32'),
  ('Y en 1969, un terremoto en la misma zona mandó olas de medio metro.', 'H15'),
 ]),
 ('4 · El tsunami que casi nadie recuerda: 2003', 0.6, [
  ("En el mapa ya tenemos Huelva y Cádiz. Faltan Galicia, Canarias, el Mediterráneo…", 'RE-GANCHO'),
  ("…y los sitios donde la llegada sería instantánea.", 'RE-GANCHO · H5'),
  ("Pero antes, un tsunami mucho más reciente. Uno que muchos vivieron sin saberlo.", '—'),
  ("21 de mayo de 2003. Un terremoto de magnitud 6,8 en Boumerdès, en la costa de Argelia.", 'H18'),
  ("El tsunami cruzó el Mediterráneo. En Ibiza y en Mallorca, olas de alrededor de un metro.", 'H18'),
  ("Solo en Mallorca, unas 150 embarcaciones dañadas.", 'H18'),
  ("En la península también se midió: 45 centímetros en Alicante, 32 en Valencia y 22 en Barcelona.", 'H18'),
  ('Y aquel día España aún no tenía un plan estatal contra tsunamis.', 'H34'),
  ('El primero no llegó hasta 2021. Dieciocho años después.', 'H1, H34'),
  ("Y hay más. En 1522, un terremoto en Almería dejó unas mil víctimas.", 'H19'),
  ("Y los documentos de la época hablan de un tsunami.", 'H19'),
  ("En 1680, en Málaga, los barcos del puerto se elevaron cinco metros.", 'H19'),
  ("Pocos, pero el Mediterráneo también tiene tsunamis de terremoto. Y se nos olvidan.", 'INTERPRETACIÓN de H18, H19'),
  ("Ojo, no hay que confundirlos con algo que en Menorca pasa sobre todo en verano: el meteotsunami.", 'H29'),
  ("No lo provoca un terremoto, sino el viento y los cambios de presión. Allí lo llaman rissaga.", 'H29'),
  ("En la bahía de Ciutadella, el agua ha llegado a subir hasta 4 metros.", 'H29'),
 ]),
 ('5 · Cómo se entera España', 0.6, [
  ("Antes del mapa, una pregunta: ¿quién te avisaría?", 'RE-GANCHO'),
  ("Primero lo detecta la Red Sísmica Nacional, del Instituto Geográfico Nacional.", 'H9, H11'),
  ("Un sistema automático evalúa el terremoto prácticamente al instante.", 'H9'),
  ("Lo compara con miles de escenarios ya simulados.", 'H9'),
  ("Cada uno guarda la altura de ola y la hora de llegada en cientos de municipios.", 'H9'),
  ("La costa, dividida en tramos, recibe un color.", 'H10, H12'),
  ("Verde: olas de menos de 20 centímetros.", 'H10'),
  ("Amarillo: entre 20 y 50.", 'H10'),
  ("Rojo: más de medio metro, o más de un metro en tierra. Habrá inundación.", 'H10'),
  ('Para el golfo de Cádiz hay incluso una tabla de decisión propia.', 'H33'),
  ('Esos colores siguen el sistema internacional de alerta del Atlántico nororiental y del Mediterráneo.', 'H33'),
  ("Mientras, los mareógrafos de los puertos miden si la ola de verdad llega.", 'H11'),
  ('Si el peligro pasa, el sistema manda un último mensaje: la cancelación.', 'H33'),
  ("El aviso va a Protección Civil. Y el plan prevé avisos directos al móvil de quien esté en la zona.", 'H11, H22'),
  ("Ahora, lo importante: cuánto tiempo tendrías tú.", '—'),
  ('Porque cada costa tiene su propio reloj.', 'INTERPRETACIÓN de H2-H7'),
 ]),
 ('6 · Costa a costa: el Atlántico', 0.6, [
  ("Empezamos por el Atlántico. Es donde más tiempo hay… y donde las olas pueden ser más grandes.", 'H2, H3'),
  ("Frente a Portugal hay fallas como la de Marqués de Pombal o la de Horseshoe.", 'H2'),
  ("Si una de ellas generara un gran tsunami, la costa occidental andaluza podría ver más de 8 metros.", 'H2'),
  ("Y llegaría en unos 55 minutos.", 'H3'),
  ('Hablamos de tramos enteros de costa: de Ayamonte a Palos de la Frontera, de Chipiona a Conil.', 'H12'),
  ('La misma costa donde golpeó la ola de 1755.', 'H16'),
  ("Ojo: un tsunami más pequeño podría llegar a esa misma costa en unos 30.", 'H3'),
  ("En Canarias, el máximo también podría pasar de 8 metros, pero llegaría pasada una hora.", 'H2, H3'),
  ("Galicia podría ver casi 2 metros, en más de una hora, por el banco de Gorringe.", 'H6'),
  ("Y el Cantábrico es lo más tranquilo: menos de medio metro.", 'H6'),
 ]),
 ('7 · Costa a costa: el Mediterráneo', 0.6, [
  ("Ahora, el Mediterráneo. Aquí el problema no es la altura. Es el tiempo.", 'INTERPRETACIÓN de H4, H5, H7'),
  ("En el mar de Alborán está la falla de Alborán Sur.", 'H4'),
  ("Un tsunami ahí podría superar los 5 metros en Málaga y en Melilla. En unos 20 minutos.", 'H4'),
  ("En el norte de Murcia, la falla de La Marina podría dar unos 2 metros en unos 30 minutos.", 'H7'),
  ("En el norte de Mallorca y Menorca, hasta 0,6 metros en unos 20 minutos.", 'H7'),
  ("En el resto de Baleares, alrededor de un metro, en 30 o 35 minutos.", 'H7'),
  ('Esas olas vendrían de las fallas de Argelia. Las mismas que en 2003.', 'H7, H18'),
  ("En Ceuta, 1,20 metros en unos 20 minutos.", 'H7'),
  ("Y luego está lo más rápido de todo.", '—'),
  ("Algunas fallas están tan cerca de la costa que parte de su trazado está en tierra.", 'H5'),
  ("El golfo de Rosas. Barcelona-Tarragona. Crevillente. Santa Pola. La Marina.", 'H5'),
  ("Ahí, dice el plan, la llegada sería instantánea. Con olas de más de un metro.", 'H5'),
  ("El IGN lo explica: en los tsunamis cercanos a la costa, pasa muy poco tiempo desde que se siente el terremoto.", 'H35'),
  ("Ahí no daría tiempo a esperar un aviso.", 'INTERPRETACIÓN de H5, H35'),
 ]),
 ('8 · Entonces, ¿me preocupo?', 0.6, [
  ("Antes de que te mudes al interior: calma.", '—'),
  ("Estas cifras son escenarios críticos. El plan las calcula para prepararse, no para predecir.", 'H8'),
  ("De hecho, el método que usa no da probabilidades.", 'H8'),
  ("Y cada falla tiene su ritmo. La de Gorringe, entre una vez cada 1.000 y cada 2.000 años.", 'H8'),
  ("Otras del Mediterráneo, una vez cada varias decenas de miles de años.", 'H8'),
  ('Comparado con un incendio forestal o una inundación, un tsunami es mucho menos probable.', 'H20'),
  ("Por eso los expertos lo resumen así: baja probabilidad, alto impacto.", 'H20'),
  ("Es raro. Pero cuando pasa, lo que salva vidas es saber qué hacer.", 'INTERPRETACIÓN'),
 ]),
 ('9 · Qué harías tú', 0.6, [
  ("Esto es lo que dice la guía oficial.", 'H21'),
  ("Antes de nada: averigua si tu zona es de riesgo.", 'H21'),
  ("Y dónde están las rutas de evacuación y las zonas seguras de tu playa.", 'H21'),
  ("Ten preparado un equipo básico: agua, comida, radio, linterna, pilas, medicinas y documentos.", 'H30'),
  ("Y piensa en quien necesitará ayuda: niños, mayores, personas con necesidades especiales.", 'H30'),
  ("Si llega una alerta, actúa al momento. No esperes a ver el mar.", 'H21, H17'),
  ("Aléjate de la costa, de los ríos y de las albuferas.", 'H21'),
  ("Ve a la zona segura más cercana, y sigue solo las fuentes oficiales.", 'H21'),
  ("Y no vuelvas tras la primera ola. Llegan varias.", 'H21, H17'),
  ("Espera a que las autoridades den por terminada la evacuación.", 'H21'),
  ("Si estás en un barco, mar adentro, no vuelvas a puerto: allí la ola casi no se nota.", 'H21'),
 ]),
 ('Cierre', 0.6, [
  ("Por cierto: los tsunamis también podría provocarlos un asteroide al caer al mar. Es mucho menos probable.", 'H31'),
  ("Pero de asteroides que caen ya tenemos otro vídeo.", '—'),
  ("Y ahora, tú: ¿dónde estarías? ¿En una playa con 55 minutos… o en una donde la llegada sería instantánea?", 'H3, H5'),
  ("Cuéntamelo en los comentarios. Y guarda este vídeo para el verano.", '—'),
  ("Nos vemos en el próximo experimento de Jager Explica.", '—'),
 ]),
]


def pal(s): return len(re.findall(r"[\wáéíóúüñÁÉÍÓÚÑ0-9.,]+", s))


def main():
    t = 0.4; out = ['# Tsunami en España · FASE 2: guion definitivo cronometrado', '',
                    '> Cumple las 4 condiciones del OK de la fase 1 (Operaciones, 28/12/2026).',
                    '> - **Gancho:** el «instantáneo» del Mediterráneo va con su matiz del BOE («con olas de más de un metro»), y 2003 entra antes de los 40 s.',
                    '> - **Probabilidad:** «Es raro. Pero ya ha pasado.» en el primer minuto, además del bloque 8.',
                    '> - **1755:** un solo bloque de menos de 1:30.',
                    '> - **Paneles de evacuación:** se resuelven en la fase 3 con un gráfico propio si no hay stock con licencia clara.',
                    '>',
                    '> **Nada de voz ni de render** hasta que el piloto lleve 48 h publicado y esté medido (03/01).',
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
            f'Con logo, tarjetas de capítulo (unos 3 s cada una) y pantalla final de 18 s: **unos {int(total + 9 * 3 + 1.5) // 60}:{int(total + 9 * 3 + 1.5) % 60:02d}**.', '',
            '**Leído en voz alta:** cuando haya voz se cronometra con la locución real, igual que en el piloto. Hoy no se graba nada (condición de la reserva).', '',
            '**Interpretaciones (no son hechos; van en tono de conclusión):** «y se nos olvidan»; «el problema no es la altura, es el tiempo»; «ahí no daría tiempo a esperar un aviso»; «lo que salva vidas es saber qué hacer»; «cada costa tiene su propio reloj».']
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'FASE2_GUION_CRONOMETRADO.md'), 'w').write('\n'.join(out) + '\n')
    print('total voz', round(t, 1), 's · con extras', round(total + 28.5, 1), 's · palabras', npal, '· frases', nfr, '· máx', mx)
    for n, a, b in tabla: print(f'{n:40s} {a:6.1f} {b - a:5.1f}')


if __name__ == '__main__': main()
