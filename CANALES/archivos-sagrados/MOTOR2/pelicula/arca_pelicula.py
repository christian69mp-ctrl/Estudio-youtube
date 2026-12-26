"""Gancho «película 3D» del Arca de Noé (0:00–0:28,65) + logo original (D-ESTUDIO-049, 26/12/2026).
Técnica de pelicula.py (Código Mafia), identidad de Archivos Sagrados: luz de vela/ocre, tipografía Cinzel, LUT dorada.
Reglas: todo es RECREACIÓN 3D; la colina es una forma estilizada (no el relieve real de Durupınar); figuras sin cara;
la datación es «según el propio equipo» y el diluvio «según una vieja cronología bíblica».
Uso: python3 arca_pelicula.py [render|montar|todo]"""
import os, sys, json, math, random, subprocess
import numpy as np
from PIL import Image, ImageFilter

S = '/tmp/claude-0/s/239389360154/scratchpad'
H = '/home/user/Estudio-youtube/ESTUDIO/herramientas/video/montaje'
sys.path.insert(0, H)
OUT = f'{S}/peli/arca'; os.makedirs(OUT, exist_ok=True)
R3D = f'{S}/peli/3d'
FINAL = f'{S}/m2l/arca/arca_v3c_MOTOR2_AUDIO-OK.mp4'
LOGO = '/home/user/Estudio-youtube/ESTUDIO/MARCA/logos/archivos-sagrados_avatar_800.jpg'
FT = f'{S}/fonts/Cinzel.ttf'; FS = f'{S}/fonts/CormorantGaramond.ttf'
LUT = f'{S}/m3d/archivos_dorado.cube'
AMB = '0xF2C46D'; PERG = '0xF3E6C8'
FIG = 2.3


def cam(keys, fov=40):
    return [dict(t=t, pos=list(p), look=list(l), fov=fov) for t, p, l in keys]


def sano(spec):
    """el motor devuelve la 1.ª clave tal cual en t=0: sin «rot», la rotación queda NaN y el objeto desaparece"""
    for o in spec['objetos']:
        for k in o.get('kf', []): k.setdefault('rot', o.get('rot', 0) if not isinstance(o.get('rot'), list) else 0)
    return spec


def render(nom, spec, dur):
    d = f'{OUT}/{nom}'; os.makedirs(d, exist_ok=True); mp4 = f'{OUT}/{nom}.mp4'
    if os.path.exists(mp4) and os.environ.get('REHACER') not in ('1', nom): return mp4
    sp = f'{d}/spec.json'; json.dump(sano(spec), open(sp, 'w'))
    subprocess.run(['node', f'{R3D}/render3d.js', sp, mp4, str(dur), '30'], check=True, cwd=R3D)
    return mp4


# ------------------------------------------------------------------ texturas
def terreno_png(d, barco=True, nieve=True, seed=3):
    """Relieve estilizado: un gran cono al fondo (macizo volcánico), lomas y, delante, una loma alargada con forma de barco."""
    os.makedirs(d, exist_ok=True); n = 1024; rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:n, 0:n] / n
    alt = 0.95 * np.exp(-(((x - 0.62) / 0.16) ** 2 + ((y - 0.16) / 0.13) ** 2))          # cono al fondo
    alt += 0.45 * np.exp(-(((x - 0.30) / 0.12) ** 2 + ((y - 0.22) / 0.10) ** 2))          # cono menor
    ruido = np.zeros((n, n))
    for o, a in ((6, 0.5), (24, 0.3), (96, 0.2)):
        r = rng.random((o, o)); ruido += a * np.asarray(Image.fromarray((r * 255).astype(np.uint8)).resize((n, n), Image.BICUBIC)) / 255
    alt += 0.18 * ruido
    if barco:   # loma alargada (≈ 3:1), proa estrecha: centrada en (0.5, 0.68)
        u = (x - 0.5) / 0.15; v = (y - 0.68) / 0.05
        anch = np.clip(1 - np.abs(u) ** 2.2, 0, 1)
        loma = np.exp(-(v / np.maximum(anch, 0.05)) ** 2) * anch
        alt += 0.30 * loma
    else:
        loma = np.zeros_like(alt)
    alt = np.clip(alt, 0, None); alt /= alt.max()
    Image.fromarray((alt * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)).save(f'{d}/relieve.png')
    base = np.stack([92 + 70 * alt, 70 + 52 * alt, 48 + 30 * alt], -1) * (0.8 + 0.4 * ruido[..., None])
    base = base * (1 - 0.35 * np.clip(loma * 3 - 2.2, 0, 1)[..., None] + 0.25 * np.clip(loma * 4 - 1, 0, 1)[..., None])
    if nieve:
        k = np.clip((alt - 0.62) / 0.12, 0, 1)[..., None]; base = base * (1 - k) + np.array([225, 222, 214]) * k
    Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).save(f'{d}/color.png')
    return dict(tipo='terreno', ancho=400, alto=400, seg=[384, 384], color='color.png', relieve='relieve.png', escala=70)


