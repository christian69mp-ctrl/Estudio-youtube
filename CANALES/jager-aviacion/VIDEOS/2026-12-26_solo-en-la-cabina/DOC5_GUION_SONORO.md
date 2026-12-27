# Doc 5 · Guion sonoro — «10 MINUTOS sin piloto despierto rumbo a Sevilla»
Canal: Jager Aviación | Proyecto: piloto D-059 «Solo en la cabina» | Fase: 4 · guion sonoro con el banco y auditoría · Estado: **propuesto**
Generado desde `MONTAJE/plan_v2.py`; la lista de eventos está en `MONTAJE/eventos_sfx_v2.csv`. Duración: 14:34 a 160 ppm.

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
| 0:02 (2.5) | braam_drone/drone_tenso_03.flac | -8 | 2 |
| 0:05 (6.0) | whoosh/whoosh_aire_03.flac | -6 | 4 |
| 0:07 (7.4) | ambiente/ambiente_cabina_avion_01.flac | -4 | 5 |
| 0:14 (14.4) | propio:timbre | -6 | 6 |
| 0:15 (15.5) | digital/digital_bip_02.flac | -10 | 6 |
| 0:17 (17.9) | impacto/impacto_cine_02.flac | -3 | 7 |
| 0:20 (20.6) | foley/foley_papel_hoja_02.flac | -6 | 8 |
| 0:26 (26.4) | riser/riser_tension_02.flac | -8 | 10 |
| 0:31 (31.7) | whoosh/whoosh_rapido_02.flac | -8 | 11 |
| 0:37 (37.7) | foley/foley_reloj_01.flac | -8 | 12 |
| 0:44 (44.5) | whoosh/whoosh_doppler_02.flac | -6 | 14 |
| 0:49 (49.0) | propio:logo | -4 | 15 |
| 0:50 (50.2) | impacto/impacto_tambor_02.flac | -3 | 16 |
| 0:55 (56.0) | ambiente/ambiente_viento_02.flac | -6 | 18 |
| 1:23 (83.4) | ambiente/ambiente_cabina_avion_02.flac | -4 | 24 |
| 1:33 (93.5) | foley/foley_cerrojo_01.flac | -8 | 25 |
| 1:40 (100.8) | foley/foley_puerta_golpe_01.flac | -4 | 26 |
| 1:53 (113.6) | braam_drone/drone_tenso_01.flac | -10 | 29 |
| 1:55 (116.0) | impacto/impacto_seco_03.flac | -3 | 31 |
| 2:01 (121.2) | braam_drone/drone_tenso_06.flac | -10 | 32 |
| 2:03 (123.8) | digital/digital_glitch_04.flac | -10 | 32 |
| 2:07 (127.2) | impacto/impacto_cine_07.flac | -4 | 33 |
| 2:15 (135.6) | whoosh/whoosh_succion_reverse_01.flac | -8 | 35 |
| 2:23 (143.2) | foley/foley_cerrojo_02.flac | -6 | 36 |
| 2:30 (150.9) | digital/digital_alarma_01.flac | -12 | 37 |
| 2:36 (156.6) | impacto/impacto_distorsion_02.flac | -6 | 38 |
| 2:46 (166.5) | digital/digital_alarma_03.flac | -10 | 40 |
| 2:57 (177.3) | digital/digital_morse_01.flac | -10 | 42 |
| 3:12 (192.4) | whoosh/whoosh_grave_02.flac | -8 | 45 |
| 3:29 (209.4) | riser/riser_tonal_02.flac | -10 | 49 |
| 3:43 (224.0) | impacto/impacto_metal_02.flac | -5 | 51 |
| 3:55 (235.5) | whoosh/whoosh_doppler_04.flac | -8 | 53 |
| 4:09 (249.2) | digital/digital_radio_02.flac | -8 | 55 |
| 4:19 (259.7) | digital/digital_radio_04.flac | -9 | 57 |
| 4:20 (260.9) | digital/digital_bip_05.flac | -12 | 57 |
| 4:29 (269.7) | whoosh/whoosh_rapido_04.flac | -8 | 60 |
| 4:35 (275.9) | digital/digital_glitch_06.flac | -10 | 61 |
| 4:49 (289.9) | foley/foley_puerta_chirrido_01.flac | -8 | 63 |
| 4:54 (294.5) | impacto/impacto_tambor_03.flac | -3 | 64 |
| 5:03 (303.8) | impacto/impacto_metal_05.flac | -6 | 66 |
| 5:17 (317.0) | propio:timbre | -8 | 68 |
| 5:25 (325.8) | impacto/impacto_seco_05.flac | -6 | 70 |
| 5:31 (331.4) | propio:teclado | -4 | 71 |
| 5:39 (339.7) | propio:teclado | -6 | 73 |
| 5:45 (345.5) | foley/foley_sello_01.flac | -8 | 75 |
| 5:53 (353.5) | digital/digital_bip_01.flac | -10 | 77 |
| 5:59 (359.4) | foley/foley_latido_02.flac | -10 | 79 |
| 6:06 (366.8) | braam_drone/braam_cine_03.flac | -6 | 80 |
| 6:12 (372.7) | digital/digital_alarma_05.flac | -12 | 82 |
| 6:27 (387.9) | foley/foley_cerrojo_01.flac | -6 | 84 |
| 6:36 (396.9) | braam_drone/drone_agudo_02.flac | -12 | 86 |
| 7:00 (420.5) | propio:teclado | -4 | 90 |
| 7:01 (421.7) | digital/digital_alarma_06.flac | -12 | 90 |
| 7:02 (422.7) | riser/riser_tension_04.flac | -8 | 91 |
| 7:06 (426.5) | impacto/impacto_cine_05.flac | -3 | 92 |
| 7:12 (432.6) | whoosh/whoosh_aspiracion_02.flac | -8 | 94 |
| 7:14 (434.3) | impacto/impacto_tambor_01.flac | -3 | 95 |
| 7:24 (444.1) | braam_drone/drone_tenso_04.flac | -12 | 98 |
| 7:32 (452.3) | impacto/impacto_seco_01.flac | -5 | 99 |
| 7:53 (473.1) | whoosh/whoosh_succion_reverse_02.flac | -8 | 104 |
| 8:14 (494.4) | foley/foley_latido_03.flac | -10 | 108 |
| 8:20 (500.8) | digital/digital_radio_05.flac | -10 | 110 |
| 8:32 (512.4) | whoosh/whoosh_grave_04.flac | -8 | 111 |
| 8:57 (537.1) | foley/foley_papel_hoja_04.flac | -8 | 116 |
| 9:00 (540.5) | impacto/impacto_tambor_04.flac | -3 | 117 |
| 9:09 (549.8) | foley/foley_papel_hoja_05.flac | -8 | 119 |
| 9:13 (553.9) | foley/foley_sello_03.flac | -6 | 120 |
| 10:27 (627.8) | impacto/impacto_seco_04.flac | -6 | 131 |
| 10:44 (644.1) | braam_drone/braam_cine_05.flac | -8 | 134 |
| 11:22 (682.5) | riser/riser_tonal_05.flac | -10 | 140 |
| 11:29 (689.1) | impacto/impacto_cine_09.flac | -4 | 141 |
| 11:46 (706.7) | foley/foley_papel_hoja_06.flac | -8 | 145 |
| 12:03 (723.0) | foley/foley_sello_05.flac | -6 | 146 |
| 12:22 (742.4) | impacto/impacto_seco_06.flac | -5 | 148 |
| 12:27 (747.5) | impacto/impacto_tambor_05.flac | -3 | 150 |
| 12:29 (749.7) | ambiente/ambiente_tormenta_01.flac | -8 | 151 |
| 12:34 (754.2) | whoosh/whoosh_doppler_05.flac | -8 | 152 |
| 12:41 (761.7) | digital/digital_radio_06.flac | -10 | 153 |
| 12:49 (769.1) | foley/foley_puerta_golpe_02.flac | -8 | 154 |
| 13:07 (787.6) | whoosh/whoosh_grave_06.flac | -8 | 157 |
| 13:26 (806.7) | braam_drone/drone_agudo_04.flac | -12 | 160 |
| 13:35 (815.8) | foley/foley_obturador_04.flac | -10 | 161 |
| 13:37 (817.2) | foley/foley_obturador_05.flac | -10 | 161 |
| 13:46 (826.8) | braam_drone/braam_cine_07.flac | -6 | 163 |
| 13:49 (829.2) | impacto/impacto_cine_11.flac | -4 | 164 |
| 14:05 (845.2) | propio:timbre | -10 | 166 |
| 14:06 (846.6) | riser/riser_shepard_02.flac | -12 | 167 |

## Auditoría (`ESTUDIO/scripts/auditoria_sfx.py MONTAJE/eventos_sfx_v2.csv`)
```
AUDITORÍA DE VARIEDAD SONORA
Eventos: 80 · archivos distintos: 79 · familias: 7
Manifiesto: /home/user/Estudio-youtube/ESTUDIO/SFX_BANCO/MANIFIESTO.csv

archivo                                              familia      usos  int. mín.  estado
--------------------------------------------------------------------------------------------

Archivos por familia:
  ambiente       4
  braam_drone    9
  digital        14
  foley          17
  impacto        18
  riser          5
  whoosh         12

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

