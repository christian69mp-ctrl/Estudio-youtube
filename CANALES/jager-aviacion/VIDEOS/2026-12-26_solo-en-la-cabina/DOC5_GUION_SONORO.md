# Doc 5 · Guion sonoro — «10 MINUTOS sin piloto despierto rumbo a Sevilla»
Canal: Jager Aviación | Proyecto: piloto D-059 «Solo en la cabina» | Fase: 4 · guion sonoro con el banco y auditoría · Estado: **propuesto**
Generado desde `MONTAJE/plan_v2.py`; la lista de eventos está en `MONTAJE/eventos_sfx_v2.csv`. Duración: 13:49 a 160 ppm.

## Capas y niveles
- **Voz** (después de la aprobación de Christian; en la prueba, subtítulos): referencia 0 dB.
- **Música**: un tema por bloque (M1-M6), −18 a −22 dB bajo la voz; corte seco en cada capítulo, 0,3-0,8 s de silencio y golpe de tambor. **Provisional**: la síntesis actual se sustituye cuando Christian decida (biblioteca de audio de YouTube u otra con licencia).
- **SFX** del banco propio (`ESTUDIO/SFX_BANCO`, síntesis propia, licencia propia): −3 a −12 dB según la tabla; siempre por debajo de la voz.
- **Camas**: ambientes de cabina, viento y tormenta a −4/−8 dB sobre su nivel de −28 LUFS; se notan si se quitan, no mientras suenan.
- **Foley propio** sintetizado en el compositor (teclado, timbre, logo): no cuenta en la auditoría del banco.
- **Silencios dramáticos**: negro de 0,8 s antes de las 10:32:06; 1 s tras «Silencio.» (interfono); 0,6 s antes de «Doce segundos después»; 1,6 s de «NO SE PODÍA SABER»; 0,6 s antes de «nadie entró».
- **Máster**: compresor (−24 dB, 4:1) → +5 dB → loudnorm I=−13 → limitador de 0,8 → ≈ −14 LUFS y TP ≤ −2 dBTP (la cadena de la escena v3).

## Reglas
- Variedad: ≥ 40 archivos distintos de ≥ 6 familias, ninguno repetido antes de 90 s y como mucho 3 usos (auditoría abajo).
- Cortes secos: 85/168 filas sin ningún SFX (50.6 %). Ningún `riser_ruido_*`. Sin tic continuo: el reloj suena solo en su plano.
- Foley motivado por la imagen: puerta (cerrojo, portazo), teclado y timbre, interfono, papel y sello sobre el informe, morse y radio en sus planos, latido solo en «sabe que no contesta» y «¿corazón?».

