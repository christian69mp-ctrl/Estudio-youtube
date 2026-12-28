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
| 1 · Madrid-Tokio | 0:37 | Viaje: pulso regular que avanza con el punto; se aclara al cruzar el círculo polar | 96 · +2 |
| 2 · El truco del hilo | 2:20 | Curiosidad, ligero, de «experimento en casa» | 88 · 0 |
| 3 · Lo que el mapa esconde | 4:00 | Revelación: crece hacia «Groenlandia ocupa más que África» | 92 · −1 |
| 4 · En tu bolsillo | 4:55 | Moderno y limpio | 100 · 0 |
| 5 · Desde España | 5:30 | Ritmo de lista, con un golpe por ruta; acaba en el re-gancho de la mitad | 104 · +1 |
| 6 · Mercator 1569 (**explicación, después del 50 %**) | 6:52 | Histórico, sin percusión, como de taller de cartógrafo; gana fuerza en Tissot | 72 · −3 · suave |
| 7 · ¿Mapa perfecto? | 10:25 | Reflexivo, baja la tensión | 66 · −4 · suave |
| Cierre y pantalla final | 12:10 | El tema del gancho resuelto en mayor | 76 · 0 · suave |

**Silencios** (sin música ni SFX):

| t | Tras la frase | Pausa | Por qué |
|---|---|---|---|
| 0:13 | «El que se equivoca es tu mapa» | 0,5 s | Remate del gancho |
| ~2:00 | «Son 1.801 kilómetros de más» | 0,6 s | Dejar que pese la cifra |
| ~4:05 | «Groenlandia ocupa incluso más que toda África» | 0,8 s | El momento más sorprendente |
| ~10:30 | «Porque no existe» | 1,0 s | Giro del capítulo 7 |

**Mezcla** (la del piloto):
- voz normalizada a RMS 0,16;
- *ducking*: la música baja un 62 % y los SFX un 45 % mientras hay voz;
- master a −14 LUFS con pico ≤ −1 dBTP;
- ambientes como cama de 12 s como máximo, con fade de al menos 0,8 s y ganancia de 1,4 como mucho;
- nada de `ambiente_tormenta` ni de `riser_ruido`.

## 2. Eventos de SFX (motivados por la imagen; reordenados por D-ESTUDIO-073)

