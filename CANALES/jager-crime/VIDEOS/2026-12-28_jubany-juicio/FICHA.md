# FICHA · Helena Jubany · «el juicio que viene» (Fase 2)

Canal: Historias Prohibidas · Estado: **en investigación → ficha** · Fase 1 aprobada por Operaciones (758de7f).
Salida: viernes 01/01/2027 a las 19:00 (D-070), solo si se cumple B+ ≥3/5. Corte final antes del 31/12 a las 12:00.

## 1. Promesa única
**Qué prueba (y qué no prueba) el ADN del jersey que lleva al único acusado a juicio, 25 años después.**
El vídeo la cumple en el payoff (§4), después de la mitad. En los primeros 30 s se plantea la pregunta, sin dar la respuesta.

## 2. Títulos (2-3 candidatos con hipótesis) · **T1 APROBADO por Operaciones 28/12 (c31ae4b); T3 plan B a 48 h**

| # | Título | Caract. | Hipótesis |
|---|---|---|---|
| **T1 (recomendado)** | **Helena Jubany: lo que prueba su jersey (y lo que no)** | 52 | El nombre propio en las 3 primeras palabras recoge la demanda de búsqueda (TWP 3,6 M y 4,7 M). «Y lo que no» abre una pregunta que ningún competidor responde y es honesto con la presunción. |
| T2 | El ADN que llevará el caso Helena Jubany a juicio | 50 | Atrae a quien sigue la actualidad («juicio», «ADN»). Es más informativo y menos intrigante. Riesgo: suena a noticia, no a documental. |
| T3 | Una horchata, dos anónimos y un juicio: Helena Jubany | 54 | Los detalles absurdos pero ciertos [F20] atraen a quien no conoce el caso. El nombre va al final, así que pierde fuerza en búsqueda. |

Regla del 48 h: si el CTR baja del 4 % con más de 500 impresiones, se cambia a T3, que ataca otro público.

## 3. Miniaturas A/B
Patrón del tema según el tablero HP_Jubany: gana la escena real o la cara de la víctima. No podemos usar caras, así que lo compensamos con el **objeto clave + un círculo rojo + un dato temporal** (skill §7). Se mantiene la identidad de HP:
- EB Garamond ExtraBold en hueso con contorno negro y la palabra clave en lacre;
- círculo a pluma en lacre;
- sello «LA ESPAÑA MALDITA».

Las imágenes son recreaciones de objetos. No muestran personas ni se presentan como fotos del sumario.

### A · «25 AÑOS DESPUÉS» (objeto: el jersey) · va con T1
- **Texto (Christian):** «25 AÑOS» en hueso / «DESPUÉS» en lacre, 2 líneas, en la mitad derecha. Círculo lacre en la zona lateral izquierda inferior del jersey.
- **Prompt Gemini:**
```
Fotografía editorial cinematográfica horizontal 16:9, 1280x720.
Sujeto único: un jersey de punto de mujer, color crudo y ya envejecido, doblado dentro de una bolsa de pruebas policial de plástico transparente con precinto y etiqueta en blanco, sobre una mesa de laboratorio de acero.
Encuadre: plano cenital ligeramente inclinado; el jersey ocupa el tercio izquierdo; mitad derecha oscura y libre para texto.
Luz: un solo foco frío desde arriba a la izquierda, resto en penumbra azul-gris; contraste alto; un leve reflejo en el plástico.
Fondo: laboratorio desenfocado, casi negro.
Estilo: foto real con cámara réflex, 50 mm, grano fino, sin aspecto de IA, sin texto legible en la etiqueta, sin logotipos, sin personas, sin manos.
```

