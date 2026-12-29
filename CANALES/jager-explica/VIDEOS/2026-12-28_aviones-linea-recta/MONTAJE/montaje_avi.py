"""MOTOR DE MONTAJE · «Por qué los aviones no vuelan en línea recta» (Jager Explica).
Sin coste (D-ESTUDIO-080): todo es material propio o real con licencia libre que ya está en el repositorio.

Línea de tiempo
  - Texto: AUDIO/bloques.json (versión cerrada), partido en frases; las etiquetas de voz [..] no se ven ni se cuentan.
  - Tiempos: si existe AUDIO/tiempos.json (locución real alineada), manda; si no, PISTA GUÍA cronometrada por palabras
    a 160 ppm + 0,25 s entre frases (el ritmo medido del piloto). Así todo queda cuadrado y, al llegar la voz, solo cambian los tiempos.
  - Extras: tarjetas de capítulo (2,6 s, stinger con el logo), logo tras el gancho (1,5 s), silencios de la fase 4 y pantalla final (18 s).
Planos: PLANOS (más abajo) asigna a cada frase un plano que dura hasta el siguiente. En 0-30 s, «seq» parte la frase en cortes de 2-3 s (D-078).
Modos: python3 montaje_avi.py animatica [fps]   → SALIDA/ANIMATICA_GUIA.mp4 (con el texto guía en pantalla, que NO va en el final)
        python3 montaje_avi.py final            → SALIDA/AVIONES_FINAL_SIN_SUBS.mp4 (requiere la voz)
        python3 montaje_avi.py tabla            → imprime la línea de tiempo y comprueba las reglas
        python3 montaje_avi.py fotos t1 t2 …    → fotogramas sueltos en SALIDA/fotos/"""
import os, sys, json, re, math, subprocess, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance

AQUI = os.path.dirname(os.path.abspath(__file__)); VID = os.path.dirname(AQUI)
MARCA = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA'; SFXB = '/home/user/Estudio-youtube/ESTUDIO/SFX_BANCO'
FOT3D = os.path.join(MARCA, 'anim3d', 'fotogramas'); LOGO = os.path.join(FOT3D, 'logo_jager')
PZ = os.path.join(VID, 'PIEZAS'); NASA = os.path.join(VID, 'MATERIAL', 'nasa'); SAL = os.path.join(VID, 'SALIDA'); os.makedirs(SAL, exist_ok=True)
W, H, SR = 1920, 1080, 48000
FB_ = os.path.join(MARCA, 'fuentes', 'Fredoka-Bold.ttf'); _F = {}
def FB(t):
    if t not in _F: _F[t] = ImageFont.truetype(FB_, t)
    return _F[t]
FC_ = os.path.join(MARCA, 'fuentes', 'Caveat-Bold.ttf'); _FCc = {}
def FC(t):
    if t not in _FCc: _FCc[t] = ImageFont.truetype(FC_, t)
    return _FCc[t]
TINTA, CREMA = (31, 75, 255), (246, 241, 228)
_PAG = []
def pagina_cuaderno():
    if not _PAG:
        im = Image.new('RGBA', (W, H), CREMA + (255,)); d = ImageDraw.Draw(im)
        for y in range(120, H, 64): d.line([(0, y), (W, y)], fill=(203, 213, 240, 255), width=2)
        d.line([(200, 0), (200, H)], fill=(245, 170, 160, 255), width=4)
        for y in (200, 540, 880): d.ellipse((60, y - 22, 104, y + 22), fill=(225, 216, 196, 255))     # agujeros de anillas
        _PAG.append(im)
    return _PAG[0]
AMA, BL, NEG, ROJO, VERDE = (255, 212, 0), (255, 255, 255), (12, 12, 12), (235, 50, 50), (60, 210, 120)
WPM, PAUSA = 160, 0.25
sys.path.insert(0, AQUI)

# ---------------- texto ----------------
BLOQ = json.load(open(os.path.join(VID, 'AUDIO', 'bloques.json')))
FR = []                                                            # (bloque, frase sin etiquetas)
for b, x in enumerate(BLOQ):
    for s in re.split(r'(?<=[.?!…])\s+', re.sub(r'\[[^\]]+\]\s*', '', x['texto']).strip()):
        if s: FR.append((b, s))
def ix(prefijo):
    for i, (_, s) in enumerate(FR):
        if s.startswith(prefijo): return i
    raise KeyError(prefijo)

