# Doc 3 · Estructura del guion (borrador previo al texto) — «Solo en la cabina»
Canal: Jager Aviación | Fase: doc 3 en preparación · Duración objetivo: 13:00-14:30 (≈2.000-2.200 palabras a 150 ppm)
Título aprobado: «10 MINUTOS sin piloto despierto rumbo a Sevilla» · Miniatura A: «NO ABRE»

> Los minutos y segundos del suceso quedan [PENDIENTE] hasta tener el PDF de la CIAIAC (IN-001/2024). La prensa no coincide entre sí: unos dicen que el desmayo llegó a los 30 s de salir el comandante y otros que a los 8 min; unos hablan de 3 intentos con el código normal y otros de 5; unos de 18 min hasta aterrizar y otros de 20. Ningún dato se escribe hasta verlo en el informe.

| Tramo | Tiempo | Bloque | Pregunta abierta → giro → enganche |
|---|---|---|---|
| Gancho | 0:00-0:02 | Mano en la puerta blindada, teclado en rojo. «Llamó. Nadie abrió.» | ¿Quién está dentro? |
| Prólogo | 0:02-0:45 | Clímax adelantado: 205 personas, rumbo a Sevilla, el piloto automático vuela solo; el comandante fuera, el copiloto inconsciente. «Esto pasó. Y la puerta que debía protegerles era el problema.» | Promesa: minuto a minuto + qué cambia para tu vuelo |
| Logo | ≈0:45 | Logo 3D del piloto (D-049) | — |
| Acto 1 · El vuelo normal | 0:45-2:30 | Fráncfort, el A321, la ruta (mapa con zoom desde el satélite). El comandante se levanta: algo que hace cualquier piloto en un vuelo largo | **1:30 · primer gran giro:** el copiloto se queda solo… y deja de responder |
| Acto 2 · La puerta | 2:30-5:30 | Por qué existe la puerta blindada (desde 2001) y cómo funciona: código normal, código de emergencia y temporizador. Los intentos del comandante [PENDIENTE: cifras del informe] | Reenganche: «el código de emergencia tenía una cuenta atrás… y dentro alguien se movía» |
| Acto 3 · Dentro de la cabina | 5:30-8:00 | Lo que grabó la cabina tal como lo describe el informe: el piloto automático, los mandos tocados sin querer, ¿quién abre la puerta? | **Mitad · segundo gancho:** quién abrió la puerta |
| Acto 4 · Barajas | 8:00-9:30 | Desvío a Madrid, aterrizaje, atención médica. La causa, contada solo como la cuenta el informe | ¿Podía haberse detectado? |
| Acto 5 · ¿Te puede pasar? | 9:30-12:30 | Reconocimientos médicos; la regla de las dos personas (qué recomienda la CIAIAC); y el United 800 del 24/12/2026: una azafata entra en la cabina | Clímax: la respuesta a «¿hay siempre dos personas en la cabina de MI vuelo?» |
| Cierre | 12:30-12:50 | Una frase y puente al siguiente vídeo (pantalla final, sin despedida) | — |

Capítulos con cambio de música cada 2-3 min (guía épica); microrreenganche cada 60-90 s.
Short de apoyo: «Si el piloto va al BAÑO…» (aprobado).

## Revisión de fase (estructura)
- **¿Es profesional?** A medias: el esqueleto es sólido, pero sin las cifras del informe no se puede escribir. No se pasa al texto hasta tener el PDF.
- **¿Lo harían así los grandes?** Sí: prólogo con el clímax adelantado (Mentour y LEMMiNO), giro hacia el 1:30, segundo gancho a mitad y capítulos cortos.
- **¿Capta, engancha y retiene?** Riesgo detectado: entre el 2:30 y el 5:30 (la puerta) hay explicación técnica. → Mejora prevista: contarla dentro de la escena, mientras el comandante espera ante la puerta (con una cuenta atrás en pantalla), nunca como una clase aparte.

## Preparación del doc 4 · regla de variedad sonora (Christian, 27/12; GUIA_EDICION_EPICA.md)
- **Diagnóstico honesto:** el motor de audio de Jager (`audio_ja.py`) sintetiza unos 10 tipos de efecto (aire, golpe grave, clic, obturador, bips, pasada de avión, tecleo…) y los repite en todas las transiciones. Eso explica el «todo el rato el mismo sonido» y **no cumple** la regla (40 o más, en 6 familias).
- **Plan para este vídeo:**
  1. Un banco de 40 o más SFX con licencia, en 6 familias:
     - whoosh y succión;
     - golpe e impacto;
     - riser;
     - braam y drone;
     - foley de cabina: puerta blindada, teclado, timbre de acceso, interfono, cinturón, carro de cabina, aseo, motor en crucero, aviso de cabina;
     - ambiente: cabina de pasaje, pista de Barajas.
     Fuentes: efectos de Pixabay (licencia de Pixabay) y síntesis propia con variaciones reales (no el mismo archivo con otro volumen). [PENDIENTE: comprobar que se puedan descargar los efectos de Pixabay desde el entorno; si no, se pide el banco a Operaciones.]
  2. En el doc 4, cada fila lleva el ID de su SFX (o «seco»): al menos el 50 % de los cortes en seco; el mismo archivo nunca antes de 90 s y como mucho 3 veces.
  3. Foley motivado: el teclado suena cuando se ve el teclado, el timbre cuando se llama a la puerta, el silencio antes de «la abre alguien desde dentro».
  4. Un tema musical por capítulo (6 capítulos = 6 temas), con variación si pasan de 2 min.
  5. Un script de auditoría (archivo → usos → intervalo mínimo), que se entrega con la puerta B+. Si hay un solo incumplimiento, no se entrega.

## Regla de créditos de imagen (Christian, 27/12)
- En pantalla solo van «RECREACIÓN» y, cuando se muestre el informe, su fuente: «Informe CIAIAC IN-001/2024». Nada de rótulos de licencia o de fuente en la esquina.
- Créditos completos: `CREDITOS_IMAGEN.txt` (para la descripción) y un rótulo final de 3-5 s.
- Técnica: en `tecnica_ja10` ya se puede pasar `pie=None` y no sale ningún rótulo de fuente.
