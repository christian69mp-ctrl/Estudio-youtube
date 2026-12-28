---
name: titulos-miniaturas
description: Crea el título y las 2 miniaturas (A/B) de un vídeo o Short de los canales de Christian, y elige la mejor combinación. Entrega títulos cortos y prompts listos para Gemini. Úsala siempre que haya que titular, hacer miniatura o portada, o elegir entre opciones (D-ESTUDIO-053).
---

# Títulos y miniaturas (D-ESTUDIO-053)

Christian hace las imágenes con Gemini. Operaciones decide el título, el concepto de las dos miniaturas, el prompt para Gemini y la combinación ganadora. Los chats de canal solo proponen.

## 0. Antes de empezar
1. Lee del canal: `CANALES/[id]/IDENTIDAD.md`, `ESTILO.md` y `APRENDIZAJES.md`, y la hoja o ficha del vídeo (qué se ve y qué se dice de verdad).
2. Saca del guion la **promesa única**: el dato o la pregunta más fuerte que el vídeo SÍ responde.
3. Comprueba la demanda: búsquedas de YouTube o vidIQ (`vidiq_keyword_research`, `vidiq_outliers`) y los 5 primeros resultados. Copia el patrón, no las palabras.

## 1. Título: reglas duras
- **Largo: 40-55 caracteres, como máximo 60** (en móvil se corta hacia los 50). Short: menos de 50 + #shorts.
- Lo potente en las **3 primeras palabras**: nombre propio, número o palabra de choque.
- **Una sola promesa.** Sin dos puntos encadenados, sin «| Caso X», sin listas de datos.
- Como mucho **1-2 palabras en MAYÚSCULAS**. Como mucho 1 emoji, y al final.
- Castellano de España, con tildes. Nada de mentiras ni exageraciones: «jefe de un clan» ≠ «jefe de la Camorra» (D-045).
- Fórmulas que funcionan aquí:
  - Dato absurdo pero cierto + nombre concreto + número (Stickman: 68 % de retención y +4 subs).
  - Afirmación sorprendente frente a la creencia común («Los vikingos no llevaban cuernos»).
  - Consecuencia concreta para quien lo ve («¿Tu tarjeta entre las 500.000?»).
- Haz 5 candidatos y elige 1. Descarta los de más de 60 caracteres, los que repiten el texto de la miniatura y los que el vídeo no cumple en los primeros 30 s.

## 2. Miniaturas A y B
- **Una imagen, un sujeto, una emoción.** Fondo limpio, contraste alto, legible a tamaño de móvil (168 px de ancho).
- **Texto: 1-3 palabras**, que COMPLETAN el título sin repetirlo. **Tipografía y colores: los del ESTILO.md de cada canal**, nunca los de otro canal (cada canal tiene su marca; ningún vídeo se parece a los de otro canal). Ejemplos: Código Mafia, Anton blanco/amarillo; Historias Prohibidas, Garamond hueso con la palabra en lacre y el sello «LA ESPAÑA MALDITA». Si el ESTILO.md no lo dice, pregunta al chat del canal.
- A y B con **ideas distintas** (no la misma imagen con otro texto).
- Que no parezca IA: nada de manos raras, piel de plástico, brillo artificial ni texto deformado. Gemini no pone el texto: lo añade Christian después.
- Prohibido: caras reales de víctimas o investigados, logos y marcas, falsas fotos de sucesos reales (una recreación es una recreación), contenido sexual (La Ruleta).
- Respeta la paleta y el estilo del canal (ESTILO.md). Stickman: su personaje original del avatar.

## 3. Prompt para Gemini (plantilla)
```
Fotografía [editorial / cinematográfica] en formato horizontal 16:9, 1280x720.
Sujeto único: [qué], en [dónde/época exacta], [acción o estado que crea tensión].
Encuadre: [primer plano / plano medio], sujeto en el tercio [izquierdo/derecho]; deja espacio libre en el [lado contrario] para texto.
Luz: [dura lateral / contraluz / nocturna ámbar], contraste alto, colores [paleta del canal].
Fondo: simple y desenfocado, sin elementos que distraigan.
Estilo: foto real con cámara réflex, grano fino, sin aspecto de IA, sin texto, sin logotipos, sin marcas, sin caras reconocibles.
```
Para la portada de un Short: 9:16, 1080x1920, sujeto en el tercio central y espacio arriba para el texto.

