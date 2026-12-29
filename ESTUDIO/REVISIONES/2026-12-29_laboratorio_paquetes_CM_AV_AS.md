# Laboratorio de paquetes · Código Mafia (Bolivia), Jager Aviación (Haneda) y Archivos Sagrados (Shapira) · 29/12/2026

Canal: Estudio (CM · AV · AS) | Proyecto: título + miniatura de 3 largos que no pasan el clic de D-082 | Fase: propuesta (decide Christian)

> **Todas las cifras de clic de este informe son [INTERPRETACIÓN].** Son el juicio de un panel **simulado** (Claude) con los mismos 100 perfiles, los mismos segmentos objetivo y el mismo tablero que el último panel de cada vídeo. No son CTR ni mediciones de YouTube.
> - No he usado vidIQ, ElevenLabs, Gemini ni ningún servicio de pago o de IA generativa (D-080/081). Las maquetas están hechas con Python/PIL a partir de material que ya estaba en el repositorio y de una copia de revisión local.
> - No he tocado ningún archivo de proyecto de canal. Todo está en `ESTUDIO/REVISIONES/`.
> - Las maquetas son **guías de composición**, no miniaturas finales: las siluetas, la ventanilla y los tableros están dibujados por código. La imagen final la hace Christian con Gemini, con los prompts del §4 de cada vídeo.

## 0. Resumen

| Vídeo | Paquete actual (clic objetivo) | Mejor paquete nuevo | Clic objetivo estimado | ¿Pasa D-082 (>90 %)? |
|---|---|---|---|---|
| **CM · Bolivia** | «Asaltaron una clínica por UN detenido. ¿Quién era?» + A4 «30 CONTRA 7» · **76 %** | **«30 armados asaltan una clínica por UN paciente» + CM-B «¿LIBERARLO O CALLARLO?»** (habitación con monitor y la sombra de un arma, RECREACIÓN) | **84 %** (21/25) [INTERPRETACIÓN] | No |
| **AV · Haneda** | Título vigente + B «5 NO SE ABRÍAN» · **60 %** | **«Ardía con 379 dentro y la megafonía no funcionaba» + AV-A ventanilla con fuego «10 MINUTOS»** (RECREACIÓN) | **80 %** (12/15) [INTERPRETACIÓN] · con la foto real de Commons, **87 %** (13/15) | No |
| **AS · Shapira** | Título vigente + A «1.000.000 LIBRAS» · **85 %** | **Título vigente + AS-B «1.000.000 £ → 10 £»** (Moisés de Rembrandt + la tira) | **90 %** (18/20) [INTERPRETACIÓN] | En el umbral, no por encima |

**Conclusión honesta.** Los tres paquetes nuevos mejoran (+8, +20/+27 y +5 puntos) [INTERPRETACIÓN], pero ninguno supera el 90 % con nuestras reglas.
- En CM y en Aviación, el techo lo pone una parte del público objetivo que, en ese tablero, elige siempre la imagen real del suceso (el CCTV del asalto, la bola de fuego del A350). No se puede igualar sin romper las reglas (sin caras, sin falsas fotos).
- En Archivos, el techo es que una parte del público ya ha visto el tema (Kedem, Gnostic Informant).
- No propongo saltarse ninguna regla para llegar al 90 %. Si Christian quiere que estos vídeos salgan, la decisión de fondo es suya: o se acepta el techo para estos temas o se cambia el criterio (D-082). Yo no lo cambio.

Archivos de este laboratorio (`ESTUDIO/REVISIONES/paquetes_2026-12-29/`):
- `codigo-mafia/`: `CM-A_30_a_por_1.jpg`, `CM-B_liberarlo_o_callarlo.jpg`, `CM-C_por_que_el.jpg`, `PRUEBA_168px.jpg`.
- `jager-aviacion/`: `AV-A_ventanilla_10_minutos.jpg`, `AV-B_puertas_3_de_8.jpg`, `AV-C_a_gritos.jpg`, `AV-guia_foto_commons_10_minutos.jpg` (guía de composición para la foto real, no es una miniatura), `PRUEBA_168px.jpg`.
- `archivos-sagrados/`: `AS-A_falso_tira_grande.jpg`, `AS-B_millon_a_10_libras.jpg`, `AS-C_138_anos_despues.jpg`, `PRUEBA_168px.jpg`.
- Script: `scripts/maquetas_cm_av_as.py` (lo regenera todo; la AS-C necesita la copia v2 de Shapira, que está en el scratchpad y no en git).
- Cada `PRUEBA_168px.jpg` pone nuestras 3 maquetas a 168 px de ancho, con su título debajo, junto a 5 miniaturas del tablero de la competencia (recortadas de `ESTUDIO/REFERENCIAS_TANDA2/`). La imagen está ampliada ×2 para verla, pero cada miniatura está reducida a 168 px.

**Tipografía y paleta, por canal (ESTILO.md):**
- **CM:** Anton blanco + amarillo, contorno negro; foto oscura, roja y azul; rótulo «RECREACIÓN».
- **AV:** Barlow Condensed ExtraBold (títulos) y B612 (datos y rótulos), blanco + ámbar `#FFB000`, rótulo cian «RECREACIÓN · IMAGEN GENERADA» abajo a la izquierda. Sin rojo, salvo las X de las puertas.
- **AS:** serif clásica en pergamino `#E9DCC0` y ámbar `#E8A33D` sobre negro cálido; rojo solo para marcar la prueba (círculo o tachón). El ESTILO pide Cormorant Garamond o Cinzel, que no están en el repo: he usado **EB Garamond** (`ESTUDIO/herramientas/video/fuentes/`), que es la de las miniaturas actuales del vídeo. [PENDIENTE] Si Christian tiene Cinzel o Cormorant, se cambia sin tocar la composición.