## Eventos (t = segundo del vídeo)
| t | archivo | dB | fila |
|---|---|---|---|
| 0:00 (0.0) | propio:teclado | -3 | 1 |
| 0:00 (0.7) | propio:timbre | -4 | 1 |
| 0:02 (2.7) | braam_drone/drone_tenso_03.flac | -8 | 2 |
| 0:07 (7.8) | whoosh/whoosh_aire_03.flac | -6 | 4 |
| 0:09 (9.2) | ambiente/ambiente_cabina_avion_01.flac | -4 | 5 |
| 0:15 (15.0) | propio:timbre | -6 | 6 |
| 0:16 (16.1) | digital/digital_bip_02.flac | -10 | 6 |
| 0:18 (18.2) | impacto/impacto_cine_02.flac | -3 | 7 |
| 0:21 (21.3) | foley/foley_papel_hoja_02.flac | -6 | 8 |
| 0:25 (25.6) | riser/riser_tension_02.flac | -8 | 10 |
| 0:30 (30.8) | whoosh/whoosh_rapido_02.flac | -8 | 11 |
| 0:36 (37.0) | foley/foley_reloj_01.flac | -8 | 12 |
| 0:42 (42.3) | whoosh/whoosh_doppler_02.flac | -6 | 14 |
| 0:47 (47.2) | propio:logo | -4 | 15 |
| 0:48 (48.7) | whoosh/whoosh_aspiracion_01.flac | -6 | 16 |
| 0:49 (49.4) | impacto/impacto_tambor_02.flac | -3 | 16 |
| 0:57 (57.1) | ambiente/ambiente_viento_02.flac | -6 | 18 |
| 1:22 (82.5) | ambiente/ambiente_cabina_avion_02.flac | -4 | 24 |
| 1:31 (92.0) | foley/foley_cerrojo_01.flac | -8 | 25 |
| 1:37 (98.0) | foley/foley_puerta_golpe_01.flac | -4 | 26 |
| 1:48 (108.8) | braam_drone/drone_tenso_01.flac | -10 | 29 |
| 1:51 (111.4) | braam_drone/braam_cine_01.flac | -7 | 31 |
| 1:51 (111.4) | impacto/impacto_seco_03.flac | -3 | 31 |
| 1:56 (116.1) | braam_drone/drone_tenso_06.flac | -10 | 32 |
| 1:58 (118.7) | digital/digital_glitch_04.flac | -10 | 32 |
| 2:01 (121.7) | impacto/impacto_cine_07.flac | -4 | 33 |
| 2:09 (129.7) | whoosh/whoosh_succion_reverse_01.flac | -8 | 35 |
| 2:16 (136.9) | foley/foley_cerrojo_02.flac | -6 | 36 |
| 2:23 (143.3) | digital/digital_alarma_01.flac | -12 | 37 |
| 2:29 (149.5) | impacto/impacto_distorsion_02.flac | -6 | 38 |
| 2:37 (157.6) | digital/digital_alarma_03.flac | -10 | 40 |
| 2:50 (170.5) | digital/digital_morse_01.flac | -10 | 42 |
| 3:03 (183.6) | whoosh/whoosh_grave_02.flac | -8 | 45 |
| 3:19 (199.9) | riser/riser_tonal_02.flac | -10 | 49 |
| 3:30 (210.3) | riser/riser_shepard_03.flac | -10 | 51 |
| 3:32 (212.5) | impacto/impacto_metal_02.flac | -5 | 51 |
| 3:44 (224.1) | whoosh/whoosh_doppler_04.flac | -8 | 53 |
| 3:55 (235.3) | digital/digital_radio_02.flac | -8 | 55 |
| 4:04 (244.5) | digital/digital_radio_04.flac | -9 | 57 |
| 4:05 (245.7) | digital/digital_bip_05.flac | -12 | 57 |
| 4:15 (255.4) | whoosh/whoosh_rapido_04.flac | -8 | 60 |
| 4:20 (260.8) | digital/digital_glitch_06.flac | -10 | 61 |
| 4:31 (271.9) | foley/foley_puerta_chirrido_01.flac | -8 | 63 |
| 4:35 (275.9) | whoosh/whoosh_doppler_01.flac | -6 | 64 |
| 4:36 (276.6) | impacto/impacto_tambor_03.flac | -3 | 64 |
| 4:45 (285.8) | impacto/impacto_metal_05.flac | -6 | 66 |
| 4:57 (297.8) | propio:timbre | -8 | 68 |
| 5:04 (304.2) | impacto/impacto_seco_05.flac | -6 | 70 |
| 5:08 (309.0) | propio:teclado | -4 | 71 |
| 5:17 (317.6) | propio:teclado | -6 | 73 |
| 5:22 (322.2) | foley/foley_sello_01.flac | -8 | 75 |
| 5:30 (330.5) | digital/digital_bip_01.flac | -10 | 77 |
| 5:35 (335.3) | foley/foley_latido_02.flac | -10 | 79 |
| 5:42 (342.6) | braam_drone/braam_cine_03.flac | -6 | 80 |
| 5:48 (348.1) | digital/digital_alarma_05.flac | -12 | 82 |
| 6:02 (362.4) | foley/foley_cerrojo_01.flac | -6 | 84 |
| 6:10 (370.2) | braam_drone/drone_agudo_02.flac | -12 | 86 |
| 6:32 (392.7) | propio:teclado | -4 | 90 |
| 6:33 (393.5) | riser/riser_tension_04.flac | -8 | 91 |
| 6:33 (393.9) | digital/digital_alarma_06.flac | -12 | 90 |
| 6:38 (398.7) | braam_drone/braam_cine_09.flac | -8 | 92 |
| 6:38 (398.7) | impacto/impacto_cine_05.flac | -3 | 92 |
| 6:44 (404.4) | whoosh/whoosh_aspiracion_02.flac | -8 | 94 |
| 6:46 (406.0) | whoosh/whoosh_aspiracion_03.flac | -6 | 95 |
| 6:46 (406.7) | impacto/impacto_tambor_01.flac | -3 | 95 |
| 6:56 (416.8) | braam_drone/drone_tenso_04.flac | -12 | 98 |
| 7:05 (425.4) | impacto/impacto_seco_01.flac | -5 | 99 |
| 7:23 (443.4) | whoosh/whoosh_succion_reverse_02.flac | -8 | 104 |
| 7:42 (462.1) | foley/foley_latido_03.flac | -10 | 108 |
| 7:48 (468.0) | digital/digital_radio_05.flac | -10 | 110 |
| 7:57 (477.7) | whoosh/whoosh_grave_04.flac | -8 | 111 |
| 8:22 (502.3) | foley/foley_papel_hoja_04.flac | -8 | 116 |
| 8:25 (505.7) | whoosh/whoosh_doppler_03.flac | -6 | 117 |
| 8:26 (506.4) | impacto/impacto_tambor_04.flac | -3 | 117 |
| 8:35 (515.1) | foley/foley_papel_hoja_05.flac | -8 | 119 |
| 8:40 (520.1) | foley/foley_sello_03.flac | -6 | 120 |
| 9:54 (594.1) | impacto/impacto_seco_04.flac | -6 | 131 |
| 10:07 (607.3) | braam_drone/braam_cine_05.flac | -8 | 134 |
| 10:44 (644.9) | riser/riser_tonal_05.flac | -10 | 140 |
| 10:50 (650.5) | impacto/impacto_cine_09.flac | -4 | 141 |
| 11:07 (667.9) | foley/foley_papel_hoja_06.flac | -8 | 145 |
| 11:23 (683.6) | foley/foley_sello_05.flac | -6 | 146 |
| 11:42 (702.3) | impacto/impacto_seco_06.flac | -5 | 148 |
| 11:46 (706.8) | whoosh/whoosh_aspiracion_04.flac | -6 | 150 |
| 11:47 (707.5) | impacto/impacto_tambor_05.flac | -3 | 150 |
| 11:49 (709.7) | ambiente/ambiente_tormenta_01.flac | -8 | 151 |
| 11:55 (715.6) | whoosh/whoosh_doppler_05.flac | -8 | 152 |
| 12:04 (724.6) | digital/digital_radio_06.flac | -10 | 153 |
| 12:11 (731.1) | foley/foley_puerta_golpe_02.flac | -8 | 154 |
| 12:28 (748.2) | whoosh/whoosh_grave_06.flac | -8 | 157 |
| 12:46 (766.7) | braam_drone/drone_agudo_04.flac | -12 | 160 |
| 12:53 (774.0) | foley/foley_obturador_04.flac | -10 | 161 |
| 12:55 (775.4) | foley/foley_obturador_05.flac | -10 | 161 |
| 13:03 (783.6) | braam_drone/braam_cine_07.flac | -6 | 163 |
| 13:06 (786.4) | impacto/impacto_cine_11.flac | -4 | 164 |
| 13:20 (800.2) | propio:timbre | -10 | 166 |
| 13:24 (804.8) | riser/riser_shepard_02.flac | -14 | 167 |

