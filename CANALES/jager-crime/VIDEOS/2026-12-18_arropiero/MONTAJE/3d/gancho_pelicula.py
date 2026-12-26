"""Gancho «película 3D» de El Arropiero (D-ESTUDIO-049): un plano por frase en los primeros 23 s, con FIGURAS DE PAPEL
SIN ROSTRO (nadie reconocible) y la identidad de HP (maqueta de papel y cartón, sepia, lacre). Todo es RECREACIÓN.
No se muestra a la víctima ni ningún cuerpo. No se ponen uniformes: no consta qué cuerpo hizo la detención, así que
los agentes van de paisano (abrigo y sombrero, años 70). Lugares genéricos, no los reales.
Guion visual (tiempos del largo):
  G1 0,35-2,9  «Confesó cuarenta y ocho asesinatos»            48 velas encendidas (la cifra CONFESADA)
  G2 2,9-5,5   «Nunca se sentó en un banquillo»                sala de tribunal con el banquillo vacío
  G3 5,5-10,0  «Enero de 1971. El Puerto de Santa María»       calle encalada de noche → (plano del largo: costa)
  G4 10,0-14,4 «La policía investiga la muerte de una mujer…» dos figuras con linterna en un camino junto al mar
  G5 14,4-18,9 «El hombre que la acompañaba… es detenido»      figura llevada entre dos hombres de paisano hasta un coche
  G6 18,9-23,5 «Se llama… Le llaman el Arropiero»              figura sentada DE ESPALDAS bajo una bombilla, vértigo
Uso: python3 gancho_pelicula.py → gancho/*.json; render a 30 fps con hp3d/render.js
"""
import json, math, os
AQ = os.path.dirname(os.path.abspath(__file__)); SAL = os.path.join(AQ, 'gancho'); os.makedirs(SAL, exist_ok=True)
DIO = os.path.join(AQ, 'dioramas')
B = dict(fps=30, w=1920, h=1080)
PAISANO = dict(tono='#4a4640', pantalon='#2e2c2a', sombrero='#2a2622')


def dio(n):
    d = json.load(open(os.path.join(DIO, n + '.json'))); d.pop('temas', None); d.pop('camara', None); d.pop('fps', None); d.pop('dur', None); return d


def vertigo(sujeto, direc, d0, d1, f0, dur, paso=0.2):
    n = math.sqrt(sum(c * c for c in direc)); u = [c / n for c in direc]; w = d0 * math.tan(math.radians(f0) / 2); cl = []
    for i in range(int(dur / paso) + 1):
        t = i * paso; k = t / dur; k = k * k * (3 - 2 * k); d = d0 + (d1 - d0) * k
        cl.append(dict(t=round(t, 3), pos=[round(sujeto[j] + u[j] * d, 3) for j in range(3)], mira=sujeto, fov=round(math.degrees(2 * math.atan(w / d)), 3)))
    return cl


SALA = dict(suelo=dict(tam=[40, 40], tono='#4a3a2c'), noche=True, niebla=[14, 45],
            muros=[dict(pts=[[-8, -7], [8, -7]], alto=5), dict(pts=[[-8, -7], [-8, 10]], alto=5), dict(pts=[[8, -7], [8, 10]], alto=5)])
