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
