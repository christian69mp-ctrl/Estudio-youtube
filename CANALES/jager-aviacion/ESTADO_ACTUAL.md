# ESTADO ACTUAL — Jager Aviación

Actualizado: 2026-10-23

- Situación del canal: **Activo** [DATO CHRISTIAN, 2026-10-22].
- Proyecto activo: ninguno. Los dos guiones del PED-01 están listos para el editor.
- Fase: —
- Último punto de trabajo: inventario público y análisis de competencia (2026-10-23) → `METRICAS/ANALISIS_PUBLICO_2026-10-23.md`.
- Siguiente paso concreto: conseguir enlace del canal e inventario de vídeos publicados.

## Proyectos
| ID | Título de trabajo | Estado | Siguiente paso |
|---|---|---|---|
| 2026-10-23_japan-airlines-123 | JAL 123 | guion listo para editor | título y miniatura |
| 2026-10-23_spanair-jk5022 | Spanair JK5022 | guion listo para editor | título y miniatura |

## Bloqueos
- Sin datos de YouTube Studio (impresiones, CTR, retención, fuentes de tráfico).

## 2026-12-06 — Sesión propia (D-SESION-JA)
- Objetivo: reserva de vídeos de montaje propio para publicar desde enero de 2027.
- Publicados desde octubre: Japan Airlines 123 (27/11; CTR 2,4 %, 7:18 de media, 1.º de 10).
- Spanair JK5022: ya montado por Pixelido [DATO CHRISTIAN, 06/12; interpretación de «ya están hechos», confirmar] → reserva para enero.
- Propuestos (IDEAS): JA-I005 Erebus (recomendado), JA-I006 Qantas 32, JA-I007 Concorde.
- Bloqueos: créditos de ElevenLabs (CM los gasta también); conector de ElevenLabs sin permiso para consultar el saldo; voz del canal por elegir (Javier era de Pixelido).
- Tema elegido: Erebus (JA-I005) → `VIDEOS/2026-12-06_air-new-zealand-901-erebus/`, guion v1 escrito. Voz: Pepe García (D-VOZ-JA).
- 07/12: **Erebus v2 aprobado → listo** (reserva para enero de 2027). Pendiente: miniaturas (prompt en `MINIATURAS/PROMPT_GEMINI.txt`) y fecha. Siguiente: próximo vídeo del canal aplicando D-MONTAJE-JA-2 y -3.

## 2026-12-16 — Verticales TikTok/IG (chat Operaciones Muse)
- Serie Erebus en vertical (todos en Drive con ficha; orden ORDEN_2026-12-16_verticales-tanda-2), un vídeo al día a las 19:00 (@jageraviacion + @jager_aviacion): 01 gancho (16/12) · 02 El avión no falló (17/12) · 03 La corrección de madrugada (18/12) · 04 Whiteout (19/12) · 05 Seis segundos (20/12) · 06 Letanía de mentiras (21/12).
- Código: `VIDEOS/2026-12-06_air-new-zealand-901-erebus/VERTICAL/` (montar_vertical.py, montar_verticales.py). Fichas en `VERTICAL/FICHAS/`.
- Tanda 3 (18/12, formato nuevo con gancho a pantalla completa en el segundo 0, 32–36 s): 07 Ruta de sus hijas (22/12) · 08 Precisión impecable (23/12) · 09 Fotos de los pasajeros (24/12) · 10 La cinta (25/12) · 11 40 años después (26/12). En Drive con ficha; orden ORDEN_2026-12-18_aviacion-verticales-tanda-3. El 09 lleva fotos de sustitución de la Antártida (pf8388022, px42743).
- Siguiente: del 27 al 31/12, de otro largo del canal (Spanair, easyJet), cuando sus chats los tengan.

## 21/12/2026 · Plan de enero rehecho (CORRECCIÓN de Jager del 21/12, vía Muse)
- Aviación es el foco principal y los largos van primero. Cada largo lleva como máximo 1 vertical de apoyo, sacado del propio largo (0 créditos). Se eliminan los verticales de relleno del 6 al 10/01 y los nativos de Copacabana y Abuya.
- Propuesta enviada a Muse (pendiente del ok de Christian):
  - sáb 2/1: largo polizones (gancho Abuya) + 1 vertical.
  - mar 5/1: largo MH370 + 1 vertical.
  - Opcional, sáb 9/1: tercer largo, Qantas 32 o Air India 171.
- Créditos [estimación]: ~10.000 (8.000 con MH370 de 8–9 min); con el tercer largo, ~13.500.
- Cada ficha nueva debe defender por escrito el clic, la permanencia y la suscripción, y pasar todas las puertas de la corrección.
- Siguiente paso: esperar el ok de Christian vía Muse y, después, investigar los polizones (datos FAA y casos documentados).

## 21/12/2026 (noche) · Producción de enero aprobada (APROBADO_2026-12-21)
- Aprobado: polizones el 02/01, MH370 de 9 min el 05/01, un vertical por largo sacado del propio largo. Qantas 32 queda según los créditos.
- Hecho:
  - Polizones: investigación, guion v1, bloques de voz, ficha y miniaturas A/B.
  - MH370: guion v2 de 9 min, ficha y miniaturas A/B.
  - Animaciones nuevas en tecnica_ja2.py (polizones) y tecnica_ja3.py (MH370).
