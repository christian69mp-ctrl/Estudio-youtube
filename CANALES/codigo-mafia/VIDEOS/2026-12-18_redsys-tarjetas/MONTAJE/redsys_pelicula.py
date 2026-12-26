"""Gancho «película 3D» de Redsys (0:00–0:36,2) + logo original. Uso: python3 redsys_pelicula.py
Reglas: tarjetas genéricas SIN logotipos de bancos ni de redes de pago; números enmascarados; no se explica cómo se roba un dato;
cifras atribuidas («según la propia empresa», «hay quien dice»); se conserva el rótulo condicional de la v4.1 (0–5 s)."""
import os, sys, math, random
AQUI = os.path.dirname(os.path.abspath(__file__))
H = os.path.abspath(os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/montaje'))
sys.path.insert(0, H)
import pelicula as PL
from pelicula import cam, tx, contador, recreacion

OUT = os.path.join(AQUI, 'pelicula'); os.makedirs(OUT, exist_ok=True)
CW, CD = 17.0, 10.8          # tamaño de la tarjeta (x, z)
TW, TH = 1024, 650           # textura


def texturas(d):
    """Reverso genérico de tarjeta (sin marcas) y pantalla de móvil con candado."""
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs(d, exist_ok=True)
    f = lambda s: ImageFont.truetype(PL.FN, s)
    im = Image.new('RGB', (TW, TH), (24, 38, 70)); dr = ImageDraw.Draw(im)
    for y in range(TH):
        dr.line([(0, y), (TW, y)], fill=(22 + y // 40, 36 + y // 30, 66 + y // 18))
    dr.rectangle([0, 60, TW, 170], fill=(8, 8, 10))                      # banda magnética
    dr.rectangle([60, 230, 680, 300], fill=(236, 232, 222))               # firma
    dr.rectangle([700, 230, 860, 300], fill=(250, 250, 250)); dr.text((722, 238), '•••', font=f(52), fill=(20, 20, 20))
    dr.text((60, 390), '••••  ••••  ••••  ••••', font=f(70), fill=(235, 238, 245))
    dr.text((60, 500), 'MM/AA', font=f(56), fill=(235, 238, 245))
    im.save(os.path.join(d, 'reverso.png'))
    m = Image.new('RGB', (420, 860), (6, 8, 12)); dr = ImageDraw.Draw(m)
    dr.rounded_rectangle([150, 300, 270, 420], 20, outline=(255, 205, 0), width=16)     # arco del candado
    dr.rectangle([120, 380, 300, 540], fill=(255, 205, 0))
    dr.ellipse([195, 430, 225, 460], fill=(6, 8, 12)); dr.rectangle([205, 450, 215, 500], fill=(6, 8, 12))
    dr.text((210, 620), 'ESTA NOCHE', font=f(44), fill=(255, 255, 255), anchor='mm')
    m.save(os.path.join(d, 'movil.png'))


def P(px, py, x0=0, z0=0):   # píxel de la textura → mundo (tarjeta tumbada en y=0, centro x0,z0)
    return x0 + (px / TW - 0.5) * CW, z0 + (py / TH - 0.5) * CD


def marco(px0, py0, px1, py1, t, y=0.32, col=0xff3a2a):
    (x0, z0), (x1, z1) = P(px0, py0), P(px1, py1); g = 0.18; o = []
    for (cx, cz, sx, sz) in (((x0 + x1) / 2, z0, x1 - x0 + g, g), ((x0 + x1) / 2, z1, x1 - x0 + g, g), (x0, (z0 + z1) / 2, g, z1 - z0), (x1, (z0 + z1) / 2, g, z1 - z0)):
        o.append(dict(tipo='caja', size=[sx, 0.08, sz], pos=[cx, y, cz], col=col, emis=1.6, emis_col=col, aparece=t))
    return o


def tarjeta(x, y, z, **k):
    o = dict(tipo='caja', size=[CW, 0.3, CD], pos=[x, y, z], img='reverso.png', col=0xffffff, rug=0.35, met=0.2); o.update(k); return o


def mesa(objs, col=0x16130f):
    objs.append(dict(tipo='caja', size=[400, 1, 400], pos=[0, -0.5, 0], col=col, rug=0.9))


def r1():   # 0–4.2 · «No te han robado la tarjeta. Te han copiado el código de detrás.»
    d = os.path.join(OUT, 'r1'); texturas(d); objs = []; mesa(objs)
    objs.append(tarjeta(0, 0.15, 0, rot=[0, 0.12, 0]))
    objs.append(dict(tipo='caja', size=[CW, 0.3, CD], pos=[0, 0.16, 0], rot=[0, 0.12, 0], img='reverso.png', col=0x7fd8ff, emis=0.8, emis_col=0x7fd8ff,
                     aparece=2.3, kf=[dict(t=2.3, pos=[0, 0.16, 0], rot=0.12), dict(t=3.4, pos=[6, 5, -3], rot=0.35, rx=-0.25), dict(t=4.2, pos=[9, 6.5, -4], rot=0.4, rx=-0.3)]))
    objs.append(dict(tipo='luz', pos=[6, 4, -3], col=0x5fc8ff, i=500, dist=30, aparece=2.4))
    objs += [dict(tipo='luz', pos=[-14, 26, 18], col=0xffe2c0, i=900, dist=80), dict(tipo='luz', pos=[18, 10, -14], col=0x3355ff, i=500, dist=60)]
    spec = dict(w=1920, h=1080, fondo='#020203', amb=0.1, luz=0.25, cam=cam([(0, (-10, 26, 26), (0, 0, 0)), (2.2, (-4, 19, 19), (0, 0, 0)), (4.2, (4, 16, 20), (4, 3, -1))], fov=40), objetos=objs)
    return spec, 4.2


def r2():   # 4.2–9.99 · número completo (4.45) · caducidad (5.71) · los tres de detrás (6.79)
    d = os.path.join(OUT, 'r2'); texturas(d); objs = []; mesa(objs)
    objs.append(tarjeta(0, 0.15, 0))
    T0 = 4.2
    objs += marco(40, 375, 900, 470, 4.45 - T0) + marco(40, 490, 260, 570, 5.71 - T0) + marco(690, 222, 870, 308, 7.6 - T0)
    objs += [dict(tipo='luz', pos=[0, 22, 14], col=0xfff4e0, i=900, dist=60), dict(tipo='luz', pos=[P(780, 260)[0], 3, P(780, 260)[1]], col=0xff3a2a, i=300, dist=14, aparece=7.6 - T0)]
    nx, nz = P(470, 420); cx, cz = P(150, 530); vx, vz = P(780, 265)
    spec = dict(w=1920, h=1080, fondo='#020203', amb=0.12, luz=0.25,
                cam=cam([(0, (nx - 3, 9, nz + 9), (nx, 0, nz)), (1.4, (nx, 8, nz + 8), (nx, 0, nz)), (2.6, (cx + 2, 6, cz + 6), (cx, 0, cz)),
                         (3.4, (vx - 2, 6, vz + 7), (vx, 0, vz)), (5.79, (vx, 4.5, vz + 4.5), (vx, 0, vz))], fov=40), objetos=objs)
    return spec, 5.79


def rejilla(objs, roja=None, t_ola=0.0, vel=0.035):
    for i in range(-7, 8):
        for j in range(-5, 6):
            x, z = i * 19, j * 13; dist = math.hypot(i, j)
            es = roja == (i, j)
            objs.append(tarjeta(x, 0.15, z, aparece=t_ola + dist * vel, **({'emis': 0.25, 'emis_col': 0xff2a1a, 'col': 0xffb0a8} if es else {})))


def r3():   # 9.99–13.33 · 500.000 tarjetas (según la propia empresa)
    d = os.path.join(OUT, 'r3'); texturas(d); objs = []; mesa(objs, 0x0b0b0d); rejilla(objs, t_ola=0.0)
    objs += [dict(tipo='luz', pos=[0, 120, 60], col=0xdfe8ff, i=2600, dist=320), dict(tipo='luz', pos=[-120, 40, -60], col=0x3355ff, i=900, dist=200)]
    spec = dict(w=1920, h=1080, fondo='#030305', niebla=[150, 420], amb=0.12, luz=0.3,
                cam=cam([(0, (0, 22, 22), (0, 0, 0)), (3.34, (0, 150, 120), (0, 0, -10))], fov=44), objetos=objs)
    return spec, 3.34


def r4():   # 13.33–18.1 · «puede que la tuya sea una de ellas… sin que nadie te lo haya dicho»
    d = os.path.join(OUT, 'r4'); texturas(d); objs = []; mesa(objs, 0x0b0b0d); R = (2, -1); rejilla(objs, roja=R, t_ola=-9, vel=0)
    rx, rz = R[0] * 19, R[1] * 13
    objs += [dict(tipo='luz', pos=[0, 120, 60], col=0xdfe8ff, i=1800, dist=320), dict(tipo='luz', pos=[rx, 8, rz], col=0xff2a1a, i=900, dist=30, aparece=0.9)]
    spec = dict(w=1920, h=1080, fondo='#030305', niebla=[120, 380], amb=0.1, luz=0.22,
                cam=cam([(0, (-60, 120, 110), (0, 0, 0)), (2.2, (rx - 10, 40, rz + 40), (rx, 0, rz)), (4.77, (rx - 2, 12, rz + 12), (rx, 0, rz))], fov=42), objetos=objs)
    return spec, 4.77


def r5():   # 18.1–26.1 · detectado el 30/11, público el 14/12 → dos semanas
    d = os.path.join(OUT, 'r5'); os.makedirs(d, exist_ok=True); objs = []; mesa(objs, 0x101114)
    dias = ['30 NOV'] + [f'{k} DIC' for k in range(1, 15)]; T0 = 18.1
    for k, dd in enumerate(dias):
        ext = k in (0, 14)
        PL.png_texto(os.path.join(d, f'd{k}.png'), dd, w=400, h=300, fondo=(255, 205, 0) if k == 0 else (215, 38, 46) if k == 14 else (235, 232, 224),
                     col=(10, 10, 10) if k == 0 else (255, 255, 255) if k == 14 else (30, 30, 30), tam=96)
        t = 19.65 - T0 if k == 0 else (21.0 - T0) + (k - 1) * (1.97 / 13) if k < 14 else 22.97 - T0
        objs.append(dict(tipo='caja', size=[12, 9, 0.8], pos=[k * 15, 4.5 + (2 if ext else 0), 0], img=f'd{k}.png', col=0xffffff, emis=0.35, emis_col=0xffffff, aparece=t, rug=0.6))
    objs.append(dict(tipo='caja', size=[15 * 14 + 4, 0.3, 0.6], pos=[105, 0.15, 3], col=0xff3a2a, emis=1.2, emis_col=0xff3a2a, aparece=24.61 - T0))
    objs += [dict(tipo='luz', pos=[105, 40, 40], col=0xffffff, i=2200, dist=260), dict(tipo='luz', pos=[-30, 20, 20], col=0x4466ff, i=500, dist=90)]
    spec = dict(w=1920, h=1080, fondo='#040406', niebla=[120, 400], amb=0.18, luz=0.35,
                cam=cam([(0, (-8, 8, 30), (0, 5, 0)), (2.9, (0, 7, 26), (2, 5, 0)), (5.0, (90, 9, 34), (100, 5, 0)), (6.5, (200, 8, 28), (210, 5, 0)), (8.0, (105, 46, 150), (105, 4, 0))], fov=42),
                objetos=objs)
    return spec, 8.0


def r6():   # 26.1–32.6 · qué pasó, qué se llevaron… ¿500.000 o hasta 3 millones?
    d = os.path.join(OUT, 'r6'); spec = PL.E.diorama_servidores(d)
    spec['objetos'].append(dict(tipo='luz', pos=[0, 30, -40], col=0xff2a1a, i=900, dist=90, aparece=4.3))
    spec['cam'] = cam([(0, (0, 18, 120), (0, 22, 0)), (3.2, (0, 22, 30), (0, 24, -60)), (6.5, (-6, 40, -60), (10, 20, -120))], fov=40)
    return spec, 6.5


def r7():   # 32.6–36.2 · «…y qué tienes que hacer tú esta misma noche»
    d = os.path.join(OUT, 'r7'); texturas(d); objs = []; mesa(objs, 0x1a1410)
    objs.append(dict(tipo='caja', size=[7, 0.6, 14], pos=[0, 0.3, 0], img='movil.png', col=0xffffff, emis=0.9, emis_col=0xffffff, rot=[0, -0.2, 0]))
    objs.append(tarjeta(13, 0.15, 3, rot=[0, 0.35, 0]))
    objs += [dict(tipo='luz', pos=[0, 6, 0], col=0xffd34a, i=260, dist=20), dict(tipo='luz', pos=[-30, 30, -20], col=0x3a5cff, i=500, dist=90),
             dict(tipo='luz', pos=[25, 18, 20], col=0xffc890, i=500, dist=70)]
    spec = dict(w=1920, h=1080, fondo='#020203', amb=0.08, luz=0.15,
                cam=cam([(0, (16, 26, 32), (4, 0, 1)), (3.6, (3, 15, 11), (1, 0, 0))], fov=40), objetos=objs)
    return spec, 3.6


ESC = [('r1', r1), ('r2', r2), ('r3', r3), ('r4', r4), ('r5', r5), ('r6', r6), ('r7', r7)]
DUR = 36.2
FN = PL.FN
COND = [f"drawbox=x=0:y=30:w=iw:h=96:color=0xFFCD00@1:t=fill:enable='between(t,0,5)'",
        f"drawtext=fontfile={FN}:text='SI TU TARJETA ESTÁ ENTRE LAS 500.000…':fontsize=54:fontcolor=0x111111:x=40:y=52:enable='between(t,0,5)'"]
ROT = COND + [
    tx('NO TE LA HAN ROBADO', 0.35, 2.15, 470, 100), tx('TE LA HAN COPIADO', 2.23, 4.2, 470, 100, '0xFFCD00'),
    tx('NÚMERO COMPLETO', 4.45, 5.65, 880, 80), tx('FECHA DE CADUCIDAD', 5.71, 6.75, 880, 80), tx('LOS 3 NÚMEROS DE DETRÁS', 7.5, 9.95, 880, 80, '0xFFCD00'),
    contador(500, 9.99, 13.3, y=300, vel=320, suf='.000'), tx('TARJETAS', 11.43, 13.3, 560, 90), tx('según la propia empresa', 12.15, 13.3, 670, 46),
    tx('¿LA TUYA?', 14.31, 18.05, 120, 120, '0xFFCD00'), tx('Y NADIE TE LO HA DICHO', 15.73, 18.05, 900, 76),
    tx('DETECTADO · 30 NOV', 19.65, 24.55, 110, 70, '0xFFCD00'), tx('PÚBLICO · 14 DIC', 22.97, 24.55, 200, 70, '0xFF4A3A'),
    tx('DOS SEMANAS', 24.61, 26.1, 440, 140, '0xFFCD00'),
    tx('QUÉ PASÓ', 26.81, 27.8, 120, 90), tx('QUÉ SE LLEVARON', 27.83, 30.4, 120, 90),
    tx('¿500.000…', 30.47, 32.6, 360, 120, '0xFFCD00'), tx('…O HASTA 3 MILLONES?', 31.91, 32.6, 520, 100, '0xFF4A3A'), tx('hay quien lo dice', 31.91, 32.6, 650, 46),
    tx('QUÉ HACER ESTA NOCHE', 33.45, DUR, 120, 100, '0xFFCD00'), recreacion(5.0, DUR)]

if __name__ == '__main__':
    clips = PL.render_escenas(OUT, ESC)
    S2 = os.path.join(AQUI, 'SALIDA_M2'); BASE = os.path.join(S2, 'redsys_tarjetas_v4_1_MOTOR2_AUDIO_OK.mp4')
    g = PL.montar_gancho(OUT, clips, ROT, BASE, DUR, os.path.join(S2, 'redsys_gancho_pelicula.mp4'))
    if os.environ.get('SOLO_GANCHO'): sys.exit(0)
    logo = os.path.abspath(os.path.join(AQUI, '../../../MARCA/logo_canal_original.png'))
    print(PL.empalmar(BASE, g, DUR, 36.12, 44.466667, logo, os.path.join(S2, 'redsys_tarjetas_v5_PELICULA_AUDIO_OK.mp4')))
