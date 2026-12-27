# Piloto asteroide · Tramo extra propuesto (≈ 1:20-1:30) · «¿Cómo saben dónde va a caer?»

> Propuesta para que la revise Operaciones. **No se graba la voz hasta el OK** (unos 560 créditos, siempre con el OK de Christian en el chat de Explica).

## Por qué esta opción (b) y no las otras
- **Paga una pregunta que el vídeo abre y no cierra.** El cap. 1 dice «con cuatro o cinco medidas ya se puede trazar una línea» y el cap. 3 «cada medida afina la línea», pero nunca explica *cómo*. Es la curiosidad del «¿y eso cómo lo saben?» y la razón por la que un espectador se queda.
- **Es ciencia propia del vídeo**, no relleno. Encaja con lo que ya enseñamos (franja, 2024 YR4, 2008 TC3) y lo mejora.
- **(a) Escalas de 20 y 50 m:** ya está cubierta por Cheliábinsk y Tunguska. Repetiría.
- **(c) Hora a hora con ES-Alert:** el protocolo real de ES-Alert ante un asteroide no existe, así que sería todo hipotético y añadiría poca ciencia.

## Dónde va
En el cap. 3 «La franja roja», justo después de «Luego, en qué mitad. Luego, en qué país.» y antes de «En nuestro experimento, a las tres de la mañana…».

## Guion (≈ 210 palabras, ≈ 1:20 a 165 ppm)
| # | Voz | Fuente / estado |
|---|---|---|
| 1 | Pero, ¿cómo pueden saber dónde va a caer algo que casi ni se ve? | — |
| 2 | Cada vez que un telescopio ve el punto, apunta dos datos: dónde está en el cielo y a qué hora exacta. | [HECHO] astrometría: posición (ascensión recta y declinación) + instante |
| 3 | Para describir una órbita hacen falta seis números. Cada observación da dos. | [HECHO] 6 elementos orbitales; cada observación aporta 2 coordenadas |
| 4 | Con tres observaciones ya se puede calcular una órbita. Con cientos, se afina muchísimo. | [HECHO] determinación inicial de órbitas con 3 observaciones (método de Gauss) |
| 5 | Pero ninguna medida es perfecta. Siempre queda un pequeño margen de error. | [HECHO] |
| 6 | Y aquí está el truco: en lugar de calcular una sola órbita, los ordenadores calculan miles. Asteroides virtuales, todos compatibles con las medidas. | [PENDIENTE] fuente primaria: CNEOS/Sentry (NASA JPL), «virtual impactors». Se verifica antes de grabar |
| 7 | Luego los hacen avanzar en el tiempo y cuentan cuántos chocan. Si de cada cien chocan tres, la probabilidad de impacto es del tres por ciento. | Ejemplo ilustrativo (se dice «si…») |
| 8 | Eso es lo que pasó con 2024 YR4: durante unas semanas, una parte de esos asteroides virtuales caía sobre la Tierra. | [HECHO] máximo del 3,1 % (tabla de DOC3) + [PENDIENTE] confirmar en CNEOS la redacción de «virtuales» |
| 9 | Y donde caen, dibujan la franja. | [INTERPRETACIÓN] explicación del pasillo de riesgo |
| 10 | Cada nueva medida elimina los que ya no encajan. La nube se encoge… y la franja se estrecha. | [HECHO] más arco observado, menos incertidumbre |
| 11 | Con 2008 TC3, horas antes del impacto, los cálculos ya señalaban un mismo sitio: el norte de Sudán. | [HECHO] predicción de impacto sobre el norte de Sudán (tabla DOC3: desierto de Nubia) + [PENDIENTE] confirmar la hora exacta de la predicción |
| 12 | Ya no era una probabilidad. Era una cita. | — (silencio de 0,6 s antes) |