- BLOQUEO: ElevenLabs sin créditos (21/12, 19:50). Avisado a Muse.
- Siguiente paso, cuando haya créditos: voz de polizones, Whisper, escenas.py, montaje, vertical, Drive y vidIQ. Después, lo mismo con MH370.
- 21/12 (20:10): reempaquetado de Spanair y Erebus entregado en Drive (REEMPAQUETADO_21-12.txt). Learjet 60 Florida: paquete enviado a Muse.
- Nuevo orden de producción, de Muse con la delegación: MH370 → Learjet → polizones. Air India 171 queda vigilado hasta su informe final.
- Learjet: hay que contrastar el preliminar de la NTSB antes de la voz (ntsb.gov está bloqueado desde aquí).

## 21/12/2026 (22:20) · Enero LISTO en Drive
- MH370 (sáb 02/01, 19:00): carpeta 16 y Short V18 a las 19:30. 10:33.
- Learjet 60 (mar 05/01, 19:00): carpeta 17 y Short V19. 7:50. Contrastado con el preliminar de la NTSB.
- Polizones (sáb 09/01, 19:00): carpeta 18 y Short V20. 8:21.
- Créditos de ElevenLabs gastados: ≈12.020.
- Enlaces de vidIQ (privados, solo en Drive). Caducan hacia el 28/12 y se renuevan con el uploadId:
  - MH370: 38c31664-c8d8-4b09-8fcc-784486051a4d
  - Learjet: 965870ce-2e30-46fb-8f3e-e73305f56cec
  - Polizones: fbebe5c3-e987-4108-bde2-aa4ca2ee7532
- Pendiente:
  - renovar los enlaces si Jager no descarga antes del 28/12;
  - comprobar el estado de la búsqueda del MH370 antes del 02/01;
  - Air India 171, vigilar el informe final;
  - Qantas 32, según los créditos. → HECHO (ver entrada de las 23:30).

## 21/12/2026 (23:30) · Shorts extra + Qantas 32 LISTOS en Drive
- Shorts de apoyo extra (orden de Muse: 2–3 por largo, a las 13:00 de los días siguientes), cortados del largo, 0 créditos:
  - V21 dom 03/01 y V22 lun 04/01 (MH370);
  - V23 mié 06/01 y V24 jue 07/01 (Learjet);
  - V25 dom 10/01 y V26 lun 11/01 (polizones).
  - IDs en DRIVE_IDS_ENERO.md.
- Qantas 32 (mar 12/01, 19:00):
  - carpeta 19 con ficha, miniaturas A «+80 ALARMAS» y B «NO SE APAGABA» y enlace de vidIQ (uploadId fda8c676-43bc-4d49-b004-39dffd012274);
  - vídeo de 5:34; voz 2.449 créditos;
  - Shorts V27 (12/01 19:30), V28 (13/01 13:00) y V29 (14/01 13:00);
  - nuevo módulo tecnica_ja5.py (A380, avisos, Singapur, pista, motor, tubería).
- Créditos de ElevenLabs para aviación: ≈14.470 gastados de ≈16.000.
- Pendiente:
  - aprobación de Muse para Qantas;
  - renovar los enlaces de vidIQ si Jager no descarga antes del 28/12;
  - comprobar el MH370 antes del 02/01;
  - Air India 171.

## 22/12/2026 (13:00) · «Por qué el avión hace ese ruido» LISTO en Drive
- Formato «porqués» (hipótesis, referencia @resultaaquee) con el ángulo del canal: cada sonido, con un informe de la NTSB.
- 5 sonidos y no 8: la reducción de empuje, los «ding» y la APU se quitaron por falta de fuente primaria (ICAO y FAA bloqueados en esta red).
- 5:42. Carpeta 20 con FICHA_VIGENTE. Shorts V30 (23/12 19:30), V31 (26/12 13:00) y V32 (27/12 13:00), con subtítulo de una palabra y corte cada 2,4 s como máximo (D-ESTUDIO-038).
- Voz: 2.489 créditos (de los 3.000 extra).
- Nuevos módulos: tecnica_ja6.py; vertical_ja.py con las opciones una_palabra y cortes.
- Pendiente: confirmación de fecha por Muse (propuesta 23/12; alternativa 26/12).
- 22/12 13:00: Muse emite ORDEN_2026-12-22_AVI-ruidos-del-avion-23-12.
  - Largo: miércoles 23/12 a las 19:00.
  - Shorts: V30 el 23/12 a las 19:30, V31 el 26/12 a las 13:00 y V32 el 27/12 a las 13:00.
  - Si Jager no lo programa antes del 23/12 a las 17:00, pasa al 26/12.
  - Cabina y modo avión siguen en espera hasta tener los datos de este vídeo.