def madera_quemada_png(d, nom='quemada.png', seed=1):
    """Carbón de madera: fondo casi negro con vetas y grietas en «piel de cocodrilo»; brasas solo en algunas grietas."""
    os.makedirs(d, exist_ok=True); rng = np.random.default_rng(seed); h, w = 512, 1024
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    veta = 0.5 + 0.5 * np.sin(y / h * 2 * np.pi * 22 + np.sin(x / 70) * 1.6)
    # grietas: celdas alargadas (bordes de una retícula deformada)
    gx = (x + 18 * np.sin(y / 23)) / 46; gy = (y + 10 * np.sin(x / 61)) / 30 + np.floor((x + 18 * np.sin(y / 23)) / 46) * 0.5
    borde = np.minimum(np.abs(gx - np.round(gx)), np.abs(gy - np.round(gy)))
    grieta = np.clip(1 - borde / 0.06, 0, 1)
    r = rng.random((h // 16, w // 16)); r = np.asarray(Image.fromarray((r * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255
    c = 26 + 22 * veta * (0.6 + 0.6 * r)
    c = c * (1 - 0.8 * grieta)
    brasa = grieta * np.clip((r - 0.72) * 5, 0, 1) * 220
    col = np.stack([c + brasa, c * 0.82 + brasa * 0.32, c * 0.7 + brasa * 0.05], -1)
    Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).save(f'{d}/{nom}')


def estratos_png(d, nom='estratos.png'):
    os.makedirs(d, exist_ok=True); rng = np.random.default_rng(9); h, w = 512, 512
    y = np.linspace(0, 1, h)[:, None] * np.ones((1, w))
    capas = np.floor(y * 9 + 0.15 * np.sin(np.linspace(0, 6, w))[None, :])
    tono = (capas % 3)[..., None] * np.array([22, 17, 11]) - (capas % 2)[..., None] * np.array([14, 11, 8])
    base = np.array([96, 74, 50]) - y[..., None] * np.array([40, 32, 22]) + tono
    base = base * (0.85 + 0.3 * rng.random((h, w, 1)))
    Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).save(f'{d}/{nom}')


def alto(d, x, z, esc=70, ancho=400):
    """altura del terreno en (x, z): la misma que da el desplazamiento del shader"""
    a = np.asarray(Image.open(f'{d}/relieve.png')).astype(np.float32) / 255; n = a.shape[0]
    i = int(np.clip((z + ancho / 2) / ancho * (n - 1), 0, n - 1)); j = int(np.clip((x + ancho / 2) / ancho * (n - 1), 0, n - 1))
    v = float(a[i, j]); v = v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4   # el motor carga la textura como sRGB
    return v * esc


