# Shapira · planos 3D «calidad cine» en Blender (D-ESTUDIO-087, 29/12)

Los tiempos son los de la copia de revisión v6.3 (shapira_v63rev.mp4, 10:14).

**Reglas de este vídeo:**
- **Todo plano 3D lleva el rótulo «RECREACIÓN 3D».** Nunca se presenta como foto ni como reproducción.
- **Las reproducciones reales no se tocan:** facsímil de Ginsburg, The Graphic, litografía de Dangerfield, notas de Shapira, tira de Dersh1.png, estela, fotos de la LoC y Rembrandt.
- **El 3D sustituye dibujos 2D (ESQ_*) y fichas de pergamino, no fotos reales.** Hoy el material real es el 48,7 % y la regla D-072 exige ≥ 45 %. Si una escena 3D sustituye una foto, la cuenta baja; por eso, donde se propone 3D junto a una foto, va como plano extra y no en su lugar.
- **Look:** el del canal, el «archivo iluminado». LUT ámbar (`acabado.py --canal archivos --recomendado`), luz de vela motivada con parpadeo, polvo volumétrico, profundidad de campo poco profunda y grano 6. Sin personas con cara: siluetas, manos o fuera de plano.
- **Las tiras en 3D no copian el texto real.** Las letras serán trazos abstractos o, como mucho, la textura de Dersh1.png, rotulada como RECREACIÓN.

## A · Prioridad 1: sustituyen dibujos 2D (no cambian la cuenta de material real)

| # | Minuto | Plano actual | Escena 3D propuesta | Dur. |
|---|---|---|---|---|
| A1 | 0:32 | ESQ_TIRAS15 «desaparecen» | Las 15 tiras de cuero oscuro sobre una mesa de madera, a la luz de una vela. La vela se apaga tira a tira, y cada una se funde con el humo hasta que la mesa queda vacía. | 2,7 s |
| A2 | 2:14 | ESQ_TIRAS15 «15 TIRAS» | La misma mesa con las 15 tiras plegadas y la capa negra brillante. La cámara pasa rasante por encima, con bokeh de vela. | 5,1 s |
| A3 | 2:19 | ESQ_TIRA «9 × 18 cm» | Una tira sola con una regla de latón antigua al lado y la escala rotulada. Macro con luz rasante. | 3,2 s |
| A4 | 9:18 | ESQ_TIRA «SIN CARBONO 14» | La mesa vacía, con la huella de polvo donde estaban las tiras. La cámara se acerca. | 6,0 s |
| A5 | 1:20 | ESQ_ESTELA (el calco) | La estela de basalto en el desierto, al atardecer. Unas manos fuera de plano aprietan contra las letras un papel húmedo. Inscripción abstracta, no el texto real. | 4,8 s |
| A6 | 1:25 | ESQ_ESTELA_ROTA | La estela al fuego, de noche: brasas, vapor del agua fría, una grieta que se abre y la piedra que se parte en pedazos. Sin personas. | 7,5 s |
| A7 | 5:03 | ESQ_MARGEN «2022» | Un rollo de la Torá abierto sobre un atril. Una cinta métrica mide el margen inferior y una tira se superpone, translúcida, para mostrar que no cabe. «2022 · DEMASIADO ESTRECHO». | 10,3 s |
| A8 | 3:34 | ESQ_ROLLO | Un rollo genérico desplegándose a la luz de la vela (Diez Mandamientos: trazos abstractos). | 3,3 s |

## B · Prioridad 2: escenas nuevas, como plano extra o en lugar de una ficha de pergamino

| # | Minuto | Dónde | Escena 3D propuesta | Nota |
|---|---|---|---|---|
| B1 | 1:01 | «En Jerusalén abre una tienda de antigüedades» | Interior genérico de una tienda de antigüedades de Jerusalén en el siglo XIX: estanterías con vasijas, lámpara de aceite, polvo en un haz de luz. RECREACIÓN, no la tienda real. | Va junto a la foto real de la calle de los Cristianos, no en su lugar. |
| B2 | 0:11 y 5:13 | «Hay cola en el Museo Británico» / «Pero en 1883, nadie lo midió» | Sala de exposición victoriana: vitrina con dos tiras, lámparas de gas y siluetas de visitantes desenfocadas al fondo. | Como plano extra. Las fotos de la LoC se mantienen. |
| B3 | 2:33 | «una cueva junto al Wadi Mujib» | Interior de una cueva de caliza con polvo volumétrico y un haz de luz por la boca. Al fondo, un fardo de tela oscuro. | Junto al paralaje del cañón (foto real). |
| B4 | 6:06 | Ficha «DE 1.000.000 £ A 10 £» | Sala de subastas victoriana en penumbra: el martillo cae sobre el atril y aparece el rótulo «1885 · UNAS 10 £». | Sustituye una ficha, no una foto. |
| B5 | 8:57 | «Porque las tiras no están» (ficha DESAPARECIDAS) | Un desván con baúles bajo una sábana y una vela. La cámara se acerca a un baúl abierto y vacío. | Además, cierra la pregunta del final («en algún desván»). |
| B6 | 3:38 | Ficha «UN MANDAMIENTO DE MÁS» | Una tira a la luz de la vela, con una línea de trazos abstractos que se ilumina. Encima, el rótulo. | Va con la frase (d) cuando se grabe. |

## C · Propuesta que NO recomiendo

- **El hotel de Róterdam (5:42).** Es el lugar de su muerte, que las fuentes describen como suicidio. Recrearlo, aunque sea genérico, va contra el trato respetuoso del canal y contra lo que ya se decidió en el guion («su retrato en penumbra, sin imagen del lugar»). También puede rozar las normas de YouTube sobre autolesiones. Propongo dejar el retrato en penumbra. Si hace falta un plano extra, que sea una vela que se apaga sobre una mesa, sin ningún lugar reconocible.

## Entrega al módulo Blender (Oficina 3D)

Por cada plano:
- 1920×1080 a 30 fps, la duración de la tabla más 1 s de margen en cada extremo, sin rótulos (se ponen en el motor);
- EXR o ProRes;
- en `shap/blender/<id>.mov`.

El motor los mete como `PLX:` o `RELIEVE:` (plano_clip), con la luz de vela y la LUT del canal encima.
