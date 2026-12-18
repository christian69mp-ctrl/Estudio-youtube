# INVESTIGACIÓN — airBaltic A220: el software apagó los dos motores (informe TSB, 16/12/2026)

Orden de Jager del 18/12, aprobada por Christian. Gancho pedido: «El software decidió por el piloto». Las webs no se abren desde este entorno: los datos salen de los resúmenes del buscador, cruzados entre medios especializados.

## El suceso [HECHO]
- 11/07/2021. airBaltic, Airbus A220-300, matrícula YL-AAQ, vuelo regular Riga → Copenhague. A bordo 86 pasajeros y 5 tripulantes. Ningún herido.
- Al tocar tierra con el tren principal, se apagaron los dos motores. Los pilotos usaron la alimentación eléctrica de emergencia, salieron de la pista y pararon en una calle de rodaje. El avión llegó a la puerta remolcado.
- Motores: Pratt & Whitney PW1500G (variante PW1521G-3 según un medio).

## La causa (informe final del TSB de Canadá, 16/12/2026) [HECHO]
- El software de control de los motores tiene una protección contra el empuje alto incontrolable. En el descenso, esa protección marcó por error un fallo en los dos motores a la vez.
- El detonante fue que el autoempuje añadió potencia y los pilotos llevaron las palancas a ralentí. En altura, los motores tardan más en desacelerar. El algoritmo no tenía en cuenta ese efecto de la altitud.
- La condición se quedaba «enganchada», aunque los motores ya funcionaban con normalidad. Solo se borraba al apagarse el motor, y el apagado ocurre automáticamente al detectar peso sobre las ruedas.
- La tripulación no podía impedirlo. El motor izquierdo no dio ningún aviso. El aviso del derecho y su lista de comprobación no decían que el motor se apagaría al aterrizar.
- Los dos motores llevaban el mismo software, así que un solo error afectó a los dos: se perdió la redundancia.
- La certificación trató cada motor y su software como independientes, y sus pruebas no reprodujeron algunas condiciones, entre ellas el efecto de la altitud. El TSB dice que la certificación del software es menos exhaustiva que la del hardware.
- Recomendación A26-01: que Transport Canada lidere, con otras autoridades y la industria, una guía para evaluar cómo afectan al avión los fallos de los sistemas automáticos y qué información necesitan los pilotos.

## La corrección [HECHO]
- Una directiva de aeronavegabilidad de la FAA, vigente desde el 31/01/2023, obligó a actualizar el software de control de los motores.
- Antes de eso, Airbus cambió los procedimientos de aterrizaje (arrancar el APU, elegir la pista más larga) y advirtió contra los movimientos bruscos de las palancas de empuje.
- [PENDIENTE] Un medio dice que la actualización fue opcional. Según The Air Current, Airbus dice que toda la flota ya la tiene. Ninguna de las dos versiones está confirmada, así que no se usan.

## Fuentes
- FlightGlobal (12/2026): https://www.flightglobal.com/ops-safety/2026/12/tsb-warns-certification-gaps-missed-a220-dual-engine-shutdown-flaw/
- AirlineGeeks (16/12/2026): https://airlinegeeks.com/2026/12/16/software-error-shut-down-both-engines-on-airbaltic-a220/
- Aviacionline: https://www.aviacionline.com/english/accidents-and-incidents/the-software-that-shut-down-both-engines-of-an-airbus-a220-on-landing-passed-certification-with-a-flaw_a6b235827498b8fb200c035cb
- Terminair: https://terminair.com/story/229602-software-error-shut-down-both-airbaltic-a220-300
- NonRev Travel News (17/12/2026): https://nonrevtravelnews.com/2026/12/17/investigators-software-error-shut-down-both-engines-on-airbaltic-a220-after-landing/
- FlightGlobal (2023), software revisado: https://www.flightglobal.com/ops-safety/2023/01/revised-software-to-curb-risk-of-a220-dual-engine-shutdown-on-landing/
