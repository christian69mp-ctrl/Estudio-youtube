"""Constructores de escenas 3D (Motor 2.0, Código Mafia). Generan texturas con PIL y un spec JSON para render3d.js.

  mapa3d(dir, zona, puertos, rutas, cam, ...)  → mapa con relieve (estilizado a partir de la costa real), rutas que se iluminan
  tablero3d(dir, items, hilos, cam, ...)        → tablero de investigación en 3D (polaroids sin caras, hilos rojos)
  render(spec_path, out, dur)                    → llama a node render3d.js
El relieve es ESTILIZADO (generado a partir de la línea de costa, no un modelo digital del terreno).
"""
import json, os, math, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageEnhance

AQUI = os.path.dirname(os.path.abspath(__file__))
GEO = os.path.join(AQUI, '..', 'datos', 'geo_iberia_atlantico.json')
FK = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
FB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FS = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
FM = '/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf'
YEL = (255, 210, 0); RED = (228, 32, 42)
U = 100.0   # unidades por grado de longitud

ZONAS3D = {   # lon0, lon1, lat0, lat1
    'GALICIA': (-9.6, -6.6, 41.75, 43.85), 'MEDITERRANEO': (-9.8, 16.5, 35.0, 44.8), 'CAMPANIA': (13.6, 15.8, 40.0, 41.5), 'ESPAÑA': (-10.0, 4.4, 35.6, 44.2), 'SUR': (-7.6, -3.4, 35.6, 37.6),
}


def _font(p, s):
    return ImageFont.truetype(p, int(s))


class Proy:
    def __init__(self, bb):
        self.lon0, self.lon1, self.lat0, self.lat1 = bb
        self.latm = (self.lat0 + self.lat1) / 2; self.ky = U / math.cos(math.radians(self.latm))
        self.ancho = (self.lon1 - self.lon0) * U; self.alto = (self.lat1 - self.lat0) * self.ky

    def xz(self, lon, lat):
        return ((lon - (self.lon0 + self.lon1) / 2) * U, -(lat - self.latm) * self.ky)


NE = os.path.join(AQUI, '..', 'datos', 'natural_earth_10m.npz')


def _ne_poligonos(bb, margen=1.0):
    z = np.load(NE); out = []
    for clave in ('land', 'islas'):
        pts, idx = z[clave + '_pts'], z[clave + '_idx']
        for a, b in zip(idx[:-1], idx[1:]):
            pl = pts[a:b]
            if pl[:, 0].max() < bb[0] - margen or pl[:, 0].min() > bb[1] + margen or pl[:, 1].max() < bb[2] - margen or pl[:, 1].min() > bb[3] + margen:
                continue
            out.append([(float(x), float(y)) for x, y in pl])
    return out