# ------------------------------------------------------------------ escenas (un plano por frase)
def a1():   # 0–1,9 · «¿Han encontrado el Arca de Noé?»: vuelo sobre montañas al atardecer hacia la loma
    d = f'{OUT}/a1'; T = terreno_png(d)
    objs = [T, dict(tipo='polvo', caja=[300, 60, 300], n=250, tam=0.25, centro=[0, 30, 60])]
    spec = dict(w=1920, h=1080, fondo='#6b4a34', niebla=[90, 330], amb=0.55, luz=2.2, luz_pos=[-200, 70, -40],
                cam=cam([(0, (0, 70, 260), (0, 34, -80)), (1.9, (0, 46, 165), (0, 16, 40))], fov=46), objetos=objs)
    return spec, 1.9


def a2():   # 1,9–4,8 · «No, al menos no todavía.»: rasante sobre la loma: solo tierra y roca
    d = f'{OUT}/a2'; T = terreno_png(d)
    objs = [T, dict(tipo='polvo', caja=[120, 30, 120], n=150, tam=0.15, centro=[0, 20, 72])]
    spec = dict(w=1920, h=1080, fondo='#6b4a34', niebla=[90, 330], amb=0.55, luz=2.2, luz_pos=[-200, 50, 80],
                cam=cam([(0, (-95, 34, 104), (10, 16, 72)), (2.9, (-80, 40, 118), (20, 14, 70))], fov=40), objetos=objs)
    return spec, 2.9


def a3():   # 4,8–9,5 · «noviembre de 2026, un equipo de búsqueda anunció esto»: equipo sin cara sube con faroles; torre de sondeo
    d = f'{OUT}/a3'; T = terreno_png(d)
    objs = [T]
    for i in range(4):
        x0 = -30 + i * 4.0; z0 = 84 + (i % 2) * 2.5; x1, z1 = x0 + 12, z0 - 8
        W = [dict(t=0, pos=[x0, alto(d, x0, z0) - 0.2, z0], rot=1.1), dict(t=4.7, pos=[x1, alto(d, x1, z1) - 0.2, z1], rot=1.0)]
        objs.append(dict(tipo='figura', escala=0.8, pos=W[0]['pos'], col=0x1b1612, col2=0x120e0b, piel=0x2a221c, poses=[[0, 'andar']], kf=W))
        objs.append(dict(tipo='luz', pos=[x0 + 0.8, W[0]['pos'][1] + 4.5, z0], col=0xffb45a, i=140, dist=30, parpadeo=True, bombilla=0.4,
                         kf=[dict(t=0, pos=[x0 + 0.8, W[0]['pos'][1] + 4.5, z0]), dict(t=4.7, pos=[x1 + 0.8, W[1]['pos'][1] + 4.5, z1])]))
    tx_, tz_ = -14, 80; tb = alto(d, tx_, tz_)
    for a in (0, 2.1, 4.2):
        objs.append(dict(tipo='cilindro', r=[0.15, 0.15], h=12, pos=[tx_ + math.cos(a) * 1.8, tb + 5.6, tz_ + math.sin(a) * 1.8],
                         rot=[-math.sin(a) * 0.16, 0, math.cos(a) * 0.16], col=0x6b5a44, rug=0.5))
    objs.append(dict(tipo='luz', pos=[tx_, tb + 12, tz_], col=0xffd28a, i=220, dist=60, bombilla=0.35))
    objs.append(dict(tipo='polvo', caja=[80, 30, 80], n=150, tam=0.12, centro=[-10, 22, 85]))
    spec = dict(w=1920, h=1080, fondo='#1a120e', niebla=[50, 240], amb=0.16, luz=0.7, luz_pos=[-200, 30, -60],
                cam=cam([(0, (-44, tb + 6, 104), (-22, tb + 2.5, 82)), (4.7, (-32, tb + 8, 102), (-10, tb + 4, 74))], fov=40), objetos=objs)
    return spec, 4.7


