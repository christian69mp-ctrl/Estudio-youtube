# Panel de espectadores simulado · segunda tanda (6 vídeos) · 28/12/2026
Canal: Estudio | Proyecto: prueba del clic de la segunda tanda (D-ESTUDIO-075) | Fase: revisión antes de publicar

> **Todo este documento es [HIPÓTESIS] cualitativa.** Es un panel **simulado** por Claude: no hay personas reales, ni datos de YouTube Studio, ni CTR medido. Los porcentajes son el recuento de las respuestas simuladas de 100 perfiles, no una predicción del CTR real. No se ha usado vidIQ, ElevenLabs ni Gemini (D-ESTUDIO-080/081).

## 0. Resumen

| Vídeo | Clic (objetivo · general) | Sigue a los 30 s (objetivo) | Sigue al minuto (objetivo) | Veredicto | Tras correcciones (clic · 30 s · 60 s, objetivo) | Corrección n.º 1 |
|---|---|---|---|---|---|---|
| CM · Bolivia | 52 % · 16 % | 92 % | 69 % | **NO PASA** | 84 % · 95 % · 90,5 % → **sigue sin pasar** (clic) | Título con el personaje y la duda: «Fueron 30 a por el "Pablo Escobar de Goiás". ¿Para rescatarlo?» (+ reutilizar en el 0:33 la frase ya grabada «¿fueron a rescatarlo… o a callarlo?») |
| Aviación · Haneda | 60 % · 15 % | 89 % | 78 % | **NO PASA** | 87 % · 92 % · 92 % → **sigue sin pasar** (clic) | Hacer la miniatura A (A350 ardiendo de noche, render propio, sin librea) y usarla como principal; la B del esquema solo como prueba |
| HP · Jubany | 60 % · 18 % | 92 % | 83 % | **NO PASA** | 80 % · 94 % · 88 % → **sigue sin pasar** | Gancho 0:19: cambiar «Ese ADN señala algo muy concreto» por «Ese ADN no señala a un hombre. Señala a todos los hombres de una familia.» (sin grabar: coste 0) |
| Explica · aviones | 50 % · 21 % | 90 % | 80 % | **NO PASA** | 65 % · 92 % · 85 % → **sigue sin pasar** (clic, tema saturado) | Romper el «ya lo sé» en los 30 s: «Y si crees que ya sabes por qué… el culpable es un mapa de 1569 que se dibujó así a propósito.» (sin grabar) |
| Archivos · Shapira | 65 % · 20 % | 92 % | 85 % | **NO PASA** | 85 % · 94 % · 88 % → **sigue sin pasar** | Miniatura principal = la B (Moisés de Rembrandt + «1.000.000 LIBRAS»); la A de la tira, como prueba |
| Stickman · farmacia | 84 % · 56 % | 90 % | 90 % | **NO PASA** (por poco) | 92 % · 96 % · 96 % → **PASA** (si el título complementa y no repite) | «No te la vendía un camello» → «No te la vendía un traficante» + título que no repita «heroína» (sin grabar) |

**Lectura honesta:** con el criterio de Christian (>90 % en las tres métricas entre el público objetivo), **hoy no pasa ninguno**. Con las correcciones, solo Stickman llega a pasar. En los otros cinco el cuello de botella es el **clic**, no la retención: los ganchos ya retienen por encima del 85-90 % a quien entra.
- [INTERPRETACIÓN] Un 90 % de clic en el feed, frente a 12 competidores, es un listón que en este panel tampoco pasaría ninguno de los vídeos ganadores de cada tablero (Bright Side 28 M o TWP 3,6 M), porque parte del público objetivo **ya ha visto el tema** en ellos. No propongo cambiar el criterio: lo decide Christian. Pero conviene saber que, aplicado a la letra, bloquea los seis. La métrica medible que más se le acerca es la de D-077/078 (CTR ≥ 10 % a las 24 h).

### Las 3 objeciones más repetidas en los 6 vídeos
1. **«Esto ya lo he visto / ya sé la respuesta»** (CM: el vídeo de Latina de hace 2 semanas; Explica: Bright Side y GENIAL, este con el mismo título; Haneda: WSJ y Mentour; Jubany: TWP y la noticia del ADN; Stickman: «es Bayer»). El paquete vende el suceso, que ya conocen, y no **lo nuevo** que aporta cada vídeo (el informe de la JTSB, «¿rescate o eliminación?», lo que el ADN NO prueba, el mapa de 1569).
2. **«La imagen no me dice qué es» o «parece de stock o un videojuego»** (CM A3: un operador táctico que parece de airsoft, sin clínica; Haneda B: un esquema frío en un feed de bolas de fuego; Archivos A: a 246 px, la tira parece una costra marrón; Jubany: un jersey en una bolsa frente a seis caras).
3. **«Frase vaga, truco o tono que no es para mí»** («señala algo muy concreto», «te lo digo al final» cuando el espectador ya sabe la respuesta, risitas y «saluda» en Explica para los adultos) y **vocabulario de España que en América confunde**: «camello» (en México y Colombia es «trabajo»), «jersey» (en México, camiseta de fútbol).

---

## 1. Método

