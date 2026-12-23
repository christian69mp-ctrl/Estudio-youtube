"""Jager Aviación · MOTOR 2.0 (D-ESTUDIO-042, 23/12/2026): mundo 3D real y acabados.

  ja9_globo     globo 3D (three.js en Chromium headless, WebGL) con la Tierra de Natural Earth, atmósfera, estrellas,
                ruta real que se dibuja, avión low-poly genérico (sin librea) que vuela orientado y con estela, pines con
                pulso, cámara que viaja (de órbita a casi rasante) y, encima, el HUD de altitud/hora del motor 2.
  ja9_subtitulo tipografía cinética: la frase palabra a palabra, la palabra clave en color y con golpe de escala.
  sacudida()    temblor de cámara para impactos (se aplica a la imagen ya compuesta).
  lut_canal()   escribe el LUT fijo del canal (.cube): sombras azul noche, altas frías, ámbar en los medios.

El globo se renderiza una vez por escena (en 4 procesos de Chromium) y queda en caché; el motor lo lee fotograma a fotograma.
"""
import os, json, hashlib, math, subprocess, time
import numpy as np
from PIL import Image
import skia
import estilo_ja as J
import vuelo_ja as V
import tecnica_ja8 as T8
from estilo_ja import W, H, FPS, B6, B6B, BCX, cl, ease, ease_back

AQUI = os.path.dirname(os.path.abspath(__file__))
G3 = os.path.join(AQUI, 'globo3d')
CACHE = os.environ.get('JA9_CACHE', os.path.join(G3, 'cache'))


def _clave(p, D):
    q = {k: v for k, v in p.items() if k not in ('hud', 'pie', 'titulo')}
    return hashlib.sha1(json.dumps([q, round(D, 3)], sort_keys=True).encode()).hexdigest()[:16]