# ---------------- planos ----------------
# visual: ('img', ruta, mov) · ('nasa', clave, mov) · ('3d', escena, t0, t1) · ('mp4', ruta) · ('seq', [v1, v2, …]) · ('color', (r,g,b))
# mov: in / out / izq / der / sube · opciones: rot='RÓTULO' · cont=(a, b, 'formato') · rec=1 · exag=1 · etq=('TEXTO', t_rel, x, y) · cap=(n, 'título') antes
#           · s=segundos de silencio antes · g=golpe · chip=[('texto', color), …] (lista de rutas)
P = lambda n: os.path.join(PZ, n)
C = lambda n: os.path.join(VID, 'MATERIAL', 'clips', n + '.mp4')            # clips reales de Pixabay (MATERIAL/clips/pixabay_clips.json)
PLANOS = {
 ix('Esta línea no es recta'): (('seq', [('img', P('primer_fotograma.jpg'), 'in'), ('3d', 'gancho', 0, 2.6)]), dict()),
 ix('Si alguna vez'): (('seq', [('mp4', C('ventanilla'), 2, 4.5), ('img', P('pantallita.png'), ('foco', 0.515, 0.35, 1.0, 2.2)), ('img', P('pantallita.png'), ('foco', 0.5, 0.64, 1.6, 2.6)), ('3d', 'gancho', 7.5, 8)]), dict()),   # v6 (e): corte seco al globo, sin el desenrollado
 ix('Mira: de Madrid'): (('seq', [('3d', 'viaje', 0, 4), ('3d', 'viaje', 4, 8)]), dict()),
 ix('No es un error'): (('3d', 'despliegue_dib', 0, 0.2), dict()),                       # v6 (e): globo DIBUJADO → corte seco → mapa dibujado (misma tierra a los dos lados)
 ix('El que se equivoca'): (('3d', 'despliegue', 9.5, 10), dict(rot='TU MAPA', g=1)),
 ix('Su «recta»'): (('3d', 'regla', 0, 8), dict(cont=(0, 1831, '+{} km'), g=1)),
 ix('¿El culpable?'): (('mp4', C('movil_manos'), 2, 15), dict()),
 ix('Un mapa de 1569'): (('seq', [('img', P('mapa_1569.png'), ('foco', 0.5, 0.45, 1.0, 1.2)), ('img', P('mapa_1569.png'), ('foco', 0.32, 0.4, 1.7, 2.3))]), dict(rot='1569', g=1)),   # v9 (panel v8, 3): dos planos, ≤2 s cada uno
 ix('Al final sabrás'): (('seq', [('mp4', P('tamano_real_groenlandia.mp4'), 0, 7.5), ('3d', 'rutas', 0, 6)]), dict()),
 ix('Sale hacia el noreste'): (('3d', 'viaje', 0, 5), dict(caprot=(1, 'De Madrid a Tokio'), rot='ROZA ESTOCOLMO', rot_t=1.2)),   # v6 (b)(c): capítulo como rótulo, sin página; sin la aurora (muy oscura)
 ix('Sí: para ir a Japón'): (('seq', [('3d', 'viaje', 5, 7.5), ('nasa', 'escandinavia_modis', ('foco', 0.45, 0.75, 1.0, 1.45)), ('3d', 'viaje', 7.5, 10)]), dict(rot='POR SUECIA')),   # D-087 n.º 2: foto NASA real de Suecia de día (MODIS 2002)   # v6: fuera la foto ISS (era Bélgica de noche, oscura)
 ix('Desde ahí, la línea'): (('seq', [('3d', 'viaje', 10, 14), ('nasa', 'mar_blanco_arcangel', 'in'), ('mp4', C('tokio_skyline'), 18, 30)]), dict()),
 ix('En total, 10.794'): (('img', P('primer_fotograma.jpg'), ('foco', 0.5, 0.3, 1.0, 1.5)), dict(cont=(0, 10794, '{} km'))),
 ix('Ahora haz lo que'): (('mp4', P('regla_madrid_tokio.mp4'), 0, 6), dict()),          # v6 (d): la regla traza la recta (pieza_regla.py); fuera el mapa sepia
 ix('Esa línea recta del mapa'): (('seq', [('img', P('regla_fin.png'), ('foco', 0.10, 0.66, 1.0, 2.0)), ('3d', 'regla', 4, 8), ('img', P('regla_fin.png'), ('foco', 0.5, 0.72, 1.1, 1.5))]), dict(rot='RUMBO FIJO')),
 ix('Esa línea se queda'): (('3d', 'despliegue', 1.6, 2.1), dict(rot='MÁS AL SUR')),              # v7 (panel v6, 2): fuera del mapa plano, al globo con las dos líneas
 ix('Parece más corta'): (('3d', 'despliegue', 2.1, 2.4), dict(rot='¿MÁS CORTA?')),
 ix('Pero mide 12.625'): (('3d', 'despliegue', 9.5, 10), dict(cont=(10794, 12625, '{} km'), g=1)),   # «12.625 km» solo lo que dura su frase (≈1,5 s)
 ix('Son 1.831'): (('3d', 'despliegue_dib', 0.3, 0.9), dict(rot='+1.831 KM')),
 ix('Un 17 %'): (('3d', 'despliegue_dib', 0.9, 1.2), dict(rot='+17 %')),
 ix('Ojo: esto es geometría'): (('3d', 'circulo', 0, 4), dict(rot='GEOMETRÍA')),
 ix('Los vuelos reales'): (('mp4', C('despegue_atardecer'), 4, 41), dict(aviso='HOY, ESTOS VUELOS RODEAN RUSIA (DESDE 2022)')),   # Operaciones 28/12: sin voz nueva, solo en pantalla
 ix('¿Cómo puede ser'): (('seq', [('img', P('primer_fotograma.jpg'), ('foco', 0.5, 0.68, 1.3, 2.0)), ('3d', 'despliegue', 10, 10)]), dict(rot='¿?')),
 ix('Puedes comprobarlo en casa'): (('mp4', P('cine/p3_globo_hilo.mp4'), 0, 5.2), dict(cap=(2, 'El truco del hilo'))),   # D-087 n.º 3 (aprobado por Operaciones): globo real con el hilo
 ix('Pon un extremo en Madrid'): (('3d', 'circulo', 0, 5), dict(rec=1, rot='CRUZA EL CÍRCULO POLAR', rot_t=2.2)),   # v9: el cruce del círculo polar (la imagen de la miniatura)                 # v8 (panel v7, 2): el globo gira con el hilo tenso
 ix('Mira por dónde pasa'): (('3d', 'viaje', 0, 4), dict()),                             # v8: el hilo recorre su camino (sin fotogramas a medio desenrollar)
 ix('No va hacia el este'): (('3d', 'viaje', 4, 7), dict()),
 ix('Sube hacia el norte'): (('3d', 'viaje', 7, 14), dict()),
 ix('El hilo tenso'): (('3d', 'circulo', 4, 15), dict(rot='CÍRCULO MÁXIMO', rot_t=0.3)),      # v9: sigue el giro del 1:37 y el anillo empieza desde el primer segundo        # v7 (panel v6, 3): se dibuja el círculo máximo entero y luego el ecuador
 ix('Ese hilo es la línea recta'): (('3d', 'despliegue', 0, 1.5, ('foco', 0.5, 0.42, 1.0, 1.3)), dict()),   # v9 (panel v8, 1): la roja se dibuja y la cámara se acerca            # v8 (panel v7, 3): globo → corte seco → mapa
 ix('Y en un mapa plano sale'): (('3d', 'despliegue', 9.5, 10, ('foco', 0.5, 0.4, 1.0, 1.35)), dict(g=1)),
 ix('Prueba ahora otra cosa'): (('seq', [('3d', 'excepciones', 0, 1.6, ('foco', 0.5, 0.5, 1.0, 1.2)), ('3d', 'excepciones', 1.6, 3.1, ('foco', 0.45, 0.55, 1.15, 1.45))]), dict()),
 ix('O ponlo sobre'): (('3d', 'excepciones', 8, 8, ('foco', 0.52, 0.5, 1.0, 1.45)), dict(g=1)),
 ix('Y en esos dos casos'): (('mp4', P('regla_excepciones.mp4'), 0, 6), dict()),          # v7 (panel v6, 4): la regla se posa en el meridiano y en el ecuador
 ix('Guárdate ese detalle'): (('3d', 'excepciones', 8, 8), dict(rot='GUÁRDATELO', g=1)),
 ix('Es la pista que delata'): (('img', P('mapa_1569.png'), 'in'), dict(rot='1569')),
 ix('Y hay un sitio'): (('seq', [('3d', 'antipoda', 0, 4), ('mp4', C('tierra_nasa'), 8, 12), ('3d', 'antipoda', 4, 8)], [2, 1, 2]), dict(rot='ANTÍPODA')),   # v8: ya no arranca en negro; la Tierra nocturna real, solo 2 s en medio
 ix('Salgas hacia donde salgas'): (('seq', [('nasa', 'nueva_zelanda', 'out'), ('3d', 'antipoda', 3, 8)]), dict()),
 ix('Pero si el hilo'): (('img', P('primer_fotograma.jpg'), ('foco', 0.28, 0.4, 1.2, 1.8)), dict(rot='¿?')),
 ix('Porque ese mapa no solo'): (('img', P('proyeccion_mercator.png'), 'in'), dict()),
 ix('Mira Groenlandia'): (('seq', [('mp4', C('groenlandia_icebergs'), 5, 20), ('mp4', P('tamano_real_groenlandia.mp4'), 0, 1)]), dict(cap=(3, 'Lo que tu mapa esconde'))),
 ix('Mira África'): (('nasa', 'africa_apollo17', 'out'), dict()),
 ix('En este mapa, Groenlandia ocupa'): (('mp4', P('tamano_real_groenlandia.mp4'), 0, 1), dict(g=1)),
 ix('En la realidad, Groenlandia'): (('nasa', 'groenlandia_sur', 'in'), dict(rot='2,2 M km²')),
 ix('África, unos 30'): (('nasa', 'africa_apollo17', 'out'), dict(rot='30 M km²')),
 ix('Unas 14 veces'): (('mp4', P('tamano_real_groenlandia.mp4'), 1, 7.5), dict(rot='ÁFRICA = 13,8 × GROENLANDIA', g=1, fuente='29,9 y 2,17 millones de km² · áreas sobre el elipsoide WGS 84 · Natural Earth (cálculo propio, C7)')),
 ix('Para que te hagas una idea'): (('seq', [('nasa', 'africa_apollo17', 'in'), ('nasa', 'peninsula', 'in')], [1, 3]), dict(chip=[('EE. UU.', (127, 212, 255)), ('CHINA', (255, 212, 0)), ('INDIA', (60, 210, 120))], chip_fin=1.55, rot='+ UNAS 15 ESPAÑAS', rot_t=1.6)),   # v9 (panel v8, 4): EE. UU./China/India 1,5 s; lo propio del canal, antes y más rato   # v8: Groenlandia ya no 12 s quieta (C13)
 ix('Y aún sobra sitio'): (('nasa', 'peninsula', ('foco', 0.5, 0.5, 1.15, 1.35)), dict(rot='+ UNAS 15 ESPAÑAS')),
 ix('Con Rusia pasa'): (('seq', [('img', P('proyeccion_mercator.png'), 'der'), ('img', P('proyeccion_mercator.png'), 'in2')]), dict(rot='RUSIA ×2,5')),
 ix('En la realidad, Rusia'): (('seq', [('nasa', 'siberia', 'in'), ('img', P('proyeccion_peters.png'), 'izq')]), dict(rot='RUSIA ×0,57')),
 ix('Si coges Groenlandia'): (('mp4', P('tamano_real_groenlandia.mp4'), 0, 7.5), dict()),
 ix('España tampoco'): (('nasa', 'peninsula', 'in'), dict(rot='×1,72')),
 ix('¿Por qué el mapa infla'): (('3d', 'tissot', 0, 3), dict(rot='¿POR QUÉ?')),
 ix('Y este mapa no es solo'): (('seq', [('mp4', C('globo_clase'), 1, 17), ('mp4', C('movil_manos'), 2, 15), ('img', P('proyeccion_web.png'), 'in')]), dict(cap=(4, 'Lo llevas en el bolsillo'))),
 ix('Los mapas del móvil usan'): (('img', P('proyeccion_web.png'), 'out'), dict()),
 ix('Tan estirada'): (('img', P('proyeccion_web.png'), 'sube'), dict(rot='85°')),
 ix('Para ir de tu casa'): (('nasa', 'tokio_2', 'in'), dict()),
 ix('Las calles salen'): (('mp4', C('tokio_puente'), 4, 31), dict()),
 ix('Para mirar el mundo entero'): (('seq', [('nasa', 'europa_noche', 'in'), ('3d', 'despliegue', 8, 10)]), dict()),
 ix('Por eso, cuando ves'): (('seq', [('mp4', C('aeropuerto_siluetas'), 0, 7), ('img', P('pantallita.png'), ('foco', 0.515, 0.4, 1.0, 1.6))]), dict()),
 ix('Y es justo al revés'): (('3d', 'gancho', 7.5, 8), dict(g=1)),
 ix('La parte que de verdad'): (('seq', [('mp4', C('ventanilla_noche'), 2, 5), ('3d', 'rutas', 0, 12)], [1, 4]), dict(cap=(5, 'Depende de adónde vayas'))),   # v8: la ventanilla nocturna, 3 s
 ix('Madrid-Nueva York'): (('3d', 'rutas', 4, 12), dict(chip=[('Nueva York +170 km', (127, 212, 255))])),
 ix('Madrid-Los Ángeles'): (('3d', 'rutas', 6, 12), dict(chip=[('Los Ángeles +801 km', (255, 166, 77))])),
 ix('Madrid-Tokio, ya lo'): (('img', P('primer_fotograma.jpg'), ('foco', 0.85, 0.65, 1.2, 2.0)), dict(chip=[('Tokio +1.831 km', ROJO)])),
 ix('La sorpresa'): (('3d', 'rutas', 12, 12), dict(chip=[('Buenos Aires +13 km', VERDE)], g=1)),
 ix('Y Madrid-Tenerife'): (('nasa', 'peninsula', 'out'), dict(chip=[('Tenerife +1 km', VERDE)])),
 ix('Y si te está gustando'): (('mp4', C('ala_atardecer'), 0, 30), dict(rot='SUSCRÍBETE')),
 ix('Es gratis y'): (('mp4', P('tamano_real_groenlandia.mp4'), 0, 7.5), dict()),
 ix('Y ahora sí: ¿por qué'): (('seq', [('img', P('mapa_1569.png'), ('foco', 0.5, 0.5, 1.0, 1.2)), ('img', P('mapa_1569.png'), ('foco', 0.3, 0.38, 1.7, 2.2)), ('img', P('mapa_1569.png'), ('foco', 0.68, 0.6, 1.7, 2.2))]), dict(s=0.6)),   # D-087 n.º 4: el mapa REAL de 1569 en vez del stock genérico         # v7 (panel v6, 1): SIN sello «1569»: este mapa de stock no es el de Mercator
 ix('El culpable tiene'): (('img', P('mercator_1569.png'), 'in'), dict(cap=(6, 'El culpable: un mapa de 1569'))),
 ix('Ese año presentó'): (('img', P('mapa_1569.png'), 'in'), dict(rot='1569')),
 ix('Su título dice'): (('img', P('mercator_1569.png'), 'out'), dict(rot='PARA NAVEGANTES')),
 ix('Porque en el siglo XVI'): (('seq', [('img', P('mapa_1569.png'), ('foco', 0.4, 0.62, 1.8, 2.4)), ('img', P('mapa_1569.png'), ('foco', 0.62, 0.42, 1.8, 2.4)), ('img', P('mapa_1569.png'), ('foco', 0.22, 0.7, 1.8, 2.3))]), dict()),
 ix('Y la herramienta era la brújula'): (('mp4', C('brujula'), 2, 19), dict()),
 ix('En el mapa de Mercator, si sigues'): (('3d', 'regla', 0, 8), dict(rot='RUMBO FIJO')),
 ix('Así que el marino'): (('mp4', P('cine/p5_regla_rumbo.mp4'), 0, 6.4), dict(rec=1)),   # D-087 n.º 5b (aprobado con retoque, hecho): regla y lápiz trazan el rumbo · RECREACIÓN
 ix('Pero esa línea de rumbo'): (('seq', [('3d', 'despliegue', 9.5, 10), ('3d', 'despliegue', 1.6, 2.2)]), dict()),
 ix('Lo dice el manual'): (('seq', [('img', P('snyder_rumbo.png'), 'in'), ('img', P('snyder_rumbo.png'), 'in2')]), dict()),
 ix('¿Y cómo consiguió'): (('3d', 'tissot', 0, 4), dict()),
 ix('Cuanto más al norte, más'): (('3d', 'tissot', 4, 10), dict()),
 ix('Imagina el globo envuelto'): (('mp4', P('cine/p6_tubo.mp4'), 0, 5.9), dict()),   # D-087 n.º 6 (aprobado): tubo de papel en Blender, frase a frase
 ix('Ahora desenrolla el papel'): (('mp4', P('cine/p6_tubo.mp4'), 5.9, 7.6), dict()),
 ix('En el ecuador, todo encaja'): (('mp4', P('cine/p6_tubo.mp4'), 7.6, 9.7), dict(rot='ENCAJA')),
 ix('Pero arriba y abajo'): (('mp4', P('cine/p6_tubo.mp4'), 9.7, 14.5), dict(rot='ESTIRA')),
 ix('Un francés, Nicolas'): (('3d', 'tissot', 0, 10), dict()),
 ix('En el ecuador, el círculo'): (('3d', 'tissot', 10, 10), dict(chip=[('ecuador ×1,00', BL), ('Madrid ×1,31', AMA), ('Groenlandia ×3,24', (255, 166, 77)), ('cerca del polo ×5,76', ROJO)])),
 ix('Y los polos ni siquiera'): (('img', P('proyeccion_web.png'), 'out'), dict(rot='EN EL INFINITO')),
 ix('¿Te acuerdas del detalle'): (('seq', [('3d', 'excepciones', 0, 3.1), ('3d', 'excepciones', 8, 8, ('foco', 0.52, 0.5, 1.0, 1.45))]), dict(rot='EL DETALLE', g=1)),
 ix('Por eso el viaje a Buenos'): (('3d', 'rutas', 12, 12), dict(chip=[('Buenos Aires +13 km', VERDE)])),
 ix('Cuanto más te alejas'): (('seq', [('img', P('primer_fotograma.jpg'), ('foco', 0.5, 0.25, 1.1, 1.7)), ('3d', 'rutas', 12, 12)]), dict()),
 ix('Entonces, ¿por qué no'): (('mp4', P('cine/p7_naranja.mp4'), 0, 1.5), dict(cap=(7, '¿Existe un mapa perfecto?'))),   # D-087 n.º 7 (retocado): naranja real en Blender
 ix('Intenta aplanar'): (('mp4', P('cine/p7_naranja.mp4'), 1.5, 8.1), dict(etq=('NO ENCAJA', 4.8, 0.5, 0.82))),
 ix('Con la Tierra pasa'): (('mp4', P('cine/p7_naranja.mp4'), 8.1, 14.0), dict()),
 ix('Cada mapa elige'): (('img', P('proyeccion_mercator.png'), 'in'), dict()),
 ix('Mercator conserva'): (('img', P('proyeccion_mercator.png'), 'in2'), dict(rot='SACRIFICA: TAMAÑOS')),
 ix('Hay mapas que conservan'): (('3d', 'peters', 0, 8), dict(rot='SACRIFICA: FORMAS')),
 ix('El más famoso lo propuso'): (('3d', 'peters', 8, 8), dict(rot='PETERS · 1967')),
 ix('Pero era casi igual'): (('img', P('proyeccion_peters.png'), 'out'), dict(rot='1855 · 1910')),
 ix('En él, África'): (('img', P('proyeccion_peters.png'), 'in2'), dict(rot='TAMAÑO REAL')),
 ix('Pero los continentes'): (('img', P('proyeccion_peters.png'), 'sube'), dict(rot='COMO CHICLE')),
 ix('Y hay uno, el gnomónico'): (('img', P('proyeccion_gnomonica.png'), 'in'), dict(g=1)),
 ix('Pero no puede enseñar'): (('img', P('proyeccion_gnomonica.png'), 'out'), dict(rot='NI MEDIO MUNDO')),
 ix('La única forma de ver'): (('nasa', 'africa_apollo17', 'in'), dict()),
 ix('Bueno, casi'): (('3d', 'elipsoide', 0, 8), dict(exag=1)),
 ix('Pero para entender'): (('mp4', P('cine/p7_naranja.mp4'), 11.5, 14.0), dict()),
 ix('Así que la próxima vez'): (('seq', [('mp4', C('ventanilla'), 6, 16), ('img', P('pantallita.png'), 'in')]), dict()),
 ix('No es un rodeo'): (('seq', [('mp4', C('ala_nubes'), 30, 60), ('3d', 'gancho', 7.5, 8)]), dict()),
 ix('Te pregunto'): (('mp4', P('tamano_real_groenlandia.mp4'), 0, 7.5), dict(rot='¿Y TÚ?')),
 ix('Te leo en los comentarios'): (('mp4', C('despegue_atardecer'), 20, 41), dict()),
 ix('Él mismo lo escribió'): (('img', P('mapa_1569.png'), ('foco', 0.5, 0.3, 1.0, 1.3)), dict()),
 ix('Mercator estiró cada latitud'): (('img', P('proyeccion_mercator.png'), 'sube'), dict()),
 ix('A la altura de Helsinki'): (('3d', 'paralelos', 0, 4), dict(rot='UNOS 20.000 KM', fuente='Paralelo de Helsinki (60,17° N): 19.985 km · ecuador: 40.075 km · WGS 84 (cálculo propio, C18)')),
 ix('En el mapa, las dos rayas'): (('3d', 'paralelos', 4, 9), dict(rot='= MISMA RAYA')),
 ix('Por eso la línea más corta sube'): (('seq', [('3d', 'gancho', 0.5, 2.6), ('3d', 'circulo', 0, 4)]), dict(rot='UN ATAJO', g=1)),
 ix('El mapa lo dibuja igual de ancho'): (('img', P('primer_fotograma.jpg'), ('foco', 0.5, 0.3, 1.0, 1.4)), dict()),
 ix('Y por eso Groenlandia se infla'): (('seq', [('mp4', C('groenlandia_fiordo'), 0, 15), ('mp4', P('tamano_real_groenlandia.mp4'), 0, 7.5)]), dict(rot='×10')),
 ix('¿Y el 1,72 de España?'): (('nasa', 'peninsula', 'in'), dict(rot='×1,72')),
 ix('Más largo de lo que mides tú'): (('img', P('mapa_1569.png'), ('foco', 0.3, 0.5, 1.05, 1.3)), dict(rot='UNOS 2 METROS')),
 ix('Lo mismo que hiciste tú'): (('3d', 'regla', 0, 8), dict()),
}
SILENCIOS_TRAS = {ix('El que se equivoca'): 0.5, ix('Son 1.831'): 0.6, ix('En este mapa, Groenlandia ocupa'): 0.8, ix('Porque no existe'): 1.0}
LOGO_TRAS = ix('Al final sabrás'); LOGO_ESQ = True   # v6 (b): el logo va 0,8 s en la esquina sobre el globo (caprot), no en página propia

