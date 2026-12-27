# Investigación — «Solo en la cabina»
Fuentes y estado de cada dato (CLAUDE.md §6).

## Acceso al informe oficial
- Informe técnico **IN-001/2024 de la CIAIAC** (versión inglesa sin maquetar, 34 páginas, aprobada el 27/11/2024). **PDF leído entero el 27/12/2026** (Drive, ID 198_QKUXMwiOwFs0D9yNIpo4NjW93YpdN, `in-001-2024_final-report_nm.pdf`; Operaciones lo subió). Ficha: https://www.transportes.gob.es/organos-colegiados/ciaiac/investigacion/2024/in-001-2024
- La v1 de esta tabla salía del texto indexado por el buscador; ahora todo está cotejado con el PDF. Página = número impreso.

## Cronología (UTC; local = +1), indicativo LH77X, A321 D-AISO, EDDF → LEZL
| Hora UTC | Qué pasa | Pág. |
|---|---|---|
| — | 205 a bordo: 2 pilotos, 4 TCP y 199 pasajeros. 4.º día de una rotación de 4. Copiloto = PF; comandante = PM y radio | vi, 7, 8, 10 |
| 10:24:34 | El controlador de PAU (UIR Madrid) pregunta por turbulencia a FL350; el comandante dice «light chop» | 11 |
| 10:31 | El comandante sale hacia el aseo delantero. Antes, charla del tiempo y la operación; el copiloto, «able and alert» | 7 |
| 10:31:30 | Se cierra la puerta. FL350, aerovía UN857 entre GARVU y BANEV, ≈293 NM a LEZL, LEMD a 88 NM, AP y A/THR conectados | 13 |
| 10:32:06 | Sonidos compatibles con una incapacitación súbita y grave. Durante 46 s: | 13 |
| 10:32:15 | SEC 3 en OFF (interruptor del panel del techo) → Master Caution, ECAM SEC3 FAULT, spoilers 1 y 2 no disponibles | 13-14 |
| 10:32:19 | Fuerza brusca en el pedal derecho, hasta 488 N → STOP RUDDER INPUT y Master Warning. Alabeo de 5º y cambio de rumbo de 2º, corregidos por el AP | 13-14 |
| 10:32:29 | Radar meteorológico de WX+T a TURB (así hasta el final) | 14 |
| 10:32:49 | Empieza a oírse el morse del VOR BAN. Luz ATC MSG y su aviso sonoro | 13-14 |
| 10:34:11 | El avión gira hacia GOTOR siguiendo la aerovía (automático) | 14 |
| 10:34:51 | El controlador de PAU llama 3 veces para transferirlo a TLU: sin respuesta | 11 |
| 10:35:31 | PAU coordina con TLU justo cuando otro avión de Lufthansa llama a TLU; PAU cree que es el del incidente, y TLU llama por error al otro con el indicativo LH77X | 11 |
| 10:39 (10:39:27) | El comandante vuelve; procedimiento normal hasta 5 veces (cree que se ha equivocado o que el copiloto está ocupado) | 7, 14 |
| 10:40:47 | La tripulación de cabina llama por interfono al copiloto: sin respuesta | 14 |
| 10:41:52 | El comandante usa el código de emergencia | 14 |
| 10:42:04 | Antes de que venza el temporizador, el copiloto abre la puerta a mano desde dentro; el comandante entra (12 s tras el código) | 7, 15, 24 |
| 10:42 | El comandante toma los mandos. Copiloto «pale, sweating and moving strangely»; pide ayuda a la TCP | 7 |
| — | Un médico que viaja como pasajero lo atiende en el office; primera impresión: «possible heart condition». El copiloto no vuelve a la cabina | 7, 15 |
| 10:43:51 | El comandante llama a PAU: pide descenso, «medical problem», vectores a LEMD. Luego, en TLU, declara emergencia médica y pide ambulancia | 12 |
| ≈20 min después | Aterriza en LEMD, pista 32L; un «follow-me» lo lleva al puesto n.º 10, donde espera la ambulancia. El copiloto pasa unas horas en el hospital | 7, 8, 12 |

**Los «10 minutos»:** el informe dice literalmente «flew for about 10 minutes in the cruise phase with the autopilot engaged but without additional supervision by either pilot» [16, 22, 23]. 10:32:06 → 10:42:04 = 9 min 58 s. El análisis [20]: el comandante no se dio cuenta de nada «hasta 8 minutos después»; «dos minutos más tarde», la puerta abierta. Ante la puerta: 10:39:27 → 10:42:04 ≈ 2 min 37 s (la v1 decía «unos 3»).

**La puerta [9-10]:** cerrada con llave en vuelo; en condiciones normales solo se abre desde dentro. El código normal hace sonar un timbre; se abre con un interruptor en el pedestal. El código de emergencia suena más fuerte y desbloquea la puerta tras «a specified delay» (**el informe no da la duración**); la tripulación puede impedirlo poniendo el interruptor en «LOCK» (**no consta durante cuánto tiempo**).

**Piloto automático [14, nota 9]:** para desconectarlo con el pedal hace falta una deflexión de más de 10º respecto al trim del timón, con un esfuerzo de entre 45 y 50 daN (450-500 N). El pedal llegó a 488 N; el AP siguió conectado. [INTERPRETACIÓN] La fuerza quedó dentro de la horquilla citada; el informe no dice que estuviera «a punto» de desconectarse, y en el vídeo no se afirma.

