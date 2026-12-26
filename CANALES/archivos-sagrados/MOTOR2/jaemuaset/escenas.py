"""Escenas 3D de recreación del piloto (motor three.js local: peli/3d). Todo va rotulado «RECREACIÓN» en el render.
Texturas procedurales propias (roca, granito rosa, banda de jeroglíficos genéricos ilegibles, adobe, tablero de senet).
Sin personas ni maniquíes (D-055). Formas: sarcófagos de caja (su forma real), vasos canopos y piezas de senet por perfil de torno.
uso: python3 escenas.py [nombre ...]  → clips/esc_NOMBRE.mp4"""
import os, sys, json, math, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

S = '/tmp/claude-0/s/239389360154/scratchpad'
R3D = f'{S}/peli/3d'; OUT = f'{S}/jaem/esc'; CL = f'{S}/jaem/clips'
os.makedirs(OUT, exist_ok=True); os.makedirs(CL, exist_ok=True)


def cam(keys, fov=40): return [dict(t=t, pos=list(p), look=list(l), fov=fov, rot=0) for t, p, l in keys]


def ruido(h, w, oct_=((8, .5), (32, .3), (128, .2)), seed=1):
    rng = np.random.default_rng(seed); n = np.zeros((h, w), np.float32)
    for o, a in oct_:
        r = rng.random((max(2, h * o // w), o)).astype(np.float32)
        n += a * np.asarray(Image.fromarray((r * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255
    return n


def tex_roca(d, nom='roca.png', base=(150, 128, 98), seed=2):
    n = ruido(1024, 1024, seed=seed); g = ruido(1024, 1024, ((64, .6), (256, .4)), seed + 5)
    c = np.stack([base[0] * (0.55 + 0.6 * n), base[1] * (0.55 + 0.6 * n), base[2] * (0.55 + 0.6 * n)], -1) * (0.85 + 0.3 * g[..., None])
    # marcas de cincel horizontales
    y = np.arange(1024)[:, None]; c *= (0.92 + 0.08 * np.sin(y / 7 + n * 6))[..., None]
    Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(f'{d}/{nom}')


def tex_granito(d, nom='granito.png', seed=3):
    rng = np.random.default_rng(seed); h = w = 1024
    base = np.stack([np.full((h, w), 178.), np.full((h, w), 120.), np.full((h, w), 112.)], -1)
    n = ruido(h, w, seed=seed); base *= (0.8 + 0.35 * n[..., None])
    for col, frac in (((40, 34, 36), .07), ((235, 225, 220), .05), ((120, 70, 64), .10)):
        m = rng.random((h, w)) < frac; base[m] = base[m] * 0.4 + np.array(col) * 0.6
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
    # banda tallada con signos GENÉRICOS (no es un texto real legible)
    dr = ImageDraw.Draw(im); r = random.Random(seed)
    for y0 in (90, 860):
        dr.rectangle((40, y0, 984, y0 + 80), outline=(110, 60, 52), width=4)
        x = 60
        while x < 960:
            k = r.randint(0, 4); c = (96, 52, 46)
            if k == 0: dr.ellipse((x, y0 + 18, x + 36, y0 + 62), outline=c, width=5)
            elif k == 1: dr.line((x + 18, y0 + 14, x + 18, y0 + 66), fill=c, width=6)
            elif k == 2: dr.arc((x, y0 + 14, x + 40, y0 + 66), 180, 360, fill=c, width=5)
            elif k == 3: dr.polygon([(x, y0 + 64), (x + 20, y0 + 16), (x + 40, y0 + 64)], outline=c)
            else: dr.line((x, y0 + 40, x + 40, y0 + 40), fill=c, width=6)
            x += 52
    im.save(f'{d}/{nom}')


def tex_adobe(d, nom='adobe.png'):
    im = Image.new('RGB', (1024, 1024), (120, 92, 62)); dr = ImageDraw.Draw(im); n = ruido(1024, 1024, seed=9)
    for row in range(16):
        off = 32 if row % 2 else 0
        for col in range(-1, 9):
            x0 = col * 128 + off; y0 = row * 64
            v = int(18 * (n[min(1023, y0 + 10), max(0, min(1023, x0 + 10))] - 0.5))
            dr.rectangle((x0 + 3, y0 + 3, x0 + 124, y0 + 60), fill=(128 + v, 98 + v, 66 + v))
    a = np.asarray(im).astype(np.float32) * (0.85 + 0.3 * n[..., None]); Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(f'{d}/{nom}')


def tex_senet(d, nom='senet.png'):
    im = Image.new('RGB', (1500, 500), (176, 132, 82)); dr = ImageDraw.Draw(im)
    for r in range(3):
        for c in range(10):
            x0, y0 = 20 + c * 146, 20 + r * 154; dr.rectangle((x0, y0, x0 + 140, y0 + 148), fill=(196, 152, 98), outline=(90, 58, 30), width=6)
    a = np.asarray(im).astype(np.float32) * (0.85 + 0.3 * ruido(500, 1500, seed=4)[..., None]); Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(f'{d}/{nom}')


CANOPO = [[0, 0], [1.1, 0], [1.5, 0.6], [1.7, 1.8], [1.6, 3.2], [1.2, 3.8], [1.25, 4.0], [1.0, 4.4], [0.5, 4.8], [0, 4.9]]
PEON = [[0, 0], [0.6, 0], [0.5, 0.3], [0.3, 0.9], [0.45, 1.3], [0.2, 1.5], [0, 1.55]]
CONO = [[0, 0], [0.55, 0], [0.4, 0.5], [0.15, 1.6], [0, 1.7]]


def sarcofago(x, y, z, col=0xffffff, img='granito.png', rot=0.0, esc=1.0):
    L, A, Al = 9.0 * esc, 4.2 * esc, 4.0 * esc
    return [dict(tipo='caja', size=[L, Al, A], pos=[x, y + Al / 2, z], rot=[0, rot, 0], col=col, img=img, rug=0.45, met=0.05),
            dict(tipo='caja', size=[L * 1.04, 0.9 * esc, A * 1.06], pos=[x, y + Al + 0.45 * esc, z], rot=[0, rot, 0], col=col, img=img, rug=0.4, met=0.05)]


def sano(spec):
    for o in spec['objetos']:
        for k in o.get('kf', []): k.setdefault('rot', 0)
    return spec


def render(nom, spec, dur):
    d = f'{OUT}/{nom}'; os.makedirs(d, exist_ok=True); mp4 = f'{CL}/esc_{nom}.mp4'
    sp = f'{d}/spec.json'; json.dump(sano(spec), open(sp, 'w'))
    subprocess.run(['node', f'{R3D}/render3d.js', sp, mp4, str(dur), '30'], check=True, cwd=R3D)
    return mp4


def galeria_explosion():
    d = f'{OUT}/galeria_explosion'; os.makedirs(d, exist_ok=True); tex_roca(d); tex_granito(d)
    objs = [dict(tipo='caja', size=[14, 1, 140], pos=[0, -0.5, -50], col=0xffffff, img='roca.png', rug=1),
            dict(tipo='caja', size=[1, 14, 140], pos=[-7, 7, -50], col=0xffffff, img='roca.png', rug=1),
            dict(tipo='caja', size=[1, 14, 140], pos=[7, 7, -50], col=0xffffff, img='roca.png', rug=1),
            dict(tipo='caja', size=[14, 1, 140], pos=[0, 13.5, -50], col=0xffffff, img='roca.png', rug=1),
            dict(tipo='caja', size=[9, 9, 6], pos=[0, 4.5, -58], col=0xffffff, img='roca.png', rug=1,   # la roca que tapa el paso
                 kf=[dict(t=0, pos=[0, 4.5, -58]), dict(t=1.25, pos=[0, 4.5, -58]), dict(t=1.4, pos=[0, -30, -58])])]
    for z in (-20, -36):   # nichos laterales con sarcófagos
        objs += sarcofago(-11, 0, z, rot=math.pi / 2, esc=0.8) + sarcofago(11, 0, z, rot=math.pi / 2, esc=0.8)
        objs += [dict(tipo='caja', size=[6, 9, 10], pos=[-10, 4.5, z], col=0x0e0a07, rug=1), dict(tipo='caja', size=[6, 9, 10], pos=[10, 4.5, z], col=0x0e0a07, rug=1)]
    objs += [dict(tipo='luz', pos=[1.5, 6, -8], col=0xffb060, i=180, dist=40, parpadeo=True, bombilla=0.25),
             dict(tipo='luz', pos=[0, 5, -54], col=0xfff0c0, i=6000, dist=90, destello=1.25),
             dict(tipo='polvo', caja=[12, 12, 40], n=900, tam=0.10, centro=[0, 1, -40]),
             dict(tipo='haz', pos=[2, 13, -12], r=3, h=13, opac=0.06)]
    K = [(0, (0, 5.5, 4), (0, 4.5, -58)), (1.2, (0, 5.2, -10), (0, 4.5, -58)), (1.35, (0.3, 5.6, -10.5), (0, 4.5, -58)), (3.6, (0, 4.8, -30), (0, 3, -60))]
    return dict(w=1920, h=1080, fondo='#050302', niebla=[10, 70], amb=0.05, luz=0.05, luz_pos=[0, 40, 0], cam=cam(K, 44), objetos=objs), 3.6


def pozo_descenso():
    d = f'{OUT}/pozo_descenso'; os.makedirs(d, exist_ok=True); tex_roca(d, base=(168, 142, 104)); tex_granito(d)
    objs = []
    for sx, sz in ((-3.2, 0), (3.2, 0)): objs.append(dict(tipo='caja', size=[0.6, 40, 7], pos=[sx, -6, sz], col=0xffffff, img='roca.png', rug=1))
    for sz in (-3.2, 3.2): objs.append(dict(tipo='caja', size=[7, 40, 0.6], pos=[0, -6, sz], col=0xffffff, img='roca.png', rug=1))
    objs += [dict(tipo='caja', size=[30, 0.6, 30], pos=[0, -26, 0], col=0xffffff, img='roca.png', rug=1)]
    objs += sarcofago(4, -25.7, 6, col=0xffffff, img='granito.png', rot=0.2, esc=0.7)
    objs += [dict(tipo='luz', pos=[0, 12, 0], col=0xfff2d8, i=600, dist=60),
             dict(tipo='haz', pos=[0, 14, 0], r=3.2, h=40, opac=0.07),
             dict(tipo='luz', pos=[1, 0, 1], col=0xffb060, i=120, dist=18, parpadeo=True,
                  kf=[dict(t=0, pos=[1, 8, 1]), dict(t=4.0, pos=[1, -21, 1])]),
             dict(tipo='polvo', caja=[6, 36, 6], n=600, tam=0.06, centro=[0, -24, 0])]
    K = [(0, (0, 13, 0.4), (0, -26, 0)), (4.0, (0.2, -18, 0.6), (3, -25, 5))]
    return dict(w=1920, h=1080, fondo='#060403', niebla=[8, 60], amb=0.06, luz=0.05, luz_pos=[0, 60, 0], cam=cam(K, 50), objetos=objs), 4.0


def camara(sellada=False):
    nom = 'camara_sellada' if sellada else 'camara'
    d = f'{OUT}/{nom}'; os.makedirs(d, exist_ok=True); tex_roca(d, base=(160, 136, 100)); tex_granito(d); tex_adobe(d)
    objs = [dict(tipo='caja', size=[40, 1, 30], pos=[0, -0.5, 0], col=0xffffff, img='roca.png', rug=1),
            dict(tipo='caja', size=[40, 14, 1], pos=[0, 7, -12], col=0xffffff, img='roca.png', rug=1),
            dict(tipo='caja', size=[1, 14, 30], pos=[-14, 7, 0], col=0xffffff, img='roca.png', rug=1),
            dict(tipo='caja', size=[1, 14, 30], pos=[14, 7, 0], col=0xffffff, img='roca.png', rug=1),
            dict(tipo='caja', size=[40, 1, 30], pos=[0, 13.5, 0], col=0xffffff, img='roca.png', rug=1)]
    if not sellada:
        objs += sarcofago(-5.5, 0, -4, rot=0.0, esc=0.85) + sarcofago(5.5, 0, -4, rot=0.0, esc=0.85)
        objs += [dict(tipo='haz', pos=[-2, 13.4, 3], r=4, h=14, rot=[0.15, 0, 0.1], opac=0.07),
                 dict(tipo='luz', pos=[-2, 12, 4], col=0xfff0d0, i=420, dist=40)]
        K = [(0, (-12, 6, 13), (-3, 2.5, -4)), (4.0, (9, 5.5, 11), (4, 2.5, -4))]
    else:
        objs += [dict(tipo='caja', size=[7, 9, 1.2], pos=[0, 4.5, 11.5], col=0xffffff, img='adobe.png', rug=1)]   # puerta tapiada
        objs += sarcofago(0, 0, -5, img='roca.png', esc=0.9)
        for i, x in enumerate((-7, -5.6, 5.6, 7)):
            objs.append(dict(tipo='torno', perfil=CANOPO, pos=[x, 0, 4 + (i % 2) * 1.2], col=0xe8e0cc, rug=0.35, esc=0.6))
        objs += [dict(tipo='luz', pos=[0, 5, 9], col=0xffb060, i=200, dist=30, parpadeo=True, bombilla=0.2),
                 dict(tipo='polvo', caja=[26, 12, 22], n=700, tam=0.07, centro=[0, 0, 0]),
                 dict(tipo='haz', pos=[0, 9, 11], r=2.5, h=16, rot=[1.25, 0, 0], opac=0.06)]
        K = [(0, (0, 5, 10), (0, 3, -5)), (4.0, (-6, 4, 2), (0, 2.5, -5))]
    return dict(w=1920, h=1080, fondo='#050302', niebla=[12, 60], amb=0.06, luz=0.05, luz_pos=[0, 40, 20], cam=cam(K, 42), objetos=objs), 4.0


def senet():
    d = f'{OUT}/senet'; os.makedirs(d, exist_ok=True); tex_senet(d); tex_roca(d)
    objs = [dict(tipo='caja', size=[60, 1, 60], pos=[0, -1.5, 0], col=0xffffff, img='roca.png', rug=1),
            dict(tipo='caja', size=[15, 1.6, 5], pos=[0, 0.8, 0], col=0xffffff, img='senet.png', rug=0.6)]
    r = random.Random(3)
    for i in range(7):
        x = -6.5 + r.randint(0, 9) * 1.46; z = -1.55 + r.randint(0, 2) * 1.55
        objs.append(dict(tipo='torno', perfil=PEON if i % 2 else CONO, pos=[x, 1.6, z], col=0x2a1c12 if i % 2 else 0xe8dcc0, rug=0.4, esc=0.8))
    objs += [dict(tipo='luz', pos=[3, 9, 6], col=0xffb060, i=260, dist=30, parpadeo=True, bombilla=0.25),
             dict(tipo='luz', pos=[-10, 4, -8], col=0x6070a0, i=40, dist=30),
             dict(tipo='polvo', caja=[20, 8, 10], n=300, tam=0.05, centro=[0, 2, 0])]
    K = [(0, (-9, 6, 9), (0, 1.2, 0)), (4.0, (6, 3.5, 6), (1, 1.2, 0))]
    return dict(w=1920, h=1080, fondo='#030202', niebla=[8, 40], amb=0.05, luz=0.05, luz_pos=[0, 20, 0], cam=cam(K, 36), objetos=objs), 4.0


ESC = {'galeria_explosion': galeria_explosion, 'pozo_descenso': pozo_descenso, 'camara': lambda: camara(False),
       'camara_sellada': lambda: camara(True), 'senet': senet}

if __name__ == '__main__':
    for n in (sys.argv[1:] or ESC):
        spec, dur = ESC[n](); print(n, render(n, spec, dur), flush=True)