def a4():   # 9,5–16,2 · «Dos trozos de madera quemada, sacados a unos 9 metros…»: corte del terreno y sondeo que baja
    d = f'{OUT}/a4'; estratos_png(d); madera_quemada_png(d)
    objs = [dict(tipo='caja', size=[60, 40, 30], pos=[0, -20, 0], col=0xffffff, img='estratos.png', rug=1.0),
            dict(tipo='caja', size=[200, 1, 200], pos=[0, -40.5, 0], col=0x0b0907)]
    # tubo de sondeo que baja hasta −30
    objs.append(dict(tipo='caja', size=[3.0, 31, 0.3], pos=[0, -15.5, 15.05], col=0x050403, rug=1.0))   # el hueco del sondeo, en corte
    objs.append(dict(tipo='cilindro', r=[0.7, 0.7], h=40, pos=[0, 20, 15.6], col=0x9a948a, rug=0.3,
                     kf=[dict(t=0, pos=[0, 14, 15.6]), dict(t=4.2, pos=[0, -9, 15.6]), dict(t=6.7, pos=[0, -9, 15.6])]))
    for i, (x, rz) in enumerate(((-2.2, 0.3), (2.0, -0.2))):
        objs.append(dict(tipo='caja', size=[3.2, 1.1, 1.4], pos=[x, -30, 15.9], rot=[0, 0.3, rz], col=0xffffff, img='quemada.png',
                         rug=0.95, emis=0.25, emis_col=0xff6a2a, aparece=4.3 + i * 0.3))
    objs.append(dict(tipo='luz', pos=[0, -27, 20], col=0xff7a3a, i=90, dist=18, aparece=4.3, parpadeo=True))
    objs.append(dict(tipo='luz', pos=[-30, 30, 50], col=0xffd6a0, i=900, dist=160))
    spec = dict(w=1920, h=1080, fondo='#070505', niebla=[80, 260], amb=0.18, luz=0.35, luz_pos=[-60, 80, 80],
                cam=cam([(0, (-34, 10, 78), (0, -8, 15)), (3.6, (-16, -8, 56), (0, -18, 15)), (6.7, (-9, -23, 42), (0, -29.5, 15.5))], fov=40), objetos=objs)
    return spec, 6.7


def a5():   # 16,2–20,1 · «Según el propio equipo, tienen unos 4.300 años.»: los dos trozos sobre la mesa, bajo un flexo
    d = f'{OUT}/a5'; madera_quemada_png(d)
    objs = [dict(tipo='caja', size=[40, 1.2, 24], pos=[0, 0, 0], col=0x3a2a1c, rug=0.7),
            dict(tipo='caja', size=[200, 1, 200], pos=[0, -12, 0], col=0x0a0807),
            dict(tipo='caja', size=[7, 2.2, 2.8], pos=[-4.2, 1.7, 0.5], rot=[0, 0.4, 0], col=0xffffff, img='quemada.png', rug=0.95),
            dict(tipo='caja', size=[5.5, 1.8, 2.4], pos=[4.0, 1.5, -0.8], rot=[0, -0.3, 0.05], col=0xffffff, img='quemada.png', rug=0.95),
            dict(tipo='luz', pos=[2, 14, 6], col=0xffe2b0, i=600, dist=40, bombilla=0.5),
            dict(tipo='polvo', caja=[30, 14, 20], n=300, tam=0.15, centro=[0, 6, 0])]
    spec = dict(w=1920, h=1080, fondo='#050403', niebla=[30, 120], amb=0.08, luz=0.15, luz_pos=[30, 40, 30],
                cam=cam([(0, (-6, 12, 26), (0, 1.5, 0)), (3.9, (-2, 6.5, 13), (-1, 1.6, 0))], fov=38), objetos=objs)
    return spec, 3.9


