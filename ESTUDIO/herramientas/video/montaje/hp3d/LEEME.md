# Motor 2.0 de HistoriasProhibidas (D-ESTUDIO-042) · solo para este canal

| Pieza | Archivo | Qué hace |
|---|---|---|
| Maqueta 3D | `hp3d/maqueta.html` + `hp3d/render.js` | Maqueta de papel/cartón (three.js, WebGL en Chromium headless): suelo con surcos, caminos, edificios encalados con teja, tapias, árboles facetados, humo, marcas de lacre que caen con onda y rótulos en Special Elite. La cámara vuela por puntos clave. Escena en JSON (ej.: `CANALES/jager-crime/VIDEOS/2026-12-21_los-galindos/MONTAJE/3d/cortijo.json`). |
| Acabado | `hp3d/acabado.py` + `hp3d/hp_sepia.cube` | LUT sepia FIJA del canal (protege el rojo lacre), desenfoque de movimiento (render a 60 fps → mezcla a 30), grano, viñeta y aviso «RECREACIÓN». |
| Grafismo 2D | `grafismo_hp.py` | `hp_plano`, `hp_cronologia` (tiempo contado), `hp_expediente` (frase subrayada a pluma + anotación en lacre + sello de CERA), `hp_parallax` (2,5D sobre fotos libres). |
| Vertical | `reencuadre_hp.py` | 16:9 → 9:16 siguiendo el foco (movimiento, bordes, lacre) con cámara suavizada. Para material filmado y 3D; los rótulos se rehacen en vertical nativo. |
| Verticales | `viral_hp.py` | Fórmula «puerta viral» (hook ≤10 palabras, un mundo, sellos de texto, una palabra). |

Reglas del canal que el motor respeta:
- Sin sellos de caucho, porque son de Código Mafia; aquí, lacre de cera.
- Sin caras de víctimas.
- Todo lo recreado lleva «RECREACIÓN» y «ESQUEMA · NO A ESCALA».
- Las posiciones que no constan en las fuentes no se marcan.

Uso:
```
node hp3d/render.js escena.json carpeta_fotogramas        # 60 fps
python3 hp3d/acabado.py carpeta_fotogramas salida.mp4 --nota "RECREACIÓN · …"
```