## 4. Elegir la combinación ganadora
Puntúa cada pareja título + miniatura de 0 a 2 en cada punto y quédate con la más alta:
1. ¿Se entiende en 1 segundo en el móvil?
2. ¿Abre una pregunta que solo el vídeo cierra?
3. ¿Título y miniatura se complementan sin repetirse?
4. ¿Es 100 % cierto y el vídeo lo cumple antes del 0:30?
5. ¿Se distingue de los 5 primeros resultados de la misma búsqueda?
6. ¿Encaja con la identidad del canal?
La más alta es la **A** (principal); la segunda, la **B** para la prueba A/B de Studio. Si hay `vidiq_score_title` o `vidiq_score_thumbnail`, úsalos solo como desempate.

## 5. Entrega a Christian (formato fijo)
```
[Canal] · [vídeo] · [fecha/hora]
TÍTULO: … (NN caracteres)
MINIATURA A · texto «…» · prompt Gemini: …
MINIATURA B · texto «…» · prompt Gemini: …
Por qué gana A: [1 línea]
```
Apúntalo en `ESTUDIO/CONTROL_SUBIDAS.md`, en su fecha.

## 6. Después de publicar
A las 24 h y a las 48 h, apunta el CTR y el % de los primeros 30 s en `APRENDIZAJES.md` del canal (nivel: hipótesis, indicio o patrón). Si a las 48 h el CTR es menor del 3 % con más de 500 impresiones, propón cambiar el título o la miniatura.

## 7. Lo que ha decidido Christian (28/12/2026, D-ESTUDIO-072 y 073). MANDA sobre lo anterior
- **APROBADO como modelo:** Redsys «¿LA TUYA?». Es una foto realista con un único foco (la mano con la tarjeta y el CVV en rojo), luz de pantalla en la oscuridad y texto enorme en 2 líneas (blanco y amarillo, Anton, contorno negro) que ocupa la mitad derecha.
- **Stickman · el personaje Jager NO va en las miniaturas** salvo que ayude de verdad. Christian (chat de Stickman): «No es necesario utilizar a jager en las miniaturas solo si ayuda pero yo creo que entorpece ya que la gente no lo conoce aun hay que llamar la atención visualmente con algo que se reconozca y atraiga y incite al clik». Se confirmó el 28/12: a 168 px, Jager resta lectura al objeto.
- **RECHAZADO («basura», «muy mala»):**
  - render 3D de un objeto aislado (la puerta de Aviación);
  - grabado o retrato pequeño sin contexto (Washington);
  - fotograma del personaje que no se entiende en el móvil (Jager);
  - imágenes con aspecto de IA.
- **Antes de enseñar una miniatura:** generar el tablero de los 12 más vistos del tema (`ESTUDIO/REFERENCIAS_TANDA2/`, script en el scratchpad de Operaciones: búsqueda pública de YouTube más miniaturas de i.ytimg) y copiar el PATRÓN del tema, no el genérico:
  - si ganan los gráficos planos (Explica, mapas), se hace un gráfico;
  - si gana la escena real (sucesos), se hace una escena realista o una recreación.
- **Siempre 2 miniaturas de ideas distintas** para «Probar y comparar» y **2-3 títulos candidatos** con su hipótesis. El título se cambia a las 48 h si el CTR va por debajo del 4 % con más de 500 impresiones.
- **El payoff** (lo que promete el título o la miniatura) se resuelve DESPUÉS de la mitad del vídeo (D-073).
- **Caras:** nunca víctimas ni investigados. Si en el tema gana la cara de la víctima (HP), se compensa con el objeto clave (carta, prenda, prueba) con un círculo y un dato temporal («25 AÑOS DESPUÉS»).

## 8. PRUEBA DEL CLIC (D-ESTUDIO-075) · obligatoria antes de proponer nada
Con la miniatura y el título a tamaño de móvil, al lado de los 3 primeros de la competencia:
- ¿Pulsaría YO? ¿10 personas del público del canal? ¿100? Solo pasa si es un sí honesto de más del 90 %.
- ¿Qué me llama la atención? Una frase. Si no hay una respuesta concreta, no pasa.
- 2 personas tipo del canal: ¿les interesa? ¿Por qué?
- ¿El sujeto del título se entiende sin conocer el caso? («Lo llamaron falso…» → ¿el qué?). Si no, no pasa.
Se escribe en la ficha con sus respuestas.
