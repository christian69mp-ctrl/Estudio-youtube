# «Por qué los aviones no vuelan en línea recta» · FASE 4: guion sonoro plano a plano

> **Sin coste:**
> - música propia (el motor `musica()` del piloto);
> - SFX solo de `ESTUDIO/SFX_BANCO` (síntesis propia).
>
> Los tiempos salen de la fase 2 y se reajustan con la voz real.
> **Voz:** la del piloto (D-ESTUDIO-071), pendiente del OK de Christian en este chat.
> La tabla de eventos y `eventos_sfx_borrador.csv` los genera `sonido_fase4.py`, que además comprueba la regla de variedad.

## 1. Música: un tema propio por capítulo

| Bloque | t | Carácter | bpm · transp. · modo |
|---|---|---|---|
| Gancho | 0:00 | Misterio: drone grave y una nota que sube con el punto hacia el norte | 70 · −2 · suave |
| 1 · Recta en una bola | 0:36 | Curiosidad, ligero, de «experimento en casa» | 88 · 0 |
| 2 · Madrid-Tokio | 2:19 | Viaje: pulso regular que avanza con el punto; se aclara al cruzar el círculo polar | 96 · +2 |
| 3 · Mercator 1569 | 3:59 | Histórico, sin percusión, como de taller de cartógrafo | 72 · −3 · suave |
| 4 · Lo que el mapa esconde | 6:08 | Revelación: crece hacia «Groenlandia ocupa más que África» | 92 · −1 |
| 5 · En tu bolsillo | 7:48 | Moderno y limpio | 100 · 0 |
| 6 · Desde España | 8:27 | Ritmo de lista o ranking, con un golpe en cada ruta | 104 · +1 |
| 7 · ¿Mapa perfecto? | 9:49 | Reflexivo, baja la tensión | 66 · −4 · suave |
| Cierre y pantalla final | 11:29 | El tema del gancho resuelto en mayor | 76 · 0 · suave |

**Silencios** (sin música ni SFX):

| t | Tras la frase | Pausa | Por qué |
|---|---|---|---|
| 0:13 | «El que se equivoca es tu mapa» | 0,5 s | Remate del gancho |
| 3:43 | «Son 1.801 kilómetros de más» | 0,6 s | Dejar que pese la cifra |
| 6:14 | «Groenlandia ocupa incluso más que toda África» | 0,8 s | El momento más sorprendente |
| 9:53 | «Porque no existe» | 1,0 s | Giro del capítulo 7 |

**Mezcla** (la del piloto):
- voz normalizada a RMS 0,16;
- *ducking*: la música baja un 62 % y los SFX un 45 % mientras hay voz;
- master a −14 LUFS con pico ≤ −1 dBTP;
- ambientes como cama de 12 s como máximo, con fade de al menos 0,8 s y ganancia de 1,4 como mucho;
- nada de `ambiente_tormenta` ni de `riser_ruido`.

## 2. Eventos de SFX (motivados por la imagen)