# ---------------- línea de tiempo ----------------
TJ = os.path.join(VID, 'AUDIO', 'tiempos.json'); VOZT = json.load(open(TJ)) if os.path.exists(TJ) else {}
def linea():
    t = 0.0; seg = []; extras = []
    for i, (b, s) in enumerate(FR):
        vis, op = PLANOS.get(i, (None, {}))
        if op.get('cap'): extras.append(('cap', t, t + 2.6, op['cap'])); t += 2.6
        if op.get('caprot'): extras.append(('cap', t, t, op['caprot'])); extras.append(('logoesq', t, t + 0.8, None))   # v6 (b): sin página ni pausa
        t += op.get('s', 0)
        d = (VOZT[str(i)][2] - VOZT[str(i)][1] + 0.12) if str(i) in VOZT else len(s.split()) * 60 / WPM + PAUSA
        seg.append([t, t + d, i]); t += d
        t += SILENCIOS_TRAS.get(i, 0)
        if i == LOGO_TRAS and not LOGO_ESQ: extras.append(('logo', t, t + 1.5, None)); t += 1.5
    return seg, extras, t + 18.0
SEG, EXTRAS, TOTAL = linea()
# plano vigente por frase
VIGENTE = {}; ult = (('color', (5, 8, 18)), {}); INI = {}
for t0, t1, i in SEG:
    if i in PLANOS: ult = PLANOS[i]; INI[i] = t0
    VIGENTE[i] = ult
