# Haneda JAL 516 · Planos 3D calidad cine (D-ESTUDIO-087, 29/12/2026)
Canal: Jager Aviación | Proyecto: Haneda JAL 516 | Fase: 5 · lista de planos para el módulo Blender de Oficina 3D

## CIERRE de los planos 3D de Haneda (Operaciones, 29/12/2026)
| # | Estado | Archivo | Fila |
|---|---|---|---|
| 1 | **hecho**: ventanilla con fuego (y miniatura A) | `MONTAJE/3D/H3D_ventanilla_fuego.mp4` (4,2 s) · `ventanilla_fuego_v3.py` | 1 (`H3D_VENT`) |
| 2 | **hecho**: pasillo 3-3-3 con humo y cabezas en contraluz | `MONTAJE/3D/H3D_pasillo_humo.mp4` (2,8 s) · `pasillo_humo.py` | 2 (`H3D_PAS`) |
| 3 | **descartado**: se queda el corte a blanco (respeto) | — | — |
| 4 | **descartado**: en la prueba no parecía real (`prueba_avion_lejos_f60.jpg`); se queda el material actual | `avion_llamas_lejos.py` (solo prueba) | — |
| 6 | **hecho**: puerta desde dentro, fuego por el ojo de buey | `MONTAJE/3D/H3D_puerta_fuego.mp4` (3,3 s) · `puerta_fuego.py` | 81 (`H3D_PUE` 3,2 s → llamas de archivo) |
| 5, 7-21 | no se hacen en Haneda (Operaciones: cerrar aquí) | — | — |

Blender 5.3 como módulo de Python (`pip install bpy==5.3.1`; se reinstala en cada sesión nueva) + acabado `ESTUDIO/herramientas/cine3d`. Todos llevan «RECREACIÓN».

---

Sobre la v2.2 (11:28). Los minutos son de esa versión: si el montaje cambia, se mueven las filas, no los planos.

**Reglas para todos los planos:**
- Rótulo «RECREACIÓN» en pantalla.
- Sin libreas, logos ni matrículas legibles: el A350 va en blanco neutro y el Dash 8 en blanco/gris neutro.
- Sin caras: personas solo en silueta, de espaldas o lejos.
- De noche, con el etalonado del canal (teal-orange contenido).
- Cámara a altura de testigo, nunca órbitas, siguiendo la biblia.
- Datos solo de HECHOS_JTSB.md:
  - aterrizaje autorizado a las 17:44:56;
  - Dash 8 parado en el eje a unos 560 m del umbral;
  - choque a unos 220 km/h;
  - A350 parado a unos 1.740 m del punto de choque;
  - puertas usadas: L1, R1 y L4;
  - toboganes casi planos delante y muy empinados en L4.
- Duración: la de la fila más 0,5 s de margen.
- 1920x1080, 30 fps.

## Prioridad 1 · gancho y momentos clave (lo que más mueve el clic y la retención)
| # | Minuto (fila) | Dura | Plano 3D | Sustituye a |
|---|---|---|---|---|
| 1 | 0:00 (1) | 3,6 s | **Ventanilla desde dentro, de noche, con llamas reales fuera** y humo; cabina a oscuras, marco iluminado por el fuego. Plano fijo con respiración. Es también la **miniatura A** (texto en el tercio derecho) | composición archivo + fuego |
| 2 | 0:03 (2) | 2,6 s | **Pasillo de A350 de dos pasillos (3-3-3)** a oscuras, resplandor naranja que entra por las ventanillas de un lado, humo bajo en el suelo; pasajeros en silueta | pasillo de archivo de un solo pasillo |
| 3 | 5:08 (57) | ≤ 2 s (+ corte) | **El choque: muy lejano y breve** (Operaciones, 29/12; respeto, cinco muertos). Testigo a más de 2 km: solo luces en la pista y un resplandor contenido. **Sin bola de fuego espectacular y sin mostrar el Dash 8 destrozado.** Si no queda contenido de verdad, **corte a blanco** en lugar del plano | fuego de archivo (partículas) |
| 4 | 5:23 (59-61) | 12 s | **El A350 deslizándose envuelto en llamas por la pista hasta la hierba**: plano general nocturno lateral, rastro de fuego. Detenerse a unos 1.740 m | esquema MAPA3 (se mantiene el esquema detrás con su dato) |
| 5 | 5:54-6:02 (69-71) | 8,8 s | **Motor derecho de A350 aún en marcha, con chispas y fuego en el ala**, de noche; plano medio desde el suelo | fuego de archivo |
| 6 | 7:00 (81) | 6,3 s | **Puerta de A350 desde fuera: llamas justo debajo**; se entiende por qué no se puede soltar el tobogán | fuego de archivo |
| 7 | 7:29 (87) | 8,2 s (tras la cita de la JTSB de 2,8 s) | **Morro hundido y toboganes delanteros (L1 y R1) casi planos**; siluetas que bajan, sin caras; luz de bomberos al fondo | pasillo de archivo |
| 8 | 8:55-9:04 (102-103) | 9,3 s | **Tobogán trasero L4 muy empinado**, siluetas que caen al llegar abajo, de lejos y sin detalle de heridas | pasillo de archivo |
| 9 | 9:31 (109) | 4,3 s | **Cola del A350 rompiéndose entre las llamas**, plano general nocturno con bomberos a lo lejos | fuego de archivo |

