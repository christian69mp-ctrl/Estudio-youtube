---
name: control-calidad-video
description: Puerta de calidad obligatoria antes de producir o entregar CUALQUIER vídeo o Short a Christian. Comprueba si puede retener, entretener y expandirse; si no la pasa, no se entrega. Úsala siempre antes de enviar un vídeo y antes de aprobar un guion (D-ESTUDIO-055).
---

# Control de calidad (D-ESTUDIO-055)

Nada se entrega a Christian sin pasar esta puerta. Si falla un solo punto ELIMINATORIO, no se entrega: se devuelve al chat con el motivo y el arreglo concreto.

## A. Antes de producir (guion y plan visual)
ELIMINATORIOS:
1. **¿Lo vería yo hasta el final? ¿Me iría antes del 1:30?** Si la respuesta honesta es «no lo vería» o «me iría», no se produce.
0. **Documentos 1-4 de la skill guion-visual aprobados por Operaciones** (investigación, ficha, guion, guion visual plano a plano). Largo de 12-15 min; vertical de menos de 60 s.
2. **Atractivo masivo:** lo querría ver alguien que no conoce el tema (emoción universal y una idea que se entiende en una frase).
2c. **No quemado y, si puede ser, reciente:** menos de 4 documentales largos parecidos con más de 200 K; preferencia por noticias de los últimos 30 días.
2b. **Tema con demanda demostrada:** hay al menos 2 vídeos del mismo tema o formato con más de 10 veces las visualizaciones medias de su canal (vidIQ `vidiq_outliers` o búsqueda en YouTube). Sin demanda, no se produce.
3. **Gancho de 0 a 5 s:** imagen impactante + frase que abre una pregunta concreta. Nada de «hoy vamos a ver».
4. **Promesa cumplida antes del 0:30** y una razón para seguir cada 45-60 s (giro, dato nuevo, pregunta).
5. **Plan visual con sentido:** cada frase tiene una imagen que la enseña, y como mínimo un 40 % es material REAL con licencia (ver documental-viral §3) o recreación de calidad cinematográfica. Formas primitivas (cubos, bolas o tubos que representan objetos reales) = NO.
6. **Veracidad:** datos con fuente; recreaciones rotuladas.

## B. Antes de entregar (el vídeo terminado)
Haz la hoja de contactos (un fotograma cada 3 s: `ffmpeg -vf "fps=1/3,scale=320:-1,tile=5x5"`) y míralo:
ELIMINATORIOS:
1. **Calidad visual:** ¿parece un documental profesional o una maqueta? Animales, personas y objetos tienen que parecer lo que son. Si hay figuras de bloques, objetos genéricos o fondos vacíos → NO.
2. **Primer fotograma:** sirve de miniatura en el móvil.
3. **Ritmo:** ningún plano quieto de más de 4 s; un cambio visual cada 2-5 s; transiciones, textos y sonidos variados (nada repetido más de 2-3 veces seguidas). Duración: largo de 12-15 min, vertical de menos de 60 s.
4. **Audio:** voz clara y con intención, −14 LUFS, música que no tapa.
5. **Título + miniatura:** pasan la skill titulos-miniaturas (6 criterios, ≥9/12).
NO ELIMINATORIOS (se anotan): subtítulos, pantalla final, comentario fijado.

## B+. Nivel de canal grande (D-ESTUDIO-058, ELIMINATORIO)
- Elige un vídeo de referencia del mismo nicho con más de 1 M de visualizaciones (Aviación: Mentour Pilot o Green Dot; crimen: LEMMiNO o similares en español; mafias: MagnatesMedia o Johnny Harris; explicación: Kurzgesagt o Memorias de Pez).
- Compara nuestra hoja de contactos con la suya en 5 puntos: calidad de la imagen, % de material real, ritmo visual, gancho de 0-10 s y claridad de la historia.
- Solo pasa si SUPERAMOS a la competencia en al menos 2 de los 5 puntos y no estamos por debajo en ninguno (Christian, 26/12: «si no tienes opción de montarlo mejor que la competencia, no se monta»). «Está bien para ser hecho con código» NO vale.
- Esta comparación se hace también ANTES de producir, sobre el guion visual: si en el papel no podemos superarla, no se monta.
- Lo decide Operaciones y se envía a Christian con la comparación. Christian da el visto bueno final antes de que salga nada.

## C. Veredicto (formato fijo)
```
CONTROL · [canal] · [pieza]
A1-A6: ✔/✘ … | B1-B5: ✔/✘ …
¿Lo vería hasta el final?: sí/no, porque …
VEREDICTO: ENTREGAR / DEVOLVER (arreglo: …)
```
## D. Entrega a Christian (cuando pasa)
Vídeo + «POR QUÉ PUEDE FUNCIONAR» en 5 líneas, con datos y no con adjetivos:
1. Demanda: cifras de la competencia y de los Shorts del tema.
2. Hueco: por qué no está quemado (largos parecidos con más de 200 K).
3. Ángulo único y en qué 2 de 5 puntos superamos a la referencia de más de 1 M.
4. Retención: gancho de 0-2 s, giro al 1:30 y a mitad, ritmo medido (cambios por minuto).
5. Paquete: título, miniatura A/B y Short de apoyo.
Y una línea de riesgos. Sin promesas de viralidad: la puerta sube el suelo, no garantiza millones.

## Puerta de AUDIO (añadida el 27/12/2026, tras la queja de Christian por SFX repetidos)
Antes de entregar, escuchar (no solo ver una hoja de contactos) el minuto 0-2, una transición de capítulo y el cierre, y adjuntar la auditoría de SFX de ESTUDIO/REFERENCIAS/GUIA_EDICION_EPICA.md («REGLA DE VARIEDAD SONORA»). El mismo SFX en todas las transiciones = NO PASA.
- Créditos: ningún rótulo de fuente o licencia por plano. Créditos en la descripción y en el rótulo final (GUIA_EDICION_EPICA › «REGLA DE CRÉDITOS DE IMAGEN»). Si aparece en pantalla = NO PASA.

## PRUEBA DEL CLIC Y DE RETENCIÓN EN CADA FASE (D-ESTUDIO-075)
En cada fase (tema, guion, guion visual, sonido y montaje):
- ¿Pulsaría yo? ¿10 personas? ¿100? Tiene que ser más del 90 %.
- ¿Lo vería entero sin salirme? Se marca el segundo en que alguien se iría y se arregla.
- ¿Qué hace el ganador del tema que nosotros no?
Sin un SÍ claro, la fase no pasa.
