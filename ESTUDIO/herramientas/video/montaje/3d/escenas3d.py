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
    'GALICIA': (-9.6, -6.6, 41.75, 43.85), 'ESPAÑA': (-10.0, 4.4, 35.6, 44.2), 'SUR': (-7.6, -3.4, 35.6, 37.6),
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


def _terreno(d, bb, res=2048, escala=14.0):
    P = Proy(bb); w = res; h = int(res * P.alto / P.ancho)
    g = json.load(open(GEO))
    m = Image.new('L', (w, h), 0); dm = ImageDraw.Draw(m)
    px = lambda lo, la: ((lo - P.lon0) / (P.lon1 - P.lon0) * w, (P.lat1 - la) / (P.lat1 - P.lat0) * h)
    for pl in g['iberia_tierra']:
        dm.polygon([px(lo, la) for lo, la in pl], fill=255)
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