| t | Archivo | Motivo en la imagen |
|---|---|---|
| 0:00 | drone_tenso_01 | el mapa plano, inquietante |
| 0:00 | whoosh_doppler_01 | el punto empieza a recorrer la ruta |
| 0:06 | digital_bip_01 | «círculo polar» se ilumina |
| 0:11 | whoosh_succion_reverse_01 | el mapa se enrolla en globo |
| 0:14 | impacto_cine_01 | la curva se vuelve recta (revelación) |
| 0:19 | digital_teletipo_01 | el contador «+1.801 km» |
| 0:25 | whoosh_grave_01 | Groenlandia resaltada «¿?» |
| 0:34 | whoosh_aire_01 | logo: entra |
| 0:34 | impacto_seco_01 | logo: asiento |
| 0:36 | whoosh_rapido_01 | stinger cap. 1 |
| 0:37 | impacto_metal_01 | stinger cap. 1: asiento |
| 0:41 | foley_papel_hoja_01 | la hoja de papel con la recta |
| 0:50 | whoosh_aire_02 | la recta se curva sobre la esfera |
| 1:04 | foley_cerrojo_01 | se coge el globo (clic de la base) |
| 1:14 | foley_papel_arrugar_01 | el hilo se tensa |
| 1:26 | impacto_tambor_01 | «la línea recta de verdad» |
| 1:48 | riser_tonal_01 | líneas desde la antípoda hacia Madrid |
| 2:02 | impacto_seco_02 | las 12 líneas llegan a Madrid |
| 2:07 | whoosh_grave_02 | RE-GANCHO: mapa curvo frente a hilo recto |
| 2:19 | whoosh_doppler_02 | stinger cap. 2 |
| 2:19 | impacto_metal_02 | stinger cap. 2: asiento |
| 2:28 | foley_sello_01 | chincheta de París |
| 2:34 | foley_sello_02 | chincheta de Copenhague |
| 2:37 | foley_sello_03 | chincheta de Estocolmo «5 km» |
| 2:44 | ambiente_viento_01 | mar Blanco, círculo polar (cama de 8 s) |
| 2:49 | digital_bip_02 | «68,6° N» |
| 3:12 | digital_teletipo_02 | «10.794 km» |
| 3:16 | foley_papel_arrugar_02 | la regla sobre el mapa |
| 3:29 | digital_escaneo_01 | la loxodrómica recorre los países |
| 3:40 | impacto_distorsion_01 | «+1.801 km» (golpe) |
| 3:59 | whoosh_aire_03 | stinger cap. 3 |
| 3:59 | impacto_tambor_02 | stinger cap. 3: asiento |
| 4:03 | foley_papel_hoja_02 | el mapa de 1569 |
| 4:12 | foley_sello_04 | línea del tiempo: «atlas» |
| 4:33 | foley_reloj_01 | la brújula (tictac de aguja) |
| 4:37 | whoosh_aire_04 | el punto-barco sigue su rumbo recto |
| 4:54 | foley_papel_hoja_03 | la página de Snyder |
| 5:07 | riser_tension_01 | los paralelos se separan |
| 5:17 | foley_maquina_escribir_01 | línea del tiempo: Etzlaub |
| 5:24 | foley_maquina_escribir_02 | línea del tiempo: Wright |
| 5:41 | foley_papel_arrugar_03 | el tubo de papel |
| 5:47 | whoosh_aspiracion_01 | el papel se desenrolla |
| 6:04 | whoosh_grave_03 | RE-GANCHO: Groenlandia se hincha |
| 6:08 | whoosh_rapido_02 | stinger cap. 4 |
| 6:08 | impacto_metal_03 | stinger cap. 4: asiento |
| 6:12 | braam_cine_01 | «Groenlandia ocupa más que África» (golpe grande) |
| 6:20 | impacto_cine_02 | «14 veces más» |
| 6:24 | whoosh_aire_05 | EE. UU., China e India entran en África |
| 6:30 | digital_bip_03 | 15 Españas |
| 6:34 | whoosh_doppler_03 | Rusia se desliza |
| 6:44 | whoosh_succion_reverse_02 | Groenlandia encoge en el ecuador |
| 7:08 | digital_escaneo_02 | los círculos de Tissot pasan al mapa |
| 7:19 | impacto_seco_03 | el círculo «casi seis» |
| 7:27 | riser_shepard_01 | el mapa se estira al infinito |
| 7:31 | whoosh_aire_06 | la península → «×1,72» |
| 7:48 | whoosh_rapido_03 | stinger cap. 5 |
| 7:48 | impacto_metal_04 | stinger cap. 5: asiento |
| 7:53 | digital_bip_04 | la cuadrícula EPSG:3857 |
| 8:04 | ambiente_ciudad_noche_01 | zoom a la calle (cama de 6 s) |
| 8:21 | whoosh_grave_04 | RE-GANCHO: España iluminada |
| 8:27 | whoosh_doppler_04 | stinger cap. 6 |
| 8:28 | impacto_tambor_03 | stinger cap. 6: asiento |
| 8:39 | digital_bip_05 | ruta a Nueva York |
| 8:44 | digital_bip_06 | ruta a Los Ángeles |
| 8:52 | digital_teletipo_03 | ruta a Sídney |
| 9:02 | impacto_seco_04 | Tokio en rojo |
| 9:06 | impacto_tambor_04 | la sorpresa: Buenos Aires |
| 9:31 | foley_papel_arrugar_04 | el hilo en tu ciudad |
| 9:49 | whoosh_rapido_04 | stinger cap. 7 |
| 9:49 | impacto_metal_05 | stinger cap. 7: asiento |
| 9:55 | foley_papel_arrugar_05 | la piel de naranja se rompe |
| 10:05 | whoosh_aire_07 | tres mapas distintos |
| 10:17 | foley_sello_05 | «1967» |
| 10:36 | whoosh_grave_05 | la gnomónica: la ruta recta |
| 10:59 | drone_agudo_01 | el globo limpio (cama suave) |
| 11:09 | whoosh_aspiracion_02 | la Tierra se achata (exagerado) |
| 11:29 | whoosh_doppler_05 | la ruta a Tokio vuelve a ser recta |
| 11:37 | riser_tonal_02 | subida hacia el final |
| 11:55 | whoosh_grave_06 | tarjeta final: logo |
| 11:56 | impacto_cine_03 | tarjeta final: asiento del logo |

**Comprobación automática** (`python3 sonido_fase4.py`):
- **80 eventos y 80 archivos distintos** (mínimo 40);
- **7 familias** (ambiente, braam_drone, digital, foley, impacto, riser, whoosh; mínimo 6);
- **ningún fallo** de 90 s ni de 3 usos;
- ningún archivo que no esté en el banco;
- frases con SFX de corte: 62 de 135, así que **≈54 % de los cortes en seco** (mínimo 50 %).

La auditoría oficial (`ESTUDIO/scripts/auditoria_sfx.py`) se pasa sobre el montaje real.

## 3. Criterios
- **Un solo braam** (`braam_cine_01`), en el momento más fuerte del vídeo: «Groenlandia ocupa más que África». Los impactos `cine` van en la revelación del gancho, en «14 veces más» y en la tarjeta final.
- **Foley motivado:**
  - papel para el mapa de 1569, la página de Snyder y la hoja con la recta;
  - el hilo que se tensa;
  - sellos para las chinchetas;
  - máquina de escribir para la línea del tiempo;
  - el tictac de la brújula;
  - viento sobre el mar Blanco;
  - ciudad en el zoom a la calle.
- **Separación de canales:** ningún sonido de avión, cabina ni aeropuerto. El punto que recorre la ruta usa whooshes genéricos, sin motor.
- **Stingers:** los 7 de capítulo, más el logo y la tarjeta final, llevan siempre un par whoosh + golpe distinto.
