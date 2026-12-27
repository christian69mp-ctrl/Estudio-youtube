# Doc 4b · Capítulos 2-6 con el estilo aprobado (escena de prueba v3, 27/12)
Canal: Jager Aviación | Proyecto: «Solo en la cabina» | Fase: preparación del montaje completo (sin render completo hasta el PDF y la música)

**Estilo aprobado (Operaciones, 27/12):**
- foto o vídeo real de Pixabay etalonado azul noche, con movimiento 2,5D;
- gráfico propio de la puerta (como mucho 3 usos por bloque, cada uno con encuadre y LED distintos);
- relojes integrados en la imagen y globo con la geografía real;
- subtítulos de 3 palabras y rótulo «RECREACIÓN» solo en lo recreado;
- SFX del banco, con al menos el 50 % de los cortes en seco y sin tic continuo.
**Regla de material:** como mucho 2 usos de cada recurso cada 2 minutos.

## Mapa de recursos por bloque (filas del doc 4)
| Bloque (filas) | Recursos | Gráficos propios por hacer | Pendiente PDF |
|---|---|---|---|
| Cap. 2 · La puerta (57-73) | Puerta D4 (despiece de capas, cámara orbitando); pasillo AIS 2171956; galera 64383 (interfono); f4936557 (cabina A3xx); vídeo 10834 (ventanilla) | Despiece del blindaje (3 capas que se separan); esquema «fuera → código → timbre → dentro → abrir»; cronología 2001 | Número de intentos con el código normal |
| Cap. 2b · Código de emergencia (74-91) | Puerta D5 (LED ámbar con anillo de cuenta atrás en el panel) y D6 (la puerta se entreabre, con una rendija de luz desde dentro) | Anillo de cuenta atrás; interruptor ABRIR / BLOQUEAR (3/4, con volumen); diagrama «código de emergencia → espera → se abre si nadie lo bloquea» | Duración del temporizador y funcionamiento del sistema en este A321 |
| Cap. 3 · Dentro (92-104) | Cabina CDP noche (recorte nuevo); NASA 242 (otro tramo nítido); reloj 10:42:04 sobre la imagen | Cronología 10:32:06 → 10:42:04 (la barra del v3 ampliada) | El estado del copiloto al abrir y la «recuperación parcial» (se quitan si el informe no lo dice) |
| La decisión (105-110) | Globo FRA → SVQ que gira hacia MAD (por renderizar); foto de Barajas 2872910 (recortada a skyline y torre, **sin los aviones con librea**); vídeo 22245 o 26569 (descenso) | — | ¿Médico entre los pasajeros?; hora del aterrizaje |
| Cap. 4 · ¿Por qué? (111-126) | f562590 (737 de noche, tercer bloque); cabina vacía CV (otro encuadre) | Certificado médico genérico con el sello (foley_sello del banco); lista de 4 pasos; «NO SE PODÍA SABER» con silencio | La frase exacta de la causa |
| La regla de las 2 personas (127-137) | Puerta D7 (desde dentro: entra un tripulante, una silueta a contraluz sobre el gráfico) | Cronología de EASA 2015 → 2016 → R1; logos genéricos de aerolínea (formas neutras) | Fecha del SIB 2016-09R1 |
| Lo que dijo el informe (138-142) | Documento CIAIAC (con el PDF: páginas reales con ja10_doc) | Recomendar ≠ obligar | Texto y destinatario de la recomendación |
| Cap. 5 · Nochebuena (143-157) | Globo BOS → DEN de noche (otra cámara); vídeos 255761 y 131432 (aeropuerto de noche, comprobando que no se vean liveries); ventanilla 995 | Pantalla partida 2024 / 2026 | — (atribuido «según la prensa estadounidense») |
| Clímax y cierre (158-173) | Pasillo PAS (otro encuadre); alas 9761 y 142647; nubes 32564 (otro tramo); puerta D8 (eco del gancho) | Tres iconos (sale / puerta / nadie); «LA PUERTA HIZO SU TRABAJO»; créditos finales de 3-5 s | — |

## Material nuevo descargado (Pixabay, licencia de Pixabay)
- 2872910 Barajas con el skyline de Madrid: hay que recortar los aviones, que llevan librea.
- 4735067 T4 de Barajas: solo el techo; personas pequeñas y sin caras reconocibles.
- 64383 galera.
- 4936557 cabina Airbus A3xx (vertical).
Ya en uso: 2576889, 1669254, 3274568, 2171956, 562590, 5706266 y los vídeos 9761, 32564, 255761, 26569, 22245, 10834, 83156 y 242.

## Corrección de la escena aprobada
- «Estaba ahí para protegerles»: fuera las pantallas de la NASA desenfocadas (mancha morada). Ahora va la cabina nítida f4936557 etalonada en azul. Cambio hecho en `escena_prueba.py`; se ve en el próximo render.

## Revisión de fase
- **¿Profesional?** Sí, con el estilo ya aprobado. El riesgo está en la sección central (capítulos 4 y 5: médicos y EASA), que depende más de gráficos. Ahí van foley motivado (sello, papel), silencio y el gráfico de pantalla partida para que no decaiga.
- **Bloqueos:** el PDF (13 marcas) y la música (una cama por capítulo; ahora es síntesis provisional).
