"""Cadena común del MOTOR 2.0 para rehacer un largo de Jager Aviación con escenas nuevas (23/12/2026).

Uso desde MONTAJE/montar_v2.py de cada proyecto:
    import montar_v2_comun as MV
    MV.ejecutar(AQUI, escenas_v2, 'learjet60')       # → SALIDA_V2/learjet60_v2_final.mp4

Pasos: vídeo (4 procesos, escenas_v2) → música + efectos (con los golpes y whooshes del motor 2) → mezcla con la locución
y loudnorm (-14 LUFS) → LUT del canal + recorte de 0,35 s (voz desde el primer fotograma) → medición ebur128.
No toca SALIDA/ (v1). Si la medición sale por debajo de -16 LUFS o con pico real > -1 dBTP, se para con error.
"""
import os, sys, subprocess, re
from multiprocessing import Pool

VER = os.environ.get('VERSION', 'v2')          # v3 = largo entero con cámara viva (D-ESTUDIO-043)
LUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'datos', 'jager_aviacion.cube')


def preparar_modulos(aqui, escenas_v2):
    sys.path.insert(0, aqui)
    sys.modules['escenas'] = escenas_v2
    import montar as MO
    import tecnica_ja8, tecnica_ja9   # noqa: F401 (registran ja8_* y ja9_*)
    MO.ES = escenas_v2
    MO.SAL = os.path.join(aqui, 'SALIDA_V2' if VER == 'v2' else 'SALIDA_' + VER.upper()); os.makedirs(MO.SAL, exist_ok=True)
    if VER != 'v2':
        tecnica_ja9.activar_camara_viva()      # D-ESTUDIO-043: nada quieto más de 4 s en todo el largo
    return MO


def medir(f):
    r = subprocess.run(['ffmpeg', '-nostats', '-hide_banner', '-i', f, '-map', '0:a:0', '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    r = r[r.rfind('Summary'):]
    I = float(re.search(r'I:\s+(-?[\d.]+) LUFS', r).group(1)); P = float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', r).group(1))
    return I, P


def normalizar(f):
    """loudnorm en dos pasadas (-14 LUFS, pico real -2 dBTP para que tras el AAC quede ≤ -1,5); la imagen se copia."""
    import json as _j
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-map', '0:a', '-af', 'loudnorm=I=-14:TP=-2:LRA=11:print_format=json',
                        '-f', 'null', '-'], capture_output=True, text=True).stderr
    d = _j.loads(r[r.rfind('{'):r.rfind('}') + 1])
    m = f"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}"
    tmp = f + '.norm.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-map', '0:v', '-map', '0:a', '-c:v', 'copy', '-af',
                    f'loudnorm=I=-14:TP=-2:LRA=11:{m}:linear=true,aresample=48000', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, f)


def prerender_globos(mo):
    """Renderiza antes los globos 3D (4 Chromium a la vez) para que los procesos del vídeo no esperen."""
    import tecnica_ja9 as G
    for e in mo.ev:
        if e['tipo'] == 'ja9_globo':
            G.preparar(e.get('p', {}), e['t1'] - e['t0'])


def ejecutar(aqui, escenas_v2, nombre, procesos=4, solo=None):
    MO = preparar_modulos(aqui, escenas_v2)
    import audio_ja as AU
    import tecnica_ja9 as G
    mo, cues = MO.motor()
    if solo == 'fotos':
        from PIL import Image
        prerender_globos(mo)
        for s in sys.argv[2:]:
            Image.fromarray(mo.frame(float(s))).save(os.path.join(MO.SAL, f'foto_{float(s):07.2f}.jpg'), quality=88)
        return
    if solo == 'gancho':      # solo el gancho (variante GANCHO=A/B/C), con el audio ya normalizado del final v2
        fin = float(os.environ.get('T_FIN', '11.3')); var = os.environ.get('GANCHO', 'B')
        prerender_globos(mo)
        mudo = os.path.join(MO.SAL, f'gancho_{var}_mudo.mp4'); mo.render(mudo, 0.35, fin, crf=18)
        ref = os.path.join(MO.SAL, f'{nombre}_{VER}_final.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mudo, '-i', ref, '-map', '0:v', '-map', '1:a:0', '-vf', f'lut3d={LUT}',
                        '-c:v', 'libx264', '-crf', '21', '-c:a', 'aac', '-b:a', '160k', '-af', f'afade=t=out:st={fin - 0.35 - 0.5:.2f}:d=0.5',
                        '-shortest', '-movflags', '+faststart', os.path.join(MO.SAL, f'gancho_{var}.mp4')], check=True)
        os.remove(mudo); print('gancho', var); return
    prerender_globos(mo)
    t0, t1 = 0.0, mo.dur; n = 8; paso = (t1 - t0) / n
    with Pool(procesos) as p:
        fs = p.map(MO._trozo, [(i, t0 + i * paso, t0 + (i + 1) * paso) for i in range(n)])
    lst = os.path.join(MO.SAL, 'lista.txt'); open(lst, 'w').write(''.join(f"file '{f}'\n" for f in fs))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy',
                    os.path.join(MO.SAL, 'video_mudo.mp4')], check=True)
    for f in fs:
        os.remove(f)
    AU.componer(mo, cues, MO.SAL)
    montaje = f'{nombre}_{VER}_montaje.mp4'
    AU.mezclar(mo, MO.SAL, os.path.join(MO.VID, 'AUDIO'), montaje)
    if not os.path.exists(LUT):
        G.lut_canal(LUT)
    final = os.path.join(MO.SAL, f'{nombre}_{VER}_final.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '0.35', '-i', os.path.join(MO.SAL, montaje), '-vf', f'lut3d={LUT}',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-c:a', 'copy', '-movflags', '+faststart', final], check=True)
    I, P = medir(final)
    if P > -1.5 or I < -15 or I > -13:      # norma de Muse (23/12): -14 LUFS y pico real ≤ -1,5 dBTP
        normalizar(final); I, P = medir(final)
    print(f'LUFS {I} · pico {P} dBTP · {final}')
    if I < -16 or P > -1.0:
        raise SystemExit(f'AUDIO FUERA DE NORMA: {I} LUFS / {P} dBTP')
    print('HECHO')
