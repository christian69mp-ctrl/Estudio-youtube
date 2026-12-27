# PILOTO · v4 con voz real · Notas de montaje y desviaciones respecto a las fases 3 y 4 aprobadas
Canal: Historias Prohibidas | 27/12/2026 | Para Operaciones

## Qué es la v4
- **Locución real:** Carmen (ElevenLabs eleven_v4), 6 bloques, 4.794 créditos. Christian dio el OK directo al tono.
- **Pausas:** pausas de revelación impuestas en postproducción (`PILOTO/locucion_montar.py`). Las 23 revelaciones tienen al menos 0,7 s, o el valor S del guion.
- **Línea de tiempo:** tiempos REALES por frase (`AUDIO/voz/tiempos.json`). Duración: 11:29 (voz 10:46, cartelas, logo, pantalla final de 20 s y créditos de 4 s).
- **Fase 3:**
  - Cada frase abre con SU plano del plan V, y las de más de 4,6 s llevan su 2.º plano P2.
  - Donde el plan es DOC/OSM/FICHA/GRAF/NE/NEGRO, manda el rótulo o documento.
  - Las fotos de Commons NO han llegado a Drive, así que entran las alternativas «si no llega» del propio plan.
- **4 negros exactos:**
  - «Y LO APUÑALAN · NO SOBREVIVE» (hasta el silencio de 1 s).
  - «IGNACIO NO SOBREVIVE».
  - «LO DEJÓ EN COMA».
  - «EL GIRO».
  - El resto de golpes («NO VOLVIÓ A CASA», «NO SOBREVIVE» del gancho, «SE QUEDÓ», «EN COMA», «LA PARTE QUE DUELE») van en texto sobre imagen.
- **Cierre:** documento real val2 («ha ratificado este viernes el reconocimiento institucional a título póstumo») y título del BOE, como pedía el plan para las frases 145-146.
- **Fase 4:**
  - Música por capítulo y foley motivado.
  - Ducking de la música bajo la voz: voz unos 11 dB por encima del fondo.
  - SFX: 137 distintos, 0 incumplimientos. Auditor compartido: **CUMPLE** (`PILOTO/eventos_sfx_v4.csv`, `PILOTO/AUDITORIA_SFX.md`).
- **Créditos:** tarjeta final de 4 s, tras la pantalla final. En pantalla durante el vídeo solo van la fuente de los documentos y «© OpenStreetMap contributors».
- **Loudness:** −14 LUFS y pico ≤ −1 dBTP, medidos sobre el AAC final.

## Desviaciones (y por qué)
1. **Clips y fotos con nieve fuera.** px63970, px63974, px90453 y la foto pf6895856 tienen nieve, y en València en diciembre inducen a error. La foto salía en las frases 1, 40 y 117 del plan. Se retiran también del relleno de tema. Se sustituyen:
   - frase 7 → pf3265966 (València de noche);
   - frase 8 → pf2590544 (farola en calle vacía);
   - P2 de la frase 40 → pf4684995 (gente de espaldas).
   - px63973 solo queda bajo la pantalla final.
2. **Frase 1, «NO VOLVIÓ A CASA».** Va sobre foto de farola o calle (tema), no sobre la noticia oscurecida: el motor no compone texto encima del documento. La noticia real sigue abriendo el vídeo (frase 0).
3. **Frase 112.** La cita «EXAGERÓ ENORMEMENTE» (NYT, 2016) va en texto sobre el periódico (pf4565916), no en ficha de mesa. Así se cumple el plan («cita superpuesta»).
4. **Banco SFX propio renombrado con prefijo `hp_`.** Los nombres chocaban con el banco compartido y el auditor compartido los contaba como el mismo archivo. Son los mismos sonidos, regenerados con la misma semilla.
5. **Créditos tras la pantalla final.** La tarjeta de créditos va al final (los 4 últimos segundos), después de los 20 s de pantalla final, para no cortar la llamada al siguiente vídeo.
6. **Kitty Genovese (frase 96).** El plan tenía como alternativa pf5226680, con el cartel «SUNNYSIDE». El caso fue en Kew Gardens, así que el cartel señala un barrio equivocado. Va pf4754135 (calle de Queens sin rótulo) y pf5226680 queda fuera del montaje.
7. **Capítulo III (Majadahonda).** El relleno por tema «madrid» metía la Gran Vía y el edificio Metrópolis mientras la voz hablaba de Majadahonda. Ahora el relleno es neutro (calle de noche, archivo). La frase 12 del gancho («acabó en coma en Majadahonda») lleva el mapa OSM real de Majadahonda, que era la alternativa del plan. Se mantiene pf3952068 (Madrid de día) en «Neira sobrevivió», como en el plan.
8. **«LLAMA AL 112».** Pasa a color hueso: el lacre sobre la madera del teléfono no se leía en la hoja de contactos.

## Revisión de Operaciones (27/12, 18:48) y preparación de la v5
- **Revisión de Operaciones:**
  - La v4 queda revisada: voz limpia, pausas reales, fondo bajo y buen ritmo.
  - B+ falla solo en material real del caso.
  - No pasa a Christian. Operaciones le pide las 10 fotos ★ de la lista. Agencia: no, de momento. Si en 24-48 h no llegan, se decide con él.