- **Panel:** 100 perfiles en 20 segmentos de 5 (§2). Edades de 13 a 65; España 41, México 14, Argentina 15, Colombia 15 y EE. UU. hispano 15 (por ciudad de residencia). Hay fans de cada tema, escépticos, gente que nunca ve ese tema y quien mira el móvil a las 23:00 con prisa.
- **Situación simulada:** cada perfil ve la miniatura a tamaño de móvil (~246 px) y el título **dentro del tablero de competencia de su tema** (`ESTUDIO/REFERENCIAS_TANDA2/*.jpg`, 12 vídeos), en inicio o en sugeridos.
  - **Clic** = elegiría este vídeo y no otro del tablero.
  - **30 s y 60 s** = de quienes entran, cuántos siguen, juzgado sobre el texto real del gancho (voz grabada o guion) y lo que se ve.
- **Público objetivo** de cada canal = los segmentos que forman su audiencia (indicados en cada vídeo). **General** = los 100.
- **Material revisado** (versiones del 28/12):
  - **CM:** título y A3/B2 de la ficha, `frases_tiempos_v4.json` y `v5` (0-60 s iguales en texto) y `COMPARACION_MOVIL_v3.png`.
  - **Aviación:** FICHA, `AUDIO/tiempos_voz_texto.json` (grabado), `MINIATURAS/B_5_NO_SE_ABRIAN.jpg` y CONTROL_BPLUS. **La miniatura A no existe todavía.**
  - **HP:** FICHA (T1 y la miniatura A **descrita**, sin generar) y GUION.md (sin grabar).
  - **Explica:** FICHA, `AUDIO/bloques.json` (sin grabar) y `MINIATURAS/A_recto_grafico.jpg` / `COMPARATIVA_movil.jpg`.
  - **Archivos:** 02_FICHA, PUBLICACION (título vigente), `SUBTITULOS_es.srt` (v4, grabado salvo 3 frases) y `miniaturas/`.
  - **Stickman:** miniatura A y gancho según el encargo. **[PENDIENTE] El título no consta en este repositorio:** `Stickman_farmacia.md` solo trae la tabla de la competencia. Lo he valorado como si el título no repitiera la miniatura.
- **Límites:** es un juicio de Claude, no una medición. El tamaño de los segmentos (5) da saltos de 20 puntos por segmento. Los porcentajes de 30 s y 60 s se calculan sobre quienes hacen clic, que en algunos vídeos son pocos. Sirve para **ordenar arreglos**, no para prometer resultados (CLAUDE.md §1).

## 2. Los 100 perfiles (20 segmentos)

**S01 · Adolescentes de España, curiosidades (13-17)** · móvil y TikTok, tarde-noche, ven ¿Y si? y Bright Side, poca paciencia, con subtítulos.
1. Lucía, 16, Sevilla, 1.º de Bachillerato, va a volar a Londres. 2. Izan, 14, Getafe, Minecraft y curiosidades. 3. Carla, 15, Zaragoza, Shorts de «datos random». 4. Hugo, 17, Vigo, ve a Eze Martínez. 5. Nerea, 13, Murcia, móvil de su madre a las 21:00.

**S02 · Adolescentes de América (13-17)** · móvil, gaming y curiosidades.
6. Santiago, 15, Monterrey. 7. Valentina, 16, Córdoba (AR). 8. Mateo, 14, Cali. 9. Ximena, 17, Puebla. 10. Brian, 16, Houston, bilingüe, ve en inglés y en español.

**S03 · Jóvenes de España (18-25), móvil a las 23:00 con prisa** · clips de The Wild Project, Twitch, narcos y «cosas locas», a 1,5x; si en 10 s no pasa nada, se van.
11. Dani, 19, Vallecas, FP de electricidad. 12. Aitana, 22, Valencia, estudiante de Enfermería. 13. Rubén, 24, Málaga, camarero. 14. Paula, 20, Barcelona, ve TWP entero. 15. Álex, 25, Bilbao, repartidor.

**S04 · Jóvenes de América (18-29), noticias de narcos y de policía** · móvil con datos, de noche al terminar de trabajar.
16. Kevin, 24, Ciudad de México, repartidor de app (ya vio el asalto en Latina). 17. Jhon, 27, Medellín, guardia de seguridad. 18. Luciano, 22, Rosario, estudiante. 19. Daniela, 26, Guadalajara, cajera. 20. Jesús, 29, Phoenix, construcción.

**S05 · True crime de España (25-45)** · podcasts (Crims, Animales Humanos), TWP, conocen los casos.
21. Sergio, 33, Sabadell, programador (el caso Jubany es «de su ciudad»). 22. Laura, 34, Madrid, oye pódcast en el metro. 23. Marina, 29, Granada. 24. Iván, 41, Oviedo. 25. Noelia, 37, Tarragona, ve Martha Caballero.

**S06 · True crime de América (25-45)** · Martha Caballero, Relatos de la Noche; no conocen los casos españoles.
26. Valeria, 27, Guadalajara, enfermera de noche. 27. Andrea, 35, Bogotá. 28. Sofía, 31, Buenos Aires. 29. Marisol, 44, Los Ángeles. 30. Camilo, 38, Barranquilla.

