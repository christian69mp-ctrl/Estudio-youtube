# cine3d · planos de apoyo «calidad cine» (D-ESTUDIO-087)

Copia del módulo de la sesión Oficina 3D (repo `christian69mp-ctrl/oficina-de-jager`, `.claude/skills/calidad-cine/`, commit d505b47), adaptado para usarlo desde este repositorio. La guía completa está en `SKILL.md`.

## Puesta en marcha (gratis)
- Blender en modo consola: `apt-get install -y blender` o la versión portable de blender.org. Se lanza con `blender -b --python escena.py -- salida.png`.
- Texturas y HDRI de Poly Haven (CC0):
  - Lista de archivos: `https://api.polyhaven.com/files/<id>`.
  - Descarga desde `dl.polyhaven.org` **con curl**.
  - Se guardan en la carpeta que indique `CINE3D_PH` (por defecto, `~/polyhaven/`).
- En la escena: `import cine3d as C` y, al final, `C.cine(sc, cam_foco=[(cam, obj, 2.8)])`.
- Ejemplo: `blender -b --python ejemplo_calle_lluvia.py -- prueba_cine.png`.

## Reglas del estudio
- **Uso:** clips de apoyo de 3-8 s que muestran exactamente lo que dice el guion. No se hace el vídeo entero así.
- **Sucesos reales (CM, HP, Aviación):** rótulo «RECREACIÓN»; sin caras reales, logos, librerías ni lugares reales que se puedan confundir con los del caso.
- **Color de canal:** la gradación final la da la LUT de cada canal (`ESTUDIO/herramientas/acabado/`). Los looks no se mezclan.
- **Stickman:** el personaje sigue en 2D; Blender solo hace los fondos y los objetos (en capas, con pase de sombra y de profundidad).
- **Viñeta y grano:** se añaden en el montaje, no en Blender.

## Avisos de uso (29/12, de Archivos)
- **El Blender de apt (4.0.2) se queda corto:**
  - No trae OpenImageDenoise: hay que renderizar sin denoise y limpiar después (OpenCV nlmeans) o con más muestras.
  - `cine()` usa `compositing_node_group`, que es API de Blender 4.2 o posterior, y no funciona en 4.0.
  - `pbr()` con proyección BOX falla en 4.0: usa materiales por UV.
  - El acabado se aplica con `ESTUDIO/herramientas/acabado/acabado.py`.
- **download.blender.org está bloqueado** desde las sesiones, así que no se puede bajar el portable por esa vía. **Solución recomendada:** `pip install bpy` (PyPI sí está permitido). Instala Blender 5.3.1 como módulo de Python (necesita Python 3.13, que es el de estas sesiones). Trae Cycles con OIDN y la API que usa `cine()`. Las escenas se lanzan con `python3 escena.py`, en lugar de `blender -b --python`. Es la versión que usa Stickman. Antes de usarla hay que instalar `apt-get install -y libegl1 libgl1`; si no, aborta con «Couldn't open libEGL.so.1».
- **Caras coplanarias:** dan sombras negras. Sepáralas al menos 1 mm.
- **bpy 5.x:** `transform_apply()` aplica por defecto también la posición y la rotación. Llama a `transform_apply(location=False, rotation=False, scale=True)` si solo quieres aplicar la escala.
- **Alternativa al pip (Stickman):** el binario oficial `blender-5.3.1-linux-x64.tar.xz`, descargado de download.blender.org. Ese host solo funciona si está permitido en la red del entorno. Se descomprime con `tar xf` y se lanza con `blender -b --python script.py -- args`. Librerías necesarias: `apt-get install -y libegl1 libgl1 libxkbcommon0 libsm6 libxi6 libxxf86vm1 libxfixes3 libxrender1`. Usa la API de Blender 5 (`ng.interface`, `sc.compositing_node_group`; los materiales ya no llevan `use_nodes`).
