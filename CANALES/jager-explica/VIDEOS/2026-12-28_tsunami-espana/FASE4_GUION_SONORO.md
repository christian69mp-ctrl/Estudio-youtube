# Tsunami en España · FASE 4: guion sonoro plano a plano

> Las fases 2 (0e9ea33) y 3 tienen el OK de Operaciones. **Sin coste:**
> - música propia (el motor de síntesis del piloto);
> - SFX solo de `ESTUDIO/SFX_BANCO` (síntesis propia).
>
> **Nada se monta ni se renderiza antes del 03/01.**
>
> Los tiempos son los de `FASE2_GUION_CRONOMETRADO.md`. Se reajustan con la voz real, igual que en el piloto.

## 0. Lo que falta en el banco y cómo lo propongo resolver

**[HECHO]** El banco compartido (225 sonidos) **no tiene ningún sonido de mar**: ni olas, ni orilla, ni puerto. Lo he comprobado en `MANIFIESTO.csv`: las familias de ambiente son viento, ciudad, campo, tormenta, cabina, sala de máquinas y celda. En un vídeo de tsunamis, el mar es el foley motivado por la imagen.

**Propuesta, sin coste:** añadir a `generar.py` una familia nueva, `ambiente_mar`, con síntesis propia y la misma licencia propia del banco:
- `ambiente_mar_orilla_01-02`: rompiente suave con resaca en la arena, en bucle de 20 s;
- `ambiente_mar_abierto_01`: oleaje grave sin rompiente;
- `ambiente_puerto_01`: agua contra un muelle, con crujidos de amarras;
- `foley_agua_resaca_01-02`: el agua que se retira por la arena, un one-shot de 3-4 s.

Como el banco es compartido por todos los canales, **pido tu OK antes de tocarlo**.

**Si no hay OK:** esos planos van en seco o con `ambiente_viento`. No se usa nunca `ambiente_tormenta`, que fue el ruido de la v6 del piloto.

**Salvaguardas (las del piloto):**
- todo ambiente va como cama: como máximo 12 s, fade de al menos 0,8 s y ganancia de 1,4 como mucho;
- nada de `riser_ruido`;
- el «trueno» solo con `impacto_distorsion`.

## 1. Música: un tema propio por capítulo

El motor es `musica()` del piloto: síntesis propia, con una progresión que cambia cada ~40 s.

| Bloque | t | Carácter | bpm · transp. · modo |
|---|---|---|---|
| Gancho | 0:00 | Los 4 primeros s **sin música**: solo el mar. Después, pulso grave contenido | 66 · −2 · suave |
| 1 · Qué es un tsunami | 0:40 | Curiosidad, con un pulso ligero que acelera en «al frenar, crece» | 88 · 0 |
| 2 · 1755 | 2:57 | Solemne y lento, sin percusión | 70 · −3 · suave |
| 3 · ¿Por qué aquí? | 4:12 | Geológico: drone grave y notas espaciadas | 76 · −4 · suave |
| 4 · 2003 | 4:54 | Reportaje, más luminoso | 92 · +2 |
| 5 · Cómo se entera España | 6:16 | Tecnológico, pulso regular «de sala de control» | 100 · 0 |
| 6 · Atlántico | 7:25 | Construcción épica que crece hacia los «55 min» | 92 · −1 |
| 7 · Mediterráneo | 8:20 | Urgente, más rápido | 112 · +1 |
| 8 · ¿Me preocupo? | 9:35 | Calma: baja la tensión | 60 · −5 · suave |
| 9 · Qué harías tú | 10:14 | Resolutivo y claro | 84 · 0 |
| Cierre y pantalla final | 11:07 | El tema del gancho resuelto, en tono mayor | 72 · 0 · suave |

**Silencios** (la música cae a 0 y no suena ningún SFX):

| t | Tras la frase | Pausa | Por qué |
|---|---|---|---|
| 0:49 | «Murieron 227.899 personas» | 0,8 s | Respeto |
| 4:11 | «Solo en España… más de mil personas» | 1,0 s | Respeto |
| 6:16 | Antes de «¿quién te avisaría?» | 0,6 s | Re-gancho |
| 9:22 | Tras «la llegada sería instantánea…» | 1,2 s | Clímax: el silencio pesa más que otro golpe |

**Mezcla** (la del piloto):
- voz normalizada a RMS 0,16;
- *ducking*: la música baja un 62 % y los SFX un 45 % mientras hay voz;
- master a −14 LUFS con pico ≤ −1 dBTP.

## 2. Eventos de SFX (borrador de `eventos_sfx.csv`)

Regla: el mismo archivo nunca dos veces en menos de 90 s, y como mucho 3 usos. Cada evento va motivado por lo que se ve.

