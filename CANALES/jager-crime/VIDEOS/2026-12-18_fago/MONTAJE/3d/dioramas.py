"""Dioramas 3D propios para Fago v3 (D-ESTUDIO-046: base = animación propia, banco ≤ 25 %).
Pirineo genérico (no es Fago): pueblo de piedra con tejado de pizarra, valle con río, carretera de montaña de noche, bosque,
archivo y galería. 15 fps, 14 s, cámara en movimiento. Sin personas. Uso: python3 dioramas.py → dioramas/*.json
"""
import json, os, random
AQ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dioramas')
R = random.Random(11)
base = dict(dur=14, fps=15, w=1920, h=1080, fov=40)
MONTES = [[-90, -110, 70, 50], [-30, -150, 80, 62], [40, -125, 75, 55], [110, -105, 65, 45], [-150, -40, 60, 40], [160, -30, 66, 42]]


def cam(a, b, ma, mb):
    return [dict(t=0, pos=a, mira=ma), dict(t=14, pos=b, mira=mb)]


def pueblo(noche):
    ed = []
    for i in range(14):
        x = R.uniform(-30, 30); z = R.uniform(-30, 20)
        ed.append(dict(pos=[x, z], tam=[R.uniform(5, 8), R.uniform(4, 7), R.uniform(5, 8)], rot=R.uniform(-20, 20), tono='#a39888', teja=0x3a3b40, ventanas=2))
    ed.append(dict(pos=[0, -38], tam=[7, 14, 7], tono='#a39888', teja=0x3a3b40, ventanas=1))       # torre de la iglesia
    luces = [dict(pos=[R.uniform(-25, 25), 3.5, R.uniform(-25, 15)], color=0xffc070, int=40 if noche else 6, dist=18, bombilla=noche) for _ in range(5)]
    return dict(suelo=dict(tam=[400, 400], tono='#7b8466'), montes=MONTES, edificios=ed, luces=luces, noche=noche, niebla=[40, 260],
                arboles=[dict(pos=[R.uniform(-80, 80), R.uniform(-60, 60)], esc=R.uniform(0.8, 1.4)) for _ in range(25)],
                caminos=[dict(pts=[[-60, 40], [-20, 10], [0, 0], [30, -10], [70, -40]], ancho=4)])


def valle():
    return dict(suelo=dict(tam=[400, 400], tono='#76805f'), montes=MONTES + [[-70, 70, 55, 32], [90, 80, 60, 36]], niebla=[60, 320],
                rios=[dict(pts=[[-150, 30], [-60, 10], [0, 0], [60, -15], [150, -20]], ancho=5)],
                caminos=[dict(pts=[[-150, 45], [-60, 25], [0, 16], [60, 2], [150, -5]], ancho=3.5)],
                arboles=[dict(pos=[R.uniform(-140, 140), R.uniform(-70, 90)], esc=R.uniform(0.8, 1.5)) for _ in range(60)])


def carretera():
    g = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gancho_carretera.json')))
    for k in ('marcas', 'camara', 'dur', 'fps'):
        g.pop(k, None)
    g['niebla'] = [60, 260]
    return g


def bosque():
    return dict(suelo=dict(tam=[200, 200], tono='#55513f'), noche=True, niebla=[10, 90],
                arboles=[dict(pos=[R.uniform(-60, 60), R.uniform(-80, 40)], esc=R.uniform(1.0, 2.2)) for _ in range(140)],
                caminos=[dict(pts=[[0, 40], [5, 0], [-5, -40], [0, -80]], ancho=3)],
                luces=[dict(pos=[40, 60, -120], color=0xd8e0f0, int=5000, dist=420, bombilla=True)])


def archivo(n):
    return dict(suelo=dict(tam=[80, 80], tono='#5d4a38'), niebla=[25, 90], sol=[-20, 30, 30],
                archivo=dict(n=n, porFila=12, origen=[-4.0, 0], grupos=[dict(t=0, hasta=n, color=0xd9b27a)]),
                luces=[dict(pos=[0, 9, 6], color=0xffb070, int=30, dist=20)])