## Tripulación (sin nombres)
- Comandante: 43 años, ATPL(A); formación en incapacitación de otro piloto en enero de 2024 [9].
- Copiloto: 38 años, MPL(A); formación en incapacitación en **febrero de 2024** (el mismo mes); certificado médico de clase 1 sin restricciones, último reconocimiento el 24/05/2023 (≈9 meses antes) [9, 22].
- Recuerdo del copiloto: lo último, sobrevolar Zaragoza; lo siguiente, que lo atendían la tripulación y un médico. Perdió el conocimiento tan de golpe que no pudo avisar [17].

## Causa y recomendación (palabras del informe)
- Médico [16]: «sudden and severe incapacitation due to a seizure disorder» (trastorno convulsivo), «symptom of a neurological condition that had not been detected either by the affected person himself or in the previous aeronautical medical examinations». Es una enfermedad incapacitante para la aptitud de vuelo; certificado suspendido. Según AESA, solo se habría detectado si hubiera tenido síntomas antes; no los había tenido; no tomaba medicación [16, 22]. **En el vídeo se dice solo así**: sin diagnóstico más detallado.
- Causa [24]: «manifestation of a symptom of a condition that had not previously been detected either by the pilot himself or during the aeronautical medical examination».
- Operador [18, 23]: tras evaluar el riesgo según el SIB 2016-09, **había exigido dos personas en cabina en todo momento**, pero luego lo modificó al concluir que no aumentaba la seguridad de su operación. Su procedimiento (8.3.4.19) permite salir en crucero por necesidades fisiológicas; las normas de EASA también [22].
- **REC 02/25 (a EASA)** [25]: «that EASA inform operators about this event so that they may take it into account and reassess, from an operational safety and security point of view, the risks associated with one pilot remaining alone on the flight deck when the other pilot leaves for physiological or operational reasons».
- Formación [23]: «The training provided by the operator in this regard proved effective». Avión [23]: «performed as designed».
- Daños y lesiones: ninguno [8].
- Discrepancia del propio Ministerio: la ficha web dice «A320» y «11:04 UTC»; el informe dice A321 y 10:31-10:42. Usamos el informe.

## Datos de incapacitación del informe (anexo II y análisis)
- CIAIAC: 30 incapacitaciones en el sistema español de notificación en 10 años (≈3 al año) [20, 34]; 287 en el ECR, de 2019 a octubre de 2024 [20, 34].
- 3 casos en el ECR de incapacitación súbita con acción involuntaria sobre los mandos; en 2 se desconectó el AP. En los 3 había otro piloto, que tomó el control [21, 34].
- Crisis epilépticas: ≈0,25 en vuelo al año por cada 10.000 pilotos (1 cada 4 años); la primera no se puede prever [22, 31].
- FAA 1993-1998: 39 incapacitaciones y 11 deterioros en 47 vuelos; probabilidad de accidente de 0,04 [29].
- Regla OACI de las «dos comunicaciones» [29] (no se usa en el guion v2).

## Reutilización de las páginas del informe
- El PDF no trae licencia expresa. El prólogo advierte de que usarlo con otro fin que la prevención puede llevar a conclusiones erróneas [ii]. [INTERPRETACIÓN] Como información del sector público, es reutilizable citando la fuente y sin desnaturalizarla (Ley 37/2007). En pantalla: «Fuente: Informe CIAIAC IN-001/2024», páginas sin retocar. Las figuras de la trayectoria (fig. 1, 3, 4 y 6) y las gráficas del FDR (págs. 26-28) son las más útiles.

## United 800, 23/12/2026 (dato nuevo; CORREGIDO el 27/12 22:50: antes ponía 24/12. Deep Arrival, AvWeb, Fox Business y View from the Wing, vistos en el buscador, dan el 23/12, miércoles; las notas son del 24-25/12)
- Boston → Denver. El copiloto queda incapacitado en vuelo; el comandante comunica a control que está solo en la cabina y que no hay otros pilotos a bordo; una azafata entra en la cabina para ayudar; el copiloto mejora y vuelve a la cabina antes de aterrizar; un equipo médico espera en pista. Fuentes: Fox Business y Fox LA (25/12/2026), que citan el audio revisado por CBS, y WCVB, que cita a United. Nivel: **HECHO de prensa, sin informe oficial**. Causa: desconocida (no se especula).

## Contexto general
- Puertas de cabina reforzadas y con cierre tras el 11-S (2001). [HECHO general; el informe confirma el funcionamiento de esta puerta, págs. 9-10]
- EASA, regla de las dos personas [HECHO, easa.europa.eu]:
  - 27/03/2015, tres días después de Germanwings: recomendación temporal (SIB 2015-04) de que siempre haya al menos dos tripulantes en la cabina, uno de ellos piloto.
  - 21/07/2016 (SIB 2016-09): pasa a una evaluación de riesgos; cada operador decide.
  - SIB 2016-09R1: EASA «restablece» la ocupación por dos personas autorizadas en todo momento como opción preferida. Emitido el **18/05/2026** (posterior al informe de la CIAIAC). Fuente: listado de EASA y el PDF vistos en el buscador, más Certifico; easa.europa.eu está bloqueado en este entorno
  - Un SIB es una recomendación, no una obligación: el R1 dice que sus recomendaciones no son obligatorias (según el texto visto en el buscador).
  - Fuentes: https://www.easa.europa.eu/newsroom-and-events/news/minimum-cockpit-occupancy-easa-issues-revised-safety-information-bulletin · https://ad.easa.europa.eu/blob/EASA_SIB_2016_09R1.pdf/SIB_2016-09R1_1
- Material sin licencia que no se usa: audio de LiveATC, vídeos de pasajeros, fotos de agencias.
