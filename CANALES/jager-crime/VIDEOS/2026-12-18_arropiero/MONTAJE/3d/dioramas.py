"""Dioramas 3D propios para El Arropiero v3 (D-ESTUDIO-046: base = animación propia, banco ≤ 25 %).
Genera escenas JSON (15 fps, 14 s, cámara en movimiento) que se renderizan como clips del banco con temas del guion.
Nada es el lugar real: son dioramas genéricos rotulados «RECREACIÓN». Sin personas.
Uso: python3 dioramas.py  → dioramas/*.json
"""
import json, os, random
AQ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dioramas')
R = random.Random(7)
base = dict(dur=14, fps=15, w=1920, h=1080, fov=40)


def cam(a, b, mira_a, mira_b):
    return [dict(t=0, pos=a, mira=mira_a), dict(t=14, pos=b, mira=mira_b)]


def pueblo(noche):
    ed = []
    for i in range(9):                                   # calle encalada a dos aceras
        ed.append(dict(pos=[-9, -60 + i * 9.5], tam=[7, 5 + R.random() * 3, 8.5], rot=90, ventanas=2))
        ed.append(dict(pos=[9, -60 + i * 9.5], tam=[7, 5 + R.random() * 3, 8.5], rot=-90, ventanas=2))
    ed.append(dict(pos=[0, -78], tam=[10, 12, 8], ventanas=1))   # iglesia al fondo
    luces = [dict(pos=[-5.2, 4.2, -55 + i * 19], color=0xffc070, int=45 if noche else 8, dist=16, bombilla=True) for i in range(5)]
    return dict(suelo=dict(tam=[140, 200], tono='#cbb48a'), caminos=[dict(pts=[[0, 40], [0, -80]], ancho=9)], edificios=ed,
                luces=luces, noche=noche, niebla=[20, 120], sol=[-40, 30, 30])


def costa():
    return dict(suelo=dict(tam=[240, 240], tono='#c9b38a'), mar=dict(pos=[0, -110], tam=[400, 200]), noche=True, niebla=[60, 320],
                montes=[[-70, -14, 9, 7], [-55, -8, 6, 5], [80, -12, 10, 6]],
                arboles=[dict(pos=[R.uniform(-60, 60), R.uniform(10, 50)], esc=0.8) for _ in range(6)],
                edificios=[dict(pos=[40, 30], tam=[8, 5, 7], ventanas=2)], luces=[dict(pos=[40, 6, 25], color=0xffc070, int=30, dist=20, bombilla=True), dict(pos=[-40, 40, -180], color=0xf0ead8, int=4000, dist=400, bombilla=True)])


def carretera():
    return dict(suelo=dict(tam=[300, 300], tono='#8f8064'), caminos=[dict(pts=[[-150, 60], [-60, 20], [0, 0], [70, -30], [150, -50]], ancho=6)],
                arboles=[dict(pos=[R.uniform(-120, 120), R.uniform(-80, 80)], esc=0.9) for _ in range(20)],
                noche=True, niebla=[50, 240], luces=[dict(pos=[60, 50, -150], color=0xd8e0f0, int=5000, dist=420, bombilla=True)],
                coches=[dict(pos=[-20, 9], rot=70, faros=True)])


def archivo(n):
    return dict(suelo=dict(tam=[80, 80], tono='#5d4a38'), niebla=[25, 90], sol=[-20, 30, 30],
                archivo=dict(n=n, porFila=12, origen=[-4.0, 0], grupos=[dict(t=0, hasta=n, color=0xd9b27a)]),
                luces=[dict(pos=[0, 9, 6], color=0xffb070, int=30, dist=20)])


def pasillo():                                           # galería de celdas / hospital: dos muros largos con puertas
    muros = [dict(pts=[[-3, 10], [-3, -70]], alto=4), dict(pts=[[3, 10], [3, -70]], alto=4)]
    luces = [dict(pos=[0, 3.6, -i * 12], color=0xe8e0c8, int=22, dist=10, bombilla=True) for i in range(6)]
    return dict(suelo=dict(tam=[40, 160], tono='#7a7064'), muros=muros, luces=luces, noche=True, niebla=[10, 70])


ESC = {
    'pueblo_noche_a': (pueblo(True), cam([0, 2.2, 30], [0, 2.2, -10], [0, 2.4, 0], [0, 2.4, -60]), ['andalucia', 'sevilla', 'puerto', 'callejon', 'casa', 'noche']),
    'pueblo_noche_b': (pueblo(True), cam([-25, 22, 30], [25, 18, 10], [0, 2, -30], [0, 2, -40]), ['andalucia', 'sevilla', 'puerto', 'ibiza', 'noche']),
    'pueblo_tarde_a': (pueblo(False), cam([4, 3, 20], [-3, 3, -25], [0, 3, -20], [0, 3, -70]), ['andalucia', 'sevilla', 'ibiza', 'casa', 'callejon']),
    'pueblo_tarde_b': (pueblo(False), cam([0, 45, 40], [0, 30, 5], [0, 0, -20], [0, 0, -40]), ['andalucia', 'puerto', 'ibiza', 'mapa']),
    'costa_a': (costa(), cam([-30, 6, 60], [30, 6, 50], [0, 1, -60], [0, 1, -60]), ['costa', 'playa', 'noche', 'barcelona']),
    'costa_b': (costa(), cam([0, 25, 80], [0, 10, 30], [0, 0, -20], [0, 0, -80]), ['costa', 'playa', 'noche', 'ibiza']),
    'costa_c': (costa(), cam([50, 3, 20], [10, 3, 10], [0, 2, -100], [-30, 2, -100]), ['costa', 'playa', 'noche', 'puerto']),
    'carretera_a': (carretera(), cam([-60, 30, 80], [10, 18, 50], [0, 0, 0], [20, 0, -10]), ['carretera', 'viaje', 'tren', 'noche']),
    'carretera_b': (carretera(), cam([-40, 5, 28], [20, 5, 0], [0, 1, 0], [60, 1, -30]), ['carretera', 'viaje', 'noche']),
    'archivo_a': (archivo(48), cam([-9, 4, 9], [9, 5, 9], [-2, 4, 0], [2, 5, 0]), ['archivo', 'maquina', 'mapa', 'justicia', 'memoria']),
    'archivo_b': (archivo(48), cam([0, 12, 20], [0, 6, 13], [0, 6, 0], [0, 5, 0]), ['archivo', 'justicia', 'reloj', 'pregunta']),
    'archivo_c': (archivo(36), cam([6, 2, 6], [-6, 2.5, 6], [0, 2, 0], [0, 3, 0]), ['archivo', 'maquina', 'memoria', 'vela']),
    'pasillo_a': (pasillo(), cam([0, 1.8, 8], [0, 1.8, -30], [0, 1.8, -20], [0, 1.8, -60]), ['prision', 'psiquiatrico', 'interrogatorio', 'justicia']),
    'pasillo_b': (pasillo(), cam([0, 3.2, -10], [0, 2.4, -40], [0, 1, -30], [0, 1, -70]), ['prision', 'psiquiatrico', 'reloj']),
}

if __name__ == '__main__':
    os.makedirs(AQ, exist_ok=True)
    for k, (e, c, temas) in ESC.items():
        json.dump(dict(base, **e, camara=c, temas=temas), open(os.path.join(AQ, k + '.json'), 'w'), indent=1)
    print(len(ESC), 'dioramas')
