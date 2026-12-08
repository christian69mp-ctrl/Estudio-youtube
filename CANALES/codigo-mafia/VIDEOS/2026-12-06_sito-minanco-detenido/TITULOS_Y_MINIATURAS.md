# TÍTULOS Y MINIATURAS — Sito Miñanco (CM-I020)

**Título:** SITO MIÑANCO, detenido OTRA VEZ a los 71: el narco que inspiró FARIÑA 🚤
(La miniatura no repite «71» ni «otra vez»: aporta la cifra o la pregunta.)

Regla: nunca la cara de Sito Miñanco ni de ninguna persona real; figura de espaldas o sin rostro. Imagen sintética → «Miniatura: recreación generada con IA» en la descripción.

## Miniaturas por código (07/12)
A `mini_A_5_toneladas.jpg` · B `mini_B_jubilado.jpg` · C `mini_C_17_anos.jpg`

## Megaprompts para Gemini (08/12, pedidos por Christian)

### G1 — «5 TONELADAS» (cifra + detención, escena)
```
Create a photorealistic YouTube thumbnail, 16:9, 1280x720, cinematic night photography, shot on a full-frame camera with a 35 mm lens, shallow depth of field.

SCENE: A small Galician boatyard at night on a river estuary (Atlantic coast, northwest Spain): a weathered wooden fishing boat sits on a concrete slipway, wet ground reflecting light. In the foreground right third, an elderly man with short white hair and a dark wool coat is seen FROM BEHIND, his hands cuffed behind his back (handcuffs clearly visible, catching the light), escorted by two plain-clothes officers also seen from behind, with no visible faces, no logos, no badges, no readable text on clothing. Next to the boat, a tall stack of dark wrapped bundles under a tarp partly pulled back (anonymous packages, no labels, no visible powder). Intense flashing blue emergency light coming from outside the frame on the right, bouncing off the wet concrete and the boat hull; cold teal-grey color grade, desaturated except for the blue light; light sea mist; high contrast, dramatic rim light on the man's white hair and shoulders.

COMPOSITION: Left half of the image is darker and calmer (night sky and mist over the water) to hold text. The man, the officers and the stack of bundles occupy the right half. Very clean, few elements, readable on a phone.

TEXT (exactly as written, Spanish, correct accents, no other text anywhere): on the left half, two lines, left-aligned, huge, very bold condensed sans-serif (like Inter Black / Anton), slight drop shadow, no outline:
Line 1: "5" in bright yellow #FFD200, enormous, about 45% of the image height
Line 2: "TONELADAS" in pure white, about half the height of the "5"

AVOID: faces of any person, recognizable real people, police logos or insignia, any extra words, watermarks, cartoon or 3D render look, red outlines, clutter, text spelling mistakes.
```

### G2 — «¿JUBILADO?» (frase + contraste, ironía)
```
Create a photorealistic YouTube thumbnail, 16:9, 1280x720, cinematic, ultra-sharp, natural film grain.

SCENE: A split-mood single image with a strong visual contrast. Center: an elderly man in his seventies, seen FROM BEHIND (face never visible), white hair, beige parka, sitting on a stone bench on a seaside promenade of a Galician fishing village, looking at the sea at dusk; next to him on the bench, a folded newspaper and a paper bag of bread — a peaceful retirement scene in warm golden light on the LEFT side of the frame. On the RIGHT side of the frame, the same harbor turns dark and cold: a black speedboat moored with its engine running, wet tarp-covered cargo on the dock, and the reflection of flashing blue police lights on the water. The light changes from warm (left) to cold blue (right) right behind the man, so the eye reads: "calm pensioner… or not?". Teal-grey desaturated grade on the right half, soft warm grade on the left.

COMPOSITION: The man is placed slightly right of center; the upper-left area is sky with soft gradient to hold the text. Few elements, very clean, readable on a phone.

TEXT (exactly as written, Spanish, correct characters, no other text): upper-left, huge, very bold condensed sans-serif (like Inter Black / Anton), slight shadow, no outline, on two lines:
Line 1: "¿JUBI-" in pure white
Line 2: "LADO?" in bright yellow #FFD200
Include the opening Spanish question mark "¿" at the start.

AVOID: any visible face, recognizable real people, police insignia or readable text on uniforms or boats, drugs or powder, guns, extra words, watermarks, cartoon/3D look, red outlines, clutter, spelling mistakes.
```

Si Gemini escribe mal el texto: pedirle la misma imagen **sin texto** («same image, no text at all») y el texto lo pongo yo con `miniatura_texto.py`.
Prueba A/B recomendada (D-ESTUDIO-012): G1 vs G2 vs miniatura A por código.

## Resultado Gemini (08/12, generadas por Christian)
- `mini_G1_5_toneladas_gemini.jpg` — «5 TONELADAS»: cifra + hombre mayor esposado de espaldas, barca y fardos. Formato 3 (cifra + detención), el patrón de «17 MILLONES OCULTOS».
- `mini_G2_jubilado_gemini.jpg` — «¿JUBILADO?»: jubilado en un banco de espaldas, puerto cálido frente a lancha, fardos y luces de policía. Formato 2 (frase), nuevo en el canal.
- **Decisión de Claude (08/12):** prueba A/B «Probar y comparar» con G1 vs G2 (dos variantes). Si solo se pone una: G1. Descripción: mantener «Miniatura: recreación generada con IA».
