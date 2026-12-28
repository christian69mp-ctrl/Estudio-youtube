"""Guion «Helena Jubany: lo que prueba su jersey (y lo que no)» (fase 3). Cada frase sale de INVESTIGACION.md [Fnn].
Marcas: ('S', s) = silencio de s segundos · ('C', 'I') = cartela de capítulo · ('L', s) = logo tras el gancho."""
G = [
 ('GANCHO', 'D-078: 1.er fotograma = miniatura A; voz desde el fotograma 1; dato + pregunta antes del 0:30; logo después', [
  'Este jersey lleva veinticinco años guardado.',  # F03 (muestras conservadas) F14
  'Lo llevaba Helena Jubany la noche en que la mataron.',  # F01
  'Y ahora puede decidir un juicio por asesinato.',  # F14
  'Antes de morir, recibió dos regalos anónimos. El segundo llevaba somníferos.',  # F20 F21
  ('S', 0.7),
  'En este jersey apareció ADN de varón.',  # F02 F07
  'Y una de las pruebas no señala a un hombre. Señala a los varones de una misma familia.',  # F07 (solo la prueba del cromosoma Y; Operaciones 28/12)
  'En septiembre de 2027, un jurado tendrá que decidir si eso basta.',  # F14
  'Al final sabrás qué dice ese jersey… y lo que nunca podrá decir.',  # revisión Operaciones
  ('L', 1.4),
 ]),
 ('I · LAS NOTAS', '2001, contexto mínimo; las notas como hilo', [
  ('C', 'I'),
  'Hay una persona acusada y no hay sentencia: es inocente mientras no se demuestre lo contrario.',
  '17 de septiembre de 2001. Sabadell. En la puerta de su casa, Helena encuentra una botella de horchata.',  # F21 F20
  'Le encantaba. Y en Sabadell, donde llevaba pocos meses, casi nadie lo sabía.',  # F20
  'Con ella, una nota sin firma: «¿Quiénes somos? Te llamaremos.»',  # F20 F21
  'Helena tiene veintisiete años, es bibliotecaria y se ha apuntado a un club de montaña: la Unió Excursionista de Sabadell.',  # F14 F17
  'El 9 de octubre llega otra. Esta vez, con un zumo de melocotón.',
  'La nota le pide que no les haga «un feo». Que se lo beba.',  # F21
  'Se lo bebe en el trabajo.',
  'Según contó después su hermano, se quedó atontada, dormida. Sin poder coger el coche.',
  'Hace analizar el zumo. Tenía somníferos.',
  'Una de las notas decía: «Nos gustaría mucho volver a coincidir en una excursión de la UES».',  # F17 F21
  'Y la misma nota prometía: «A la tercera te destaparemos el misterio».',  # F21 (segunda nota)
  ('S', 0.7),
  'Quien las escribía conocía sus gustos. Y su club de montaña.',  # F21
  'Más tarde, los investigadores leerían esos regalos como algo peor: pruebas. Para calcular la dosis.',  # F20 (atribuido)
  ('S', 0.7),
  'Siete semanas después, el viernes 30 de noviembre, Helena no va a trabajar.',  # F21 F09
  'Al día siguiente había quedado con su padre. No se presenta.',  # F21
  'El 2 de diciembre la encuentran en el patio interior de un edificio de Sabadell.',
  'Había caído desde la azotea.',
  'La autopsia encuentra benzodiacepinas en una cantidad muy alta.',
  'Estaba viva cuando cayó, y no podía defenderse.',
  'Para los investigadores, alguien quiso que pareciera un suicidio.',
 ]),
 ('II · EL MURO', '2002-2020: archivo, familia, Crims', [
  ('C', 'II'),
  'La investigación se centra en el grupo excursionista. Hay cuatro sospechosos.',
  'Una de ellos, Montserrat Careta, amiga de Helena, ingresa en prisión preventiva.',
  'En 2002, en la prisión de Wad-Ras, se quita la vida. Nunca fue juzgada.',
  'Dejó escrito: «Soy inocente porque no he causado la muerte de Helena…». Y: «…Me voy con la conciencia tranquila».',
  'Su pareja, S.L., también estaba entre los investigados.',
  'Hoy es el único acusado. Y es inocente mientras no haya sentencia.',  # F14 (alternativa neutra, decisión de Operaciones)
  'En 2005, el caso se archiva de forma provisional. Por falta de pruebas.',
  '¿Cómo se queda sin culpable un crimen así?',
  'Según la familia, quedaron cosas sin hacer.',
  'No se buscó ADN ni huellas en los pisos, ni en el coche de Helena.',
  'Su hermano, Joan, lo resume así: la policía esperaba al juez, y el juez a la policía.',
  'Lo que la investigación no miró, lo miraron dos estudiantes de periodismo. Copian el disco duro del ordenador de Helena, con permiso de su hermano.',  # F20
  'Y encuentran más anónimos. ¿Escritos por quién?',
  'En marzo de 2020, con todo el país confinado, TV3 emite un capítulo de Crims sobre Helena.',
  'Su hermano lo llama «un revulsivo brutal». A la familia empiezan a llegar informaciones nuevas.',
  ('S', 0.7),
  'Pero queda un problema. El reloj.',
  'Para cualquiera que no hubiera sido investigado en su día, el crimen está a punto de prescribir.',
 ]),
 ('III · LA REAPERTURA', '2020-2023, en tres pasos; el laboratorio', [
  ('C', 'III'),
  'Julio de 2020. A pocos días de esa prescripción, el juzgado de Sabadell acepta reabrir el caso.',
  'Solo para una cosa: los anónimos. En agosto, también para revisar la coartada de S.L.',
  'Desde ahí, solo se puede seguir contra quienes ya estuvieron investigados.',
  'En 2021, según la investigación policial, los anónimos del ordenador salieron de otro hombre del grupo, X.J.',
  'Una pericial caligráfica de la policía le atribuye también parte de las notas escritas a mano.',
  'En abril de 2022 lo citan a declarar como investigado. Veinte años después de las notas.',
  'Escribir una nota no es matar. Y X.J. no está acusado: su causa se archivará de forma provisional.',
  'Este caso no termina en este vídeo. Termina ante un jurado, en 2027. Si quieres saber qué decide, suscríbete: aquí lo cerraremos.',  # D-ESTUDIO-076 (única petición) F14
  'En febrero de 2023 llega el paso decisivo. La causa se reabre contra S.L., al filo de la prescripción.',
  '¿El motivo? En el jersey de Helena, guardado desde 2001, hay una mezcla de varios perfiles genéticos.',
  'En septiembre de 2023, el juez ordena analizarla con las técnicas más avanzadas. Y compararla con los dos hombres investigados.',  # F01
  'Hasta entonces, esas comparaciones habían dado negativo.',  # F01
  ('S', 0.8),
  'En noviembre de 2024 llega el informe del laboratorio de la Policía Nacional. Quince páginas.',  # F02
 ]),
 ('IV · EL JERSEY', 'PAYOFF (después del 50 %): qué prueba y qué no; quién va a juicio', [
  ('C', 'IV'),
  'La muestra sale de la parte de abajo del jersey.',  # F02 F05 F09 (las fuentes no coinciden en el lado: no se fija)
  'Un frotis: un hisopo que se pasa por la tela para recoger restos biológicos.',
  'Lo que sale es una mezcla: restos de varias personas.',
  'El laboratorio hace dos pruebas.',
  'Una compara marcadores del ADN que heredamos de padre y de madre.',
  'La otra mira solo el cromosoma Y. El que pasa de padre a hijo varón.',
  ('S', 1.0),
  'En esa mezcla hay coincidencias con el perfil genético de S.L.',
  'No con el de X.J.',
  'En 2025, otro informe concluye que hay un haplotipo de cromosoma Y «que coincide» con el suyo.',
  'Eso es lo que el ADN prueba, según la jueza: ADN de varón compatible con el de S.L. en la ropa que Helena llevaba esa noche.',
  'Con un grado de probabilidad, escribe, «racionalmente próximo a la certeza».',
  'Y esto es lo que no prueba.',
  ('S', 0.8),
  'La misma jueza lo deja escrito: esta prueba «no permite una identificación personal».',
  'Porque el cromosoma Y no es de una persona. Es de una línea familiar: un padre, sus hijos, sus hermanos, los hijos de sus hermanos.',
  'Para la defensa, ese ADN no dice cuándo llegó a esa tela, ni cómo. Bastaría un abrazo, sostiene, en una prenda que quizá no se había lavado.',  # F09 (tesis de la defensa)
  'Para la jueza, ninguno de los investigados dijo haber coincidido con Helena en los días anteriores.',  # F07
  'Por eso, escribe, el hallazgo «permite situarle en el lugar de los hechos y en el momento de producirse».',
  'Y es una de las pruebas clave que llevarán al banquillo a una sola persona: S.L. Que sigue siendo inocente mientras no haya sentencia.',
 ]),
 ('V · LAS GRIETAS', '2025-2026: lo que no encaja, en las dos direcciones', [
  ('C', 'V'),
  'El jersey aún guardaba más.',
  'En septiembre de 2025 aparecen dos perfiles de mujer. No son de Helena. Ni de Montserrat. Ni del personal de los laboratorios.',
  'La jueza reabre la causa contra la otra mujer investigada en su día, A.E., y le pide una muestra.',
  'En noviembre llega el resultado: no es ella. A.E. no está acusada.',
  'El 28 de noviembre, S.L. se sienta ante la jueza. Se acoge a su derecho a no declarar.',
  'Queda en prisión provisional, sin fianza.',
  'La Fiscalía alega riesgo de fuga y de destrucción de pruebas.',  # F16 (la cita literal va en rótulo, sin voz)
  'En diciembre declaran varios testigos. Dos dicen que S.L. vivía de forma habitual en un piso de ese edificio.',
  'Su defensa responde que el contacto dentro del grupo explicaría el ADN. Y que otros restos de la ropa no son suyos.',
  'Pero no durará. Seis semanas después de entrar en prisión, todo da la vuelta.',
  'El 8 de enero de 2026, la Audiencia de Barcelona lo deja en libertad: sin pasaporte, sin salir de España, firmando una vez al mes.',
  'Eso sí, deja escrito que el informe de ADN es incriminatorio. Su peso real se decidirá en el juicio.',
  'En marzo, otra grieta. La pericial caligráfica descarta que S.L. escribiera parte de los anónimos.',
  'El resto no se ha podido atribuir.',
 ]),
 ('VI · EL JUICIO QUE VIENE', 'auto, defensa al mismo peso, fechas, preguntas abiertas', [
  ('C', 'VI'),
  '16 de octubre de 2026. Juzgado de Sabadell.',
  'La defensa pide archivar. Y plantea dos cosas.',
  'Una: que la cadena de custodia del jersey se rompió, porque no se precintó bien tras los análisis de 2001.',
  'Dos: que el ADN pudo llegar de rebote, por transferencia indirecta. Según elDiario.es, la defensa apunta a su anterior abogado, que habría tocado la prenda.',  # F12 F15 (tesis de la defensa)
  'Pide también que un organismo externo revise el informe. La jueza lo rechaza.',  # F12 (ENAC)
  'El abogado de la familia, Benet Salellas, lo llama «un planteamiento muy creativo».',
  '¿Puede llegar ADN a una prenda sin que nadie la toque directamente? Esa es la pregunta que tendrá que pesar el jurado. Guárdate tu respuesta: al final te la pido.',  # F12 F15; votación intermedia D-076 §5
  'La jueza no archiva. Abre juicio oral.',
  'Según el auto, «una o varias personas» drogaron a Helena con benzodiacepinas, la subieron a una azotea y la arrojaron al vacío.',
  'Y, según la jueza, hay indicios de que S.L. «participó activamente».',
  'La Fiscalía y la familia piden veintiséis años de prisión, por asesinato y detención ilegal.',
  'El 15 de diciembre se fijan las fechas: del 20 de septiembre al 15 de octubre de 2027, en la Audiencia de Barcelona.',
  ('S', 0.8),
  'Allí, un jurado tendrá que responder a la pregunta del principio.',
  'No si había ADN en el jersey. Eso ya lo sabemos.',
  'Sino cómo llegó. Y cuándo.',
  'Y lo que nadie ha explicado en veinticinco años: quién escribió el resto de las notas. Y qué misterio prometían destapar «a la tercera».',  # F10 F21
  'Hay algo que ese juicio no podrá juzgar: lo que pasó con Montserrat. Su «presunta responsabilidad criminal», dice la Audiencia, se extinguió con su muerte. Nunca fue juzgada.',  # F13
  'Su padre, con el que había quedado aquel sábado, no llegará a verlo. Joan Jubany Itxart luchó para que el caso se reabriera antes de prescribir. Murió en junio de 2026, a los 81 años, cuando el juicio ni siquiera tenía fecha.',  # F21 F22
  'Su hermano pidió una sola cosa a la salida del juzgado: saber la verdad. Sin más dilaciones.',
 ]),
 ('CIERRE', 'pregunta de dos opciones; caso abierto', [
  'Si estuvieras en ese jurado, ¿te bastaría el ADN del jersey? Sí o no. Te leo en los comentarios.',
  'Este caso sigue abierto. Lo cerraremos cuando hable el jurado.',
 ]),
]
