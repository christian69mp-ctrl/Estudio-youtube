"""Short vertical 3D (D-ESTUDIO-047): escena 3D propia en todo el Short.
- Cámara 3D real con profundidad de campo; un plano nuevo cada ~3-4,5 s, cortado en la frase.
- Nunca dos movimientos iguales seguidos. Subtítulo de una palabra cada vez.
- Audio del largo AUDIO OK (voz + música + SFX). Acabado: LUT, grano, desenfoque de movimiento y -14 LUFS.
uso: python3 short3d.py cfg.json [solo_render|solo_montaje]
"""
import sys, json, math, os, subprocess, re
S = '/tmp/claude-0/s/239389360154/scratchpad'
C = json.load(open(sys.argv[1])); MODE = sys.argv[2] if len(sys.argv) > 2 else 'todo'
OUT = C['out']; os.makedirs(OUT, exist_ok=True); FR = f'{OUT}/frames'; os.makedirs(FR, exist_ok=True)
OBJ = C['obj']; F = C['focus']; s = C.get('scale', 1.0); fx, fy, fz = F

def parse(words):
    t = words.split(); out = []
    for i in range(0, len(t) - 1, 2):
        a, b = t[i].split('-'); out.append([float(a), float(b), t[i + 1]])
    return out
W = []; off = 0.0
for a, b in C['segs']:
    for st, en, w in parse(C['words']):
        if st >= a - 0.02 and st < b: W.append((st - a + off, min(en, b) - a + off, w))
    off += b - a
DUR = off

import re as _re
_IPA=_re.compile(r"[/ˈˌɒəʃʒθðŋɪʊɛæɑɔʌɜɹɾʔː]")
_bad=[w for _,_,w in W if _IPA.search(w)]+[x for x in (C['hook1'],C['hook2'],C['end']) if _IPA.search(x.replace('\\N',''))]
if _bad: raise SystemExit(f'PARADO: subtítulo con alfabeto fonético o barra: {_bad[:5]}')

# --- cortes: ~3,6 s, en el arranque de una palabra (mejor tras puntuación)
cuts = [0.0]; t = 0.0
while DUR - t > 5.2:
    cand = [x[0] for i, x in enumerate(W) if t + 3.0 <= x[0] <= t + 4.6]
    pun = [x[0] for i, x in enumerate(W) if t + 3.0 <= x[0] <= t + 4.6 and i > 0 and re.search(r'[.,;:?!…]$', W[i - 1][2])]
    pool = pun or cand
    t = min(pool, key=lambda v: abs(v - (t + 3.6))) if pool else t + 3.6
    cuts.append(round(t * 30) / 30)
cuts.append(DUR)

LIFT = C.get('lift', 0.0)
def orb(ang, r, h):
    a = math.radians(ang); return [fx + r * math.sin(a), h + LIFT, fz + r * math.cos(a)]
def P(dx, dy, dz): return [fx + dx * s, fy + dy * s + LIFT, fz + dz * s]
def T(dx, dy, dz): return [fx + dx * s, fy + dy * s, fz + dz * s]
MOV = {
 'push':   lambda: ([P(0.25, 0.5, -2.4), P(0.05, 0.15, -0.95)], [F, F]),
 'orbitL': lambda: ([orb(200, 1.3 * s, fy + 0.35 * s), orb(245, 1.25 * s, fy + 0.3 * s)], [F, F]),
 'macro':  lambda: ([P(-0.38, 0.12, -0.6), P(0.38, 0.1, -0.55)], [F, F]),
 'crane':  lambda: ([P(0.05, 2.0, -0.45), P(0.35, 0.28, -1.35)], [F, F]),
 'low':    lambda: ([P(-1.0, -0.22, -1.15), P(1.0, -0.18, -1.1)], [T(0, 0.12, 0), T(0, 0.12, 0)]),
 'orbitR': lambda: ([orb(160, 1.3 * s, fy + 0.4 * s), orb(115, 1.3 * s, fy + 0.3 * s)], [F, F]),
 'reveal': lambda: ([[0.4, 2.4, -7.5], P(0.1, 0.45, -2.0)], [T(0, 0.2, 0), F]),
 'back':   lambda: ([orb(20, 1.5 * s, fy + 0.5 * s), orb(60, 1.4 * s, fy + 0.35 * s)], [F, F]),
}
ORDER = C.get('order', ['orbitL', 'macro', 'crane', 'low', 'orbitR', 'reveal', 'back', 'macro', 'orbitL', 'crane'])
shots = []
for k in range(len(cuts) - 1):
    mv = 'push' if k == 0 else ORDER[(k - 1) % len(ORDER)]
    if shots and shots[-1][2] == mv: mv = ORDER[k % len(ORDER)]
    shots.append((cuts[k], cuts[k + 1], mv))