def pasillo():
    return dict(suelo=dict(tam=[40, 160], tono='#7a7064'), muros=[dict(pts=[[-3, 10], [-3, -70]], alto=4), dict(pts=[[3, 10], [3, -70]], alto=4)],
                luces=[dict(pos=[0, 3.6, -i * 12], color=0xe8e0c8, int=22, dist=10, bombilla=True) for i in range(6)], noche=True, niebla=[10, 70])


ESC = {
    'pueblo_dia_a': (pueblo(False), cam([-70, 30, 70], [-30, 22, 60], [0, 5, -10], [0, 5, -20]), ['pueblo', 'pirineo', 'reunion', 'pleno', 'invierno']),
    'pueblo_dia_b': (pueblo(False), cam([20, 4, 30], [-15, 4, 25], [0, 4, -20], [0, 5, -40]), ['pueblo', 'pirineo', 'memoria', 'reunion']),
    'pueblo_noche_a': (pueblo(True), cam([50, 25, 60], [10, 18, 55], [0, 3, -10], [0, 3, -15]), ['pueblo', 'noche', 'pirineo', 'memoria', 'vela']),
    'pueblo_noche_b': (pueblo(True), cam([-10, 3, 35], [10, 3, 22], [0, 3, 0], [0, 3, -30]), ['pueblo', 'noche', 'pleno']),
    'valle_a': (valle(), cam([-150, 60, 170], [-40, 30, 110], [0, 0, 0], [40, 0, -20]), ['montana', 'pirineo', 'rio', 'invierno']),
    'valle_b': (valle(), cam([40, 8, 50], [-20, 8, 40], [0, 2, 0], [-60, 2, 0]), ['montana', 'rio', 'forestal', 'bosque']),
    'valle_c': (valle(), cam([0, 80, 160], [0, 50, 90], [0, 0, -40], [0, 0, -60]), ['montana', 'pirineo', 'invierno']),
    'carretera_a': (carretera(), cam([-60, 45, 120], [-20, 30, 80], [0, 0, 20], [10, 0, 10]), ['carretera', 'noche', 'montana']),
    'carretera_b': (carretera(), cam([-20, 6, 50], [0, 5, 30], [8, 1, 14], [10, 1, 10]), ['carretera', 'coche', 'cristales', 'noche']),
    'carretera_c': (carretera(), cam([30, 10, 0], [20, 8, 30], [5, 1, 30], [0, 1, 60]), ['carretera', 'rio', 'noche']),
    'bosque_a': (bosque(), cam([0, 2, 40], [3, 2, 0], [0, 2, 0], [-3, 2, -40]), ['bosque', 'forestal', 'noche']),
    'archivo_a': (archivo(36), cam([-9, 4, 9], [9, 5, 9], [-2, 4, 0], [2, 5, 0]), ['archivo', 'documentos', 'justicia', 'maquina']),
    'archivo_b': (archivo(24), cam([0, 9, 16], [0, 4, 10], [0, 5, 0], [0, 3, 0]), ['archivo', 'documentos', 'pruebas', 'laboratorio']),
    'pasillo_a': (pasillo(), cam([0, 1.8, 8], [0, 1.8, -30], [0, 1.8, -20], [0, 1.8, -60]), ['interrogatorio', 'justicia', 'prision']),
    'pasillo_b': (pasillo(), cam([0, 3.2, -10], [0, 2.4, -40], [0, 1, -30], [0, 1, -70]), ['interrogatorio', 'laboratorio', 'pruebas']),
}

if __name__ == '__main__':
    os.makedirs(AQ, exist_ok=True)
    for k, (e, c, temas) in ESC.items():
        json.dump(dict(base, **e, camara=c, temas=temas), open(os.path.join(AQ, k + '.json'), 'w'), indent=1)
    print(len(ESC), 'dioramas')
