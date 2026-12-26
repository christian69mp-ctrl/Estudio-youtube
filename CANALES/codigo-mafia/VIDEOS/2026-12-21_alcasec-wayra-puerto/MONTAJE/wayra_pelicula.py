"""Gancho «película 3D» de Alcasec/WAYRA (0:00–0:36,0) + logo original. Uso: python3 wayra_pelicula.py
Reglas:
- Alcasec es una figura SIN rostro; no se muestra cómo se entra en un sistema.
- Las acusaciones se atribuyen («según la policía», «según la investigación»).
- El puerto de Barcelona va siempre como «fuentes citadas por EFE», nunca como dato oficial.
- No se localiza la prisión."""
import os, sys, math
AQUI = os.path.dirname(os.path.abspath(__file__))
H = os.path.abspath(os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video/montaje'))
sys.path.insert(0, H)
import pelicula as PL
from pelicula import E, cam, tx, recreacion

OUT = os.path.join(AQUI, 'pelicula'); os.makedirs(OUT, exist_ok=True)
FIG = 2.3
MOV = (-17, 11.35, -10)        # móvil de diorama_celda
BCN, VAL, ALG, MAL, BIL, VIG = (2.17, 41.36), (-0.32, 39.45), (-5.44, 36.13), (-4.42, 36.71), (-3.03, 43.34), (-8.73, 42.24)


def lonlat(P, lo, la, h):
    x, z = P.xz(lo, la); return [x, h, z]


def puerta(x, y, z, t0, apaga=None, s=1.0, rot=0.0):
    """Marco luminoso («puerta de entrada»): cuatro barras emisivas y luz; con apaga=t se vuelve roja y se apaga."""
    o = []; W, Hh, g = 16 * s, 24 * s, 1.0 * s
    for (cx, cy, sx, sy) in ((0, Hh, W + g, g), (0, 0, W + g, g), (-W / 2, Hh / 2, g, Hh), (W / 2, Hh / 2, g, Hh)):
        o.append(dict(tipo='caja', size=[sx, sy, g], pos=[x + cx, y + cy, z], rot=[0, rot, 0], col=0x7fd8ff, emis=2.0, emis_col=0x7fd8ff, aparece=t0,
                      **({'tf': apaga} if apaga else {})))
        if apaga:
            o.append(dict(tipo='caja', size=[sx, sy, g], pos=[x + cx, y + cy, z], rot=[0, rot, 0], col=0xff2a1a, emis=1.6, emis_col=0xff2a1a, aparece=apaga, tf=apaga + 1.4))
    o.append(dict(tipo='caja', size=[W, Hh, 0.2], pos=[x, y + Hh / 2, z], rot=[0, rot, 0], col=0x9fe6ff, emis=0.6, emis_col=0x9fe6ff, aparece=t0 + 0.3, **({'tf': apaga} if apaga else {})))
    o.append(dict(tipo='luz', pos=[x, y + Hh / 2, z + 6], col=0x7fd8ff, i=900 * s, dist=60 * s, aparece=t0, **({'tf': apaga} if apaga else {})))
    return o


def w1():   # 0–2.7 · «Un móvil. Una celda.»
    d = os.path.join(OUT, 'w1'); spec = E.diorama_celda(d)
    x, y, z = MOV
    spec['cam'] = cam([(0, (x + 2, y + 5, z + 6), (x, y, z)), (1.3, (x + 4, y + 8, z + 12), (x, y, z)), (2.7, (18, 30, 34), (-12, 12, -14))], fov=46)
    return spec, 2.7


def w2():   # 2.7–6.9 · «la puerta de entrada a un puerto» (según la policía)
    d = os.path.join(OUT, 'w2'); spec = E.diorama_puerto(d)
    spec['objetos'] += puerta(0, 5, -60, 1.6, s=1.6)
    spec['cam'] = cam([(0, (-90, 60, 150), (0, 10, -60)), (2.2, (-20, 30, 70), (0, 20, -60)), (4.2, (0, 22, 8), (0, 22, -60))], fov=42)
    return spec, 4.2


def w3():   # 6.9–10.6 · Alcasec (figura sin rostro) ya estaba en la cárcel
    d = os.path.join(OUT, 'w3'); spec = E.diorama_celda(d)
    spec['objetos'].append(dict(tipo='figura', escala=FIG, pos=[8, 0, -26], rot=math.pi, col=0x2b3a4a, piel=0x6d625a, pose='quieto'))
    spec['objetos'].append(dict(tipo='luz', pos=[8, 16, -20], col=0x8fd0ff, i=180, dist=22))
    spec['cam'] = cam([(0, (14, 30, 32), (6, 16, -28)), (3.7, (10, 18, 4), (8, 17, -30))], fov=44)
    return spec, 3.7


def w4():   # 10.6–14.4 · «entraba en la intranet de un puerto español» (según la Policía Nacional)
    d = os.path.join(OUT, 'w4'); spec = E.diorama_servidores(d)
    spec['objetos'] += [dict(tipo='luz', pos=[0, 30, -20], col=0xff2a1a, i=900, dist=80, aparece=2.4, parpadeo=True)]
    spec['cam'] = cam([(0, (0, 14, 130), (0, 20, 0)), (3.8, (4, 26, 10), (0, 24, -80))], fov=42)
    return spec, 3.8


def w5():   # 14.4–18.2 · «ofrecía sus servicios al narcotráfico»: muelle de contenedores de noche
    d = os.path.join(OUT, 'w5'); os.makedirs(d, exist_ok=True); objs = []
    objs.append(dict(tipo='agua', size=[600, 300], pos=[0, 0, 120], col=0x07131f))
    objs.append(dict(tipo='caja', size=[600, 4, 200], pos=[0, 2, -60], col=0x5e5a55, rug=0.9))
    cols = [0x8a2b22, 0x23507a, 0x2f6b3a, 0x9a6a1f, 0x5b5f66]; k = 0
    for i in range(-6, 7):
        for j in range(3):
            for alto in range(3 - (abs(i) + j) % 2):
                objs.append(dict(tipo='caja', size=[24, 10, 10], pos=[i * 27, 9 + alto * 10.2, -40 - j * 12], col=cols[k % 5], rug=0.7, met=0.3)); k += 1
    for x in (-120, -40, 40, 120):
        objs.append(dict(tipo='luz', pos=[x, 60, -10], col=0xffd7a0, i=700, dist=120, bombilla=0.8))
    objs.append(dict(tipo='caja', size=[14, 3, 5], pos=[-160, 1.5, 70], col=0x111418,
                     kf=[dict(t=0, pos=[-160, 1.5, 70]), dict(t=3.8, pos=[-30, 1.5, 40])]))                  # lancha sin luces
    objs.append(dict(tipo='luz', pos=[0, 40, -40], col=0xff2a1a, i=600, dist=90, aparece=1.3))
    spec = dict(w=1920, h=1080, fondo='#04060a', niebla=[260, 700], amb=0.45, luz=0.3, luz_col=0x8899cc,
                cam=cam([(0, (-170, 110, 220), (-40, 10, 0)), (3.8, (30, 70, 140), (-20, 12, -30))], fov=42), objetos=objs)
    return spec, 3.8


def w6():   # 18.2–25.8 · la nota no dice qué puerto → fuentes citadas por EFE: Barcelona
    spec, P = E.mapa3d(os.path.join(OUT, 'w6'), 'ESPAÑA', puertos=[('¿?', *VAL, 0.4), ('¿?', *ALG, 0.6), ('¿?', *MAL, 0.8), ('¿?', *BIL, 1.0), ('¿?', *VIG, 1.2), ('BARCELONA', *BCN, 5.2)])
    for o in spec['objetos']:
        if o['tipo'] == 'etiqueta':
            corto = o.get('t', 0) < 2
            o['size'] = [v * (14 if corto else 6) for v in o['size']]; o['pos'][1] += 30 if corto else 18
            if corto:
                o['tf'] = 4.4
        if o['tipo'] == 'pulso':
            o['radio'] = 20
    spec['cam'] = cam([(0, lonlat(P, -3.2, 33.0, 520), lonlat(P, -3.2, 40.0, 0)), (4.2, lonlat(P, -1.5, 34.5, 460), lonlat(P, -1.0, 40.2, 0)),
                       (7.6, lonlat(P, 1.6, 39.6, 120), lonlat(P, *BCN, 0))], fov=50)
    spec['niebla'] = [900, 3200]; spec['amb'] = 0.6
    return spec, 7.6


def w7():   # 25.8–31.4 · «lo que se ha sabido: cómo lo hacía, qué buscaba» — la celda conectada con la puerta del puerto
    d = os.path.join(OUT, 'w7'); spec = E.diorama_puerto(d)
    spec['objetos'] += puerta(0, 5, -60, 0.0, s=1.6)
    spec['objetos'].append(dict(tipo='tubo', puntos=[[-200, 40, 120], [-120, 60, 40], [-40, 50, -20], [0, 25, -58]], t=0.6, dur=2.4, col=0x7fd8ff, radio=0.9, halo=True))
    spec['cam'] = cam([(0, (-160, 80, 160), (-60, 30, -20)), (5.6, (60, 40, 60), (0, 22, -60))], fov=42)
    return spec, 5.6


def w8():   # 31.4–36.0 · «y por qué, según la investigación, el plan nunca llegó a funcionar»: la puerta se pone roja y se apaga
    d = os.path.join(OUT, 'w8'); spec = E.diorama_puerto(d)
    spec['objetos'] += puerta(0, 5, -60, 0.0, apaga=2.1, s=1.6)
    spec['cam'] = cam([(0, (0, 28, 40), (0, 22, -60)), (4.6, (0, 24, 2), (0, 22, -60))], fov=42)
    return spec, 4.6


ESC = [('w1', w1), ('w2', w2), ('w3', w3), ('w4', w4), ('w5', w5), ('w6', w6), ('w7', w7), ('w8', w8)]
DUR = 36.0
ROT = [tx('UN MÓVIL.', 0.35, 1.45, 420, 110), tx('UNA CELDA.', 1.49, 2.75, 540, 110, '0xFFCD00'),
       tx('LA PUERTA DE UN PUERTO', 4.49, 6.9, 120, 96, '0xFFCD00'), tx('según la policía', 4.49, 6.9, 240, 46),
       tx('ALCASEC', 7.81, 10.6, 120, 120, '0xFFCD00'), tx('YA ESTABA EN PRISIÓN', 9.13, 10.6, 880, 80),
       tx('LA INTRANET DE UN PUERTO', 13.07, 14.4, 120, 90, '0xFFCD00'), tx('según la Policía Nacional', 11.43, 14.4, 240, 46),
       tx('AL SERVICIO DEL NARCO', 15.65, 18.2, 120, 96, '0xFF4A3A'), tx('según la Policía Nacional', 15.65, 18.2, 240, 46),
       tx('¿QUÉ PUERTO?', 19.11, 22.5, 120, 110, '0xFFCD00'), tx('la nota oficial no lo dice', 19.11, 22.5, 250, 46),
       tx('BARCELONA', 24.43, 25.8, 120, 120, '0xFFCD00'), tx('según fuentes citadas por EFE', 22.51, 25.8, 250, 46),
       tx('CÓMO LO HACÍA', 29.37, 30.4, 120, 90), tx('QUÉ BUSCABA', 30.47, 31.4, 120, 90),
       tx('EL PLAN NUNCA FUNCIONÓ', 33.47, DUR, 120, 96, '0xFF4A3A'), tx('según la investigación', 32.07, DUR, 240, 46),
       recreacion(0, DUR)]

if __name__ == '__main__':
    clips = PL.render_escenas(OUT, ESC)
    S2 = os.path.join(AQUI, 'SALIDA_M2'); BASE = os.path.join(S2, 'alcasec_wayra_v4_MOTOR2_AUDIO_OK.mp4')
    g = PL.montar_gancho(OUT, clips, ROT, BASE, DUR, os.path.join(S2, 'wayra_gancho_pelicula.mp4'))
    if os.environ.get('SOLO_GANCHO'): sys.exit(0)
    logo = os.path.abspath(os.path.join(AQUI, '../../../MARCA/logo_canal_original.png'))
    print(PL.empalmar(BASE, g, DUR, 35.88, 44.3, logo, os.path.join(S2, 'alcasec_wayra_v5_PELICULA_AUDIO_OK.mp4'), fondo_gancho=os.path.join(OUT, 'crudo.mp4')))
