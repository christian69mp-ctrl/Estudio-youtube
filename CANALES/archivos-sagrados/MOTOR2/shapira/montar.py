"""Montaje final del piloto (sin voz): capítulos + música por acto + diseño sonoro + acabado del canal.
- Música: music.py (propia, generada por código): un tema por capítulo; se corta a silencio 0,6 s antes de cada revelación.
- Sonido: síntesis propia vectorizada (whoosh, golpe grave, riser, boom, gota en la galería, viento, papel, sintonía del logo).
- Acabado: LUT dorada del canal, grano fino, viñeta y deriva de cámara de ±3 px; −14 LUFS y pico ≤ −1,5 dBTP."""
import os, re, json, subprocess, numpy as np, wave
S = '/tmp/claude-0/s/239389360154/scratchpad'; J = f'{S}/shap'; CL = f'{J}/clips'
CAPS = ['PROLOGO'] + [f'CAP{i}' for i in range(1, 10)] + ['CIERRE']
SR = 48000
LUT = f'{S}/m3d/archivos_dorado.cube'
SAL = f'{J}/shapira_CON_VOZ.mp4'


def env(n, a=0.01, r=0.3):
    t = np.arange(n) / SR; e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / max(r, 1e-4)); return e


def ruido_filtrado(n, f0, f1, seed=0):
    """ruido con un barrido de banda f0→f1 (por FFT a trozos)"""
    rng = np.random.default_rng(seed); x = rng.standard_normal(n); out = np.zeros(n); B = 4096
    for i in range(0, n, B):
        seg = x[i:i + B]; u = i / max(1, n); fc = f0 * (f1 / f0) ** u
        F = np.fft.rfft(seg); fr = np.fft.rfftfreq(len(seg), 1 / SR); g = np.exp(-((np.log(fr + 1) - np.log(fc)) ** 2) / 0.35)
        out[i:i + B] = np.fft.irfft(F * g, len(seg))
    return out / (np.abs(out).max() + 1e-9)


# ------------------------------------------------------------------ banco de SFX (regla de variedad sonora)
def _tono(n, f0, f1, dec):
    t = np.arange(n) / SR; return np.sin(2 * np.pi * (f0 + (f1 - f0) * t / max(t[-1], 1e-3) / 2) * t) * np.exp(-t * dec)