# inicio y fin de cada plano (dura hasta que empieza el siguiente)
TRAMOS = []
for t0, t1, i in SEG:
    if i in PLANOS or not TRAMOS: TRAMOS.append([t0, t1, i, PLANOS.get(i, VIGENTE[i])])
    else: TRAMOS[-1][1] = t1
for k in range(len(TRAMOS) - 1): TRAMOS[k][1] = max(TRAMOS[k][1], TRAMOS[k + 1][0] - 0.0)

# ---------------- fuentes de imagen ----------------
_CI = {}
def foto(ruta, esc=1.18):
    if ruta not in _CI:
        im = Image.open(ruta).convert('RGB'); _CI[ruta] = ImageOps.fit(im, (int(W * esc), int(H * esc)), Image.LANCZOS)
        if len(_CI) > 24: _CI.pop(next(iter(_CI)))
    return _CI[ruta]
def kb(ruta, u, mov):
    pieza = ruta.startswith(PZ) and not isinstance(mov, tuple); im = foto(ruta, 1.0 if ruta.startswith(PZ) else 1.18); bw, bh = im.size; e = lambda x: x * x * (3 - 2 * x); u = e(min(max(u, 0), 1))
    z = {'in': 1 + 0.15 * u, 'in2': 1.05 + 0.14 * u, 'out': 1.16 - 0.15 * u}.get(mov, 1.08)
    if pieza: z = 1 + (z - 1) * 0.45                                 # piezas propias: movimiento suave, sin cortar sus títulos (v10: 0,2 → 0,45, para no quedar quietas)
    cw, ch = W * (bw / W) / z, H * (bh / H) / z
    cx, cy = bw / 2, bh / 2
    if mov == 'izq': cx = bw / 2 + (bw - cw) / 2 * (1 - 2 * u)
    if mov == 'der': cx = bw / 2 - (bw - cw) / 2 * (1 - 2 * u)
    if mov == 'sube': cy = bh / 2 + (bh - ch) / 2 * (1 - 2 * u)
    if isinstance(mov, tuple) and mov[0] == 'foco':                   # ('foco', fx, fy, z0, z1): acercamiento a un punto (fracción del ancho/alto)
        _, fx, fy, z0, z1 = mov; z = z0 + (z1 - z0) * u; cw, ch = bw / z, bh / z
        cx = min(max(fx * bw, cw / 2), bw - cw / 2); cy = min(max(fy * bh, ch / 2), bh - ch / 2)
    return im.transform((W, H), Image.EXTENT, (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), Image.BILINEAR)