**Método del panel (igual que el anterior de cada vídeo):** cada perfil ve la miniatura a tamaño de móvil y el título dentro del tablero de 12 vídeos del tema. Clic = elige nuestro vídeo y no otro. Se juzga el **concepto** tal y como lo describe el prompt de Gemini (foto realista), no el acabado de la maqueta de PIL. Solo se estima el clic: la retención no cambia con el paquete, salvo donde lo digo.

---

## 1. Código Mafia · asalto a la clínica (PCC, Bolivia)

Panel anterior: `2026-12-28_panel_CM_v9.md`. Objetivo: S03, S04, S06, S11 y S16 (25 personas; 1 persona = 4 puntos).

### 1.1 Qué palancas de clic usa la competencia, además de la imagen real
Tablero `CM_asalto_clinica_PCC.jpg` (12 vídeos):
1. **Número + verbo de acción en el texto:** «SICARIOS TOMAN HOSPITAL», «32 GUNMEN RAID», «TOMAN CLÍNICA A BALAZOS». El número y la acción se leen antes que la imagen.
2. **Círculo y flecha sobre el objetivo** (Latina 684 K): señalan a una persona concreta dentro del caos. Dice «hay alguien a quien buscan».
3. **El apodo famoso:** «Pablo Escobar de Goiás» (Latina, Firstpost). En América funciona; en España no lo conoce nadie.
4. **Personas en movimiento:** grupo armado subiendo una escalera. El panel anterior lo confirmó: Marisol y Camilo (S06) no entraban porque nuestro pasillo vacío «no dice que haya una historia de personas».
5. **Promesa de verlo («ON CAM»)** y frescura («hace 2 sem.»).
6. **Serie documental con cara de capo en B/N y grano** (UOL, 5,9 M): el formato «episodio» da sensación de profundidad.
7. **Bandera o país** (DNews): ubica en 0,2 s.

**Las que podemos usar nosotros:** 1 (número y desproporción, ya la usamos), 2 (círculo o flecha sobre un objeto o una silueta, nunca sobre una cara), 4 (personas en una **recreación** rotulada, sin caras), 6 (look de investigación: tablero con hilos, que es el n.º 1 del nicho según D-044) y, de forma parcial, 3 (el apodo, solo en el texto y solo si el vídeo se empuja en América). **No podemos usar:** el CCTV real, la cara del detenido ni una falsa cámara de seguridad (ver CM-6).

**Nuestra palanca propia, que nadie del tablero tiene:** la **pregunta** que el vídeo contesta y las noticias no: ¿por qué él? ¿Fueron a liberarlo o a callarlo? (Oviedo, ministro de Gobierno, «no descarta» que buscaran eliminarlo: La Razón, 09/12/2026; está en la voz en el 0:39).

### 1.2 Conceptos (7)
| # | Concepto | Estrategia | Texto | Título emparejado (car.) | Veredicto |
|---|---|---|---|---|---|
| CM-1 = **CM-A** | Pasillo de clínica de noche, luz roja y azul, 4-5 figuras armadas a contraluz que avanzan (RECREACIÓN) | Personas + desproporción | «30 A POR 1» | «Asaltaron una clínica de madrugada. ¿A por quién iban?» (54) | Maqueta |
| CM-2 = **CM-B** | Habitación de la clínica: monitor con el ECG, cama vacía, la sombra de un hombre armado en la pared (RECREACIÓN) | Pregunta propia (hipótesis oficial) | «¿LIBERARLO O CALLARLO?» | «30 armados asaltan una clínica por UN paciente» (46) | **Maqueta · A** |
| CM-3 = **CM-C** | Tablero de investigación con hilos rojos: ficha del detenido en silueta, PCC, Brasil → Bolivia, clínica y una ficha «?» con flecha | Look de investigación (n.º 1 del nicho, D-044) | «¿POR QUÉ ÉL?» | «30 hombres armados entran en una clínica a por UN detenido» (58) | **Maqueta · B** |
| CM-4 | Silla de ruedas vacía en la penumbra de una vagoneta, con círculo amarillo (la Policía la halló el 10/12: «el plan era sacarlo en ella», CM-2 de la verificación) | Objeto clave e inesperado | «EL PLAN» | «Asaltaron una clínica para sacar a UN paciente» | Bueno, pero el dato está en el 9:57: promete algo que llega tarde. Reserva |
| CM-5 | Mapa oscuro Brasil → Bolivia con la ruta roja y un pin en la clínica de Santa Cruz | Geografía (para S16 y América) | «DE BRASIL A BOLIVIA» | «Un comando cruzó la frontera para sacar a UN preso» | No: no consta que el comando cruzara junto; «cruzó» exagera (D-045). Descartado |
| CM-6 | Falsa cámara de seguridad: siluetas en la escalera con estética CCTV, hora y «REC» | Imitar el patrón ganador | «30 ARMADOS» | — | **Descartado por veracidad:** aunque lleve «RECREACIÓN», imita una grabación real del suceso con hora y fecha (CLAUDE.md §6) |
| CM-7 | Como CM-A, con el apodo | Apodo famoso | «EL PABLO ESCOBAR DE GOIÁS» | «Asaltaron una clínica por UN detenido. ¿Quién era?» | Solo para América. En España no se entiende, y el título deja de tener pregunta (el apodo ya la contesta). No |