def banco():
    """46 variantes en 6 familias. Cada una es un «archivo» distinto (parámetros propios)."""
    B = {}
    for i, (f0, f1, d) in enumerate([(200, 3200, .6), (400, 5000, .45), (150, 1800, .8), (600, 6000, .35), (250, 2600, .55), (180, 4200, .7), (900, 3000, .4), (120, 1500, .9)]):
        n = int(d * SR); B[f'whoosh_{i+1:02d}'] = ('whoosh', 0.33 * ruido_filtrado(n, f0, f1, 10 + i) * np.sin(np.pi * np.linspace(0, 1, n)) ** (1.2 + 0.2 * i))
    for i, (f0, dec, ru) in enumerate([(58, 5, .12), (46, 3.5, .2), (72, 7, .08), (38, 2.8, .25), (64, 6, .15), (52, 4.2, .3), (80, 9, .1), (44, 3, .18)]):
        n = int(1.3 * SR); t = np.arange(n) / SR
        B[f'impacto_{i+1:02d}'] = ('impacto', 0.62 * np.sin(2 * np.pi * (f0 - 16 * t) * t) * np.exp(-t * dec) + ru * ruido_filtrado(n, 1200 - 90 * i, 250, 20 + i) * np.exp(-t * 30))
    for i, (f0, f1, d) in enumerate([(300, 6000, 1.6), (200, 4000, 2.0), (500, 8000, 1.2), (150, 3000, 2.4), (400, 5000, 1.8), (250, 7000, 1.4)]):
        n = int(d * SR); tt = np.linspace(0, 1, n)
        B[f'riser_{i+1:02d}'] = ('riser', 0.24 * ruido_filtrado(n, f0, f1, 30 + i) * tt ** (1.6 + .2 * i) + 0.07 * np.sin(2 * np.pi * (90 + 40 * i + 400 * tt ** 2) * np.arange(n) / SR) * tt)
    for i, (f0, f1, d) in enumerate([(5000, 300, .7), (4000, 200, .9), (6000, 500, .5), (3000, 150, 1.1), (7000, 400, .6), (4500, 250, .8)]):
        n = int(d * SR); x = ruido_filtrado(n, f0, f1, 40 + i)[::-1]; B[f'reverse_{i+1:02d}'] = ('reverse', 0.3 * x * np.linspace(0, 1, n) ** 2.2)
    for i, (f0, d) in enumerate([(41, 2.6), (36, 3.0), (46, 2.2), (33, 3.4), (49, 2.0), (39, 2.8)]):
        n = int(d * SR); t = np.arange(n) / SR
        s2 = sum(np.sin(2 * np.pi * f0 * h * t + h) / h ** 1.3 for h in range(1, 8)) * np.minimum(1, t / .04) * np.exp(-t * (1.2 + .1 * i))
        B[f'braam_{i+1:02d}'] = ('braam', 0.22 * s2 + 0.3 * np.sin(2 * np.pi * f0 * t) * np.exp(-t * 1.5))
    fol = {
        'papel_01': lambda: 0.2 * ruido_filtrado(int(.5 * SR), 3000, 5000, 50) * env(int(.5 * SR), .01, .12),
        'papel_02': lambda: 0.18 * ruido_filtrado(int(.7 * SR), 2200, 4200, 51) * env(int(.7 * SR), .03, .2),
        'papel_03': lambda: 0.16 * ruido_filtrado(int(.35 * SR), 4000, 6500, 52) * env(int(.35 * SR), .005, .08),
        'pergamino_01': lambda: 0.14 * ruido_filtrado(int(1.0 * SR), 1500, 3500, 53) * np.sin(np.pi * np.linspace(0, 1, int(1.0 * SR))),
        'piedra_01': lambda: 0.3 * ruido_filtrado(int(.9 * SR), 400, 900, 54) * env(int(.9 * SR), .02, .4),
        'piedra_02': lambda: 0.26 * ruido_filtrado(int(1.4 * SR), 250, 600, 55) * np.sin(np.pi * np.linspace(0, 1, int(1.4 * SR))),
        'piedra_03': lambda: 0.3 * ruido_filtrado(int(.4 * SR), 700, 1500, 56) * env(int(.4 * SR), .002, .07),
        'gota_01': lambda: _gota(1400, 0.23), 'gota_02': lambda: _gota(1100, 0.31), 'gota_03': lambda: _gota(1750, 0.19),
        'viento_01': lambda: 0.12 * ruido_filtrado(int(3 * SR), 500, 700, 57) * np.sin(np.pi * np.linspace(0, 1, int(3 * SR))),
        'viento_02': lambda: 0.11 * ruido_filtrado(int(3.4 * SR), 350, 520, 61) * np.sin(np.pi * np.linspace(0, 1, int(3.4 * SR))) ** 0.7,
        'viento_03': lambda: 0.12 * ruido_filtrado(int(2.6 * SR), 700, 1100, 62) * np.sin(np.pi * np.linspace(0, 1, int(2.6 * SR))),
        'viento_04': lambda: 0.10 * ruido_filtrado(int(4.0 * SR), 260, 900, 63) * np.sin(np.pi * np.linspace(0, 1, int(4.0 * SR))) ** 1.5,
        'viento_05': lambda: 0.11 * ruido_filtrado(int(3.0 * SR), 900, 450, 64) * np.sin(np.pi * np.linspace(0, 1, int(3.0 * SR))),
        'arena_02': lambda: 0.09 * ruido_filtrado(int(2.0 * SR), 3200, 2200, 65) * np.sin(np.pi * np.linspace(0, 1, int(2.0 * SR))),
        'arena_01': lambda: 0.1 * ruido_filtrado(int(2.2 * SR), 2500, 3500, 58) * np.sin(np.pi * np.linspace(0, 1, int(2.2 * SR))),
    }
    for k, fn in fol.items(): B[f'foley_{k}'] = ('foley', fn())
    for i, (f0, cola) in enumerate([(42, 2.6), (36, 3.2), (48, 2.2)]):   # explosión creíble: transitorio + cuerpo grave + cola + cascotes
        n = int((cola + 0.6) * SR); t = np.arange(n) / SR; rng = np.random.default_rng(70 + i)
        crack = ruido_filtrado(n, 2500, 1200, 71 + i) * np.exp(-t / 0.035)
        cuerpo = np.sin(2 * np.pi * (f0 - 14 * np.minimum(t, 1)) * t) * np.exp(-t / 0.55)
        retumbo = ruido_filtrado(n, 180, 60, 72 + i) * np.minimum(1, t / 0.05) * np.exp(-t / (cola / 3))
        casc = np.zeros(n)
        for j in range(40):
            a = int(rng.uniform(0.15, cola * 0.7) * SR); L = int(0.03 * SR); casc[a:a + L] += rng.uniform(.05, .2) * ruido_filtrado(L, 3500, 1800, 80 + j) * np.exp(-np.arange(L) / (0.008 * SR))
        x = 0.55 * crack + 0.9 * cuerpo + 0.6 * retumbo + casc
        B[f'explosion_{i+1:02d}'] = ('explosion', x / (np.abs(x).max() + 1e-9) * 0.95)
    # banco compartido del estudio (ESTUDIO/SFX_BANCO, propio y sintetizado): solo familias y foleys acordes con la época
    import csv
    raiz = '/home/user/Estudio-youtube/ESTUDIO/SFX_BANCO'; mapa = {'whoosh': 'whoosh', 'impacto': 'impacto', 'riser': 'riser', 'braam_drone': 'braam'}
    foley_ok = {'papel_arrugar': 'papel', 'papel_hoja': 'papel', 'pasos': 'piedra', 'puerta_golpe': 'piedra', 'latido': 'piedra'}
    if os.path.exists(f'{raiz}/MANIFIESTO.csv'):
        for r in csv.DictReader(open(f'{raiz}/MANIFIESTO.csv')):
            fam = mapa.get(r['familia']); base = os.path.basename(r['archivo']).replace('.flac', '')
            if r['familia'] == 'foley':
                sub = re.sub(r'_\d+$', '', base.replace('foley_', ''))
                if sub not in foley_ok: continue
                fam = 'foley'; nombre = f"foley_{foley_ok[sub]}_est_{base}"
            elif fam is None or ('ruido' in base and fam == 'riser'): continue
            else: nombre = f'est_{base}'
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f"{raiz}/{r['archivo']}", '-t', '4', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
            x = np.frombuffer(raw, np.float32).astype(np.float64)
            if len(x): B[nombre] = (fam, 0.5 * x / (np.abs(x).max() + 1e-9))
    return B


