"""El Arropiero · _v4_MOTOR3D (D-ESTUDIO-047): la v3 (14 dioramas 3D propios) + MESA DEL EXPEDIENTE 3D (como Fago v4)
+ BANCO 0 % (fotos actuales vetadas) + PANTALLA FINAL CON FONDO 3D VIVO (orden de Muse: detrás de los huecos de la pantalla final, la costa de noche en
movimiento; los huecos siguen fijos). Novedad 3D de esta pieza: pantalla final con fondo 3D vivo.
Uso: python3 montar_v4.py auditoria|fotos t…|video|audio|final   (salida en SALIDA_V4/arropiero_v4_MOTOR3D.mp4)
"""
import os, sys, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import montar_v3 as V3
import montar as MO
import motor2_hp as M2, audio_hp as AU
import escenas as ES

NOMBRE = os.path.basename(os.path.dirname(AQUI)).split('_', 1)[1].replace('-', '_')
MO.SAL = os.path.join(AQUI, 'SALIDA_V4'); os.makedirs(MO.SAL, exist_ok=True)
P2D = ('hp_plano', 'hp_cronologia', 'hp_expediente', 'hp_croquis', 'hp_consta', 'hp_recorte', 'hp_pregunta', 'hp_pestana', 'hp_cifra')
PLATOS = ['mesa_b', 'mesa_a', 'mesa_d', 'mesa_c']
FONDO_FINAL = os.path.join(AQUI, '3d', 'dioramas', 'costa_a')
_c3 = ES.construir


def a_mesa(L):
    esc, ev, cues, golpes = _c3(L)
    i = 0; nuevos = []
    for e in ev:
        if e['tipo'] == 'hp_parallax':                  # foto actual de Ibiza (época ≠ 1967): vetada, pasa a 3D
            continue
        if e['tipo'] in P2D:
            e = dict(e, tipo='hp_mesa', p=dict(tipo=e['tipo'], p=e.get('p', {}), plato=PLATOS[i % len(PLATOS)])); i += 1
        elif e['tipo'] == 'hp_final':
            e = dict(e, tipo='hp_final3d', p=dict(e.get('p', {}), carpeta=FONDO_FINAL, fps=15))
        nuevos.append(e)
    return esc, nuevos, cues, golpes


ES.construir = a_mesa
# Revisión fotograma a fotograma del banco (ampliación de D-047, 23/12): las 6 fotos de banco que quedaban (Sevilla
# pf1150324 y pf557748; Ibiza Dalt Vila pf437876, pf7362963, pf7444451 y pf63365) son el lugar correcto pero fotos
# ACTUALES (cafés con sombrillas, grúa, urbanizaciones): la época no es la del caso (1967-1971). Vetadas: solo dioramas.
_pool3 = V3.pool
_motor3 = MO.motor


def _motor_final():
    """La pantalla final 3D dura hasta el último fotograma (sus huecos deben estar en los últimos 5-20 s)."""
    mo, cues = _motor3()
    for e in mo.ev:
        if e['tipo'] == 'hp_final3d':
            e['t1'] = max(e['t1'], mo.dur + 1.0)
    return mo, cues


MO.motor = _motor_final
V3.pool = lambda vid: [p for p in _pool3(vid) if p['id'].startswith('d3_')]


def auditoria(mo):
    """% de tiempo en 3D / banco a 5 fps."""
    n = d3 = b = 0; t = 0.0
    while t < mo.dur:
        n += 1
        act = [e['tipo'] for e in mo.ev if e['t0'] <= t < e['t1']]
        if {'hp_video', 'hp_mesa', 'hp_final3d'} & set(act):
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