### B · «¿QUIÉN LO ESCRIBIÓ?» (objeto: el anónimo y la horchata) · va con T2 (cambio de Operaciones 28/12: «¿QUIÉNES SOMOS?» parecía eslogan; la cita literal se queda dentro del vídeo)
- **Texto:** «¿QUIÉN LO» en hueso / «ESCRIBIÓ?» en lacre. Círculo lacre sobre la nota.
- **Prompt Gemini:**
```
Fotografía editorial cinematográfica horizontal 16:9, 1280x720.
Sujeto único: una pequeña nota de papel doblada, escrita a mano con trazo ilegible, apoyada contra una botella de horchata de cristal sin etiqueta, sobre el mostrador de madera de una biblioteca, de noche.
Encuadre: plano medio corto; nota y botella en el tercio izquierdo; espacio libre oscuro a la derecha.
Luz: lámpara de escritorio ámbar tenue desde la izquierda, resto en azul frío; contraste alto; profundidad de campo corta, estanterías de libros desenfocadas al fondo.
Estilo: foto real con cámara réflex, grano fino, años 2000, sin aspecto de IA, sin texto legible, sin logotipos ni marcas, sin personas.
```
**Por qué gana A:** se entiende en 1 segundo (prueba + tiempo), completa a T1 sin repetirlo y es la promesa del payoff. B prueba el formato pregunta, que es el que más acumula según Muse (23/12).

## 4. Payoff (D-073)
- **Contenido:** el jersey, la zona lateral izquierda inferior, el haplotipo Y, qué prueba y qué no (la línea paterna) y el único acusado.
- **Minuto previsto:** **6:30-7:15 sobre ~12:00, es decir, del 54 % al 60 %**. [PENDIENTE] El minuto exacto se fija con los tiempos reales de la voz (tiempos.json) y se anota aquí antes del montaje.
- **Regla:** antes del 50 % no se dice que el ADN coincide ni quién va a juicio. Hasta ahí, «alguien se sentará en el banquillo en 2027».

## 5. Voz (D-071, igual que el piloto)
- **Voz:** Carmen `8gK5gnQBZnJWm1ta8R8X` (en la lista aparece como «Alma - Soothing & Warm»).
- **Generación:** modelo eleven_v4 · flujo `jSQsIxS2uUhifB12VqrW` · prompts que empiezan con `[serious]` · generations_count 1.
- **Posproducción:** pausas impuestas en post, ≥0,7 s antes de cada revelación; relleno de silencios por energía (`PILOTO/locucion_montar.py`).
- **Coste estimado:** unos 4.800 créditos (12 min, como el piloto).
- **[PENDIENTE] OK DIRECTO de Christian en el chat de HP antes de gastar créditos.**

## 6. Plan visual (resumen; el detalle va en la fase 4)
- **≥45 % material real con licencia:**
  - Commons: Sabadell, patios y azoteas, Juzgados de Sabadell, Audiencia de Barcelona, Wad-Ras;
  - OSM;
  - prensa en texto citada como tipografía.
- **Animaciones propias:**
  - línea temporal 2001→2005→2020→2023→2025→2027;
  - jersey y frotis;
  - cromosoma Y con un árbol de línea paterna, para explicar «no identifica a una persona»;
  - reloj de prescripción.
- **Sin caras;** las recreaciones van rotuladas. Grading coherente con la GUIA_ESTILO de HP, sin plantillas visibles.

## 7. B+ previo (sobre el papel)

| Punto | TWP 43:36 (3,6 M) | Black Mango (1,08 M) | Nosotros (previsto) |
|---|---|---|---|
| Calidad de imagen | Plató y podcast | Plató y podcast | Documental con material real y animación → **superior** |
| % de material real | Bajo (cámara de plató) | Bajo | ≥45 % → **superior** |
| Ritmo visual | Lento (charla) | Lento | Un cambio cada 2-5 s → **superior** |
| Gancho 0-10 s | Conversacional | Conversacional | Jersey + 2027 + pregunta → **igual o superior** |
| Claridad de la historia | Buena, pero anterior al ADN | Buena, pero de 2019-2023 | Única con el tramo 2023-2027 completo → **superior** |

[INTERPRETACIÓN] Superamos en 4-5 de 5 sobre el papel. La comparación vinculante se hace sobre la hoja de contactos final.
