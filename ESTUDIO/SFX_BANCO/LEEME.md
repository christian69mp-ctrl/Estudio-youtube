# Banco de efectos de sonido (SFX) del estudio

Banco compartido por todos los canales de documentales. Sirve para cumplir la **REGLA DE VARIEDAD SONORA** de `ESTUDIO/REFERENCIAS/GUIA_EDICION_EPICA.md`: en cada vídeo largo, **40 o más SFX distintos de al menos 6 familias**, ningún archivo repetido antes de **90 s** y como mucho **3 usos** por archivo.

## Qué hay

231 sonidos en FLAC 48 kHz / 16 bit (225 originales y 6 de `mar/`, añadidos el 28/12/2026) (sin pérdida; se abre en cualquier editor y en ffmpeg). Todo es **síntesis procedural propia** (`generar.py`): no contiene muestras de terceros, así que la licencia es **propia** y apta para uso comercial en YouTube sin atribución.

| Carpeta | Nº | Contenido |
|---|---|---|
| `whoosh/` | 36 | aire (pasos de cámara), graves, rápidos (swish), Doppler, succiones inversas (reverb invertida) y aspiraciones que cortan en seco |
| `riser/` | 24 | risers de 2-8 s: de ruido, tonales, de Shepard (subida infinita) y de tensión tipo cuerdas con platillo invertido |
| `impacto/` | 36 | impactos cinematográficos con sub y cola de reverb, metálicos, golpes secos, tambor tipo taiko y golpes distorsionados |
| `braam_drone/` | 24 | braams (5 intervalos distintos), drones tensos graves y drones agudos disonantes de 8-12 s |
| `foley/` | 51 | papel (hoja, arrugar), sello, máquina de escribir, obturador, latido, reloj, pasos, puerta (chirrido, portazo), cristal, cerrojo |
| `digital/` | 40 | glitch, teletipo, interferencia de radio, alarmas (6 patrones), bips de interfaz, Morse, escaneo de datos |
| `ambiente/` | 14 | bucles sin costura de 20 s: viento (3), sala de máquinas, cabina de avión, ciudad de noche, celda de piedra, tormenta, campo de noche |
| `mar/` | 6 | **Añadida el 28/12/2026** (Jager Explica, vídeo del tsunami; OK de Operaciones). Bucles de 20 s: orilla con olas (2), mar abierto y puerto. One-shots: resaca de agua en la arena (2). Solo se añadieron archivos: los 225 anteriores no cambian. **Pendiente de escucha humana:** si suena sintético, no se usa |

`MANIFIESTO.csv` describe cada archivo: familia, duración, origen, licencia, descripción, sonoridad medida (LUFS), pico verdadero (dBTP) y semilla. La duración de la columna `duracion_s` es la real del archivo (con la cola de reverb); la que aparece dentro de la descripción es la del cuerpo del sonido.

**Niveles:** one-shots a ≈ −16 LUFS integrados; ambientes a ≈ −28 LUFS; pico verdadero ≤ −1 dBTP en todos. Si un sonido es tan corto que ffmpeg no puede medir su sonoridad integrada, se ajusta por pico (entre −3 y −1 dBTP); en el manifiesto figura como «no medible». Unos pocos foley quedan hasta ~1,3 dB por debajo de −16 LUFS porque el limitador protege el pico. En la mezcla, los SFX van **por debajo de la voz**: como punto de partida, −6 a −12 dB respecto a la narración; los ambientes, aún más bajos (que se noten si se quitan, no mientras están).

## Cómo elegir sin repetir

1. **Antes de montar, haz una hoja de eventos** (`eventos_sfx.csv`) con dos columnas: `t_segundos,archivo`. Una fila por cada vez que suena un SFX.
2. **Rota por descriptor, no solo por archivo.** Dentro de `whoosh/` hay seis subtipos; alterna `aire → rapido → doppler → grave…` en vez de gastar los 10 `whoosh_aire` seguidos. Así la variedad se oye, no solo se cumple en el papel.
3. **Reparte por bloques de 90 s.** Regla práctica: en cada tramo de 90 s, cada archivo aparece como mucho una vez. Si un capítulo necesita el mismo tipo de sonido varias veces (p. ej. sellos), usa los distintos `foley_sello_NN`.
4. **Reserva los sonidos fuertes.** Los braams, los impactos `cine` largos y los risers de 6-8 s son para los giros grandes (gancho, revelación, cierre de capítulo). Un vídeo de 12-15 min no necesita más de 4-6.
5. **Al menos la mitad de los cortes, en seco** o sobre un golpe de la música (regla 3 de la guía). El silencio antes de una revelación pesa más que otro whoosh.
6. **Audita antes de entregar:**

   ```
   python3 ESTUDIO/scripts/auditoria_sfx.py ruta/eventos_sfx.csv
   ```

   Comprueba los 40 archivos distintos, las 6 familias, el intervalo mínimo de 90 s y el máximo de 3 usos. Si sale «NO CUMPLE» (código 1), no se entrega. Su salida es la auditoría que se adjunta a la puerta B+.

