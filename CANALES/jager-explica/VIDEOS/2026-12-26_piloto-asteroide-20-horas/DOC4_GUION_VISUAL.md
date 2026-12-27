# PILOTO Jager Explica · Documento 4 · Guion visual plano a plano (skill guion-visual §4 y §4b)
«Te avisan: un asteroide caerá en España dentro de 20 horas» · v1 · 26/12/2026

**Alcance de este v1:**
- Plano a plano: los primeros 2:15, que contienen las dos escenas de prueba.
- Del resto, la planificación por bloques con el patrón de planos.
- El plano a plano completo del resto lo hago después de la puerta B+ de la escena de prueba, para no planificar 12 min sobre un estilo que aún no está aprobado.

## Reglas visuales del piloto
- **Paleta Jager Explica** (ESTILO.md):
  - Noches azul profundo, con el amarillo del canal (#FFD400) para datos.
  - Coral (#FF5A4E) para alarma.
  - Etalonaje: LUT del canal + grano fino en todo el vídeo.
- **Imagen real primero** (D-055/057). Fuentes previstas, todas con licencia libre y atribución en la descripción:
  - NASA, dominio público: Tierra desde la ISS, imágenes de DART y de Didymos-Dimorphos, meteoritos de Almahata Sitta (foto NASA/SETI).
  - Wikimedia Commons, CC: telescopio del monte Lemmon (Catalina Sky Survey), estela de Cheliábinsk, 2023 CX1 sobre Francia, ESRIN en Frascati, Madrid real.
  - Kulik, 1929 (dominio público): fotos de los árboles caídos en Tunguska.
- **Licencias:**
  - Las imágenes de la ESA van con CC BY-SA 3.0 IGO, solo las que la ESA publica así.
  - Lo que no tenga licencia libre no entra.
- **3D:** solo con assets con licencia (D-057):
  - Modelo 3D de asteroide de NASA 3D Resources (dominio público) con HDRI de Poly Haven (CC0).
  - La Tierra, con la textura real Blue Marble de la NASA (ya preparada).
  - Nada de formas primitivas.
- **Mapas propios:**
  - España desde satélite (Blue Marble).
  - La «franja roja» de caída, que se estrecha.
  - Contador de cuenta atrás siempre visible arriba a la izquierda: «H−20:00:00».
- **Personaje:**
  - Lucía y su hijo, solo en silueta o fuera de plano: manos, pasillo, ventana, persianas.
  - Fotos reales de stock con licencia CC0 (Pexels o Unsplash, si están en la red), o 3D con un modelo humano con licencia (Mixamo/Sketchfab CC) a contraluz.
  - [PENDIENTE: comprobar que esos hosts son accesibles].
- **Logo:** la moneda 3D con el avatar, 1-1,5 s y con sonido, justo después de la apuesta (≈0:26), sin cortar ninguna frase.
- **Subtítulos:** 2-4 palabras por pantalla, con la palabra clave en amarillo, en el tercio inferior y sin tapar los rótulos.

## Leyenda
- **Imagen:** R = real con licencia · M = mapa propio · 3D = recreación con assets con licencia · D = documento o captura oficial.
- **Transición:** CS = corte seco · WH = whip · MC = match cut · ZM = zoom de mapa · FN = fundido a negro · PI = punch-in del 110-120 %.
- **Sonido:** W = whoosh · G = golpe grave · R = riser · S = silencio · A = ambiente · F = foley.

## ESCENA DE PRUEBA 1 · 0:00–0:30 (gancho, apuesta, logo)
| t | voz | imagen | texto en pantalla | animación / capa | transición | sonido |
|---|---|---|---|---|---|---|
| 0:00 | «Esto pasó de verdad.» | R: cúpula del telescopio del monte Lemmon de noche, estrellas | — | dolly lento hacia la cúpula; viñeta | entrada en negro → CS | A: viento nocturno + G seco en «verdad» |
| 0:01 | «Tenían 20 horas.» | R: el cielo; un punto de luz que se mueve (realce animado sobre la foto) | **20 HORAS** | contador «H−20:00:00» que arranca; círculo coral alrededor del punto | PI 115 % | tic de reloj que arranca |
| 0:03 | «El 6 de octubre de 2008, un astrónomo de Arizona…» | D: fecha en tipografía de archivo sobre un mapa de Arizona | 06·10·2008 | la fecha se escribe | WH | W + F de teclado |
| 0:06 | «…vio un punto de luz que no estaba en ningún mapa.» | M: carta del cielo; el punto que no casa con nada | — | capa: retícula de telescopio | CS | R corto |
| 0:09 | «Era una roca del espacio. E iba directa hacia la Tierra.» | 3D: asteroide real (modelo NASA) girando, con la Tierra Blue Marble al fondo | — | cámara que acompaña la roca | MC (el punto → la roca) | G grave en «Tierra» |
| 0:12 | «Cayó 20 horas después.» | R: Almahata Sitta, meteoritos en la arena del desierto (NASA/SETI) | — | congelado + destello | FN corto | **S 0,6 s** y luego G |
| 0:14 | «Hoy vamos a hacer un experimento:» | M: zoom desde el espacio hasta la península (Blue Marble) | EXPERIMENTO | ZM desde satélite | ZM | W largo |
| 0:17 | «…si esas 20 horas empezaran ahora… y el punto de impacto fuera España.» | M: la franja roja cae sobre España | ESPAÑA | la franja se dibuja; temblor suave | PI | R → G |
| 0:20 | «Que quede claro: no hay ningún asteroide conocido que vaya a chocar contra nosotros.» | R: sala de seguimiento (ESA/NASA, con licencia) o Tierra tranquila desde la ISS | ✔ NINGUNO CONOCIDO | rótulo con aspa verde | CS | la música baja (calma) |
| 0:23 | «…pero lo que vas a ver es exactamente lo que harían los científicos, hora a hora.» | M: el contador ocupa la pantalla y salta H−20 → H−19 → H−15… | HORA A HORA | contador estilo aeropuerto | WH | tics rápidos |
| 0:26 | **[LOGO]** | moneda 3D con el avatar (render con transparencia) | JAGER EXPLICA | entra girando 1,2 s | — | W + G del logo |
| 0:28 | «Y al final sabrás lo único que tendrías que hacer tú. No es huir.» | R: silueta a contraluz frente a una ventana (stock CC0) | NO ES HUIR | punch-in sobre la ventana; desenfoque fuera | PI | **S 0,5 s** antes de «No es huir» |

Comprobación de la skill: 11 cambios en 30 s (cada 2-3 s) · ningún tipo de plano más de 2 veces seguido · 4 tipos de transición · silencio antes de la revelación · logo después de la apuesta.

## 0:30–1:07 · H−20: el punto de luz (enlace entre escenas)
| t | voz (resumen) | imagen | texto | capa / transición | sonido |
|---|---|---|---|---|---|
| 0:30 | Lucía cena en Madrid; no sabe nada | R: ventana de un piso de Madrid de noche (CC) | H−20:00 | contador · CS | A: ciudad, cubiertos (F) |
| 0:34 | un telescopio que vigila el cielo cada noche | R: monte Lemmon de día y de noche (CC) | — | WH | W |
| 0:38 | el programa lo marca; lo mira dos veces | D: recreación de la pantalla de detección (rotulada) | ¿? | PI sobre el punto | tic |
| 0:43 | pide ayuda al Centro de Planetas Menores | M: mapa del mundo con líneas que llegan a un punto | MINOR PLANET CENTER | líneas animadas · ZM | W |
| 0:48 | con 4-5 medidas se traza una línea | 3D: órbita que se dibuja hacia la Tierra | 4 MEDIDAS | contador de medidas | R |
| 0:53 | la línea no pasa cerca: choca | 3D: la línea atraviesa la Tierra | CHOQUE | congelado + texto · CS | **S** → G |
| 0:58 | «esto no es una película» | R: Tierra desde la ISS | — | FN corto | la música cambia (acto 2) |
| 1:02 | «ya ha pasado varias veces… y casi nadie se ha enterado» | collage: 3 fotos reales (2008, 2023, 2024) | 3 VECES | las fotos entran de una en una | G × 3 |

## ESCENA DE PRUEBA 2 · ~1:07–1:30 (los casos reales)
| t | voz | imagen | texto | animación / capa | transición | sonido |
|---|---|---|---|---|---|---|
| 1:07 | «En 2008 fue 2008 TC3: 20 horas de aviso.» | R: meteoritos de Almahata Sitta (NASA/SETI) | 2008 · 20 H | ficha estilo expediente que entra desde un lado | CS | F de papel |
| 1:11 | «Cayó sobre el desierto de Nubia, en Sudán.» | M: zoom al norte de Sudán; punto rojo | SUDÁN | ZM | ZM | W |
| 1:15 | «En 2023, otro de un metro: lo vieron menos de siete horas antes.» | R: foto real de 2023 CX1 entrando sobre Francia (Commons; comprobar licencia) | 2023 · −7 H | ficha 2 encima de la 1 | WH | G |
| 1:19 | «Se deshizo en el cielo sobre Normandía.» | M: costa de Normandía | NORMANDÍA | ZM | MC (ficha → mapa) | A: mar |
| 1:22 | «En diciembre de 2024, otro más, sobre Siberia: el undécimo choque predicho de la historia…» | M: Yakutia nevada (Blue Marble) | N.º 11 | contador 1 → 11 | CS | tics que suben |
| 1:26 | «…y el cuarto de ese año.» | M: los 11 puntos en el globo | 4 EN 2024 | punch-in | PI | G |
| 1:28 | «Casi siempre caen en el mar o en el desierto. Pero en nuestro experimento…» | M: el globo gira hasta España | — | la franja roja aparece | WH | R → **S** |

Comprobación: un cambio cada 2-4 s · capas en todos los planos (ficha + mapa + contador) · 4 tipos de transición · J-cut: el ambiente del mar entra antes del corte a Normandía.

## Resto del vídeo · planificación por bloques (patrón de planos)
| Bloque | Imagen dominante | Recursos y capas | Música / sonido |
|---|---|---|---|
| ¿Por qué no lo vimos antes? | M: escala (grano de arena en un campo de fútbol de noche) + R: el Sol de la SDO de la NASA | comparativa animada; zona ciega del Sol en un diagrama | cama suave; G en «el Sol» |
| H−19: el mundo mira arriba | R: telescopios de aficionado y observatorios (CC) | contador de observaciones 0 → 586; mapa con puntos que se encienden | ritmo que sube; tics |
| H−15: la franja roja | M: franja que se estrecha sobre la península | punch-ins sucesivos; nombres de ciudades que aparecen | riser continuo |
| H−14: sala en Italia | R: ESRIN, Frascati (ESA CC BY-SA IGO) + R: JPL (NASA) | reloj doble Frascati / California | ambiente de oficina; F de teclado |
| H−12: ¿cómo de grande? | 3D: asteroide a escala junto a una furgoneta y un autobús | escala comparativa; compresión del aire (diagrama de la onda de choque) | G grave por cada tamaño |
| H−6: 20 metros | R: estela real de Cheliábinsk (CC) + R: cristales rotos (CC) | congelado + «1.491 HERIDOS»; cronómetro destello → onda | **S de 1 s** antes de la onda; G y cristal (F) |
| H−3: el mensaje | R: móvil con alerta (recreación rotulada) + R: persianas y pasillo (stock CC0) | Lucía en silueta; lista de acciones con ✔ | tono de alerta; la música se detiene |
| ¿Y si fuera más grande? | R: Tunguska 1929, de Kulik (dominio público) + R: imágenes reales de DART (NASA) | mapa de Tunguska sobre Madrid (3,5 veces); gráfico del 3,1 % que baja a 0; −32 MIN | riser → alivio; cambio de música |
| H0: el cielo de España | 3D: bólido sobre el horizonte real de Madrid (foto CC con composición 3D rotulada «RECREACIÓN») | dos soles; temblor de cámara; cristales que vibran | **S de 1 s** → estruendo grave |
| Cierre | R: buscadores de meteoritos (NASA/SETI, Sudán) → la pregunta | «¿QUÉ HARÍAS EN 20 H?» | salida musical y puente |

## Escenas de prueba que haré cuando Operaciones lo apruebe
- Escena 1 (0:00-0:30) y escena 2 (1:07-1:30), a 1080p, con hoja de contactos (1 fotograma cada 3 s).
- Al lado, capturas de las referencias. Las referencias son vídeos públicos que no se descargan, así que se compararán por escrito.
- Lo que necesito confirmar antes:
  1. Acceso a assets: NASA 3D, Poly Haven y Pexels/Unsplash para siluetas (Operaciones dice que NASA y Poly Haven ya están en la red).
  2. Para la escena de prueba no hace falta voz de pago: uso un texto de prueba con la voz ya generada de otros vídeos, o subtítulos sin voz, para juzgar la imagen. Si Operaciones quiere la escena con su voz definitiva (~400 caracteres), hace falta el OK de créditos.

## Revisión de fase (norma de Christian, 26/12) · montaje v2
- **¿Es profesional?** Mucho más que la v1. Ahora hay imagen real en casi todo: vídeo de Madrid, pisos, desierto, taiga y Normandía de Pixabay, y la NASA de dominio público. A medias en dos puntos:
  1. Bólidos: el clip de bólido es una animación (rotulada como recreación) y no tengo metraje real con licencia de Cheliábinsk.
  2. Los textos son todos del mismo tipo (cartela amarilla).
- **¿Lo harían así los grandes?** Capítulos con tarjeta, cortes secos, cuenta atrás y silencios antes de las revelaciones: sí. Lo que no tenemos todavía:
  - parallax 2,5D con las fotos recortadas;
  - mapas con la ruta que se dibuja sobre el satélite real;
  - una pieza 3D con un modelo real de asteroide (NASA 3D + HDRI de Poly Haven).

  Son las tres mejoras de la v3.
- **¿Capta, engancha y retiene?** Capta, porque el primer plano es un meteoro real sobre el cielo. Engancha, con el prólogo de planos rápidos. Retiene a medias en el tramo técnico.
- **Decisión:** no se entrega hasta revisar la hoja de contactos completa de la v2 frente a las referencias. Si no está a la altura, primero va la v3 con parallax, mapas y modelo 3D.

## Puerta B+ · montaje v3.1 sin voz (26/12, noche)
**Técnico (cumplido):**
- 744,7 s (12:25), 1080p y 25 fps.
- Máster a −14,0 LUFS con pico de −2,7 dBTP.
- SRT sincronizado con el ritmo previsto.
- Auditoría de planos quietos (más de 4 s): **0** tramos. La v3 tenía 10. Para corregirlo:
  - las cartelas largas pasan a la foto real con etiqueta;
  - la pantalla final va sobre un clip en movimiento.
- Seis tarjetas de capítulo con cambio de música, logo tras el gancho y la mención RECREACIÓN donde toca.
- Créditos y licencias en cada plano: NASA en dominio público, Pixabay Content License, Commons verificado y Bennu 3D de la NASA con HDRI CC0.

**Corrección v3.1:**
- Cinco cartelas compartían el mismo fondo oscuro de bosque. Ahora cada una tiene fondo propio: observatorio, cúpula, Goldstone, Iberia de noche y Madrid.
- La pantalla final prometía «Tierra al revés», un tema ya descartado por falta de demanda. Ahora dice «PRÓXIMO EXPERIMENTO · muy pronto».

**Hoja de contactos frente a las referencias** (Kurzgesagt ES «todas las bombas» 9,8 M, «dinosaurios minuto a minuto» 4,7 M; What If ES «dejara de girar 5 s» 3,7 M). La comparación es por escrito porque las referencias no se descargan.

| Criterio | Referencias | Piloto v3.1 | Veredicto |
|---|---|---|---|
| Imagen | Kurzgesagt: ilustración propia en cada plano. What If: CGI fotorrealista en los momentos espectáculo. | Imagen real en ~70 % (NASA, Pixabay, Commons), globo 3D con textura NASA y Bennu 3D real. | **Por debajo** en los momentos espectáculo: el impacto y la onda de Cheliábinsk no tienen CGI propio, y el bólido es un clip de stock rotulado. **A la par o por encima** en veracidad: es imagen real. |
| % real o recreación | No aplica (animación). | ≥ 40 % cumplido con holgura. | OK |
| Ritmo | Cambio cada 2-4 s, sin planos muertos. | Cambio cada ~3 s, 0 planos quietos, punch-ins y cuenta atrás. | **A la par** |
| Gancho | Pregunta y consecuencia en menos de 10 s. | Meteoro real, «06-10-2008», «iba directa hacia la Tierra» y «cayó 20 horas después» en unos 20 s. Prólogo de unos 48 s. | **A la par** (pendiente de la voz) |
| Historia | Escalada clara y payoff. | Cuenta atrás H−20 → H−0 con casos reales (2008 TC3, 2023 CX1, Cheliábinsk, YR4, DART, Tunguska). | **A la par** en estructura. El tramo técnico (min 4-6) es más flojo, como ya decía la revisión del guion. |
| Grafismo | Sistema propio y variado. | Una sola familia: cartela amarilla, ficha y contador. | **Por debajo**: falta parallax 2,5D y mapas con la ruta dibujada. |

**Veredicto honesto:** técnicamente está terminado. Visualmente **no está todavía a la altura de Kurzgesagt ni de What If**: está al nivel de un documental de archivo bien montado. La distancia que queda es estructural:
- CGI propio para el impacto y la onda;
- parallax 2,5D;
- mapas animados;
- y, sobre todo, la voz, sin la que no se puede juzgar la retención.

Con las herramientas actuales sin coste, lo siguiente que más subiría el nivel:
1. Escena 3D del bólido sobre la península: globo + estela + destello, en three.js.
2. Parallax 2,5D en las 10 fotos clave.
3. Mapa de Tunguska sobre Madrid con el contorno dibujándose.

**Decisión:** se envía a Operaciones como versión de trabajo con este veredicto, **no** como pieza aprobada. Christian decide si se itera la v4 con esos tres puntos o si se graba antes la voz para juzgar el ritmo real.

## Puerta B+ · montaje v4 sin voz (27/12)
Correcciones de Operaciones a la v3.1, todas aplicadas:
1. **Rectángulo naranja → contorno real de España** (Natural Earth, dominio público), con brillo, marcador con pulso y empuje de cámara. El pasillo de caída ahora es difuso y se estrecha sobre el marcador (`MARCA/anim3d/ast_peninsula.html`).
2. **Repeticiones:**
   - Globo: de ~8 apariciones a 3 en el cuerpo del vídeo (contorno, pasillo e impacto, con encuadres distintos), más un avance de 2 s en el prólogo.
   - Silueta en la ventana: 3 apariciones con encuadre propio. El resto pasa a cristal roto real (Pixabay) y persianas.
   - Desierto de Namibia: de 5 a 3. Asteroide 2012 DA14: de 5 a 4.
3. **«Arizona»:** el clip era del observatorio de La Palma. Ahora es la foto real de Mount Lemmon (Arizona), donde el Catalina Sky Survey descubrió 2008 TC3 (Commons, dominio público). La revisión encontró más casos de «lugar parecido», corregidos así:
   - «SUDÁN» sobre un desierto de Namibia: rótulo retirado.
   - «ESA · FRASCATI» sobre salas de la NASA: ahora es una cartela.
   - «MINOR PLANET CENTER» sobre la antena de Goldstone: ahora es una cartela.
   - El bólido del mar de Bering de 2018 en el tramo de Cheliábinsk: retirado.
   - La imagen anaglifo (rojo y cian): retirada.
   - La lámina de meteorito marciano en la ficha de 2008 TC3 y en «15 en 3 días»: retirada.
   - El estudio de grabación como sala de un astrónomo: retirado.
   - El equipo de DART de 2022 en el prólogo de 2008: retirado.
   - **Cada imagen de la NASA lleva ahora un pie que dice lo que es** (`DESC` en `piloto_ast.py`).
4. **Planos oscuros:** «Silencio» y «la onda» ya no son negro. «Silencio» es el cielo real de Madrid con la estela y el segundo sol que se apaga. «La onda» es cristal roto con temblor. H−0 combina pasillo y Madrid de día.
5. **Escena espectáculo**, unos 14 s, la más trabajada del vídeo:
   - 3D propio: el bólido entra desde el Atlántico sobre el globo, con estela, destello y onda.
   - Compuesto sobre la foto real de la ISS de la península (NASA): trayectoria, fogonazo y onda elíptica.
   - Desde el suelo, sobre el skyline real de Madrid de día: «dos soles» y estela de humo.
   - Sonido sincronizado: rumor de aproximación, doble golpe en el destello y retumbe.
   - Anticipada en el prólogo (0:23-0:31).
   - Cheliábinsk se recrea sobre taiga real de Siberia, rotulada RECREACIÓN.

Además:
- Mapa de Tunguska con límites reales: los 2.150 km² centrados en Madrid sobre la Comunidad.
- Gráfico de las 4-5 medidas trazando la línea.
- Parallax 2,5D en 4 fotos (perseidas).
- Glifos que la fuente no tenía (≈ → ⚠), corregidos.

**Técnico:** 750,4 s, −14,0 LUFS con pico de −2,5 dBTP, **0 tramos quietos**, SRT regenerado.

| Criterio | v3.1 | v4 | Frente a las referencias |
|---|---|---|---|
| Imagen | real, pero repetida y con lugares «parecidos» | real y veraz, con pies descriptivos y repeticiones como máximo de 3 | Por encima en veracidad. Por debajo de What If en CGI fotorrealista. |
| Espectáculo | clip de stock | escena propia (3D + compuesto sobre ISS + suelo de Madrid) con sonido | Cerca de What If en concepto. Por debajo en acabado: la estela 2D no es una simulación volumétrica. |
| Grafismo | una familia | contorno con brillo, pasillo difuso, mapa con límites reales, gráfico de medidas, parallax | Mejor. Por debajo de Kurzgesagt, que tiene ilustración propia en cada plano. |
| Ritmo y gancho | a la par | a la par, con avance del espectáculo en el prólogo | A la par (pendiente de voz) |

**Veredicto honesto:**
- Es la primera versión que veo **digna de revisión seria**: cumple las 5 correcciones y no tiene planos quietos ni lugares falsos.
- **No la llamaría «a la altura de Kurzgesagt»:** ellos tienen ilustración original en cada plano y nosotros, imagen real con grafismo encima. Es otro estilo, más cercano a What If con material real.
- Sin voz no se puede cerrar el juicio de retención.
- Lo siguiente que más subiría el nivel es **la voz**, que necesita el OK de créditos de Christian.

## v5 (27/12) · regla de variedad sonora + 4 arreglos de prólogo
- **Por qué:** Christian, tras ver la v4: «escucho en la transición todo el rato el mismo sonido». Era cierto. Todas las transiciones usaban el mismo whoosh sintético (~127 veces), más un golpe y un rumor siempre iguales. Fallo mío, y la revisión de fase solo había mirado la imagen. **Aprendizaje:** la puerta B+ revisa también el sonido, con auditoría.
- **Sonido nuevo** (`MONTAJE/sonido_v5.py`):
  - Banco de 72 efectos reales de la biblioteca de vidIQ.
  - 68 archivos usados en 7 familias.
  - Regla de 90 s y 3 usos impuesta por el motor.
  - 59 % de los cortes en seco.
  - Foley ligado a la imagen.
  - Clímax con «la luz llega antes que el sonido».
  - Música con cambio de progresión cada 40 s.
  - Auditoría en `SALIDA/AUDITORIA_SFX.md`: **CUMPLE**.
- **Imagen:**
  - Apertura con nuestro impacto sobre Madrid.
  - La silueta del prólogo pasa de 12 s a 2,7 s.
  - Un solo planisferio en «NINGUNO CONOCIDO».
  - 3 siluetas en la ventana en total.
- **Técnico:** 753,4 s, −13,9 LUFS, pico de −3,0 dBTP, 0 tramos quietos.
- **[PENDIENTE]** Confirmar las condiciones de uso de la biblioteca de vidIQ en YouTube.
