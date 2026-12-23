"""Monta el vídeo 2026-12-23_portabales-necora.

Uso:
  python3 montar.py linea                 # genera linea_tiempo.json (estimada o desde alineación)
  python3 montar.py fotos 0 12.5 95 ...   # fotogramas sueltos para revisar
  python3 montar.py video [t0 t1]         # render en paralelo (4 procesos) → SALIDA/video_mudo.mp4
  python3 montar.py audio                 # música + efectos → SALIDA/musica.wav, SALIDA/efectos.wav
  python3 montar.py final                 # mezcla (con voz si existe AUDIO/locucion.mp3) y une → SALIDA/portabales_montaje.mp4

Cuando exista AUDIO/alineacion.json (ElevenLabs), la línea de tiempo se toma de ahí y todo se recoloca.
"""
import sys, os, json, subprocess
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__))
VID = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(VID, '../../../../ESTUDIO/herramientas/video/montaje'))
sys.path.insert(0, AQUI)
import linea_tiempo as LT
import motor as M
import escenas as ES

SAL = os.path.join(AQUI, 'SALIDA'); os.makedirs(SAL, exist_ok=True)
NB = int(os.environ.get("NB", 2))   # bloques de voz
# frases medidas en la muestra de voz «Santiago» (silencedetect)
MEDIDAS = [(0.0, 3.49), (3.89, 6.86), (7.54, 9.73), (10.15, 11.81), (12.40, 14.52), (15.08, 16.76), (17.11, 19.64), (20.08, 21.76), (22.19, 25.20)]


def linea():
    al = os.path.join(VID, 'AUDIO', 'alineacion.json')
    voces = [os.path.join(VID, 'AUDIO', f'voz_{i}.mp3') for i in range(1, NB + 1)]
    pw = os.path.join(VID, 'AUDIO', 'palabras_whisper.json')
    if all(os.path.exists(v) for v in voces):
        bl = [open(os.path.join(VID, 'AUDIO', f'bloque_{i}.txt')).read() for i in range(1, NB + 1)]
        if os.path.exists(pw):      # tiempos exactos palabra a palabra (transcripción Whisper)
            fs = LT.construir_desde_whisper(bl, voces, json.load(open(pw)), hueco=0.35, inicio=0.35)
        else:
            fs = LT.construir_desde_audio(bl, voces, hueco=0.35, inicio=0.35)
    elif os.path.exists(al):
        fs = LT.construir(open(os.path.join(VID, 'LOCUCION_V4_TAGS.txt')).read(), alineacion=json.load(open(al)))
    else:
        sys.exit('ERROR: faltan voz_1..4.mp3')
    return LT.Linea(fs)


def motor():
    L = linea()
    esc, ev, cues, golpes = ES.construir(L)
    mat = os.path.join(VID, 'MATERIAL')
    banco = M.Banco(os.path.join(mat, 'fotos'), clips=os.path.join(mat, 'clips'))
    # Reglas del encargo: ningún plano > 2 s, máx. 3 usos por pieza, ≥ 90 s entre usos, nunca en planos seguidos
    mo = M.Motor(L, banco, esc, ev, claves=ES.CLAVES, golpes=golpes, llamadas=ES.LLAMADAS, pool=ES.pool(VID),
                 max_plano=2.0, hueco=90.0, max_usos=3, afines=ES.AFINES, comodin=ES.COMODIN)
    # Motor 2.0: las tomas 3D son continuas (sin cortes): se unen los planos seguidos del mismo clip 3D y arrancan en 0
    pl = []
    for p in mo.planos:
        if pl and str(p['img']).startswith('3d_') and p['img'] == pl[-1]['img']:
            pl[-1]['t1'] = p['t1']; continue
        if str(p['img']).startswith('3d_'):
            p['seed'] = 0; p['mov'] = 'in'
        pl.append(p)
    mo.planos = pl
    return mo, cues


