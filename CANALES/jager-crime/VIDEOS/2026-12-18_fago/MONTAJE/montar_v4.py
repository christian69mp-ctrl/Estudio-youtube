"""Fago · _v4_MOTOR3D (D-ESTUDIO-047): la v3 (dioramas 3D del Pirineo) + MESA DEL EXPEDIENTE 3D.
Novedad 3D: todo rótulo 2D a pantalla completa (expediente, cronología, plano, hoja «lo que consta», pregunta, pestaña,
cifra, cierre) se incrusta con perspectiva real en una hoja sobre una mesa 3D con lámpara, sombras, profundidad de campo
y cámara en movimiento (motor2_hp.mesa). Resultado: el tiempo en 3D pasa del 70 % al ~100 %.
Uso: python3 montar_v4.py auditoria|fotos t…|video|audio|final   (salida en SALIDA_V4/fago_v4_MOTOR3D.mp4)
"""
import os, sys, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import montar_v3 as V3
import montar as MO
import motor2_hp as M2, audio_hp as AU
import escenas as ES

NOMBRE = os.path.basename(os.path.dirname(AQUI)).split('_', 1)[1].replace('-', '_')
MO.SAL = os.path.join(AQUI, 'SALIDA_V4'); os.makedirs(MO.SAL, exist_ok=True)
P2D = ('hp_plano', 'hp_cronologia', 'hp_expediente', 'hp_croquis', 'hp_consta', 'hp_recorte', 'hp_pregunta', 'hp_pestana', 'hp_cifra')   # hp_final NO: la pantalla final de YouTube necesita sus huecos fijos en pantalla
PLATOS = ['mesa_b', 'mesa_a', 'mesa_d', 'mesa_c']
_c3 = ES.construir


def a_mesa(L):
    esc, ev, cues, golpes = _c3(L)
    i = 0; nuevos = []
    for e in ev:
        if e['tipo'] in P2D:
            e = dict(e, tipo='hp_mesa', p=dict(tipo=e['tipo'], p=e.get('p', {}), plato=PLATOS[i % len(PLATOS)])); i += 1
        nuevos.append(e)
    return esc, nuevos, cues, golpes


ES.construir = a_mesa


def auditoria(mo):
    """% de tiempo en 3D / banco y planos quietos (> 4 s sin cambio de escena ni cámara) a 5 fps."""
    n = d3 = b = 0; t = 0.0
    while t < mo.dur:
        n += 1
        act = [e['tipo'] for e in mo.ev if e['t0'] <= t < e['t1']]
        if 'hp_video' in act or 'hp_mesa' in act:
            d3 += 1
        else:
            p = next((p for p in mo.planos if p['t0'] <= t < p['t1']), None)
            if p and str(p['img']).startswith('d3_'):
                d3 += 1
            else:
                b += 1
        t += 0.2
    return 100 * d3 / n, 100 * b / n


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'auditoria':
        mo, _ = MO.motor()
        a, b = auditoria(mo); print(f'3D {a:.0f} % · banco/otros {b:.0f} %')
    elif cmd == 'final':
        mo, _ = MO.motor()
        AU.mezclar(mo, MO.SAL, os.path.join(MO.VID, 'AUDIO'), f'{NOMBRE}_v4_premix.mp4')
        src = os.path.join(MO.SAL, f'{NOMBRE}_v4_premix.mp4'); dst = os.path.join(MO.SAL, f'{NOMBRE}_v4_MOTOR3D.mp4')
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-c:v', 'copy', '-af', AU.AF_LIMITE, '-c:a', 'aac', '-b:a', '192k', dst], check=True)
        os.remove(src); print(dst)
    else:
        src = open(os.path.join(AQUI, 'montar.py')).read().split("if __name__ == '__main__':")[1]
        exec(compile("import sys\n" + "\n".join(l[4:] if l.startswith('    ') else l for l in src.splitlines()), 'montar_main', 'exec'),
             dict(MO.__dict__, motor=MO.motor, linea=MO.linea, _trozo=MO._trozo, SAL=MO.SAL))