| t | Archivo (banco) | Motivo en la imagen |
|---|---|---|
| 0:00 | *ambiente_mar_orilla_01* (nuevo) | La Caleta: el mar de la playa |
| 0:04 | impacto_distorsion_01 (bajo) + drone_tenso_01 | El temblor lejano del fondo marino |
| 0:06 | whoosh_grave_01 | Entra el MAPA-RELOJ |
| 0:09 | digital_bip_01 | Aparece la etiqueta «Málaga ≈20 min» |
| 0:11 | braam_cine_01 | «INSTANTÁNEO»: el golpe grande del gancho |
| 0:17 | foley_papel_hoja_01 | La página del BOE |
| 0:27 | whoosh_doppler_01 | La onda de 2003 cruza hacia Baleares |
| 0:38 | whoosh_aire_01 + impacto_seco_01 | Logo (stinger de marca) |
| 0:40 | whoosh_rapido_01 + impacto_metal_01 | Stinger de la tarjeta del capítulo 1 |
| 0:42 | digital_escaneo_01 | El altímetro del satélite Jason (PIA07219) |
| 0:45 | digital_teletipo_01 | Las cifras de 2004 aparecen una a una |
| 0:54 | *ambiente_mar_orilla_02* (nuevo) | Olas de playa normales (Pixabay 4988) |
| 0:58 | whoosh_grave_02 | COLUMNA: el fondo empuja el agua |
| 1:09 | impacto_tambor_01 | La chincheta de Lituya: «530 m» |
| 1:22 | whoosh_doppler_02 | El icono del avión cruza: «900 km/h» |
| 1:28 | digital_bip_02 | La regla «20-300 km» |
| 1:34 | drone_agudo_01 (muy bajo) | PIA04373: la ola casi invisible en mar abierto |
| 1:42 | impacto_seco_02 | La chincheta de Messina |
| 1:59 | whoosh_aire_02 | El icono de la bici: «30 km/h» |
| 2:06 | foley_pasos_01 | El icono del corredor: la ola puede ganarle |
| 2:13 → 2:20 | riser_tension_01 → impacto_cine_01 | La ola crece de 1 m a «decenas de m» |
| 2:20 | foley_reloj_01 | TREN DE OLAS: «5-60 min» |
| 2:26 | whoosh_succion_reverse_01 (o *foley_agua_resaca_01*) | El mar se retira por la arena |
| 2:36 | whoosh_aspiracion_01 | La inundación (PIA06671, «Tailandia, 2004 · NASA») |
| 2:44 | whoosh_aire_03 | La flecha sube por el río |
| 2:48 | digital_escaneo_02 | RE-GANCHO: vuelve el MAPA-RELOJ |
| 2:57 | whoosh_grave_03 + impacto_tambor_02 | Stinger del capítulo 2 |
| 3:01 | foley_papel_hoja_02 | El grabado de 1755 (papel) |
| 3:07 | whoosh_doppler_03 | La onda sale de Lisboa hacia el golfo |
| 3:11 | impacto_cine_02 | «Más de 10 metros» |
| 3:16 | foley_sello_01 | Chincheta de Ayamonte |
| 3:28 | foley_sello_02 | Chincheta de Cádiz |
| 3:39 | foley_sello_03 | Chincheta de Sevilla |
| 3:55 | whoosh_aire_04 | Zoom de salida a A Coruña |
| 4:12 | whoosh_rapido_02 + impacto_metal_02 | Stinger del capítulo 3 |
| 4:15 | drone_tenso_02 + impacto_distorsion_02 | Se dibuja el borde de placas |
| 4:30 | foley_reloj_02 | Línea del tiempo de −7.000 años |
| 4:44 | digital_bip_03 | Chincheta de 1761 |
| 4:54 | digital_escaneo_03 | RE-GANCHO: el mapa con las costas en «¿?» |
| 5:02 | whoosh_doppler_04 + impacto_seco_03 | Stinger del capítulo 4 |
| 5:07 | whoosh_grave_04 | La onda sale de Boumerdès |
| 5:20 | *ambiente_puerto_01* (nuevo) | El puerto con barcos (Pixabay 33014) |
| 5:30 | foley_papel_hoja_03 | La portada del BOE de 2021 |
| 5:34 | impacto_tambor_03 | «18 años» |
| 5:38 | foley_sello_04 | Chincheta de Almería 1522 |
| 5:47 | impacto_metal_03 | Málaga 1680: «barcos +5 m» |
| 5:57 | ambiente_viento_01 (cama de 12 s) | Menorca: el viento provoca la rissaga (motivado por el contenido) |
| 6:20 | whoosh_aire_05 + impacto_metal_04 | Stinger del capítulo 5 |
| 6:22 | digital_radio_01 | Llega la señal a la Red Sísmica Nacional |
| 6:28 | digital_teletipo_02 | La rejilla de «miles de escenarios» |
| 6:40 | digital_bip_04 | Verde |
| 6:43 | digital_bip_05 | Amarillo |
| 6:45 | digital_alarma_01 | Rojo |
| 6:51 | foley_papel_hoja_04 | La matriz «Golfo de Cádiz» |
| 7:01 | digital_radio_02 | Los mareógrafos de los puertos |
| 7:06 | digital_bip_06 | «CANCELACIÓN» |
| 7:11 | digital_alarma_02 | El aviso al móvil (RECREACIÓN) |
| 7:19 | whoosh_grave_05 | El MAPA-RELOJ se enciende en gris |
| 7:25 | whoosh_rapido_03 + impacto_tambor_04 | Stinger del capítulo 6 |
| 7:32 | impacto_distorsion_03 | Las fallas de Pombal y Horseshoe |
| 7:38 | foley_papel_hoja_05 | El BOE resaltado |
| 7:45 | foley_reloj_03 | «≈55 min» |
| 7:47 | *ambiente_mar_orilla_01* (2.º uso, +7 min) | El inserto real de Huelva |
| 8:03 | whoosh_aire_06 | Canarias |
| 8:09 | whoosh_aire_07 | Galicia |
| 8:20 | whoosh_doppler_05 + impacto_seco_04 | Stinger del capítulo 7 |
| 8:25 | drone_tenso_03 | Alborán Sur |
| 8:29 | foley_reloj_04 | «≈20 min» (reloj más rápido) |
| 8:36 | digital_bip_02 (2.º uso, +7 min) | Murcia |
| 8:43 | whoosh_aire_08 | Baleares |
| 8:54 | whoosh_grave_06 | El eco de la onda de 2003 |
| 9:03 → 9:17 | riser_tension_02 | Zoom a las fallas costeras |
| 9:17 | braam_cine_02 | «INSTANTÁNEO · >1 m» (clímax), seguido del **silencio de 1,2 s** |
| 9:35 | whoosh_aire_09 + impacto_metal_05 | Stinger del capítulo 8 |
| 9:43 | foley_papel_hoja_06 | BOE: «no da probabilidades» |
| 9:47 | foley_reloj_05 | Barras de RITMO (siglos y milenios) |
| 10:04 | impacto_tambor_05 | «BAJA PROBABILIDAD · ALTO IMPACTO» |
| 10:14 | whoosh_rapido_04 + impacto_seco_01 (2.º uso, +9 min) | Stinger del capítulo 9 |
| 10:18 | foley_maquina_escribir_01 | Se marca «averigua tu zona» |
| 10:27 | foley_maquina_escribir_02 | Se marca el equipo de emergencia |
| 10:37 | digital_alarma_03 | «Si llega una alerta» |
| 10:42 | whoosh_aire_10 | «Aléjate»: el icono se mueve tierra adentro |
| 10:52 | foley_reloj_01 (2.º uso, +8,5 min) | TREN DE OLAS: «no vuelvas tras la primera» |
| 10:59 | *ambiente_mar_abierto_01* (nuevo) | El barco en alta mar |
| 11:07 | whoosh_doppler_01 (2.º uso) + impacto_cine_03 | El guiño del bólido sobre el mar |
| 11:17 → 11:24 | riser_tonal_01 | El MAPA-RELOJ completo |
| 11:35 | whoosh_grave_01 (2.º uso) + impacto_cine_04 | Tarjeta final con el logo grande |