**S07 · Fans de aviación (20-60)** · Mentour, VASAviation, Aero Curiosidades, Mayday; saben más que el narrador.
31. Andrés, 45, Medellín, ingeniero de mantenimiento aeronáutico. 32. Javi, 22, Madrid, estudiante de TCP. 33. Ricardo, 58, Miami, piloto retirado. 34. Florencia, 30, Ezeiza, despachante. 35. Toni, 40, Palma, spotter.

**S08 · Pasajeros frecuentes o con miedo a volar (28-55)** · no siguen aviación; vuelan por trabajo o por familia.
36. Marta, 34, Bilbao, vuela 2-3 veces al año. 37. Gabriela, 42, CDMX, consultora. 38. Pablo, 50, Barcelona, miedo a volar. 39. Lorena, 28, Bogotá. 40. Héctor, 55, Chicago, viaja a México cada Navidad.

**S09 · Divulgación de ciencia y geografía (22-45)** · QuantumFracture, Un Mundo Inmenso, CdeCiencia; buscan rigor.
41. Andrés, 34, Zaragoza, ingeniero. 42. Julia, 27, Madrid, estudiante de Geografía. 43. Martín, 39, Mendoza, profesor. 44. Diego, 31, Austin, desarrollador. 45. Catalina, 25, Medellín, estudiante de Física.

**S10 · Profesionales escépticos (35-60)** · odian el clickbait y los errores, comentan si hay un fallo, ven en la tele o en el PC.
46. Marta, 38, Valencia, profesora de Geografía e Historia. 47. Isabel, 55, Madrid, farmacéutica. 48. Fernando, 60, Buenos Aires, abogado. 49. Rocío, 47, Querétaro, periodista. 50. Alberto, 52, Bogotá, médico.

**S11 · Documentales largos de historia (45-65)** · Smart TV o móvil en el descanso, pacientes; no soportan los gritos.
51. Joaquín, 52, Rosario, camionero. 52. Manuel, 61, Sevilla, prejubilado. 53. Ramón, 48, Guadalajara, taxista. 54. Elena, 57, Valladolid, ve La 2. 55. Óscar, 64, San Antonio (TX).

**S12 · Católicos practicantes (50-65)** · tablet por la tarde, misa en directo, Sábana Santa y Fátima.
56. Rosa, 63, Burgos. 57. Guadalupe, 58, León (MX). 58. Mercedes, 65, Salamanca. 59. Jorge, 55, Tucumán, catequista. 60. Teresa, 52, Miami.

**S13 · Evangélicos y estudio bíblico (30-60)** · predicaciones, «manuscritos», arqueología bíblica.
61. Samuel, 41, Bogotá, pastor. 62. Rut, 36, Los Ángeles. 63. Esteban, 48, Monterrey. 64. Noemí, 33, Fuenlabrada. 65. Daniel, 57, Córdoba (AR).

**S14 · Misterio, arqueología y falsificaciones (20-40)** · Voynich, «enigmas», Gnostic Informant; les encanta juzgar.
66. Adrián, 22, Alicante, estudiante. 67. Mariana, 29, CDMX, ilustradora. 68. Nico, 35, La Plata. 69. Laura, 31, Pereira. 70. Kevin, 26, Dallas.

**S15 · Ateos y escépticos de la religión (20-45)** · buscan el «es falso».
71. Pol, 28, Girona. 72. Ana, 39, Montevideo, residente en Madrid. 73. Tomás, 24, Buenos Aires. 74. Felipe, 33, Bogotá. 75. Diana, 44, Nueva York.

**S16 · Fans de narcos y crimen organizado (25-50)** · MilitarMente, InSight Crime, series de narcos.
76. Wilson, 34, Cúcuta. 77. Raúl, 45, Culiacán. 78. Javier, 38, Algeciras, sabe del Estrecho. 79. Bruno, 29, Buenos Aires. 80. Hugo, 41, Arlington (VA), boliviano de Santa Cruz que vive en EE. UU.

**S17 · Ajenos: estilo de vida y diseño (22-35)** · nunca ven crimen ni religión; vlogs, viajes y diseño.
81. Camila, 30, CDMX, diseñadora. 82. Irene, 27, Madrid, *community manager*. 83. Julieta, 32, Buenos Aires. 84. María José, 25, Bogotá. 85. Stephanie, 34, San Diego.

**S18 · Ajenos: fútbol y gaming (18-35)** · resúmenes de fútbol y gameplays; YouTube de fondo.
86. Jorge, 21, Sevilla. 87. Emiliano, 19, Tijuana. 88. Facundo, 27, Mar del Plata. 89. Andrés Felipe, 23, Bucaramanga. 90. Chris, 30, Miami.

**S19 · Mayores de España (60-65), sucesos de la tele** · tablet o TV; recuerdan los casos de los informativos.
91. Pilar, 62, Zaragoza. 92. Antonio, 65, Badajoz. 93. Carmen, 61, Logroño. 94. José Luis, 64, Getafe. 95. Maribel, 60, Cuenca.

