"""Platos 3D verticales del PH S3 «La casa arde» (D-ESTUDIO-047). Novedad 3D: FUEGO de partículas (llamas aditivas,
chispas y luz que parpadea) sobre una casa de cartón. Casa genérica de pueblo extremeño: no reproduce la casa real ni su
posición. De día nublado: la hora del incendio de 1984 no consta en las fuentes, así que no se pinta de noche.
Uso: python3 casa_arde.py → p3_*.json; después node render.js por cada uno.
"""
import json, math, os
AQ = os.path.dirname(os.path.abspath(__file__))
BASE = dict(dur=14, fps=15, w=1080, h=1920, fov=50)
SUELO = dict(tam=[160, 160], tono='#b9a47c')
ENCINAS = [dict(pos=[x, z], esc=1.1) for x, z in [(-24, -10), (-30, 14), (22, -18), (30, 8), (-14, 30), (16, 32), (40, -30), (-42, -26)]]
CASA = [dict(pos=[0, 0], tam=[11, 5.5, 8], ventanas=2), dict(pos=[-9.5, 1], tam=[6, 4.2, 7], ventanas=1)]
FUEGO = [dict(pos=[0, 0], y=4.5, r=4.5, alto=11, t=-3, int=160), dict(pos=[-9.5, 1], y=3.5, r=2.8, alto=7, t=-2, int=80)]
HUMO = [dict(pos=[0, 0], t=0), dict(pos=[-9, 1], t=0.5)]


def cam(*c):
    return [dict(t=t, pos=p, mira=m) for t, p, m in c]


def vertigo(sujeto, direc, d0, d1, f0, dur=14.0, paso=0.25):
    n = math.sqrt(sum(c * c for c in direc)); u = [c / n for c in direc]; w = d0 * math.tan(math.radians(f0) / 2); cl = []
    for i in range(int(dur / paso) + 1):
        t = i * paso; k = t / dur; k = k * k * (3 - 2 * k); d = d0 + (d1 - d0) * k
        cl.append(dict(t=round(t, 3), pos=[round(sujeto[j] + u[j] * d, 3) for j in range(3)], mira=sujeto, fov=round(math.degrees(2 * math.atan(w / d)), 3)))
    return cl


base = dict(suelo=SUELO, arboles=ENCINAS, edificios=CASA, niebla=[40, 160], caminos=[dict(pts=[[0, 40], [0, 8]], ancho=4)])
ESC = {
    # la casa arde: acercamiento desde el camino
    'p3_casa_arde': dict(base, fuego=FUEGO, humo=HUMO, camara=cam((0, [6, 7, 46], [0, 5, 0]), (14, [-3, 3.5, 22], [-1, 5, 0]))),
    # el expediente que se cierra: carpetas que se apagan (sin culpables)
    'p3_archivo': dict(suelo=dict(tam=[80, 80], tono='#5d4a38'), niebla=[25, 90], sol=[-20, 30, 30],
                       archivo=dict(n=36, porFila=12, origen=[-4.0, 0], grupos=[dict(t=0, hasta=36, color=0xd9b27a), dict(t=3, hasta=1, color=0xc82822, apaga=True)]),
                       luces=[dict(pos=[0, 9, 6], color=0xffb070, int=30, dist=20)],
                       camara=cam((0, [-5, 3, 8], [-1, 3.5, 0]), (14, [4, 4.5, 6.5], [1.5, 3.5, 0]))),
    # el pueblo de día (calle encalada)
    'p3_aldea_dia': dict(suelo=dict(tam=[80, 140], tono='#c9b48a'), caminos=[dict(pts=[[0, 30], [0, -70]], ancho=7)],
                         edificios=[dict(pos=[s * 7, -50 + i * 8.5], tam=[6, 5 + (i * 37 % 10) / 7, 7.5], rot=90 * s, ventanas=2) for i in range(8) for s in (-1, 1)],
                         niebla=[25, 120], camara=cam((0, [3, 1.8, 26], [0, 2.5, -20]), (14, [-2, 2.2, 4], [0, 2.8, -50]))),
    # lo que quedó: la casa quemada humeando; vértigo cuando «se convirtió en un crimen»
    'p3_ruinas_vertigo': dict(base, edificios=[dict(e, tono='#4a4038') for e in CASA], humo=HUMO,
                              fuego=[dict(f, r=f['r'] * 0.5, alto=f['alto'] * 0.35, int=f['int'] * 0.3) for f in FUEGO],
                              camLineal=True, camara=vertigo([-2, 3, 0], [0.25, 0.18, 1], 48, 13, 18)),
}

if __name__ == '__main__':
    for k, e in ESC.items():
        d = dict(BASE); d.update(e)
        json.dump(d, open(os.path.join(AQ, k + '.json'), 'w'), indent=1)
    print(len(ESC), 'platos')