**Previsión para la auditoría** (`ESTUDIO/scripts/auditoria_sfx.py`):
- **103 eventos** y **97 archivos distintos** (mínimo 40), contados sobre esta tabla, alternativas incluidas;
- **7 familias** (whoosh, riser, impacto, braam_drone, foley, digital y ambiente; 8 si entra `ambiente_mar`; mínimo 6);
- ningún archivo a menos de 90 s de sí mismo ni más de 2 usos. Comprobado: la tabla exportada a `eventos_sfx_borrador.csv` no tiene ningún fallo;
- cortes en seco: unos 70 cortes de plano, unos 30 con SFX de corte, así que **≈57 % en seco** (mínimo 50 %).

Cumple sobre el papel. Con la voz real se vuelve a auditar, y se adjunta el resultado.

## 3. Comprobaciones de fase 4
- **Variedad:**
  - los 9 stingers de capítulo (más el logo y la tarjeta final) llevan siempre un par whoosh + golpe distinto;
  - los braams solo suenan 2 veces (gancho y clímax), reservados para los dos «instantáneo».
- **Foley motivado:** cada sonido corresponde a algo que se ve (el papel del BOE, el reloj de los minutos, las chinchetas, el viento de Menorca, el mar de La Caleta, Huelva y el barco). No hay ningún SFX «decorativo» sobre voz sin imagen que lo pida.
- **Ruido:** sin `ambiente_tormenta` ni `riser_ruido`. Al final se pasa `MARCA/auditoria/ruido_audio.py`.

## 4. Siguiente paso
1. Operaciones revisa la fase 4.
2. Decide si da el OK a añadir la familia `ambiente_mar` al banco compartido.
3. Con el OK de las 4 fases, el 03/01 (tras medir el piloto) se puede pedir a Christian la voz en este chat. El montaje viene después.