# ---------------- acabado (Operaciones 28/12): LUT de Jager Explica al 0,80 SOLO sobre material real (fotos NASA y clips de stock),
# nunca sobre el gráfico (3D, piezas, insertos, rótulos). Sin grano ni viñeta (ESTILO). Herramienta: ESTUDIO/herramientas/acabado/luts.py
ACABADO = os.environ.get('ACABADO', '1') == '1'; LUT_I = 0.80; _LUT = []
def acabado(im):
    if not ACABADO: return im
    if not _LUT:
        cache = os.path.join(AQUI, '.lut_explica_080.npy')               # tabla completa 256³ (se calcula una vez, ~15 s; no va al repo)
        if os.path.exists(cache): _LUT.append(np.load(cache))
        else:
            sys.path.insert(0, '/home/user/Estudio-youtube/ESTUDIO/herramientas/acabado'); import luts as _L
            v = np.arange(256, dtype=np.uint8); r, g, b = np.meshgrid(v, v, v, indexing='ij')
            rej = np.stack([r, g, b], -1).reshape(-1, 1, 3); out = np.concatenate([_L.aplicar_a_imagen(rej[k:k + 2 ** 21], 'jager-explica', LUT_I) for k in range(0, len(rej), 2 ** 21)])
            _LUT.append(out.reshape(256, 256, 256, 3)); np.save(cache, _LUT[0])
    a = np.asarray(im.convert('RGB')); return Image.fromarray(_LUT[0][a[..., 0], a[..., 1], a[..., 2]])
_CAPA = {}
def nasa(clave, u, mov):
    base = acabado(kb(os.path.join(NASA, clave + '.jpg'), u, mov)).convert('RGBA')    # la LUT va a la foto, ANTES del inserto gráfico
    f = os.path.join(PZ, 'insertos', f'inserto_{clave}.png')
    if f not in _CAPA: _CAPA[f] = Image.open(f).convert('RGBA')
    base.alpha_composite(_CAPA[f]); return base.convert('RGB')
_N3D = {}
def tres_d(esc, ts):
    d = os.path.join(FOT3D, 'avi4_' + esc)
    if esc not in _N3D: _N3D[esc] = len(glob.glob(os.path.join(d, '*.jpg')))
    n = _N3D[esc]
    if n == 0: return Image.new('RGB', (W, H), (40, 10, 10))
    k = min(n - 1, max(0, int(round(ts * 25))))
    return Image.open(os.path.join(d, '%05d.jpg' % k)).convert('RGB')
class Video:
    def __init__(s): s.ruta = None; s.p = None; s.k = -1; s.ult = None
    def fot(s, ruta, ts, fps=30):
        k = int(ts * fps)
        if ruta != s.ruta or k < s.k:
            if s.p: s.p.kill()
            s.p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', ruta, '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
            s.ruta, s.k, s.ult = ruta, -1, None
        while s.k < k:
            b = s.p.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            s.ult = Image.frombytes('RGB', (W, H), b); s.k += 1
        return s.ult or Image.new('RGB', (W, H))
VID_ = Video()