## Prioridad 2 · contexto y tensión
| # | Minuto (fila) | Dura | Plano 3D | Sustituye a |
|---|---|---|---|---|
| 10 | 0:40 (10) | 6,5 s | Final de la 34R de noche desde la cabina del A350: luces de aproximación y de pista | aproximación de archivo al atardecer |
| 11 | 0:49-0:57 (13-14) | 13,6 s | Haneda de noche desde el aire: pistas iluminadas, la bahía | ciudad aérea de archivo (no es Haneda) |
| 12 | 1:03 (15) | 8,2 s (tras la cita) | Dash 8 de Guardacostas en la plataforma, de noche; 6 siluetas subiendo la carga | cabina de archivo |
| 13 | 1:17 (17) | 6,8 s | A350 en aproximación nocturna, luces de aterrizaje encendidas, sin librea | timelapse de aeropuerto |
| 14 | 3:01 (35) | 6,2 s (tras la cita) | **Dash 8 cruzando la barra del punto de espera de C5 sin detenerse**, a ras de suelo | esquema MAPA2 |
| 15 | 3:53 (43) | 7,8 s | Dash 8 parado en el eje de la 34R, alineado, luces débiles; la pista vacía delante | esquema MAPA5 (se mantiene su rótulo) |
| 16 | 4:01-4:13 (45-47) | 19 s | Vista de los pilotos del A350 en la final: fila de luces de eje, y la luz del Dash 8 que se pierde entre ellas | recreación 2D APROX + cabina de archivo |
| 17 | 4:52 (53) | 6,1 s | Torre de control de Haneda de noche, de fuera; siluetas en la sala, sin caras | Skytree (postal) |

## Prioridad 3 · cabina y pasaje (cambia archivo genérico de un solo pasillo por el A350)
| # | Minuto (fila) | Dura | Plano 3D |
|---|---|---|---|
| 18 | 0:06-0:14 (3) | 4,6 s | Cabina del A350 llena, de espaldas, de noche |
| 19 | 6:02-6:13 (72-73) | 10,6 s | Humo blanco que sube del suelo por delante de las puertas del medio |
| 20 | 6:45-6:51 (78-79) | 11,2 s | Puerta de cabina de pilotos arrancada, dos TCP en silueta pidiendo la orden; cabina a oscuras con linterna |
| 21 | 8:13 (94) | 7,0 s | Pasajeros agachados entre los asientos al fondo, humo bajo, de espaldas |

**Total:** 21 planos, unos 3 min de imagen 3D. La prioridad 1 (9 planos, unos 65 s) es lo que más cambia el vídeo. Propongo empezar por ahí y por la miniatura A (plano 1).

**Qué hace falta del módulo:**
- un A350 neutro con puertas animables y toboganes;
- un Dash 8 neutro;
- la pista 34R con luces y la calle C5;
- fuego y humo volumétricos;
- siluetas humanas genéricas;
- cabina de dos pasillos.

Cuando llegue el módulo, renderizo con estos parámetros y los meto como recursos `H3D_*` en `plan_haneda.py`, contando la regla de 2 usos cada 120 s.