| t | Archivo | Motivo en la imagen |
|---|---|---|
| 0:00 | drone_tenso_01 | el mapa plano, inquietante |
| 0:00 | whoosh_doppler_01 | el punto empieza a recorrer la ruta |
| 0:06 | digital_bip_01 | «círculo polar» se ilumina |
| 0:11 | whoosh_succion_reverse_01 | el mapa se enrolla en globo |
| 0:14 | impacto_cine_01 | la curva se vuelve recta (revelación) |
| 0:19 | digital_teletipo_01 | el contador «+1.801 km» |
| 0:24 | whoosh_grave_01 | Groenlandia resaltada «¿?» |
| 0:33 | whoosh_aire_01 | logo: entra |
| 0:34 | impacto_seco_01 | logo: asiento |
| 0:36 | whoosh_doppler_02 | stinger cap. 2 |
| 0:37 | impacto_metal_02 | stinger cap. 2: asiento |
| 0:46 | foley_sello_01 | chincheta de París |
| 0:52 | foley_sello_02 | chincheta de Copenhague |
| 0:54 | foley_sello_03 | chincheta de Estocolmo «5 km» |
| 1:02 | ambiente_viento_01 | mar Blanco, círculo polar (cama de 8 s) |
| 1:07 | digital_bip_02 | «68,6° N» |
| 1:30 | digital_teletipo_02 | «10.794 km» |
| 1:34 | foley_papel_arrugar_02 | la regla sobre el mapa |
| 1:46 | digital_escaneo_01 | la loxodrómica recorre los países |
| 1:57 | impacto_distorsion_01 | «+1.801 km» (golpe) |
| 2:17 | whoosh_rapido_01 | stinger cap. 1 |
| 2:17 | impacto_metal_01 | stinger cap. 1: asiento |
| 2:21 | foley_papel_hoja_01 | la hoja de papel con la recta |
| 2:31 | whoosh_aire_02 | la recta se curva sobre la esfera |
| 2:44 | foley_cerrojo_01 | se coge el globo (clic de la base) |
| 2:54 | foley_papel_arrugar_01 | el hilo se tensa |
| 3:06 | impacto_tambor_01 | «la línea recta de verdad» |
| 3:28 | riser_tonal_01 | líneas desde la antípoda hacia Madrid |
| 3:41 | impacto_seco_02 | las 12 líneas llegan a Madrid |
| 3:46 | whoosh_grave_02 | RE-GANCHO: mapa curvo frente a hilo recto |
| 3:57 | whoosh_rapido_02 | stinger cap. 4 |
| 3:58 | impacto_metal_03 | stinger cap. 4: asiento |
| 4:02 | braam_cine_01 | «Groenlandia ocupa más que África» (golpe grande) |
| 4:09 | impacto_cine_02 | «14 veces más» |
| 4:13 | whoosh_aire_05 | EE. UU., China e India entran en África |
| 4:19 | digital_bip_03 | 15 Españas |
| 4:23 | whoosh_doppler_03 | Rusia se desliza |
| 4:34 | whoosh_succion_reverse_02 | Groenlandia encoge en el ecuador |
| 4:39 | whoosh_aire_06 | la península → «×1,72» |
| 4:51 | whoosh_rapido_03 | stinger cap. 5 |
| 4:52 | impacto_metal_04 | stinger cap. 5: asiento |
| 4:57 | digital_bip_04 | la cuadrícula EPSG:3857 |
| 5:08 | ambiente_ciudad_noche_01 | zoom a la calle (cama de 6 s) |
| 5:25 | whoosh_doppler_04 | stinger cap. 6 |
| 5:26 | impacto_tambor_03 | stinger cap. 6: asiento |
| 5:36 | digital_bip_05 | ruta a Nueva York |
| 5:42 | digital_bip_06 | ruta a Los Ángeles |
| 5:50 | digital_teletipo_03 | ruta a Sídney |
| 6:00 | impacto_seco_04 | Tokio en rojo |
| 6:04 | impacto_tambor_04 | la sorpresa: Buenos Aires |
| 6:11 | foley_papel_arrugar_04 | el hilo en tu ciudad |
| 6:29 | whoosh_grave_04 | RE-GANCHO: España iluminada |
| 6:35 | whoosh_aire_03 | stinger cap. 3 |
| 6:36 | impacto_tambor_02 | stinger cap. 3: asiento |
| 6:39 | foley_papel_hoja_02 | el mapa de 1569 |
| 6:49 | foley_sello_04 | línea del tiempo: «atlas» |
| 7:10 | foley_reloj_01 | la brújula (tictac de aguja) |
| 7:14 | whoosh_aire_04 | el punto-barco sigue su rumbo recto |
| 7:31 | foley_papel_hoja_03 | la página de Snyder |
| 7:44 | riser_tension_01 | los paralelos se separan |
| 7:53 | foley_maquina_escribir_01 | línea del tiempo: Etzlaub |
| 8:01 | foley_maquina_escribir_02 | línea del tiempo: Wright |
| 8:17 | foley_papel_arrugar_03 | el tubo de papel |
| 8:24 | whoosh_aspiracion_01 | el papel se desenrolla |
| 8:40 | whoosh_grave_03 | RE-GANCHO: Groenlandia se hincha |
| 9:01 | digital_escaneo_02 | los círculos de Tissot pasan al mapa |
| 9:11 | impacto_seco_03 | el círculo «casi seis» |
| 9:19 | riser_shepard_01 | el mapa se estira al infinito |
| 10:00 | whoosh_rapido_04 | stinger cap. 7 |
| 10:01 | impacto_metal_05 | stinger cap. 7: asiento |
| 10:06 | foley_papel_arrugar_05 | la piel de naranja se rompe |
| 10:17 | whoosh_aire_07 | tres mapas distintos |
| 10:28 | foley_sello_05 | «1967» |
| 10:48 | whoosh_grave_05 | la gnomónica: la ruta recta |
| 11:11 | drone_agudo_01 | el globo limpio (cama suave) |
| 11:20 | whoosh_aspiracion_02 | la Tierra se achata (exagerado) |
| 11:41 | whoosh_doppler_05 | la ruta a Tokio vuelve a ser recta |
| 11:49 | riser_tonal_02 | subida hacia el final |
| 12:07 | whoosh_grave_06 | tarjeta final: logo |
| 12:08 | impacto_cine_03 | tarjeta final: asiento del logo |

**Comprobación automática** (`python3 sonido_fase4.py`):
- **80 eventos y 80 archivos distintos** (mínimo 40);
- **7 familias** (ambiente, braam_drone, digital, foley, impacto, riser, whoosh; mínimo 6);
- **ningún fallo** de 90 s ni de 3 usos;
- ningún archivo que no esté en el banco;
- frases con SFX de corte: 62 de 137, así que **≈54 % de los cortes en seco** (mínimo 50 %).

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
