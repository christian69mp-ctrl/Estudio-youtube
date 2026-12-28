# BIBLIA CINEMATOGRÁFICA · acabado de cine con herramientas gratuitas

> Canal: Estudio | Proyecto: Biblia cinematográfica (segunda tanda y siguientes) | Fase: referencia técnica
> Redactada el 28/12/2026. Marco: D-ESTUDIO-072 (que no parezca IA, montaje «tipo película»), D-073 a D-078 (retención y primer segundo), D-079 y **D-080 (solo créditos de Claude: ningún servicio de pago, ninguna IA generativa de imagen, vídeo o voz, ningún gasto)**.
> Herramientas: ffmpeg 6.1 (`/usr/bin/ffmpeg`), Python 3 con PIL y numpy (no hay moviepy, OpenCV ni scipy), Node 22 con Playwright/Chromium (SwiftShader) y three.js 0.160 (el que usan `ESTUDIO/herramientas/video/montaje/globo3d` y `3d`). Material: Pixabay, Wikimedia Commons, NASA, Library of Congress y fuentes oficiales con licencia.
> **Probado el 28/12 en este contenedor**: generador de LUT, cadena de acabado (LUT + halation + aberración + viñeta + grano), Ken Burns con easing, cámara en mano, `xfade`, destello de luz, letterbox, parallax 2,5D, tratamiento de foto de archivo, ducking con `sidechaincompress`, ambientes sintéticos y una escena three.js con bloom, bokeh, niebla y cámara sobre curva renderizada con Playwright (≈0,85 s por fotograma 1080p con SwiftShader). Lo que no se probó va marcado.
> Etiquetas: **[HECHO]** con fuente · **[INTERPRETACIÓN]** lectura propia · **[REGLA DE CASA]** decisión de estilo nuestra, no una verdad externa.

---

## 1. Diagnóstico: qué separa hoy las hojas de contactos de un acabado de cine

Fuentes: `jager-aviacion/…/haneda-jal516/HOJAS/v1_global_20s.jpg` y `v1_0-36s_1fps.jpg`, `archivos-sagrados/…/pergamino-shapira/hoja_contactos_global_10s.jpg`, `jager-explica/…/aviones-linea-recta/SALIDA/HOJA_v2_cada15s.jpg` y `jager-crime/…/jubany-juicio/MONTAJE/hoja_animaciones.png`. Código Mafia no tiene hoja en el repo: se deduce de `montar_pcc.py`, que ya aplica LUT, grano y −14 LUFS. Los porcentajes salen de contar las hojas **[INTERPRETACIÓN]**.

Por orden de impacto en la calidad percibida:

1. **Demasiada «tarjeta» y poca imagen.** En Archivos, unos 25 de 62 fotogramas de la hoja son paneles de texto sobre pergamino («DATOS», «RESUMEN», «TRADUCCIÓN» y líneas de relleno). En Aviación, cerca de la mitad son esquemas azul marino, contadores o palabras sueltas («NO CONSTAN», «SUSCRÍBETE» sobre la torre). En cine, la imagen cuenta y el texto acompaña. D-072 ya prohíbe «tarjetas de texto largas», y siguen ahí.
2. **Imagen plana, sin profundidad.** No hay primer plano, profundidad de campo, niebla ni parallax. Las fotos van pegadas en el centro, como una polaroid sobre la textura (Archivos), y los esquemas de HP siempre centrados en la misma hoja. Es lo que más delata el «hecho con plantilla».
3. **El color de las fuentes no está unificado.** En Aviación conviven el stock cálido de cabina, los esquemas azul noche y el informe de la JTSB en blanco puro, que en un vídeo de noche deslumbra. En Explica conviven el globo NASA oscuro, los mapas azul plano y las tarjetas amarillas, y **su propio ESTILO pide «cuaderno de laboratorio» crema**, así que el vídeo es incoherente con su guía. Además, aplicar la LUT al máster entero (`pelicula.py`) cambia también los colores de marca de los gráficos.
4. **Blancos y negros de diapositiva.** Hay documentos y tarjetas a 255 y negros a 0 sin transición suave. El cine comprime las altas luces y levanta un poco los negros.
5. **Recursos repetidos.** El retrato de Shapira aparece 6 o más veces, el pasillo de cabina 4 o más en Haneda y el globo NASA 10 o más en Explica, más las mismas partículas de brasas como «fuego» genérico. Al ojo, repetir es lo mismo que no tener material.
6. **El movimiento es uniforme e inmotivado.** Todo es zoom lineal y constante: sin easing, sin dirección (¿hacia qué detalle vamos?) y sin la sensación de una cámara operada por alguien.
7. **La jerarquía tipográfica no aguanta el móvil.** Créditos, «RECREACIÓN», las etiquetas a máquina de HP («restos de varias personas») y los datos de Archivos rondan los 14-22 px, ilegibles en vertical. Además, hay demasiados estilos de rótulo en un mismo vídeo.
8. **Las transiciones no están motivadas.** Casi todo es corte seco o fundido. Faltan match cuts, puentes sonoros (J-cut y L-cut) y transiciones que salgan de la propia imagen: luz, nubes, una página.
9. **Sonido** [INTERPRETACIÓN a partir de los scripts, falta escucharlo]: voz, música y SFX de banco, pero sin room tone continuo, sin silencios diseñados (el silencio es el impacto más caro del cine) y sin capas de ambiente propias por escena.
10. **Las animaciones de HP están limpias pero quietas.** Les falta luz (el flexo de la guía de estilo), papel con relieve, sombra de contacto y una cámara que respire. Hoy se leen como diapositivas bonitas, no como un expediente filmado.

---

## 2. Recetas técnicas copiables

Orden del pipeline (**importa**):
`material → limpieza → encuadre y movimiento → LUT del canal SOLO sobre material real y 3D → gráficos y rótulos en colores de marca → halation/bloom → viñeta → aberración → grano (sobre todo, al final) → exportación`.

### 2.1 LUT `.cube` por canal generada con Python

