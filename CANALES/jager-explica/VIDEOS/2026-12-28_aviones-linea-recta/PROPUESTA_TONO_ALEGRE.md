# Tono alegre (D-ESTUDIO-074) · APROBADO por Operaciones el 28/12

> Christian, por medio de Operaciones, 28/12: «un canal de estilo más alegre y más contento». Pide tono luminoso con humor ligero, música alegre, 3D entretenido y una voz con energía y sonrisa.
> **Aprobado el 28/12 y aplicado.** `AUDIO/bloques.json` ya es la versión alegre (10.136 caracteres). La versión anterior está en `AUDIO/bloques_v1_aprobado.json`.
> **Condiciones de Operaciones:**
> 1. El humor va siempre después del dato, nunca en medio. Por eso «Ni parecido» va detrás de «Unas 14 veces más», y no entre la afirmación sobre Groenlandia y las cifras reales.
> 2. La música la escucha una persona antes del render final.
> 3. El momento de la explicación se mide con la voz real y tiene que quedar en el 50 % o más.

## 1. Voz: la misma, con más energía
- **D-071 se mantiene.** Misma voz (Pablo, `6X3rSPfxjGvtcD9GxQcW`) y mismo modelo (`eleven_v4`), sin `voice_settings`.
- **La energía va con etiquetas de `eleven_v4`:** `[excited]`, `[happy]`, `[chuckles]`, `[laughs]`, `[mischievously]`, `[warmly]`, `[surprised]`, `[curious]`. Hay 20 cambios en total.
  - Según la guía del modelo, las etiquetas se interpretan, no se leen en voz alta. Cada una colorea la voz hasta la siguiente etiqueta.
  - En la parte de Mercator (capítulo 6) no añado ninguna etiqueta nueva, para que la explicación se entienda con calma.
- **Archivos:** `AUDIO/bloques.json`, generado por `MONTAJE/tono_alegre.py`.
- **Coste:** 9.799 → 10.136 caracteres (+337), unos 5.070 créditos. Antes eran unos 4.900.
- **[PENDIENTE] Subtítulos:** el SRT se hará con el texto sin etiquetas. Las risas no se subtitulan.

## 2. Humor ligero: 7 frases nuevas, sin datos nuevos
| Dónde | Añadido |
|---|---|
| Estocolmo, «a solo cinco kilómetros» | «Si vives allí, saluda.» |
| 5.100 km de Madrid, «camino de Japón» | «[laughs] Sí, de Japón.» |
| Tras «Unas 14 veces más» (Groenlandia-África) | «[chuckles] Ni parecido.» |
| Madrid-Tenerife, 2 km | «Ahí sí puedes usar la regla.» |
| Polos en el infinito | «[chuckles] Literalmente.» |
| La naranja | «[laughs] Y encima te pringas los dedos.» |
| «Bueno, casi.» | Pasa a llevar delante [chuckles] |

**El punto D-073 no cambia.** El porqué sigue después de la mitad. Las frases añaden unos 5 s de voz antes del minuto 6:52, así que la explicación empezará hacia el 6:57, alrededor del 54 %. Lo mediré con la voz real.

## 3. Música alegre (sustituye a la tabla de música de la fase 4)
- **Motor nuevo:** `MONTAJE/musica_alegre.py`, de síntesis propia y sin coste.
  - Tonalidad mayor, progresiones I-V-vi-IV.
  - Piano en staccato con swing ligero, bajo que salta de la tónica a la quinta.
  - Shaker, palmada en el 2 y el 4, y glockenspiel de vez en cuando.
- El piloto iba en menor y con aire de misterio. Este motor cambia eso.
- **Ritmo por capítulo:** de 100 a 120 bpm. Los capítulos 6 y 7 van en mayor pero sin percusión, para no tapar la explicación.
- **Maqueta:** `AUDIO/maqueta_musica_alegre.mp3`, 50 s: gancho, cap. 1, cap. 2, cap. 6 y cap. 5. **Comprobado:** es tonal, no ruido (planitud espectral ~0,019), y la mezcla está pensada para no tapar la voz. **Falta que la escuche una persona.**
- **Silencios:** se mantienen los 4 de la fase 4.

## 4. Imagen
- **3D:** más protagonismo del globo que se despliega y del punto que viaja. Rebotes suaves (easing con overshoot) en marcadores y rótulos.
- **Paleta:** más luminosa, con fondos claros en las tarjetas de datos.
- **SFX:** más «pop» y «bloop» de la familia digital y menos impactos graves. Se sigue cumpliendo la regla de variedad.