### 1.3 Prueba de lectura a 168 px (`codigo-mafia/PRUEBA_168px.jpg`)
- **CM-A:** el «30» es lo más grande del tablero y se lee primero; las figuras a contraluz se leen como «grupo armado en un pasillo». Es la que más se parece al tablero (escena con gente).
- **CM-B:** «¿LIBERARLO O CALLARLO?» se lee entero. La imagen, a 168 px, es «luz de sirena + monitor»; la sombra armada se pierde un poco. En la final, la sombra tiene que ser más nítida y más grande.
- **CM-C:** «¿POR QUÉ ÉL?» y la flecha roja se leen; las fichas no (no hace falta). Es la única del tablero que no es una escalera: se distingue más que ninguna.
- Contra el tablero: las tres pierden ante el CCTV en impacto bruto, pero CM-B y CM-C ganan en «esto me cuenta algo que no sé».

### 1.4 Panel (mismos perfiles, mismo tablero) [INTERPRETACIÓN]
| Paquete | S03 | S04 | S06 | S11 | S16 | **Objetivo** | General (100) |
|---|---|---|---|---|---|---|---|
| Actual: título vigente + A4 | 4 | 4 | 3 | 4 | 4 | **76 %** (19/25) | 28 % |
| CM-A + «…¿A por quién iban?» | 4 | 4 | 4 | 4 | 4 | **80 %** (20/25) | 30 % |
| **CM-B + «30 armados asaltan una clínica por UN paciente»** | 3 | 4 | **5** | 4 | **5** | **84 %** (21/25) | 29 % |
| **CM-C + «30 hombres armados entran en una clínica a por UN detenido»** | 3 | 4 | 4 | **5** | **5** | **84 %** (21/25) | 30 % |

Qué dicen [INTERPRETACIÓN]:
- **CM-A:** Marisol (S06) entra porque ahora hay gente («van a por alguien»). Pero Raúl (S16, Culiacán) sale: «¿A por quién iban? Al Pablo Escobar de Goiás, lo dijo Latina». El título pregunta justo lo que él ya sabe. Álex (S03) y Jesús (S04) siguen eligiendo el CCTV real.
- **CM-B:** S06 entra entero (Marisol y Camilo): «un paciente, y no saben si iban a sacarlo o a matarlo» es una historia de personas. Raúl (S16) entra: «callarlo» es lo que Latina no contó. Pierde a Rubén (S03): a las 23:00, un monitor es menos inmediato que un número gigante.
- **CM-C:** Elena (S11) entra: «esto es un documental de investigación, no un telediario». Raúl entra por «¿por qué él?»: sabe quién era, no por qué lo querían. S03 pierde a Rubén por lo mismo que en CM-B.
- **Techo:** Álex (S03), Jesús (S04) y Kevin-tipo de S04 eligen siempre las imágenes reales del asalto. Son 2-3 personas del objetivo (8-12 puntos) que ningún paquete sin el CCTV recupera.

**Combinación A/B recomendada:** **A = CM-B** con «30 armados asaltan una clínica por UN paciente»; **B = CM-C** con «30 hombres armados entran en una clínica a por UN detenido» (para «Probar y comparar», con los dos títulos).
- Por qué A es CM-B: es una escena realista (lo que pide D-072 cuando gana la escena real), cumple la promesa en el 0:39 («¿Fueron a rescatarlo… o a callarlo?») y abre la única pregunta que ninguna noticia del tablero tiene.
- CM-C es una idea distinta (gráfico de investigación) con el mismo clic: es la B natural.
- Puntuación D-053 §4 (1 s · pregunta · complemento · cierto · se distingue · identidad): CM-B 2-2-2-2-2-2 = 12; CM-C 2-2-2-2-2-1 = 11 (el tablero es menos «foto realista desaturada» de lo que pide D-MINI); CM-A 2-2-1-2-1-2 = 10.

**Veracidad:**
- «30»: es la cifra de la voz; las fuentes dan de 26 a 32 y el vídeo lo explica.
- «paciente»: estaba ingresado bajo custodia tras un disparo en la cabeza en octubre (Infobae, 11/12).
- «¿LIBERARLO O CALLARLO?»: va entre interrogaciones porque es una hipótesis que el ministro «no descarta» y el vídeo la presenta como hipótesis (sello «HIPÓTESIS» en el 10:27-10:30).
- Las dos llevan «RECREACIÓN» visible. Sin caras, sin logos (el monitor, sin marca ni rótulos).

### 1.5 Prompts para Gemini (plantilla de la skill; el texto lo añade Christian después)
**MINIATURA A · CM-B · texto «¿LIBERARLO» (blanco) / «O CALLARLO?» (amarillo), Anton, contorno negro, mitad inferior izquierda**
```
Fotografía cinematográfica en formato horizontal 16:9, 1280x720.
Sujeto único: habitación de una clínica privada de madrugada, cama vacía con las sábanas revueltas y un monitor cardíaco encendido con la línea verde del ECG; en la pared del fondo, la sombra nítida y alargada de un hombre armado con un fusil que está fuera de plano, junto a la puerta.
Encuadre: plano medio, monitor en el tercio izquierdo-centro y sombra en el tercio derecho; deja libre la mitad inferior izquierda para texto.
Luz: nocturna, luces de sirena roja desde la izquierda y azul desde la derecha entrando por la puerta, contraste alto, colores desaturados con acentos rojo y azul.
Fondo: simple y desenfocado, sin elementos que distraigan.
Estilo: foto real con cámara réflex, grano fino, sin aspecto de IA, sin texto, sin logotipos, sin marcas, sin rótulos en el monitor, sin caras reconocibles, sin personas visibles salvo la sombra.
```
Añadir después «RECREACIÓN» pequeño abajo a la izquierda.

