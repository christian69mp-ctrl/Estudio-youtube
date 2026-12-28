# PUBLICACIÓN — «Solo en la cabina» (Jager Aviación)

Estado: **listo; sale el viernes 01/01/2027 a las 19:00 (Europe/Madrid)**. OK de Christian (D-ESTUDIO-065, 28/12). **Lo sube y lo programa Christian**: aquí no se publica nada.
Vídeo para programar: **v6s** (`solo_cabina_final_con_voz_v6s.mp4`, 13:49): la v6 aprobada **sin subtítulos grabados** (decisión de Christian, 28/12). Los subtítulos van aparte en `SUBTITULOS_v6.es.srt`. La v6 sustituyó a la v5c: Operaciones le retiró la aprobación el 27/12 porque decía «Nochebuena / 24-12» y el United 800 fue el 23/12/2026. Capítulos: tiempos reales de la v6/v6s (idénticos).

**Título (definitivo, Operaciones, D-053; corregido el 28/12):** 205 personas y NADIE a los mandos durante 10 minutos
(Sustituye a «205 pasajeros…», que no era exacto: 199 pasajeros + 6 tripulantes = 205 personas, informe CIAIAC, pág. 7.)

**Miniaturas finales (Probar y comparar en YouTube Studio):**
- **A · «NADIE ABRE»** (puerta, render de la puerta del vídeo): `ESTUDIO/MINIATURAS_PILOTOS/03_Aviacion_A_NADIE_ABRE.jpg`
- **B · «¿Y EL COMANDANTE?»** (cabina, círculo amarillo en el asiento vacío; imagen generada con IA por Christian, ilustrativa): `ESTUDIO/MINIATURAS_PILOTOS/04_Aviacion_B_Y_EL_COMANDANTE.jpg` (sustituye a «SE DESMAYÓ», 28/12)

Título y miniaturas reparten la promesa: el título dice cuánta gente y cuánto tiempo sin nadie a los mandos; la A, por qué no se podía entrar («NADIE ABRE»); la B, el asiento vacío del comandante («¿Y EL COMANDANTE?»).

**Descripción (copiar tal cual):**
17 de febrero de 2024. Un Airbus A321 vuela de Fráncfort a Sevilla con 205 personas a bordo: 199 pasajeros y 6 tripulantes. El comandante sale de la cabina para ir al aseo y, 36 segundos después, el copiloto se desmaya en su asiento. Durante unos diez minutos no hay nadie consciente a los mandos: vuela el piloto automático. Y la puerta blindada, desde fuera, no se abre al momento.

En este vídeo, minuto a minuto con el informe oficial de la CIAIAC: quién voló el avión, por qué la puerta tardó en abrirse, qué decidió la tripulación, por qué se quitó la regla de las dos personas en cabina y qué ha cambiado desde entonces. Y el caso del pasado 23 de diciembre en Estados Unidos.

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
Diez minutos sin nadie consciente a los mandos… y el comandante al otro lado de una puerta blindada pensada para que nadie entre sin permiso. ¿Crees que debería volver a ser obligatorio que siempre haya dos personas en la cabina? 👇

**Pantalla final:** últimos 20 s; vídeo recomendado (el último publicado del canal) + suscripción. La locución dice «Te dejo aquí otra historia del canal», sin nombrar ninguna.
**Tarjeta:** a las 8:25 («¿Por qué?») [PENDIENTE: el vídeo lo elige Christian].
**Lista de reproducción:** [propuesta] «Accidentes por factor humano».
**Subtítulos (subirlos en YouTube Studio → Subtítulos → Español → Subir archivo → «Con tiempos»):** `SUBTITULOS_v6.es.srt`. 253 bloques, castellano, el texto de la locución final (fecha: «23 de diciembre»), como máximo 2 líneas de 42 caracteres, tiempos palabra a palabra sacados de la voz final (faster-whisper). Se regenera con `python3 MONTAJE/srt_v2.py`.
**Créditos completos:** `CREDITOS_IMAGEN.txt` (y la tarjeta final del vídeo).

## Revisión de fase
- **¿Es profesional?** Sí. Los capítulos salen de los tiempos reales del montaje (`plan_v2.py` con la voz alineada; total 13:49). Cada fuente lleva su enlace oficial y lo de prensa va marcado como tal.
- **¿Lo harían así los grandes?** Sí: una promesa por pieza (título = cuántos y cuánto tiempo sin nadie a los mandos; miniatura A = la puerta, B = el desmayo), comentario fijado con pregunta de opinión y sin clickbait que el vídeo no cumpla.
- Fecha del cap. 5 corregida en la v6 (23/12/2026). Revisado: ninguna frase, rótulo, descripción ni comentario dice «Nochebuena» ni «24».
- Encaje título-descripción-comentario revisado el 28/12: las tres piezas hablan de los 10 minutos sin nadie consciente a los mandos; la descripción da el desglose 199 + 6 para que «205» no se lea mal. Aviso «pasajeros» → «personas» resuelto: título corregido por Operaciones el 28/12.
