# Planos 3D «calidad cine» para la animática v10 (D-ESTUDIO-087) · propuesta del 29/12/2026

Canal: Jager Explica | Proyecto: Por qué los aviones no vuelan en línea recta | Fase: animática cerrada (v10). El 3D de cine es un plano de **apoyo**.

**Reglas que no cambian:**
- El cuaderno (papel crema, rótulos Fredoka y Caveat, pósits, regla de capítulos y página que pasa) y los gráficos propios siguen siendo la base: globo y mapa dibujados, regla, rutas, Tissot y naranja.
- Las fotos NASA no se sustituyen: son material real.
- Los minutos son los de la v10 con la pista guía. Con la voz real cambiarán; cada plano va atado a su frase (`ix('…')` en `montaje_avi.py`).

**Límite que hay que respetar: material real ≥ 25 % (Operaciones).**
- [CÁLCULO PROPIO sobre la v10, con `montaje_avi.py`]
  - Clips de stock reales: 76,8 s (12,6 %).
  - Fotos NASA: 48,8 s (8,0 %).
  - Total estricto: 27,6 %.
- Si se cambiaran por 3D los 9 planos de la tabla A tal cual (42,4 s de stock), el material real bajaría al **20,6 %**: faltarían 26,7 s.
- **Plan recomendado (≥ 25 %)**, indicado en la columna «Plan» de la tabla:
  - **Se hacen en 3D:** n.º 1, 3, 5b, 6 y 7. Los n.º 6 y 7 ya son gráficos, así que no restan material real. Se pierden unos 16,6 s de stock → **≈ 24,9 %**.
  - **N.º 4:** en vez de 3D, detalles del **mapa REAL de 1569** (Commons), que también es material real. No resta nada y quita el stock genérico.
  - **N.º 2:** una foto NASA real de Escandinavia de día (2-3 s, images.nasa.gov, gratis) en lugar de 3D. Con eso se llega al **≈ 25,3 %**.
  - **N.º 5a, 8 y 9:** se quedan como stock real por ahora. Pasan a 3D solo si se añade más material real en otro sitio.
- Cuentas aproximadas: con la voz real cambian las duraciones y se vuelven a medir con `python3 MONTAJE/montaje_avi.py tabla`.

## A · Cambiar por 3D de cine (prioridad de arriba abajo)

| # | Minuto (v10) | Frase | Ahora | Plano 3D de cine propuesto | Por qué | Plan |
|---|---|---|---|---|---|---|
| 1 | 0:05,4-0:07,4 | «Si alguna vez has mirado la pantallita en un vuelo largo…» | Clip genérico de ventanilla con nubes | **Ventanilla de avión a 11.000 m con la Tierra curva y el amanecer.** Se ve el borde del ala y, al fondo, la costa de Noruega. Toma lenta de 2-3 s, HDRI de cielo y volumétricos. | El gancho. Enseña «vamos tan al norte» desde dentro del avión. | 3D |
| 2 | 0:36,2-0:44,2 | «Sale hacia el noreste y pasa rozando Estocolmo… por Suecia» | Globo 3D (gráfico) | **Cámara de cabina sobrevolando Escandinavia:** lagos, bosque y el archipiélago de Estocolmo, de día. 2 s **dentro** del plano del globo (corte y vuelta al globo). | Sustituye a la aurora que quitamos. Hace real «por Suecia». Lleva el rótulo «RECREACIÓN». | foto NASA real (3D solo si no hay foto) |
| 3 | 1:32,9-1:37,6 | «Puedes comprobarlo en casa.» | Clip de stock de un globo escolar girando | **Globo terráqueo realista sobre una mesa de madera, con un hilo rojo tenso de Madrid a Tokio** que sube por el norte. Luz de ventana, PBR y profundidad de campo. | Es el experimento que cuenta la voz. Ahora mismo el hilo no se ve. | 3D |
| 4 | 5:19,4-5:28,1 y 5:44,1-5:52,1 | «Y ahora sí: ¿por qué pasa todo esto?» / «en el siglo XVI, lo difícil no era ir por el camino más corto» | Clip de stock de un mapa antiguo de África (ya **sin** el sello 1569) | **Mesa de cartógrafo del siglo XVI:** pergamino con una carta náutica genérica (no el mapa de Mercator), compás de puntas, regla de latón y vela. Travelling lento. Rótulo «RECREACIÓN». | Sustituye al stock que mezclaba un mapa cualquiera con 1569. Ambienta la explicación. | mapa real de 1569 (no 3D) |
| 5 | 5:52,1-6:06,8 | «Y la herramienta era la brújula… el marino trazaba una línea con la regla, medía el ángulo y lo seguía» | Clip de una brújula sobre fondo gris | **La regla de latón traza un rumbo sobre la carta**, la brújula al lado marca el ángulo y la aguja se estabiliza. | Enseña el gesto exacto que describe la voz (la loxodrómica a mano). | 5a (5:52-5:54, brújula) se queda; 5b (6:00-6:06, la regla traza el rumbo) en 3D |
| 6 | 6:40,9-6:55,4 | «Imagina el globo envuelto en un tubo de papel… desenrolla… En el ecuador, todo encaja… arriba y abajo hay que estirar» | Escena 3D web (three.js) del tubo | **El globo dentro de un cilindro de papel translúcido** que se proyecta, se desenrolla y se estira arriba y abajo. Papel con textura de cuaderno, luz suave y sombras. Los rótulos «ENCAJA» y «ESTIRA» van encima, como ahora. | Es la explicación central del «porqué». Merece la mejor calidad. | 3D |
| 7 | 8:41,9-8:55,9 | «Intenta aplanar la piel de una naranja… no se puede pasar a un papel sin deformar» | Escena 3D web de los gajos | **Una naranja real (PBR) que se pela en gajos y se aplasta sobre la mesa**, dejando huecos. Después, la misma piel con la Tierra. | Lo táctil convence más que el gráfico plano. | 3D |
| 8 | 10:08,5-10:15,0 | «No es un rodeo.» | Clip genérico de un ala entre nubes | **El avión visto desde fuera siguiendo el arco sobre el globo realista**, con estela y amanecer. Toma de cierre. | Cierra la idea con la imagen del gancho. | stock por ahora |
| 9 | 4:19,4-4:26,1 | «…tu cerebro piensa que es un rodeo» | Clip de siluetas en un aeropuerto | **Pantalla del asiento con la ruta curva** (sin logos) y la mano de un pasajero. | Enseña la «pantallita» que dice la voz. | stock por ahora |