def swing_target(t):   # incensario: el objetivo sigue la oscilación
    a = 0.55 * math.sin(t * 1.15); return [0, 7.4 - 5.98 * math.cos(a), 0.2 - 5.98 * math.sin(a)]

def keys_for(a, b, mv):
    (p0, p1), (q0, q1) = MOV[mv]()
    SIDE = {'low': ([4.6, 0.9, 0.9], [4.2, 1.1, -0.5]), 'crane': ([3.2, 5.2, 0.4], [4.4, 2.6, 0.0]),
            'back': ([-4.6, 1.8, -0.6], [-4.3, 1.6, 0.6]), 'reveal': ([0.6, 2.2, -9.0], [0.4, 1.9, -6.2])}
    if C.get('track') == 'censer' and mv in SIDE:   # plano fijo amplio: el incensario cruza el encuadre volando
        p0, p1 = SIDE[mv]; ks = []; n = max(2, int((b - a) / 0.25) + 1)
        for i in range(n):   # paneo con retraso: sigue el 72 % del recorrido
            u = i / (n - 1); t = a + u * (b - a); sw = swing_target(t)
            tg = [0, 1.9 + 0.8 * (sw[1] - 1.9), 0.2 + 0.8 * (sw[2] - 0.2)]
            ks.append([t, [p0[j] + (p1[j] - p0[j]) * u for j in range(3)], tg])
        return ks
    if C.get('track') == 'censer':
        ks = []; n = max(2, int((b - a) / 0.25) + 1)
        for i in range(n):
            u = i / (n - 1); t = a + u * (b - a); tg = swing_target(t)
            pp = [p0[j] + (p1[j] - p0[j]) * u for j in range(3)]
            rel = [pp[0] - fx, pp[1] - fy, pp[2] - fz]
            ks.append([t, [tg[0] + rel[0], tg[1] + rel[1], tg[2] + rel[2]], tg])
        return ks
    return [[a, p0, q0], [b, p1, q1]]

# realce: luz roja en las palabras clave «oscuras»
opts = [[st, en + 0.25, {'red': 1}] for st, en, w in W if any(k in w.lower() for k in C.get('red_kw', []))]
opts.append([0, 0.6, {'shake': 0.02}])
json.dump(opts, open(f'{OUT}/opts.json', 'w'))
json.dump({'cuts': cuts, 'shots': shots, 'dur': DUR}, open(f'{OUT}/plan.json', 'w'), ensure_ascii=False)
print('dur', round(DUR, 2), 'planos', len(shots), 'medio', round(DUR / len(shots), 2), [x[2] for x in shots])

def render(port, idxs):
    env = dict(os.environ, OBJ=json.dumps(OBJ), SCENE='scene2.html', PORT=str(port), VW='1080', VH='1920')
    for i in idxs:
        a, b, mv = shots[i]; kf = f'{OUT}/k_{i:02d}.json'; json.dump(keys_for(a, b, mv), open(kf, 'w'))
        n_exp = round(b * 30) - round(a * 30)
        have = sum(1 for f in range(round(a * 30), round(b * 30)) if os.path.exists(f'{FR}/f{f:04d}.jpg'))
        if have >= n_exp: continue
        subprocess.run(['node', f'{S}/m3d/render3d.js', kf, FR, str(a), str(b), f'{OUT}/opts.json'], env=env, cwd=f'{S}/m3d', capture_output=True)
        print('plano', i, mv, flush=True)

