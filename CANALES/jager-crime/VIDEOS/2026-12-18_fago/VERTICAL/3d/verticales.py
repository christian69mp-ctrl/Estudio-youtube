"""Platos 3D VERTICALES (1080x1920, 15 fps, 14 s) para los Shorts de Fago (D-ESTUDIO-047).
Reutiliza la geografía de los dioramas propios del largo (Pirineo genérico, no es Fago) con encuadres pensados para móvil.
Novedad 3D de estos Shorts: EFECTO VÉRTIGO (dolly zoom): la cámara avanza hacia el sujeto mientras abre el objetivo,
de modo que el sujeto mantiene su tamaño y el fondo se estira (claves densas con camLineal en maqueta.html).
Sin personas. Uso: python3 verticales.py → *.json; después node render.js x.json x/ por cada uno.
"""
import json, math, os, sys
AQ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQ, '..', '..', 'MONTAJE', '3d'))
import dioramas as D

BASE = dict(dur=14, fps=15, w=1080, h=1920, fov=50)


def cam(*claves):
    return [dict(t=t, pos=p, mira=m) for t, p, m in claves]


def vertigo(sujeto, direc, d0, d1, f0, alto=0.0, dur=14.0, paso=0.25):
    """Dolly zoom exacto: el ancho visible en el sujeto (2·d·tan(fov/2)) se mantiene; avance suavizado globalmente."""
    n = math.sqrt(sum(c * c for c in direc)); u = [c / n for c in direc]
    w = d0 * math.tan(math.radians(f0) / 2); cl = []
    for i in range(int(dur / paso) + 1):
        t = i * paso; k = t / dur; k = k * k * (3 - 2 * k)
        d = d0 + (d1 - d0) * k
        pos = [sujeto[j] + u[j] * d for j in range(3)]; pos[1] += alto
        cl.append(dict(t=round(t, 3), pos=[round(v, 3) for v in pos], mira=sujeto, fov=round(math.degrees(2 * math.atan(w / d)), 3)))
    return cl


def ruta(pts, alto, dur=14.0, paso=0.25, mira_adelante=0.08):
    """Cámara subjetiva por una polilínea (conducción por la carretera), velocidad constante."""
    seg = [math.dist(a, b) for a, b in zip(pts, pts[1:])]; L = sum(seg)

    def en(s):
        s = max(0.0, min(L, s))
        for (a, b), l in zip(zip(pts, pts[1:]), seg):
            if s <= l:
                k = s / l; return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k]
            s -= l
        return list(pts[-1])
    cl = []
    for i in range(int(dur / paso) + 1):
        t = i * paso; s = L * 0.15 + L * 0.55 * t / dur
        p = en(s); q = en(s + L * mira_adelante)
        cl.append(dict(t=round(t, 3), pos=[round(p[0], 3), alto, round(p[1], 3)], mira=[round(q[0], 3), alto * 0.6, round(q[1], 3)]))
    return cl


carr = D.carretera()                                   # con el coche (faros) y cristales
vacia = {k: v for k, v in carr.items() if k not in ('coches', 'cristales')}
CAMINO = [[-40, 120], [-25, 70], [-5, 40], [10, 10], [2, -20], [-15, -45]]

ESC = {
    # vértigo sobre la carretera vacía: «nunca llega», «no fue un desconocido»
    'v_carretera_vertigo': dict(vacia, camLineal=True, camara=vertigo([2, 0.5, 30], [-0.35, 0.25, 1], 60, 12, 16, alto=0)),
    # conducción subjetiva de noche por la carretera de montaña
    'v_carretera_ruta': dict(vacia, camLineal=True, camara=ruta(CAMINO, 2.2)),
    # el coche del alcalde y los cristales, bajando hasta el asfalto
    'v_cristales': dict(carr, fov=46, camara=cam((0, [-4, 9, 30], [7, 0.5, 17]), (14, [3, 1.4, 24], [6.5, 0.2, 18]))),
    # el río junto a la carretera
    'v_rio': dict(carr, camara=cam((0, [36, 6, 60], [24, 0, 30]), (14, [32, 3.5, 40], [20, 0, 0]))),
    # el pueblo de noche desde el aire
    'v_pueblo_aereo': dict(D.pueblo(True), camara=cam((0, [10, 70, 80], [0, 0, -10]), (14, [-8, 26, 46], [0, 3, -20]))),
    # vértigo sobre la torre de la iglesia: «el asesino está entre ellos»
    'v_pueblo_vertigo': dict(D.pueblo(True), camLineal=True, camara=vertigo([0, 9, -38], [0.2, 0.32, 1], 95, 24, 14)),
    # bosque de noche, caminando
    'v_bosque': dict(D.bosque(), camara=cam((0, [0, 2, 40], [0, 2.5, 0]), (14, [3, 2, 6], [-3, 3, -40]))),
    # dependencias: pasillo con fluorescentes
    'v_pasillo': dict(D.pasillo(), fov=54, camara=cam((0, [0, 1.7, 8], [0, 1.7, -20]), (14, [0, 1.7, -26], [0, 1.6, -60]))),
    # la sala: una silla vacía bajo una bombilla (la confesión), con vértigo corto
    'v_sala_vertigo': dict(suelo=dict(tam=[30, 30], tono='#2a2018'), noche=True, niebla=[12, 40], camLineal=True,
                           muros=[dict(pts=[[-5, -4], [5, -4]], alto=4.5), dict(pts=[[-5, -4], [-5, 6]], alto=4.5), dict(pts=[[5, -4], [5, 6]], alto=4.5)],
                           objetos=[dict(tipo='silla', pos=[0, 0], rot=0)],
                           luces=[dict(pos=[0, 4.5, 0.6], color=0xfff0b0, int=80, dist=10, bombilla=True)],
                           camara=vertigo([0, 1.0, 0], [0.35, 0.3, 1], 11, 3.8, 22)),
    # el expediente: estanterías del archivo
    'v_archivo': dict(D.archivo(36), fov=48, camara=cam((0, [-6, 2.5, 7], [-1, 3, 0]), (14, [5, 6, 7], [2, 4, 0]))),
    # el pueblo de día: pleno, poder, calle
    'v_pueblo_dia': dict(D.pueblo(False), camara=cam((0, [-40, 40, 60], [0, 4, -10]), (14, [-12, 14, 36], [0, 5, -25]))),
    'v_calle_dia': dict(D.pueblo(False), fov=54, camara=cam((0, [20, 2.2, 30], [0, 3, -10]), (14, [-12, 2.2, 18], [-2, 4, -38]))),
    # el valle del Pirineo de día con el río
    'v_valle': dict(D.valle(), camara=cam((0, [-60, 70, 160], [0, 0, 0]), (14, [-20, 30, 90], [20, 0, -20]))),
}

if __name__ == '__main__':
    for k, e in ESC.items():
        d = dict(BASE); d.update(e); d.pop('temas', None)
        json.dump(d, open(os.path.join(AQ, k + '.json'), 'w'), indent=1)
    print(len(ESC), 'platos verticales')
