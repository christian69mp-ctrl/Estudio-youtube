# PUBLICACIÓN — «Solo en la cabina» (Jager Aviación)

Estado: **listo (v6 aprobada por Operaciones el 27/12), NO programado** (D-058: no se publica hasta que Christian lo decida). Fecha y hora: las decide Christian.
Vídeo para programar: **v6s** (`solo_cabina_final_con_voz_v6s.mp4`, 13:49): la v6 aprobada **sin subtítulos grabados** (decisión de Christian, 28/12). Los subtítulos van aparte en `SUBTITULOS_v6.es.srt`. La v6 sustituyó a la v5c: Operaciones le retiró la aprobación el 27/12 porque decía «Nochebuena / 24-12» y el United 800 fue el 23/12/2026. Capítulos: tiempos reales de la v6/v6s (idénticos).

**Título:** 10 MINUTOS sin piloto despierto rumbo a Sevilla

**Miniaturas (Probar y comparar):**
- **A · texto «NO ABRE»**: prompt B de `FICHA.md` (puerta blindada cerrada, teclado en rojo, mano con manga de uniforme golpeando, sin cara).
- **B · texto «SOLO»**: prompt nuevo, abajo.
```
Fotografía cinematográfica horizontal 16:9, 1280x720.
Sujeto único: cabina de un avión comercial moderno de noche en crucero, vista desde atrás; el asiento izquierdo vacío y en el derecho una silueta de piloto desplomada contra el lateral, sin cara visible.
Encuadre: plano medio desde detrás de los asientos; el asiento vacío en el centro-izquierda, la silueta en el tercio derecho; espacio libre arriba a la izquierda para texto.
Luz: pantallas de instrumentos en cian (#3FD0FF), un aviso ámbar (#FFB000) encendido, el resto en azul noche (#0B1B2B), contraste alto.
Fondo: parabrisas con cielo nocturno y estrellas desenfocadas.
Estilo: foto real con cámara réflex, grano fino, sin aspecto de IA, sin texto, sin logotipos, sin marcas, sin librea, sin caras reconocibles.
```
Título y miniaturas no repiten la misma idea: el título da los 10 minutos y Sevilla; la miniatura A, la puerta («NO ABRE»), y la B, la soledad («SOLO»).

**Descripción (copiar tal cual):**
17 de febrero de 2024. Un Airbus A321 vuela de Fráncfort a Sevilla con 205 personas a bordo. El comandante sale de la cabina para ir al aseo y, 36 segundos después, el copiloto pierde el conocimiento. Durante unos diez minutos nadie despierto lleva los mandos, y la puerta blindada, desde fuera, no se abre al momento.

En este vídeo, minuto a minuto con el informe oficial de la CIAIAC: quién voló el avión, por qué la puerta tardó en abrirse, qué decidió la tripulación, por qué se quitó la regla de las dos personas en cabina y qué ha cambiado desde entonces. Y el caso de este diciembre en Estados Unidos.

⏱️ Capítulos
0:00 Llamó a la puerta
0:48 Un sábado normal
2:10 Cuarenta y seis segundos
3:03 ¿Quién vuela el avión?
3:55 La radio
4:35 La puerta
5:44 El código de emergencia
6:46 Dentro
7:31 La decisión
8:25 ¿Por qué?
10:10 La regla de las dos personas
11:07 Lo que dijo el informe
11:46 Dos años después
12:33 ¿Te puede pasar a ti?
13:16 Diez minutos

📚 Fuentes
- CIAIAC, informe técnico IN-001/2024 (aprobado el 27/11/2024): https://www.transportes.gob.es/organos-colegiados/ciaiac/investigacion/2024/in-001-2024
- Recomendación REC 02/25 de la CIAIAC a EASA (en el mismo informe).
- EASA, Safety Information Bulletins 2015-04 (27/03/2015), 2016-09 (21/07/2016) y 2016-09R1 (18/05/2026): https://www.easa.europa.eu/newsroom-and-events/news/minimum-cockpit-occupancy-easa-issues-revised-safety-information-bulletin
- United 800, Boston → Denver (23/12/2026): audio de control publicado por WCVB; Fox Business; AvWeb. Todavía no hay informe oficial.

Las recreaciones y los esquemas son ilustrativos y van rotulados «RECREACIÓN». Las imágenes de apoyo son de Pixabay y no corresponden al vuelo ni a su tripulación. Páginas del informe de la CIAIAC con su fuente. Ni nombres de la tripulación ni audio real de cabina. Música y efectos originales de Jager Aviación.

#aviación #seguridadaérea #CIAIAC #Sevilla #documental

**Etiquetas:** piloto incapacitado, copiloto inconsciente, avión sin piloto, Fráncfort Sevilla, A321, CIAIAC IN-001/2024, puerta blindada cabina, regla de las dos personas, EASA, United 800, seguridad aérea, incidentes de aviación, Jager Aviación

**Comentario fijado (publicar y fijarlo al salir):**
Una puerta pensada para que nadie entre sin permiso… y un piloto que se queda fuera de su propio avión. ¿Tú crees que debería volver la regla de las dos personas en cabina de forma obligatoria? 👇

**Pantalla final:** últimos 20 s; vídeo recomendado (el último publicado del canal) + suscripción. La locución dice «Te dejo aquí otra historia del canal», sin nombrar ninguna.
**Tarjeta:** a las 8:25 («¿Por qué?») [PENDIENTE: el vídeo lo elige Christian].
**Lista de reproducción:** [propuesta] «Accidentes por factor humano».
**Subtítulos (subirlos en YouTube Studio → Subtítulos → Español → Subir archivo → «Con tiempos»):** `SUBTITULOS_v6.es.srt`. 253 bloques, castellano, el texto de la locución final (fecha: «23 de diciembre»), como máximo 2 líneas de 42 caracteres, tiempos palabra a palabra sacados de la voz final (faster-whisper). Se regenera con `python3 MONTAJE/srt_v2.py`.
**Créditos completos:** `CREDITOS_IMAGEN.txt` (y la tarjeta final del vídeo).

## Revisión de fase
- **¿Es profesional?** Sí. Los capítulos salen de los tiempos reales del montaje (`plan_v2.py` con la voz alineada; total 13:49). Cada fuente lleva su enlace oficial y lo de prensa va marcado como tal.
- **¿Lo harían así los grandes?** Sí: una promesa por pieza (título = tiempo y destino, miniatura = puerta o soledad), comentario fijado con pregunta de opinión y sin clickbait que el vídeo no cumpla.
- Fecha del cap. 5 corregida en la v6 (23/12/2026). Revisado: ninguna frase, rótulo, descripción ni comentario dice «Nochebuena» ni «24».