def _terreno(d, bb, res=2048, escala=14.0):
    P = Proy(bb); w = res; h = int(res * P.alto / P.ancho)
    m = Image.new('L', (w, h), 0); dm = ImageDraw.Draw(m)
    px = lambda lo, la: ((lo - P.lon0) / (P.lon1 - P.lon0) * w, (P.lat1 - la) / (P.lat1 - P.lat0) * h)
    if bb[1] <= 6.0 and bb[2] >= 34.0 and bb[3] <= 46.0 and bb[0] >= -10.0:      # solo península: costa detallada propia
        for pl in json.load(open(GEO))['iberia_tierra']:
            dm.polygon([px(lo, la) for lo, la in pl], fill=255)
    else:                                                                            # cualquier otra zona: Natural Earth 10 m
        for pl in _ne_poligonos(bb):
            if len(pl) > 2: dm.polygon([px(lo, la) for lo, la in pl], fill=255)
    mask = np.asarray(m).astype(np.float32) / 255
    # altura: suma de desenfoques de la máscara (sube tierra adentro) + ruido fractal, solo sobre tierra
    alt = np.zeros_like(mask)
    for r, wgt in ((4, 0.15), (16, 0.35), (48, 0.5)):
        alt += wgt * np.asarray(m.filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255
    rng = np.random.default_rng(4); ruido = np.zeros_like(mask)
    for oct_, amp in ((8, 0.5), (32, 0.3), (128, 0.2)):
        n = rng.random((max(2, h * oct_ // w), oct_)).astype(np.float32)
        ruido += amp * np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255
    alt = np.clip(alt * (0.55 + 0.9 * ruido) * mask, 0, None); alt = alt / max(1e-6, alt.max())
    Image.fromarray((alt * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)).save(os.path.join(d, 'relieve.png'))
    # color: mar oscuro con retícula; tierra de pizarra a ocre según altura; costa luminosa
    mar = np.zeros((h, w, 3), np.float32); mar[:] = (6, 14, 26)
    yy, xx = np.mgrid[0:h, 0:w]
    rej = ((xx % 64) < 2) | ((yy % 64) < 2); mar[rej] = (14, 30, 48)
    tie = np.stack([38 + 70 * alt, 46 + 58 * alt, 52 + 30 * alt], -1)
    col = mar * (1 - mask[..., None]) + tie * mask[..., None]
    borde = np.asarray(m.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(2))).astype(np.float32)[..., None] / 255
    col = col + borde * np.array([90, 170, 230]) * 1.6
    Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).save(os.path.join(d, 'color.png'))
    return P, dict(tipo='terreno', ancho=P.ancho, alto=P.alto, seg=[512, int(512 * P.alto / P.ancho)], color='color.png', relieve='relieve.png', escala=escala), alt, (w, h)


def etiqueta_png(ruta, txt, col=(255, 255, 255), fondo=(8, 10, 14, 225), tam=64, acento=YEL):
    f = _font(FK, tam); tw = f.getlength(txt)
    im = Image.new('RGBA', (int(tw + 70), int(tam * 1.7)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=14, fill=fondo)
    d.rectangle([0, 0, 12, im.height], fill=acento + (255,))
    d.text((40, im.height / 2), txt, font=f, fill=col + (255,), anchor='lm')
    im.save(ruta); return im.size


def mapa3d(d, zona, puertos=(), rutas=(), cam=(), titulo=None, escala=14.0, polvo=False):
    """puertos [(nombre, lon, lat, t)], rutas [dict(puntos=[(lon,lat)...], t, dur, col)], cam [(t, (lon,lat,altura), (lon,lat))]."""
    os.makedirs(d, exist_ok=True)
    P, ter, alt, (w, h) = _terreno(d, ZONAS3D[zona] if isinstance(zona, str) else zona, escala=escala)
    def y_en(lon, lat):
        i = int((P.lat1 - lat) / (P.lat1 - P.lat0) * (h - 1)); j = int((lon - P.lon0) / (P.lon1 - P.lon0) * (w - 1))
        return float(alt[min(max(i, 0), h - 1), min(max(j, 0), w - 1)]) * escala
    objs = [ter]
    for k, rt in enumerate(rutas):
        pts = []
        for (lo, la) in rt['puntos']:
            x, z = P.xz(lo, la); pts.append([x, y_en(lo, la) + rt.get('alto', 2.5), z])
        objs.append(dict(tipo='tubo', puntos=pts, t=rt['t'], dur=rt.get('dur', 2.0), col=rt.get('col', 0xe4202a), radio=rt.get('radio', 0.9), halo=True))
    for k, (nom, lo, la, t) in enumerate(puertos):
        x, z = P.xz(lo, la); y = y_en(lo, la)
        sz = etiqueta_png(os.path.join(d, f'et_{k}.png'), nom)
        alto_e = 4.2; objs.append(dict(tipo='etiqueta', img=f'et_{k}.png', pos=[x, y + 5.5, z], size=[alto_e * sz[0] / sz[1], alto_e], t=t))
        objs.append(dict(tipo='pulso', pos=[x, y + 0.6, z], t=t, radio=6))
    if titulo:
        sz = etiqueta_png(os.path.join(d, 'titulo.png'), titulo, col=YEL, tam=90)
    if polvo:
        objs.append(dict(tipo='polvo', caja=[P.ancho, 60, P.alto], n=900, tam=0.9))
    camk = []
    for (t, (lo, la, alto_c), (lo2, la2)) in cam:
        x, z = P.xz(lo, la); x2, z2 = P.xz(lo2, la2)
        camk.append(dict(t=t, pos=[x, alto_c, z], look=[x2, 0, z2], fov=38))
    return dict(w=1920, h=1080, fondo='#04070c', niebla=[120, 520], amb=0.45, luz=2.4, luz_pos=[-250, 300, -120], cam=camk, objetos=objs), P


# ----------------------------------------------------------------- tablero 3D
def corcho_png(ruta, w=2400, h=1400):
    rng = np.random.default_rng(11)
    n = rng.normal(0, 1, (h // 4, w // 4)).astype(np.float32)
    n = np.asarray(Image.fromarray(np.uint8(np.clip(n * 40 + 128, 0, 255))).resize((w, h), Image.BICUBIC)).astype(np.float32)
    a = np.stack([62 + (n - 128) * 0.35, 43 + (n - 128) * 0.28, 28 + (n - 128) * 0.2], -1) + rng.normal(0, 8, (h, w, 1))
    Image.fromarray(np.uint8(np.clip(a, 0, 255))).save(ruta)


def polaroid_png(ruta, nombre, foto=None, sub=None):
    w, h = 600, 720; ph = 500
    im = Image.new('RGBA', (w, h), (238, 234, 224, 255)); d = ImageDraw.Draw(im)
    if foto and os.path.exists(foto):
        f = ImageOps.fit(Image.open(foto).convert('RGB'), (w - 60, ph), Image.LANCZOS)
        f = ImageEnhance.Color(f).enhance(0.35); im.paste(f, (30, 30))
    else:
        d.rectangle([30, 30, w - 30, 30 + ph], fill=(34, 38, 46))
        cx, cy = w / 2, 30 + ph * 0.62
        d.ellipse([cx - 70, cy - 200, cx + 70, cy - 60], fill=(80, 86, 98))
        d.rounded_rectangle([cx - 140, cy - 40, cx + 140, cy + 180], radius=90, fill=(80, 86, 98))
        d.text((cx, 30 + ph - 40), '?', font=_font(FK, 60), fill=(160, 166, 178), anchor='mm')
    d.text((w / 2, 30 + ph + 70), nombre, font=_font(FM, 52), fill=(20, 20, 24), anchor='mm')
    if sub:
        d.text((w / 2, 30 + ph + 135), sub, font=_font(FS, 34), fill=(90, 84, 76), anchor='mm')
    im.save(ruta)


def tablero3d(d, items, hilos=(), cam=(), titulo=None):
    """items [dict(nombre, sub, foto, x, y (unidades, tablero 240x140), t, rot)], hilos [(i, j, t)], cam [(t, pos, look)]."""
    os.makedirs(d, exist_ok=True)
    corcho_png(os.path.join(d, 'corcho.png'))
    objs = [dict(tipo='plano', img='corcho.png', size=[240, 140], pos=[0, 0, 0])]
    pins = []
    for k, it in enumerate(items):
        polaroid_png(os.path.join(d, f'pol_{k}.png'), it['nombre'], it.get('foto'), it.get('sub'))
        rot = math.radians(it.get('rot', (-4, 3, -2, 5, -3)[k % 5]))
        objs.append(dict(tipo='plano', img=f'pol_{k}.png', size=[30, 36], pos=[it['x'], it['y'], 0.6 + k * 0.05], rot=[0, 0, rot], t=it['t'], acerca=18, sombra=True))
        pins.append([it['x'], it['y'] + 15, 1.6])
    for (i, j, t) in hilos:
        a, b = pins[i], pins[j]
        mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 6, 2.2]
        objs.append(dict(tipo='tubo', puntos=[a, mid, b], t=t, dur=0.9, col=0xc8161e, radio=0.22, brillo=0.6))
    for k, p in enumerate(pins):
        objs.append(dict(tipo='etiqueta', img='pin.png', pos=p, size=[2.4, 2.4], t=items[k]['t'] + 0.3))
    pin = Image.new('RGBA', (64, 64), (0, 0, 0, 0)); pd = ImageDraw.Draw(pin)
    pd.ellipse([6, 6, 58, 58], fill=(205, 28, 36, 255), outline=(90, 6, 10, 255), width=4); pd.ellipse([18, 14, 30, 26], fill=(255, 160, 160, 255))
    pin.save(os.path.join(d, 'pin.png'))
    if titulo:
        sz = etiqueta_png(os.path.join(d, 'titulo.png'), titulo, col=YEL, tam=90)
        objs.append(dict(tipo='plano', img='titulo.png', size=[60 * sz[0] / sz[1] / 4, 15], pos=[-80, 55, 0.8], t=0.1))
    camk = [dict(t=t, pos=list(p), look=list(l), fov=36) for (t, p, l) in cam]
    return dict(w=1920, h=1080, fondo='#120c08', amb=0.55, luz=1.6, luz_pos=[-60, 120, 160], luz2=dict(col=0xffd9a0, i=2200, pos=[40, 30, 70]), cam=camk, objetos=objs)


def render(spec, d, out, dur, fps=30):
    sp = os.path.join(d, 'spec.json'); json.dump(spec, open(sp, 'w'))
    subprocess.run(['node', os.path.join(AQUI, 'render3d.js'), sp, out, str(dur), str(fps)], check=True, cwd=AQUI)
    return out


# ----------------------------------------------------------------- mesa de expedientes 3D (genérica: ningún texto real)
def madera_png(ruta, w=2048, h=1280):
    rng = np.random.default_rng(5)
    y = np.linspace(0, 40, h)[:, None]; x = np.linspace(0, 6, w)[None, :]
    n = rng.normal(0, 1, (h // 8, w // 8)).astype(np.float32)
    n = np.asarray(Image.fromarray(np.uint8(np.clip(n * 30 + 128, 0, 255))).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255
    vetas = np.sin(y * 3 + x * 0.6 + n * 6) * 0.5 + 0.5
    a = np.stack([26 + 22 * vetas, 17 + 13 * vetas, 11 + 7 * vetas], -1) + rng.normal(0, 3, (h, w, 1))
    Image.fromarray(np.uint8(np.clip(a, 0, 255))).save(ruta)


def papel_png(ruta, titulo, sello=None, seed=0):
    w, h = 850, 1100; rng = random.Random(seed)
    im = Image.new('RGBA', (w, h), (240, 236, 224, 255)); d = ImageDraw.Draw(im)
    d.text((70, 80), titulo, font=_font(FK, 64), fill=(25, 25, 28))
    d.line([(70, 170), (w - 70, 170)], fill=(30, 30, 34), width=4)
    y = 220
    while y < h - 120:
        d.rounded_rectangle([70, y, 70 + rng.randint(380, w - 140), y + 16], radius=8, fill=(196, 190, 176)); y += 46
    if sello:
        S = Image.new('RGBA', (560, 150), (0, 0, 0, 0)); sd = ImageDraw.Draw(S)
        sd.rounded_rectangle([6, 6, 554, 144], radius=16, outline=(200, 24, 30, 230), width=10)
        sd.text((280, 75), sello, font=_font(FK, 62), fill=(200, 24, 30, 230), anchor='mm')
        S = S.rotate(-12, expand=True); im.alpha_composite(S, (w - S.width - 40, h - S.height - 120))
    im.save(ruta)


def mesa3d(d, cam=(), hojas=(('EXPEDIENTE', 'RESERVADO'), ('SUMARIO', None), ('INFORME', 'CONFIDENCIAL'), ('ATESTADO', None), ('DILIGENCIAS', None))):
    """Mesa con expedientes genéricos (sin texto real del caso), luz de flexo cálida y polvo en suspensión."""
    os.makedirs(d, exist_ok=True)
    madera_png(os.path.join(d, 'madera.png'))
    objs = [dict(tipo='plano', img='madera.png', size=[260, 160], pos=[0, 0, 0], rot=[-math.pi / 2, 0, 0])]
    rng = random.Random(3)
    for k, (t, s) in enumerate(hojas):
        papel_png(os.path.join(d, f'hoja_{k}.png'), t, s, seed=k)
        x = -70 + k * 34 + rng.uniform(-6, 6); z = rng.uniform(-30, 30)
        objs.append(dict(tipo='plano', img=f'hoja_{k}.png', size=[34, 44], pos=[x, 0.3 + k * 0.08, z], rot=[-math.pi / 2, 0, rng.uniform(-0.5, 0.5)], sombra=True))
    objs.append(dict(tipo='polvo', caja=[200, 60, 120], n=700, tam=0.5, centro=[0, 5, 0]))
    camk = [dict(t=t, pos=list(p), look=list(l), fov=34) for (t, p, l) in cam]
    return dict(w=1920, h=1080, fondo='#070504', niebla=[100, 330], amb=0.12, luz=0.6, luz_pos=[-120, 160, 60],
                luz2=dict(col=0xffc070, i=2600, pos=[20, 60, 10]), cam=camk, objetos=objs)


def mapa_vuelo(d, zona, cam, escala=12.0):
    """Mapa 3D SIN etiquetas (fondo neutro) con vuelo de cámara."""
    spec, P = mapa3d(d, zona, puertos=(), rutas=(), cam=cam, escala=escala, polvo=True)
    alto = max(k['pos'][1] for k in spec['cam'])
    spec['niebla'] = [alto * 1.6, alto * 5]          # la niebla depende de la altura de la cámara (si no, todo negro)
    spec['amb'] = 0.55
    return spec


# ----------------------------------------------------------------- dioramas (maquetas 3D genéricas, rotuladas como recreación en el montaje)
def ventanas_png(ruta, cols=6, filas=4, seed=0, encendidas=0.55):
    rng = random.Random(seed); w, h = 512, 512
    im = Image.new('RGB', (w, h), (232, 226, 214)); d = ImageDraw.Draw(im)
    cw, ch = w / cols, h / filas
    for i in range(cols):
        for j in range(filas):
            on = rng.random() < encendidas
            col = (255, 196, 110) if on else (40, 46, 58)
            d.rectangle([i * cw + cw * 0.22, j * ch + ch * 0.25, i * cw + cw * 0.78, j * ch + ch * 0.8], fill=col)
    im.save(ruta)


def diorama_puerto(d, cam=(), luna=True):
    """Puerto deportivo de noche: agua con oleaje, pantalanes, yates que flotan, edificios blancos con ventanas, farolas."""
    os.makedirs(d, exist_ok=True); objs = []
    objs.append(dict(tipo='agua', size=[400, 260], pos=[0, 0, 0], col=0x07131f))
    objs.append(dict(tipo='caja', size=[400, 6, 60], pos=[0, 2, -110], col=0x9a8f7e))                       # paseo
    rng = random.Random(7)
    for k in range(9):                                                                                    # edificios
        ventanas_png(os.path.join(d, f'v{k}.png'), seed=k)
        h = rng.uniform(18, 40); w = rng.uniform(26, 40)
        objs.append(dict(tipo='caja', size=[w, h, 24], pos=[-160 + k * 40, 5 + h / 2, -128], img=f'v{k}.png', emis=0.45, emis_col=0xffffff, col=0xd9d2c4))
    for k in range(6):                                                                                    # pantalanes
        objs.append(dict(tipo='caja', size=[4, 1.2, 80], pos=[-140 + k * 56, 1.2, -50], col=0x6b5a45))
    for k in range(14):                                                                                   # yates
        x = -150 + (k % 7) * 50 + rng.uniform(-6, 6); z = -60 + (k // 7) * 40 + rng.uniform(-4, 4)
        L = rng.uniform(16, 26)
        objs.append(dict(tipo='caja', size=[7, 3.2, L], pos=[x + 10, 1.6, z], col=0xf2f2f0, rug=0.3, met=0.2, flota=0.35))
        objs.append(dict(tipo='caja', size=[5, 2.6, L * 0.4], pos=[x + 10, 4.2, z + 1], col=0x1b2330, rug=0.2, met=0.4, emis=0.6, emis_col=0x335577, flota=0.35))
        if k % 2 == 0:
            objs.append(dict(tipo='cilindro', r=[0.25, 0.35], h=22, pos=[x + 10, 14, z - 2], col=0xdedede))
    for k in range(8):                                                                                    # farolas
        x = -175 + k * 50
        objs.append(dict(tipo='cilindro', r=[0.4, 0.5], h=14, pos=[x, 12, -95], col=0x222222))
        objs.append(dict(tipo='luz', pos=[x, 19.5, -95], col=0xffb060, i=900, dist=90, bombilla=1.1))
    objs.append(dict(tipo='polvo', caja=[360, 40, 200], n=500, tam=0.6, centro=[0, 8, -40]))
    camk = [dict(t=t, pos=list(p), look=list(l), fov=36) for (t, p, l) in cam]
    return dict(w=1920, h=1080, fondo='#050a14', niebla=[160, 520], amb=0.18, luz=0.55, luz_col=0x9fb4ff, luz_pos=[200, 300, 200], cam=camk, objetos=objs)


def diorama_terraza(d, cam=()):
    """Terraza de restaurante vacía de noche: mesas con mantel, sillas, guirnalda de bombillas, fachada con toldo."""
    os.makedirs(d, exist_ok=True); objs = []
    objs.append(dict(tipo='caja', size=[260, 1, 160], pos=[0, -0.5, 0], col=0x6e655a, rug=0.95))       # suelo
    ventanas_png(os.path.join(d, 'fachada.png'), cols=8, filas=3, seed=3, encendidas=0.8)
    objs.append(dict(tipo='caja', size=[200, 60, 4], pos=[0, 30, -60], img='fachada.png', emis=0.3, emis_col=0xffffff, col=0xcfc6b6))
    objs.append(dict(tipo='caja', size=[200, 1.5, 22], pos=[0, 24, -48], rot=[0.25, 0, 0], col=0x7a1414, rug=0.7))   # toldo
    rng = random.Random(4)
    for i in range(4):
        for j in range(3):
            x = -60 + i * 40 + rng.uniform(-3, 3); z = -20 + j * 26 + rng.uniform(-3, 3)
            objs.append(dict(tipo='cilindro', r=[6, 6], h=0.8, pos=[x, 9, z], col=0xf4f1ea, rug=0.9))
            objs.append(dict(tipo='cilindro', r=[0.6, 0.6], h=9, pos=[x, 4.5, z], col=0x222222))
            objs.append(dict(tipo='cilindro', r=[0.5, 0.5], h=1.6, pos=[x + 1.5, 10.2, z], col=0xffd28a, emis=1.4, emis_col=0xffb050))   # vela
            for s in (-1, 1):
                objs.append(dict(tipo='caja', size=[5, 6, 5], pos=[x + s * 9, 3, z], col=0x3a2a1c))
    for k in range(14):                                                                                    # guirnalda
        objs.append(dict(tipo='luz', pos=[-90 + k * 14, 28 - abs(k - 6.5) * 0.6, 10], col=0xffc070, i=220, dist=60, bombilla=0.7, parpadeo=True))
    objs.append(dict(tipo='polvo', caja=[220, 40, 120], n=400, tam=0.5, centro=[0, 10, 0]))
    camk = [dict(t=t, pos=list(p), look=list(l), fov=34) for (t, p, l) in cam]
    return dict(w=1920, h=1080, fondo='#050608', niebla=[90, 300], amb=0.12, luz=0.35, luz_col=0x8899cc, luz_pos=[100, 200, 150], cam=camk, objetos=objs)


def diorama_nave(d, cam=()):
    """Nave logística de noche: camión con contenedor, palés de sacos (cebollas), focos cenitales con parpadeo."""
    os.makedirs(d, exist_ok=True); objs = []
    objs.append(dict(tipo='caja', size=[300, 1, 200], pos=[0, -0.5, 0], col=0x6a6a66, rug=0.95))        # solera
    objs.append(dict(tipo='caja', size=[300, 70, 3], pos=[0, 35, -90], col=0x5c6066, rug=0.8))           # pared fondo
    objs.append(dict(tipo='caja', size=[3, 70, 200], pos=[-150, 35, 0], col=0x55595e, rug=0.8))
    # camión: cabina + contenedor
    objs.append(dict(tipo='caja', size=[22, 24, 26], pos=[-58, 13, -10], col=0x8a1c1c, rug=0.5, met=0.3))
    objs.append(dict(tipo='caja', size=[90, 30, 26], pos=[0, 17, -10], col=0x2f5d7c, rug=0.6, met=0.4))
    objs.append(dict(tipo='caja', size=[16, 6, 1], pos=[-69.5, 8, -10], rot=[0, 1.5708, 0], col=0xfff2c0, emis=1.2, emis_col=0xfff2c0))  # faros
    for x in (-58, -20, 20, 38):
        for z in (-23.5, 3.5):
            objs.append(dict(tipo='cilindro', r=[5, 5], h=3, pos=[x, 5, z], rot=[1.5708, 0, 0], col=0x111111))
    # palés con sacos
    rng = random.Random(7)
    for i in range(5):
        for j in range(2):
            x = -40 + i * 26; z = 40 + j * 24
            objs.append(dict(tipo='caja', size=[18, 2, 14], pos=[x, 1, z], col=0x8b6a3e))
            for k in range(3):
                for l in range(2):
                    objs.append(dict(tipo='caja', size=[7.5, 5, 6], pos=[x - 4.5 + l * 9 + rng.uniform(-.6, .6), 4.5 + k * 5, z + rng.uniform(-3, 3)],
                                     col=rng.choice([0xb08a4a, 0xa07a3c, 0xc09a5a]), rug=1.0))
    objs.append(dict(tipo='caja', size=[1, 10, 22], pos=[-69.2, 18, -10], col=0x1a2530, rug=0.1, met=0.8))   # parabrisas
    objs.append(dict(tipo='caja', size=[300, 2, 4], pos=[0, 66, 10], col=0x2a2c30))                                  # viga
    for k in range(4):                                                                                    # focos
        objs.append(dict(tipo='luz', pos=[-90 + k * 60, 62, 10], col=0xdfe8ff, i=2600, dist=220, bombilla=1.4, parpadeo=(k == 2)))
    objs.append(dict(tipo='polvo', caja=[260, 60, 160], n=600, tam=0.45, centro=[0, 25, 0]))
    camk = [dict(t=t, pos=list(p), look=list(l), fov=36) for (t, p, l) in cam]
    return dict(w=1920, h=1080, fondo='#06070a', niebla=[180, 520], amb=0.42, luz=0.55, luz_col=0x8899cc, luz_pos=[100, 200, 150], cam=camk, objetos=objs)


def diorama_servidores(d, cam=()):
    """Sala de servidores: pasillo de racks con LEDs (textura) y luz fría, suelo técnico."""
    os.makedirs(d, exist_ok=True); objs = []
    from PIL import Image, ImageDraw
    for s in range(3):
        rng = random.Random(20 + s); im = Image.new('RGB', (256, 1024), (14, 16, 20)); dr = ImageDraw.Draw(im)
        for y in range(16, 1008, 22):
            dr.rectangle([10, y, 246, y + 16], fill=(28, 31, 38))
            for x in range(20, 236, 14):
                if rng.random() < 0.35:
                    dr.rectangle([x, y + 6, x + 5, y + 10], fill=rng.choice([(60, 255, 120), (80, 170, 255), (255, 190, 60)]))
        im.save(os.path.join(d, f'rack{s}.png'))
    objs.append(dict(tipo='caja', size=[200, 1, 300], pos=[0, -0.5, 0], col=0x30343a, rug=0.6, met=0.3))
    for lado in (-1, 1):
        for i in range(9):
            z = -120 + i * 28
            objs.append(dict(tipo='caja', size=[16, 52, 24], pos=[lado * 22, 26, z], img=f'rack{(i + lado) % 3}.png', emis=0.9, emis_col=0xffffff, col=0x9aa0aa, rot=[0, -lado * 1.5708, 0]))
    for i in range(6):
        objs.append(dict(tipo='luz', pos=[0, 58, -110 + i * 45], col=0x9fc4ff, i=500, dist=90, bombilla=0.9, parpadeo=(i == 3)))
    objs.append(dict(tipo='polvo', caja=[60, 50, 260], n=400, tam=0.35, centro=[0, 25, 0]))
    camk = [dict(t=t, pos=list(p), look=list(l), fov=40) for (t, p, l) in cam]
    return dict(w=1920, h=1080, fondo='#040508', niebla=[80, 260], amb=0.10, luz=0.2, luz_col=0x6688cc, luz_pos=[0, 200, 100], cam=camk, objetos=objs)


def diorama_celda(d, cam=()):
    """Celda de noche: litera, lavabo, ventana con barrotes y luz de luna, puerta de reja y un móvil encendido sobre la manta."""
    os.makedirs(d, exist_ok=True); objs = []
    objs.append(dict(tipo='caja', size=[60, 1, 80], pos=[0, -0.5, 0], col=0x6b6862, rug=0.95))         # suelo
    objs.append(dict(tipo='caja', size=[60, 50, 2], pos=[0, 25, -40], col=0xb8b2a6, rug=0.9))           # pared fondo
    objs.append(dict(tipo='caja', size=[2, 50, 80], pos=[-30, 25, 0], col=0xaaa498, rug=0.9))
    objs.append(dict(tipo='caja', size=[2, 50, 80], pos=[30, 25, 0], col=0xaaa498, rug=0.9))
    objs.append(dict(tipo='caja', size=[16, 10, 1], pos=[8, 38, -39.2], col=0x9fb4d8, emis=0.9, emis_col=0x9fb4d8))  # ventana
    for k in range(5):
        objs.append(dict(tipo='cilindro', r=[0.4, 0.4], h=10, pos=[1 + k * 3.5, 38, -38.6], col=0x333333))
    for y in (8, 22):                                                                                   # litera
        objs.append(dict(tipo='caja', size=[18, 2, 40], pos=[-19, y, -16], col=0x4a4f57, met=0.5))
        objs.append(dict(tipo='caja', size=[17, 1.5, 38], pos=[-19, y + 1.6, -16], col=0x56604a, rug=1.0))
    for x, z in ((-28, -36), (-10, -36), (-28, 4), (-10, 4)):
        objs.append(dict(tipo='cilindro', r=[0.6, 0.6], h=26, pos=[x, 13, z], col=0x3a3f46, met=0.5))
    objs.append(dict(tipo='caja', size=[3, 0.4, 6], pos=[-17, 11.1, -10], col=0x111111))                # móvil
    objs.append(dict(tipo='caja', size=[2.6, 0.1, 5.4], pos=[-17, 11.35, -10], col=0x8fd0ff, emis=2.5, emis_col=0x8fd0ff))
    objs.append(dict(tipo='luz', pos=[-17, 13, -10], col=0x8fd0ff, i=60, dist=25))
    objs.append(dict(tipo='caja', size=[8, 6, 6], pos=[20, 10, -34], col=0xdedede, rug=0.3))             # lavabo
    for k in range(9):                                                                                   # reja frontal
        objs.append(dict(tipo='cilindro', r=[0.5, 0.5], h=50, pos=[-24 + k * 6, 25, 38], col=0x2c2f33, met=0.6))
    objs.append(dict(tipo='luz', pos=[10, 45, -30], col=0xbcd0ff, i=500, dist=90, bombilla=0))
    objs.append(dict(tipo='luz', pos=[0, 48, 10], col=0xffe2b0, i=300, dist=80, bombilla=0.8, parpadeo=True))
    objs.append(dict(tipo='polvo', caja=[55, 45, 70], n=300, tam=0.3, centro=[0, 20, 0]))
    camk = [dict(t=t, pos=list(p), look=list(l), fov=50) for (t, p, l) in cam]
    return dict(w=1920, h=1080, fondo='#050608', niebla=[90, 220], amb=0.35, luz=0.3, luz_col=0x8899cc, luz_pos=[50, 150, 100], cam=camk, objetos=objs)
