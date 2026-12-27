"""Fases 3 y 4 (D-ESTUDIO-062) del piloto «Murió por defender»: guion visual y guion sonoro plano a plano.
Cada frase lleva una imagen MOTIVADA por lo que se dice («qué enseña y por qué»); sin genéricos ni fichas de relleno.
Genera PILOTO_08_FASE3_GUION_VISUAL.md y PILOTO_09_FASE4_GUION_SONORO.md. Tiempos de la línea de tiempo estimada (147 ppm)."""
import os, sys
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(AQ, '..', 'MONTAJE'), AQ, os.path.join(AQ, '../../../../../ESTUDIO/herramientas/video/montaje')]
import montar as MO
L = MO.linea()
mmss = lambda t: f"{int(t // 60)}:{t % 60:04.1f}"

# Códigos de recurso. REALES: DOC (captura de documento oficial), OSM (mapa de calle real), CC★n (Commons, licencia confirmada, pendiente de
# que Christian la suba a Drive; entre paréntesis la alternativa si no llega), PX (foto/clip de Pixabay revisado: lugar u objeto CONCRETO que se
# nombra). PROPIOS: GRAF (gráfico propio con datos), NE (mapa Natural Earth), NEGRO, FICHA (hoja del expediente con texto literal).
# Formato: índice de frase: (recurso, qué enseña y por qué, movimiento, texto en pantalla ≤5 palabras)
V = {
 0: ('DOC val1 · titular «El Ayuntamiento condecorará a José Vicente Riba…» (foco en el titular)', 'la noticia REAL abre el vídeo: no es una historia inventada', 'empuje lento 1,00→1,06', ''),
 1: ('DOC val1 · el mismo titular, oscurecido', 'la frase cae sobre la noticia real (el negro se reserva para 4 golpes)', 'empuje', 'NO VOLVIÓ A CASA'),
 2: ('OSM València z12→16, pin en el cruce', 'dónde: la ciudad y el punto exacto', 'zoom de mapa', '06 · 12 · 2026'),
 3: ('CC★2 Gran Vía desde la plaza de Cánovas (si no llega: PX pf973511, calle nocturna de València)', 'la zona de bares que se nombra', 'deriva lateral 4 %', '03:00 · CÁNOVAS'),
 4: ('PX pf2592741 persiana metálica de bar cerrada de noche', 'un bar cerrado: dónde trabaja la camarera, sin mostrar a nadie (norma del caso)', 'empuje 6 %', 'SEGÚN LA INVESTIGACIÓN'),
 5: ('PX pf2754908 silueta caminando de espaldas en calle nocturna', 'un hombre que se para: silueta, nunca su cara', 'empuje 5 %', ''),
 6: ('FICHA (documento en la mesa) «JOSÉ VICENTE · SIN IMAGEN»', 'quién es, sin foto por respeto a la familia (la edad, más tarde, sobre la calle real)', 'cámara de mesa', 'JOSÉ VICENTE'),
 7: ('PX px63970 calle nocturna vacía (clip)', 'el lugar sigue igual tras la violencia: no se recrea la agresión', 'clip lento', ''),
 8: ('PX px63970 calle vacía (mismo clip), texto encima', 'el desenlace sobre el lugar vacío, sin violencia', 'congelado suave', 'NO SOBREVIVE'),
 9: ('GRAF tres carpetas: VALÈNCIA 2026 · LONDRES 2017 · MAJADAHONDA 2008', 'la promesa del vídeo: tres casos', 'carpetas que caen', 'NO ES EL PRIMERO'),
 10: ('NE mapa de España y Londres con tres pines', 'dónde pasó cada caso', 'zoom de mapa', 'TRES ESPAÑOLES'),
 11: ('PX px31215 monopatín en el asfalto (clip, solo pies)', 'el objeto que define el caso Echeverría', 'clip', 'TRES TERRORISTAS · UN MONOPATÍN'),
 12: ('CC★15 Majadahonda, Plaza Mayor (si no llega: OSM Majadahonda z12)', 'el lugar del tercer caso; la frase dice «acabó en coma» (verificado), no «meses»', 'empuje 5 %', 'UN PROFESOR · 2008'),
 13: ('PX pf4753837 cámara de seguridad en una esquina', 'adelanto del giro: el estudio con cámaras de seguridad', 'empuje 6 %', ''),
 14: ('PX pf7267551 dos cámaras de seguridad en una pared', 'la calle vista por las cámaras: de ahí sale la respuesta', 'deriva 4 %', '¿QUÉ PASA DE VERDAD?'),
 15: ('GRAF «38» en papel que se rasga', 'el mito que se va a desmontar', 'rasgado', 'ESTÁ MAL CONTADO'),
 16: ('PX pf3265968 València de noche', 'volvemos al primer caso', 'empuje 5 %', ''),
 17: ('FICHA (tarjeta de expediente) «NORMAS DE ESTE EXPEDIENTE» (3 líneas)', 'el pacto con el espectador: sin caras ni nombres', 'cámara de mesa', 'SIN CARAS · SIN NOMBRES'),
 18: ('PX pf6843880 farolillo encendido en la calle', 'respeto: una luz encendida', 'empuje lento', ''),
 19: ('PX pf1853667 pila de periódicos', 'de dónde sale lo que sabemos: prensa', 'deriva 4 %', ''),
 20: ('PX pf2492011 mazo de juez + etiqueta «CAUSA ABIERTA · PRESUNCIÓN DE INOCENCIA»', 'la norma legal, sobre la imagen de la justicia (no pegada a la ficha anterior)', 'empuje', 'CAUSA ABIERTA'),
 21: ('CC★4 Gran Vía del Marqués del Túria (si no llega: PX pf2812063 calle de València)', 'la ciudad del caso, con la fecha', 'deriva', 'DOMINGO 6 · 03:00'),
 22: ('OSM València z15→17,4, pin «BORRIANA × JOAQUÍN COSTA»', 'el cruce EXACTO de la nota del Ayuntamiento', 'zoom de mapa', ''),
 23: ('CC★1 esquina Gran Vía y Joaquín Costa (si no llega: CC★3 / PX pf4791107 calle de València)', 'la calle real de la que se habla', 'deriva 4 %', ''),
 24: ('PX pf791167 interior de un bar vacío de noche', 'el lugar de trabajo, vacío: nada de la víctima', 'empuje 5 %', 'SEGÚN LA INVESTIGACIÓN'),
 25: ('PX pf4830968 calle real de València + rótulo «43 AÑOS · NO LA CONOCÍA»', 'la edad, una sola vez, sobre la ciudad real', 'deriva', '43 AÑOS · NO LA CONOCÍA'),
 26: ('FICHA (recorte de prensa) con la frase atribuida «INTERVINO PARA MEDIAR»', 'la frase de la policía, literal', 'cámara de mesa', '«PARA MEDIAR»'),
 27: ('PX pf2754908 silueta (segundo encuadre, detalle)', 'ponerse en medio: el gesto, no la violencia', 'empuje 10 %', 'DECIR BASTA'),
 28: ('NEGRO (único de la cap. I) con dos líneas: «Y LO APUÑALAN» / «NO SOBREVIVE»', 'golpe de verdad 1 de 4, sin imagen de la agresión', '—', 'Y LO APUÑALAN · NO SOBREVIVE'),
 29: ('(el mismo negro, segunda línea)', '—', '—', ''),
 30: ('PX pf1630483 pasillo de prisión', 'prisión provisional', 'travelling lento', '08·12 · PRISIÓN PROVISIONAL'),
 31: ('FICHA (hoja tecleada «consta») «INVESTIGADOS POR» (3 delitos)', 'los cargos, sin nombres', 'tecleado', ''),
 32: ('PX pf4781576 columnas de un palacio de justicia', 'lo decide un tribunal', 'contrapicado', 'LO DECIDE UN TRIBUNAL'),
 33: ('PX pf973501 edificio de València de día', 'cambio: lo que ya es oficial', 'deriva', ''),
 34: ('DOC val1 · titular y fecha 09/12/2026', 'el anuncio oficial, en la web del Ayuntamiento', 'empuje + subrayado', ''),
 35: ('CC★6 coche de la Policía Local de València (si no llega: PX pf3265966)', 'quién la concede: la Policía Local', 'empuje 5 %', 'DISTINCIÓN · A TÍTULO PÓSTUMO'),
 36: ('DOC val1 · cita «su gesto de no pasar de largo…» (subrayado)', 'las palabras literales de la alcaldesa', 'empuje + subrayado', ''),
 37: ('DOC val1 · «la Policía Local fue quien efectuó las detenciones»', 'se quedó hasta que detuvieron a los agresores', 'subrayado', ''),
 38: ('PX pf6843880 farolillo encendido (leitmotiv) + texto', 'la palabra clave sobre la imagen de quedarse', 'empuje lento', 'SE QUEDÓ'),
 39: ('PX pf400811 multitud cruzando, desenfocada', 'la alternativa: seguir andando como todos', 'empuje 5 %', ''),
 40: ('PX pf6895856 gente de espaldas en la calle', '«la mayoría se habría ido»: la idea que vamos a comprobar', 'deriva', ''),
 41: ('NOTA DE MARGEN «¿La mayoría se habría ido?» sobre el mismo plano', 'el bucle abierto, a la vista', '—', ''),
 42: ('GRAF pregunta en papel', 'la pregunta del espectador', 'tecleado', '¿POR QUÉ ÉL SÍ?'),
 43: ('NE mapa València → Londres con línea', 'el salto en el espacio y en el tiempo', 'zoom de mapa', 'NUEVE AÑOS ANTES'),
 44: ('PX pf2715 Londres de noche, Támesis (Tower Bridge, SIN rótulo de puente)', 'la ciudad de la noche del atentado', 'deriva', '03·06·2017 · LONDRES'),
 45: ('FICHA mesa 3D «IGNACIO ECHEVERRÍA · 39 · FERROL · SIN IMAGEN»', 'quién es', 'cámara de mesa', ''),
 46: ('PX pf205986 rascacielos de la City de Londres', 'dónde trabajaba: un banco de la City', 'contrapicado lento', 'ABOGADO · BANCO'),
 47: ('PX px8254 monopatín rodando (clip)', 'volvía de patinar', 'clip', ''),
 48: ('PX pf678706 cartel de Borough Market', 'el lugar exacto que se nombra', 'empuje 5 %', 'BOROUGH MARKET'),
 49: ('PX pf3822975 catedral de Southwark y el Shard, junto al Puente de Londres', 'a pocos metros: el barrio del atentado', 'deriva', ''),
 50: ('PX pf1850065 coche de policía británico con cinta', 'el atentado, sin mostrar víctimas', 'empuje 5 %', ''),
 51: ('GRAF cifra «8»', 'el dato: ocho muertos', 'contador', 'MUEREN OCHO PERSONAS'),
 52: ('PX pf5622133 orilla sur del Támesis, de noche', 'el entorno donde Ignacio lo ve', 'deriva', ''),
 53: ('PX pf5622133 (mismo plano) + etiqueta «A QUIÉN DEFENDÍA: UNA MUJER, SEGÚN LA MAYORÍA DE LOS RELATOS»', 'la discrepancia de fuentes, sobre el lugar', '—', ''),
 54: ('PX px31215 monopatín (clip, segundo tramo)', 'un hombre con un monopatín', 'clip', ''),
 55: ('PX px31215 monopatín (mismo clip, punch-in)', 'el gesto, en el mismo plano: continuidad', 'punch-in 12 %', 'SE LANZA'),
 56: ('GRAF texto grande', 'el remate', '—', 'CON EL MONOPATÍN'),
 57: ('NEGRO', 'golpe de verdad 2 de 4', '—', 'IGNACIO NO SOBREVIVE'),
 58: ('CC★9 flores en Borough High Street, 07/06/2017 (si no llega: PX pf4871606 vela)', 'los días de espera, en el lugar real', 'empuje lento', ''),
 59: ('CC★13 memorial de Southwark (si no llega: PX pf8357749 flores)', 'la confirmación: 7 de junio', 'deriva', '07·06·2017'),
 60: ('DOC BOE · título del Real Decreto 593/2017', 'el documento real, con su fuente', 'empuje + subrayado', ''),
 61: ('DOC BOE · «por su heroico comportamiento… ejemplo de valor»', 'las dos frases literales del decreto', 'subrayado', ''),
 62: ('PX pf2682501 Westminster al atardecer', 'el país que le condecora', 'deriva', 'GEORGE MEDAL · 2018'),
 63: ('NE mapa de Madrid con pin «LAS ROZAS»', 'dónde está su calle (sin foto de otro lugar)', 'zoom de mapa', 'CALLE IGNACIO ECHEVERRÍA'),
 64: ('FICHA (recorte de prensa) con la expresión literal', 'cómo le llamó la prensa', '—', '«EL HÉROE DEL MONOPATÍN»'),
 65: ('GRAF las dos carpetas VALÈNCIA y LONDRES abiertas', 'la comparación', 'pantalla partida', ''),
 66: ('GRAF tres casillas tachadas', 'lo que NO tenían: ni policía ni arma', 'tachón', ''),
 67: ('GRAF (misma pantalla, tercera casilla)', 'ni conocían a la víctima', 'tachón', ''),
 68: ('PX pf2101053 reloj de calle', 'segundos', 'empuje 6 %', 'EN SEGUNDOS'),
 69: ('GRAF cronología Londres 2017 → València 2026', 'recapitulación para quien llega tarde', 'línea que se dibuja', 'RECAPITULEMOS'),
 70: ('GRAF (cronología, hito València)', '—', '—', ''),
 71: ('GRAF (cronología, hito Londres)', '—', '—', ''),
 72: ('GRAF las dos carpetas que se cierran a la vez', 'la misma decisión en los dos casos', 'cierre', ''),
 73: ('PX pf5979689 pasillo de hospital', 'hay quien sobrevive', 'travelling', ''),
 74: ('PX pf1686956 pasillo de hospital antiguo', 'el precio de después', 'travelling', 'TAMBIÉN TIENE UN PRECIO'),
 75: ('OSM Majadahonda z11→13,4, pin', 'dónde', 'zoom de mapa', 'AGOSTO DE 2008'),
 76: ('FICHA mesa 3D «JESÚS NEIRA · PROFESOR»', 'quién es', 'cámara de mesa', ''),
 77: ('CC★16 Majadahonda, plaza de Colón (si no llega: PX pf4316208 calle de noche)', 'el lugar, sin recrear la agresión', 'deriva', ''),
 78: ('PX pf2754908 silueta (tercer encuadre)', 'se mete', 'punch-in', ''),
 79: ('PX pf1584223 estetoscopio sobre mesa + texto', 'coma: hospital, sin mostrar a nadie (sin negro)', 'empuje', 'EN COMA'),
 80: ('PX pf1844964 televisor antiguo', 'España entera lo sigue por la tele', 'empuje', ''),
 81: ('PX pf1844964 (mismo televisor) + etiqueta «EL MINISTERIO DE IGUALDAD SE PERSONA COMO ACUSACIÓN · LEGALTODAY»', 'el dato con su fuente, sin ficha pegada a otra', '—', ''),
 82: ('PX pf719066 mazo y libro', 'prisión para el acusado', 'empuje', '14·08·2008'),
 83: ('GRAF línea a tinta que se tuerce', 'el giro', 'trazo', 'SE TUERCE'),
 84: ('PX pf1630483 pasillo de prisión (otro encuadre)', 'sale en libertad provisional', 'travelling inverso', 'LIBERTAD PROVISIONAL'),
 85: ('FICHA (hoja «consta / no consta»): muere en 2010 · sin juicio', 'por qué no hay sentencia', 'tecleado', ''),
 86: ('(misma ficha, nombre tapado)', 'por qué no se le nombra', '—', ''),
 87: ('PX pf3952068 Madrid de día + texto', 'sobrevivió: vuelve la luz, en su ciudad', 'deriva', 'SOBREVIVIÓ'),
 88: ('FICHA (documento en la mesa) «murió a los 62…» / NO CONSTA: relación con la agresión', 'lo que se sabe y lo que no', 'cámara de mesa', ''),
 89: ('PX pf8357749 flores sobre una lápida', 'respeto: no afirmamos lo que no consta (separa la ficha del negro)', 'empuje lento', ''),
 90: ('NEGRO', 'golpe de verdad 3 de 4 (lo verificado: «lo dejó en coma»)', '—', 'LO DEJÓ EN COMA'),
 91: ('GRAF las tres carpetas en fila', 'los tres casos', 'travelling', 'TRES EXPEDIENTES'),
 92: ('PX pf2148190 fachada de bloque con ventanas iluminadas', 'los demás: las ventanas de los que miran', 'empuje', ''),
 93: ('PX pf4861938 bloques de noche', '¿qué hacían?', 'deriva', '¿Y LOS DEMÁS?'),
 94: ('PX pf10545076 patio de luces', '«nada»: la respuesta de siempre', 'contrapicado', 'LA MISMA RESPUESTA: NADA'),
 95: ('PX pf6507350 calle de Nueva York en blanco y negro (SIN rótulo de barrio)', 'Nueva York, la época', 'deriva', 'MARZO DE 1964'),
 96: ('CC★18 Kew Gardens, Lefferts Blvd (si no llega: PX pf5226680 Sunnyside, Queens)', 'el barrio del caso', 'deriva', 'KEW GARDENS · QUEENS'),
 97: ('PX pf3488861 periódicos', 'el periódico que lo cuenta', 'empuje', ''),
 98: ('GRAF cifra «38»', 'la cifra del mito', 'contador', '«NINGUNO HIZO NADA»'),
 99: ('PX pf1745122 fachada de ladrillo con escalera de incendios', 'los 38 vecinos, sus ventanas', 'contrapicado', '38 TESTIGOS'),
 100: ('PX pf1699745 aula vacía', 'de ahí sale la psicología', 'empuje', ''),
 101: ('FICHA mesa 3D «DARLEY Y LATANÉ · 1968 · EFECTO ESPECTADOR»', 'quién y cuándo', 'cámara de mesa', ''),
 102: ('PX pf2567401 intercomunicador antiguo', 'el aparato del experimento', 'empuje', ''),
 103: ('PX pf143467 timbre «PRESS FOR ATTENTION»', 'solo: se pulsa, se ayuda', 'empuje', ''),
 104: ('PX pf400811 multitud', 'con más gente: menos ayuda', 'deriva', ''),
 105: ('GRAF curva descendente (sin cifras)', 'la idea en un gráfico', 'curva', 'MÁS GENTE = MENOS AYUDA'),
 106: ('(misma curva)', '—', '—', ''),
 107: ('PX pf1844964 televisor antiguo', 'lo hemos oído en la tele y en clase durante décadas', 'empuje', ''),
 108: ('NEGRO', 'golpe de verdad 4 de 4: el giro', '—', 'EL GIRO'),
 109: ('GRAF «38» tachado en lacre', 'no era verdad', 'tachón', 'NO ERA VERDAD'),
 110: ('FICHA (hoja tecleada «no consta») «AMERICAN PSYCHOLOGIST · 2007»: 38 testigos…', 'la revisión, punto por punto', 'tecleado', ''),
 111: ('(misma ficha)', '—', '—', ''),
 112: ('PX pf4565916 periódico real doblado + cita superpuesta «EXAGERÓ ENORMEMENTE» (NYT, 2016)', 'la rectificación del propio periódico', 'cámara de mesa', ''),
 113: ('(misma)', '—', '—', ''),
 114: ('PX pf4028734 fachada de pisos de noche', 'vecinos que vieron dos sombras', 'deriva', ''),
 115: ('PX pf5146246 edificio esquinero', 'uno gritó desde la ventana', 'contrapicado', 'UNO GRITÓ'),
 116: ('GRAF «NADIE AYUDA» que se rompe', 'el símbolo cae', 'rotura', 'ESTABA MAL CONTADO'),
 117: ('PX pf6895856 gente en la calle', 'la calle de verdad', 'deriva', ''),
 118: ('FICHA mesa 3D «PHILPOT Y OTROS · 2019»', 'quién y cuándo', 'cámara de mesa', ''),
 119: ('PX pf2616771 muro de cámaras', 'el método: cámaras de seguridad', 'empuje', 'CÁMARAS DE SEGURIDAD'),
 120: ('GRAF cifra «219»', 'el tamaño de la muestra', 'contador', 'CONFLICTOS REALES'),
 121: ('NE mapa: Lancaster · Ámsterdam · Ciudad del Cabo + CC★20 Lancaster + PX pf1150319 Ámsterdam + PX pf800681 Ciudad del Cabo (1,5 s cada una)', 'las tres ciudades que se nombran, en orden', 'zoom de mapa + cortes', ''),
 122: ('PX pf4625104 Ámsterdam, canal', 'países muy distintos', 'deriva', ''),
 123: ('PX pf3541607 Ciudad del Cabo de noche', 'la ciudad que se nombra', 'deriva', ''),
 124: ('GRAF 10 siluetas, 9 en lacre', 'el dato, visible', 'encendido', '9 DE CADA 10'),
 125: ('(mismo gráfico)', '—', '—', ''),
 126: ('PX pf4684995 gente corriente de espaldas por la calle', 'no son héroes de película: gente normal', 'empuje', ''),
 127: ('GRAF tres tarjetas: APARTAR · PEDIR CALMA · CONSOLAR', 'qué hace la gente, según el estudio', 'tarjetas', ''),
 128: ('PX pf400811 multitud (detalle)', 'algo más sorprendente', 'punch-in', ''),
 129: ('GRAF curva ascendente', 'más testigos, más ayuda', 'curva', 'MÁS TESTIGOS = MÁS AYUDA'),
 130: ('(misma curva)', '—', '—', ''),
 131: ('GRAF las tres carpetas con sello «NO ERAN UNA RAREZA»', 'vuelta a los tres casos', 'sello', ''),
 132: ('PX pf3822975 Southwark (Londres) → PX pf973511 València', 'lo que hicieron en sus calles', 'corte', ''),
 133: ('FICHA (tarjeta de expediente) «QUÉ MIDE EL ESTUDIO»', 'el límite del estudio', 'tarjeta', ''),
 134: ('(misma ficha)', '—', '—', ''),
 135: ('PX pf7267551 cámaras (detalle)', 'observación: lo que ve una cámara', 'punch-in', ''),
 136: ('PX pf2847442 cámara de poste (mismo plano) + texto', 'lo que la cámara no ve: la parte que duele (sin negro)', 'empuje', 'LA PARTE QUE DUELE'),
 137: ('PX pf3488861 periódicos', 'lo que no sale en las noticias', 'empuje', ''),
 138: ('PX pf4565916 periódico doblado', 'los conocemos porque acabaron mal', 'deriva', 'ACABARON MAL'),
 139: ('PX pf678706 Borough Market (otro encuadre)', 'Londres, el lugar del atentado', 'deriva', ''),
 140: ('PX pf4830968 calle de València', 'Valencia, causa abierta', 'deriva', ''),
 141: ('PX pf2590544 farola en calle vacía', 'alguien a quien defendieron', 'empuje lento', ''),
 142: ('PX pf6843880 farolillo encendido', 'no estuvo solo', 'empuje lento', 'NO ESTUVO SOLO'),
 143: ('PX pf2812063 calle de València + etiqueta «CAUSA ABIERTA»', 'el estado del caso hoy, sobre la ciudad', 'deriva', 'SIGUE ABIERTA'),
 144: ('PX pf2492011 mazo', 'decidirá un juez', 'empuje', ''),
 145: ('DOC val2 · «ha ratificado este viernes el reconocimiento institucional»', 'la distinción, documento oficial', 'subrayado', ''),
 146: ('DOC BOE · título (otro encuadre)', 'Gran Cruz', 'deriva', ''),
 147: ('PX pf1116587 televisor', 'un país pendiente de él', 'empuje', ''),
 148: ('GRAF 10 siluetas, 4 juntas en lacre', 'intervienen varias', 'agrupación', 'CASI NUNCA UNA SOLA'),
 149: ('GRAF «112» grande', 'el consejo mínimo', '—', 'LLAMA AL 112'),
 150: ('PX pf2314410 callejón con bar de noche', 'vuelta al tipo de calle del principio', 'empuje lento', ''),
 151: ('GRAF pregunta final sobre el mismo plano', 'la pregunta a la audiencia', '—', '¿TE HABRÍAS METIDO?'),
 152: ('PANTALLA FINAL con clip real px63973 de fondo', 'siguiente expediente', '—', 'SIGUIENTE EXPEDIENTE'),
}
# ---- segundo plano MOTIVADO de las frases de más de 4,6 s (regla: ningún plano quieto > 4 s)
P2 = {3: 'PX pf2314410 callejón con bar abierto de noche (la «calle de bares»)', 13: 'PX pf1944039 farola con cámara de vigilancia',
      14: 'PX pf2847442 cámara de poste', 18: 'farolillo, detalle de la llama (leitmotiv «se quedó»)', 19: 'PX pf4565916 periódico doblado, titular ilegible',
      21: 'CC★5 Gran Vía 03 (si no llega: PX pf1049389 Ciutat de les Arts)', 30: 'pasillo de prisión, otro encuadre (puerta de celda)', 32: 'PX pf719066 mazo y libro',
      40: 'PX px63974 calle de noche con gente lejos (clip)', 46: 'PX pf3833039 rascacielos de la City al atardecer', 49: 'PX pf661294 el Shard y el Támesis',
      50: 'PX pf5758893 calle de Londres de noche', 54: 'mismo clip, detalle de las ruedas', 59: 'CC★10 flores en el Puente de Londres (si no llega: PX pf4587034 rosas y vela)',
      62: 'PX pf7965770 Londres desde lo alto', 74: 'PX pf2813139 pasillo con luz al fondo', 96: 'CC★19 Austin Street, Forest Hills, SIN rótulo (si no llega: PX pf4754135)',
      97: 'PX pf1853667 pila de periódicos', 100: 'PX pf1248088 máquina de escribir (se escribe el estudio)', 102: 'intercomunicador, detalle de la rejilla',
      103: 'GRAF una sola silueta encendida (solo: se ayuda)', 114: 'PX pf2098351 calle de ladrillo de Nueva York', 115: 'PX pf7665799 esquina de Nueva York',
      117: 'PX pf4753837 cámara en una esquina (la calle vista por cámaras)', 119: 'PX pf1944039 farola con cámara', 123: 'PX pf4013231 Ciudad del Cabo, calle del centro',
      135: 'PX pf2847442 cámara de poste', 137: 'PX pf1853667 pila de periódicos', 140: 'PX pf3265966 València de noche', 142: 'farolillo, detalle de la llama (leitmotiv)',
      144: 'PX pf719066 mazo y libro', 150: 'PX pf789626 calle nocturna'}