**S20 · Salud y farmacia (20-55)** · estudiantes y profesionales; historia de la medicina.
96. Lucía, 23, Salamanca, estudiante de Farmacia. 97. Paola, 35, Bogotá, auxiliar de farmacia. 98. Martín, 44, Rosario, médico de guardia. 99. Itziar, 50, San Sebastián, enfermera. 100. Ricardo, 29, Houston, técnico de laboratorio.

---
## 3. Vídeo por vídeo
Tablas: personas de cada segmento (de 5) que hacen clic, siguen a los 30 s y siguen al minuto. «Tras corr.» = clic/30 s/60 s estimados en los segmentos objetivo después de aplicar todas las correcciones de la lista.

### 3.1 Código Mafia · asalto a la clínica (Bolivia)
**Paquete visto:**
- Título: «Un COMANDO asalta una clínica para liberar a un narco».
- Miniatura A3: un operador con fusil a contraluz azul y rojo, con «7 CONTRA 30».
- La B2 es un monitor con «¿RESCATE?».
- Va junto a Latina (684 K), MIRROR (381 K) y DNews (306 K), las tres con el **CCTV real de la escalera**.
- Voz **grabada** (v5).

**Objetivo:** S03, S04, S06, S11 y S16 (25 personas).

| Seg. | S01 | S02 | S03 | S04 | S05 | S06 | S07 | S08 | S09 | S10 | S11 | S12 | S13 | S14 | S15 | S16 | S17 | S18 | S19 | S20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| clic | 0 | 1 | 2 | 3 | 0 | 1 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 1 | 0 | 4 | 0 | 1 | 0 | 0 |
| 30 s | 0 | 1 | 2 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 1 | 0 | 4 | 0 | 1 | 0 | 0 |
| 60 s | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| tras corr. (obj.) | · | · | 4/4/4 | 5/5/4 | · | 3/3/3 | · | · | · | · | 4/4/4 | · | · | · | · | 5/4/4 | · | · | · | · |

**Resultado:** clic 52 % objetivo / 16 % general · 30 s 92 % · 60 s 69 % → **NO PASA**.

**Qué dicen:**
- Kevin (S04, CDMX), que ya vio a Latina: «Es lo mismo que vi hace dos semanas, pero sin las cámaras».
- Dani (S03, 23:00): «Parece un *airsoft* o un Call of Duty. ¿Dónde está la clínica?».
- Hugo (S16, boliviano de Santa Cruz que vive en Virginia): entra por su ciudad. Aguanta porque la hora y la clínica son correctas, pero la foto de stock le chirría.
- Joaquín (S11) y los fans de narcos de S16 entran por «PCC» y siguen.

**Dónde se van:**
- En el 0:40-1:10, «Entre veintiséis y treinta y dos… siete policías…». Para quien ya vio la noticia, es repetir lo sabido.
- El primer dato nuevo llega en el 1:40 («Es a por quién iban») y en el 2:01 («La prensa le llama el Pablo Escobar de Goiás»).

**Las 3 objeciones:**
1. Ya lo vi en las noticias: el título cuenta el suceso, no lo nuevo.
2. La imagen no es de una clínica y parece de stock o de videojuego. Encima, el hombre parece un policía, así que ¿quiénes son los 7?
3. En el minuto 1, las cifras repiten la nota de prensa.

**Correcciones, por orden de impacto:**
1. **Título con el personaje y la duda** (texto; coste 0). Propuesta: «Fueron 30 a por el "Pablo Escobar de Goiás". ¿Para rescatarlo?» (56 caracteres).
   - Es el apodo de la prensa (Correo del Sur) y la hipótesis del ministro, siempre como pregunta.
   - Es lo que la auditoría del 28/12 llama «personaje con contradicción».
   - **Sube:** S03 y S04 (+2 cada uno), S06 (+2) y S16 (+1).
2. **Reutilizar audio ya grabado** (montaje; 0 créditos). El fragmento «¿fueron a rescatarlo… o a callarlo?» (de la frase N4, v5 t = 695,2 s) va en el 0:31, justo después de «Por qué ese hombre vale tanto». Así, quien ya sabe el suceso recibe en el segundo 31 la pregunta que ningún informativo contestó.
   - **Sube los 60 s.** Lo que más se pierde al minuto es «esto ya lo sé».
3. **Miniatura A:** cambiar el operador por una **recreación de siluetas armadas en la escalera o el pasillo de una clínica de noche**: el patrón de los tres ganadores, con «RECREACIÓN» dentro del vídeo. Se mantiene «7 CONTRA 30», con el 7 en azul (policía) y el 30 en rojo, para que se lea quién es quién.
4. **0:40-1:10:** mostrar las tres cifras en un solo rótulo de 2 s (ya está previsto) y adelantar al 1:05 un rótulo «¿A POR QUIÉN?» que anuncie el giro del 1:40. Es solo imagen; no toca la voz.

**Estimación tras corregir:** clic 84 % · 30 s 95 % · 60 s 90,5 % (objetivo) → **sigue sin pasar en clic**.
- [INTERPRETACIÓN] Parte del público objetivo seguirá eligiendo el vídeo con el CCTV real, que no podemos usar.