def _gota(f0, eco):
    n = int(1.4 * SR); t = np.arange(n) / SR; d = 0.25 * np.sin(2 * np.pi * (f0 - 600 * t) * t) * env(n, .001, .06)
    out = d.copy(); k = int(eco * SR); out[k:] += d[:-k] * .4; out[2 * k:] += d[:-2 * k] * .15; return out


def logo_sting():
    n = int(1.5 * SR); t = np.arange(n) / SR
    return 0.5 * np.sin(2 * np.pi * 55 * t) * np.exp(-6 * t) + 0.22 * np.sin(2 * np.pi * 880 * t) * np.exp(-9 * t) + 0.16 * np.sin(2 * np.pi * 1320 * t) * np.exp(-12 * t)


def sting_capitulo(j):
    """11 variantes del sonido del stinger (tono, timbre y ataque distintos) para que no se repita"""
    n = int(1.0 * SR); t = np.arange(n) / SR; rng = np.random.default_rng(100 + j)
    f0 = [49, 55, 41, 62, 46, 52, 58, 44, 66, 51, 47][j % 11]; arm = [(2, 3), (3, 5), (2, 5), (4, 6), (3, 4), (2, 6), (3, 7), (5, 6), (2, 4), (4, 7), (3, 6)][j % 11]
    sub = np.sin(2 * np.pi * (f0 + 30 * np.exp(-t * 18)) * t) * np.exp(-t * 5)
    bri = sum(np.sin(2 * np.pi * f0 * 8 * h * t + h) for h in arm) * np.exp(-t * (8 + 2 * j)) * 0.12
    sw = np.convolve(rng.standard_normal(n), np.ones(40) / 40, mode='same') * np.clip(t / 0.25, 0, 1) * np.exp(-np.maximum(0, t - 0.25) * 14) * 0.25
    x = np.roll(0.55 * sub + bri, int(0.3 * SR)) * (np.arange(n) > 0.3 * SR) + sw
    return 0.6 * x / (np.abs(x).max() + 1e-9)