def a6():   # 20,1–24,4 · «…una vieja cronología bíblica sitúa el diluvio.»: el agua sube entre las montañas
    d = f'{OUT}/a6'; T = terreno_png(d)
    objs = [T, dict(tipo='agua', size=[600, 600], pos=[0, 2, 0], col=0x3c5a68,
                    kf=[dict(t=0, pos=[0, -1, 0]), dict(t=4.3, pos=[0, 14, 0])]),
            dict(tipo='polvo', caja=[300, 120, 300], n=400, tam=0.2, centro=[0, 40, 80])]
    spec = dict(w=1920, h=1080, fondo='#3b4148', niebla=[90, 380], amb=0.5, luz=1.6, luz_pos=[100, 140, -100],
                cam=cam([(0, (70, 52, 230), (0, 14, 20)), (4.3, (40, 42, 190), (0, 18, 0))], fov=44), objetos=objs)
    return spec, 4.3


def a7():   # 24,4–28,65 · «¿Es la prueba… o una pista falsa más?»: el trozo, solo, en un haz de luz; la cámara gira
    d = f'{OUT}/a7'; madera_quemada_png(d)
    objs = [dict(tipo='caja', size=[8, 8, 8], pos=[0, -4, 0], col=0x2a1e14, rug=0.8),
            dict(tipo='caja', size=[200, 1, 200], pos=[0, -8.5, 0], col=0x060504),
            dict(tipo='caja', size=[6, 2.0, 2.6], pos=[0, 1.0, 0], rot=[0, 0.2, 0], col=0xffffff, img='quemada.png', rug=0.95, emis=0.15, emis_col=0xff6a2a),
            dict(tipo='luz', pos=[0, 18, 2], col=0xffd9a0, i=500, dist=40),
            dict(tipo='luz', pos=[-14, 3, -10], col=0xff3a2a, i=80, dist=30, aparece=2.1),
            dict(tipo='polvo', caja=[20, 20, 20], n=400, tam=0.12, centro=[0, 6, 0])]
    K = [(i * 4.25 / 6, (math.sin(i * 0.35) * 13, 5 + i * 0.2, math.cos(i * 0.35) * 13), (0, 1, 0)) for i in range(7)]
    spec = dict(w=1920, h=1080, fondo='#030202', niebla=[20, 80], amb=0.05, luz=0.1, luz_pos=[0, 40, 0], cam=cam(K, fov=36), objetos=objs)
    return spec, 4.25


def a8():   # 28,65–34,16 · «Vamos a separar lo que dice el texto, lo que cuenta la tradición y lo que muestran las pruebas.»
    d = f'{OUT}/a8'; madera_quemada_png(d)
    objs = [dict(tipo='caja', size=[200, 1, 200], pos=[0, -0.5, 0], col=0x1a120c, rug=0.9),
            dict(tipo='caja', size=[200, 60, 1], pos=[0, 30, -30], col=0x120c08, rug=1.0)]
    # tres atriles: el texto (rollo), la tradición (vela), las pruebas (madera)
    for x in (-14, 0, 14):
        objs.append(dict(tipo='caja', size=[5, 9, 5], pos=[x, 4.5, 0], col=0x3a2a1c, rug=0.8))
    objs.append(dict(tipo='cilindro', r=[1.1, 1.1], h=5.5, pos=[-14, 10.2, 0], rot=[0, 0, 1.5708], col=0xd9c49a, rug=0.9))   # rollo
    objs.append(dict(tipo='cilindro', r=[0.45, 0.45], h=3.2, pos=[0, 10.6, 0], col=0xe8dcc0, rug=0.6))                       # vela
    objs.append(dict(tipo='esfera', r=0.35, pos=[0, 12.6, 0], col=0xffc070, emis=3, emis_col=0xffb040))
    objs.append(dict(tipo='caja', size=[4.2, 1.4, 1.8], pos=[14, 9.7, 0], rot=[0, 0.3, 0], col=0xffffff, img='quemada.png', rug=0.95))
    for x, t0 in ((-14, 1.5), (0, 2.85), (14, 4.4)):
        objs.append(dict(tipo='luz', pos=[x, 22, 5], col=0xffd9a0, i=320, dist=30, aparece=t0))
    objs.append(dict(tipo='luz', pos=[0, 12.8, 0], col=0xffb050, i=40, dist=14, parpadeo=True))
    objs.append(dict(tipo='polvo', caja=[50, 26, 20], n=300, tam=0.12, centro=[0, 10, 2]))
    spec = dict(w=1920, h=1080, fondo='#040302', niebla=[40, 140], amb=0.05, luz=0.12, luz_pos=[0, 40, 40],
                cam=cam([(0, (0, 16, 46), (0, 8, 0)), (5.51, (0, 13, 34), (0, 9, 0))], fov=40), objetos=objs)
    return spec, 5.51