### 3.2 Jager Aviación · Haneda JAL 516
**Paquete visto:**
- Título: «379 personas, un avión en llamas y solo 3 puertas».
- **Solo existe la miniatura B** (esquema plano de 8 puertas, 5 con X roja, y «5 NO SE ABRÍAN»).
- La A (A350 ardiendo + «10 MINUTOS») está descrita en la FICHA, pero no hecha.
- En el tablero, los 12 son bolas de fuego reales.
- Voz **grabada**.

**Objetivo:** S07, S08 y S11 (15 personas).

| Seg. | S01 | S02 | S03 | S04 | S05 | S06 | S07 | S08 | S09 | S10 | S11 | S12 | S13 | S14 | S15 | S16 | S17 | S18 | S19 | S20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| clic | 0 | 0 | 1 | 0 | 0 | 0 | 4 | 2 | 2 | 1 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| 30 s | 0 | 0 | 1 | 0 | 0 | 0 | 4 | 1 | 2 | 1 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| 60 s | 0 | 0 | 1 | 0 | 0 | 0 | 3 | 1 | 2 | 1 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| tras corr. (obj.) | · | · | · | · | · | · | 5/5/5 | 4/3/3 | · | · | 4/4/4 | · | · | · | · | · | · | · | · | · |

**Resultado:** clic 60 % / 15 % · 30 s 89 % · 60 s 78 % → **NO PASA**.

**Qué dicen:**
- Andrés (S07, ingeniero aeronáutico): «"5 no se abrían": eso no lo sabía con detalle». En el 0:36 le engancha lo del «borrador del informe oficial… hace dos semanas». En el minuto 1-2, la torre y el C5 «ya me los contó Mentour».
- Pablo (S08, miedo a volar) se va en el 0:13-0:24: 42 niños, 8 bebés y puertas que no abren. Es demasiada angustia para él.
- Dani (S03), Lucía (S01) y Camila (S17): «Es una infografía. Los otros tienen el avión ardiendo».
- Marta (S10, escéptica) entra precisamente porque el esquema parece serio.

**Las 3 objeciones:**
1. La miniatura no tiene fuego en un tema donde todo el tablero lo tiene, así que parece un vídeo de clase.
2. El título y la B dicen lo mismo (3 puertas / 5 no se abrían): una sola promesa repetida.
3. Al minuto el vídeo se va a la torre y el C5, mientras quien entró por la evacuación tiene que esperar hasta el 6:50.

**Correcciones, por orden de impacto:**
1. **Hacer la miniatura A y usarla como principal:**
   - A350 ardiendo de noche, sin librea, con la rampa delantera desplegada, en **render propio** (three.js, ya existe la escena nocturna). Sin Gemini (D-080/081); si Christian la hace en su cuenta, es decisión suya.
   - Texto: «10 MINUTOS».
   - La B se queda como prueba A/B, con un resplandor naranja tras las X para que también «arda».
   - **Sube** S07, S08 y S11, y el público general (S01, S03 y S17).
2. **Puente al minuto con audio ya grabado** (montaje; 0 créditos). Después de «…empezar un poco antes. Con una frase por radio», insertar en pantalla un contador «EVACUACIÓN: 6:50» y la puerta L4 con «?». O bien adelantar al 0:45 la frase ya grabada «Pero al fondo del avión nadie sabe que delante ya se está evacuando.», si la mezcla lo permite. Promete lo que el espectador vino a ver.
3. **Primer fotograma = la miniatura A en movimiento**, no la textura de fuego de reserva (es el punto 4 de CONTROL_BPLUS).

**Estimación tras corregir:** clic 87 % · 30 s 92 % · 60 s 92 % (objetivo) → **sigue sin pasar en clic**.
- [INTERPRETACIÓN] Una parte de S07 ya ha visto Haneda varias veces. Lo único que les hace elegirnos es el informe de la JTSB, y hoy eso no aparece ni en el título ni en la miniatura.
- Si se quiere probar, el título T3 de la ficha («El avión ardía y nadie podía oír la orden de evacuar») es el único que vende lo nuevo. Va como prueba de las 48 h.

### 3.3 Historias Prohibidas · Helena Jubany
**Paquete visto:**
- Título T1: «25 años después, el JERSEY de Helena Jubany habla».
- Miniatura A **descrita, sin generar**: un jersey en una bolsa de pruebas con «¿QUÉ DICE?» y un círculo lacre.
- En el tablero, 10 de 12 llevan **la cara de Helena**; nosotros no usamos caras (regla del canal).
- Voz **sin grabar**.

**Objetivo:** S03, S05, S06 y S19 (20 personas).

| Seg. | S01 | S02 | S03 | S04 | S05 | S06 | S07 | S08 | S09 | S10 | S11 | S12 | S13 | S14 | S15 | S16 | S17 | S18 | S19 | S20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| clic | 1 | 0 | 2 | 0 | 4 | 3 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 3 | 1 |
| 30 s | 1 | 0 | 2 | 0 | 3 | 3 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 3 | 1 |
| 60 s | 1 | 0 | 1 | 0 | 3 | 3 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 3 | 1 |
| tras corr. (obj.) | · | · | 3/3/2 | · | 5/4/4 | 4/4/4 | · | · | · | · | · | · | · | · | · | · | · | · | 4/4/4 | · |