LEITMOTIV = {'pf2754908': 'la silueta del que se mete (frases 5, 27 y 78)', 'px31215': 'secuencia continua del monopatín (54-56)', 'pf6843880': 'el farolillo encendido: «se quedó» / «no estuvo solo» (18 y 142)',
             'tres carpetas': 'los tres expedientes (9, 65, 91 y 131)', '«38»': 'la cifra del mito (15, 98 y 109)'}
# ---- sonido por frase: (familia o foley, motivo). «seco» = sin SFX. La música va por capítulo.
S = {
 0: ('foley:papel', 'aparece la página'), 1: ('impacto', 'negro'), 2: ('whoosh', 'zoom de mapa'), 3: ('foley:viento', 'calle de madrugada'), 4: ('seco', ''),
 5: ('seco', ''), 6: ('foley:sello', 'lacre de la ficha'), 7: ('seco', ''), 8: ('riser→impacto', 'revelación'), 9: ('foley:sello', 'tres carpetas, tres sellos'),
 10: ('whoosh', 'mapa'), 11: ('foley:rueda', 'monopatín'), 12: ('seco', ''), 13: ('foley:obturador', 'cámara'), 14: ('seco', ''), 15: ('foley:papel', 'rasgado'),
 16: ('seco', ''), 17: ('foley:maquina', 'normas tecleadas'), 18: ('seco', ''), 19: ('foley:papel', 'periódicos'), 20: ('foley:maquina', 'ficha'), 21: ('seco', ''),
 22: ('whoosh', 'zoom de mapa'), 23: ('seco', ''), 24: ('seco', ''), 25: ('foley:teletipo', 'contador'), 26: ('foley:sello', 'lacre «MEDIAR»'), 27: ('impacto', 'texto'),
 28: ('riser→impacto', 'negro'), 29: ('seco', 'silencio'), 30: ('foley:puerta', 'prisión'), 31: ('foley:maquina', 'cargos'), 32: ('impacto', 'texto'), 33: ('seco', ''),
 34: ('foley:papel', 'documento'), 35: ('seco', ''), 36: ('foley:pluma', 'subrayado'), 37: ('foley:pluma', 'subrayado'), 38: ('braam', 'SE QUEDÓ'), 39: ('seco', ''),
 40: ('seco', ''), 41: ('foley:pluma', 'nota de margen'), 42: ('foley:maquina', 'pregunta'), 43: ('whoosh', 'mapa'), 44: ('reverse→impacto', 'cartela II'),
 45: ('foley:sello', 'ficha'), 46: ('seco', ''), 47: ('foley:rueda', 'patinar'), 48: ('seco', ''), 49: ('foley:sirena', 'atentado, lejana'), 50: ('seco', ''),
 51: ('foley:teletipo', 'contador'), 52: ('seco', ''), 53: ('foley:papel', 'ficha'), 54: ('seco', ''), 55: ('whoosh', 'punch-in'), 56: ('impacto', 'texto'),
 57: ('riser→braam', 'revelación'), 58: ('seco', ''), 59: ('seco', ''), 60: ('foley:papel', 'BOE'), 61: ('foley:pluma', 'subrayado'), 62: ('seco', ''),
 63: ('whoosh', 'mapa'), 64: ('foley:papel', 'ficha'), 65: ('seco', ''), 66: ('foley:pluma', 'tachones'), 67: ('seco', ''), 68: ('foley:reloj', 'segundos'),
 69: ('foley:pluma', 'cronología'), 70: ('seco', ''), 71: ('seco', ''), 72: ('whoosh', 'punch-in'), 73: ('foley:monitor', 'hospital'), 74: ('impacto', 'texto'),
 75: ('reverse→impacto', 'cartela III + mapa'), 76: ('foley:sello', 'ficha'), 77: ('seco', ''), 78: ('whoosh', 'punch-in'), 79: ('riser→impacto', 'EN COMA'),
 80: ('seco', ''), 81: ('foley:papel', 'ficha'), 82: ('foley:puerta', 'prisión'), 83: ('impacto', 'SE TUERCE'), 84: ('seco', ''), 85: ('foley:maquina', 'consta'),
 86: ('seco', ''), 87: ('seco', ''), 88: ('seco', ''), 89: ('seco', ''), 90: ('riser→braam', 'revelación'), 91: ('foley:sello', 'carpetas'),
 92: ('seco', ''), 93: ('impacto', 'pregunta'), 94: ('impacto', 'texto'), 95: ('reverse→impacto', 'cartela IV'), 96: ('seco', ''), 97: ('foley:papel', 'periódico'),
 98: ('foley:teletipo', 'contador'), 99: ('seco', ''), 100: ('seco', ''), 101: ('foley:sello', 'ficha'), 102: ('foley:obturador', 'intercomunicador'), 103: ('seco', ''),
 104: ('seco', ''), 105: ('foley:pluma', 'curva'), 106: ('seco', ''), 107: ('whoosh', 'punch-in'), 108: ('riser→braam', 'EL GIRO (+ silencio 1 s)'),
 109: ('impacto', 'tachón'), 110: ('foley:maquina', 'revisión'), 111: ('seco', ''), 112: ('foley:papel', 'periódico'), 113: ('seco', ''), 114: ('seco', ''),
 115: ('impacto', 'UNO GRITÓ'), 116: ('foley:papel', 'rotura'), 117: ('foley:pluma', 'nota de margen'), 118: ('foley:sello', 'ficha'), 119: ('foley:obturador', 'cámaras'),
 120: ('foley:teletipo', 'contador'), 121: ('whoosh', 'mapa + tres cortes en seco'), 122: ('seco', ''), 123: ('seco', ''), 124: ('foley:cristal', 'siluetas (tras silencio 0,8 s)'),
 125: ('seco', ''), 126: ('seco', ''), 127: ('foley:papel', 'tarjetas'), 128: ('whoosh', 'punch-in'), 129: ('foley:pluma', 'curva'), 130: ('seco', ''),
 131: ('foley:sello', 'sello'), 132: ('seco', ''), 133: ('foley:maquina', 'ficha'), 134: ('seco', ''), 135: ('whoosh', 'punch-in'), 136: ('riser→braam', 'revelación'),
 137: ('reverse→impacto', 'cartela V'), 138: ('impacto', 'texto'), 139: ('seco', ''), 140: ('seco', ''), 141: ('seco', ''), 142: ('impacto', 'NO ESTUVO SOLO (tras silencio 1 s)'),
 143: ('foley:maquina', 'ficha'), 144: ('seco', ''), 145: ('foley:pluma', 'subrayado'), 146: ('seco', ''), 147: ('seco', ''), 148: ('foley:cristal', 'siluetas'),
 149: ('impacto', '112'), 150: ('seco', ''), 151: ('braam', 'pregunta final'), 152: ('foley:papel', 'pantalla final'),
}
TEMA = {'GANCHO': 'prólogo (cuerdas graves + dron + latido sordo)', 'I · LA MADRUGADA': 'tensión (cuerdas, dron, latido a 62)', 'II · EL MONOPATÍN': 'relato (cuerdas + piano grave)',
        'III · EL PROFESOR': 'juicio (cuerdas, piano lento, dron)', 'IV · EL MITO DE LOS 38': 'misterio (dron + caja de música) → variación «revelación» desde «La historia de los 38»',
        'V · EL PRECIO': 'duelo (cuerdas suaves + piano)'}