**MINIATURA B · CM-C · texto «¿POR QUÉ» (blanco) / «ÉL?» (amarillo), Anton, contorno negro, tercio izquierdo**
```
Fotografía cinematográfica en formato horizontal 16:9, 1280x720.
Sujeto único: tablero de corcho de una investigación policial, iluminado por una lámpara de mesa, con cinco fichas de papel clavadas y unidas por hilos rojos tensos; la ficha central es una silueta negra genérica de un hombre (sin rostro) con un círculo rojo; otra ficha, abajo, solo tiene un gran signo de interrogación rojo y una flecha roja de papel apuntando a ella.
Encuadre: plano medio ligeramente picado, tablero en los dos tercios derechos; deja libre el tercio izquierdo, más oscuro, para texto.
Luz: lateral dura ámbar desde la derecha, sombras profundas, contraste alto, colores desaturados con el rojo de los hilos.
Fondo: simple y desenfocado, sin elementos que distraigan.
Estilo: foto real con cámara réflex, grano fino, sin aspecto de IA, sin texto legible en las fichas, sin logotipos, sin marcas, sin caras reconocibles.
```
Las fichas se rotulan después a mano (PCC · DE BRASIL A BOLIVIA · CLÍNICA SANTA CRUZ · EL DETENIDO). En la final, mejor que la flecha apunte a la ficha del detenido.

```
Código Mafia · Bolivia · fecha/hora: pendiente (D-083)
TÍTULO: 30 armados asaltan una clínica por UN paciente (46 caracteres)
MINIATURA A · texto «¿LIBERARLO O CALLARLO?» · prompt Gemini: arriba (CM-B)
MINIATURA B · texto «¿POR QUÉ ÉL?» · prompt Gemini: arriba (CM-C) · título de prueba: 30 hombres armados entran en una clínica a por UN detenido (58)
Por qué gana A: escena realista con una pregunta que ninguna noticia del tablero hace y que el vídeo plantea en el 0:39.
```

---

## 2. Jager Aviación · Haneda JAL 516

Panel anterior: `2026-12-28_panel_Aviacion_v1-9.md`. Objetivo: S07, S08 y S11 (15 personas; 1 persona ≈ 7 puntos).

### 2.1 Qué palancas usa la competencia, además del avión real ardiendo
Tablero `Aviacion_Haneda.jpg`:
1. **Verbo de instante:** «explodes», «catches fire», «fireball», «moment». Promesa de ver el segundo exacto.
2. **Promesa de explicación:** «HOW DID IT HAPPEN?», «How all 379 survived» (WSJ). Es el gancho de S07 y S11.
3. **Personas reales:** supervivientes (9 News «SURVIVORS SPEAK»), un pasajero con mascarilla (Times), los vídeos de pasajeros (BBC). Es lo que atrae a S08.
4. **Material «crudo»:** «RAW AUDIO + TRANSCRIPT», «ANIMATION» (VASAviation, Wyngx). Para S07.
5. **Etiqueta de urgencia:** «BREAKING NEWS», «TOKYO UPDATE».
6. **Fecha y lugar** en el cartel («2 JANUARY, 2024», «HANEDA RUNWAY COLLISION»).

**Las que podemos usar nosotros:**
- **2 (explicación)** y una versión propia de **4**: tenemos el **borrador del informe de la JTSB (17/12/2026)**, que nadie del tablero tiene (sus vídeos son de hace 2 años). Datos nuevos y verificados: sin megafonía, sin orden de evacuación y sin interfono (HONBUN pp. 132-134); ~10 min de la detención a la salida del último (p. 132); 3 de 8 puertas.
- **3 (personas)**, desde dentro y sin caras: la mirada del pasajero (ventanilla con fuego, pasaje de espaldas).
- **Fuego en recreación propia, sin librea y rotulada** (00_PATRONES lo autoriza). Sin explosiones ni el instante del choque: en el Dash 8 murieron 5 personas.
- **No usamos:** «explota», «infierno», el momento del choque ni nada del Dash 8.
- **Palanca descartada:** «No fueron 18 minutos» (el borrador contradice la cifra que repiten casi todos: HECHOS_JTSB, fila de «La evacuación duró 18 minutos»). Es fuerte para S07, pero el vídeo **no menciona los 18 minutos**: el paquete prometería un contraste que no se paga. Solo valdría si se añade un rótulo en el montaje («No fueron 18 minutos: según el borrador, unos 10»), y eso queda fuera de este encargo.

### 2.2 Conceptos (8)
| # | Concepto | Estrategia | Texto | Título (car.) | Veredicto |
|---|---|---|---|---|---|
| AV-1 = **AV-A** | Ventanilla vista desde dentro, fuego naranja fuera, cabeza de pasajero de espaldas en primer plano (RECREACIÓN) | Mirada del pasajero + fuego sin morbo | «10 MINUTOS» | «Ardía con 379 dentro y la megafonía no funcionaba» (49) | **Maqueta · A (hasta que llegue la foto)** |
| AV-2 = **AV-B** | Plano de las 8 puertas (5 X rojas, 3 verdes) sobre fuego oscuro (la «B+» de la FICHA) | Dato técnico verificable | «3 DE 8» | ídem (49) | **Maqueta · B** |
| AV-3 = **AV-C** | Cabina a oscuras, pasaje de espaldas, resplandor naranja por las ventanillas | Personas + restricción | «A GRITOS» + «SIN MEGAFONÍA» | «379 personas, un avión en llamas y solo 3 puertas» (49, vigente) | Maqueta |
| AV-4 | **Foto real de Commons** (restos del JA13XJ) | Lo real, de día, sin llamas añadidas | «10 MINUTOS» | «Ardía con 379 dentro y la megafonía no funcionaba» | **A en cuanto llegue y pase las condiciones** (§2.5) |
| AV-5 | A350 genérico ardiendo de noche en la pista, rampa delantera desplegada, sin librea (recreación de la FICHA) | Copiar el patrón del tablero | «10 MINUTOS» | ídem | Bien, pero en el tablero es «uno más» y una recreación al lado de 10 fotos reales se nota. Por detrás de AV-A |
| AV-6 | Página del borrador de la JTSB con una línea subrayada en cian | Novedad documental | «INFORME NUEVO» | «El nuevo informe de Haneda: el avión ardía sin megafonía» | Para S07 sí; para S08 y S11 es un papel. No |
| AV-7 | Reloj de instrumento «18:00» tachado → «≈ 10» | Mito corregido | «NO FUERON 18» | «Todos dicen 18 minutos. El informe de Haneda dice 10» (52) | **Descartado** mientras el vídeo no hable de los 18 min (§2.1) |
| AV-8 | Silueta de una tripulante con megáfono en el pasillo, a contraluz | El gesto humano | «CON MEGÁFONO» | vigente | Bien, pero no se sabe el sexo de la sobrecargo (FICHA) y obligaría a decidirlo en la imagen. No |