**[HECHO]** El formato `.cube` es texto plano: cabecera `LUT_3D_SIZE N` y N³ filas RGB, con el **rojo variando más rápido**. Es el orden «F» que usa la librería colour para leer y escribir ([colour · iridas_cube](https://colour.readthedocs.io/en/develop/_modules/colour/io/luts/iridas_cube.html)). Tamaños habituales: 17, 33 y 65.

Guárdalo como `ESTUDIO/herramientas/video/montaje/lut_canal.py` cuando se adopte (este documento no crea el archivo):

```python
import numpy as np, sys
def smooth(x,lo,hi):
    t=np.clip((x-lo)/(hi-lo),0,1); return t*t*(3-2*t)
def grade(rgb,p):
    x=p['lift']+(1-p['lift']-p['gain_off'])*rgb            # negros levantados, blancos comprimidos (roll-off)
    x=x+p['s']*(x-0.5)*x*(1-x)*2                            # curva S suave = contraste de película
    L=0.2126*x[...,0]+0.7152*x[...,1]+0.0722*x[...,2]
    ws=(1-smooth(L,0.0,0.55))[...,None]; wh=smooth(L,0.45,1.0)[...,None]
    x=x+ws*np.array(p['sh'])+wh*np.array(p['hi'])           # split-toning: sombras / luces
    L=(0.2126*x[...,0]+0.7152*x[...,1]+0.0722*x[...,2])[...,None]
    return np.clip(L+(x-L)*p['sat'],0,1)
PRESETS={   # sh/hi = desplazamiento RGB en sombras / luces
 'aviacion': dict(lift=.03,gain_off=.03,s=.35,sh=(-.025,.005,.035),hi=(.035,.012,-.025),sat=.95), # teal-orange contenido
 'mafia':    dict(lift=.02,gain_off=.02,s=.50,sh=(-.015,.010,.020),hi=(.030,.010,-.020),sat=.80), # duro, frío, desaturado
 'crime':    dict(lift=.05,gain_off=.05,s=.30,sh=(.012,.004,-.010),hi=(.025,.012,-.012),sat=.55), # sepia fría de archivo
 'sagrados': dict(lift=.035,gain_off=.04,s=.35,sh=(.020,.006,-.020),hi=(.040,.018,-.030),sat=.75),# ámbar de vela
 'explica':  dict(lift=0,gain_off=0,s=.15,sh=(0,0,.008),hi=(.010,.006,-.006),sat=1.10),           # limpio y luminoso
 'stickman': dict(lift=0,gain_off=0,s=.10,sh=(0,0,0),hi=(.006,.004,0),sat=1.08),
}
def write(name,N=33):
    v=np.linspace(0,1,N); b,g,r=np.meshgrid(v,v,v,indexing='ij')   # al aplanar, r varía más rápido
    out=grade(np.stack([r,g,b],-1).reshape(-1,3),PRESETS[name])
    with open(f'lut_{name}.cube','w') as f:
        f.write(f'TITLE "{name}"\nLUT_3D_SIZE {N}\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n')
        f.writelines(f'{o[0]:.6f} {o[1]:.6f} {o[2]:.6f}\n' for o in out)
for n in (sys.argv[1:] or PRESETS): write(n)
```

Aplicación (probada):
```bash
ffmpeg -i plano.mp4 -vf "lut3d=lut_aviacion.cube:interp=tetrahedral" -c:v libx264 -crf 16 plano_g.mp4
```

Reglas:
- **La LUT va plano a plano sobre el material real y el 3D, nunca sobre el máster con los gráficos**: el cian `#3FD0FF` de Aviación o el amarillo `#FFD400` de Explica tienen que salir exactos.
- **Antes de la LUT, iguala las fuentes.** Lleva cada clip de stock a un punto neutro con `eq=brightness=…:contrast=…:saturation=…` y `colortemperature=temperature=…` (filtros de ffmpeg 6.1, ver [ffmpeg-filters](https://ffmpeg.org/ffmpeg-filters.html)). Compruébalo en una hoja con los 12 clips del capítulo, uno al lado de otro: si un clip «salta», no está igualado.
- **Documentos blancos** (informes, recortes): `curves=all='0/0.04 1/0.86'` antes de componerlos. El papel nunca llega a 255 en un vídeo nocturno.
- Comprueba la piel en cada plano con gente: si la LUT la vuelve verde o gris, baja `sh` en ese plano.

### 2.2 Halation y bloom

**[HECHO]** La halation es un halo cálido (rojo-anaranjado) alrededor de las altas luces. Se emula con **umbral → desenfoque → teñido → mezcla en *screen***, para que el resto de la imagen conserve el contraste ([Dehancer](https://www.dehancer.com/learn/article/halation), [nodo ColoristHalation](https://comfy.icu/node/ColoristHalation), [WAS halation](https://comfyui-wiki.com/en/custom-nodes/ComfyUI-WAS-Node-Suite/nodes/image-halation)). El bloom es un brillo neutro sobre todas las altas luces y la halation, un efecto de borde rojizo ([imgix](https://docs.imgix.com/apis/video/vfx/video-vfx-halation)).

**Cadena completa de acabado** (probada en un clip 1080p de 5 s: ~3,4 s de proceso por segundo de vídeo):
```bash
ffmpeg -i plano.mp4 -filter_complex "\
[0:v]format=gbrp,lut3d=lut_aviacion.cube:interp=tetrahedral,split=2[base][hl];\
[hl]curves=all='0/0 0.70/0 1/1',gblur=sigma=18,colorchannelmixer=rr=1:gg=0.35:bb=0.12[glow];\
[base][glow]blend=all_mode=screen:all_opacity=0.35,format=yuv420p,\
chromashift=cbh=1:crh=-1,vignette=angle=PI/7,noise=c0s=7:c0f=t+u[v]" \
-map "[v]" -c:v libx264 -crf 16 -preset slow plano_cine.mp4
```

| Parámetro | Qué hace | Rango |
|---|---|---|
| `curves 0.70/0` | umbral: solo florece lo que pasa del 70 % | 0,65-0,80 |
| `gblur sigma` | radio del halo | 12-24 (1080p) |
| `colorchannelmixer` | tinte: rojo-naranja = halation; `rr=gg=bb=1` = bloom neutro | — |
| `all_opacity` | intensidad | 0,2-0,4. A partir de 0,45 parece filtro de Instagram |

- **Halation:** sí en Aviación (fuego, luces de pista), Archivos (velas, ventanas) y HP (flexo). **Nunca** en gráficos planos de Explica ni en Stickman.
- Para todas las altas luces a la vez (3D), mejor `UnrealBloomPass` en three.js (§2.12).

### 2.3 Viñeta, aberración cromática y grano

- **Viñeta:** `vignette=angle=PI/7`. El valor por defecto (`PI/5`) quedó demasiado pesado en la prueba. Es la viñeta «que no se ve»: si la notas, sobra. HP y Archivos admiten `PI/6`.
- **Aberración:** `chromashift=cbh=1:crh=-1`, un píxel de croma. Más de 2 px parece un fallo. Solo en material real y en 3D, nunca sobre texto.
- **Grano** **[HECHO]**: el grano real es casi monocromo y pesa más en sombras y medios que en altas luces ([imgix · film grain](https://docs.imgix.com/apis/video/vfx/video-vfx-film-grain)). Tiene que ser animado, porque el grano estático parece suciedad ([Videomilkshake](https://www.videomilkshake.com/blogs/news/film-grain-overlays-in-video-editing)). El tamaño depende del formato: 16 mm, grano más grueso respecto al cuadro que 35 mm ([PetaPixel](https://petapixel.com/2025/09/19/how-to-emulate-film-grain-in-your-digital-photos/)).
  - **35 mm fino** (Aviación, Archivos, CM): `noise=c0s=6:c0f=t+u` (solo luma; `c1s` y `c2s` a 0).
  - **16 mm** (HP): grano más grueso. Genera el ruido a media resolución y súbelo:
    ```bash
    ffmpeg -i plano.mp4 -f lavfi -i "nullsrc=s=960x540:r=30,geq=lum='128+40*(random(1)-0.5)':cb=128:cr=128,scale=1920:1080:flags=bicubic" \
      -filter_complex "[0:v][1:v]blend=all_mode=overlay:all_opacity=0.18:shortest=1,format=yuv420p" -c:v libx264 -crf 16 plano_16mm.mp4
    ```
    *(Probado. Ojo: sin `shortest=1` en `blend` el render no termina nunca, porque `nullsrc` es infinito y `-shortest` no lo corta. `geq` es lento: para vídeos largos, genera 10 s de grano una vez y úsalo en bucle con `-stream_loop -1`.)*
  - Explica y Stickman: **sin grano**. Su lenguaje es gráfico y limpio.
- **YouTube y el grano.** El grano es lo primero que destroza la compresión. Exporta con CRF 16-18 y bitrate holgado. YouTube recomienda 8 Mbps para 1080p SDR a 24-30 fps ([Google · ajustes de codificación](https://support.google.com/youtube/answer/1722171)). Subir el máster reescalado a 1440p o 4K suele dar un códec y un bitrate mejores en la reproducción **[INTERPRETACIÓN: práctica extendida, Google no lo documenta]**: `-vf scale=2560:1440:flags=lanczos`.

### 2.4 Letterbox 2,39:1: cuándo sí y cuándo no

Cálculo: 1920 / 2,39 = 803 px de imagen, es decir, **138 px negros arriba y abajo**.
```bash
ffmpeg -i rec.mp4 -vf "drawbox=x=0:y=0:w=iw:h=138:color=black:t=fill,drawbox=x=0:y=ih-138:w=iw:h=138:color=black:t=fill" rec_239.mp4
```

**[REGLA DE CASA]** El letterbox es **un código, no un adorno**: marca **«esto es recreación o dramatización»**, y el cuadro completo marca **«esto es documento o realidad»**. Así el espectador sabe qué está viendo sin leer el rótulo, y cumplimos §6 de CLAUDE.md con lenguaje de cine. Las barras entran y salen con una animación de 0,5 s y easing; nunca aparecen de golpe.

| Canal | Letterbox |
|---|---|
| Aviación | **Sí**, en las secuencias 3D de recreación (aproximación, colisión, evacuación). No en esquemas, documentos ni datos |
| HP | Sí, solo en planos 3D de lugar (calle, portal), nunca en las animaciones de expediente |
| Archivos | Sí en paisajes y 3D del «archivo iluminado»; no en manuscritos (tienen que verse grandes) |
| CM | **No**. Es noticia: cuadro completo, inmediatez |
| Explica, Stickman | **Nunca** |
| Miniaturas y primer fotograma | **Nunca**: el primer fotograma tiene que coincidir con la miniatura (D-078) |

### 2.5 Movimiento de cámara

**Ken Burns con easing** (probado). Escalar antes a 2× evita el temblor de subpíxel que delata a `zoompan`:
```bash
# 5 s · zoom 1,00→1,12 con smoothstep + deriva lateral del 2 %
ffmpeg -loop 1 -i foto.jpg -t 5 -filter_complex "[0:v]scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160,\
zoompan=z='1+0.12*(3*pow(on/149,2)-2*pow(on/149,3))':x='iw/2-(iw/zoom/2)+(on/149)*iw*0.02':y='ih/2-(ih/zoom/2)':d=150:s=1920x1080:fps=30,format=yuv420p" \
-c:v libx264 -crf 16 kb.mp4
```
- `149` = número de fotogramas − 1. La expresión `3u²−2u³` arranca y frena con suavidad: el movimiento parece operado.
- Reglas: el movimiento **va hacia el detalle del que habla la voz**, o se aleja para «revelar». Zoom total entre 6 % y 15 %, ni más ni menos. Alterna la dirección entre planos seguidos. Si al ver la hoja de contactos no sabes a qué apunta el zoom, el plano sobra.
- Más: [efecto Ken Burns](https://en.wikipedia.org/wiki/Ken_Burns_effect).

**Parallax 2,5D** («3D Ken Burns»). **[HECHO]** Se separa la foto en capas (primer plano y fondo), se rellena el hueco que deja el recorte y se mueven las capas a velocidades distintas, con separación suficiente en profundidad ([ProVideo Coalition](https://www.provideocoalition.com/animating-parallax-images-in-after-effects-and-apple-motion/), [Creators Project · Joe Fellows](https://thecreatorsproject.vice.com/blog/joe-fellows-teaches-us-how-to-master-25D-photography), [DIYPhotography, solo software libre](https://www.diyphotography.net/2-5d-parallax-animated-photo-effect-using-free-software/)). Versión con PIL y numpy (probada: 3 s en 18 s de proceso):

```python
"""python3 parallax.py foto.jpg mascara.png salida.mp4 [segundos]
mascara.png: blanco = primer plano (pintada a mano en GIMP/Krita o con polígonos de PIL), negro = fondo."""
import sys, subprocess, numpy as np
from PIL import Image, ImageFilter
W,H,FPS=1920,1080,30
foto,masc,sal=sys.argv[1:4]; dur=float(sys.argv[4]) if len(sys.argv)>4 else 5
im=Image.open(foto).convert('RGB'); m=Image.open(masc).convert('L').resize(im.size)
S=1.18; base=im.resize((int(W*S),int(H*S)),Image.LANCZOS); m=m.resize(base.size,Image.LANCZOS)
a=np.asarray(base).astype(np.float32); hole=(np.asarray(m.filter(ImageFilter.MaxFilter(31)))>20)
fill=a.copy(); fill[hole]=0; wgt=(~hole).astype(np.float32)
for r in (64,32,16,8):                                   # relleno del hueco por difusión (sin IA)
    fb=np.asarray(Image.fromarray(fill.clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)
    wb=np.asarray(Image.fromarray((wgt*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)/255
    est=fb/np.maximum(wb,1e-3)[...,None]; fill[hole]=est[hole]; wgt[hole]=np.maximum(wgt[hole],wb[hole])
bg=Image.fromarray(fill.clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))  # fondo un poco blando = profundidad
fg=base.copy(); fg.putalpha(m.filter(ImageFilter.GaussianBlur(2)))
ease=lambda t:t*t*(3-2*t)
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
    '-c:v','libx264','-crf','17','-pix_fmt','yuv420p',sal],stdin=subprocess.PIPE)
N=int(dur*FPS)
def place(layer,zoom,dx):
    L=layer.resize((int(layer.width*zoom),int(layer.height*zoom)),Image.BILINEAR)
    x=(L.width-W)//2+int(dx); y=(L.height-H)//2; return L.crop((x,y,x+W,y+H))
for i in range(N):
    e=ease(i/(N-1))
    fr=place(bg,1.00+0.03*e,-40*e+20)        # fondo: casi quieto
    f2=place(fg,1.00+0.08*e,-120*e+60)       # primer plano: unas 3 veces más
    fr.paste(f2,(0,0),f2); p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()
```
- La máscara se pinta a mano en 2-5 minutos por foto (GIMP o Krita, gratuitos) o con `ImageDraw.polygon`. Elige fotos con un sujeto claro separado del fondo: una persona, un avión, una columna, un manuscrito sobre la mesa.
- La relación de desplazamiento entre primer plano y fondo va de 2,5 a 4 veces. Por debajo de 2 no se percibe y por encima de 5 se rompe el borde.
- **Ética:** el parallax no cambia el contenido de la foto, pero si se rellena el hueco hay que mirar que el relleno no «invente» nada legible.

**Cámara en mano sutil** (probado). Suma de senos de frecuencias no armónicas, sin ruido aleatorio, para que salga igual en cada render:
```bash
ffmpeg -i plano.mp4 -vf "scale=2016:1134,crop=1920:1080:\
x='48+10*sin(2*PI*t*0.23)+6*sin(2*PI*t*0.61+1.3)+2*sin(2*PI*t*1.7)':\
y='27+7*sin(2*PI*t*0.19+0.7)+4*sin(2*PI*t*0.53)+2*sin(2*PI*t*1.3+2)'" -c:v libx264 -crf 16 mano.mp4
```
- Amplitud máxima de ±18 px en 1080p. Solo en planos que «se viven»: interior de cabina, portal de HP, calle. **Nunca** en gráficos, documentos ni texto.

### 2.6 Transiciones motivadas

**[HECHO]** El J-cut adelanta el sonido del plano siguiente bajo el anterior y el L-cut prolonga el sonido del anterior sobre el siguiente. Si imagen y sonido cambian a la vez, no es un J-cut ([Wikipedia · J cut](https://en.wikipedia.org/wiki/J_cut), [Epidemic Sound](https://www.epidemicsound.com/blog/j-cuts-and-l-cuts/)).

| Transición | Cómo (ffmpeg) | Canales |
|---|---|---|
| **Puente sonoro J/L** | Adelanta 0,3-1,0 s el ambiente o el SFX del plano siguiente (`adelay` en la pista de SFX) | **Todos**. Es el que más «cine» da por menos trabajo |
| **Match cut** | Dos planos con la misma forma en la misma posición (círculo de ventanilla → reloj, cinta de pista → línea de tiempo). Para alinearlos: `blend=all_mode=difference` entre el último fotograma de A y el primero de B, y ajustar `crop`/`scale` hasta que la diferencia sea mínima | Todos. Uno por capítulo como mínimo en Aviación, HP y Archivos |
| **Whip pan** | `xfade=transition=hblur:duration=0.25:offset=…` + whoosh | **Solo CM y Stickman** (Aviación, HP, Archivos y Explica lo prohíben en su ESTILO) |
| **Fundido por blanco** (*whiteout*) | `xfade=transition=fadewhite:duration=0.4:offset=…` (probado) | Aviación (nubes) y Archivos (luz) |
| **Fundido a negro corto** | `xfade=transition=fadeblack:duration=0.5` | HP (guía de estilo) y Archivos |
| **Destello de luz** (*light leak*) sintético | Ver abajo | HP (destello de proyector), Archivos (vela) |
| **Paso de página** | Página renderizada en three.js (`PlaneGeometry` curvada por vértices) o `xfade=transition=wipeleft` con una sombra encima | HP, Archivos, Explica (su estilo) |

Destello de luz probado: un gradiente gaussiano naranja que cruza el cuadro en 1,2 s, mezclado en *screen*:
```bash
ffmpeg -i A.mp4 -f lavfi -i "color=c=black:s=1920x1080:r=30:d=1.5" -filter_complex "\
[1:v]geq=r='255*exp(-(pow(X-(W*(T/1.2)-300),2)+pow(Y-H*0.35,2))/(2*pow(380,2)))':\
g='150*exp(-(pow(X-(W*(T/1.2)-300),2)+pow(Y-H*0.35,2))/(2*pow(380,2)))':\
b='40*exp(-(pow(X-(W*(T/1.2)-300),2)+pow(Y-H*0.35,2))/(2*pow(380,2)))',format=gbrp[lk];\
[0:v]format=gbrp[b];[b][lk]blend=all_mode=screen,format=yuv420p" -t 1.5 leak.mp4
```

**[REGLA DE CASA]** Cada transición que no sea un corte necesita un **motivo dentro de la imagen o la historia**: cambio de lugar, salto temporal o revelación. Un vídeo de 12 min lleva entre 8 y 15 transiciones visibles; el resto son cortes, a ser posible con J/L.

### 2.7 Tipografía y jerarquía legibles en móvil

**Cálculo** [INTERPRETACIÓN, aritmética propia]: un móvil de 6,1″ en vertical muestra el 16:9 con unos 6,5 cm de ancho, así que 1 px del máster (1920) mide ≈0,034 mm. Para leer cómodamente a 30-35 cm hace falta una altura de minúscula de ≈1,5 mm, unos 44 px. En pantalla completa horizontal (≈13,5 cm) bastan unos 21 px.

| Nivel | Uso | Cuerpo mínimo en 1920×1080 | Duración mínima en pantalla |
|---|---|---|---|
| **H1 · palabra de choque** | 1-3 palabras («NO CONSTAN», «165») | 140-220 px | 1,2 s |
| **H2 · rótulo de dato** | lugar, fecha, cifra con etiqueta | 72-96 px | 2,0 s |
| **H3 · etiqueta** | nombres en esquemas, «R1/L2» | **≥ 48 px** | — |
| **Legal y crédito** | «RECREACIÓN», fuente de la foto | **≥ 30 px**, contraste ≥ 4,5:1 | todo el plano |
| **Subtítulos quemados** (si los hay) | — | 54-60 px, máx. 2 líneas de 42 caracteres | lectura ≤ 17 car./s |

El límite de 42 caracteres por línea y 17 caracteres por segundo procede de las guías de subtítulos de Netflix para adultos en lenguas latinas ([Netflix · requisitos generales](https://backlothelp.netflix.com/hc/en-us/articles/215758617), [guía danesa con 17 cps](https://backlothelp.netflix.com/hc/en-us/articles/216014347)).

Reglas:
- **Máximo dos familias por canal y tres niveles por plano.** Fuentes ya fijadas en los ESTILO: Aviación B612 + Barlow Condensed; HP EB Garamond/Cormorant + Special Elite; Archivos Cormorant/Cinzel + una sans fina; Explica una redondeada gruesa + una de mano; CM una condensada gruesa.
- **Zona segura:** el texto, a 96 px o más de cada borde (5 %). Abajo a la derecha, nada importante durante los últimos 20 s (pantalla final) ni en la franja de la barra de progreso.
- **Contraste sin caja:** sombra de 0 px de desplazamiento, 12-18 px de desenfoque y 60 % de opacidad negra. Una caja sólida solo en CM (es su lenguaje de noticia).
- **Prohibidas las tarjetas de más de 12 palabras.** Si hace falta leer un documento, se enseña el documento real con un subrayado animado sobre 3-8 palabras (y el resto difuminado o atenuado al 40 %), no un panel con el texto copiado.
- Animación del texto: entrada de 8-12 fotogramas con easing (opacidad + 12 px de desplazamiento o escritura de máquina en HP); la salida, más rápida que la entrada.

### 2.8 Ritmo de montaje: duración media de plano por canal

**[HECHO]** La duración media de plano (ASL) es la duración de la película dividida entre su número de planos, y una media puede esconder mucha variación ([Cinemetrics · Tsivian](https://cinemetrics.uchicago.edu/article/e8c730d6-7312-4af6-9454-f9c847789752)). Entre los géneros de cine, el documental es el que tiene menos planos por película ([Stephen Follows](https://stephenfollows.com/many-shots-average-movie/)). No hay una cifra pública fiable para el documental de YouTube, así que los valores de abajo son **[REGLA DE CASA]**, compatibles con D-ESTUDIO-014 y D-078:

| Canal | Gancho (0-30 s) | Desarrollo | Clímax / revelación | Respiración |
|---|---|---|---|---|
| CM | 1,2 s | 2,0-2,5 s | 1,0-1,5 s | 3-4 s, nunca más |
| Aviación | 1,4 s | 2,3-3,5 s | 1,8 s | **5-8 s** en los planos emocionales (evacuación, silencio tras el choque) |
| HP | 1,4 s | 2,5-3,5 s | 2,0 s | 5-7 s sobre un objeto (jersey, carta) con un movimiento lentísimo |
| Archivos | 2,0 s | 3,0-4,5 s | 2,5 s | 6-8 s sobre el manuscrito, con luz que se mueve |
| Explica | 1,5 s | 2,0-3,0 s | 1,5 s | 3 s antes de cada «giro» (su ESTILO pide 1 s de silencio) |
| Stickman | 1,0-1,5 s | 1,5-2,5 s | marcado por el chiste | pausa cómica de 0,4-0,8 s antes del remate |

- **El ritmo se varía, no se mantiene.** Detrás de cada secuencia rápida (5-8 planos cortos) va un plano largo. Sin contraste no hay ritmo.
- **Corta en la acción o en la palabra**: el corte cae en la sílaba tónica de la palabra clave de la voz o en el pico del SFX, nunca a mitad de una palabra átona.

### 2.9 Diseño sonoro por capas

**[HECHO]** YouTube normaliza hacia unos −14 LUFS integrados y **solo baja el volumen**: no arregla el equilibrio entre voz, música y efectos. Ese equilibrio es trabajo nuestro ([Production Advice](https://productionadvice.co.uk/youtube-music/), [Sweetwater](https://www.sweetwater.com/insync/how-to-master-audio-for-youtube/)). En documental, la voz es la columna (en torno a −18/−16 LUFS a corto plazo) con la música por debajo, y el programa se cierra a −14 LUFS y −1 dBTP o menos ([Joseph Nilo](https://josephnilo.com/blog/dialogue-loudness-lufs-true-peak-video/)). Nuestra norma de entrega (Muse) es **−14 LUFS integrados y pico real ≤ −1,5 dBTP**, en dos pasadas: ya está en `ESTUDIO/herramientas/video/montaje/entregar_m2.py` y `montar_v2_comun.py`.

**Mapa de capas** [REGLA DE CASA]. Niveles orientativos antes del máster:

| Capa | Nivel | Notas |
|---|---|---|
| 1 · Voz | stem ≈ −18 LUFS integrados | EQ: `highpass=f=80`, de-esser suave; pausas de voz ≥ 0,25 s respetadas |
| 2 · Room tone / ambiente | −40 a −45 LUFS | **Continuo y nunca a cero**: sin él, los silencios suenan a «se ha cortado» |
| 3 · Música | −28 a −32 LUFS bajo la voz; sube a −20 en los huecos | ducking con sidechain |
| 4 · SFX de sincronía | según el plano, picos ≤ −6 dBFS | puerta, papel, máquina, alarma genérica |
| 5 · Impactos y risers | picos ≤ −3 dBFS antes del limitador | máximo 1 impacto por cada 30-45 s fuera del gancho |
| 6 · Silencio dramático | todo a −∞ salvo el room tone, 0,8-1,5 s | 1-3 por vídeo; justo antes del dato que se esperaba (D-073) |

**Ducking con sidechain** (probado; `threshold` es amplitud lineal: 0,03 ≈ −30 dBFS, [ffmpeg-filters](https://ffmpeg.org/ffmpeg-filters.html#sidechaincompress)). Ajustes de partida de ratio 3:1-4:1, ataque 10-50 ms, release 300-800 ms y 10-15 dB de reducción ([audio.com](https://audio.com/blog/sidechain-compression), [FFmpeg Cookbook](https://ffmpeg-cookbook.pages.dev/en/articles/audio-ducking/)):
```bash
ffmpeg -i voz.wav -i musica.wav -i ambiente.wav -i sfx.wav -filter_complex "\
[0:a]aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=80,asplit=2[v][sc];\
[1:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=-6dB[m];\
[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=450[md];\
[2:a]aformat=sample_rates=48000:channel_layouts=stereo[amb];[3:a]aformat=sample_rates=48000:channel_layouts=stereo[fx];\
[v][md][amb][fx]amix=inputs=4:normalize=0,alimiter=limit=0.89[o]" -map "[o]" premezcla.wav
# después: loudnorm en dos pasadas a −14 LUFS / −1,5 dBTP (entregar_m2.py)
```
Ojo: `loudnorm` solo admite `TP` entre −9 y 0 y en una pasada se queda lejos del objetivo (en la prueba dio −13,2 en vez de −14). **Siempre dos pasadas.**

**Ambientes sintéticos propios** (probados, sin bancos ni IA):
```bash
# Aviación · zumbido de cabina (≈ −42 LUFS)
ffmpeg -f lavfi -i "anoisesrc=d=60:c=brown:a=0.4:r=48000" -f lavfi -i "sine=f=118:d=60:r=48000" -filter_complex \
"[0:a]lowpass=f=320,highpass=f=35[n];[1:a]volume=0.08,tremolo=f=0.3:d=0.2[h];[n][h]amix=2:normalize=0,loudnorm=I=-42:TP=-9:LRA=5" -ar 48000 cabina.wav
# Archivos · viento en piedra (≈ −38 LUFS)
ffmpeg -f lavfi -i "anoisesrc=d=60:c=pink:a=0.5:r=48000" -af "bandpass=f=500:width_type=o:w=2,tremolo=f=0.15:d=0.7,lowpass=f=1800,loudnorm=I=-38:TP=-9" -ar 48000 viento.wav
# HP · reloj de pared (tic seco con un poco de sala)
ffmpeg -f lavfi -i "aevalsrc='0.6*sin(2*PI*2400*t)*exp(-mod(t\,1)*900)*lt(mod(t\,1)\,0.02)':d=60:s=48000" -af "highpass=f=800,aecho=0.6:0.3:12:0.25" reloj.wav
# Riser propio de 4 s (ruido marrón + sub con vibrato, entrada exponencial y corte seco)
ffmpeg -f lavfi -i "anoisesrc=d=4:c=brown:a=0.5,highpass=f=40,lowpass=f=800" -f lavfi -i "sine=f=60:d=4" -filter_complex \
"[0:a]afade=t=in:d=3.6:curve=exp,volume=0.6[n];[1:a]vibrato=f=6:d=0.3,afade=t=in:d=3.8:curve=exp[s];[n][s]amix=2:normalize=0,afade=t=out:st=3.85:d=0.15" riser.wav
# Impacto (bombo sub de 48 Hz + transitorio de ruido)
ffmpeg -f lavfi -i "sine=f=48:d=1.5" -f lavfi -i "anoisesrc=d=0.25:c=white:a=0.6" -filter_complex \
"[0:a]afade=t=out:d=1.5:curve=exp,volume=1.5[b];[1:a]lowpass=f=3000,afade=t=out:d=0.25[c];[b][c]amix=2:normalize=0,alimiter=limit=0.9" impacto.wav
```
- **El riser termina en silencio, no en el impacto.** Riser → 0,3-0,6 s de silencio → dato. Es la firma de los documentales de plataforma y no cuesta nada.
- **Sonido desde el fotograma 1** (D-078): el room tone y la primera capa empiezan en el 0:00.0, sin `afade` de entrada.
- Música: solo de bancos con licencia libre clara (Pixabay Music, con su licencia guardada en el proyecto) o sintetizada por código, como ya hace Stickman. Una sola paleta instrumental por canal (§3).

### 2.10 Tratamiento de material de archivo

Probado. Este script sustituye a la «polaroid sobre pergamino»:
```python
"""Foto de archivo → plano 1920x1080 «mesa de luz». Uso: python3 archivo.py entrada.jpg salida.png [#tono_borde]"""
import sys
from PIL import Image, ImageOps, ImageFilter, ImageEnhance, ImageDraw
W,H=1920,1080; src,dst=sys.argv[1],sys.argv[2]; tono=sys.argv[3] if len(sys.argv)>3 else '#E9DCC0'
im=Image.open(src).convert('RGB')
if min(im.size)>900: im=im.filter(ImageFilter.MedianFilter(3))       # polvo y motas (solo fotos grandes)
im=ImageOps.autocontrast(im,cutoff=0.5)                               # niveles con recorte del 0,5 %
im=im.filter(ImageFilter.UnsharpMask(radius=1.6,percent=60,threshold=3))
bg=ImageOps.fit(im,(W,H)).filter(ImageFilter.GaussianBlur(40))        # fondo = la propia foto desenfocada
bg=ImageEnhance.Color(ImageEnhance.Brightness(bg).enhance(0.45)).enhance(0.6)
h=int(H*0.78); w=int(im.width*h/im.height)
if w>W*0.86: w=int(W*0.86); h=int(im.height*w/im.width)
f=ImageOps.expand(im.resize((w,h),Image.LANCZOS),border=14,fill=tono)
x=(W-f.width)//2; y=(H-f.height)//2
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rectangle((x+18,y+24,x+f.width+18,y+f.height+24),fill=170)
bg.paste((0,0,0),(0,0,W,H),sh.filter(ImageFilter.GaussianBlur(22))); bg.paste(f,(x,y)); bg.save(dst)
```
- **Tamaño:** la foto ocupa al menos el 78 % del alto. Las fotos pequeñas en el centro de una textura son el primer síntoma de «presentación».
- **Limpieza en vídeo** (copias de noticiario y escaneos): `hqdn3d=3:3:6:6` (suave) o `nlmeans=s=3:p=7:r=15` (más lento y mejor); luego `deflicker=size=5` si parpadea; `unsharp=5:5:0.6`.
- **Coloreado:** prohibido inventar color en una foto histórica. Se permite un viraje (sepia o ámbar del canal) que se lee como tratamiento, no como realidad.
- **Escaneo de manuscrito:** enséñalo **grande** y recórrelo con un Ken Burns sobre la línea exacta que se cita. El rótulo de traducción va en H2, debajo y con sombra, nunca en un panel aparte.
- Desenfoque selectivo para guiar la mirada: duplica la imagen, aplica `gblur=sigma=12` al duplicado y mézclalo con una máscara radial (`geq` o una máscara PNG) para que solo quede nítido el detalle.
- **Crédito** de cada foto (autor, licencia, fuente) en H3 legal, abajo, con el mismo sitio y estilo en todo el vídeo.

### 2.11 Fotografía de recreaciones 2D (esquemas, mapas, expedientes)

- **Luz motivada también en 2D.** Un gradiente radial de luz (flexo en HP, vela en Archivos, cabina en Aviación) por encima del esquema: `geq` o una capa PNG en modo *multiply*/*screen*. El centro de interés, un 20 % más claro que los bordes.
- **Textura física:** papel con relieve (`emboss` de PIL al 15 % sobre una textura de Commons o NASA, nunca generada) y una sombra de contacto de 6-10 px bajo cada objeto «sobre la mesa».
- **Cámara 2D:** todo esquema lleva un movimiento lento (1-3 % por segundo) y al menos un cambio de encuadre: plano general → detalle cuando se habla del detalle.

### 2.12 3D en three.js: iluminación, niebla, bloom, profundidad de campo y cámara

Probado con three.js 0.160 y Playwright/SwiftShader (≈0,85 s/fotograma). Encaja con el protocolo de `globo3d/render.js` (`window.frame(t)` y `window.listo()`), pero hace falta cargar **la versión ES module** mediante `importmap`: `three.min.js` no trae los *passes*. Después de `npm i three@0.160.0`:

```html
<script type="importmap">{"imports":{"three":"./node_modules/three/build/three.module.js","three/addons/":"./node_modules/three/examples/jsm/"}}</script>
<script type="module">
import * as THREE from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {BokehPass} from 'three/addons/postprocessing/BokehPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
const W=1920,H=1080,P=window.P||{};
const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true}); r.setSize(W,H); r.setPixelRatio(1);
r.toneMapping=THREE.ACESFilmicToneMapping; r.toneMappingExposure=P.expo||1.0;       // roll-off de altas luces de película
r.shadowMap.enabled=true; r.shadowMap.type=THREE.PCFSoftShadowMap; document.body.appendChild(r.domElement);
const s=new THREE.Scene(); const NIEBLA=0x0b1b2b;
s.background=new THREE.Color(NIEBLA); s.fog=new THREE.FogExp2(NIEBLA,0.045);        // fondo = color de niebla (si no, se ve el corte del horizonte)
const cam=new THREE.PerspectiveCamera(35,W/H,0.1,200);                              // 35° vertical ≈ 50-55 mm: mirada de cine, no de videojuego
// Iluminación: clave cálida, relleno frío y bajo (≈ 8:1), contra fría que recorta la silueta, luz práctica motivada
const key=new THREE.DirectionalLight(0xffc58a,3.0); key.position.set(-6,5,4); key.castShadow=true; key.shadow.mapSize.set(2048,2048); s.add(key);
s.add(new THREE.HemisphereLight(0x3a5a8a,0x0a0a0a,0.35));
const rim=new THREE.DirectionalLight(0x7fc8ff,2.2); rim.position.set(5,3,-6); s.add(rim);
const prac=new THREE.PointLight(0xff7a2a,15,12,2); prac.position.set(0.8,0.6,1.2); s.add(prac);
// … geometría de la escena. Los emisivos con color > 1 (p. ej. new THREE.Color(4,1.6,0.4)) son lo único que florece …
const comp=new EffectComposer(r); comp.setSize(W,H);
comp.addPass(new RenderPass(s,cam));
const bloom=new UnrealBloomPass(new THREE.Vector2(W,H),0.6,0.4,0.85); comp.addPass(bloom);   // strength, radius, threshold
const bokeh=new BokehPass(s,cam,{focus:8.0,aperture:0.002,maxblur:0.008}); comp.addPass(bokeh);
comp.addPass(new OutputPass());                                                    // tone mapping + sRGB al final
// Cámara sobre curva + mirada sobre otra curva, con easing
const ruta=new THREE.CatmullRomCurve3([new THREE.Vector3(-9,1.2,9),new THREE.Vector3(-3,1,7),new THREE.Vector3(3,1.4,7.5),new THREE.Vector3(8,2.2,6)],false,'centripetal');
const mira=new THREE.CatmullRomCurve3([new THREE.Vector3(-2,1,0),new THREE.Vector3(0.8,0.9,0.9),new THREE.Vector3(2,1,0)]);
const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2, DUR=P.dur||6;
window.frame=t=>{ const u=ease(Math.min(t/DUR,1));
  cam.position.copy(ruta.getPointAt(u)); cam.lookAt(mira.getPointAt(u));
  bokeh.uniforms.focus.value=cam.position.distanceTo(new THREE.Vector3(0.8,0.9,0.9)); // foco siempre en el sujeto
  prac.intensity=15*(0.85+0.15*Math.sin(t*23)*Math.sin(t*7.1));                      // parpadeo determinista
  comp.render(); };
window.listo=()=>true;
</script>
```

- **[HECHO] BokehPass:** `focus` es la distancia al plano nítido en unidades de la escena, `aperture` controla la profundidad de campo (por defecto 0,025) y `maxblur` limita el desenfoque. Se cambian en tiempo real con `pass.uniforms.focus.value` ([three.js · BokehPass](https://threejs.org/docs/pages/BokehPass.html), [foro · focus](https://discourse.threejs.org/t/understanding-the-focus-parameter-for-bokehpass/16320)). Con escenas a escala de metros, en la prueba funcionaron `aperture` 0,001-0,004 y `maxblur` 0,005-0,012; el ejemplo de la documentación (`aperture` 5) está pensado para otra escala.
- **UnrealBloomPass** (`resolution`, `strength`, `radius`, `threshold`): florece por encima de `threshold`. Para que solo florezcan el fuego y las luces, usa emisivos HDR (color > 1) y `threshold` ≥ 0,85. Si florece el fuselaje blanco, sube el `threshold` o baja `toneMappingExposure`. Referencia: [ejemplo oficial de DOF](https://threejs.org/examples/webgl_postprocessing_dof2) y los ejemplos `webgl_postprocessing_unreal_bloom` de three.js.
- **Reglas de foto 3D** [REGLA DE CASA]:
  1. Objetivo entre 28 y 40° de FOV vertical. Un gran angular (≥ 60°) solo para interiores estrechos.
  2. **Cámara siempre a una altura humana o de testigo** (1,2-1,8 m) o en un dron que se mueve con intención. Nunca órbitas perfectas de 360°: es lo más «render de IA o videojuego» que existe.
  3. La clave, a 30-60° del eje de cámara; contraluz en cada silueta; ratio de clave a relleno de 4:1 a 8:1 en los canales oscuros.
  4. **Niebla siempre** (`FogExp2`, densidad 0,02-0,06 a escala de metros): da profundidad y oculta el final del mundo.
  5. Materiales PBR con `roughness` ≥ 0,3. Nada perfectamente liso ni perfectamente limpio: suciedad con una textura de Commons o NASA en `roughnessMap`.
  6. El render sale **sin grano ni LUT**. Grano y LUT se aplican en ffmpeg como al material real (§2.1-2.3), así el 3D y la foto quedan en la misma piel. Este es el truco principal para que el 3D no «parezca IA».
  7. Motion blur: renderiza a 60 fps y baja a 30 con `tmix=frames=2:weights='1 1',fps=30` (sintaxis probada).
  8. Recreaciones: rótulo «RECREACIÓN» (H3 legal) y letterbox (§2.4) en Aviación, HP y Archivos.

### 2.13 Stickman: el «cine» de la animación 2D

Stickman no lleva grano, LUT de película ni letterbox. Su calidad de estudio sale de la animación **[HECHO: los 12 principios de Disney, [Wikipedia](https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation)]**:
- **Anticipación, acción y asentamiento** en cada gesto: 3-4 fotogramas de preparación, la acción y luego un *overshoot* del 8-12 % que vuelve.
- **Estirar y encoger** (*squash & stretch*) en saltos, sustos y golpes, conservando el volumen (`sx·sy ≈ 1`).
- **Arcos:** brazos y cabeza se mueven en curva, no en línea recta.
- **Cámara virtual** sobre el mundo de 1920×1080 que ya existe en el motor: *punch-in* del 15-25 % en el remate del chiste (5-6 fotogramas con *ease-out*) y alejamiento lento en la explicación.
- **Profundidad:** 3 capas (fondo lejano, decorado, personaje) con parallax 0,3 / 0,6 / 1,0 en cada movimiento de cámara.
- **Desenfoque de movimiento:** renderiza a 60 fps y aplica `tmix` como en el 3D, o dibuja 1-2 fotogramas de *smear* (estela) en los movimientos rápidos.
- **Timing cómico:** silencio de 0,4-0,8 s antes del remate, SFX exactamente en el fotograma del impacto y la cara de reacción sostenida 1 s.

---

## 3. Firma visual y sonora por canal

Cada canal tiene sus reglas y nunca toma prestada la firma de otro (CLAUDE.md §4). Lo que traslada este documento a cada canal es **hipótesis por probar** hasta que el chat del canal lo apruebe.

### 3.1 Código Mafia · «la noticia impactante»

**Firma (7 reglas):**
1. Cuadro completo y **sin letterbox**: inmediatez de noticiario.
2. LUT `mafia`: contraste alto, desaturado al 80 % y sombras frías. **El rojo es el único color saturado**: alarma, flecha o círculo.
3. Rótulo de noticia: condensada gruesa, blanco sobre caja negra al 85 % y un acento rojo. Fecha y lugar siempre en H2 durante los primeros 10 s de cada bloque.
4. Mapas y planos con un *push-in* de 1,5 s y easing hacia el punto del suceso, con pin rojo y un pulso.
5. Transiciones: corte seco y *whip* (`xfade=hblur` 0,25 s) solo para cambiar de país o de tiempo.
6. Sonido: impactos sub de 48 Hz en las cifras, tic de reloj bajo el gancho y silencio de 1 s antes del dato del título (después del 50 %, D-073). Música con pulso grave, nada épico.
7. Ritmo: el más rápido del estudio (gancho 1,2 s, desarrollo 2,0-2,5 s).

**Los 3 cambios que más suben la calidad (vídeo PCC · clínica de Bolivia):**
1. **Recreación de la escalera o el pasillo de la clínica en three.js** (siluetas sin cara, luz de linternas tácticas con bloom, niebla de polvo y cámara en mano de §2.5) en lugar de stock genérico de armas. Rótulo RECREACIÓN.
2. **Aplicar la LUT por plano y no al máster** (hoy en `montar_pcc.py → final`) para que el rojo de los rótulos no se ensucie, y añadir halation solo a las luces de policía.
3. **Mapa de Santa Cruz con cámara 3D** (textura NASA o Commons, inclinación de 40° y *push-in*) y un J-cut de sirena 0,8 s antes de cada cambio de escena.

### 3.2 Jager Aviación · «documental de plataforma»

**Firma (8 reglas):**
1. LUT `aviacion`: teal-orange **contenido** (sombras azul noche `#0B1B2B` y luces ámbar). El fuego, el único naranja intenso.
2. **El letterbox significa recreación**: todo el 3D va a 2,39 y los documentos y datos a cuadro completo.
3. 3D con altura de testigo, FOV de 30-35°, niebla, bloom solo en luces de pista y fuego y bokeh hacia el sujeto. Nunca órbitas.
4. Tipografía B612 para datos y Barlow Condensed para H1, con la cuenta atrás «−02:27 PARA EL CHOQUE» siempre en el mismo sitio y en H3 ≥ 48 px (hoy es demasiado pequeña).
5. Transiciones: *whiteout* por nubes, match cut de ventanilla, horizonte artificial que gira; nunca *whip* (su ESTILO).
6. Sonido: zumbido de cabina sintético continuo, campanillas genéricas, pads graves y **silencio completo de 1,5 s en el instante del impacto**, solo con el room tone. Nunca se recrean audios reales de cabina.
7. Planos de respiración de 5-8 s en la evacuación y el desenlace.
8. Esquemas 2D con luz de pantalla de cabina (gradiente cian y emisivo) y grano fino, no planos sobre azul liso.

**Los 3 cambios que más suben la calidad (Haneda JL516):**
1. **Sustituir las partículas de brasas genéricas del gancho (0:00-0:05) por la recreación 3D del A350 ardiendo de noche en la pista**, con letterbox, bloom en el fuego, niebla de humo y cámara de testigo a 1,5 m. Es además el patrón de las miniaturas ganadoras (00_PATRONES) y el primer fotograma tiene que ser la miniatura (D-078).
2. **Reducir a la mitad las tarjetas de palabra suelta** («NO CONSTAN», «SUSCRÍBETE» sobre la torre, «≈ 10 MIN» sobre el pasillo). La cifra entra como rótulo H1 sobre un plano que cuenta algo (cabina, evacuación 3D) y el pasillo de cabina repetido se cambia por planos 3D del interior oscuro con humo.
3. **Unificar las fuentes**: el informe de la JTSB con `curves 0/0.04 1/0.86`, viraje frío y un subrayado animado de 3-8 palabras; el stock de cabina igualado a 4.500-5.000 K antes de la LUT; grano fino en todo, también en los esquemas.

### 3.3 Historias Prohibidas (Jager Crime) · «true crime serio y humano»

**Firma (7 reglas):**
1. LUT `crime`: sepia fría desaturada (55 %), negros levantados de archivo y **un único acento rojo lacre `#7A1E1E`**. Nunca amarillo ni azul tecnológico (GUIA_ESTILO).
2. **Grano de 16 mm** y viñeta `PI/6`: es la textura del canal.
3. Expedientes animados **filmados**, no planos: papel con relieve, luz de flexo en gradiente cálido, sombra de contacto y cámara que se acerca un 2 % por segundo.
4. Rótulo tecleado letra a letra (Special Elite, H2 ≥ 72 px) con el sonido de máquina sincronizado a cada letra.
5. Las víctimas como personas: objetos de su vida (jersey, cartas, calle) en planos de 5-7 s con movimiento lentísimo y silencio. Nunca su cara (regla del canal).
6. Transiciones: fundido a negro corto, destello de proyector, paso de página.
7. Sonido: piano grave y cuerdas, reloj de pared, papel, room tone de despacho; silencio de 1 s antes de cada «pero».

**Los 3 cambios que más suben la calidad (Jubany · juicio):**
1. **Iluminar y mover las animaciones de `hoja_animaciones.png`**: gradiente de flexo desde arriba a la izquierda, sombra de contacto del papel sobre una mesa de madera (textura de Commons), Ken Burns con easing hacia el elemento en rojo y ligera profundidad de campo en los bordes (§2.10). Mismo dibujo, aspecto de plano rodado.
2. **Subir las etiquetas** («restos de varias personas», «solo la línea paterna», «ESQUEMA · NO A ESCALA») de ~20 px a 48 px como mínimo (H3) y los títulos de lámina a 96 px. En el móvil hoy no se leen.
3. **El jersey como hilo visual**: un objeto real o recreado en 3D (tela con `roughness` 0,9 y luz rasante) que vuelve en 3-4 match cuts (jersey → esquema del jersey → bolsa de pruebas → sala). Mantiene la carga humana sin enseñar caras.

### 3.4 Jager Explica · «divulgación alegre»

**Firma (7 reglas):**
1. **Aplicar de verdad su ESTILO**: el «cuaderno de laboratorio» con fondo crema `#F6F1E4`, azul tinta `#1F4BFF`, subrayador `#FFD400` y coral solo para peligro. El espacio negro solo como «ventana» dentro de la página.
2. Sin grano, sin letterbox y sin halation. LUT `explica` (limpia y +10 % de saturación) solo para las fotos.
3. Anotaciones a mano que se dibujan (trazo animado de 10-15 fotogramas) con el sonido de lápiz sincronizado.
4. Sellos fijos «CIENCIA» e «IMAGINANDO», post-it para los bucles abiertos y regla de capítulos (su ESTILO).
5. Transiciones: lupa que hace zoom a través y página que pasa; nunca *whip* ni nubes.
6. Sonido: pizzicato, marimba o sintes suaves; «pop» en cada aparición; **1 s de silencio antes de cada giro**.
7. Globo 3D con luz de sol cálida, atmósfera (halo `AdditiveBlending` en el borde) y cámara con easing. Máximo 3 apariciones por vídeo, cada una con un encuadre nuevo.

**Los 3 cambios que más suben la calidad (aviones en línea recta):**
1. **Reducir el globo NASA de ~12 apariciones a 3-4** y meter el resto en la página del cuaderno: el mapa de Mercator dibujado sobre papel crema, con el hilo trazado a mano y anotaciones. Así vuelve a su identidad y deja de parecer otro canal.
2. **El experimento físico como plano estrella**: una naranja o una pelota real (foto de Pixabay) con el hilo dibujado encima, o una piel de naranja aplanándose en three.js (`PlaneGeometry` deformada por vértices) en lugar de los gajos planos actuales.
3. **Que las tarjetas amarillas de capítulo sean páginas del cuaderno**: el capítulo se escribe a mano en la regla graduada y el subrayador pasa por encima, en lugar de un cartel amarillo a pantalla completa con avatar. Es la diferencia entre plantilla y autor.

### 3.5 Archivos Sagrados · «el archivo iluminado»

**Firma (8 reglas):**
1. LUT `sagrados`: ámbar de vela en las luces y negro cálido `#0E0B08` en las sombras. Halation suave en todas las llamas y ventanas.
2. **La luz se mueve**: cada plano de manuscrito tiene una luz de vela que lo barre (gradiente radial animado en *screen* al 25 %, con un parpadeo de 3-7 Hz de baja amplitud).
3. Manuscritos **grandes** (≥ 78 % del alto) y recorridos línea a línea. La traducción en H2 serif, debajo y con sombra.
4. Las tres capas (TEXTO · TRADICIÓN · HISTORIA) en rótulo H3 ≥ 48 px en una esquina fija: es la seña del canal.
5. Fondos de mesa de luz con la propia foto desenfocada (§2.10), no la misma textura de pergamino en todos los planos.
6. Letterbox en los paisajes y en el 3D del «archivo» (cueva, sala del museo con niebla y polvo en suspensión con bloom).
7. Transiciones: página que pasa, polvo que cae, *whiteout* de luz. Nunca cortes con látigo.
8. Sonido: drones graves, coros lejanos sin letra (de banco libre, revisando la licencia), viento sintético, papel y llama. Volumen bajo bajo la voz y un silencio con solo viento antes del veredicto.

**Los 3 cambios que más suben la calidad (Shapira):**
1. **Quitar los paneles de texto** («DATOS», «RESUMEN», «TRADUCCIÓN» y las líneas de relleno con clip, ~25 de 62 fotogramas). Cada uno pasa a ser un documento real (The Athenaeum, Punch, la ficha de Sotheby's) a pantalla grande con un subrayado de 3-8 palabras y la voz diciéndolo. Las citas de expertos van en H2 sobre una foto del lugar (Londres 1883, Qumrán) con Ken Burns.
2. **Parallax 2,5D en las 6-8 fotos históricas clave** (calle de los Cristianos, British Museum, Qumrán y el retrato de Shapira **una sola vez**, con la figura separada del fondo). Esto sustituye las 6 repeticiones del retrato.
3. **Las tiras en 3D**: 15 planos con textura de cuero (escaneo de dominio público o textura de Commons) en una mesa con luz de vela, bloom suave, bokeh y la cámara pasando por encima. Es el plano que no tiene nadie más del nicho (00_PATRONES: «gana la foto real de las tiras… con mucha textura»), presentado como RECREACIÓN.

### 3.6 Jager Stickman · «divertido, todo animación»

Deducido de `ESTUDIO/REFERENCIAS_TANDA2/Stickman_farmacia.md` y `CANALES/jager-stickman/GUIA_VERTICALES.md`: motor en el repo `reino-peludos` (pycairo), personaje fijo y música por código. **El motor no está en este repo**, así que estas reglas están por aplicar desde el chat de Stickman.

**Firma (7 reglas):**
1. **Todo animación con el personaje**: nada de stock ni de estilo documental (orden de Christian del 19/12).
2. Paleta saturada y limpia por escena (un «color script»: cada acto de la historia tiene su color de fondo dominante). LUT `stickman` como mucho, sin grano.
3. Principios de animación de §2.13 en cada gesto: anticipación, *overshoot* y *squash & stretch*.
4. Cámara virtual: *punch-in* en el remate y parallax de 3 capas.
5. Objetos de época **dibujados**: el frasco de «HEROÍNA» de farmacia con la etiqueta enorme y legible (patrón de 00_PATRONES), nunca una foto de marca registrada ni su logo.
6. Transiciones: *whip* con whoosh, *smash cut* al chiste e iris. El *whip* aquí sí vale.
7. Sonido: música por código con un tema por vídeo, SFX cómicos clavados al fotograma, pausa de 0,4-0,8 s antes del remate y voz con énfasis revisados.

**Los 3 cambios que más suben la calidad (farmacia del diablo):**
1. **Decorado con profundidad**: la farmacia antigua en 3 capas (mostrador, estanterías con frascos y fondo) con parallax en cada movimiento de cámara y una luz cálida de lámpara en gradiente.
2. **Desenfoque de movimiento y *smear*** en los gestos rápidos (render a 60 fps + `tmix`). Es lo que separa la animación «de código» de la de estudio.
3. **Timing cómico medido**: marca en la hoja de contactos cada remate con el fotograma del SFX y la pausa previa, y hazle la prueba del espectador (D-076) chiste a chiste.

---

## 4. Checklist de 15 puntos para aprobar un máster

Se pasa sobre el MP4 final, con la hoja de contactos cada 10 s y con una escucha completa con auriculares y otra con el altavoz del móvil. **Un NO en cualquier punto = no se entrega.**

1. **Primer fotograma = escena de la miniatura**, con sonido desde el 0:00.0 (D-078).
2. **Tarjetas de texto ≤ 10 %** de los fotogramas de la hoja y ninguna de más de 12 palabras.
3. **Ningún recurso visual se repite más de 2 veces** (mismo clip o misma foto con el mismo encuadre).
4. **Color unificado**: en la hoja, ningún plano «salta» de temperatura o contraste. La LUT del canal va sobre material real y 3D, no sobre los gráficos de marca. No hay blancos a 255 en fondos de documento.
5. **Profundidad**: cada minuto tiene al menos 2 planos con profundidad (parallax, bokeh, niebla, primer plano o luz motivada).
6. **Todo movimiento tiene easing y dirección**: cero zooms lineales, y cada zoom va hacia lo que dice la voz.
7. **Tipografía en el móvil**: comprobado en un teléfono real en vertical. H3 ≥ 48 px, legal ≥ 30 px, máximo dos familias y texto a 96 px o más del borde.
8. **Ritmo** dentro de la tabla de §2.8 del canal, medido con el número de cortes por tramo, con al menos un plano de respiración por capítulo (excepto CM y Stickman).
9. **Transiciones**: todas las no-corte tienen motivo, hay al menos un match cut por capítulo (Aviación, HP, Archivos) y ninguna está prohibida por el ESTILO del canal.
10. **Grano, halation, viñeta y aberración** según la firma del canal y sin pasarse: viñeta invisible a primera vista, aberración ≤ 1 px y nada sobre texto.
11. **Capas de sonido**: room tone continuo, J/L-cuts, 1-3 silencios dramáticos diseñados y riser seguido de silencio antes del dato principal (situado después del 50 %, D-073).
12. **Sonoridad**: −14 LUFS integrados (±0,5) y pico real ≤ −1,5 dBTP, medidos con `ebur128` en dos pasadas. Voz inteligible con la música en el altavoz del móvil.
13. **Veracidad visual**: recreaciones con rótulo RECREACIÓN (y letterbox donde toque), ninguna imagen sintética presentada como foto real y ninguna cara de víctima ni de investigado (HP, CM).
14. **Licencias**: cada foto, clip y música tiene su fuente y su licencia anotadas en el proyecto y créditos en pantalla o en la descripción. **Cero servicios de pago y cero IA generativa** (D-080).
15. **Técnica de exportación**: 1080p (o 1440p reescalado) a 30 fps constantes, H.264 `-crf 16-18 -preset slow -pix_fmt yuv420p -movflags +faststart` y AAC de 192 kbps a 48 kHz. Sin fotogramas negros ni congelados (`blackdetect=d=0.3` y `freezedetect=n=-60dB:d=1` dan vacío) y duración que encaja con la ficha.

```bash
# Comprobaciones automáticas de los puntos 12 y 15
ffmpeg -hide_banner -nostats -i master.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E " I:| Peak:"
ffmpeg -hide_banner -nostats -i master.mp4 -vf "blackdetect=d=0.3:pix_th=0.06,freezedetect=n=-60dB:d=1" -an -f null - 2>&1 | grep -E "black_start|freeze_start"
```

---

## Fuentes

- ffmpeg, documentación de filtros: https://ffmpeg.org/ffmpeg-filters.html
- Formato `.cube` (colour, lectura y escritura): https://colour.readthedocs.io/en/develop/_modules/colour/io/luts/iridas_cube.html
- Halation: https://www.dehancer.com/learn/article/halation · https://comfy.icu/node/ColoristHalation · https://comfyui-wiki.com/en/custom-nodes/ComfyUI-WAS-Node-Suite/nodes/image-halation · https://docs.imgix.com/apis/video/vfx/video-vfx-halation
- Grano: https://docs.imgix.com/apis/video/vfx/video-vfx-film-grain · https://www.videomilkshake.com/blogs/news/film-grain-overlays-in-video-editing · https://petapixel.com/2025/09/19/how-to-emulate-film-grain-in-your-digital-photos/
- Codificación para YouTube: https://support.google.com/youtube/answer/1722171
- Sonoridad: https://productionadvice.co.uk/youtube-music/ · https://www.sweetwater.com/insync/how-to-master-audio-for-youtube/ · https://josephnilo.com/blog/dialogue-loudness-lufs-true-peak-video/
- Ducking: https://ffmpeg-cookbook.pages.dev/en/articles/audio-ducking/ · https://audio.com/blog/sidechain-compression
- J-cut y L-cut: https://en.wikipedia.org/wiki/J_cut · https://www.epidemicsound.com/blog/j-cuts-and-l-cuts/
- Parallax 2,5D: https://www.provideocoalition.com/animating-parallax-images-in-after-effects-and-apple-motion/ · https://thecreatorsproject.vice.com/blog/joe-fellows-teaches-us-how-to-master-25D-photography · https://www.diyphotography.net/2-5d-parallax-animated-photo-effect-using-free-software/
- Ken Burns: https://en.wikipedia.org/wiki/Ken_Burns_effect
- Duración de plano: https://cinemetrics.uchicago.edu/article/e8c730d6-7312-4af6-9454-f9c847789752 · https://stephenfollows.com/many-shots-average-movie/
- Subtítulos (Netflix): https://backlothelp.netflix.com/hc/en-us/articles/215758617 · https://backlothelp.netflix.com/hc/en-us/articles/216014347
- three.js: https://threejs.org/docs/pages/BokehPass.html · https://discourse.threejs.org/t/understanding-the-focus-parameter-for-bokehpass/16320 · https://threejs.org/examples/webgl_postprocessing_dof2
- Principios de animación: https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation
