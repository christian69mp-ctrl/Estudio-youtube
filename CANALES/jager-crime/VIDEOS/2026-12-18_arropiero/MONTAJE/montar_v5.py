"""El Arropiero · _v5_PELICULA (D-ESTUDIO-049): la v4 aprobada (100 % 3D, mesa, pantalla final 3D) + GANCHO PELÍCULA
0:00-0:23: un plano 3D por frase con FIGURAS DE PAPEL SIN ROSTRO (3d/gancho_pelicula.py). Identidad HP, no la de otro
canal: maqueta de papel y cartón, sepia, lacre. Sin víctima ni cuerpos; agentes de paisano (no consta el cuerpo policial).
LOGO tras el gancho (D-049): el avatar del canal (= logo original, [DATO CHRISTIAN] 26/12, ESTUDIO/MARCA/logos) en un sello de lacre 3D que cae y se asienta (1,35 s) con golpe sordo.
Uso: python3 montar_v5.py auditoria|fotos t…|video|audio|final   (salida en SALIDA_V5/arropiero_v5_PELICULA.mp4)
"""
import os, sys, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import montar_v4 as V4
import montar as MO
import audio_hp as AU
import escenas as ES

NOMBRE = 'arropiero'
MO.SAL = os.path.join(AQUI, 'SALIDA_V5'); os.makedirs(MO.SAL, exist_ok=True)
G = os.path.join(AQUI, '3d', 'gancho')
NOTA = 'RECREACIÓN 3D · FIGURAS SIN ROSTRO · NO ES EL LUGAR REAL'
GANCHO = [
    ('g1_velas', 'Confesó cuarenta y ocho asesinatos', 'Nunca se sentó en un banquillo'),
    ('g2_banquillo', 'Nunca se sentó en un banquillo', 'Enero de 1971'),
    ('g3_calle', 'Enero de 1971', 'El Puerto de Santa María'),
    ('g4_linterna', 'La policía investiga la muerte', 'El hombre que la acompañaba'),
    ('g5_detenido', 'El hombre que la acompañaba', 'Se llama Manuel Delgado Villegas'),
    ('g6_sentado', 'Se llama Manuel Delgado Villegas', 'Y cuando empieza a hablar'),
]
_c4 = ES.construir


def con_gancho(L):
    esc, ev, cues, golpes = _c4(L)
    ev = [e for e in ev if not (e['tipo'] == 'hp_video' and 'gancho_archivo' in e['p'].get('carpeta', ''))]
    nuevos = [dict(tipo='hp_video', en=a, hasta=b, p=dict(carpeta=os.path.join(G, n), fps=30, luz=1.3, nota='')) for n, a, b in GANCHO]
    nuevos[0]['off'] = -0.35                                                    # las velas desde el fotograma 0 (no el plano anterior)
    nuevos.append(dict(tipo='hp_video', en='Y cuando empieza a hablar', off=0.5, dur=1.35,  # DESPUÉS del gancho, sin cortarlo (tras la transición)
                       p=dict(carpeta=os.path.join(G, 'logo'), fps=30, luz=1.0, nota='', grado=False)))      # LOGO tras el gancho
    return esc, nuevos + ev, cues, golpes


ES.construir = con_gancho
_motor = MO.motor


def motor_logo():
    mo, cues = _motor()
    for e in mo.ev:
        if e['tipo'] == 'hp_video' and e['p'].get('carpeta', '').endswith('/logo'):
            mo.golpes = sorted(list(mo.golpes) + [round(e['t0'] + 0.5, 3)])           # golpe sordo cuando se asienta el sello
    return mo, cues


MO.motor = motor_logo

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'auditoria':
        mo, _ = MO.motor()
        a, b = V4.auditoria(mo); print(f'3D {a:.0f} % · banco/otros {b:.0f} %')
        for e in mo.ev:
            if e['tipo'] == 'hp_video' and e['t0'] < 25:
                print(round(e['t0'], 2), round(e['t1'], 2), os.path.basename(e['p']['carpeta']))
    elif cmd == 'final':
        mo, _ = MO.motor()
        AU.mezclar(mo, MO.SAL, os.path.join(MO.VID, 'AUDIO'), f'{NOMBRE}_v5_premix.mp4')
        src = os.path.join(MO.SAL, f'{NOMBRE}_v5_premix.mp4'); dst = os.path.join(MO.SAL, f'{NOMBRE}_v5_PELICULA.mp4')
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-c:v', 'copy', '-af', AU.AF_LIMITE, '-c:a', 'aac', '-b:a', '192k', dst], check=True)
        os.remove(src); print(dst)
    else:
        src = open(os.path.join(AQUI, 'montar.py')).read().split("if __name__ == '__main__':")[1]
        exec(compile("import sys\n" + "\n".join(l[4:] if l.startswith('    ') else l for l in src.splitlines()), 'montar_main', 'exec'),
             dict(MO.__dict__, motor=MO.motor, linea=MO.linea, _trozo=MO._trozo, SAL=MO.SAL))