### 2.3 Prueba de lectura a 168 px (`jager-aviacion/PRUEBA_168px.jpg`)
- **AV-A:** se lee «ventanilla de avión con fuego» y «10 MINUTOS» al primer golpe. Es la única de las tres que tiene el naranja del tablero, y la única que lo enseña desde dentro.
- **AV-B:** «3 DE 8» se lee; el plano de las puertas también. A 168 px el fuego del fondo casi desaparece: en la final, el fondo tiene que ser la foto real oscura (FICHA) o un fuego más presente.
- **AV-C:** «A GRITOS» se lee; la imagen, no (pasaje empastado). Necesita una foto mejor que el fotograma de 320 px de la hoja.
- Contra el tablero: ninguna gana a la bola de fuego en impacto, pero AV-A y AV-B son las únicas que prometen algo que el tablero no tiene.

### 2.4 Panel (mismos perfiles, mismo tablero) [INTERPRETACIÓN]
| Paquete | S07 | S08 | S11 | **Objetivo** | General (100) |
|---|---|---|---|---|---|
| Actual: vigente + B «5 NO SE ABRÍAN» | 4 | 2 | 3 | **60 %** (9/15) | 15 % |
| **AV-A + «Ardía con 379 dentro y la megafonía no funcionaba»** | 4 | **4** | **4** | **80 %** (12/15) | 19 % |
| AV-B + el mismo título | **5** | 3 | 3 | **73 %** (11/15) | 17 % |
| AV-C + título vigente | 3 | 4 | 3 | **67 %** (10/15) | 16 % |
| **AV-4 (foto real de Commons) + «Ardía…megafonía…»** | 5 | 4 | 4 | **87 %** (13/15) | 22 % |
| (referencia del panel anterior: vigente + foto de Commons) | 5 | 3 | 4 | 80 % | 21 % |

Qué dicen [INTERPRETACIÓN]:
- **AV-A:** Marta (S08, Bilbao) y Gabriela (S08, CDMX) se ven en ese asiento: «¿cómo sales si nadie te dice nada?». Lorena (S08) también entra. Pablo (miedo a volar) entra, pero es el que más riesgo tiene en el 0:14-0:18 (lo dice el panel anterior; el paquete no lo arregla). Ramón (S11) entra porque «por fin hay fuego». Óscar (S11) sigue buscando el avión entero ardiendo. Ricardo (S07, piloto) no entra con una recreación: «ya vi a blancolirio».
- **El título nuevo** suma en S07: «la megafonía no funcionaba» es el dato del borrador que no tenían (Andrés, Javi, Florencia). Es cierto: «ni PA, ni EVAC CMD, ni interfono funcionaban» (HONBUN pp. 132-134), y la voz lo dice en el gancho («Dentro no funciona la megafonía»).
- **AV-B:** gana a Ricardo (S07) por el dato técnico, pero pierde S08 y S11 («es un esquema»), lo mismo que pasó con la B actual.
- **Techo:** Héctor (S08) y Óscar (S11) eligen el vídeo de la evacuación real de Sky o la bola de fuego. Con la foto real se recupera a Ricardo, pero no a ellos.

**Combinación recomendada:**
- **Mientras no llegue la foto:** **A = AV-A** («10 MINUTOS», ventanilla) y **B = AV-B** («3 DE 8», puertas), las dos con «Ardía con 379 dentro y la megafonía no funcionaba» (49). Título de prueba: el vigente, «379 personas, un avión en llamas y solo 3 puertas» (49), solo con AV-A (con AV-B repetiría «3 puertas»).
- **Si llega la foto de Commons y pasa las condiciones:** **A = AV-4** (foto real + «10 MINUTOS») y **B = AV-A** (la ventanilla): fuera frente a dentro, dos ideas distintas.
- Puntuación D-053 §4: AV-A 2-2-2-2-2-2 = 12; AV-4 2-2-2-2-1-2 = 11 (se distingue algo menos: es «otro avión quemado», aunque de día); AV-B 2-1-2-2-2-2 = 11.

**Respeto:** ninguna enseña el choque, el Dash 8, explosiones ni personas reconocibles. El fuego va siempre con «RECREACIÓN · IMAGEN GENERADA». La descripción dice en su primera línea que en el avión de Guardacostas murieron 5 de sus 6 tripulantes (ya lo pide la FICHA).

