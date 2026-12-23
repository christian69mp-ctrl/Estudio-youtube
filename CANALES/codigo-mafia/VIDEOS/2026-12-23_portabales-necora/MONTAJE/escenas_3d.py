"""Escenas 3D de Portabales (Motor 2.0). python3 escenas_3d.py → MONTAJE/3d/*.mp4 y MATERIAL/clips/3d_*/"""
import sys, os, subprocess
AQ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQ, '../../../../../ESTUDIO/herramientas/video/montaje/3d'))
import escenas3d as E
O = os.path.join(AQ, '3d'); CL = os.path.join(AQ, '..', 'MATERIAL', 'clips')
AROUSA = (-8.90, 42.55); VILA = (-8.77, 42.60); CAMB = (-8.81, 42.51); VIGO = (-8.72, 42.24); RIBEIRA = (-8.99, 42.55)

def mapa_entrada(dur=7.0):    # desde el Atlántico hacia la ría de Arousa; la ruta se ilumina
    spec, P = E.mapa3d(os.path.join(O, 'mapa_a'), 'GALICIA',
        puertos=[('RÍA DE AROUSA', -8.93, 42.56, 3.2), ('GALICIA', -7.9, 42.85, 1.0)],
        rutas=[dict(puntos=[(-10.2, 42.0), (-9.7, 42.25), (-9.25, 42.45), (-8.95, 42.55), (-8.80, 42.60)], t=1.2, dur=3.0)],
        cam=[(0, (-9.9, 40.9, 210), (-8.6, 42.7)), (dur, (-9.35, 41.95, 70), (-8.85, 42.56))], polvo=True)
    return E.render(spec, os.path.join(O, 'mapa_a'), os.path.join(O, '3d_mapa_entrada.mp4'), dur)

def mapa_rias(dur=7.0):       # vuelo bajo por las rías: puertos con pulso
    spec, P = E.mapa3d(os.path.join(O, 'mapa_b'), 'GALICIA',
        puertos=[('VILAGARCÍA', *VILA, 0.6), ('CAMBADOS', *CAMB, 1.4), ('RIBEIRA', *RIBEIRA, 2.2), ('VIGO', *VIGO, 3.0)],
        rutas=[dict(puntos=[(-9.3, 42.5), (-9.0, 42.55), (-8.83, 42.58)], t=0.3, dur=1.5, col=0xffd200, radio=0.5)],
        cam=[(0, (-8.35, 41.8, 95), (-8.85, 42.5)), (dur, (-8.3, 42.1, 70), (-8.85, 42.5))])
    return E.render(spec, os.path.join(O, 'mapa_b'), os.path.join(O, '3d_mapa_rias.mp4'), dur)

ITEMS = [dict(nombre='EL DELATOR', sub='testigo estrella', x=-55, y=8, t=0.1), dict(nombre='EL JUEZ', sub='instrucción', x=8, y=24, t=1.6),
         dict(nombre='LOS CLANES', sub='las rías', x=60, y=2, t=2.4), dict(nombre='EL SUMARIO', sub='1990', x=2, y=-34, t=3.2)]

def tablero(dur=10.0):
    spec = E.tablero3d(os.path.join(O, 'tab'), ITEMS, hilos=[(0, 1, 2.2), (1, 2, 3.0), (0, 3, 3.8), (2, 3, 4.6)],
        cam=[(0, (-62, 0, 42), (-55, 8, 0)), (3.0, (-40, 4, 70), (-30, 8, 0)), (dur, (5, -2, 125), (0, 0, 0))])
    return E.render(spec, os.path.join(O, 'tab'), os.path.join(O, '3d_tablero.mp4'), dur)

def a_clip(mp4, nombre):
    d = os.path.join(CL, nombre); os.makedirs(d, exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp4, '-vf', "tmix=frames=3:weights='1 2 1'", '-q:v', '2', os.path.join(d, 'f_%04d.jpg')], check=True)
    open(os.path.join(d, 'fps.txt'), 'w').write('30')

if __name__ == '__main__':
    qu = sys.argv[1:] or ['a', 'b', 't']
    if 'a' in qu: a_clip(mapa_entrada(), '3d_mapa_entrada')
    if 'b' in qu: a_clip(mapa_rias(), '3d_mapa_rias')
    if 't' in qu: a_clip(tablero(), '3d_tablero')