def visual(v, tt, dur):
    """tt: segundos desde el inicio del plano; dur: duración del plano."""
    u = tt / max(dur, 1e-3)
    if v[0] == 'seq':                                                 # ('seq', [v…], [pesos]) opcional: reparto desigual
        pes = v[2] if len(v) > 2 else [1] * len(v[1]); tot = sum(pes); acc = 0.0
        for k, (vk, pk) in enumerate(zip(v[1], pes)):
            dk = dur * pk / tot
            if tt < acc + dk or k == len(v[1]) - 1: return visual(vk, tt - acc, dk)
            acc += dk
    if v[0] == 'img': return kb(v[1], u, v[2])
    if v[0] == 'nasa': return nasa(v[1], u, v[2])
    if v[0] in ('3d', 'mp4'):
        a, b = (v[2], v[3]); L = b - a
        ts = a + (tt if dur >= L else tt * L / dur)                     # velocidad real y se congela al final; si el plano es más corto, se acelera
        quieto = max(0.0, (a + tt) - b) if dur >= L else 0.0             # v10: segundos que el plano lleva congelado en su último fotograma
        ts = min(ts, b)
        if len(v) <= 4 and (quieto > 0 or (dur > 2.5 and (v[0] == '3d' or '/MATERIAL/clips/' in v[1]))):   # v10: «respiración» — empuje lento continuo (1,6 %/s, máx. 30 %) para que ningún plano quede quieto > 2,5 s
            src = tres_d(v[1], ts) if v[0] == '3d' else VID_.fot(v[1], ts)
            if v[0] == 'mp4' and '/MATERIAL/clips/' in v[1]: src = acabado(src)
            z = 1 + min(0.3, 0.016 * tt); cw, ch = W / z, H / z
            return src.transform((W, H), Image.EXTENT, ((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2), Image.BILINEAR)
        if v[0] == '3d':
            im3 = tres_d(v[1], ts)
            if len(v) > 4 and v[4][0] == 'foco':                         # ('3d', esc, t0, t1, ('foco', fx, fy, z0, z1)): acercamiento sobre un fotograma fijo
                _, fx, fy, z0, z1 = v[4]; e_ = min(1, u); z = z0 + (z1 - z0) * e_ * e_ * (3 - 2 * e_); cw, ch = W / z, H / z
                cx = min(max(fx * W, cw / 2), W - cw / 2); cy = min(max(fy * H, ch / 2), H - ch / 2)
                im3 = im3.transform((W, H), Image.EXTENT, (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), Image.BILINEAR)
            return im3
        f_ = VID_.fot(v[1], ts)
        return acabado(f_) if '/MATERIAL/clips/' in v[1] else f_        # solo stock real; las piezas propias (mp4 de PIEZAS) no
    if v[0] == 'color': return Image.new('RGB', (W, H), v[1])
    raise ValueError(v)

# ---------------- rótulos ----------------
def chip(d, s, x, y, tam, fondo, col=NEG, pop=1.0):
    f = FB(int(tam * (0.85 + 0.15 * pop))); w = d.textlength(s, font=f)
    d.rounded_rectangle((x, y, x + w + 56, y + tam * 1.35), 20, fill=fondo + (int(240 * pop),)); d.text((x + 28, y + tam * 0.12), s, font=f, fill=col + (int(255 * pop),))
def texto_c(d, s, y, tam, col=BL):
    f = FB(tam); w = d.textlength(s, font=f); d.text(((W - w) / 2, y), s, font=f, fill=col, stroke_width=max(4, tam // 12), stroke_fill=NEG)
_LG = {}
def logo(im, kk, esc, cx, cy, alfa=1.0):
    kk = max(0, min(29, int(kk))); c = (kk, round(esc, 3))
    if c not in _LG:
        L = Image.open(os.path.join(LOGO, '%05d.png' % kk)).convert('RGBA'); _LG[c] = L if esc == 1 else L.resize((int(L.width * esc), int(L.height * esc)), Image.LANCZOS)
    L = _LG[c]
    if alfa < 1: L = L.copy(); L.putalpha(L.getchannel('A').point(lambda a: int(a * alfa)))
    im.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))

ANIMATICA = False
_cap_ctx = {}; _PREV = {}
def pasar_pagina(pag, a, b, t, d_=0.45):
    """La página del capítulo entra desde la derecha tapando el plano anterior y sale hacia la izquierda destapando el siguiente,
    con la sombra del borde de la hoja (transición del ESTILO: «pasar página»; nunca whip)."""
    ts, tr = t - a, b - t
    if ts >= d_ and tr >= d_: return pag.convert('RGB')
    entra = ts < d_; u = (ts if entra else tr) / d_; u = u * u * (3 - 2 * u)
    clave = round(a - 0.04, 2) if entra else round(b + 0.04, 2)
    if clave not in _PREV:
        _PREV.clear(); _PREV[clave] = frame(clave).convert('RGBA')
    base = _PREV[clave].copy(); x = int(W * (1 - u)) if entra else int(-W * (1 - u))
    sombra = Image.new('RGBA', (60, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sombra)
    for k in range(60): ds.line([(k, 0), (k, H)], fill=(0, 0, 0, int(90 * (1 - k / 60))))
    base.alpha_composite(pag, (x, 0))
    if entra: base.alpha_composite(sombra.transpose(Image.FLIP_LEFT_RIGHT), (max(0, x - 60), 0))
    else: base.alpha_composite(sombra, (min(W - 60, x + W), 0))
    return base.convert('RGB')
def regla(im, t):
    """Regla graduada arriba (ESTILO): una marca por capítulo y el subrayador amarillo avanzando con el vídeo."""
    caps = [(a, dato) for tipo, a, b, dato in EXTRAS if tipo == 'cap']
    if not caps or t < caps[0][0] or t >= TOTAL - 18: return
    t0, t1 = caps[0][0], TOTAL - 18; d = ImageDraw.Draw(im); y0 = 14; x0, x1 = 60, W - 60
    d.rectangle((x0, y0, x1, y0 + 26), fill=(246, 241, 228, 225))
    d.rectangle((x0, y0 + 4, x0 + (x1 - x0) * (t - t0) / (t1 - t0), y0 + 22), fill=(255, 212, 0, 235))
    for k in range(0, 101): xx = x0 + (x1 - x0) * k / 100; d.line([(xx, y0), (xx, y0 + (12 if k % 10 == 0 else 6))], fill=(31, 75, 255, 180), width=2)
    for a_, dato in caps:
        xx = x0 + (x1 - x0) * (a_ - t0) / (t1 - t0); d.line([(xx, y0), (xx, y0 + 26)], fill=(255, 90, 78, 255), width=3)
POSTITS = [(ix('Apuesta antes de verlo'), ix('La sorpresa'), '¿Cuál engaña\nmenos?'), (ix('Un mapa de 1569'), ix('El culpable tiene'), '¿Por qué\nen 1569?'), (ix('Guárdate ese detalle'), ix('¿Te acuerdas del detalle'), 'Ecuador y\nmeridiano')]
PIEZA_TXT = ('mercator_1569', 'snyder', 'proyeccion_', 'mapa_1569')
def tapa_pieza(t):
    k = max([n for n, tr in enumerate(TRAMOS) if tr[0] <= t] or [0]); t0, t1, i, (v, op) = TRAMOS[k]; vv = vv_actual(v, t - t0, t1 - t0)
    return vv[0] == 'nasa' or (vv[0] == 'mp4' and ('/MATERIAL/clips/' in vv[1] or '/PIEZAS/cine/' in vv[1])) or (vv[0] == 'img' and os.path.basename(vv[1]).startswith(PIEZA_TXT))   # v9: tampoco sobre el stock (ventanilla nocturna)   # v8: tampoco sobre el minimapa de las fotos NASA
def postits(im, t):
    if tapa_pieza(t): return                                              # v6 (f): no tapan piezas con texto propio (ficha de Mercator, Snyder…)
    d = ImageDraw.Draw(im)
    for q, (a_, b_, txt) in enumerate(POSTITS):
        ta = next(x for x, y, i in SEG if i == a_); tb = next(x for x, y, i in SEG if i == b_)
        if not (ta <= t <= tb + 0.8): continue
        caps_ = [b_c for tipo, a_c, b_c, _ in EXTRAS if tipo == 'cap' and ta < a_c < tb and b_c > a_c]
        # discreto: se ve al abrirse (3 s), un momento tras cada capítulo (2,5 s) y al responderse; el resto del tiempo, no tapa la imagen
        if not (t <= ta + 3 or t >= tb - 0.6 or any(c_ <= t <= c_ + 2.5 for c_ in caps_)): continue
        caida = max(0, t - tb) / 0.8; x0, y0 = W - 300, 300 + q * 250 + int(700 * caida ** 2)
        if x0 > W or y0 > H: continue
        pz = Image.new('RGBA', (230, 210), (255, 232, 90, 245)); dz = ImageDraw.Draw(pz); dz.rectangle((0, 0, 230, 26), fill=(240, 210, 60, 255))
        dz.multiline_text((18, 40), txt, font=FC(54), fill=TINTA + (255,), spacing=0)
        pz = pz.rotate(-4 + 3 * q + 40 * caida, expand=True, resample=Image.BICUBIC); im.alpha_composite(pz, (x0, y0))
def vv_actual(v, tt, dur):
    if v[0] != 'seq': return v
    pes = v[2] if len(v) > 2 else [1] * len(v[1]); tot = sum(pes); acc = 0.0
    for vk, pk in zip(v[1], pes):
        acc += dur * pk / tot
        if tt < acc: return vk
    return v[1][-1]
def frame(t):
    # pantalla final
    if t >= TOTAL - 18:
        u = (t - (TOTAL - 18)) / 18; im = ImageEnhance.Brightness(VID_.fot(C('ala_nubes'), 10 + 18 * u)).enhance(0.55).convert('RGBA')
        logo(im, min(29, (t - (TOTAL - 18)) * 25), 0.55, W / 2, H / 2 - 60); d = ImageDraw.Draw(im); texto_c(d, 'SIGUIENTE EXPERIMENTO', 800, 72, AMA)
        if t >= TOTAL - 4.5:
            im.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 190))); d = ImageDraw.Draw(im); texto_c(d, 'CRÉDITOS', 260, 56, AMA)
            for q, l in enumerate(['Fotos: NASA (dominio público) · globo: NASA Blue Marble', 'Mapas: Natural Earth (dominio público) · cálculos propios con pyproj (WGS 84)',
                                   'Manual de proyecciones: J. P. Snyder, USGS (1987), dominio público', 'Mapa de Mercator de 1569: dominio público, Wikimedia Commons · vídeos: Pixabay', 'Animación 3D, música y sonido: propios', 'Lista completa en la descripción']):
                texto_c(d, l, 380 + q * 70, 34)
        return im.convert('RGB')
    for tipo, a, b, dato in EXTRAS:
        if a <= t < b and tipo != 'logoesq':
            if tipo == 'logo':
                im = pagina_cuaderno().copy(); logo(im, (t - a) * 25, 0.8, W / 2, H / 2, min(1, (b - t) / 0.15)); return im.convert('RGB')   # logo sobre la página del cuaderno
            ts = t - a; im = pagina_cuaderno().copy(); d = ImageDraw.Draw(im)      # capítulo = página del cuaderno (ESTILO: «cuaderno de laboratorio»)
            _cap_ctx.update(a=a, b=b, t=t)
            logo(im, ts / 0.7 * 29, 0.30, W - 210, 190, min(1, (b - t) / 0.3)); d = ImageDraw.Draw(im)
            al = min(1, max(0, ts - 0.35) / 0.3)
            if al > 0:
                d.text((260, 330), f'Capítulo {dato[0]}', font=FC(80), fill=TINTA + (int(255 * al),))
                f = FB(118); s_ = dato[1].upper(); w = d.textlength(s_, font=f)
                while w > W - 420: f = FB(f.size - 8); w = d.textlength(s_, font=f)
                k_ = min(1, max(0, ts - 0.55) / 0.5)                               # el subrayador pasa por debajo del título
                d.rectangle((250, 560, 250 + (w + 30) * k_, 610), fill=(255, 212, 0, 230))
                d.text((260, 470), s_, font=f, fill=(25, 25, 30, int(255 * al)))
            return pasar_pagina(im, a, b, t)
    k = max([n for n, tr in enumerate(TRAMOS) if tr[0] <= t] or [0]); t0, t1, i, (v, op) = TRAMOS[k]
    im = visual(v, t - t0, t1 - t0).convert('RGBA'); d = ImageDraw.Draw(im); tt = t - t0; pop = min(1, tt / 0.25)
    if op.get('rot') and tt >= op.get('rot_t', 0):
        vv = v[1][min(len(v[1]) - 1, int((t - t0) / max(t1 - t0, 1e-3) * len(v[1])))] if v[0] == 'seq' else v
        der = vv[0] == 'nasa' or (vv[0] == 'img' and os.path.basename(vv[1]).startswith(('proyeccion_', 'snyder')))
        x = W - 70 - FB(80).getlength(op['rot']) - 56 if der else 70
        chip(d, op['rot'], int(x), 76, 80, AMA, NEG, pop)
    if op.get('cont'):
        a, b, fmt = op['cont']; v_ = a + (b - a) * min(1, tt / 1.2); s = fmt.format(f'{int(round(v_)):,}'.replace(',', '.'))
        f = FB(150); w = d.textlength(s, font=f); d.text(((W - w) / 2, H - 300), s, font=f, fill=AMA, stroke_width=10, stroke_fill=NEG)
    for q, (s, col) in enumerate(op.get('chip', []) if tt < op.get('chip_fin', 1e9) else []):
        if tt > 0.25 * q: chip(d, s, W - 760, (240 if v[0] == 'nasa' else 120) + q * 120, 64, col, NEG, min(1, (tt - 0.25 * q) / 0.25))   # bajo la etiqueta de las fotos NASA
    if op.get('etq'):
        s, tr, x, y = op['etq']
        if tr <= tt <= tr + 2.0: chip(d, s, int(W * x) - 200, int(H * y), 72, ROJO, BL)
    if op.get('aviso'):
        f = FB(58); w = d.textlength(op['aviso'], font=f); x = (W - w) / 2 - 36
        d.rounded_rectangle((x, H - 230, x + w + 72, H - 140), 22, fill=(235, 50, 50, int(235 * pop))); d.text((x + 36, H - 222), op['aviso'], font=f, fill=(255, 255, 255, int(255 * pop)))
    if op.get('fuente'): d.text((72, H - 70), 'Fuente: ' + op['fuente'], font=FB(30), fill=(255, 255, 255, 235), stroke_width=4, stroke_fill=NEG)
    if op.get('rec') or (v[0] == 'seq' and 'pantallita' in str(vv_actual(v, t - t0, t1 - t0))) or 'pantallita' in str(v if v[0] != 'seq' else ''): d.text((40, H - 60), 'RECREACIÓN', font=FB(30), fill=(255, 255, 255, 200), stroke_width=3, stroke_fill=NEG)
    if op.get('exag'):
        chip(d, 'EXAGERADO', 70, 70, 72, ROJO, BL); d.text((80, H - 200), 'Real: 6.378 km al ecuador · 6.357 km al polo', font=FB(48), fill=BL, stroke_width=5, stroke_fill=NEG)
    for tipo, a, b, dato in EXTRAS:
        if tipo == 'cap' and a == b and a <= t <= a + 2.8:                 # v6 (b): «Capítulo N» como rótulo de cuaderno sobre el plano
            u_ = min(1, (t - a) / 0.3, (a + 2.8 - t) / 0.3); y_ = H - 330
            f = FB(64); s_ = dato[1].upper(); w_ = d.textlength(s_, font=f)
            d.rounded_rectangle((50, y_, 50 + max(w_, 300) + 70, y_ + 170), 18, fill=CREMA + (int(240 * u_),))
            d.text((85, y_ + 8), f'Capítulo {dato[0]}', font=FC(62), fill=TINTA + (int(255 * u_),))
            d.rectangle((80, y_ + 128, 80 + (w_ + 10) * min(1, max(0, t - a - 0.3) / 0.5), y_ + 150), fill=(255, 212, 0, int(230 * u_)))
            d.text((85, y_ + 78), s_, font=f, fill=(25, 25, 30, int(255 * u_)))
        if tipo == 'logoesq' and a <= t < b: logo(im, (t - a) / 0.8 * 29, 0.30, W - 190, 170, min(1, (b - t) / 0.15))
    postits(im, t); regla(im, t); d = ImageDraw.Draw(im)
    if ANIMATICA:                                                # texto guía: SOLO en la animática (D-064: el final va sin subtítulos grabados)
        s = FR[i][1]; f = FB(38); d.rectangle((0, H - 120, W, H), fill=(0, 0, 0, 170)); d.text((30, H - 105), f'GUÍA {i}: ' + (s if len(s) < 95 else s[:92] + '…'), font=f, fill=(255, 255, 255))
    return im.convert('RGB')

