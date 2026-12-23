"""Platos 3D VERTICALES (1080x1920, 15 fps, 14 s) para los Shorts de El Arropiero (D-ESTUDIO-047).
Parten de los 14 dioramas propios del largo (MONTAJE/3d/dioramas/*.json: lugares genéricos, no los reales) con la cámara
del largo y un objetivo más abierto para el formato vertical, más dos platos nuevos:
- NOVEDAD 3D: 48 VELAS = las muertes que él CONFESÓ (no víctimas probadas). velas_b las apaga en dos etapas:
  48 confesadas → 22 investigadas por la policía (t 1–5 s) → 7 u 8 atribuidas con certeza (t 7–10 s; quedan 8).
  Fuentes de las cifras: INVESTIGACION.md (Substack, Infobae, Wikipedia). velas_a: las 48 encendidas.
- sala_vacia: banco y sillas vacías bajo una bombilla (no hubo juicio).
Uso: python3 verticales.py → *.json; después node render.js x.json x/ por cada uno.
"""
import json, os, glob
AQ = os.path.dirname(os.path.abspath(__file__))
DIO = os.path.join(AQ, '..', '..', 'MONTAJE', '3d', 'dioramas')
V = dict(w=1080, h=1920, fps=15, dur=14)
ESC = {}
for f in sorted(glob.glob(os.path.join(DIO, '*.json'))):
    d = json.load(open(f)); d.update(V); d['fov'] = 56; d.pop('temas', None)
    ESC['v_' + os.path.basename(f)[:-5]] = d

SALA = dict(suelo=dict(tam=[30, 30], tono='#2a2018'), noche=True, niebla=[12, 40],
            muros=[dict(pts=[[-6, -5], [6, -5]], alto=4.5), dict(pts=[[-6, -5], [-6, 8]], alto=4.5), dict(pts=[[6, -5], [6, 8]], alto=4.5)])
VELAS = dict(suelo=dict(tam=[30, 30], tono='#2a2018'), noche=True, niebla=[10, 30], velas=dict(n=48, porFila=8, sep=1.0, origen=[0, 1.5]), fov=46,
             luces=[dict(pos=[0, 7, 6], color=0x8090b0, int=4, dist=30)])
ESC['velas_a'] = dict(VELAS, camara=[dict(t=0, pos=[0, 9, 8], mira=[0, 0.5, -2]), dict(t=14, pos=[2, 6.5, 6.5], mira=[0, 0.5, -2.5])])
ESC['velas_b'] = dict(VELAS, velas=dict(VELAS['velas'], grupos=[dict(t=1.0, quedan=22, dura=4.0), dict(t=7.0, desde=22, quedan=8, dura=3.0)]),
                      camara=[dict(t=0, pos=[-2, 8.5, 8], mira=[0, 0.5, -2.5]), dict(t=14, pos=[1, 5, 6.5], mira=[0, 0.6, -1])])
ESC['sala_vacia'] = dict(SALA, fov=46, objetos=[dict(tipo='silla', pos=[x, 0], rot=0) for x in (-2.4, 0, 2.4)],
                         luces=[dict(pos=[0, 4.2, 0.8], color=0xfff0b0, int=70, dist=12, bombilla=True)],
                         camara=[dict(t=0, pos=[0, 2.0, 11], mira=[0, 1.2, 0]), dict(t=14, pos=[0, 1.4, 5], mira=[0, 1.1, 0])])

if __name__ == '__main__':
    for k, e in ESC.items():
        d = dict(V); d.update(e)
        json.dump(d, open(os.path.join(AQ, k + '.json'), 'w'), indent=1)
    print(len(ESC), 'platos verticales')