def preparar(p, D, procesos=4):
    """Renderiza (si falta) los fotogramas del globo de una escena. Devuelve la carpeta."""
    out = os.path.join(CACHE, _clave(p, D)); hecho = os.path.join(out, 'LISTO')
    if os.path.exists(hecho):
        return out
    os.makedirs(out, exist_ok=True)
    cerrojo = os.path.join(out, 'CERROJO')
    try:
        fd = os.open(cerrojo, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.close(fd)
    except FileExistsError:          # otro proceso lo está renderizando: esperar
        while not os.path.exists(hecho):
            time.sleep(2)
        return out
    P = dict(p, fps=FPS, dur=D, textura=os.path.join(G3, 'tierra_8k.jpg'))
    if p.get('detalle'):
        P['detalle'] = dict(bbox=list(p['detalle']), textura=textura_region(tuple(p['detalle'])))
    P.pop('hud', None)
    for k in ('ruta', 'prevista'):
        if isinstance(P.get(k), (list, tuple)) and len(P[k]) == 2 and P.get('gc', True):
            P[k] = [list(x) for x in T8.gran_circulo(P[k][0], P[k][1], 240)]
    n = int(round(D * FPS)) + 2; paso = -(-n // procesos); hijos = []
    for i in range(procesos):
        pj = os.path.join(out, f'p{i}.json'); json.dump(dict(P, desde=i * paso, hasta=min(n, (i + 1) * paso)), open(pj, 'w'))
        hijos.append(subprocess.Popen(['node', os.path.join(G3, 'render.js'), pj, out], cwd=G3))
    for h in hijos:
        if h.wait() != 0:
            os.remove(cerrojo); raise RuntimeError('falló el render del globo 3D')
    open(hecho, 'w').write('ok')
    return out


def textura_region(bbox, ancho=8192):
    """Textura equirectangular de alta resolución de una región, con la misma paleta que la Tierra del globo."""
    from PIL import ImageDraw, ImageFilter
    lo0, la0, lo1, la1 = bbox
    os.makedirs(CACHE, exist_ok=True)
    ruta = os.path.join(CACHE, 'region_%s.png' % hashlib.sha1(json.dumps(bbox).encode()).hexdigest()[:10])
    if os.path.exists(ruta):
        return ruta
    Wt = ancho; Ht = max(256, int(ancho * (la1 - la0) / (lo1 - lo0)))
    pr = lambda r: [((x - lo0) / (lo1 - lo0) * Wt, (la1 - y) / (la1 - la0) * Ht) for x, y in r]
    geo = T8._geo(); vis = (lo0 - 1, la0 - 1, lo1 + 1, la1 + 1)
    def sel(n):
        rings, bb = geo[n]
        return [rings[i] for i in np.where((bb[:, 2] >= vis[0]) & (bb[:, 0] <= vis[2]) & (bb[:, 3] >= vis[1]) & (bb[:, 1] <= vis[3]))[0]]
    yy = np.linspace(0, 1, Ht)[:, None]
    mar = np.zeros((Ht, Wt, 3), np.float32); mar[..., 0] = 10; mar[..., 1] = 24; mar[..., 2] = 44
    mask = Image.new('L', (Wt, Ht), 0); dm = ImageDraw.Draw(mask)
    for n in ('land', 'islas'):
        for r in sel(n):
            if len(r) > 2: dm.polygon(pr(r), fill=255)
    for r in sel('lagos'):
        if len(r) > 2: dm.polygon(pr(r), fill=0)
    m = np.asarray(mask).astype(np.float32) / 255; gl = np.asarray(mask.filter(ImageFilter.GaussianBlur(Wt / 700))).astype(np.float32) / 255
    a = mar + (np.array([63, 208, 255]) * 0.35)[None, None, :] * (gl * (1 - m))[..., None]
    a = a * (1 - m[..., None]) + np.array([48, 80, 106], np.float32)[None, None, :] * m[..., None]
    out = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(out)
    for n, col, w in (('estados', (110, 130, 150, 200), 2), ('fronteras', (150, 170, 190, 255), 3), ('land', (120, 220, 255, 255), 3), ('islas', (120, 220, 255, 255), 2)):
        for r in sel(n):
            if len(r) > 1: d.line(pr(r), fill=col, width=w)
    # borde del parche fundido a transparente para que no se note el corte con el globo
    al = np.ones((Ht, Wt), np.float32); f = int(Wt * 0.03)
    rampa = np.linspace(0, 1, f)
    al[:, :f] *= rampa[None, :]; al[:, -f:] *= rampa[::-1][None, :]; al[:f, :] *= rampa[:, None]; al[-f:, :] *= rampa[::-1][:, None]
    arr = np.asarray(out).copy(); arr[..., 3] = (al * 255).astype(np.uint8)
    Image.fromarray(arr, 'RGBA').save(ruta)
    return ruta


def globo(img, u, D, p):
    """p: ruta (origen, destino) o lista, avion=[[t, k]], cam=[[t, lon, lat, distancia, inclinación, rumbo]], seguir=[[t, peso]],
    puntos=[dict(lonlat, codigo, nombre, color)], escala_avion, alt_vis, hud (como ja8_mapa), titulo, pie."""
    carpeta = preparar(p, D)
    i = min(int(round(u * FPS)), int(round(D * FPS)) + 1)
    f = os.path.join(carpeta, f'f_{i:05d}.jpg')
    while not os.path.exists(f) and i > 0:
        i -= 1; f = os.path.join(carpeta, f'f_{i:05d}.jpg')
    base = np.asarray(Image.open(f).convert('RGBA'))
    s = T8.superficie(); c = s.getCanvas()
    c.drawImage(skia.Image.fromarray(np.ascontiguousarray(base), colorType=skia.kRGBA_8888_ColorType), 0, 0)
    k = cl(u / max(D, 0.1))
    T8.dibujar_hud(c, u, k, p.get('hud'))
    if p.get('titulo'):
        q = ease_back(cl((u - 0.15) / 0.45))
        T8.texto(c, p['titulo'], W / 2, 130, BCX, 92 * (0.8 + 0.2 * q), J.WHT, int(255 * cl(q)), brillo=10)
    T8.pie(c, p.get('pie', 'RECREACIÓN 3D · TIERRA: NATURAL EARTH · AVIÓN GENÉRICO · RUTA ORIENTATIVA'))
    return T8.acabado(s, u, grano=0.015, vineta=0.5)


# ------------------------------------------------------------------ tipografía cinética
def subtitulo(img, u, D, p):
    """p: palabras=[(texto, t_ini_rel, t_fin_rel)], clave=['palabra', ...] (se comparan en minúsculas), y, size, color."""
    s = T8.superficie(); c = s.getCanvas()
    arr = np.asarray(img.convert('RGBA'))
    c.drawImage(skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.kRGBA_8888_ColorType), 0, 0)
    pal = p['palabras']; claves = {x.lower() for x in p.get('clave', [])}
    vis = [w for w in pal if w[1] <= u + 0.02]
    if not vis:
        return img
    # ventana de 4 palabras como máximo: la línea se va renovando
    grupo = p.get('grupo', 4); n = len(vis); ini = ((n - 1) // grupo) * grupo
    linea = pal[ini:ini + grupo]
    size = p.get('size', 74); y = p.get('y', H - 150)
    anchos = [T8.ancho(w[0].upper(), BCX, size) for w in linea]; esp = size * 0.28
    x = W / 2 - (sum(anchos) + esp * (len(linea) - 1)) / 2
    for w, an in zip(linea, anchos):
        t0 = w[1]; dentro = u >= t0
        limpio = w[0].lower().strip('.,;:¡!¿?«»…')
        es_clave = limpio in claves
        q = ease_back(cl((u - t0) / 0.18)) if dentro else 0
        col = J.AMB if es_clave else J.WHT
        a = int(255 * cl((u - t0) / 0.08)) if dentro else 70
        sz = size * (1.0 + (0.18 if es_clave else 0.0) * (1 - cl((u - t0) / 0.35))) if dentro else size
        c.save(); c.translate(x + an / 2, y); c.scale(0.85 + 0.15 * q if dentro else 1, 0.85 + 0.15 * q if dentro else 1)
        T8.texto(c, w[0].upper(), 0, 0, BCX, sz, col, a, brillo=10 if es_clave else 0)
        c.restore()
        x += an + esp
    arr = s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]
    return Image.fromarray(np.ascontiguousarray(arr), 'RGB')


def sacudida(img, u, fuerza=14, dur=0.45):
    """Temblor amortiguado (impacto). u = segundos desde el golpe."""
    if u < 0 or u > dur:
        return img
    a = fuerza * (1 - u / dur) ** 2
    dx = a * math.sin(u * 83); dy = a * math.cos(u * 61)
    im = img.resize((int(W * 1.03), int(H * 1.03)), Image.BILINEAR)
    x0 = int((im.width - W) / 2 + dx); y0 = int((im.height - H) / 2 + dy)
    return im.crop((x0, y0, x0 + W, y0 + H))


def lut_canal(ruta, n=33):
    """LUT fijo de Jager Aviación: contraste suave, sombras hacia azul noche, medios con un punto de ámbar, altas frías."""
    with open(ruta, 'w') as f:
        f.write('TITLE "Jager Aviacion"\nLUT_3D_SIZE %d\n' % n)
        for b in range(n):
            for g in range(n):
                for r in range(n):
                    R, G, B = r / (n - 1), g / (n - 1), b / (n - 1)
                    l = 0.2126 * R + 0.7152 * G + 0.0722 * B
                    s = lambda x: x + 0.08 * math.sin(math.pi * (x - 0.5)) * 1.0   # curva en S suave
                    R, G, B = s(R), s(G), s(B)
                    sh = (1 - l) ** 2; mid = 4 * l * (1 - l); hi = l ** 2
                    R += -0.025 * sh + 0.025 * mid - 0.01 * hi
                    G += -0.005 * sh + 0.012 * mid + 0.0 * hi
                    B += 0.045 * sh - 0.02 * mid + 0.02 * hi
                    f.write('%.5f %.5f %.5f\n' % tuple(min(1, max(0, x)) for x in (R, G, B)))
    return ruta


ANIM = dict(ja9_globo=globo)
J.M.ANIM.update(ANIM)
J.M.CENTRALES |= set(ANIM)
V.LLENAS |= set(ANIM)
J.MotorJA.LLENAS = V.LLENAS
J.M.CONVIVEN |= {(a, b) for a in ANIM for b in V.ENCIMA}
J.M.ANIM['ja9_subtitulo'] = subtitulo
V.ENCIMA.add('ja9_subtitulo')
J.M.CONVIVEN |= {(a, 'ja9_subtitulo') for a in (J.M.CENTRALES | V.LLENAS)} | {('ja9_subtitulo', a) for a in (J.M.CENTRALES | V.LLENAS)}


def eventos_subtitulo(L, desde, hasta, clave=(), sustituir=None, y=None, size=None):
    """Eventos ja9_subtitulo (una frase cada uno, palabra a palabra) para las frases que empiezan en [desde, hasta)."""
    sustituir = sustituir or {}; ev = []
    for f in L.fs:
        if not (desde - 0.01 <= f['ini'] < hasta):
            continue
        pal = []
        for (w, s, e) in f['palabras']:
            w2 = sustituir.get(w.strip('.,;:¡!¿?«»…'), w)
            if w2:
                pal.append((w2, s - f['ini'], e - f['ini']))
        p = dict(palabras=pal, clave=list(clave))
        if y: p['y'] = y
        if size: p['size'] = size
        ev.append(dict(tipo='ja9_subtitulo', t=f['ini'], dur=f['fin'] - f['ini'] + 0.25, z=9, p=p))
    return ev


def desplaza(lonlat, km, rumbo_deg):
    """Punto a 'km' kilómetros de lonlat con rumbo verdadero (para situar restos respecto al impacto)."""
    lon, lat = map(math.radians, lonlat); d = km / 6371.0; b = math.radians(rumbo_deg)
    la2 = math.asin(math.sin(lat) * math.cos(d) + math.cos(lat) * math.sin(d) * math.cos(b))
    lo2 = lon + math.atan2(math.sin(b) * math.sin(d) * math.cos(lat), math.cos(d) - math.sin(lat) * math.sin(la2))
    return (math.degrees(lo2), math.degrees(la2))

# las escenas de mundo (ja8/ja9) admiten encima rótulos y etiquetas del motor sin cortarse
_MUNDOS = {'ja8_mapa', 'ja8_esquema', 'ja8_cronologia', 'ja8_parallax', 'ja9_globo'}
J.M.CONVIVEN |= {(a, b) for a in _MUNDOS for b in ('ja_etiqueta', 'ja_telemetria', 'ja_cifra', 'ja_rotulo', 'vj_palabra', 'ja_cita', 'ja_pregunta', 'ja_capitulo')}


# ------------------------------------------------------------------ cámara viva (D-ESTUDIO-043): nada quieto más de 4 s
_PROPIA = {'ja9_globo', 'ja8_mapa', 'ja8_parallax', 'ja7_mundo', 'vj_vuelo', 'vj_pov'}   # ya tienen cámara propia
_ENC = [(1.000, 0.50, 0.50), (1.045, 0.60, 0.46), (1.025, 0.50, 0.56), (1.050, 0.56, 0.50), (1.020, 0.62, 0.44)]   # sin recortar el rótulo de la esquina inferior derecha


def camara_viva(im, u, D, p, periodo=3.6):
    """Sobre una escena a pantalla completa: travelling y zoom suaves que nunca paran, con un nuevo encuadre cada
    'periodo' s (cambio de plano sin corte) y un pequeño empujón de zoom al cambiar. Márgenes pequeños (≤ 3,5 %) para no
    cortar los rótulos de veracidad de las esquinas."""
    if p.get('camara') is False or D < 2.0:
        return im
    n = int(u // periodo); k = (u % periodo) / periodo; k = k * k * (3 - 2 * k)
    za, xa, ya = _ENC[n % len(_ENC)]; zb, xb, yb = _ENC[(n + 1) % len(_ENC)]
    z = za + (zb - za) * k; cx = xa + (xb - xa) * k; cy = ya + (yb - ya) * k
    z += 0.025 * max(0.0, 1 - (u % periodo) / 0.3) if n > 0 else 0.0      # empujón al cambiar de encuadre
    z += 0.004 * math.sin(u * 0.9)                                         # respiración mínima: nunca quieta
    z = max(1.0005, z)
    w, h = W / z, H / z
    x0 = min(max((W - w) * cx, 0.0), W - w); y0 = min(max((H - h) * cy, 0.0), H - h)
    return im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h))


def activar_camara_viva():
    for nombre in list(V.LLENAS):
        if nombre in _PROPIA or nombre not in J.M.ANIM or getattr(J.M.ANIM[nombre], '_viva', False):
            continue
        f = J.M.ANIM[nombre]
        def g(img, u, D, p, _f=f):
            return camara_viva(_f(img, u, D, p), u, D, p)
        g._viva = True
        J.M.ANIM[nombre] = g
