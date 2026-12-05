# TÍTULOS Y MINIATURAS — Alcasec (CM-I017)

Estado: **propuesto** (2026-12-05). Nada aprobado ni publicado.

## Criterio aplicado
- D-MINI v2 + AP-005: rotar formato; el anterior de PX-02 fue cara + lugar (AP-004) → aquí **no** se usa cara.
- Título y miniatura complementarios: la miniatura dice **cómo** (desde la celda, con un móvil); el título dice **la paradoja** (detenido estando ya preso) y lleva el nombre buscable.
- Veracidad: causa secreta y sin juicio → nada en título/miniatura afirma como hecho lo que es acusación. Figura siempre sin cara: no es Alcasec ni se presenta como foto real.

## Título
**Recomendado:** `Alcasec: lo detienen estando YA en la cárcel`  (44 caracteres)

Alternativas (para «Probar y comparar» si lo usas):
1. `Alcasec montó una red… sin salir de la cárcel`
2. `Detienen a Alcasec dentro de prisión (y su madre cae con él)`

## Miniatura — 3 variantes (formatos distintos)

**Flujo:** genera en Gemini la imagen **sin texto** (16:9) y pásamela; yo coloco el texto por código (tipografía condensada, legible en móvil). Así no salen letras deformes.

### A — RECOMENDADA · Formato 1: objeto/escena
- Texto: **DESDE LA** (blanco) / **CELDA** (amarillo), 2 líneas enormes a la izquierda.
- Prompt Gemini:
  > Fotografía cinematográfica realista, 16:9, interior de una celda de prisión española de noche. En primer plano a la derecha, un teléfono móvil escondido bajo el colchón de una litera metálica, con la pantalla encendida emitiendo una luz azul intensa que ilumina la sábana. Al fondo, desenfocado, un preso de espaldas con sudadera con capucha sentado en la litera, sin cara visible. Por los barrotes entra un leve reflejo de luces azules de policía. Colores desaturados verde azulado y gris, alto contraste, luz dura. Mitad izquierda de la imagen oscura y limpia, sin objetos, para poner texto. Sin texto, sin letras, sin logotipos.

### B — Formato 2: prueba + frase prohibida
- Texto: **NO DEBÍA** (blanco) / **TENERLO** (amarillo).
- Prompt Gemini:
  > Fotografía realista, 16:9, primer plano de una mano saliendo entre los barrotes de una celda sujetando un teléfono móvil con la pantalla encendida, luz fría azulada sobre la mano. Fondo de pasillo de prisión oscuro y desenfocado. Colores desaturados, alto contraste. Espacio vacío y oscuro a la izquierda para texto. Sin cara visible, sin texto, sin letras.

### C — Formato 3: detención
- Texto: **YA ESTABA** (blanco) / **PRESO** (amarillo).
- Prompt Gemini:
  > Fotografía cinematográfica realista, 16:9, pasillo de una prisión de noche, dos agentes de la Policía Nacional de espaldas escoltando a un preso esposado con sudadera gris y capucha puesta, todos de espaldas a cámara, sin caras visibles. Luces azules de policía reflejadas en el suelo brillante. Colores desaturados verde azulado, alto contraste. Zona izquierda oscura y despejada para texto. Sin texto, sin letras, sin logotipos.

## Hecho
- **A montada ya con G15** (móvil escondido bajo la litera, imagen del propio vídeo): `MINIATURAS/mini_A_desde_la_celda.jpg` (1280×720). Script: `ESTUDIO/herramientas/video/montaje/miniatura.py imagen salida "LÍNEA 1" "LÍNEA 2"`.

## Siguiente paso
Christian aprueba A o genera B/C en Gemini → Claude compone el texto y entrega los JPG 1280×720.
