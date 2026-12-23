"""El Arropiero · _v2_MOTOR2 (D-ESTUDIO-043): mismo guion y misma voz (0 créditos), montado con el motor 2.0 de HP.
Añade sobre escenas.py: archivo 3D con las 48 carpetas en el gancho y la revelación «48 → unas 20 → 7 u 8» (hp_video,
sustituye a la hoja de la cifra), cronología 1943 → 1971, parallax de Ibiza y el diagnóstico en un expediente con la
frase subrayada (sustituye al rótulo «NO APTO»). Empuje de cámara en rótulos largos (MotorHP2). Limitador −1,5 dBTP.
Uso: python3 montar_v2.py fotos t…|video|audio|final   (salida en SALIDA_V2/arropiero_v2_MOTOR2.mp4)
"""
import os, sys, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import montar as MO
import motor2_hp as M2, estilo_hp as J, audio_hp as AU
import escenas as ES

MO.SAL = os.path.join(AQUI, 'SALIDA_V2'); os.makedirs(MO.SAL, exist_ok=True)
D3 = os.path.join(AQUI, '3d')
FOTO_IBIZA = os.path.join(MO.VID, 'MATERIAL', 'fotos', 'pf437876.jpg')
_orig = ES.construir
NOMBRE = 'arropiero'


def construir(L):
    esc, ev, cues, golpes = _orig(L)
    t = L.t
    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    ev = [e for e in ev if not ((e['tipo'] == 'hp_consta' and e['en'] == 'Y el resultado es este') or
                                (e['tipo'] == 'hp_palabra' and e['en'] in ('Confesó cuarenta y ocho asesinatos', 'le diagnosticaron un trastorno mental grave')))]
    tn = t('Manuel Delgado Villegas había nacido'); tm = t('Los médicos que lo examinaron')
    nuevos = [
        V('hp_video', 'Confesó cuarenta y ocho asesinatos', hasta='Enero de 1971', p=dict(carpeta=os.path.join(D3, 'gancho_archivo'),
          nota='RECREACIÓN · 48 CARPETAS, UNA POR CONFESIÓN')),
        V('hp_cronologia', 'Manuel Delgado Villegas había nacido', off=2.0, hasta='El primer crimen que se le atribuye', p=dict(titulo='MANUEL DELGADO VILLEGAS', hitos=[
            dict(t=0.1, fecha='1943', texto='nace en Sevilla'), dict(t=t('Cuando lo detienen') - tn - 2.0, fecha='1971', texto='detenido\na los 27 años')],
            cuenta=['+27 AÑOS'])),
        V('hp_video', 'Y el resultado es este', hasta='Pero eso no es lo peor', p=dict(carpeta=os.path.join(D3, 'revelacion_archivo'),
          nota='RECREACIÓN · UNA CARPETA POR CONFESIÓN')),
        V('hp_parallax', 'Ibiza, verano de 1967', hasta='Según ha publicado elDiario.es', p=dict(foto=FOTO_IBIZA, horizonte=0.62, dir=-1,
          aviso='IMAGEN DE ARCHIVO · NO ES EL LUGAR DEL CASO')),
        V('hp_expediente', 'Los médicos que lo examinaron', hasta='Así que uno de los hombres', p=dict(rotulo='DIAGNÓSTICO',
          lineas_previas=['Los médicos que lo examinaron', 'le diagnosticaron:'], frase='Un trastorno mental grave.',
          t_frase=t('trastorno') - tm - 0.3, t_subraya=t('trastorno') - tm + 1.2, nota='NO APTO PARA SER JUZGADO',
          t_nota=t('Y con ese diagnóstico') - tm + 1.0, atribucion='Según las crónicas del caso')),
    ]
    return esc, nuevos + ev, cues, golpes


ES.construir = construir
J.MotorHP = M2.MotorHP2

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'final':
        mo, _ = MO.motor()
        AU.mezclar(mo, MO.SAL, os.path.join(MO.VID, 'AUDIO'), f'{NOMBRE}_v2_premix.mp4')
        src = os.path.join(MO.SAL, f'{NOMBRE}_v2_premix.mp4'); dst = os.path.join(MO.SAL, f'{NOMBRE}_v2_MOTOR2.mp4')
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-c:v', 'copy', '-af', AU.AF_LIMITE, '-c:a', 'aac', '-b:a', '192k', dst], check=True)
        os.remove(src); print(dst)
    else:
        src = open(os.path.join(AQUI, 'montar.py')).read().split("if __name__ == '__main__':")[1]
        exec(compile("import sys\n" + "\n".join(l[4:] if l.startswith('    ') else l for l in src.splitlines()), 'montar_main', 'exec'),
             dict(MO.__dict__, motor=MO.motor, linea=MO.linea, _trozo=MO._trozo, SAL=MO.SAL))