## 22/12/2026 (21:15) · Aloha 243 + recopilatorio + Shorts de Erebus LISTOS en Drive
- **Aloha 243** (mar 29/12 19:00): montaje con mundo continuo (tecnica_ja7), 4:27, ficha con puerta viral, miniaturas A «SIN TECHO» / B «NO DIJO NADA». Shorts V33 (29/12 19:30), V34 (30/12 13:00), V35 (01/01 13:00). Carpeta 21. Voz ≈1.930 créditos de los 3.000 extra.
- **Recopilatorio 4 decisiones** (mié 30/12 19:00): ruidos + easyJet + A220 + Erebus con rótulos «VUELO N DE 4», 32:54, 0 créditos (ElevenLabs rechazó la locución de enlace, código 411; se usaron rótulos). Carpeta 22.
- **Erebus**: V09 y V11 recortados y subidos a la carpeta del largo; fichas 07/09/11 con la línea de YouTube Short.
- **Ruidos**: ficha v2 con puerta viral y V30–V32 v2 subidos como «_v2» (los antiguos no se pudieron enviar a la papelera: el conector pide una aprobación que nadie responde en este chat).
- Siguiente: renovar enlaces vidIQ antes de caducar (MH370/Learjet/polizones/Qantas ~28/12; Ruidos, Aloha y recopilatorio ~29/12). Pendiente de Jager: listas de reproducción y vídeo relacionado de cada Short al largo más fuerte.
- 22/12 (21:20) · D-ESTUDIO-041 aplicada:
  · Aloha y el recopilatorio llevan en la ficha la estrategia del guion y los 5 títulos candidatos.
  · El recopilatorio tiene título nuevo y miniatura A nueva.
  · Escaparate auditado: descripción con «MisterTops», una sola lista con un vídeo repetido, banner sin frecuencia. Los cambios están listos en Drive para que los aplique Jager.
- 23/12 (09:40) · MOTOR 2 hecho (tecnica_ja8).
  · Gancho de Ruidos en antes/después, en Drive (1-TYg8EnLQeWDfawNIsnXaWHGB5zwaSTA).
  · Aloha 243 v2 renderizada y subida a vidIQ (uploadId e0267614-49e9-438f-8490-c38a610b185c; el enlace caduca hacia el 30/12 a las 08:30 UTC). Está en la carpeta 21 como ENLACE_MP4_v2_MOTOR2.
  · Pendiente: que Muse confirme si se publica la v2 o la v1.
- 23/12 (09:50) · AUDIO medido con ebur128 (orden de Muse).
  · Todo lo entregado está entre −13,8 y −14,6 LUFS.
  · Aloha v2 MOTOR2 estaba a −21,3 LUFS: se usó mezcla.wav, que está sin normalizar. Corregida a −14,0 LUFS con pico −1,9 dBTP y subida como ENLACE_MP4_v3_AUDIO_OK_USAR_ESTE (carpeta 21; uploadId e93a8ad7-4f40-4191-ac26-150d0792355c).
  · V25 tenía un pico real de +1,4 dBTP: corregido y subido como «V25_11-horas-vivo_AUDIO_OK_USAR_ESTE».
  · Los montar_v2 toman ahora el audio del montaje final ya normalizado.
  · Muse decide publicar Aloha v2 el 29/12 y pide rehacer Learjet, polizones y Qantas con el motor 2 antes del 30/12.
- 23/12 (11:10) · MOTOR 2.0 (D-ESTUDIO-042) aplicado.
  · Nuevos módulos y herramientas: tecnica_ja9 (globo 3D three.js, tipografía cinética), audio_ja (SFX ja8/ja9), LUT del canal, montar_v2_comun (cadena común con medición y normalización) y vertical_ja (foco «auto»).
  · Learjet, polizones y Qantas v2 en Drive (enlaces de vidIQ hasta el ~30/12, con 3 ganchos y ficha cada uno).
  · Audio: Learjet −14,4 LUFS / −1,3 dBTP; Qantas −14,4 / −1,2; polizones −14,0 / −1,8.
  · Renovación de enlaces: 27/12 (cubre las v2) y 02/01. Polizones y Qantas necesitarán una 3.ª ronda hacia el 08/01.
- 23/12 (17:20) · D-ESTUDIO-043.
  · Auditadas las v2: tenían planos quietos de más de 4 s (Learjet 11, polizones 13, Qantas 8, Aloha 1).
  · v3 con «cámara viva» (tecnica_ja9.activar_camara_viva, VERSION=v3).
  · Aloha v3 entregada en la carpeta 21 como ENLACE_MP4_v4_MOTOR3D_USAR_ESTE: 0 planos quietos, −14,0 LUFS, pico −1,9; vidIQ 17993385-d42e-4527-a6ef-d4c02ad5b146; el enlace dura hasta el 30/12.
  · Miniatura B en 3D de Aloha: aloha_B3D_como-aterrizo.jpg.
  · Siguen en render las v3 de Learjet, polizones y Qantas.
- 23/12 (19:30) · Las 4 v3 de D-ESTUDIO-043 están entregadas: Aloha, Learjet, polizones y Qantas.
  · Auditoría a 5 fps: 0 planos quietos de más de 4 s en las cuatro. En Learjet, un mapa final de 9 s se arregló con zoompan.
  · Audio: −14,0 LUFS en las cuatro; pico entre −1,7 y −1,9 dBTP.
  · Miniatura B en 3D (three.js) en cada carpeta, para la prueba A/B contra la A.
  · Renovación del 27/12 actualizada con los IDs de las v3.