## B · Se queda como está (material real que enseña lo que se cuenta)

| Minuto | Plano | Motivo |
|---|---|---|
| 0:44-0:50 | Tokio, skyline (Pixabay) | Tokio real, la llegada del viaje. |
| 2:59-3:00 y 7:25-7:32 | Groenlandia: icebergs y fiordo | Groenlandia real. |
| 1:20-1:26 y 10:21 | Despegue al atardecer | Lleva el aviso «HOY, ESTOS VUELOS RODEAN RUSIA», sin voz nueva. Si hiciera falta, sería el n.º 10 de la lista. |
| 3:54-4:00 | Niñas con un globo en clase | «el mapa del colegio»: es el contexto real. |
| 4:30-4:34 | Ventanilla nocturna (3 s) | Ya recortada. Si sobra tiempo de render, podría hacerse en 3D, pero no es prioritario. |
| Todas | Fotos NASA (11) | Material real con fuente: no se tocan. |

## Lo que necesito del módulo de Oficina 3D
- Salida en **1920×1080 a 25 fps**: MP4 o secuencia de JPG (el motor ya lee los dos, `('mp4', ruta, t0, t1)` o `('3d', escena, t0, t1)`).
- Duración por plano: la de la frase más 1 s de margen.
- Sin texto ni logos dentro del render: los rótulos los pone el motor.
- Color: **neutro**. El LUT de Explica (0,80) lo aplico yo, solo si el plano 3D se trata como «material de apoyo», para que case con el stock.
- Los planos 2, 4 y 5 llevan «RECREACIÓN» en el montaje.
- Coste: 0 (Blender, HDRI y texturas CC0).

## Aprobado por Operaciones (29/12) y aplicado
- **Aprobado** el plan recomendado:
  - En 3D (lo hace Oficina 3D): n.º 1, 3, 5b, 6 y 7.
  - N.º 4, con el mapa real. N.º 2, con una foto NASA real.
  - N.º 8 y 9, en stock por ahora.
- **«RECREACIÓN»** va solo en los planos que podrían confundirse con un lugar o un momento reales: la cabina sobre Escandinavia y la mesa del cartógrafo, si algún día se hacen. El globo, la naranja y el tubo **no** lo llevan, porque son demostraciones.
- **Hecho en el motor:**
  - **N.º 4:** «Y ahora sí: ¿por qué…?» y «Porque en el siglo XVI…» ya no usan el clip de stock del mapa antiguo. Van con 3 + 3 detalles del **mapa real de 1569** (Commons).
  - **N.º 2:** en «Sí: para ir a Japón… por Suecia» entra **la foto NASA real de Escandinavia de día**:
    - origen: MODIS, satélite Terra, 15/03/2002, `GSFC_20171208_Archive_e001243`, dominio público, NASA Earth Observatory;
    - archivo: `MATERIAL/nasa/escandinavia_modis.jpg`;
    - lleva su inserto, «Escandinavia de día: Suecia y el mar Báltico», y su ficha en `nasa.json`;
    - en images.nasa.gov la ficha se titula «Lillehammer, Norway 1994», pero la descripción oficial fecha la imagen en 2002. Uso la descripción.