ESC = [('a1', a1), ('a2', a2), ('a3', a3), ('a4', a4), ('a5', a5), ('a6', a6), ('a7', a7), ('a8', a8)]
DUR = 34.16; LOGO_T = 28.65; LOGO_D = 1.5


def tx(t, a, b, y, s=96, c=PERG, f=FT):
    t = t.replace(':', '\\:').replace(',', '\\,').replace("'", '’')
    return (f"drawtext=fontfile={f}:text='{t}':fontsize={s}:fontcolor={c}:borderw=5:bordercolor=black@0.85:x=(w-tw)/2:y={y}:"
            f"alpha='min(1,(t-{a})/0.25)':enable='between(t,{a},{b})'")


def contador(n, a, b, y=380, s=200, vel=None, suf=''):
    vel = vel or max(10, n / 1.2)
    return (f"drawtext=fontfile={FT}:text='%{{eif\\:min({n}\\,max(1\\,floor((t-{a})*{vel})))\\:d}}{suf}':fontsize={s}:fontcolor={AMB}:"
            f"borderw=7:bordercolor=black:x=(w-tw)/2:y={y}:enable='between(t,{a},{b})'")


ROT = [tx('¿ENCONTRADA?', 0.25, 1.85, 140, 120, AMB),
       tx('NO.', 2.0, 4.7, 400, 220, PERG), tx('al menos, no todavía', 2.7, 4.7, 650, 56, PERG, FS),
       tx('NOVIEMBRE DE 2026', 5.4, 9.3, 120, 84, AMB), tx('un equipo de búsqueda', 6.9, 9.3, 230, 52, PERG, FS),
       tx('MADERA QUEMADA', 9.7, 11.6, 120, 88, AMB),
       contador(9, 11.9, 16.0, y=330, s=230, vel=6), tx('METROS BAJO TIERRA', 12.3, 16.0, 600, 72, PERG),
       tx('≈ 4.300 AÑOS', 17.6, 20.0, 380, 150, AMB), tx('según el propio equipo', 16.5, 20.0, 600, 56, PERG, FS),
       tx('EL DILUVIO', 22.4, 24.3, 140, 120, AMB), tx('según una vieja cronología bíblica', 21.0, 24.3, 290, 52, PERG, FS),
       tx('¿PRUEBA…', 24.8, 28.6, 300, 130, PERG), tx('…O PISTA FALSA?', 26.9, 28.6, 470, 120, AMB),
       tx('EL TEXTO', 30.2, 34.1, 150, 72, AMB), tx('LA TRADICIÓN', 31.5, 34.1, 240, 72, PERG), tx('LAS PRUEBAS', 33.0, 34.1, 330, 72, AMB),
       f"drawtext=fontfile={FS}:text='RECREACIÓN 3D':fontsize=30:fontcolor=white@0.8:x=w-tw-40:y=h-60"]


