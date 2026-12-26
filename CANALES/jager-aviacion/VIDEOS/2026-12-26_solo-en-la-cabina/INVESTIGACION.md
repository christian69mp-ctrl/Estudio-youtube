# Investigación — «Solo en la cabina»
Fuentes y estado de cada dato (CLAUDE.md §6).

## Acceso al informe oficial
- Informe técnico **IN-001/2024 de la CIAIAC** (versión en inglés, sin maquetar): https://www.transportes.gob.es/recursos_mfom/comodin/recursos/in-001-2024_final-report_nm.pdf · ficha: https://www.transportes.gob.es/organos-colegiados/ciaiac/investigacion/2024/in-001-2024
- Desde este entorno el PDF no se puede descargar: la web del Ministerio responde «página no encontrada» a este entorno, y el modo automático bloqueó los intentos alternativos. Los datos de abajo salen del **texto del PDF indexado por el buscador** (búsquedas limitadas a transportes.gob.es, 26/12/2026), no de una lectura directa. Nivel: **[HECHO-INFORME, por cotejar con el PDF]**. Antes de montar se cotejan una a una con el PDF (que lo descargue Christian o Muse a Drive, o con el enlace exacto del CDN).

## Cronología de LH1140, 17/02/2024 (horas UTC, según el informe)
| Hora UTC | Qué pasa | Estado |
|---|---|---|
| — | A321 D-AISO de Lufthansa, Fráncfort → Sevilla, 205 a bordo (6 tripulantes y 199 pasajeros) | HECHO-INFORME |
| 10:31 | El comandante sale de la cabina hacia el aseo delantero (la prensa dice que quedaban unos 30 min de vuelo) | HECHO-INFORME / prensa |
| 10:31:30 | Queda registrado el cierre de la puerta de la cabina | HECHO-INFORME |
| 10:32:06 | Empieza la incapacitación del copiloto. El avión sigue en crucero con el piloto automático, sin supervisión de ningún piloto | HECHO-INFORME |
| (entre medias) | Aumento repentino de fuerza en el pedal derecho, hasta 488 N, que dispara el aviso «STOP RUDDER INPUT». El copiloto, incapacitado, acciona sin querer algunos mandos e interruptores; los automatismos mantienen la trayectoria | HECHO-INFORME (hora exacta [PENDIENTE]) |
| 10:39 | El comandante vuelve. Usa el procedimiento normal de entrada: no funciona. Lo intenta varias veces más | HECHO-INFORME (número exacto de intentos [PENDIENTE]: la prensa dice 3 o 5) |
| — | Llamada por el interfono a la cabina: nadie responde. Interviene la tripulación de cabina | HECHO-INFORME |
| — | El comandante marca el código de acceso de emergencia (abre la puerta al acabar un temporizador, si nadie lo bloquea desde dentro) | HECHO-INFORME (duración del temporizador [PENDIENTE]) |
| 10:42:04 | Antes de que acabe el temporizador, **el copiloto abre la puerta manualmente desde dentro**. El comandante entra | HECHO-INFORME |
| después | Desvío a Madrid-Barajas; aterrizaje sin incidencias; el copiloto, al hospital | HECHO-INFORME (hora de aterrizaje [PENDIENTE]; la prensa dice 18-20 min) |

Cuentas: copiloto incapacitado de 10:32:06 a 10:42:04 ≈ **10 min sin ningún piloto consciente a los mandos**. El comandante, fuera de 10:31:30 a 10:42:04 ≈ 10,5 min, de los que **unos 3 min** pasó ante la puerta.

## Causa y recomendación (con las palabras del informe)
- «La incapacitación súbita y grave fue el síntoma de una enfermedad neurológica que no habían detectado ni el propio afectado ni los reconocimientos médicos aeronáuticos anteriores» (traducción nuestra). Tenía el certificado médico de clase 1 en vigor y sin limitaciones. **En el vídeo se cuenta solo así**: sin nombre y sin diagnóstico más detallado (Operaciones).
- Recomendación: que los operadores de transporte aéreo comercial con aviones grandes y puerta de seguridad evalúen el riesgo y decidan si necesitan una política de dos personas en la cabina (destinatario: [PENDIENTE], ¿EASA?).
- Discrepancia del propio Ministerio: la ficha web dice «A320» y «11:04 UTC»; el informe dice A321 y 10:31-10:42. Usamos el informe.

## United 800, 24/12/2026 (dato nuevo)
- Boston → Denver. El copiloto queda incapacitado en vuelo; el comandante comunica a control que está solo en la cabina y que no hay otros pilotos a bordo; una azafata entra en la cabina para ayudar; el copiloto mejora y vuelve a la cabina antes de aterrizar; un equipo médico espera en pista. Fuentes: Fox Business y Fox LA (25/12/2026), que citan el audio revisado por CBS, y WCVB, que cita a United. Nivel: **HECHO de prensa, sin informe oficial**. Causa: desconocida (no se especula).

## Contexto general
- Puertas de cabina reforzadas y con cierre tras el 11-S (2001). [HECHO conocido; enlace oficial PENDIENTE]
- EASA, regla de las dos personas [HECHO, easa.europa.eu]:
  - 27/03/2015, tres días después de Germanwings: recomendación temporal (SIB 2015-04) de que siempre haya al menos dos tripulantes en la cabina, uno de ellos piloto.
  - 21/07/2016 (SIB 2016-09): pasa a una evaluación de riesgos; cada operador decide.
  - SIB 2016-09R1: EASA «restablece» la ocupación por dos personas autorizadas en todo momento como opción preferida. Fecha de la R1: [PENDIENTE]; ¿es posterior al informe de la CIAIAC?
  - Un SIB es una recomendación, no una obligación. [PENDIENTE: comprobarlo en el texto del SIB]
  - Fuentes: https://www.easa.europa.eu/newsroom-and-events/news/minimum-cockpit-occupancy-easa-issues-revised-safety-information-bulletin · https://ad.easa.europa.eu/blob/EASA_SIB_2016_09R1.pdf/SIB_2016-09R1_1
- Material sin licencia que no se usa: audio de LiveATC, vídeos de pasajeros, fotos de agencias.
