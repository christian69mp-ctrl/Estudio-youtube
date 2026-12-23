"""Fago · _v2_MOTOR2 (D-ESTUDIO-043): mismo guion y misma voz (0 créditos), montado con el motor 2.0 de HP.
Añade sobre escenas.py: maqueta 3D nocturna de la carretera en el gancho y el coche en la revelación (hp_video),
cronología de la detención, plano de la Jacetania, parallax del Pirineo y la frase de la sentencia subrayándose
(hp_expediente, sustituye al recorte). Empuje de cámara en rótulos largos (MotorHP2). Limitador −1,5 dBTP al final.
Uso: python3 montar_v2.py linea|fotos t…|video|audio|final   (salida en SALIDA_V2/fago_v2_MOTOR2.mp4)
"""
import os, sys, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import montar as MO
import motor2_hp as M2, estilo_hp as J, audio_hp as AU
import escenas as ES

MO.SAL = os.path.join(AQUI, 'SALIDA_V2'); os.makedirs(MO.SAL, exist_ok=True)
D3 = os.path.join(AQUI, '3d')
FOTO = os.path.join(MO.VID, 'MATERIAL', 'fotos', 'pf3029671.jpg')
_orig = ES.construir


def construir(L):
    esc, ev, cues, golpes = _orig(L)
    t = L.t
    V = lambda tipo, en, **k: dict(tipo=tipo, en=en, **k)
    ev = [e for e in ev if not (e['tipo'] == 'hp_recorte' or (e['tipo'] == 'hp_palabra' and e['en'] == 'Nunca llega'))]   # recorte → expediente; «Nunca llega» lo cuenta la maqueta
    t0 = t('Tres semanas después')
    nuevos = [
        V('hp_video', 'Se llama Miguel Grima', hasta='En un pueblo tan pequeño', p=dict(carpeta=os.path.join(D3, 'gancho_carretera'),
          nota='RECREACIÓN · CARRETERA GENÉRICA, ESQUEMA NO A ESCALA')),
        V('hp_cronologia', 'Tres semanas después', hasta='Que solo confesó', p=dict(titulo='FAGO · 2007', hitos=[
            dict(t=0.1, fecha='12-01', texto='el crimen'), dict(t=t('la Guardia Civil detiene a un vecino') - t0, fecha='02-02', texto='detenido\ny confiesa'),
            dict(t=t('Pero dos días más tarde') - t0, fecha='04-02', texto='se retracta')], cuenta=['+3 SEMANAS', '+2 DÍAS'])),
        V('hp_plano', 'Fago es un pueblo del Pirineo', off=2.0, hasta='Miguel Grima llega a la alcaldía', p=dict(titulo='LA JACETANIA · HUESCA', dur=4.0,
          foco=(0.4, 0.4), zoom=(1.0, 1.1), elementos=[
            dict(tipo='camino', pts=[(547, 354), (700, 420), (1137, 489), (1300, 700), (1394, 860)], t=0.0, d=0.4),
            dict(tipo='pin', xy=(547, 354), nombre='FAGO', lado='l', t=0.1, d=0.3, size=52),
            dict(tipo='pin', xy=(640, 300), nombre='ANSÓ', lado='t', t=0.3, d=0.25, size=34),
            dict(tipo='pin', xy=(1137, 489), nombre='JACA', lado='r', t=0.45, d=0.25, size=38),
            dict(tipo='pin', xy=(1394, 860), nombre='HUESCA', lado='r', t=0.6, d=0.25, size=38),
            dict(tipo='texto', xy=(560, 470), nombre='unas decenas de vecinos', t=0.8, d=0.2, size=34, lacre=True)])),
        V('hp_parallax', 'Pero esa amistad se rompe', hasta='Y aquí hay un dato', p=dict(foto=FOTO, horizonte=0.64, dir=1,
          aviso='IMAGEN DE ARCHIVO · NO ES FAGO')),
        V('hp_expediente', 'La sentencia que llegaría años después', hasta='Pero eso no es lo peor', p=dict(
            rotulo='SENTENCIA · AUDIENCIA PROVINCIAL DE HUESCA · 2009', lineas_previas=['Así veía Mainar al alcalde,', 'según la sentencia:'],
            frase='«Arbitrario y despótico».', t_frase=t('«arbitrario') - t('La sentencia que llegaría años después'), t_subraya=t('«arbitrario') - t('La sentencia que llegaría años después') + 1.4,
            nota='PROFUNDA ANIMADVERSIÓN', t_nota=t('animadversión') - t('La sentencia que llegaría años después') - 1.0)),
        V('hp_video', 'En el coche del alcalde', dur=4.2, p=dict(carpeta=os.path.join(D3, 'revelacion_coche'), nota='RECREACIÓN · COCHE GENÉRICO')),
    ]
    return esc, nuevos + ev, cues, golpes


ES.construir = construir
J.MotorHP = M2.MotorHP2

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'final':
        MO.AU = AU
        sys.argv = ['montar.py', 'final']
        mo, _ = MO.motor()
        loc = os.path.join(MO.VID, 'AUDIO', 'locucion.wav')
        AU.mezclar(mo, MO.SAL, os.path.join(MO.VID, 'AUDIO'), 'fago_v2_premix.mp4')
        src = os.path.join(MO.SAL, 'fago_v2_premix.mp4'); dst = os.path.join(MO.SAL, 'fago_v2_MOTOR2.mp4')
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-c:v', 'copy', '-af', AU.AF_LIMITE, '-c:a', 'aac', '-b:a', '192k', dst], check=True)
        os.remove(src); print(dst)
    else:
        src = open(os.path.join(AQUI, 'montar.py')).read().split("if __name__ == '__main__':")[1]
        exec(compile("import sys\n" + "\n".join(l[4:] if l.startswith('    ') else l for l in src.splitlines()), 'montar_main', 'exec'),
             dict(MO.__dict__, motor=MO.motor, linea=MO.linea, _trozo=MO._trozo, SAL=MO.SAL))