def logo_frames(d, D=LOGO_D, fps=30):
    """Logo original (avatar) en círculo con aro dorado; entra con escala y sale con fundido. Capa RGBA por fotograma."""
    from PIL import ImageDraw
    os.makedirs(d, exist_ok=True); W, Hh = 1920, 1080
    av = Image.open(LOGO).convert('RGBA')
    m = Image.new('L', av.size, 0); ImageDraw.Draw(m).ellipse((0, 0, av.size[0] - 1, av.size[1] - 1), fill=255); av.putalpha(m)
    n = round(D * fps)
    for i in range(n):
        u = i / fps; a = min(1, u / 0.2) * min(1, (D - u) / 0.3)
        k = min(1, u / 0.35); sc = 1.25 - 0.25 * (1 - (1 - k) ** 3)
        im = Image.new('RGBA', (W, Hh), (0, 0, 0, int(185 * a)))
        sz = int(520 * sc); l = av.resize((sz, sz), Image.LANCZOS)
        if a < 1: l.putalpha(l.getchannel('A').point(lambda v: int(v * a)))
        im.alpha_composite(l, ((W - sz) // 2, (Hh - sz) // 2 - 20))
        dr = ImageDraw.Draw(im); r = sz // 2 + 16; cx, cy = W // 2, Hh // 2 - 20
        ang = 360 * min(1, u / 0.6)
        dr.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + ang, fill=(226, 180, 90, int(255 * a)), width=6)
        im.save(f'{d}/l{i:03d}.png')
    return f'{d}/l%03d.png'


def sfx_logo(sal):
    """golpe grave + brillo corto (sintetizado, sin material de terceros)"""
    expr = "0.55*sin(2*PI*55*t)*exp(-6*t)+0.25*sin(2*PI*880*t)*exp(-9*t)*sin(2*PI*3*t)+0.18*sin(2*PI*1320*t)*exp(-12*t)"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f"aevalsrc='{expr}':s=48000:d=1.4", '-af', 'afade=t=out:st=0.9:d=0.5,aformat=channel_layouts=stereo', sal], check=True)
    return sal


def montar():
    clips = [f'{OUT}/{n}.mp4' for n, _ in ESC]
    lst = f'{OUT}/lista.txt'; open(lst, 'w').write(''.join(f"file '{c}'\n" for c in clips))
    crudo = f'{OUT}/crudo.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', crudo], check=True)
    lf = logo_frames(f'{OUT}/logo'); sx = sfx_logo(f'{OUT}/logo_sfx.wav')
    vf = ','.join([f"lut3d={LUT}", "eq=gamma=1.04:saturation=1.0", "tmix=frames=3:weights='1 2 1'", "noise=alls=5:allf=t"] + ROT)
    sal = f'{OUT}/arca_v3d_premix.mkv'
    fc = (f"[0:v]trim=0:{DUR},setpts=PTS-STARTPTS,fps=30,{vf}[g];"
          f"[2:v]setpts=PTS-STARTPTS+{LOGO_T}/TB[lg];[g][lg]overlay=eof_action=pass:enable='between(t,{LOGO_T},{LOGO_T + LOGO_D})'[h];"
          f"[1:v]trim=start={DUR},setpts=PTS-STARTPTS,fps=30[r];[h][r]concat=n=2:v=1:a=0,format=yuv420p[v];"
          f"[3:a]adelay={int(LOGO_T * 1000)}|{int(LOGO_T * 1000)},volume=0.35[s];[1:a][s]amix=inputs=2:duration=first:normalize=0[a]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', crudo, '-i', FINAL, '-framerate', '30', '-i', lf, '-i', sx, '-filter_complex', fc,
                    '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-c:a', 'pcm_s16le', sal], check=True)
    # pico real: limitador sobremuestreado (como la v3c) y AAC
    wav = f'{OUT}/a.wav'; out = f'{S}/m2l/arca/arca_v3d_MOTOR2_AUDIO-OK.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', sal, '-vn', '-af', 'aresample=192000,alimiter=limit=0.72:attack=0.5:release=80:level=disabled,aresample=48000', '-c:a', 'pcm_s16le', wav], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', sal, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
    return out


if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'todo'
    if m in ('render', 'todo'):
        for n, f in ESC:
            spec, dur = f(); print(n, render(n, spec, dur), flush=True)
    if m in ('montar', 'todo'):
        print(montar())