## 23/12 noche · UA652 Las Vegas (PRIORIDAD 1, largo sáb 26-12 19:00)
- LISTO: investigación, guion (3 bloques, ~4:45), 3 miniaturas 3D propias (A «¿CASI TOCA?», B «¿Y REMONTA?», C «RÁFAGAS 80 KM/H»), ficha con 5 títulos frente al top 5 (recomendado «Este avión ya había aterrizado… y volvió a despegar»). Drive carpeta 23.
- BLOQUEADO: voz. El conector de ElevenLabs pide reconectarse con más permisos (error al consultar el saldo) y además faltaban créditos (~3.600 caracteres). En cuanto vuelva: voz Pepe García → Whisper → escenas 3D (aterrizaje.html) → render v3 → LUFS → vidIQ → Drive.
- Erebus pasa a dom 27-12 19:00 (verticales 27-12 19:30, 28-12 13:00, 29-12 13:00).
- 23/12 (21:20) · Plan de Muse aplicado (orden: UA652 → Erebus → Aloha → enero el resto).
  · Erebus v3b entregada (carpeta del largo): banco 31 % → 17 % con 7 escenas propias alternadas (globo, cabina, globo Ross, cronología, mapa NZ→Londres, cronología 1979→2019, globo a Japón), cámara viva (también en los POV de whiteout), 0 quietos > 4 s, −14,8 LUFS / −2,3 dBTP. Ficha con fecha dom 27-12 19:00 y verticales movidos.
  · Aloha v3 retocada: banco 25,6 % → 20 % (puente final a JAL 123 en globo 3D), −14,0 / −1,8, 0 quietos.
  · D-044: patrón del nicho (top de la API) en ESTILO.md; 3 miniaturas «captado por cámara» para Erebus (C1 ¿LO VES?, C2 TODO BLANCO, C3 6 SEGUNDOS) y Aloha (C1 ¿Y EL TECHO?, C2 SIN TECHO, C3 A 24.000 PIES).
  · Pendiente: voz del UA652 (ElevenLabs: reconectar conector + créditos). Learjet, polizones y Qantas (stock) en enero.
- 23/12 (21:30) · D-ESTUDIO-047 (≥75 % 3D real con cámara 3D; banco ≤25 %; novedad 3D por pieza). Inventario enviado a Muse: solo el UA652 cumplirá (three.js entero). Erebus 7 %, Aloha 5 %, Learjet 5 %, polizones 2 %, Qantas 4 % de 3D real; recopilatorio y MH370 ~0 %. Propuesto: UA652 → Aloha 3D (antes del 29/12) → Erebus aplazado y rehecho (o publicar la v3b el 27 si Muse/Christian lo deciden) → recopilatorio fuera de fecha o eximido → enero en orden de fecha. PARA_CHRISTIAN_SUBIR_HOY.txt dejados en las carpetas de Erebus y Aloha (A/B aprobados por Muse).
- 23/12 (22:20) · ALOHA 3D ENTREGADA (dom 27/12 19:00): 100 % 3D real (aloha3d.html), 0 % banco, 0 quietos > 4 s, −14,0 LUFS / −1,6 dBTP. Carpeta 21 con ENLACE y PARA_CHRISTIAN_SUBIR_HOY_3D. Siguiente: Erebus 3D (erebus3d.html + escenas_3d.py ya escritos, 100 % 3D en la línea de tiempo), entrega antes del 28/12 13:00.
- 24/12 (02:10) · EREBUS 3D ENTREGADA (mar 29/12 19:00): 100 % 3D real (erebus3d.html), 0 % banco, 0 quietos, −14,1 LUFS / −2,6 dBTP, 274 MB. Verticales 3D V07/V09/V11. Pendiente: UA652 (voz) y, desde el 29/12, MH370, Learjet, polizones y Qantas en 3D; separadores 3D del recopilatorio (30/12).
- 24/12 (02:40) · Recopilatorio (30/12): montada la versión con apertura, separadores y cierre en 3D y Erebus 3D como vuelo 4 (montar_recopilatorio_3d.py). PARADO: la revisión de banco (D-047 ampliada) encuentra logos de aerolíneas en las piezas publicadas 1-3 (Air Berlin, Ryanair, Lufthansa, FedEx, AirAsia, SWISS). Propuesto a Muse: a) quitarlo del 30/12 y hacer en enero un recopilatorio solo con piezas 3D (recomendado); b) desenfocar los logos; c) tal cual. Esperando decisión.
- Verticales con fechas DEFINITIVAS (Muse, 24/12): Aloha V33 27/12 19:30 · V34 28/12 13:00 · V35 29/12 13:00; Erebus V07 29/12 19:30 · V09 30/12 13:00 · V11 01/01 13:00.
- 24/12 (05:40) · MH370 3D ENTREGADO (sáb 02/01 19:00)
  - Resultado: 100 % 3D real (aloha3d.html en modo noche, fondo marino y grabadoras; globo con rutas y 7 arcos), 0 % banco, 0 planos quietos de más de 4 s, −14,0 LUFS / −1,6 dBTP, 198 MB.
  - vidIQ: 4eeeb88d-3767-4b28-9ce9-c894983ce1b5. El enlace caduca el 31/12; la tarea del 27/12 ya incluye este ID para renovarlo.
  - Drive, carpeta 16: ENLACE_MP4_3D_USAR_ESTE_mh370.txt y PARA_CHRISTIAN_SUBIR_HOY_3D.txt.
  - Verticales 3D V18, V21 y V22 subidos a sus carpetas con el sufijo _3D_USAR_ESTE y portada.
  - Búsqueda comprobada el 24/12: sin hallazgo.
  - Siguiente: UA652 (cuando haya voz) → recopilatorio 3D (07/01) → Learjet 3D (05/01).