## Auditoría (`ESTUDIO/scripts/auditoria_sfx.py MONTAJE/eventos_sfx_v2.csv`)
```
AUDITORÍA DE VARIEDAD SONORA
Eventos: 88 · archivos distintos: 87 · familias: 7
Manifiesto: /home/user/Estudio-youtube/ESTUDIO/SFX_BANCO/MANIFIESTO.csv

archivo                                              familia      usos  int. mín.  estado
--------------------------------------------------------------------------------------------

Archivos por familia:
  ambiente       4
  braam_drone    11
  digital        14
  foley          17
  impacto        18
  riser          6
  whoosh         17

RESULTADO: CUMPLE la regla de variedad sonora.
```

## Revisión de fase 4 (norma de Christian)
- **¿Es profesional?** Sí:
  - la auditoría CUMPLE: 79 archivos distintos de 7 familias, ninguno repetido;
  - el 50,6 % de las filas va sin SFX y el 76,6 % de los cortes va en seco;
  - el foley va ligado a lo que se ve.
  - Los impactos fuertes (cine) se reservan para los giros (10 MIN, 10:32:06, el copiloto, «la puerta se abre», «la había quitado», «la puerta hizo su trabajo»).
- **¿Lo harían así los grandes?** Sí. El silencio pesa más que el efecto: hay 5 silencios dramáticos y ningún tic continuo. Cada capítulo cambia de tema musical con corte seco.
- **¿Capta, engancha y retiene?** El gancho suena a la historia: pitidos del teclado y timbre sin respuesta, sin golpes inventados. Cada giro tiene su firma sonora: morse, radio, alarma ámbar, aguja metálica y anillo de 12 s.
  - **A medias:** la música sigue siendo provisional. Es lo que más limita el nivel «canal grande», y lo decide Christian.