**Resultado:** clic 60 % / 18 % · 30 s 92 % · 60 s 83 % → **NO PASA**.

**Qué dicen:**
- Valeria (S06, Guadalajara) no conoce el caso, pero «25 años» y «habla» le abren la pregunta. Aun así, en México «jersey» suena a camiseta de fútbol: la imagen tiene que dejar claro que es un jersey de punto.
- Sergio (S05, Sabadell) ya conoce la noticia del ADN. En el 0:19, «Ese ADN señala algo muy concreto» le suena a relleno, y casi se va.
- Laura (S05): en el 0:46, el 2001 «ya lo oí con Carles Porta»; se queda por las notas («¿Quiénes somos? Te llamaremos», 1:06).
- Pilar (S19) recuerda el caso de la tele y entra.

**Las 3 objeciones:**
1. Frente a las caras, una bolsa con ropa no dice nada a 246 px.
2. «Señala algo muy concreto» es vago para quien conoce el caso.
3. Quien conoce el caso no encuentra la novedad en el título: no dice «juicio» ni «lo que no prueba».

**Correcciones, por orden de impacto:**
1. **Gancho, 0:19,5** (texto; coste 0, está sin grabar): «Ese ADN no señala a un hombre. Señala a todos los hombres de una familia. Y eso puede decidir el juicio.»
   - Cuenta qué tipo de prueba es (haplotipo Y, línea paterna, ya en la FICHA §4) **sin** decir a quién señala, así que el payoff del 52 % se mantiene (D-073).
   - [PENDIENTE] Que el chat de HP confirme la frase con la fuente F07.
2. **Miniatura A legible a 246 px:** jersey de punto claramente reconocible (cuello y manga visibles), una etiqueta roja «ADN» sobre la bolsa y el círculo lacre en la zona lateral inferior. Se mantiene «¿QUÉ DICE?».
3. **Título para quien conoce el caso**, como prueba de las 48 h y no como sustituto: T2 «Helena Jubany: lo que prueba su jersey (y lo que no)». Es el que mejor vende la novedad a S05.
4. **0:39-0:46:** la frase de presunción de inocencia se queda (obligatoria), pero en un rótulo sobre la imagen de Sabadell con la voz ya contando el otoño de 2001, para no frenar el ritmo.

**Estimación tras corregir:** clic 80 % · 30 s 94 % · 60 s 88 % (objetivo) → **sigue sin pasar**.
- [INTERPRETACIÓN] Sin la cara de la víctima, no veo cómo pasar del 80-85 % de clic frente a este tablero. Es el coste de una regla ética del canal que no propongo cambiar.