def _trozo(args):
    i, t0, t1 = args
    mo, _ = motor()
    return mo.render(os.path.join(SAL, f'parte_{i:02d}.mp4'), t0, t1, crf=23)


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'linea':
        L = linea(); L.guardar(os.path.join(AQUI, 'linea_tiempo.json'))
        print(f'duración voz ≈ {L.fin/60:.1f} min · {len(L.words)} palabras')
    elif cmd == 'fotos':
        mo, _ = motor()
        from PIL import Image
        for s in sys.argv[2:]:
            Image.fromarray(mo.frame(float(s))).save(os.path.join(SAL, f'foto_{float(s):07.2f}.jpg'), quality=88)
    elif cmd == 'reparto':
        mo, _ = motor()
        print(len(mo.planos), 'planos ·', len({p['img'] for p in mo.planos}), 'imágenes/clips distintos')
        largos = [p for p in mo.planos if p['t1'] - p['t0'] > 2.0 + 1e-6]
        seguidos = sum(1 for a, b in zip(mo.planos, mo.planos[1:]) if a['img'] == b['img'])
        ult = {}; cerca = 0
        for p in mo.planos:
            if p['img'] in ult and p['t0'] - ult[p['img']] < 90 - 1e-6:
                cerca += 1
            ult[p['img']] = p['t1']
        print(f'planos > 2 s: {len(largos)} · misma pieza en planos seguidos: {seguidos} · reusos a < 90 s: {cerca} · máx usos: {max(mo.usos.values())}')
        print('máx. usos:', sorted(mo.usos.items(), key=lambda x: -x[1])[:8])
        print('\n'.join(mo.avisos) or 'sin avisos')
    elif cmd == 'video':
        mo, _ = motor()
        t0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
        t1 = float(sys.argv[3]) if len(sys.argv) > 3 else mo.dur
        n = 8; paso = (t1 - t0) / n
        partes = [(i, t0 + i * paso, t0 + (i + 1) * paso) for i in range(n)]
        with Pool(4) as p:
            fs = p.map(_trozo, partes)
        lst = os.path.join(SAL, 'lista.txt')
        open(lst, 'w').write(''.join(f"file '{f}'\n" for f in fs))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(SAL, 'video_mudo.mp4')], check=True)
        for f in fs:
            os.remove(f)
        print('ok', t0, t1)
    elif cmd == 'audio':
        import audio as AU
        mo, cues = motor()
        AU.componer(mo, cues, SAL)
    elif cmd == 'final':
        import audio as AU
        loc = os.path.join(VID, 'AUDIO', 'locucion.wav')
        voces = [os.path.join(VID, 'AUDIO', f'voz_{i}.mp3') for i in range(1, NB + 1)]
        if not os.path.exists(loc):
            if not all(os.path.exists(v) for v in voces):
                sys.exit('ERROR: no hay locución (AUDIO/locucion.wav ni voz_1..4.mp3); no se mezcla un vídeo sin voz')
            # mismos huecos que la línea de tiempo: 0,35 s entre bloques (el 0,35 inicial lo pone la mezcla)
            ins = sum((['-i', v] for v in voces), [])
            fc = ''.join(f'[{i}:a]aresample=44100,aformat=channel_layouts=stereo[a{i}];' for i in range(NB))
            fc += f'[{NB}:a]asplit={NB - 1}' + ''.join(f'[s{i}]' for i in range(NB - 1)) + ';'
            fc += ''.join(f'[a{i}][s{i}]' for i in range(NB - 1)) + f'[a{NB - 1}]concat=n={2 * NB - 1}:v=0:a=1[o]'
            subprocess.run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-f', 'lavfi', '-t', '0.35', '-i', 'anullsrc=r=44100:cl=stereo',
                            '-filter_complex', fc, '-map', '[o]', loc], check=True)
            print('locución reconstruida desde voz_1..4')
        mo, _ = motor()
        AU.mezclar(mo, SAL, os.path.join(VID, 'AUDIO'), 'portabales_montaje.mp4')