- **Candidata para la v5 (capítulo IV, frase 96):** Library of Congress, «Barton's, business at 116-30 Queens Blvd., Kew Gardens, New York. Exterior» (1950).
  - Ficha: https://www.loc.gov/item/2018723519/
  - Derechos: «No known restrictions on publication».
  - Crédito: «Gottscho-Schleisner Collection, Library of Congress, Prints and Photographs Division».
  - Es Kew Gardens propiamente dicho, no el lugar exacto del crimen (Austin Street). Se rotula solo «KEW GARDENS · QUEENS», sin decir que sea el sitio.
  - OJO: los resultados «Kew Gardens Hills» son OTRO barrio, así que se descartan.

## Norma de marca de Christian (vía Operaciones, 27/12 19:31) · implementada para la v5 (sin renderizar)
1. **Logo tras el gancho:** el sello 3D con el avatar pasa de 1,4 s a 1,5 s.
2. **Stinger de logo de 0,7 s al entrar cada cartela:** el mismo diseño en todas (avatar en círculo con aro de lacre, aparece con rebote). Cada capítulo lleva un SFX distinto: sello propio, impacto, braam, whoosh de succión y whoosh rápido (5 de 5 distintos). La pestaña del capítulo entra después del stinger.
3. **Tarjeta final:** logo grande, de 392 px, dentro del círculo de suscripción.
4. ~~**Marca de agua:** avatar en círculo de 80 px al 28 %, abajo a la derecha. No sale sobre los documentos (BOE, valencia.es) ni sobre el logo, el stinger, la pantalla final o los créditos.~~ **SUSTITUIDO (27/12, corrección de Christian vía Operaciones):** sin marca de agua en el vídeo; la pone él desde YouTube Studio. Quitada del montaje.
- Auditor compartido tras el cambio: CUMPLE (132 SFX distintos).
- Fondo de la pantalla final: px63973 tenía nieve. Cambiado, a petición de Operaciones (27/12), por pf973511: calle del centro de València de noche, con empuje lento.

## v5 enviada a Operaciones (27/12 20:25) y lista corta de material real de València
- Enlace de la v5 enviado por mensaje; no se guarda en git.
- Lista corta: ver `MATERIAL/LISTA_IMAGENES_PARA_CHRISTIAN.txt`, entradas A y B.
  - Mejor hallazgo: «Carrer Joaquin Costa - Carrer de Borriana, València 02.jpg», el cruce exacto (CC BY-SA 4.0).
- Sala de prensa de valencia.es: sin licencia abierta para las fotos (el CC BY 4.0 de datos abiertos es para conjuntos de datos). Hace falta permiso del gabinete.
- Placa u homenaje: no consta ninguno (búsqueda del 27/12).

## v6 (27/12, tras el visionado de la v5 por Operaciones)
1. **Títulos de dos líneas:** el interlineado de `palabra` (estilo_hp, compartido por HP) pasa de 1,08 a 1,28 del cuerpo. Ya no se montan «TRES TERRORISTAS / UN MONOPATÍN», «INVESTIGADOS / LO DECIDE UN TRIBUNAL» ni «¿QUÉ PASA DE VERDAD…?».
2. **«SEGÚN LA INVESTIGACIÓN» sobre la persiana:** el texto rojo ilegible era un letrero LED de la propia foto (pf2592741). Se quita la foto: ese plano es ahora el hueco del cruce y, mientras no llegue, va una calle nocturna (pf789626).
3. **Textos cortados:**
   - «MAJADAHONDA» en la carpeta: el tamaño se ajusta al ancho.
   - Pie del «38»: se escribe más rápido y se ajusta al ancho.
   - Cronología «RECAPITULEMOS»: textos en dos líneas.
4. **Subtítulos:** 70 px, contorno oscuro de 4 px y sombra; la palabra clave sigue en lacre.
5. **Huecos del cruce exacto** (Commons «Carrer Joaquin Costa - Carrer de Borriana, València 02.jpg», CC BY-SA 4.0, Dorieo):
   - frase 4 del gancho, frase 23 del capítulo I (justo después del mapa OSM del cruce) y frase 143 del cierre;
   - 5 s cada uno, con empuje lento en dos encuadres;
   - entran solos al guardar `MATERIAL/commons/cc_cruce_borriana_1.jpg` (y `_2`).

## v7 revisada por Operaciones (27/12 22:00): «LISTA A FALTA DE LA FOTO» · retoques ya aplicados para la v8
1. «SI NO PUEDES SOCORRER / PIDE AUXILIO CON URGENCIA»: ahora va sobre fondo oscurecido y se lee.
2. Fuera pf4684995 (personas con gorro): se veía la cara de un niño. Se retira del plan (P2 de la frase 40 → pf400811, multitud desenfocada) y del relleno por tema. Comprobado con fotogramas: en esas frases no queda ninguna cara reconocible.
- La v8 se renderiza en cuanto Christian suba el cruce: `MATERIAL/commons/cc_cruce_borriana_1.jpg`.
