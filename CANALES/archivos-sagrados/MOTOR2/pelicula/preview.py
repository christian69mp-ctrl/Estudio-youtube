"""Vista previa de un fotograma por plano: python3 preview.py arca a1 [k...]  (k = índice de clave de cámara)."""
import sys, json, subprocess, importlib, os
mod = importlib.import_module(sys.argv[1] + '_pelicula'); nom = sys.argv[2]; ks = [int(k) for k in sys.argv[3:]] or [0, -1]
spec, dur = dict(mod.ESC)[nom](); spec = mod.sano(spec); S = '/tmp/claude-0/s/239389360154/scratchpad'
outs = []
for k in ks:
    c = spec['cam'][k]; sp = dict(spec, cam=[dict(c, t=0), dict(c, t=1)])
    for o in sp['objetos']:
        if o.get('kf'): kk = o['kf'][k if k >= 0 else len(o['kf']) - 1] if len(o['kf']) > 1 else o['kf'][0]; o['kf'] = [dict(kk, t=0), dict(kk, t=1)]
        if 'aparece' in o and k == -1: o['aparece'] = 0
    d = f'{mod.OUT}/{nom}'; p = f'{d}/prev_spec.json'; json.dump(sp, open(p, 'w'))
    mp4 = f'{d}/prev_{k}.mp4'; subprocess.run(['node', f'{mod.R3D}/render3d.js', p, mp4, '0.034', '30'], check=True, cwd=mod.R3D, stdout=subprocess.DEVNULL)
    jpg = f'{S}/pv_{nom}_{k}.jpg'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp4, '-frames:v', '1', '-vf', 'scale=640:-1', jpg], check=True); outs.append(jpg)
subprocess.run(['ffmpeg', '-v', 'error', '-y'] + sum([['-i', o] for o in outs], []) + ['-filter_complex', f'hstack={len(outs)}' if len(outs) > 1 else 'null', f'{S}/pv_{nom}.jpg'], check=True)
print(f'{S}/pv_{nom}.jpg')