- 24/12 (08:40) · LEARJET 3D ENTREGADO (mar 05/01 19:00)
  - Resultado: mundo propio learjet3d.html. 100 % 3D real, 0 % banco, 0 planos quietos de más de 4 s, −14,0 LUFS / −1,6 dBTP, 271 MB.
  - vidIQ: 64f6a1c7-b9dc-4d32-9e3e-b5da20f31e15.
  - Drive, carpeta 17: ENLACE_MP4_3D_USAR_ESTE_learjet.txt y PARA_CHRISTIAN_SUBIR_HOY_3D.txt.
  - Verticales 3D V19, V23 y V24 subidos a sus carpetas.
  - Tareas de renovación del 27/12 y del 02/01 actualizadas con los ID 3D de MH370 y Learjet.
  - Recordatorio el 01/01 a las 10:00 para volver a comprobar la búsqueda del MH370.
  - Siguiente: polizones 3D (09/01) → Qantas 3D (12/01). El UA652 y el recopilatorio, en cuanto haya voz.
- 24/12 (10:10) · POLIZONES 3D ENTREGADO (sáb 09/01 19:00)
  - Resultado: mundo propio polizones3d.html con corte en rayos X. 100 % 3D, 0 % banco, 0 planos quietos, −14,0 LUFS / −1,7 dBTP, 271 MB.
  - vidIQ: 090457f6-55d5-495c-88db-2fe0c942240a.
  - Drive, carpeta 18: ENLACE_MP4_3D_USAR_ESTE_polizones.txt y PARA_CHRISTIAN_SUBIR_HOY_3D.txt.
  - Verticales 3D V20, V25 y V26 subidos.
  - Pendiente: confirmación de Muse para cambiar la miniatura A por la B3D.
  - Qantas 3D (qantas3d.html) en render.
  - Disco lleno a las 08:30: borré renders locales ya sustituidos (SALIDA_V2/V3 de Aloha, Learjet, Polizones y Qantas; SALIDA_V3 de Erebus; recopilatorio antiguo), los intermedios de SALIDA_3D y la caché 3D anterior a las 07:45. Todo se puede regenerar con los scripts. Los finales 3D se conservan.
- 24/12 (12:30) · QANTAS 3D ENTREGADO (mar 12/01 19:00)
  - Resultado: mundo propio qantas3d.html. 100 % 3D, 0 % banco, 0 planos quietos, −14,0 LUFS / −1,6 dBTP, 233 MB.
  - vidIQ: 83433572-f981-4ca0-ba9c-9726dc6a8bc5. Drive, carpeta 19: ENLACE y PARA_CHRISTIAN_3D.
  - Verticales 3D V27, V28 y V29 subidos.
  - Con esto, todos los largos de enero (MH370, Learjet, Polizones, Qantas) están en 3D.
  - Renovaciones de vidIQ programadas el 27/12, el 02/01 y el 08/01 (nueva: trig_01M2Q7kB5u8YjYzNxqc23c6G).
  - Pendiente: UA652 y recopilatorio 3D (07/01), los dos bloqueados por la voz de ElevenLabs (reconectar el conector y recargar créditos).

### 24/12 · 21:45 — Verticales _v2 con rótulo final (orden de Operaciones Muse)
- 18 verticales pendientes (Aloha V33-35, Erebus V07/09/11, MH370 V18/21/22, Learjet V19/23/24, Polizones V20/25/26, Qantas V27-29) con rótulo final de ~1,5 s «VÍDEO COMPLETO EN EL CANAL» + título corto del largo. Herramienta: ESTUDIO/herramientas/video/montaje/rotulo_final_ja.py.
- Fichas de vertical con línea «RELACIONADO: … · COMENTARIO FIJADO: …». En Drive: mp4 _v2 + FICHA_aviacion_NN_v2.txt en cada carpeta (IDs en DRIVE_IDS_ENERO.md).
- Briefs D-ESTUDIO-048 subidos (7 carpetas). Pendiente: revisar MINIATURA_A/B_MUSE.jpg cuando aparezcan.

### 26/12 · Ruidos: títulos cambiados en Studio por un tercero (aviso de Operaciones Muse)
- Largo, ahora: «Ese ruido del avión que te asusta... explicado por un piloto ✈️». FALSO: no consta piloto en IDENTIDAD/ESTILO/DECISIONES; la locución es sintética (ElevenLabs, Pepe García, D-VOZ-JA) y el guion se basa en informes oficiales (NTSB DCA12IA096).
- Short, ahora: «El ruido del A320 que asusta a todos (y es buena señal) ✈️». «A320» correcto; «es buena señal» exagera: el guion dice «casi siempre es normal», y en el caso narrado era el aviso de una avería.
- Propuestas enviadas a Muse; no se toca nada publicado (decide Christian).

### 26/12 · D-ESTUDIO-049 · Aloha y Erebus en versión PELÍCULA (APROBADAS por Operaciones con delegación de Christian)
- Aloha (dom 27/12 19:00): ENLACE_MP4_PELICULA_USAR_ESTE (carpeta 21) · vidIQ 647e9883-52e7-403a-9217-f7a8d5dfbadf. Aprobado 14:15 (APROBADO_2026-12-26_1415).
- Erebus (mar 29/12 19:00): ENLACE_MP4_PELICULA_USAR_ESTE · vidIQ b040e42e-9739-4a8c-8c18-6ec8c349a577, con corrección del whiteout quieto. Aprobado 15:10 (APROBADO_2026-12-26_1510).
- Los ENLACE 3D anteriores quedan como RESERVA_…_NO_USAR. Renovaciones vidIQ del 27/12, 02/01 y 08/01 actualizadas con los IDs nuevos.
- Siguiente: vídeos completos en película desde enero (MH370 02/01, Learjet 05/01, Polizones 09/01, Qantas 12/01; UA652 cuando haya voz). Herramientas: globo3d/logo3d.html, gancho_pelicula_ja.py.