### 2.5 Con la foto real de Commons, si llega (`jager-aviacion/AV-guia_foto_commons_10_minutos.jpg`)
- **Composición:** la foto ocupa los dos tercios izquierdos, recortada para que el fuselaje calcinado sea el sujeto (de 0,5 s). «10» blanco gigante + «MINUTOS» en ámbar, en el tercio derecho, sobre un azul noche `#0B1B2B` que funde con la foto (o sobre el cielo, si es oscuro). Abajo a la izquierda, en B612 cian: «FOTO REAL · [autor] · [licencia] · Wikimedia Commons».
- **Condiciones** (las del panel anterior, §3, siguen vigentes):
  - Licencia libre, con autor y URL en `CREDITOS.md`.
  - **Sin logo de JAL legible:** si se ve la grulla o el rótulo, recorte o desenfoque.
  - Sin caras identificables de personal de emergencias.
  - **Nada de llamas ni humo añadidos** sobre la foto. Si se quiere fuego, va AV-A, que es una recreación rotulada.
  - Si es de día, el texto no puede sugerir que es el momento del incendio: «10 MINUTOS» y el título describen lo que pasó, la foto enseña lo que quedó.
- **Estado:** desde este entorno, Commons responde 429 (lo he vuelto a probar hoy); no he podido verla ni comprobar su licencia [PENDIENTE, Operaciones].