## Planos (cada uno enseña su frase)
| # | Imagen | Qué enseña |
|---|---|---|
| 1 | Campo de estrellas real (2012 DA14) con el punto marcado | lo poco que se ve |
| 2 | **Gráfico nuevo:** retícula sobre el punto, con los rótulos «POSICIÓN» y «HORA» que aparecen con un bip | qué mide una observación |
| 3 | Cartela animada «6 NÚMEROS» → «2 POR OBSERVACIÓN» | la cuenta, sin fórmulas |
| 4 | El gráfico de las medidas, con 3 círculos → la línea; luego decenas de puntos | 3 bastan, cientos afinan |
| 5 | Las mismas medidas, cada una con su **elipse de error** difusa | el margen de error |
| 6-7 | **3D nuevo:** una nube de 2.000 puntos (asteroides virtuales) que se estira a lo largo de la órbita y avanza hacia el globo; los que chocan se ponen rojos; contador «3 DE CADA 100» | la probabilidad sale de contar |
| 8 | Imagen de la NASA de 2024 YR4 + cartela 3,1 % | caso real |
| 9 | 3D: los puntos rojos dejan su marca en el globo y forman el pasillo (reutiliza el pasillo del cap. 3 con otro encuadre) | de dónde sale la franja |
| 10 | 3D: la nube se encoge con cada «medida» (destello) y el pasillo se estrecha | más medidas, menos incertidumbre |
| 11 | 3D: toda la nube converge en un punto del noreste de África + marcador «SUDÁN · 2008» | la predicción de 2008 TC3 |
| 12 | Cartela sobre negro «ERA UNA CITA», tras 0,6 s de silencio | cierre del tramo |

**Sonido (banco ESTUDIO/SFX_BANCO):** un `digital_bip` por cada dato que aparece, `digital_escaneo` cuando nace la nube, `whoosh_succion_reverse` cuando se encoge y `impacto_seco` en «Era una cita». Todo pasa por la auditoría de 90 s y 3 usos.

**Assets nuevos:** el gráfico de retícula y el de las elipses (extensión de `v4fx.medidas`), más la escena 3D «nube de asteroides virtuales» (`ast_nube.html`, sobre el mismo globo con el contorno real). Calculo un día de trabajo.

**Resultado:** 10:49 + ≈ 1:25 = **≈ 12:15**, dentro de los 12-15 min.

## Verificación con fuente primaria (27/12, tras abrir cneos.jpl.nasa.gov) y guion DEFINITIVO
Fuentes:
- **NASA/JPL CNEOS, «Sentry: Earth Impact Monitoring — Introduction»** (https://cneos.jpl.nasa.gov/sentry/intro.html):
  - «seis elementos orbitales»;
  - «a swarm of thousands or tens of thousands of virtual asteroids … all fitting the observations acceptably well»;
  - generar asteroides virtuales con Monte Carlo es «the conceptually easiest way to sample the orbital uncertainty». Desde 2021, Sentry-II usa un método más refinado (impact pseudo-observation con muestreo por importancia).
- **NASA/JPL CNEOS, «Asteroid 2008 TC3 Strikes Earth: Predictions and Observations Agree»** (Chesley, Chodas y Yeomans, 4/11/2008, https://cneos.jpl.nasa.gov/news/2008tc3.html):
  - «Within an hour of receiving the initial data set, JPL predicted that the object would enter the Earth's atmosphere above northern Sudan around 02:46 UT on October 7»;
  - entrada observada a las 02:45:40 UT y predicha a las 02:45:38 UT;
  - «the impact location and time were for the first time predicted in advance».

Cambios respecto a la propuesta:
- Frase 7: ahora dice «en su versión más sencilla», porque el método actual de la NASA es más refinado que contar.
- Frase 11: precisa la predicción real, menos de una hora después y a las 2:46.
- Los [PENDIENTE] quedan resueltos.

**Guion definitivo:**
1. Pero, ¿cómo pueden saber dónde va a caer algo que casi ni se ve?
2. Cada vez que un telescopio ve el punto, apunta dos datos: dónde está en el cielo y a qué hora exacta.
3. Para describir una órbita hacen falta seis números. Cada observación da dos.
4. Con tres observaciones ya se puede calcular una órbita. Con cientos, se afina muchísimo.
5. Pero ninguna medida es perfecta. Siempre queda un pequeño margen de error.
6. Y aquí está el truco: en lugar de calcular una sola órbita, los ordenadores calculan miles. Asteroides virtuales, todos compatibles con las medidas.
7. En su versión más sencilla, los hacen avanzar en el tiempo y cuentan cuántos chocan. Si de cada cien chocan tres, la probabilidad de impacto es del tres por ciento.
8. Eso es lo que pasó con 2024 YR4: durante unas semanas, una parte de esos asteroides virtuales caía sobre la Tierra.
9. Y donde caen, dibujan la franja.
10. Cada nueva medida elimina los que ya no encajan. La nube se encoge… y la franja se estrecha.
11. Con 2008 TC3, menos de una hora después de recibir los primeros datos, la NASA predijo que entraría sobre el norte de Sudán hacia las 2:46 de la madrugada. Entró a las 2:45 y 40 segundos.
12. Ya no era una probabilidad. Era una cita.