### 26/12 (22:00) · Calendario nuevo (Christian vía Operaciones): todos los largos el SÁBADO a las 19:00; Shorts sábado 19:30 y 13:00 de los días siguientes
- Puerta D-ESTUDIO-055: Aloha y Erebus película DEVUELTOS (0 % material real, figuras primitivas). El domingo 27/12 NO sale Aloha.
- Sábado 02/01: Aloha 243 REFORZADO (informe NTSB AAR-89/03 de dominio público descargado en scratchpad, fotos CC de Wikimedia, mapa y cronología; fuera siluetas y planos de maqueta; ≥40 % material real). Entrega a Operaciones el jueves 31/12 antes de las 20:00, con puerta A+B.
- Pendiente de Operaciones: ¿librea visible en las fotos del informe oficial? ¿presupuesto vidIQ para 2-3 planos de recreación cinematográfica?
- Reserva (un sábado cada uno, reforzados): Erebus → MH370 → Learjet → Polizones → Qantas. UA652 sin voz.
- No enviar los Shorts V33-35/V07/V09/V11 actuales (salen de largos que no pasan la puerta).

## 2026-12-26 (noche) — D-ESTUDIO-058/059/060: alto de publicación y piloto de 12-15 min
- Aloha 243 reforzado: el 3D pobre que quedaba (cilindro, ala, remaches, avión de bloques) se ha sustituido por páginas reales del informe NTSB AAR-89/03: p. 10, aproximación con flaps 5 y 170 nudos; fig. 4A; fig. 5, cronología de avisos desde 1970; conclusiones 12 y 13. Las etiquetas de las marcas llevan ahora fondo oscuro (tecnica_ja10). Dura 4:28, así que no vale como piloto de D-059 → **RESERVA**. Commit c30647b.
- Encargo de Operaciones: el largo piloto será el vídeo entero de 12-15 min sin voz, más 3 Shorts de curiosidad. No se produce nada sin aprobación, en este orden: doc 1 (3 referencias de más de 1 M), doc 2 (ficha), doc 3 (guion), doc 4 (guion visual plano a plano), escena de prueba con puerta B+ y montaje.
- Enviado a Operaciones (26/12 ~23:30):
  - Candidato recomendado: «Solo en la cabina», con United 800 (24/12, copiloto incapacitado) y Lufthansa Fráncfort–Sevilla 2024 (10 min sin nadie consciente a los mandos; informe de la CIAIAC). Competencia: 1 largo de más de 200 K, así que no está quemado.
  - Alternativas: power banks (Pelita Air, 24-25/12) y turbulencia Ryanair–Tenerife (informe del BEA del 13/12).
  - Shorts propuestos: cargador · piloto en el baño · luces al aterrizar.
- Siguiente paso: esperar la elección de tema de Operaciones y hacer después el doc 1. Pendiente: cifras de competencia de los Shorts (cuota de la API de YouTube agotada, 429).
- 26/12 23:30: render 3 de Aloha reforzado terminado, con el logo después del gancho. Resultado: 268,4 s, −14,0 LUFS / −1,8 dBTP y 0 planos quietos de más de 4 s. Ya no queda 3D de bloques. El archivo está en local, en MONTAJE/SALIDA_DOC/aloha243_reforzado.mp4 (no va a git); este entorno es efímero y el render puede perderse, pero se regenera con montar_doc.py más el empalme del logo. No se sube: alto de publicación D-058. Sigue en RESERVA.
- Piloto «Solo en la cabina»: docs 1-2 aprobados, con el título «10 MINUTOS sin piloto despierto rumbo a Sevilla» y la miniatura A «NO ABRE». Estructura del doc 3 hecha. Bloqueado por el PDF de la CIAIAC (Christian pasará el enlace). Wikimedia: esperar el turno que da Operaciones.
- 27/12 09:02 UTC: desactivadas (enabled=false, no borradas) las 3 tareas de renovación de vidIQ: trig_01WBaqPaNzKzBpTJLpZxFTEi, trig_01VdZyYcT9rV4VCyERz9PM2B y trig_01M2Q7kB5u8YjYzNxqc23c6G, por indicación de Operaciones (D-058/D-054). No se renueva ni se sube nada a Drive; si una pieza de reserva se reaprovecha, se vuelve a renderizar con el estándar nuevo.
- 27/12: guion v1.1 de «Solo en la cabina» (≈11:10). Los datos que dependen del informe van marcados [PENDIENTE PDF]. Christian subirá el PDF de la CIAIAC a Drive (www.transportes.gob.es da 404 también a la IP de Operaciones).
- 27/12: D-ESTUDIO-062. Cinco fases, cada una con el visto bueno de Operaciones: (1) investigación y sentido, (2) guion definitivo, (3) guion visual con cada plano motivado, (4) guion sonoro plano a plano con banco y auditoría, (5) montaje. Ningún render completo antes de aprobar las fases 3 y 4; plazo de días.
  «Solo en la cabina» está así:
  - fase 1: hecha, menos el cotejo con el PDF de la CIAIAC;
  - fase 2: guion v1.1, que pasará a definitivo con el PDF;
  - fase 3: DOC4_GUION_VISUAL v1, enviado a revisión;
  - fase 4: pendiente de ESTUDIO/SFX_BANCO; la columna de sonido del doc 4 es su borrador.