if MODE in ('todo', 'solo_render'):
    from multiprocessing import Process
    base = int(C.get('port', 8900)); nw = int(C.get('workers', 2))
    ps = [Process(target=render, args=(base + w, list(range(w, len(shots), nw)))) for w in range(nw)]
    [p.start() for p in ps]; [p.join() for p in ps]

def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); x = t % 60; return f"{h}:{m:02d}:{x:05.2f}"
if MODE in ('todo', 'solo_montaje'):
    kw = [k.lower() for k in C.get('kw', [])]
    ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "", "[V4+ Styles]",
     "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
     "Style: Sub,DejaVu Sans,104,&H00F2F2F2,&H00F2F2F2,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,7,3,2,60,60,520,1",
     "Style: Hook,DejaVu Serif,118,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64080B0E,1,0,0,0,100,100,0,0,3,18,0,8,50,50,170,1",
     "Style: Hook2,DejaVu Serif,74,&H003DA3E8,&H003DA3E8,&H00000000,&H64080B0E,1,0,0,0,100,100,0,0,3,14,0,8,60,60,410,1",
     "Style: End,DejaVu Serif,70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64080B0E,1,0,0,0,100,100,0,0,3,14,0,8,60,60,300,1",
     "Style: Rec,DejaVu Serif,30,&H00C0DCE9,&H00C0DCE9,&H00000000,&H80000000,0,0,0,0,100,100,1,0,1,2,0,9,40,40,60,1",
     "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    ass.append(f"Dialogue: 2,{ts(0)},{ts(2.8)},Hook,,0,0,0,,{C['hook1']}")
    ass.append(f"Dialogue: 2,{ts(0)},{ts(2.8)},Hook2,,0,0,0,,{C['hook2']}")
    ass.append(f"Dialogue: 0,{ts(0)},{ts(DUR)},Rec,,0,0,0,,{C.get('rec', 'RECREACIÓN 3D')}")
    for i, (st, en, w) in enumerate(W):
        end = W[i + 1][0] if i + 1 < len(W) and W[i + 1][0] - en < 0.6 else en + 0.15
        if st < 2.8: continue   # el gancho ocupa los primeros 2,8 s
        ww = w.upper(); key = any(k in w.lower() for k in kw)
        txt = ("{\\c&H003DA3E8&\\fscx112\\fscy112}" + ww) if key else ww
        ass.append(f"Dialogue: 1,{ts(st)},{ts(end)},Sub,,0,0,0,,{{\\fad(40,0)}}{txt}")
    ass.append(f"Dialogue: 2,{ts(max(0, DUR - 2.8))},{ts(DUR)},End,,0,0,0,,{C['end']}")
    open(f'{OUT}/subs.ass', 'w').write("\n".join(ass))
    # audio del largo AUDIO OK (con desplazamiento)
    o = C.get('audio_off', 0.0); n = len(C['segs'])
    fa = ";".join(f"[0:a]atrim={a + o}:{b + o},asetpts=PTS-STARTPTS[a{i}]" for i, (a, b) in enumerate(C['segs'])) + ";" + "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[ca]"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', C['audio'], '-filter_complex', fa, '-map', '[ca]', '-ar', '48000', f'{OUT}/audio.wav'], check=True)
    lut = f'{S}/m3d/archivos_dorado.cube'
    vf = f"tmix=frames=3:weights='1 2 1',lut3d={lut},noise=alls=4:allf=t,ass={OUT}/subs.ass,format=yuv420p"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-start_number', '0', '-i', f'{FR}/f%04d.jpg', '-i', f'{OUT}/audio.wav',
                    '-vf', vf, '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-c:a', 'aac', '-b:a', '192k', '-shortest', f'{OUT}/premix.mp4'], check=True)
    subprocess.run(['bash', f'{S}/audiook/norm4c.sh', f'{OUT}/premix.mp4', f"{OUT}/{C['name']}.mp4"], check=True)
    print('ok', f"{OUT}/{C['name']}.mp4")