Reparto orientativo para un vídeo de 12-15 min (≈ 45-60 eventos): 8-10 whooshes/succiones, 4-6 risers, 6-8 impactos, 3-5 braams/drones, 12-18 foley, 6-10 digitales y 1-3 ambientes de fondo.

## Cómo ligar el foley a la imagen

El foley tiene que **salir de lo que se ve** (regla 4 de la guía), no tapar un corte cualquiera.

| En pantalla | Sonido | Sincronía |
|---|---|---|
| Documento, expediente, BOE, carta | `foley_papel_hoja`, `foley_papel_arrugar` | el pico del sonido cuando la hoja termina de pasar o el documento entra en plano |
| Sello, «CLASIFICADO», «CONFIDENCIAL» | `foley_sello` | el golpe exactamente en el fotograma en que aparece el sello; si el sello entra animado con escala, en el último fotograma de la animación |
| Texto que se escribe letra a letra, titular de prensa antigua | `foley_maquina_escribir`, `digital_teletipo` | el ritmo de las teclas acompaña al de las letras; la campanilla, al final de la línea |
| Foto de archivo que aparece o congelado | `foley_obturador` | el clic en el corte a la foto o en el congelado |
| Cuenta atrás, fecha límite, hora del suceso | `foley_reloj`, `foley_latido` | bajo la narración; el latido acelera hacia la revelación |
| Mapa, datos, gráfica, rótulo técnico | `digital_bip`, `digital_escaneo`, `digital_glitch` | un bip por cada dato que entra; el glitch, en un cambio brusco de pantalla |
| Comunicación de radio o torre de control (dramatizada) | `digital_radio`, `digital_morse` | como cama corta bajo el rótulo «RECREACIÓN» |
| Cabina, avión, barco, fábrica | `ambiente_cabina_avion`, `ambiente_sala_maquinas` | ambiente de fondo durante todo el tramo, fundido de 1-2 s a la entrada y a la salida |
| Prisión, cripta, interrogatorio | `ambiente_celda_piedra`, `foley_puerta_golpe`, `foley_cerrojo`, `foley_pasos` | el portazo en el corte a negro o al cambio de escena |
| Alarma, emergencia, fallo | `digital_alarma` | solo en el momento del fallo; bajar el volumen en cuanto vuelve la narración |

**Consejos de mezcla:** recorta el silencio inicial para que el ataque caiga en el fotograma exacto (los archivos ya empiezan casi en seco). Los `whoosh_succion_reverse` y `whoosh_aspiracion` **terminan** en seco: alinea el final, no el principio, con el corte. Los `riser` también se alinean por el final, con el golpe o la revelación.

## Regenerar o ampliar

```
python3 ESTUDIO/SFX_BANCO/generar.py               # regenera todo (FLAC)
python3 ESTUDIO/SFX_BANCO/generar.py --solo foley  # solo una carpeta
python3 ESTUDIO/SFX_BANCO/generar.py --lista       # catálogo sin generar
```

Cada archivo tiene una semilla fija derivada de su nombre: con la misma versión de numpy sale idéntico. Para ampliar una familia, sube la cantidad en `CATALOGO` (las variantes nuevas reciben semillas nuevas y las existentes no cambian) o añade una función nueva. Requisitos: python3, numpy y ffmpeg.

## Licencia y origen

- **Origen:** síntesis propia del estudio (osciladores, ruido, modos resonantes y reverb por convolución sintética), generada con `generar.py`.
- **Licencia:** propia; uso comercial libre en los canales del estudio. No requiere atribución.
- **No se incluyeron packs de Kenney (CC0):** en la sesión de creación (27/12/2026) kenney.nl respondía 403 desde este entorno. Si se añaden más adelante, comprobar el `License.txt` de cada pack (debe decir CC0), guardarlos en su carpeta de familia con el prefijo de la familia y añadir sus filas al manifiesto con origen «Kenney + nombre del pack» y licencia «CC0».
- No añadir sonidos de YouTube, Freesound sin licencia clara, Zapsplat ni packs «free» sin licencia explícita.

## AVISO (27/12/2026): risers de «ruido»
En la escena de prueba de Archivos, `riser_ruido_*` se ve en el espectrograma como un muro de ruido de banda ancha que puede sonar a estática. Hasta que se revisen al oído, NO usar `riser_ruido_*` en transiciones; usar `riser_tonal`, `riser_shepard` o `riser_tension`. Si se usan, con filtro paso bajo (≈ 6 kHz) y como mucho 1-2 s.
