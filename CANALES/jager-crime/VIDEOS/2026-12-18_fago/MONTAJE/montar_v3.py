"""Fago · _v3_MOTOR2 (D-ESTUDIO-046): igual que la v2, pero el fondo deja de ser banco de imágenes.
Los planos de fondo salen de 15 dioramas 3D propios del Pirineo (3d/dioramas.py: pueblo de piedra de día y de noche, valle con río,
carretera de montaña de noche, bosque, archivo y galería), con planos de hasta 6 s y cámara siempre en movimiento. Del banco solo quedan
fotos de lugares de España del caso (Sevilla, Ibiza, Andalucía), y el reparto se mide y se anota en la ficha (≤ 25 %).
Uso: python3 montar_v3.py banco|fotos t…|video|audio|final   (salida en SALIDA_V3/fago_v3_MOTOR2.mp4)
"""
import os, sys, json, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import montar_v2 as V2                       # aplica construir() de la v2 y MotorHP2
import montar as MO
import motor2_hp as M2, estilo_hp as J, audio_hp as AU
import escenas as ES

MO.SAL = os.path.join(AQUI, 'SALIDA_V3'); os.makedirs(MO.SAL, exist_ok=True)
DIO = os.path.join(AQUI, '3d', 'dioramas')
CLIPS = os.path.join(MO.VID, 'MATERIAL', 'clips')
ESPANA = set()                                         # Fago: sin fotos de banco (todo 3D propio)
REC3D = 'RECREACIÓN 3D · NO ES EL LUGAR REAL'


def preparar():
    """Enlaza los dioramas renderizados como clips del banco (d3_*)."""
    for f in os.listdir(DIO):
        if f.endswith('.json') and os.path.isdir(os.path.join(DIO, f[:-5])):
            dst = os.path.join(CLIPS, 'd3_' + f[:-5])
            if not os.path.exists(dst):
                os.symlink(os.path.join(DIO, f[:-5]), dst)


def pool(vid):
    base = [p for p in ES.pool(vid) if set(p['temas']) & ESPANA and p['id'].startswith('pf')]
    dio = [dict(id='d3_' + f[:-5], temas=json.load(open(os.path.join(DIO, f)))['temas'], rec=REC3D)
           for f in sorted(os.listdir(DIO)) if f.endswith('.json') and os.path.isdir(os.path.join(DIO, f[:-5]))]
    return dio + base


def motor():
    preparar()
    L = MO.linea()
    esc, ev, cues, golpes = ES.construir(L)
    for e in esc:
        e['plano'] = max(e.get('plano', 2.0), 5.0)        # cambio de plano cada 4-8 s (D-043), con cámara 3D en movimiento
    mat = os.path.join(MO.VID, 'MATERIAL')
    banco = J.BancoHP(os.path.join(mat, 'fotos'), clips=CLIPS)
    afines = dict(ES.AFINES); comodin = ['archivo', 'montana', 'pueblo']
    return M2.MotorHP2(L, banco, esc, ev, golpes=golpes, pool=pool(MO.VID), max_plano=6.0, hueco=25.0, max_usos=5,
                       afines=afines, comodin=comodin), cues


MO.motor = motor
_c2 = ES.construir


def _sin_parallax(L):                 # la foto del parallax de la v2 era del Pirineo francés: fuera (solo España, D-046)
    esc, ev, cues, golpes = _c2(L)
    return esc, [e for e in ev if e['tipo'] != 'hp_parallax'], cues, golpes


ES.construir = _sin_parallax


def medir(mo):
    PROP = {'hp_video', 'hp_plano', 'hp_cronologia', 'hp_expediente', 'hp_croquis', 'hp_consta', 'hp_final', 'hp_recorte'}
    n = banco = 0; t = 0.0
    while t < mo.dur:
        n += 1
        if not any(e['tipo'] in PROP and e['t0'] <= t < e['t1'] for e in mo.ev):
            p = next((p for p in mo.planos if p['t0'] <= t < p['t1']), None)
            if p and p['img'] and not str(p['img']).startswith('d3_'):
                banco += 1
        t += 0.25
    return 100 * banco / n


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'banco':
        mo, _ = motor()
        print(f'planos {len(mo.planos)} · banco de imágenes {medir(mo):.0f} % del tiempo')
        print('\n'.join(mo.avisos) or 'sin avisos')
    elif cmd == 'final':
        mo, _ = motor()
        AU.mezclar(mo, MO.SAL, os.path.join(MO.VID, 'AUDIO'), 'fago_v3_premix.mp4')
        src = os.path.join(MO.SAL, 'fago_v3_premix.mp4'); dst = os.path.join(MO.SAL, 'fago_v3_MOTOR2.mp4')
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-c:v', 'copy', '-af', AU.AF_LIMITE, '-c:a', 'aac', '-b:a', '192k', dst], check=True)
        os.remove(src); print(dst)
    else:
        src = open(os.path.join(AQUI, 'montar.py')).read().split("if __name__ == '__main__':")[1]
        exec(compile("import sys\n" + "\n".join(l[4:] if l.startswith('    ') else l for l in src.splitlines()), 'montar_main', 'exec'),
             dict(MO.__dict__, motor=motor, linea=MO.linea, _trozo=MO._trozo, SAL=MO.SAL))
