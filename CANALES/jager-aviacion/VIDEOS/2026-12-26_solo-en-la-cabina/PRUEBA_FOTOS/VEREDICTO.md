# Prueba 2: foto real de Pixabay más gráfico (27/12)
Etalonaje propio (`grade.py`): exposición baja, sombras frías, contraste, nitidez tras el reescalado, viñeta y grano. Las fotos vienen de la API de Pixabay (largeImageURL, 1280 px); para el montaje se piden en tamaño completo con calma.

| Fotograma | Fuente (licencia de Pixabay) | Revisión | Veredicto |
|---|---|---|---|
| `cabina_dos_pilotos.jpg` | pixabay.com/photos/cockpit-pilot-people-men-airplane-2576889/ (StockSnap) | Avión de línea, dos pilotos de espaldas, sin caras ni logos. **Ojo:** está en tierra (se ve la pista); para crucero solo valen los recortes del panel y las espaldas | **PASA**, como imagen genérica y sin rótulo |
| `cabina_vacia.jpg` | pixabay.com/photos/cockpit-plane-a380-flying-aircraft-1669254/ (pinokw) | Cabina de Airbus (A380 según la etiqueta), en penumbra y con los asientos vacíos: sirve para «el asiento vacío». No es un A321, así que va sin rótulo | **PASA**, genérica |
| `pasillo.jpg` | pixabay.com/photos/transportation-system-travel-plane-3274568/ (nickzigic) | Pasillo en penumbra, pasajeros de espaldas, sin caras reconocibles | **PASA** |
| `puerta_grafico.jpg` | Gráfico propio (`puerta_graf.py`) | En Pixabay no hay foto de puerta de cabina con teclado, así que va como gráfico explicativo (estilo plano técnico, paleta del canal). No pretende ser una foto. Retoques pendientes: el título roza la puerta y la cota del cerrojo cruza el teclado | **PASA como GRAF**, con retoques |

Descartados en la revisión:
- 2671082: cabina militar de carga, con uniformes.
- Vídeo 174416: lleva incrustados «PLAY/SP» de VHS.
- Avionetas, cazas y maquetas.
- Fráncfort 2364914: se ve un avión con la librea de Lufthansa, así que la fila 17 pasa a mapa.
Vídeos útiles para el detalle: 83156 (panel de radio de un 737, en 4K) y 242 (NASA, pantallas de cabina).

## Gráfico de la puerta v2 (27/12, tras la revisión de Operaciones)
Archivos: `puerta_grafico_v2_rojo.jpg` y `puerta_grafico_v2_ambar.jpg` (LED rojo antes del código, ámbar durante la cuenta atrás). Script: `ESTUDIO/herramientas/video/montaje/grafico_puerta.py`.
- **Veracidad:** fuera el «SOLO SE ABRE DESDE DENTRO». Ahora dice «DESDE FUERA: código de emergencia + espera» y «DESDE DENTRO: se puede abrir o bloquear». Sin cifras, que vendrán del PDF.
- **Nivel:**
  - vista 3/4 con cámara real (look-at) y suelo en perspectiva;
  - la hoja de la puerta, retranqueada y con el canto en corte (acero / núcleo / acero, marcado «no a escala»);
  - textura cepillada, mirilla, manilla y ventilación;
  - el panel del teclado con volumen (cara, canto y tapa);
  - el LED ilumina la pared y la puerta (luz aditiva);
  - profundidad de campo en los laterales, bloom, viñeta y grano.
- **Corregido:** el título ya no roza la puerta; no hay cotas que crucen el teclado.
- Autocrítica: sigue siendo un gráfico, no una foto, y es lo que pretende. La flecha «DESDE DENTRO» apunta a la cara exterior (la vista es desde el pasaje); en la animación se resuelve con un corte al lado de cabina o con la flecha en la cerradura.