### 3.4 Jager Explica · por qué los aviones no vuelan en línea recta
**Paquete visto:**
- Título T1: «Por qué los aviones no vuelan en línea recta (y tu mapa te miente)», de 66 caracteres. En el móvil se corta en «…(y tu mapa…».
- Miniatura A: mapa azul, curva amarilla Madrid-Tokio, recta roja discontinua y «¿RECTO?».
- En el tablero están Bright Side (28 M), Eze (2,7 M) y **GENIAL, con el mismo título** («Por qué los aviones no vuelan en línea recta», 661 K).
- Voz **sin grabar**.

**Objetivo:** S01, S02, S03 y S09 (20 personas).

| Seg. | S01 | S02 | S03 | S04 | S05 | S06 | S07 | S08 | S09 | S10 | S11 | S12 | S13 | S14 | S15 | S16 | S17 | S18 | S19 | S20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| clic | 3 | 3 | 1 | 0 | 0 | 0 | 2 | 2 | 3 | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 2 | 1 | 0 | 0 |
| 30 s | 3 | 3 | 1 | 0 | 0 | 0 | 1 | 2 | 2 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 2 | 1 | 0 | 0 |
| 60 s | 3 | 2 | 1 | 0 | 0 | 0 | 1 | 2 | 2 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 2 | 0 | 0 | 0 |
| tras corr. (obj.) | 4/4/4 | 3/3/2 | 2/2/2 | · | · | · | · | · | 4/3/3 | · | · | · | · | · | · | · | · | · | · | · |

**Resultado:** clic 50 % / 21 % · 30 s 90 % · 60 s 80 % → **NO PASA**.

**Qué dicen:**
- Lucía (S01) y Camila (S17) entran y siguen; les hace gracia el «saluda» de Estocolmo.
- Julia (S09, Geografía) y Marta (S10): «Ya lo sé, es el círculo máximo». Las que entran se van en el 0:20-0:40 por las risitas [chuckles] y el tono «de niños».
- Valentina (S02, Córdoba) y Mateo (S02, Cali): «Madrid-Tokio no me dice nada».
- Andrés (S07, aviación): «Lo sé desde la carrera».

**Las 3 objeciones:**
1. Ya sé la respuesta (el tema tiene 28 M de visitas en un solo vídeo).
2. El título es idéntico al de GENIAL.
3. El tono jocoso echa a los adultos del segmento de divulgación, y el ejemplo de Madrid no le dice nada a América.

**Correcciones, por orden de impacto:**
1. **Romper el «ya lo sé» antes del 0:30** (texto; coste 0, está sin grabar). Tras «El que se equivoca es tu mapa», añadir: «Y si crees que ya sabes por qué… el culpable es un mapa de 1569 que se dibujó así a propósito.» Es cierto (Mercator, 1569; el bucle del 2:40 ya lo dice). Lo adelanto porque es lo único que no cuentan Bright Side ni GENIAL.
2. **Título que no sea el de GENIAL:** T2 de la ficha, «El camino más corto de Madrid a Tokio pasa por el círculo polar» (64), o «Tu mapa te miente: el camino más corto a Tokio pasa por el Polo» (61). En la miniatura, una etiqueta roja «+1.801 KM» sobre la recta: es el dato que sorprende también a quien «ya lo sabe».
3. **Tono:** en los primeros 30 s, una sola etiqueta de humor y siempre después del dato (la condición de Operaciones). Fuera [chuckles] y [laughs] hasta el 0:30.
4. **América:** una ruta americana de ejemplo en el gancho o justo después, calculada con `MONTAJE/calculos.py` [PENDIENTE: la cifra hay que calcularla, no inventarla]. Buenos Aires ya sale en el 5:06, pero como «solo 38 km», así que no sirve de gancho.

**Estimación tras corregir:** clic 65 % · 30 s 92 % · 60 s 85 % (objetivo) → **sigue sin pasar**.
- [INTERPRETACIÓN] Es el tema más saturado de los seis. El clic no sube del 65-70 % mientras la pregunta sea la misma que la de un vídeo de 28 M. Si el criterio del 90 % es firme, este tema no es el adecuado. Es una alternativa para que la decida Christian, no una decisión mía.

### 3.5 Archivos Sagrados · el pergamino de Shapira
**Paquete visto:**
- Título: «El pergamino de MOISÉS que nadie creyó (y ha desaparecido)».
- Miniatura A: la tira real con «¿FALSO?» y el sello «1883». La B: el Moisés de Rembrandt con «1.000.000 LIBRAS».
- Gancho v4 (grabado): «Estas tiras de cuero podrían ser las últimas palabras de Moisés. Y en 1883, nadie lo creyó…».

**Objetivo:** S11, S12, S13 y S14 (20 personas).

| Seg. | S01 | S02 | S03 | S04 | S05 | S06 | S07 | S08 | S09 | S10 | S11 | S12 | S13 | S14 | S15 | S16 | S17 | S18 | S19 | S20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| clic | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 3 | 3 | 3 | 4 | 2 | 0 | 0 | 0 | 1 | 0 |
| 30 s | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 3 | 3 | 3 | 3 | 2 | 0 | 0 | 0 | 1 | 0 |
| 60 s | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 3 | 3 | 2 | 3 | 1 | 0 | 0 | 0 | 1 | 0 |
| tras corr. (obj.) | · | · | · | · | · | · | · | · | · | · | 4/4/4 | 4/4/4 | 4/4/3 | 5/4/4 | · | · | · | · | · | · |

**Resultado:** clic 65 % / 20 % · 30 s 92 % · 60 s 85 % → **NO PASA**.

**Qué dicen:**
- Rosa (S12) y Guadalupe (S12) entran por «MOISÉS» en el título, pero a 246 px la A «es una costra marrón». La B la reconocerían al instante.
- Adrián (S14) entra por «¿FALSO?» y el «desaparecido».
- Samuel (S13, pastor) duda: «falso» sobre algo de Moisés le pone a la defensiva, pero el «podrían ser» le retiene.

**Dónde se van:**
- Según el .srt v4, «Hay cola en el Museo Británico» ocupa del 5,7 al 10,7 s y «Y las tiras… desaparecen», del 27,2 al 34,4 s. Si eso es silencio real, son unos 8 s muertos justo antes del corte de los 30 s.
- [PENDIENTE] Comprobarlo en la forma de onda.
- El hueco del 40 al 50 s es el de las 3 frases pendientes.

**Las 3 objeciones:**
1. A tamaño de móvil, la imagen A no se entiende.
2. Pausas largas en el gancho.
3. «Falso» repele a una parte del público creyente.

**Correcciones, por orden de impacto:**
1. **Miniatura principal = B** (Moisés + 1.000.000 LIBRAS; ya existe) y la A como prueba. Moisés se reconoce en 0,5 s, el millón es el conflicto, y el título añade «nadie creyó» y «desaparecido» sin repetir nada.
2. **Recortar las pausas del gancho a ≤ 1,5 s** (montaje; 0 créditos).
3. **Grabar las 3 frases pendientes** (unos 300 créditos de ElevenLabs, **solo con el OK de Christian en el chat de Archivos**, D-080/081): «Hoy hay expertos que dicen que podrían ser auténticas. Y otros, que son una falsificación. Hoy reabrimos el expediente.» Sin ellas, el hueco del 40-50 s se come la retención del minuto. Mientras no haya OK: cerrar el hueco en montaje y poner ese texto en un rótulo.
4. **Para S13:** que la miniatura y el gancho digan «¿falso?» como pregunta, nunca como veredicto (ya es así; mantenerlo).

**Estimación tras corregir:** clic 85 % · 30 s 94 % · 60 s 88 % (objetivo) → **sigue sin pasar**, aunque es el más cercano de los cinco del repositorio.

### 3.6 Stickman · la farmacia de 1900 (otro repositorio)
**Paquete visto:**
- Miniatura A: frasco ámbar «HEROÍNA» con «PARA LA TOS» en amarillo.
- **Título: [PENDIENTE], no consta aquí.**
- Gancho del encargo: «En 1900, si entrabas tosiendo en una farmacia, te podían dar esto… Heroína. Para la tos. Y no te la vendía un camello… Cuál, te lo digo al final… Y en el anuncio de la número dos… salen niños.»
- Voz **sin grabar** (unos 3.300 créditos, pendiente del OK).

**Objetivo:** S01, S02, S03, S11 y S20 (25 personas).

| Seg. | S01 | S02 | S03 | S04 | S05 | S06 | S07 | S08 | S09 | S10 | S11 | S12 | S13 | S14 | S15 | S16 | S17 | S18 | S19 | S20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| clic | 4 | 4 | 5 | 4 | 2 | 3 | 1 | 1 | 4 | 2 | 4 | 1 | 1 | 3 | 3 | 3 | 3 | 3 | 1 | 4 |
| 30 s | 4 | 3 | 5 | 3 | 2 | 3 | 1 | 1 | 4 | 1 | 4 | 1 | 1 | 3 | 3 | 3 | 3 | 3 | 1 | 3 |
| 60 s | 4 | 3 | 5 | 3 | 2 | 3 | 1 | 1 | 4 | 1 | 4 | 1 | 1 | 3 | 3 | 3 | 2 | 2 | 1 | 3 |
| tras corr. (obj.) | 5/5/5 | 4/4/4 | 5/5/5 | · | · | · | · | · | · | · | 4/4/4 | · | · | · | · | · | · | · | · | 5/4/4 |

**Resultado:** clic 84 % / 56 % · 30 s 90 % · 60 s 90 % → **NO PASA por poco**. Es el paquete más fuerte de la tanda: tabú + absurdo + objeto legible.

**Qué dicen:**
- Daniela (S04, Guadalajara) y Mateo (S02, Cali): «¿Camello? Aquí camello es el trabajo». Se pierden un segundo y alguno se va.
- Lucía (S20, Farmacia) y Paola (S20): «Es Bayer, lo sabe todo el mundo. "¿Te lo digo al final?" me trata de tonta».
- Rosa (S12) no entra: «Drogas, no».
- «Y en el anuncio de la número dos… salen niños» retiene a casi todos al minuto.

**Las 3 objeciones:**
1. «Camello» no se entiende en América.
2. Retener «cuál es la empresa» molesta a quien ya lo sabe.
3. Si el título repite «heroína», el paquete se queda en una sola idea.

**Correcciones, por orden de impacto:**
1. **«No te la vendía un camello» → «No te la vendía un traficante»** (texto; coste 0, está sin grabar).
2. **«Cuál, te lo digo al final» → «Si crees que sabes cuál, escríbelo ahora en los comentarios. Al final lo comprobamos.»** Convierte la molestia en participación y mantiene el bucle.
3. **Título que complemente la miniatura sin repetirla**, por ejemplo «Lo que te vendían en la farmacia en 1900 (todo real)». Es una propuesta: el título lo decide su chat. Que no afirme que los diez productos son ilegales hoy si no está comprobado.

**Estimación tras corregir:** clic 92 % · 30 s 96 % · 60 s 96 % (objetivo) → **PASA** [HIPÓTESIS].
- Queda condicionado a ver el título real y el guion completo, que no están en este repositorio.

---

## 4. Estado del audio y coste de cada corrección n.º 1
| Vídeo | Audio | Corrección n.º 1 | Coste |
|---|---|---|---|
| CM | Grabado (v5) | Título (texto) + reutilizar el fragmento de N4 ya grabado | 0 |
| Aviación | Grabado | Miniatura A con render propio | 0 (trabajo de Claude) |
| HP | Sin grabar | Frase del 0:19 en el guion | 0 (luego entra en la voz ya prevista, con el OK de Christian) |
| Explica | Sin grabar | Frase nueva en el gancho | 0 (ídem) |
| Archivos | Grabado salvo 3 frases | Cambiar la miniatura principal a la B | 0 |
| Stickman | Sin grabar | Cambiar 2 frases del gancho | 0 (ídem) |

Ninguna corrección n.º 1 gasta ElevenLabs, vidIQ ni Gemini. La única corrección con coste externo es la n.º 3 de Archivos (unos 300 créditos), y espera el OK de Christian.

## 5. Siguiente paso concreto
Operaciones reparte a cada chat su corrección n.º 1 y su n.º 2. Christian decide si el criterio «>90 % de clic» se aplica tal cual: hoy bloquea los seis y, tras las correcciones, cinco. Si se aplica tal cual, Explica es el candidato a cambiar de tema.