## 2026-12-27 (tarde) — «Solo en la cabina»: fases 2-4
- PDF de la CIAIAC leído entero → guion v2 (≈2.140 palabras, 14:34 con la pantalla final a 160 ppm). Todo verificado con la página del informe. **Fase 2 APROBADA por Operaciones.**
- Fase 3: DOC4 v2 (168 filas) y fase 4: DOC5, guion sonoro. Los dos salen de `MONTAJE/plan_v2.py`, la fuente única del montaje. Auditoría SFX: CUMPLE (79 distintos, 7 familias). Pendientes del OK de Operaciones.
- Siguiente: con el OK de las fases 3 y 4, construir los gráficos nuevos (puerta D4-D8, G46, NEWTON, RADIO, INDIC, C12, EASA, CIFRAS, CUATRO, SPLIT y globo G_GOTOR). Después, el montaje completo sin voz, que se manda antes de renderizar la versión final. Música provisional hasta que Christian decida.
- 27/12 (17:45): **fases 3 y 4 APROBADAS** (con la condición de poner la fuente en CIFRAS y CUATRO, ya cumplida). **Montaje v2 completo sin voz** enviado a Operaciones por enlace privado de vidIQ: `MONTAJE/SALIDA_V2/solo_cabina_v2_sin_voz.mp4`, 14:36, −14,4 LUFS, solo en local. Control en `MONTAJE_V2_CONTROL.md`. Siguiente: revisión de Operaciones → aprobación de Christian → voz. Música provisional.
- 27/12 (19:08): **voz grabada** (Pepe García, autorizada por Christian a través de Operaciones) y **MP4 final con voz** enviado a Operaciones por enlace privado de vidIQ: `MONTAJE/SALIDA_V3/solo_cabina_final_con_voz.mp4`, 13:42, −14,5 LUFS, solo en local. Pendiente: revisión de Operaciones, decidir la frase de Helios (ese vídeo aún no existe) y la música definitiva (decide Christian). Nada publicado.
- 27/12 (19:30): **final con voz v2** enviado (`MONTAJE/SALIDA_V3/solo_cabina_final_con_voz_v2.mp4`, 13:42, −14,5 LUFS). Lleva los 3 ajustes de Operaciones (banda ancha como cama, gráficos sin cajas vacías, 145-146 sin recortar) y el cierre sin Helios (GUION v2.1). Sustituye a la versión de las 19:08. Pendiente: revisión de Operaciones y música definitiva (Christian).
- 27/12 (19:50): **final con voz v3** enviado a Operaciones para pasárselo a Christian (`MONTAJE/SALIDA_V3/solo_cabina_final_con_voz_v3.mp4`, 13:45, −14,5 LUFS, solo en local). Corrección de veracidad sobre la puerta (GUION v2.2), créditos «Música: Jager Aviación (original)» y rejilla de «PRIMERA CRISIS» visible. Pendiente: aprobación de Christian y música definitiva. Nada publicado.
- 27/12 (20:14): **final con voz v4** enviado a Operaciones (`MONTAJE/SALIDA_V3/solo_cabina_final_con_voz_v4.mp4`, 13:48, −14,5 LUFS, solo en local). Lleva la marca pedida por Christian: logo en la tarjeta final, stinger de logo en los capítulos, animación de marca de 1,5 s tras el gancho y sin marca de agua. También 3 momentos «sorpresa» (10:32:06, 488 N y la puerta). Sustituye a la v3. Pendiente: aprobación de Christian y música definitiva.
- Norma de marca (Christian, vía Operaciones, 27/12): logo real animado en la tarjeta final (nunca el nombre solo en texto), stinger de logo de 0,6-0,8 s en las tarjetas de capítulo y animación de marca tras el gancho. **Sin marca de agua**: la pone Christian en YouTube Studio.
- 27/12 (21:30): **final con voz v5** enviado a Operaciones (`MONTAJE/SALIDA_V3/solo_cabina_final_con_voz_v5.mp4`, 13:48, −14,5 LUFS, solo en local). Sustituye a la v3 y la v4. Lleva la revisión completa de Operaciones: documento traducido (solo 4 planos de página real), texto ≥ 36 px, tipografía de ESTILO.md (Barlow Condensed y B612), menos repetición y momentos sorpresa, además de la marca. Pendiente: aprobación de Christian y música definitiva.
- 27/12 (21:50): **v5b** (`MONTAJE/SALIDA_V3/solo_cabina_final_con_voz_v5b.mp4`) sustituye a la v5. Solo cambia una cosa: el contador de cifras (30 y 287, págs. 20 y 34) llega a su valor en 0,6 s, para que en una hoja de fotogramas no salgan cifras intermedias.
- 27/12 (22:12): **v5c** (`MONTAJE/SALIDA_V3/solo_cabina_final_con_voz_v5c.mp4`) sustituye a la v5b. Quita las bandas negras: el vídeo de la luna se escala para llenar el ancho y las páginas reales llevan de fondo la propia página desenfocada. Revisión de bordes por script en los 168 planos. Pendiente: aprobación de Christian y música definitiva.
- 27/12 22:32 · Solo en la cabina v5d entregada a Operaciones: fondo azul noche en los globos (filas 4,14,17,23,27,102,111,113,152); medición 11:40-12:05 a 10 fps: 0 fotogramas con borde negro. −14,5 LUFS. Pendiente: aprobación final y decisión de música de Christian.
- 27/12 22:34 · Solo en la cabina: v5c APROBADA por Operaciones (la v5d sobra). PUBLICACION.md lista. AVISO enviado: el United 800 fue el 23/12, no en Nochebuena; v6 propuesta (3 frases de voz + cap. 5), a la espera del OK.
- 27/12 22:54 · Solo en la cabina v6 entregada a Operaciones: fecha del United 800 corregida a 23/12/2026 (3 frases nuevas con Pepe García, B19-B20; cap. 5 «DOS AÑOS DESPUÉS»; rótulos 23 DIC). Misma estética que la v5c aprobada (globos con espacio negro). 13:49, −14,5 LUFS. Ficha de publicación actualizada a la v6. Pendiente: revisión de Operaciones y aprobación de Christian.
- 27/12 22:56 · Solo en la cabina: v6 APROBADA por Operaciones como versión final (enviada a Christian). Estado: listo (no programado). Pendiente de Christian: aprobación, música definitiva, tarjeta, fecha de publicación.
- 28/12 12:54 · Solo en la cabina v6s (v6 SIN subtítulos grabados, decisión de Christian del 28/12) entregada a Operaciones + SUBTITULOS_v6.es.srt (253 bloques) + PUBLICACION.md al día. Es la versión para programar.
- 28/12 13:51 · Solo en la cabina: OK de Christian (D-ESTUDIO-065). Sale el vie 01/01/2027 a las 19:00; lo sube él (v6s + .srt). PUBLICACION.md actualizada: título «205 pasajeros y NADIE a los mandos durante 10 minutos» con AVISO (son 205 personas: 199 pax + 6 trip.), miniaturas A «NADIE ABRE» / B «SE DESMAYÓ». Siguiente: fase 1 del casi choque sobre Canarias (falta el PDF IN-017/2026).

