# GUION v1 — airBaltic A220: los pilotos NO apagaron los motores (18/12/2026)

Duración prevista: unos 8 minutos (≈1.300 palabras). Voz: Pepe García. Datos: `INVESTIGACION.md`.
Reglas: orden viral de Jager del 18/12 (gancho de negación en los segundos 0–2, un solo conflicto, re-ganchos, petición de compartir, pregunta de dos bandos), PROTOCOLO_ENGANCHE y D-MONTAJE-JA-3.

## 1 · Los motores se apagaron solos (0:00–1:40)
Los pilotos NO apagaron los motores. Lo hizo el software.

Un avión con noventa y una personas a bordo acaba de tocar la pista en Copenhague. Y en ese momento, sus dos motores se apagan a la vez. Sin que nadie en la cabina haya tocado nada para pararlos.

Y lo más inquietante: los pilotos no podían evitarlo. El ordenador ya lo había decidido minutos antes, en el aire. Y no se lo dijo a nadie.

Esto pasó el once de julio de dos mil veintiuno. Pero hasta este mes de diciembre, cinco años después, no se ha publicado el informe final que explica por qué. Lo firma la Junta de Seguridad del Transporte de Canadá. Y lo que dice va mucho más allá de un avión.

Porque el problema no fue una pieza rota. Fue una idea equivocada metida dentro del código. Una idea que pasó todas las pruebas de certificación.

Al final de este vídeo vas a entender por qué dos motores, que se supone que son dos seguros independientes, se comportaron como uno solo. Y por qué los investigadores dicen que esto no va solo de este avión.

Si te gusta entender lo que pasa de verdad dentro de una cabina, suscríbete al canal. Ahora vamos al principio: un vuelo corto, rutinario, que nadie a bordo iba a recordar.

## 2 · Un vuelo rutinario (1:40–3:00)
El avión es un Airbus A220-300 de airBaltic, la aerolínea de Letonia. Un bimotor moderno, de los más nuevos de su tamaño. Sale de Riga con ochenta y seis pasajeros y cinco tripulantes. Destino: Copenhague.

El A220 es un avión muy automatizado. Sus motores, de Pratt and Whitney, no se controlan con cables y palancas mecánicas como los de antes. Cada uno tiene su propio ordenador: un sistema que recibe lo que pide el piloto y decide cuánto combustible inyectar, cómo responder, y qué hacer si algo va mal.

Y una de las cosas que vigila ese ordenador es muy seria: que el motor no se quede acelerado sin control. Un motor que da toda su potencia cuando el piloto le pide ralentí puede sacar a un avión de la pista. Así que el software tiene una protección: si detecta que el motor no obedece, lo marca. Y en el momento adecuado, lo apaga.

Es una buena idea. El problema fue cómo decidía el software que un motor no obedecía.

## 3 · La trampa en el descenso (3:00–4:45)
Durante el descenso hacia Copenhague pasa algo completamente normal. El sistema de empuje automático añade algo de potencia. Y poco después, los pilotos llevan las palancas a ralentí.

En ese momento, los motores empiezan a bajar de vueltas. Pero en altura lo hacen más despacio que cerca del suelo. El aire es menos denso y la desaceleración tarda más. Es física, no es un fallo.

El software no lo sabía. Su algoritmo no tenía en cuenta ese efecto de la altitud. Vio que los motores tardaban en responder a la orden de ralentí y concluyó que los dos estaban fuera de control. Los dos a la vez.

Y aquí llega lo peor. Unos segundos después, los motores ya funcionaban perfectamente. Pero la alarma interna del software se quedó enganchada. No se borraba sola. Según el informe, solo se borraba de una manera: apagando el motor. Y ese apagado estaba programado para ocurrir automáticamente en cuanto el avión notara peso sobre las ruedas.

Es decir: en el aire, el avión ya llevaba dentro la orden de apagar sus dos motores al aterrizar.

¿Y los pilotos? El motor izquierdo no les mostró ningún aviso. El derecho sí mostró uno, pero ni el mensaje ni su lista de comprobación decían que el motor se iba a apagar al tocar tierra.

Ahora te pregunto: ¿quién debe tener la última palabra en un avión, el piloto o el ordenador? Déjame tu respuesta en los comentarios. Al final te digo qué piensan los investigadores.

## 4 · El aterrizaje (4:45–5:45)
Pero lo más tenso viene ahora.

El A220 toca tierra en Copenhague. Las ruedas del tren principal se apoyan en la pista. El software detecta peso sobre las ruedas. Y ejecuta lo que llevaba minutos esperando.

Se apagan los dos motores.

El avión sigue rodando, ya sin empuje. Los pilotos pasan a la alimentación eléctrica de emergencia, consiguen sacar el avión de la pista y lo detienen en una calle de rodaje. No hay heridos. Las noventa y una personas a bordo están bien. Al final, el avión llega a la puerta remolcado.

Desde fuera, parecía un incidente menor. Pero sin motores, el avión depende solo de los frenos de las ruedas. En una pista corta o mojada, el margen sería mucho menor. Por eso, mientras se buscaba la solución, Airbus cambió los procedimientos de aterrizaje para reducir el riesgo de salirse de la pista: arrancar el motor auxiliar antes de aterrizar y elegir la pista más larga.

## 5 · Dos motores, un solo error (5:45–7:00)
Y ahora la pregunta que importa: ¿cómo pueden fallar los dos motores a la vez?

Un bimotor tiene dos motores precisamente para eso: si uno falla, el otro sigue. Es la redundancia, la base de la seguridad aérea.

Pero los dos motores llevaban el mismo software. El mismo algoritmo, con el mismo error. Ante las mismas condiciones, los dos llegaron a la misma conclusión equivocada al mismo tiempo. Dos motores, un solo error.

Según el informe, las normas de certificación trataban cada motor y su software como si fueran independientes. Y las pruebas no reprodujeron algunas condiciones reales, como el efecto de la altitud. La Junta de Canadá dice algo más: que el software se certifica con menos rigor que las piezas físicas.

Si conoces a alguien que trabaja con software, o que piensa que la tecnología siempre sabe lo que hace, mándale este vídeo.

## 6 · La respuesta (7:00–8:00)
La solución llegó en forma de actualización. En enero de dos mil veintitrés, la autoridad de aviación de Estados Unidos obligó a instalar una nueva versión del software de los motores con el algoritmo corregido.

Y la Junta de Canadá ha ido más allá. Ha recomendado que las autoridades y los fabricantes preparen una guía nueva: cómo evaluar lo que puede pasarle a un avión cuando falla un sistema automático, y qué información necesitan los pilotos para entenderlo a tiempo.

Esa es la respuesta a la pregunta de antes. Los investigadores no dicen que el ordenador sea el problema. Dicen que el piloto tiene que saber qué va a hacer el ordenador, y por qué. Porque aquel día, en Copenhague, el software decidió por el piloto. Y el piloto no lo sabía.

Los pilotos no apagaron los motores. Ahora ya sabes quién lo hizo.

En el canal tienes otra historia en la que un sistema automático hizo exactamente lo que le habían programado, y eso fue el problema: el vuelo 901 de Air New Zealand. Te lo dejo en pantalla.