### 2.6 Prompts para Gemini
**MINIATURA A · AV-A · texto «10» (blanco) / «MINUTOS» (ámbar #FFB000), Barlow Condensed ExtraBold, contorno negro, tercio derecho**
```
Fotografía cinematográfica en formato horizontal 16:9, 1280x720.
Sujeto único: ventanilla ovalada de un avión de pasajeros vista desde el asiento, de noche, con un fuego naranja intenso y desenfocado al otro lado del cristal; en primer plano, a contraluz, la nuca y el hombro de un pasajero de espaldas, sin rostro visible.
Encuadre: plano medio desde el pasillo, ventanilla en el tercio izquierdo; deja libre el tercio derecho, oscuro, para texto.
Luz: el resplandor naranja del fuego entra por la ventanilla y tiñe el panel interior; el resto de la cabina en penumbra azul noche, contraste alto.
Fondo: simple y desenfocado, sin elementos que distraigan.
Estilo: foto real con cámara réflex, grano fino, sin aspecto de IA, sin texto, sin logotipos, sin marcas, sin librea de aerolínea visible, sin caras reconocibles, sin heridos.
```
Añadir después «RECREACIÓN · IMAGEN GENERADA» en B612 cian, abajo a la izquierda.

**MINIATURA B · AV-B · texto «3 DE 8» (blanco), Barlow Condensed ExtraBold, franja superior**
```
Fotografía cinematográfica en formato horizontal 16:9, 1280x720.
Sujeto único: un avión de pasajeros bimotor de fuselaje ancho, genérico y sin librea, detenido en una pista de noche con fuego naranja en la parte trasera y humo, visto desde arriba en un ligero picado lateral, con las puertas del lado izquierdo visibles y la rampa de evacuación delantera desplegada.
Encuadre: plano general, avión centrado en el tercio inferior y en horizontal; deja libre el tercio superior para texto.
Luz: nocturna, el fuego como única fuente cálida contra un azul noche profundo, contraste alto.
Fondo: pista oscura y simple, desenfocada, sin otros aviones.
Estilo: foto real con cámara réflex, grano fino, sin aspecto de IA, sin texto, sin logotipos, sin marcas, sin personas reconocibles.
```
Sobre la foto, Christian (o el montaje) dibuja el plano de las 8 puertas como en `B_5_NO_SE_ABRIAN.jpg`: 3 verdes (L1, R1, L4) y 5 X rojas. Rótulo «RECREACIÓN · datos JTSB (borrador)» en B612 cian.

```
Jager Aviación · Haneda JAL 516 · fecha/hora: pendiente (D-083)
TÍTULO: Ardía con 379 dentro y la megafonía no funcionaba (49 caracteres)
MINIATURA A · texto «10 MINUTOS» · prompt Gemini: arriba (AV-A) · si llega la foto de Commons, A = foto real + «10 MINUTOS» y AV-A pasa a B
MINIATURA B · texto «3 DE 8» · prompt Gemini: arriba (AV-B)
Por qué gana A: es la única del tablero vista desde dentro, y el título trae el dato nuevo del borrador (sin megafonía) que el vídeo dice en el gancho.
```

---

## 3. Archivos Sagrados · el pergamino de Shapira

Panel anterior: `2026-12-28_panel_Archivos_v5.md`. Objetivo: S11, S12, S13 y S14 (20 personas; 1 persona = 5 puntos).

### 3.1 Qué palancas usa la competencia, además de la foto real de manuscritos
Tablero `Archivos_Shapira.jpg`:
1. **La palabra «Moisés» y su imagen** (Gnostic «MOSES SCROLL», Kedem «Moses' Last Words»). En castellano es la palabra de clic (MisteriosOcultosTv, 198 K).
2. **Textura extrema del manuscrito** de cerca (Descubrimientos, Tabor): da sensación de «objeto real».
3. **Afirmación de impacto** («¡Conmociona a todo el mundo!», «Jesús es una estafa»). No es nuestro tono.
4. **Autoridad con cara** (Dershowitz en Kedem, un rabino, un profesor). Nosotros no ponemos fotos de personas vivas.
5. **Pregunta de crisis** («¿CAMBIÓ LA BIBLIA?», «NO ES EL MISMO TEXTO»). Mueve a S13 y a S15.
6. **Veredicto abierto** («Fact or Fiction?»).

**Las que podemos usar:** 1 (Rembrandt, dominio público), 2 (la tira, rotulada como reproducción), 5 y 6 con una pregunta honesta («¿FALSO?»), y dos palancas propias que nadie tiene:
- **El contraste de cifras, cierto y absurdo:** pidió 1.000.000 £; en 1885 se subastó por unas 10 libras. Está en la voz («Del millón… a diez libras», prueba 3).
- **El tiempo:** 1883 → 2021, «138 años después» (lo dice la voz en el gancho).

**Aviso de veracidad que afecta a las miniaturas actuales:** la FICHA llama a la tira «foto real de una de las tiras», pero el montaje la rotula «REPRODUCCIÓN · fragmento E · I. Dershowitz, CC BY 4.0», y el guion dice «Todo lo que tenemos son copias, dibujos y transcripciones de 1883». **En la miniatura, la tira tiene que llevar «REPRODUCCIÓN»**, o un espectador de S14 la tomará por el original desaparecido. Mis tres maquetas ya lo llevan. [PENDIENTE] Que el canal confirme qué es exactamente Dersh1 y corrija la FICHA si hace falta (no la he tocado).

### 3.2 Conceptos (7)
| # | Concepto | Estrategia | Texto | Título (car.) | Veredicto |
|---|---|---|---|---|---|
| AS-1 = **AS-B** | Moisés de Rembrandt + la tira; «1.000.000 £» tachado en rojo → «10 £» | Evolución de la A aprobada + dato absurdo y cierto | «1.000.000 £ → 10 £» | vigente: «El pergamino de MOISÉS que nadie creyó (y ha desaparecido)» (58) | **Maqueta · A** |
| AS-2 = **AS-A** | Moisés + la tira un 60 % más grande con un círculo rojo | Veredicto abierto + objeto | «¿FALSO?» | vigente (58) | **Maqueta · B** |
| AS-3 = **AS-C** | Museo Británico (foto de h. 1890, LoC) en sepia oscuro + la tira con círculo | Tiempo transcurrido (patrón «25 AÑOS DESPUÉS» aprobado en HP) | «138 AÑOS DESPUÉS» | «Lo llamaron FALSO en 1883… ¿y si era auténtico?» (47) | Maqueta |
| AS-4 | La A actual sin cambios | Control | «1.000.000 LIBRAS» | vigente | Referencia: 85 % |
| AS-5 | Vitrina vacía de museo con la silueta de las tiras marcada en el terciopelo | Misterio de la desaparición | «¿DÓNDE ESTÁ?» | vigente | Bueno para S14, pero el vídeo no resuelve dónde está (no se sabe). Promete lo que no paga. No |
| AS-6 | Moisés + tira, con el sello «FALSO · 1883» tachado | Veredicto revertido | «¿Y SI NO?» | «Lo llamaron FALSO en 1883…» | Tacha el veredicto: da a entender que el vídeo demuestra que es auténtico, y no lo hace (sigue sin resolver). No |
| AS-7 | Moisés con «¿SUS ÚLTIMAS PALABRAS?» | Palabra de clic + autoridad bíblica | «¿SUS ÚLTIMAS PALABRAS?» | vigente | Repite a Kedem («Moses' Last Words») y a S13 le suena a ataque a la Escritura (panel v5). No |

### 3.3 Prueba de lectura a 168 px (`archivos-sagrados/PRUEBA_168px.jpg`)
- **AS-A:** «¿FALSO?» y Moisés se leen; la tira se lee como «cuero antiguo con algo marcado». La tira grande resuelve el «cuadradito oscuro» del panel v5.
- **AS-B:** «→ 10 £» se lee fuerte; el «1.000.000 £» tachado se lee, pero fino. **En la final:** «1.000.000 £» un 20 % más grande y un tachón más grueso.
- **AS-C:** «138 AÑOS DESPUÉS» y la tira se leen; el museo es solo un fondo.
- Contra el tablero, las tres se distinguen: ninguna de la competencia tiene a la vez cuadro + objeto + cifra.

### 3.4 Panel (mismos perfiles, mismo tablero) [INTERPRETACIÓN]
| Paquete | S11 | S12 | S13 | S14 | **Objetivo** | General (100) |
|---|---|---|---|---|---|---|
| Actual: vigente + A «1.000.000 LIBRAS» | 4 | 5 | 4 | 4 | **85 %** (17/20) | 24 % |
| **AS-B + vigente** | **5** | 5 | 4 | 4 | **90 %** (18/20) | 26 % |
| **AS-A + vigente** | 4 | 5 | 4 | **5** | **90 %** (18/20) | 24 % |
| AS-C + «Lo llamaron FALSO en 1883…» | 4 | 4 | 4 | 5 | **85 %** (17/20) | 22 % |

Qué dicen [INTERPRETACIÓN]:
- **AS-B:** Joaquín y Ramón (S11) entran: «¿cómo pasa de un millón a diez libras?» es una historia que se entiende sin saber nada. Isabel (S10) y Julia (S09) siguen entrando, y se suma Pol (S15): «del millón a diez libras, lo que yo decía: un timo». Rosa y Guadalupe (S12) siguen reconociendo a Moisés.
- **AS-A:** Laura (S14) entra por la tira grande con el círculo: «quiero ver qué tiene». «¿FALSO?» es la palabra que S14 quiere juzgar. Pierde a uno de S11, que entraba por la cifra.
- **AS-C:** sin «Moisés» en el título pierde a Mercedes (S12). «138 años después» gusta a S14.
- **Techo:** Kevin (S14, ya vio a Kedem) y Daniel o Esteban (S13), que buscan «manuscritos» con tono de predicación, no entran con ninguno.
- **90 % no pasa D-082:** el criterio es *más* del 90 %. Para pasar haría falta una persona más del objetivo, y no veo ninguna variante honesta que la gane sin tocar las reglas del canal.

**Combinación A/B recomendada:** **A = AS-B** («1.000.000 £ → 10 £») y **B = AS-A** («¿FALSO?»), las dos con el título vigente, «El pergamino de MOISÉS que nadie creyó (y ha desaparecido)» (58). Título de prueba: «Lo llamaron FALSO en 1883… ¿y si era auténtico?» (47), mejor con AS-B que con AS-A (con AS-A, «FALSO» se repetiría).
- Por qué A es AS-B: conserva lo que Christian ya aprobó (Moisés + la cifra), añade el dato más absurdo y cierto del vídeo y gana algo más de público general. AS-A es la idea distinta para la prueba.
- Puntuación D-053 §4: AS-B 2-2-2-2-2-2 = 12; AS-A 2-2-2-2-1-2 = 11 («¿FALSO?» ya lo usan otros vídeos de manuscritos); AS-C 2-2-2-2-2-1 = 11.
- **Veracidad:** «1.000.000 £» = lo que pidió Shapira (guion, F1/F2). «10 £» = la subasta de 1885, «por unas diez libras» (guion, F1/F2; el vídeo lo dice antes del payoff, que es Berlín 2021, así que D-073 se cumple). Créditos en pantalla: Rembrandt, 1659 · tira: I. Dershowitz, CC BY 4.0 · «REPRODUCCIÓN» sobre la tira.

### 3.5 Prompts para Gemini
En Archivos lo mejor es **no generar a Moisés ni la tira con Gemini**: son una obra de dominio público y una reproducción con licencia CC BY, y una versión generada tendría «aspecto de IA» y dejaría de ser la pieza real. Gemini solo hace el fondo y la luz; el cuadro y la tira se componen encima (como en la maqueta). Si Christian prefiere hacerlo todo en Gemini, los prompts son estos:

**MINIATURA A · AS-B · texto «1.000.000 £» (pergamino, tachado en rojo) / «→ 10 £» (ámbar), serif clásica (Cinzel, Cormorant o EB Garamond), tercio izquierdo**
```
Fotografía editorial en formato horizontal 16:9, 1280x720.
Sujeto único: una tira estrecha de cuero antiguo, oscuro y arrugado, apoyada sobre una mesa de archivo de madera negra, con un recibo de subasta del siglo XIX doblado al lado, sin texto legible.
Encuadre: primer plano en ligero picado, tira en la mitad inferior izquierda; deja libre la mitad superior izquierda para texto y el tercio derecho para componer un cuadro.
Luz: una sola vela a la derecha, luz ámbar rasante que marca las arrugas del cuero, contraste alto, colores negro cálido, ámbar y oro viejo.
Fondo: simple y desenfocado, sin elementos que distraigan.
Estilo: foto real con cámara réflex, grano fino, sin aspecto de IA, sin texto, sin logotipos, sin marcas, sin caras.
```
Encima: el *Moisés rompe las tablas de la ley* de Rembrandt (Commons, dominio público) en el tercio derecho, fundido con el negro, y la tira de Dershowitz con el rótulo «REPRODUCCIÓN».

**MINIATURA B · AS-A · texto «¿FALSO?» (ámbar), serif clásica, franja superior izquierda**
```
Fotografía editorial en formato horizontal 16:9, 1280x720.
Sujeto único: fragmento de cuero antiguo muy arrugado, de color pardo dorado, bajo una lupa de latón de anticuario, con un círculo de lápiz rojo dibujado sobre la superficie alrededor de una zona con trazos borrosos.
Encuadre: primer plano, fragmento en la mitad inferior izquierda; deja libre la franja superior izquierda para texto y el tercio derecho para componer un cuadro.
Luz: vela lateral ámbar desde la izquierda, sombras profundas, contraste alto, colores negro cálido, ámbar y oro viejo.
Fondo: simple y desenfocado, sin elementos que distraigan.
Estilo: foto real con cámara réflex, grano fino, sin aspecto de IA, sin texto, sin letras legibles, sin logotipos, sin marcas, sin caras.
```
Encima: Rembrandt en el tercio derecho, como en la A. Si se usa la tira real de Dershowitz en vez del cuero generado, «REPRODUCCIÓN» y el crédito CC BY.

```
Archivos Sagrados · Shapira · fecha/hora: pendiente (D-083)
TÍTULO: El pergamino de MOISÉS que nadie creyó (y ha desaparecido) (58 caracteres)
MINIATURA A · texto «1.000.000 £ → 10 £» · prompt Gemini: arriba (AS-B) + Rembrandt y la tira compuestos encima
MINIATURA B · texto «¿FALSO?» · prompt Gemini: arriba (AS-A) · título de prueba (con la A): Lo llamaron FALSO en 1883… ¿y si era auténtico? (47)
Por qué gana A: mantiene el Moisés + la cifra que Christian aprobó y añade el dato más absurdo y cierto del vídeo (del millón a diez libras).
```

---

## 4. Lo que queda abierto
1. **Decisión de Christian:** elegir A/B en los tres vídeos y decidir qué se hace con un clic que no pasa del 84-90 % con nuestras reglas (D-082). Es una decisión de criterio, no de montaje.
2. **Aviación:** la foto de Commons (licencia, logo, caras) [PENDIENTE, Operaciones]. Si se quiere usar «No fueron 18 minutos», hace falta antes un rótulo en el montaje.
3. **Archivos:** confirmar qué es Dersh1 (reproducción) y alinear la FICHA, que dice «foto real» [PENDIENTE, canal].
4. **Código Mafia:** en la final de CM-B, la sombra armada tiene que leerse a 168 px (más nítida y más grande que en la maqueta).
5. Apuntar la elección en `ESTUDIO/CONTROL_SUBIDAS.md` cuando Christian decida (no lo he hecho: no está decidido).
