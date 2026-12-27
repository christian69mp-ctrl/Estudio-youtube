"""Locución real (Carmen, 6 bloques) → pista de voz con pausas de revelación impuestas + tiempos reales por frase.
1) Whisper con marcas por palabra  2) alineación difflib guion↔transcripción  3) hueco mínimo antes de cada revelación
(frase ≤5 palabras o tras ('S',s)): s o 0,7 s  4) AUDIO/voz/<bloque>.wav + AUDIO/voz/tiempos.json"""
import json, re, sys, difflib, unicodedata, subprocess, pathlib
import numpy as np
def leer(f, sr=44100):
    raw = subprocess.run(['ffmpeg','-v','error','-i',str(f),'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw, np.float32).copy(), sr
def escribir(f, z, sr):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-',str(f)],input=z.astype(np.float32).tobytes(),check=True)
R = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / 'PILOTO'))
from guion import G
BLO = ['0_gancho', '1_madrugada', '2_monopatin', '3_profesor', '4_mito38', '5_precio']
SR = 44100
def norm(w):
    w = unicodedata.normalize('NFD', w.lower()); w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]', '', w)
def palabras(mp3, cache):
    if cache.exists(): return json.loads(cache.read_text())
    from faster_whisper import WhisperModel
    m = WhisperModel('small', device='cpu', compute_type='int8')
    a16, _ = leer(mp3, 16000)
    segs, _ = m.transcribe(a16, language='es', word_timestamps=True, vad_filter=False)
    ws = [dict(w=w.word.strip(), s=w.start, e=w.end) for s in segs for w in s.words]
    cache.write_text(json.dumps(ws, ensure_ascii=False)); return ws
out = {}; (R / 'AUDIO/voz').mkdir(exist_ok=True)
for bi, (cap, _, items) in enumerate(G):
    frases, req, pend = [], [], None
    for it in items:
        if isinstance(it, tuple):
            if it[0] == 'S': pend = it[1]
            continue
        if ': no es el primero.' in it:          # revelación dentro de frase: se separa (D-062, toma 2)
            a, b = it.split(': ', 1); frases += [a + ':', b[0].upper() + b[1:]]; req += [pend or 0.0, 0.7]; pend = None; continue
        frases.append(it)
        req.append(pend if pend else (0.7 if len(it.split()) <= 5 else 0.0)); pend = None
    ws = palabras(R / f'AUDIO/bloques/{BLO[bi]}.mp3', R / f'AUDIO/voz/{BLO[bi]}_palabras.json')
    gt, gi = [], []
    for fi, f in enumerate(frases):
        for t in f.split():
            if norm(t): gt.append(norm(t)); gi.append(fi)
    wt = [norm(w['w']) for w in ws]
    sm = difflib.SequenceMatcher(None, gt, wt, autojunk=False)
    ini, fin = [None]*len(frases), [None]*len(frases)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            fi = gi[a+k]; w = ws[b+k]
            if ini[fi] is None: ini[fi] = w['s']
            fin[fi] = w['e']
    # rellena huecos de alineación por interpolación
    for i in range(len(frases)):
        if ini[i] is None:
            prev = fin[i-1] if i else 0.0
            nxt = next((ini[j] for j in range(i+1, len(frases)) if ini[j] is not None), ws[-1]['e'])
            ini[i] = prev + 0.05; fin[i] = max(ini[i] + 0.3, nxt - 0.05)
            print('  ⚠ sin alinear:', BLO[bi], frases[i][:50])
    y, sr = leer(R / f'AUDIO/bloques/{BLO[bi]}.mp3')
    h = int(0.02 * sr); n = len(y) // h
    db = 20 * np.log10(np.sqrt((y[:n*h].reshape(n, h) ** 2).mean(1)) + 1e-9); sil = db < -40
    def hueco_real(t, t0):                   # silencio contiguo entre el fin de la frase anterior y t (+0,3), el más cercano a t
        a, b = max(0, int((min(t0, t) - 0.1) / 0.02)), min(n, int(t / 0.02) + 15); runs = []; run = 0
        for j in range(a, b):
            if sil[j]: run += 1
            else:
                if run: runs.append((run, j - run))
                run = 0
        if run: runs.append((run, b - run))
        runs = [r for r in runs if r[0] >= 5] or runs or [(0, int(t / 0.02))]
        r = max(runs, key=lambda r: (r[0] >= 10, r[1]))   # el último hueco ≥0,2 s antes de t
        return r[0] * 0.02, (r[1] + r[0] / 2) * 0.02
    piezas, cur, desfase, T = [], 0, 0.0, []
    for i in range(len(frases)):
        if i and req[i] > 0:
            dur, mitad = hueco_real(ini[i], fin[i-1])
            extra = max(0.0, req[i] - dur)
            if extra > 0.02:
                corte = int(mitad * sr)
                piezas.append(y[cur:corte]); piezas.append(np.zeros(int(extra * sr), np.float32)); cur = corte
                desfase += extra
        T.append(dict(i=i, txt=frases[i], ini=round(ini[i] + desfase, 3), fin=round(fin[i] + desfase, 3), pausa_previa=req[i]))
    piezas.append(y[cur:])
    z = np.concatenate(piezas)
    # recorte de cola/cabeza a 0,15 s de margen
    escribir(R / f'AUDIO/voz/{BLO[bi]}.wav', z, sr)
    out[BLO[bi]] = dict(capitulo=cap, dur=round(len(z) / sr, 3), sr=sr, frases=T, añadido=round(desfase, 2))
    print(f'{BLO[bi]}: {len(frases)} frases · +{desfase:.2f} s de pausas · {len(z)/sr:.1f} s')
(R / 'AUDIO/voz/tiempos.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
