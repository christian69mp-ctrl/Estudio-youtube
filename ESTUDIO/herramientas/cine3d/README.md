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