- **Material real:** 27,8 % con estos cambios. Al entrar los 3D n.º 1, 3 y 5b, que sustituyen unos 13 s de stock, quedará en un **≈ 25,7 %** [CÁLCULO PROPIO, aproximado].

## Render (29/12) · Blender 4.0.2 (apt), Cycles en CPU, coste 0 · PENDIENTE DE REVISIÓN DE OPERACIONES (no montados)
- Escenas: `MONTAJE/cine/p3_globo_hilo.py`, `p6_tubo.py`, `p7_naranja.py` y `p5_regla_rumbo.py`, con la base común `comun.py`: acabado cine para la API de Blender 4.0 que reutiliza los materiales de `ESTUDIO/herramientas/cine3d/cine3d.py`.
- Montaje de cada plano: `MONTAJE/cine/ensamblar.py`. Se renderiza 1 de cada 2 fotogramas a 960×540; el script interpola a 25 fps (minterpolate), quita ruido (hqdn3d: el Blender de apt no trae OpenImageDenoise) y escala a 1920×1080.
- Clips en `PIEZAS/cine/`:
  - p3_globo_hilo (5,1 s);
  - p6_tubo (14,5 s);
  - p7_naranja (14 s);
  - p5_regla_rumbo (6,4 s; lleva «RECREACIÓN» en el montaje).
  - Hoja: `SALIDA/HOJA_PLANOS_CINE_D087.jpg`.
- Texturas:
  - madera `wood_table_001` y HDRI `brown_photostudio_02`, de Poly Haven (CC0);
  - Blue Marble (NASA, DP);
  - mapa dibujado (Natural Earth, DP);
  - la carta náutica es una red de rumbos generada por código, sin ninguna costa real.
- **El n.º 1 (ventanilla) no se hace:** tras 4 pruebas no supera al clip real de stock (sol quemado, nubes procedurales poco creíbles). Se queda el clip real.
- Limitaciones a la vista:
  - la naranja sale algo pálida (AgX);
  - grano fino en zonas oscuras pese al denoise;
  - el hilo del n.º 3 queda en la parte alta del globo.
- **Re-render del 29/12 por la tarde con `pip install bpy`:** Blender 5.3.1, el `cine()` nativo de cine3d con OIDN, todos los fotogramas sin interpolar, 1280×720 escalado a 1080p y 12 muestras. Hacen falta `apt-get install -y libegl1 libgl1`. Las escenas corren con `python3 pX.py salida` y `comun.py` elige el acabado según la versión de Blender. La naranja ya sale naranja (AgX Punchy y albedo más oscuro) y el pergamino tiene más tono. Ya no hay grano. Clips sustituidos en `PIEZAS/cine/` y hoja nueva.
- **29/12 por la noche · montados los 4 planos.** El n.º 3 y el n.º 6 estaban aprobados. El n.º 5b y el n.º 7 llevan hechos los retoques que pidió Operaciones:
  - **5b:** brújula con rosa de los vientos, aguja de dos colores y cristal sin sombra negra; trazo de grafito más grueso y oscuro.
  - **7:** naranja intensa con poros y brillo; albedo blanco en el canto y por dentro; la piel se aplasta boca arriba desde el polo norte; al pasar a la Tierra, el centro es el casquete ártico.
- Animática **v11** con los planos de cine: `SALIDA/ANIMATICA_GUIA_v11_540p.mp4` y `HOJA_v11_cada10s.jpg`.
  - freezedetect: solo los créditos (2,8 s) y 2,5 s justos en el 9:55, al límite.
  - Material real: **26,0 %** estricto.
- **Naranja, último retoque (notas de Operaciones de las 16:39):** mientras está entera ya no tiene costuras. Hasta 1,6 s se ve una esfera continua con poros y brillo ceroso; los gajos aparecen cuando la piel empieza a cortarse y abrirse. Solo se han re-renderizado los fotogramas 1-40. Los demás puntos ya estaban hechos: poros con normal de hoyuelos (Voronoi y bump), coat ceroso, albedo blanco por dentro y en el reverso, brújula con rosa, aguja de dos colores con eje y cristal con reflejo.
