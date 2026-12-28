"""Guion «Helena Jubany: lo que prueba su jersey (y lo que no)» (fase 3). Cada frase sale de INVESTIGACION.md [Fnn].
Marcas: ('S', s) = silencio de s segundos · ('C', 'I') = cartela de capítulo · ('L', s) = logo tras el gancho."""
G = [
 ('GANCHO', 'objeto + pregunta abierta; sin revelar el payoff', [
  "Este jersey se guardó en diciembre de 2001.",                                   # F03 muestras conservadas
  "Veinticinco años después, puede decidir un juicio por asesinato.",              # F14
  "Lo llevaba Helena Jubany la noche en que la mataron.",                          # F01
  "Tenía veintisiete años. Era bibliotecaria, en Sabadell.",                       # F14 F20
  "Su caso se archivó. Y estuvo a punto de prescribir.",                           # F14
  "Ahora, en septiembre de 2027, un jurado popular tendrá que decidir algo muy concreto:",  # F14
  "qué dice de verdad este jersey.",
  ('S', 0.8),
  "Porque en él apareció un ADN.",
  "Y ese ADN prueba una cosa. Pero hay otra que no prueba.",
  "Al final de este expediente vas a saber exactamente cuál es cada una.",
  "Y por qué todo el juicio depende de esa diferencia.",
  ('L', 1.4),
 ]),
 ('I · LAS NOTAS', '2001, contexto mínimo; las notas como hilo', [
  ('C', 'I'),
  "Hay un acusado, S.L., y no hay sentencia: es inocente mientras no se demuestre lo contrario.",  # F14 (rótulo fijo en cap. I: «Sin caras de la víctima ni de investigados»)
  "Otoño de 2001. Helena lleva pocos meses viviendo en Sabadell.",                 # F20
  "Le gusta la montaña. Se ha apuntado a la Unió Excursionista de Sabadell.",      # F17
  "El 17 de septiembre recibe una botella de horchata. Le encantaba, y en Sabadell casi nadie lo sabía.",  # F20
  "Y una nota sin firma: «¿Quiénes somos? Te llamaremos.»",                                              # F20 literal
  "El 9 de octubre llega otra. Esta vez, con un zumo de melocotón.",               # F20
  "Se lo bebe en el trabajo.",
  "Según contó después su hermano, se quedó atontada, dormida. Sin poder coger el coche.",  # F20
  "Hace analizar el zumo. Tenía somníferos.",                                      # F20
  "Una de las notas decía: «Nos gustaría mucho volver a coincidir en una excursión de la UES».",  # F17
  "Para los investigadores, quien las escribía solo podía salir de su entorno.",   # F17
  "Y más tarde las leerían como algo peor: pruebas. Para calcular la dosis.",      # F20 atribuido
  ('S', 0.7),
  "El viernes 30 de noviembre, Helena desaparece.",                                # F09
  "La madrugada del 2 de diciembre la encuentran en el patio interior de un edificio de Sabadell.",  # F12
  "Había caído desde la azotea.",                                                  # F12
  "La autopsia encuentra benzodiacepinas en una cantidad muy alta.",               # F20 F17
  "Estaba viva cuando cayó. Pero no podía defenderse.",                            # F20
  "Quien lo hizo quiso que pareciera un suicidio.",                                # F17
  "No lo era.",
 ]),
 ('II · EL MURO', '2002-2020: archivo, familia, Crims', [
  ('C', 'II'),
  "La investigación se centra en el grupo excursionista. Hay cuatro sospechosos.",  # F17
  "Una de ellos, Montserrat Careta, amiga de Helena, ingresa en prisión preventiva.",  # F13 F20
  "En 2002, en la prisión de Wad-Ras, se quita la vida. Nunca fue juzgada.",       # F13 F20
  "Dejó escrito: «Soy inocente porque no he causado la muerte de Helena». Y: «Me voy con la conciencia tranquila».",  # F20
  "Su pareja era otro de los investigados. S.L.",                                  # F13
  "¿Y dónde estaba él aquella noche? Esa pregunta volverá veinte años después.",     # F20 (coartada, ago 2020)
  "En 2005, el caso se archiva de forma provisional. Por falta de pruebas.",       # F14
  "¿Cómo se queda sin culpable un crimen así?",
  "Según la familia, quedaron cosas sin hacer.",                                    # F20 atribuido
  "No se buscó ADN ni huellas en los pisos, ni en el coche de Helena.",            # F20
  "Su hermano, Joan, lo resume así:",
  "«La policía decía que no podía seguir investigando si no lo autorizaba el juez. Y el juez, que no lo podía ordenar si la policía no le aportaba nuevas pruebas».",  # F17
  "Pero hay gente que sigue mirando.",
  "Dos estudiantes de periodismo copian el disco duro de su ordenador, con permiso de su hermano.",  # F20
  "Y encuentran más anónimos. ¿Escritos por quién?",                               # F20
  "En marzo de 2020, con medio país confinado, TV3 emite un capítulo de Crims sobre Helena.",  # F17
  "Joan Jubany lo llama «un revulsivo brutal». A la familia empiezan a llegar informaciones nuevas.",  # F17
  ('S', 0.7),
  "Pero queda un problema. El reloj.",
  "Para cualquiera que no hubiera sido investigado en su día, el crimen está a punto de prescribir.",  # F17 F20
 ]),
 ('III · LA REAPERTURA', '2020-2023, en tres pasos; el laboratorio', [
  ('C', 'III'),
  "Julio de 2020. A pocos días de esa prescripción, el juzgado de Sabadell acepta reabrir el caso.",  # F20
  "Solo para una cosa: los anónimos. En agosto, también para revisar la coartada de S.L.",  # F20
  "Desde ahí, solo se puede seguir contra quienes ya estuvieron investigados.",     # F17 F20
  "En 2021 se acredita quién escribió los anónimos del ordenador: otro hombre del grupo, X.J.",  # F20
  "Una pericial caligráfica de la policía le atribuye también la letra de las notas.",  # F20
  "En abril de 2022 lo citan a declarar como investigado. Veinte años después de las notas.",  # F20 (23/04/2022)
  "Escribir una nota no es matar. Y X.J. no está acusado: su causa se archivará de forma provisional.",  # F11
  "Si quieres saber cómo termina este expediente cuando hable el jurado, suscríbete. Aquí lo cerraremos.",  # D-ESTUDIO-076 (única petición)
  "Mientras tanto, la familia sigue empujando. Su abogado, Benet Salellas, pide nuevos análisis de lo que se guardó en 2001.",  # F14 F01
  "Porque hay algo que en 2001 no se podía leer, y que ahora sí: lo que quedó en la ropa de Helena.",  # F03 (métodos no disponibles en 2001)
  "En febrero de 2023 llega el paso decisivo. La causa se reabre contra S.L., al filo de la prescripción.",  # F14 F13
  "¿El motivo? En el jersey de Helena, guardado desde 2001, hay una mezcla de varios perfiles genéticos.",  # F04 F18
  "En septiembre de 2023, el juez pide volver a analizarla con las técnicas más avanzadas.",  # F01
  "Y compararla con los dos hombres investigados. Hasta entonces, el resultado había sido negativo.",  # F01
  "Pide algo más: buscar restos biológicos en las notas originales. Las que Helena recibió antes de morir.",  # F01
  "Y que los laboratorios entreguen los datos en bruto de todos los análisis hechos desde 2001.",  # F01 (electroferogramas)
  ('S', 0.8),
  "En noviembre de 2024, el laboratorio de la Policía Nacional en Madrid envía su informe al juzgado.",  # F02
  "Para entender lo que dice, primero hay que ver qué se encontró. Y dónde.",
 ]),
 ('IV · EL JERSEY', 'PAYOFF (después del 50 %): qué prueba y qué no; quién va a juicio', [
  ('C', 'IV'),
  "Zona lateral izquierda inferior del jersey.",                                    # F02
  "Un frotis: un hisopo que se pasa por la tela para recoger restos biológicos.",   # F05
  "Lo que sale no es un ADN limpio. Es una mezcla. Restos de varias personas.",     # F02 F05
  "El laboratorio hace dos pruebas.",                                               # F02
  "Una compara marcadores del ADN que heredamos de padre y de madre.",
  "La otra mira solo el cromosoma Y. El que pasa de padre a hijo varón.",
  "Y aquí está la respuesta.",
  ('S', 1.0),
  "En esa mezcla hay coincidencias con el perfil genético de S.L.",                 # F02
  "No con el de X.J.",                                                              # F02
  "En 2025, otro informe concluye que hay un haplotipo de cromosoma Y «que coincide» con el suyo.",  # F03
  "Eso es lo que el ADN prueba, según la jueza: ADN de varón compatible con el de S.L. en la ropa que Helena llevaba esa noche.",  # F07
  "Con un grado de probabilidad, escribe, «racionalmente próximo a la certeza».",   # F07
  "Y esto es lo que no prueba.",
  ('S', 0.8),
  "La misma jueza lo deja escrito: esta prueba «no permite una identificación personal».",  # F07
  "Porque el cromosoma Y no es de una persona. Es de una línea familiar: un padre, sus hijos, sus hermanos, los hijos de sus hermanos.",
  "Por eso la jueza quiso saber con cuántos varones de su línea paterna podría compartirlo.",  # F03
  "Y el ADN tampoco dice cuándo llegó a esa tela. Ni cómo.",
  "Para la jueza, ninguno de los investigados dijo haber tenido contacto con Helena en los días anteriores.",  # F07
  "Por eso, escribe, el hallazgo «permite situarle en el lugar de los hechos».",    # F07
  "Y esa es la prueba que llevará al banquillo a una sola persona: S.L.",           # F11 F14
 ]),
 ('V · LAS GRIETAS', '2025-2026: lo que no encaja, en las dos direcciones', [
  ('C', 'V'),
  "Pero el jersey guardaba más.",
  "En septiembre de 2025 aparecen dos perfiles de mujer. No son de Helena. Ni de Montserrat. Ni del personal de los laboratorios.",  # F03
  "La jueza reabre la causa contra la otra mujer investigada en su día, A.E., y le pide una muestra.",  # F03
  "En noviembre llega el resultado: no es ella. A.E. no está acusada.",              # F18
  "El 28 de noviembre, S.L. se sienta ante la jueza. Se acoge a su derecho a no declarar.",  # F16
  "Sale en prisión provisional, sin fianza.",                                        # F06 F16
  "Pero no durará. Seis semanas después, todo da la vuelta.",                       # F09 (28/11/2025 → 08/01/2026)
  "Una semana después, la Conselleria de Educación, donde trabajaba como administrativo, lo suspende de empleo y sueldo.",  # F07
  "La Fiscalía alega riesgo de fuga, y que los testigos son «un núcleo muy reducido de personas».",  # F16
  "En diciembre declaran varios testigos. Dos dicen que S.L. vivía de forma habitual en un piso de ese edificio.",  # F08
  "Su defensa responde que el contacto dentro del grupo explicaría el ADN. Y que otros restos de la ropa no son suyos.",  # F08
  "El 8 de enero de 2026, la Audiencia de Barcelona lo deja en libertad: sin pasaporte, sin salir de España, firmando una vez al mes.",  # F09
  "Pero deja escrito que el informe de ADN es incriminatorio. Su peso real se decidirá en el juicio.",  # F09
  "En marzo, otra grieta. La pericial caligráfica descarta que S.L. escribiera parte de los anónimos.",  # F10
  "El resto no se ha podido atribuir.",                                               # F10
 ]),
 ('VI · EL JUICIO QUE VIENE', 'auto, defensa al mismo peso, fechas, preguntas abiertas', [
  ('C', 'VI'),
  "16 de octubre de 2026. Juzgado de Sabadell.",                                     # F11
  "La defensa pide archivar. Y plantea dos cosas.",                                  # F12
  "Una: que la cadena de custodia del jersey se rompió, porque no se precintó bien tras los análisis de 2001.",  # F12
  "Dos: que el ADN pudo llegar por transferencia indirecta. Según elDiario.es, a través de su anterior abogado, que habría tocado la prenda.",  # F12 F15
  "Su abogado pide además que un organismo oficial de acreditación revise el informe de la policía. La jueza lo rechaza.",  # F12 (ENAC)
  "El abogado de la familia, Benet Salellas, lo llama «un planteamiento muy creativo».",  # F15
  "¿Puede llegar ADN a una prenda sin que nadie la toque directamente? Esa es la pregunta que tendrá que pesar el jurado.",  # F12 F15 (tesis de la defensa)
  "La jueza no archiva. Abre juicio oral.",                                          # F11
  "La acusación sostiene que S.L. dio benzodiacepinas a Helena, la subió a la azotea del edificio donde vivía y la arrojó al vacío.",  # F15
  "Y que pudo no ser el único.",                                                     # F15
  "La Fiscalía y la familia piden veintiséis años de prisión, por asesinato y detención ilegal.",  # F12 F15
  "La hermana de Montserrat Careta quiso personarse en la causa. La Audiencia se lo negó.",  # F13
  "El 15 de diciembre se fijan las fechas: del 20 de septiembre al 15 de octubre de 2027, en la Audiencia de Barcelona.",  # F14
  ('S', 0.8),
  "Allí, un jurado tendrá que responder a la pregunta del principio.",
  "No si había ADN en el jersey. Eso ya lo sabemos.",
  "Sino cómo llegó. Y cuándo.",
  "Y lo que nadie ha explicado en veinticinco años: quién escribió el resto de las notas. Y por qué.",  # F10 F20
  "Hay otra cosa que el juicio tampoco podrá juzgar: lo que pasó con Montserrat. Su responsabilidad, dice la Audiencia, se extinguió con su muerte.",  # F13
  "Su hermano pidió una sola cosa a la salida del juzgado: saber la verdad.",        # F12
  "Veinticinco años después. Sin más dilaciones.",                                     # F12 («sin más dilaciones»)
 ]),
 ('CIERRE', 'pregunta de dos opciones; expediente abierto', [
  "Si estuvieras en ese jurado, ¿te bastaría el ADN del jersey? Sí o no. Te leo en los comentarios.",
  "Este expediente sigue abierto. Lo cerraremos cuando hable el jurado.",
 ]),
]