if __name__ == '__main__':
    falta = [i for i in range(len(L.fs)) if i not in V or i not in S]
    assert not falta, falta
    gen = [i for i, v in V.items() if v[0].startswith('PX') and any(w in v[1] for w in ('relleno', 'genérico'))]
    h = ['# PILOTO · FASE 3 · Guion visual plano a plano (D-ESTUDIO-062) · «Murió por defender a una desconocida»',
         'Canal: Historias Prohibidas | 27/12/2026 | Para aprobar por Operaciones. Ningún render completo hasta aprobar las fases 3 y 4.',
         'Regla: CADA plano está motivado por su frase («qué enseña y por qué»). Sin genéricos ni fichas de relleno. Sin rótulos de fuente por plano '
         '(regla de créditos): en pantalla solo «RECREACIÓN» si la hubiera y la fuente de los DOCUMENTOS citados (BOE, valencia.es) y «© OpenStreetMap contributors» '
         'sobre el mapa de calle. Créditos de imagen: CREDITOS_IMAGEN.txt y rótulo final de 4 s.',
         'Códigos: **DOC** captura de documento oficial · **OSM** mapa de calle real · **CC★n** foto de Commons de la lista de Drive (licencia confirmada; '
         'entre paréntesis la alternativa si Christian no la sube) · **PX** Pixabay revisado (lugar u objeto CONCRETO que se nombra) · **FICHA** hoja del expediente con texto literal · '
         '**GRAF** gráfico propio · **NE** mapa Natural Earth · **NEGRO**.', '',
         '## Qué cambia respecto a las v1-v3',
         'Las versiones anteriores elegían el fondo por «tema» desde un banco: muchas frases acababan con un plano que no enseñaba lo que decía la voz '
         '(una persiana, un mercado de fruta, una tormenta). Aquí cada frase tiene su plano elegido a mano y el porqué editorial al lado. Si no hay imagen '
         'real que lo explique, va un documento, un mapa exacto o un gráfico propio que sí lo explica; nunca un plano cualquiera.', '',
         '## Reglas de este guion visual',
         '1. Cada plano responde a «¿qué aprende el espectador al verlo?».',
         '2. Un mismo recurso no se repite antes de 2 min, salvo los leitmotivs intencionados: ' + '; '.join(f'{k}: {v}' for k, v in LEITMOTIV.items()) + '.',
         '3. Las frases de más de 4,6 s llevan un 2.º plano, también motivado.',
         '4. El texto en pantalla es una idea corta (≤5 palabras) y no repite la voz palabra por palabra.',
         '5. Nunca caras ni datos de la víctima, de la camarera ni de los investigados; sin recrear la agresión.',
         '6. Créditos: nada de rótulos de fuente por plano; solo la fuente del documento citado y «© OpenStreetMap contributors» sobre el mapa de calle.', '',
         '## Si NO llegan las fotos de Commons',
         'Cada CC★ lleva su alternativa entre paréntesis. Sin ellas, el vídeo pierde el lugar exacto en 9 planos (esquina de Joaquín Costa, Cánovas, Policía Local, '
         'flores del 7 de junio, memorial, Majadahonda y Kew Gardens): se sustituyen por OSM (mapa del lugar exacto), un documento o la foto de Pixabay del mismo '
         'tipo de lugar sin rótulo de lugar exacto.', '',
         '| t | frase | plano | qué enseña y por qué | movimiento | texto |', '|---|---|---|---|---|---|']
    marcas = {round(m[1], 1): m for m in L.marcas}
    filas = []
    for i, fr in enumerate(L.fs):
        for m in L.marcas:
            if abs(m[1] + m[2] - fr['ini']) < 0.35 or (m[0] == 'S' and abs(m[1] + m[2] + 0.3 - fr['ini']) < 0.35):
                etq = {'C': f'CARTELA {m[3]} (corte seco de música, 0,6 s de silencio, golpe y tema nuevo)', 'L': 'LOGO: sello de lacre 3D con el avatar', 'S': f'SILENCIO {m[2]:.1f} s antes de la revelación'}[m[0]]
                filas.append(f"| {mmss(m[1])} | — | {etq} | — | — | — |")
        r, q, mv, tx = V[i]
        if i and fr['acto'] != L.fs[i - 1]['acto'] or i == 0:
            filas += ['', f"## {fr['acto']}", '', '| t | frase | plano | qué enseña y por qué | movimiento | texto |', '|---|---|---|---|---|---|']
        p2 = f"<br>**+ 2.º plano:** {P2[i]}" if i in P2 else ''
        filas.append(f"| {mmss(fr['ini'])} | {fr['texto']} | {r}{p2} | {q} | {mv} | {tx} |")
    import re as _re
    vistos = {}; avisos = []
    for i, fr in enumerate(L.fs):
        for rr in [V[i][0], P2.get(i, '')]:
            for idp in _re.findall(r'\b(p[fx]\d+)', rr):
                if idp in vistos and fr['ini'] - vistos[idp] < 120 and idp not in LEITMOTIV and 'mismo' not in rr:
                    avisos.append(f'{idp} a {fr["ini"] - vistos[idp]:.0f} s (frase {i})')
                vistos[idp] = fr['ini']
    def tipo(i):
        r = V[i][0]
        return 'NEGRO' if r.startswith('NEGRO') or r.startswith('(el mismo negro') else ('FICHA' if r.startswith('FICHA') or r.startswith('(misma ficha') else 'OTRO')
    pegadas = [i for i in range(1, len(L.fs)) if tipo(i) != 'OTRO' and tipo(i - 1) != 'OTRO' and not (tipo(i) == tipo(i - 1) and V[i][0].startswith('('))]
    nneg = sum(1 for i in V if V[i][0].startswith('NEGRO')); nfi = sum(1 for i in V if V[i][0].startswith('FICHA'))
    filas += ['', f'**Negros:** {nneg} (reservados para 4 golpes de verdad). **Fichas:** {nfi}, en cuatro formas (documento en la mesa, tarjeta de expediente, recorte de prensa, hoja tecleada). **Ficha o negro pegados a otra ficha o negro:** {pegadas or "ninguno"}.']
    h = h[:-2] + filas + ['', f"**Repeticiones de un mismo recurso a menos de 2 min (fuera de los leitmotivs):** {', '.join(avisos) or 'ninguna'}."]
    tipos = {}; prev = 'NEGRO'
    for i in sorted(V):
        r = V[i][0]; k = r.split()[0]
        k = 'CC' if k.startswith('CC★') else ('FICHA' if k == 'NOTA' else ('GRAF' if k == 'PANTALLA' else k))
        if k.startswith('('):
            k = prev                                     # «misma ficha/curva»: sigue el plano anterior
        tipos[k] = tipos.get(k, 0) + 1; prev = k
    real = sum(v for k, v in tipos.items() if k in ('DOC', 'OSM', 'CC', 'PX'))
    h += ['', f"**Recuento por frase:** {tipos}. Real (DOC, OSM, CC, PX motivado): {real} de {len(V)} frases ({100 * real / len(V):.0f} %).",
          '', '## Revisión de la fase (norma de Christian)',
          '- ¿Es profesional? Sí, cada plano tiene un porqué escrito; las fotos de Pixabay solo cuando enseñan el lugar o el objeto que se nombra (Borough Market, prisión, intercomunicador, cámaras…).',
          '- ¿Lo harían así los grandes? Sí en método (documento real con foco, mapa exacto, gráfico propio con datos). A medias en material: sin las fotos de Commons, 9 planos usan su alternativa.',
          '- ¿Capta, engancha y retiene? Sí: la noticia real abre el vídeo, y cada bloque cierra con pregunta o giro.',
          '- Pendiente: las 10 fotos ★ de Commons (Christian, carpeta de Drive). Si no llegan, se usan las alternativas indicadas, nunca un genérico.']
    open(os.path.join(AQ, '..', 'PILOTO_08_FASE3_GUION_VISUAL.md'), 'w').write('\n'.join(h) + '\n')
    # ---- fase 4
    s = ['# PILOTO · FASE 4 · Guion sonoro plano a plano (D-ESTUDIO-062) · «Murió por defender a una desconocida»',
         'Canal: Historias Prohibidas | 27/12/2026 | Para aprobar por Operaciones.',
         'Banco: ESTUDIO/herramientas/video/montaje/sfx_banco_hp.py (86 SFX propios, 6 familias) hasta que exista ESTUDIO/SFX_BANCO compartido; entonces se migra. '
         'Regla de variedad: el mismo archivo nunca antes de 90 s ni más de 3 veces; ≥50 % de cortes en seco; foley motivado; un tema por capítulo. '
         'El archivo concreto de cada SFX lo asigna la agenda (sfx_banco_hp.Agenda) y queda en la auditoría.', '',
         '## Música por capítulo'] + [f'- **{k}**: {v}' for k, v in TEMA.items()] + \
        ['- En cada cartela: la música se corta en seco, 0,6 s de silencio, golpe y entra el tema nuevo. En cada silencio marcado, la música cae a 0.', '',
         '| t | frase | SFX (familia) | motivo |', '|---|---|---|---|']
    secos = 0
    import sfx_banco_hp as SB
    ag = SB.Agenda(SB.Banco(os.path.join(AQ, '..', 'MONTAJE', 'sfx')))
    s[-2:] = ['| t | frase | SFX (familia) | archivo del banco (agenda) | motivo |', '|---|---|---|---|---|']
    for i, fr in enumerate(L.fs):
        fam, mot = S[i]; secos += fam == 'seco'; t = fr['ini']; arch = []
        if fam != 'seco':
            for k, f in enumerate(fam.split('→')):
                tt = t - 1.1 if (f == 'riser' or f == 'reverse') else t + (0.15 if k else 0)
                n = ag.poner(f, tt, 0.8, mot); arch.append(n or 'SECO (sin variante libre)')
        s.append(f"| {mmss(t)} | {fr['texto'][:70]}{'…' if len(fr['texto']) > 70 else ''} | {fam} | {' → '.join(arch) or '—'} | {mot} |")
    mal = ag.auditoria(os.path.join(AQ, 'AUDITORIA_SFX_FASE4.md')); ag.eventos_csv(os.path.join(AQ, 'eventos_sfx_fase4.csv'))
    s += ['', f'**Frases en seco:** {secos} de {len(S)} ({100 * secos / len(S):.0f} %). Los cortes de plano internos van todos en seco salvo los punch-ins.',
          f'Auditoría de este guion (archivo por archivo, con marcas de tiempo): PILOTO/AUDITORIA_SFX_FASE4.md · incumplimientos: {mal} · SFX distintos: {len(ag.usos)}. En el montaje se regenera (AUDITORIA_SFX.md) con los punch-ins y el foley de los rótulos.', '',
          '## Revisión de la fase',
          '- ¿Profesional? Sí: cada sonido sale de algo que se ve (sello, pluma, máquina, teletipo, rueda, sirena, monitor, puerta) o marca una revelación (riser→impacto/braam).',
          '- ¿Lo harían así los grandes? Sí: un tema por capítulo, silencio antes de revelar, mayoría de cortes en seco.',
          '- ¿Retiene? Sí: el oído recibe algo nuevo en cada bloque y nunca el mismo efecto dos veces seguidas.']
    open(os.path.join(AQ, '..', 'PILOTO_09_FASE4_GUION_SONORO.md'), 'w').write('\n'.join(s) + '\n')
    print('fase 3:', len(V), 'frases ·', tipos, '· fase 4: en seco', secos)