ESC = {
    'g1_velas': dict(suelo=dict(tam=[30, 30], tono='#2a2018'), noche=True, niebla=[10, 30], fov=38, dur=2.7,
                     velas=dict(n=48, porFila=8, sep=1.0, origen=[0, 1.5]), luces=[dict(pos=[0, 7, 6], color=0x8090b0, int=4, dist=30)],
                     camara=[dict(t=0, pos=[-1.5, 5.5, 9.5], mira=[0, 0.6, -1.5]), dict(t=2.7, pos=[0.5, 3.6, 6.2], mira=[0, 0.7, -1.5])]),
    'g2_banquillo': dict(SALA, fov=40, dur=2.8,
                         edificios=[dict(pos=[0, 1.5], tam=[3.6, 0.45, 0.45], tono='#9a7450', tejado='plano', ventanas=0),           # banquillo
                                    dict(pos=[0, 1.22], tam=[3.6, 1.0, 0.08], tono='#8a6440', tejado='plano', ventanas=0),        # baranda
                                    dict(pos=[0, -5], tam=[7, 1.3, 1.6], tono='#5a3d26', tejado='plano', ventanas=0)],             # estrado
                         luces=[dict(pos=[-1.5, 3.2, 4.0], color=0xfff0c8, int=90, dist=12), dict(pos=[0, 4.6, -2], color=0xfff0c8, int=50, dist=14, bombilla=True)],
                         camara=[dict(t=0, pos=[-4.5, 1.3, 7], mira=[0, 0.5, 1.5]), dict(t=2.8, pos=[-2.6, 1.0, 5.2], mira=[0.3, 0.45, 1.5])]),
    'g3_calle': dict(dio('pueblo_noche_a'), dur=4.6,
                     camara=[dict(t=0, pos=[1.5, 1.6, 20], mira=[0, 2.6, -10]), dict(t=4.6, pos=[-0.5, 1.6, 12], mira=[0, 2.8, -30])]),
    'g4_linterna': dict(dio('costa_c'), dur=4.5,
                        figuras=[dict(PAISANO, pos=[2, 22], ruta=[dict(t=0, pos=[2, 22]), dict(t=4.5, pos=[0.5, 17])]),
                                 dict(PAISANO, pos=[3.4, 23], ruta=[dict(t=0, pos=[3.4, 23]), dict(t=4.5, pos=[1.9, 18])])],
                        luces=dio('costa_c')['luces'] + [dict(pos=[1.4, 1.1, 18.5], color=0xfff2c0, int=25, dist=7)],
                        camara=[dict(t=0, pos=[-1.2, 1.5, 13.5], mira=[1.8, 1.2, 19]), dict(t=4.5, pos=[-0.6, 1.4, 13], mira=[1.2, 1.1, 17])]),
    'g5_detenido': dict(dio('pueblo_noche_a'), dur=4.6,
                        coches=[dict(pos=[2.5, -4], rot=0, faros=True, color=0x2e3236)],
                        figuras=[dict(PAISANO, pos=[-0.7, 8], ruta=[dict(t=0, pos=[-0.7, 8]), dict(t=4.6, pos=[0.8, 0])]),
                                 dict(tono='#3a3028', pantalon='#26221e', brazos='atras', pos=[0, 8.3], ruta=[dict(t=0, pos=[0, 8.3]), dict(t=4.6, pos=[1.5, 0.3])]),
                                 dict(PAISANO, pos=[0.7, 8.6], ruta=[dict(t=0, pos=[0.7, 8.6]), dict(t=4.6, pos=[2.2, 0.6])])],
                        camara=[dict(t=0, pos=[3.5, 1.5, 13], mira=[0, 1.3, 8]), dict(t=4.6, pos=[4.5, 1.6, 5.5], mira=[1.5, 1.2, 0])]),
    'g6_sentado': dict(SALA, dur=4.7, camLineal=True,
                       objetos=[dict(tipo='silla', pos=[0, 0], rot=180, esc=0.42)],
                       figuras=[dict(tono='#3a3028', pantalon='#26221e', sentado=True, asiento=0.52, pos=[0, 0.05], rot=180)],
                       luces=[dict(pos=[0, 3.6, 0.3], color=0xfff0b0, int=60, dist=10, bombilla=True)],
                       camara=vertigo([0, 0.95, 0], [0.3, 0.3, 1], 8, 2.4, 22, 4.7)),
}
if __name__ == '__main__':
    for k, e in ESC.items():
        d = dict(B); d.update(e); json.dump(d, open(os.path.join(SAL, k + '.json'), 'w'), indent=1)
    print(len(ESC), 'planos del gancho')