# ---------------- audio guía (música + sonido en los cortes; sin voz) ----------------
def audio(ruta):
    import musica_alegre as MA
    n = int(TOTAL * SR); mus = np.zeros(n); caps = [0.0] + [a for tipo, a, b, _ in EXTRAS if tipo == 'cap'] + [TOTAL - 18, TOTAL]
    temas = ['gancho', 'cap1', 'cap2', 'cap3', 'cap4', 'cap5', 'cap6', 'cap7', 'cierre']
    for q, (a, b) in enumerate(zip(caps, caps[1:])):
        bpm, tono, suave = MA.TEMAS[temas[min(q, len(temas) - 1)]]; m = MA.musica_alegre(b - a, q, bpm, tono, suave)
        m = np.interp(np.arange(int((b - a) * SR)) / SR, np.arange(len(m)) / MA.SR, m)
        i0 = int(a * SR); mus[i0:i0 + len(m)] += m[:n - i0] * 0.35
    for t0, t1, i in SEG:                                         # silencios de la fase 4
        if i in SILENCIOS_TRAS: a, b = int(t1 * SR), int((t1 + SILENCIOS_TRAS[i]) * SR); mus[a:b] *= 0.05
    def pop(f0):                                                  # «pop» sintético propio (no del banco)
        x = np.arange(int(0.09 * SR)) / SR; return 0.5 * np.sin(2 * np.pi * (f0 + 900 * x) * x) * np.exp(-x * 45)
    sfx = np.zeros(n); cortes = sorted({round(tr[0], 3) for tr in TRAMOS} | {round(tr[0] + (tr[1] - tr[0]) * k / len(tr[3][0][1]), 3) for tr in TRAMOS if tr[3][0][0] == 'seq' for k in range(len(tr[3][0][1]))})
    for c in cortes:
        p = pop(520 if c < 30 else 420) * (1 if c < 30 else 0.5); i0 = int(c * SR); sfx[i0:i0 + len(p)] += p[:max(0, n - i0)]
    def flac(nombre):
        r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', os.path.join(SFXB, nombre), '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
        return np.frombuffer(r, np.float32).astype(float)
    wh = [flac('whoosh/whoosh_aire_0%d.flac' % k) for k in (1, 2, 3, 4)]
    for q, (tipo, a, b, _) in enumerate(EXTRAS):
        if tipo == 'logoesq': continue
        w_ = wh[q % 4] * 0.6; i0 = int(a * SR); sfx[i0:i0 + len(w_)] += w_[:max(0, n - i0)]
    x = mus + sfx; x = x / max(1e-6, np.abs(x).max()) * 0.85
    pcm = (x * 32767).astype(np.int16)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', ruta], input=pcm.tobytes(), check=True)

