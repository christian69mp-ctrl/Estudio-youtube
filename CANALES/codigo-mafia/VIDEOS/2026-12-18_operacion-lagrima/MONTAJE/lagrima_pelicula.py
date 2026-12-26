"""Gancho «película 3D» de Operación Lágrima (0:00–0:30,7) + logo original. Uso: python3 lagrima_pelicula.py
Reglas: no se enseña cómo se fabrica una cebolla falsa (solo que dentro había un paquete); el aeropuerto es «según la prensa»; sin caras ni uniformes."""
import os, sys, math, random
AQUI = os.path.dirname(os.path.abspath(__file__))
H = os.path.abspath(os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/montaje'))
sys.path.insert(0, H)
import pelicula as PL
from pelicula import E, cam, tx, contador, recreacion

OUT = os.path.join(AQUI, 'pelicula'); os.makedirs(OUT, exist_ok=True)
FIG = 2.3
CEB = 0xb87a34


def textura_cebolla(d):
    """Piel de cebolla: dorado-cobrizo con vetas verticales (meridianos) y polos más oscuros. Equirectangular 1024×512."""
    import numpy as np
    from PIL import Image
    os.makedirs(d, exist_ok=True); rng = np.random.default_rng(7)
    h, w = 512, 1024; y = np.linspace(0, 1, h)[:, None]; x = np.linspace(0, 1, w)[None, :]
    vetas = 0.5 + 0.5 * np.sin(x * 2 * np.pi * 26 + np.sin(y * 9) * 0.8)
    vetas = vetas ** 6
    ruido = rng.normal(0, 1, (h // 8, w // 8)).astype(np.float32)
    ruido = np.asarray(Image.fromarray(np.uint8(np.clip(ruido * 25 + 128, 0, 255))).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255
    polo = np.clip(np.abs(y - 0.5) * 2, 0, 1) ** 3
    base = np.stack([196 + 0 * x, 128 + 0 * x, 58 + 0 * x], -1) * (0.85 + 0.3 * ruido[..., None])
    col = base * (1 - 0.35 * vetas[..., None]) * (1 - 0.45 * polo[..., None]) + np.array([90, 50, 20]) * 0.25 * vetas[..., None]
    Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).save(os.path.join(d, 'cebolla.png'))


def cebolla(x, y, z, r=3.0, **k):
    return dict(tipo='esfera', r=r, pos=[x, y, z], col=k.pop('col', 0xffffff), img='cebolla.png', rug=0.8, sy=0.86, **k)


def l1():
    textura_cebolla(os.path.join(OUT, 'l1'))   # 0–4.13 · dentro de un contenedor con sacos y cebollas
    objs = [dict(tipo='caja', size=[44, 1, 130], pos=[0, -0.5, -60], col=0x4d4a44),
            dict(tipo='caja', size=[1, 28, 130], pos=[-22, 14, -60], col=0x2f5d7c, rug=0.5, met=0.4),
            dict(tipo='caja', size=[1, 28, 130], pos=[22, 14, -60], col=0x2f5d7c, rug=0.5, met=0.4),
            dict(tipo='caja', size=[44, 1, 130], pos=[0, 28, -60], col=0x284f69),
            dict(tipo='caja', size=[44, 28, 1], pos=[0, 14, -125], col=0x284f69)]
    rng = random.Random(2)
    for z in range(-120, -8, 8):
        for lado in (-1, 1):
            for k in range(3):
                objs.append(dict(tipo='caja', size=[9, 5.5, 7], pos=[lado * 15 + rng.uniform(-1, 1), 3 + k * 5.6, z + rng.uniform(-1, 1)],
                                 col=rng.choice([0xa7783f, 0x9c6e38, 0xb08446]), rug=1.0))
    for i in range(40):
        objs.append(cebolla(rng.uniform(-8, 8), 1.8, rng.uniform(-30, 4), r=rng.uniform(1.6, 2.2)))
    objs.append(dict(tipo='luz', pos=[4, 14, 30], col=0xdfe9ff, i=1600, dist=160, kf=[dict(t=0, pos=[4, 14, 30]), dict(t=4.2, pos=[2, 12, -30])]))
    objs.append(dict(tipo='polvo', caja=[40, 26, 120], n=500, tam=0.3, centro=[0, 14, -60]))
    spec = dict(w=1920, h=1080, fondo='#030405', niebla=[60, 200], amb=0.1, luz=0.2, cam=cam([(0, (0, 13, 34), (0, 8, -60)), (4.13, (1, 9, -22), (0, 4, -90))], fov=46), objetos=objs)
    return spec, 4.13


def l2():   # 4.13–6.77 · nave con el camión y palés: 20 toneladas
    d = os.path.join(OUT, 'l2'); spec = E.diorama_nave(d, cam=[(0, (0, 30, 80), (0, 10, 20))])
    spec['cam'] = cam([(0, (20, 24, 70), (0, 10, 30)), (2.64, (-150, 120, 190), (0, 8, 20))], fov=44)
    return spec, 2.64


def l3():
    textura_cebolla(os.path.join(OUT, 'l3'))   # 6.77–11.17 · montón de cebollas: una es distinta
    rng = random.Random(5); objs = [dict(tipo='caja', size=[200, 1, 200], pos=[0, -0.5, 0], col=0x2a2622),
                                    dict(tipo='caja', size=[40, 2, 30], pos=[0, 1, 0], col=0x8b6a3e)]
    for i in range(90):
        a = rng.uniform(0, 2 * math.pi); rr = rng.uniform(0, 14) ** 0.9
        x, z = rr * math.cos(a), rr * math.sin(a) * 0.8; y = 4 + max(0, 9 - rr * 0.65) + rng.uniform(-0.5, 0.5)
        objs.append(cebolla(x, y, z, r=rng.uniform(2.6, 3.2)))
    objs.append(cebolla(2, 13.5, 6, r=3.1, kf=[dict(t=0, pos=[2, 13.5, 6]), dict(t=1.9, pos=[2, 13.5, 6]), dict(t=2.6, pos=[2, 18, 8])]))
    objs.append(dict(tipo='luz', pos=[2, 22, 10], col=0xff3a2a, i=500, dist=30, aparece=2.0))
    objs.append(dict(tipo='luz', pos=[-30, 50, 40], col=0xffc88a, i=1400, dist=180))
    spec = dict(w=1920, h=1080, fondo='#050403', niebla=[80, 260], amb=0.18, luz=0.4, luz_pos=[-80, 120, 60],
                cam=cam([(0, (-40, 40, 60), (0, 8, 0)), (2.0, (-14, 26, 40), (0, 12, 4)), (4.4, (6, 21, 22), (2, 17, 8))], fov=40), objetos=objs)
    return spec, 4.4


def l4():
    textura_cebolla(os.path.join(OUT, 'l4'))   # 11.17–16.75 · la cebolla se abre: dentro, un paquete (sin detalles de cómo se hace)
    S = 2.52
    objs = [dict(tipo='caja', size=[200, 1, 200], pos=[0, -0.5, 0], col=0x0e0d0c),
            cebolla(0, 10, 0, r=8, tf=S, kf=[dict(t=0, pos=[0, 10, 0], rot=0), dict(t=S, pos=[0, 10, 0], rot=1.4)]),
            dict(tipo='esfera', media=True, r=8, pos=[0, 10, 0], col=0xffffff, img='cebolla.png', rug=0.75, sy=0.86, aparece=S,
                 kf=[dict(t=S, pos=[0, 10, 0], rot=1.4, rx=0), dict(t=S + 1.2, pos=[0, 20, -4], rot=1.6, rx=-0.6)]),
            dict(tipo='esfera', media=True, r=8, pos=[0, 10, 0], col=0xffffff, img='cebolla.png', rug=0.75, sy=0.86, aparece=S,
                 kf=[dict(t=S, pos=[0, 10, 0], rot=1.4, rx=math.pi), dict(t=S + 1.2, pos=[0, 3, 3], rot=1.2, rx=math.pi + 0.4)]),
            dict(tipo='caja', size=[6, 4, 6], pos=[0, 10, 0], col=0xf2f2ee, rug=0.4, emis=0.25, emis_col=0xffffff, aparece=S + 0.15,
                 kf=[dict(t=S, pos=[0, 10, 0], rot=0), dict(t=5.58, pos=[0, 11, 0], rot=0.8)]),
            dict(tipo='luz', pos=[18, 30, 22], col=0xfff0d8, i=1500, dist=90), dict(tipo='luz', pos=[-20, 14, -10], col=0x6688ff, i=600, dist=80)]
    spec = dict(w=1920, h=1080, fondo='#020203', amb=0.12, luz=0.3, cam=cam([(0, (0, 14, 40), (0, 10, 0)), (2.5, (6, 13, 30), (0, 10, 0)), (5.58, (-10, 16, 24), (0, 11, 0))], fov=36), objetos=objs)
    return spec, 5.58


def l5():   # 16.75–19.13 · cien kilos (paquetes) · seis detenidos
    objs = [dict(tipo='caja', size=[300, 1, 200], pos=[0, -0.5, 0], col=0x1b1c1f)]
    k = 0
    for fila in range(4):
        for col in range(6):
            for alto in range(2):
                objs.append(dict(tipo='caja', size=[6, 3, 4.5], pos=[-16 + col * 6.4, 1.6 + alto * 3.2, -6 + fila * 4.8], col=0xeeeeea, rug=0.5, aparece=0.05 * k)); k += 1
    for i in range(6):
        objs.append(dict(tipo='figura', escala=FIG, pos=[-30 + i * 12, 0, -30], rot=0, col=0x15181e, aparece=1.16 + i * 0.1, pose='esposado'))
    objs += [dict(tipo='luz', pos=[0, 40, 20], col=0xffffff, i=1200, dist=120), dict(tipo='luz', pos=[-40, 20, -40], col=0x4466ff, i=500, dist=90)]
    spec = dict(w=1920, h=1080, fondo='#030304', niebla=[100, 300], amb=0.15, luz=0.3,
                cam=cam([(0, (0, 30, 40), (0, 4, 0)), (1.1, (0, 24, 36), (0, 6, -6)), (2.38, (0, 22, 46), (0, 9, -18))], fov=44), objetos=objs)
    return spec, 2.38


def l6():   # 19.13–26.25 · aeropuerto (según la prensa): iba a irse de España
    d = os.path.join(OUT, 'l6'); os.makedirs(d, exist_ok=True)
    PL.png_texto(os.path.join(d, 'puerta.png'), 'PUERTA  B 34', w=900, h=200, fondo=(18, 20, 26), col=(255, 205, 0), tam=90)
    objs = [dict(tipo='caja', size=[500, 1, 200], pos=[0, -0.5, 0], col=0x8a8d92, rug=0.25, met=0.4),
            dict(tipo='caja', size=[500, 60, 1], pos=[0, 30, -70], col=0x9fc1df, rug=0.1, met=0.6, emis=0.35, emis_col=0x8fb0d8),
            dict(tipo='caja', size=[40, 9, 1], pos=[70, 46, -68], img='puerta.png', emis=0.9, emis_col=0xffffff, col=0xffffff),
            dict(tipo='cilindro', r=[9, 9], h=200, pos=[0, 26, -140], rot=[0, 0, math.pi / 2], col=0xe9ecef, rug=0.4),
            dict(tipo='caja', size=[50, 2, 140], pos=[10, 22, -140], col=0xdfe3e7)]
    for k in range(8):
        objs.append(dict(tipo='caja', size=[24, 5, 6], pos=[-160 + k * 45, 2.5, -40], col=0x2a2f38))
        objs.append(dict(tipo='luz', pos=[-160 + k * 45, 55, 0], col=0xeef4ff, i=420, dist=90))
    W = [dict(t=0, pos=[-150, 0, 10], rot=math.pi / 2), dict(t=3.2, pos=[-20, 0, 10], rot=math.pi / 2)]
    objs.append(dict(tipo='figura', escala=FIG, pos=[-150, 0, 10], col=0x1a1d24, poses=[[0, 'andar'], [3.4, 'esposado']], kf=W))
    objs.append(dict(tipo='caja', size=[6, 9, 3], pos=[-150, 4.5, 16], col=0x5a1f1f, kf=[dict(t=0, pos=[-150, 4.5, 16]), dict(t=3.2, pos=[-20, 4.5, 16])]))
    for x, z, rr in ((4, 0, -math.pi / 2), (-12, 26, math.pi)):
        objs.append(dict(tipo='figura', escala=FIG, pos=[x + 30, 0, z + 30], col=0x0d0f13, piel=0x6d625a, aparece=3.0, rot=rr,
                         kf=[dict(t=3.0, pos=[x + 30, 0, z + 30], rot=rr), dict(t=3.8, pos=[x, 0, z], rot=rr)], poses=[[0, 'andar'], [3.8, 'quieto']]))
    spec = dict(w=1920, h=1080, fondo='#0a0d12', niebla=[180, 520], amb=0.35, luz=0.5, hemi=[0xcfe0ff, 0x30343a, 0.5],
                cam=cam([(0, (-150, 18, 70), (-130, 10, 10)), (3.2, (-40, 16, 66), (-20, 10, 10)), (7.12, (12, 10, 44), (-16, 12, 8))], fov=40), objetos=objs)
    return spec, 7.12


def l7():
    textura_cebolla(os.path.join(OUT, 'l7'))   # 26.25–30.7 · una cebolla cortada… y una lágrima
    C = 1.0
    objs = [dict(tipo='caja', size=[200, 1, 200], pos=[0, -0.5, 0], col=0x151210),
            dict(tipo='caja', size=[40, 2, 26], pos=[0, 1, 0], col=0x8b6a3e, rug=0.8),
            cebolla(0, 8, 0, r=6, tf=C),
            dict(tipo='esfera', media=True, r=6, pos=[0, 8, 0], col=0xffffff, img='cebolla.png', rug=0.75, sy=0.86, aparece=C,
                 kf=[dict(t=C, pos=[0, 8, 0], rot=0, rz=math.pi / 2), dict(t=C + 0.8, pos=[-3, 7, 0], rot=0, rz=math.pi / 2 + 0.3)]),
            dict(tipo='esfera', media=True, r=6, pos=[0, 8, 0], col=0xffffff, img='cebolla.png', rug=0.75, sy=0.86, aparece=C,
                 kf=[dict(t=C, pos=[0, 8, 0], rot=0, rz=-math.pi / 2), dict(t=C + 0.8, pos=[3, 7, 0], rot=0, rz=-math.pi / 2 - 0.3)]),
            dict(tipo='caja', size=[0.6, 22, 5], pos=[0, 30, 0], col=0xc8ccd2, rug=0.2, met=0.9,
                 kf=[dict(t=0, pos=[0, 30, 0]), dict(t=0.25, pos=[0, 30, 0]), dict(t=C, pos=[0, 13, 0]), dict(t=C + 0.6, pos=[0, 32, 0])]),
            dict(tipo='esfera', r=0.55, pos=[9, 16, 8], col=0xbfe3ff, rug=0.02, emis=0.5, emis_col=0x9fd0ff, sy=1.45, opac=0.75, aparece=2.75,
                 kf=[dict(t=2.75, pos=[9, 16, 8]), dict(t=4.45, pos=[9, 2.4, 8])]),
            dict(tipo='luz', pos=[14, 30, 20], col=0xffd9a8, i=1300, dist=90), dict(tipo='luz', pos=[-20, 16, -8], col=0x5b7cff, i=400, dist=70)]
    spec = dict(w=1920, h=1080, fondo='#030303', amb=0.12, luz=0.3, cam=cam([(0, (0, 20, 38), (0, 9, 0)), (2.4, (10, 14, 30), (2, 9, 2)), (4.45, (14, 9, 20), (8, 6, 8))], fov=38), objetos=objs)
    return spec, 4.45


ESC = [('l1', l1), ('l2', l2), ('l3', l3), ('l4', l4), ('l5', l5), ('l6', l6), ('l7', l7)]
ROT = [tx('NO ERAN CEBOLLAS', 0.35, 2.0, 420, 120, '0xFFCD00'), tx('LA MAYORÍA SÍ', 2.77, 4.1, 440, 80),
       contador(20, 4.39, 6.7, vel=14), tx('TONELADAS', 4.6, 6.7, 560, 80),
       tx('CEBOLLAS FALSAS', 9.83, 11.1, 120, 90, '0xFFCD00'),
       tx('COCAÍNA', 15.69, 16.7, 120, 100, '0xFFCD00'), tx('según la investigación', 15.69, 16.7, 240, 46),
       contador(100, 16.75, 17.85, vel=90), tx('KILOS', 16.9, 17.85, 560, 80), tx('6 DETENIDOS', 17.91, 19.1, 120, 90, '0xFFCD00'),
       tx('MADRID-BARAJAS', 22.33, 26.2, 120, 80, '0xFFCD00'), tx('según la prensa', 22.33, 26.2, 215, 46),
       tx('OPERACIÓN LÁGRIMA', 27.39, 30.7, 120, 100, '0xFFCD00'), recreacion(0, 30.7)]

if __name__ == '__main__':
    clips = PL.render_escenas(OUT, ESC)
    S2 = os.path.join(AQUI, 'SALIDA_M2')
    g = PL.montar_gancho(OUT, clips, ROT, os.path.join(S2, 'operacion_lagrima_v4_MOTOR2_AUDIO_OK.mp4'), 30.7, os.path.join(S2, 'lagrima_gancho_pelicula.mp4'))
    logo = os.path.abspath(os.path.join(AQUI, '../../../MARCA/logo_canal_original.png'))
    print(PL.empalmar(os.path.join(S2, 'operacion_lagrima_v4_MOTOR2_AUDIO_OK.mp4'), g, 30.7, 30.59, 33.366667, logo,
                      os.path.join(S2, 'operacion_lagrima_v5_PELICULA_AUDIO_OK.mp4')))