## Haneda JAL 516 · 28/12/2026, 21:40 (Madrid) · en producción, v1.9 montada
- Vídeo: `VIDEOS/2026-12-28_haneda-jal516/MONTAJE/SALIDA/haneda_jal516_v1.mp4`. Dura 11:33 y está a −14,5 LUFS. No está en git (533 MB); se rehace con `bash MONTAJE/SALIDA/final.sh`. El material de Pixabay está en el scratchpad de la sesión.
- Hechos: gancho y legibilidad aprobados por Operaciones; correcciones de hechos frente a la JTSB; suscripción en el 50 %; etalonado (LUT + noche); whiteout; silencio antes del choque; .srt `SUBTITULOS_v1.es.srt`.
- Pendiente:
  - primer fotograma y miniatura A con fotos de Commons (Operaciones, 29/12 08:00);
  - licencia de las figuras de la JTSB;
  - repetir el B+ con WSJ (hoy 2/5; `CONTROL_BPLUS.md`);
  - panel de ≥ 100 espectadores (D-082).
- Fecha: ya no es el 01/01 (D-083). Sale cuando pase todas las pruebas. No está listo.

## Haneda JAL 516 · 29/12/2026, 09:20 (Madrid) · v2.2 montada; espera el OK de Christian al paquete
- Vídeo: `MONTAJE/SALIDA/haneda_jal516_v1.mp4`. Dura 11:28 y está a −14,6 LUFS.
- Panel v2.1: la retención pasa (30 s 100 %, 60 s 91 %, payoff 73 %); el clic se queda en 73 %. La v2.2 aplica las correcciones de ese panel.
- Primer fotograma: plan B (Commons sigue bloqueado), con fuego real por la ventanilla, «10 MINUTOS» y «RECREACIÓN».
- Paquete PROPUESTO para Christian (en la FICHA):
  - título «Ardía con 379 dentro y la megafonía no funcionaba»;
  - miniatura A «10 MINUTOS» (guía + prompt para Gemini);
  - miniatura B «3 DE 8».
- Pendiente: OK de Christian al paquete; panel final; B+ con WSJ; licencia de las figuras de la JTSB. No está listo.

## Haneda JAL 516 · 29/12/2026, 21:45 (Madrid) · v2.3 montada con 3 planos 3D; espera la voz y el OK de Christian
- Planos 3D (D-087), aprobados por Operaciones: fila 1 ventanilla con fuego (= miniatura A), fila 2 pasillo con humo, fila 81 puerta con fuego por el ojo de buey. N.º 3 y n.º 4 descartados. Se cierran aquí los planos 3D de Haneda (PLANOS_3D.md).
- PROPUESTA A (Operaciones): miniatura `MINIATURAS/A_10_MINUTOS_3D.jpg` + título «Ardía con 379 dentro y la megafonía no funcionaba». Lo elige Christian.
- Vídeo: `MONTAJE/SALIDA/haneda_jal516_v1.mp4` (11:28, sin git; se regenera con `SALIDA/final.sh`). **No está listo** hasta el OK de Christian.
- Siguiente paso: la voz y el OK de Christian; después, el panel final y la comparación B+.