def render(salida, fps, conaudio=True):
    mudo = salida.replace('.mp4', '_mudo.mp4')
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
                           '-vf', 'format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', mudo], stdin=subprocess.PIPE)
    n = int(TOTAL * fps)
    for k in range(n):
        pr.stdin.write(frame(k / fps).tobytes())
        if k % (fps * 30) == 0: print(f'{k / fps:.0f} s de {TOTAL:.0f}', flush=True)
    pr.stdin.close(); pr.wait()
    if conaudio:
        wav = salida.replace('.mp4', '.wav'); audio(wav)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', mudo, '-i', wav, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', salida], check=True)
    print('ok', salida)

def real_pct():
    # estricto: fotos NASA, clips reales, documento de Snyder y retrato real de Mercator; ampliado: + globo 3D con la foto NASA Blue Marble
    est = amp = 0.0
    for t0, t1, i, (v, op) in TRAMOS:
        partes = v[1] if v[0] == 'seq' else [v]; d = (t1 - t0) / len(partes)
        for p_ in partes:
            real = p_[0] == 'nasa' or (p_[0] == 'mp4' and '/MATERIAL/clips/' in p_[1]) or (p_[0] == 'img' and os.path.basename(p_[1]).startswith(('snyder', 'mercator_1569', 'mapa_1569')))
            globo = p_[0] == '3d' and p_[1] in ('gancho', 'despliegue', 'regla', 'viaje', 'excepciones', 'antipoda', 'rutas', 'tissot', 'tubo', 'elipsoide')
            est += d * real; amp += d * (real or globo)
    tot = TOTAL - 18 - sum(b - a for _, a, b, _ in EXTRAS); return 100 * est / tot, 100 * amp / tot
def tabla():
    print(f'frases {len(FR)} · planos {len(PLANOS)} · total {int(TOTAL // 60)}:{TOTAL % 60:04.1f} · voz {"REAL" if VOZT else "GUÍA (160 ppm)"}')
    pay = next(t0 for t0, t1, i in SEG if FR[i][1].startswith('El culpable')); print(f'D-073: explicación en {int(pay // 60)}:{pay % 60:04.1f} = {100 * pay / (TOTAL - 18):.1f} % (sin pantalla final)')
    largos = [(t1 - t0, FR[i][1][:40]) for t0, t1, i, (v, op) in TRAMOS if v[0] in ('img', 'nasa') and t1 - t0 > 6]
    print('planos fijos de más de 6 s (revisar):', len(largos)); [print(f'  {d:.1f} s · {s}') for d, s in largos]
    hook = [tr for tr in TRAMOS if tr[0] < 30]; cort = sorted({tr[0] for tr in hook} | {tr[0] + (tr[1] - tr[0]) * k / len(tr[3][0][1]) for tr in hook if tr[3][0][0] == 'seq' for k in range(len(tr[3][0][1]))})
    gaps = [b - a for a, b in zip(cort, cort[1:] + [30])]; print(f'0-30 s: {len(cort)} cortes · hueco máximo {max(gaps):.1f} s')
    falta = sorted({v[1] for _, _, _, (v, _) in TRAMOS for v in ([v] if v[0] != 'seq' else v[1]) if v[0] == '3d' and not glob.glob(os.path.join(FOT3D, 'avi4_' + v[1], '*.jpg'))})
    print('escenas 3D sin renderizar:', falta or 'ninguna')
    e, a = real_pct(); print(f'material real: {e:.1f} % estricto (fotos NASA, clips reales, documentos) · {a:.1f} % contando el globo 3D con la foto NASA')

if __name__ == '__main__':
    modo = sys.argv[1] if len(sys.argv) > 1 else 'tabla'
    if modo == 'tabla': tabla()
    elif modo == 'animatica': ANIMATICA = True; render(os.path.join(SAL, 'ANIMATICA_GUIA.mp4'), int(sys.argv[2]) if len(sys.argv) > 2 else 12)
    elif modo == 'final': render(os.path.join(SAL, 'AVIONES_FINAL_SIN_SUBS.mp4'), 25)
    elif modo == 'fotos':
        ANIMATICA = '--guia' in sys.argv; os.makedirs(os.path.join(SAL, 'fotos'), exist_ok=True)
        for a in sys.argv[2:]:
            if a.startswith('--'): continue
            frame(float(a)).save(os.path.join(SAL, 'fotos', f'f_{float(a):07.2f}.jpg'), quality=85)