def familia(tipo, img):
    """sonido de la hoja de plan → familia; el foley sale de lo que se ve (regla 4)"""
    galeria = any(k in img for k in ('Serapeum', 'Sacrophag', 'Stones', 'G1856', 'ovedc', 'Pl._', 'Diagram', 'ESQ'))
    exterior = img.startswith('p') or 'Saqqara' in img or 'Sphinx' in img or 'Gizah' in img
    if tipo == 'whoosh': return 'whoosh'
    if tipo == 'hit': return 'reverse' if img.startswith(('CARD', 'EXP:')) else 'impacto'
    if tipo == 'boom': return 'explosion' if img.startswith('EXPLOSION') else 'braam'
    if tipo == 'riser': return 'riser'
    if tipo == 'paper' or img.startswith('DOC'): return 'foley:papel'
    if tipo == 'drip': return 'foley:gota' if galeria else 'foley:piedra'
    if tipo == 'wind': return 'foley:arena' if exterior and 'p4' in img else 'foley:viento'
    return None


def asignar(ev, cortes, B=None):
    """ev: [(t, tipo, img)] ordenados. Devuelve ([(t, archivo|None, tipo, img, motivo_seco)], usos).
    Reglas: mismo archivo ≥ 90 s y ≤ 3 usos; ≥ 50 % de cortes en seco (sobran whooshes primero, luego foley; nunca golpes de revelación)."""
    B = B or banco(); fams = [(t, k, img, familia(k, img) if k != 'logo' else 'logo') for t, k, img in ev]
    fams = [x for x in fams if x[3] is not None]
    limite = int(cortes * 0.5)
    for quitar in ('whoosh', 'foley'):
        while len(fams) > limite:
            idx = [i for i, x in enumerate(fams) if x[3].split(':')[0] == quitar]
            if not idx: break
            del fams[idx[len(idx) // 2] if len(idx) > 2 else idx[0]]
    usos = {k: [] for k in B}; out = []
    for t, k, img, fam in fams:
        if fam == 'logo': out.append((t, 'logo_sintonia', k, img, '')); continue
        cand = [n for n, (fa, _) in B.items() if (fa == fam.split(':')[0] and (':' not in fam or fam.split(':')[1] in n))] or [n for n, (fa, _) in B.items() if fa == 'foley']
        lib = [n for n in cand if len(usos[n]) < 3 and all(t - u >= 90 for u in usos[n])]
        if not lib: out.append((t, None, k, img, f'{fam} sin variante libre')); continue
        n = min(lib, key=lambda z: (len(usos[z]), z)); usos[n].append(t); out.append((t, n, k, img, ''))
    return out, usos


def leer_wav(p):
    w = wave.open(p); n = w.getnframes(); ch = w.getnchannels(); sr = w.getframerate()
    x = np.frombuffer(w.readframes(n), np.int16).astype(np.float32) / 32768
    x = x.reshape(-1, ch).mean(1) if ch > 1 else x
    if sr != SR: x = np.interp(np.linspace(0, len(x) - 1, int(len(x) * SR / sr)), np.arange(len(x)), x)
    return x


def montar():
    # 1) vídeo crudo
    lst = f'{CL}/lista.txt'; open(lst, 'w').write(''.join(f"file '{CL}/{c}.mp4'\n" for c in CAPS))
    crudo = f'{CL}/crudo.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', crudo], check=True)
    # 2) línea de tiempo desde el plan (misma partición y redondeo que render.py)
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import render as R
    t0 = 0.0; ev = []; silencios = []; bloques = []; cortes = 0; voces = []; stingers = []
    for c in CAPS:
        e = json.load(open(f'{CL}/{c}_eventos.json')); a0 = t0; tl = t0; V = R.tiempos_voz(c)
        for p in R.expandir(c):
            nfr = int(round(p['d'] * 30)); cortes += 1
            if p['parte'][0] == 0 and p['idx'] in V: voces.append((tl, V[p['idx']][3], V[p['idx']][0], V[p['idx']][2]))
            card = p['img'].startswith('CARD') or (p['img'].startswith('EXP:') and not p['sub'])
            if card and p['parte'][0] == 0: stingers.append(tl)
            sello = 0.27 if p['txt'].startswith('SELLO:') else 0.0   # el golpe suena cuando el sello toca el papel
            for k in p['sfx'].split('+'):
                if k == 'silence': silencios.append(tl)
                elif card and k not in ('none', ''): ev.append((tl + 0.7, k, p['img']))
                elif k == 'hit' and sello: ev.append((tl + sello, k, p['img']))
                elif k == 'logo': ev.append((tl, 'logo', p['img']))
                elif k and k != 'none': ev.append((tl, k, p['img']))
            tl += nfr / 30
        t0 += e['dur']; bloques.append([a0, t0, c])
    DUR = t0
    # 3) música propia: un tema distinto por capítulo, con variación cada 60 s
    cfg = f'{CL}/musica.json'; json.dump(dict(bloques=bloques), open(cfg, 'w'))
    mus_w = f'{CL}/musica.wav'
    subprocess.run(['python3', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'musica.py'), cfg, mus_w], check=True)
    mus = leer_wav(mus_w)[:int(DUR * SR)]; mus = np.pad(mus, (0, max(0, int(DUR * SR) - len(mus))))
    g = np.ones_like(mus)
    for t in silencios:
        a, b = int((t - 0.05) * SR), int((t + 0.65) * SR); g[max(0, a):min(len(g), b)] = 0.04
    g = np.convolve(g, np.ones(2400) / 2400, mode='same'); mus *= g
    # 4) SFX con la regla de variedad: mismo archivo ≥ 90 s y ≤ 3 usos; ≥ 50 % de cortes en seco
    B = banco(); asign, usos = asignar(ev, cortes, B); fx = np.zeros(int(DUR * SR) + SR * 6); auditoria = []
    for t, n, k, img, _ in asign:
        if n is None: continue
        x = logo_sting() if n == 'logo_sintonia' else B[n][1]; i = int(t * SR); fx[i:i + len(x)] += x; auditoria.append((t, n))
    for j, t in enumerate(stingers):   # stinger de marca: mismo diseño visual, sonido distinto en cada capítulo
        x = sting_capitulo(j); i = int(t * SR); fx[i:i + len(x)] += x
    fx = fx[:len(mus)]
    # auditoría (se adjunta a la puerta B+)
    filas = ['# Auditoría de SFX · Shapira', '', f'Cortes: {cortes} · con SFX: {len(auditoria)} ({100 * len(auditoria) / cortes:.0f} %) · en seco: {cortes - len(auditoria)}',
             f'Archivos distintos usados: {sum(1 for v in usos.values() if v)} de {len(B)} · familias: {len(set(B[k][0] for k, v in usos.items() if v))}', '',
             '| archivo | usos | marcas de tiempo | intervalo mínimo |', '|---|---|---|---|']
    ok = True
    for k, v in sorted(usos.items()):
        if not v: continue
        mi = min((b - a for a, b in zip(v, v[1:])), default=None); ok &= (len(v) <= 3 and (mi is None or mi >= 90))
        filas.append(f"| {k} | {len(v)} | {', '.join(f'{int(x // 60)}:{int(x % 60):02d}' for x in v)} | {'—' if mi is None else f'{mi:.0f} s'} |")
    filas.append(f"\nRegla 2 (≥ 90 s, ≤ 3 usos): {'CUMPLE' if ok else 'NO CUMPLE'} · Regla 3 (≥ 50 % en seco): {'CUMPLE' if len(auditoria) <= cortes * 0.5 else 'NO CUMPLE'}")
    open(f'{J}/AUDITORIA_SFX.md', 'w').write('\n'.join(filas) + '\n'); print('\n'.join(filas[:5]))
    # 5) locución: cada frase colocada al inicio de su plano; la música y los SFX se apartan (ducking) cuando habla
    import voz as VZ
    vz = np.zeros(len(mus)); cache = {}
    for t, c, a, b in voces:
        if c not in cache: cache[c] = leer_wav(f'{VZ.VOZ_DIR}/{c}.wav')
        seg = cache[c][int(a * SR):int(b * SR)]; i = int(t * SR); seg = seg[:max(0, len(vz) - i)]
        fade = min(len(seg), int(0.01 * SR)); seg = seg.copy()
        if fade: seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
        vz[i:i + len(seg)] += seg
    rms = np.sqrt(np.mean(vz[np.abs(vz) > 0.01] ** 2) + 1e-12); vz *= 0.1 / rms          # voz a ~ −20 dBFS RMS
    env = np.convolve(np.abs(vz), np.ones(int(0.25 * SR)) / int(0.25 * SR), mode='same')
    thr = np.percentile(env[env > 0.005], 50) if np.any(env > 0.005) else 1.0
    act = np.clip(env / thr, 0, 1)
    # mantener el ducking 0,9 s tras cada frase (sin bombeo entre frases) y suavizar entrada y salida
    ds = act[::48]; k = int(0.9 * SR / 48); pad = np.concatenate([np.zeros(k), ds])
    win = np.lib.stride_tricks.sliding_window_view(pad, k + 1).max(1)      # máximo de los últimos 0,9 s (release)
    act = np.repeat(win, 48)[:len(act)]; act = np.pad(act, (0, max(0, len(env) - len(act))))
    act = np.convolve(act, np.ones(int(0.35 * SR)) / int(0.35 * SR), mode='same')
    duck = 1 - 0.62 * act                                           # ≈ −8 dB bajo la voz
    mezcla = 0.30 * duck * mus / (np.abs(mus).max() + 1e-9) + 0.55 * (0.6 + 0.4 * duck) * fx + vz
    mezcla = np.stack([mezcla, mezcla], 1)
    pre = f'{CL}/mezcla_pre.wav'
    with wave.open(pre, 'w') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mezcla, -1, 1) * 32767).astype(np.int16).tobytes())
    norm = f'{CL}/mezcla.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-af', 'loudnorm=I=-14:TP=-2.5:LRA=11:linear=false,aresample=48000', norm], check=True)
    if os.environ.get('SOLO_AUDIO'): print('solo audio', norm); return norm
    # 5) acabado de imagen + audio
    # 28/12 (v6): el acabado de color, grano, viñeta, halation y sonoridad lo hace la herramienta común del estudio
    # (ESTUDIO/herramientas/acabado/acabado.py --canal archivos --recomendado: LUT ámbar 0,90 · grano 6 · viñeta 0,35 · halation 0,32 · −14 LUFS)
    bruto = f'{CL}/bruto.mp4'
    vf = "crop=iw-16:ih-16:x='8+3*sin(t*1.3)':y='8+3*cos(t*1.1)',scale=1920:1080,format=yuv420p"   # respiración de cámara
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', crudo, '-i', norm, '-map', '0:v', '-map', '1:a', '-vf', vf, '-c:v', 'libx264', '-crf', '15',
                    '-preset', 'fast', '-c:a', 'pcm_s16le', '-shortest', bruto.replace('.mp4', '.mov')], check=True)
    AC = '/home/user/Estudio-youtube/ESTUDIO/herramientas/acabado/acabado.py'
    subprocess.run(['python3', AC, bruto.replace('.mp4', '.mov'), SAL, '--canal', 'archivos', '--recomendado', '--audio'], check=True)
    print('ok', SAL, round(DUR, 1), 's')
    return SAL


if __name__ == '__main__':
    montar()
