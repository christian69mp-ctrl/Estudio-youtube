"""COCINA · v2_MOTOR2 (D-ESTUDIO-043) con la misma voz (0 créditos).
Sobre el montaje v1:
- gancho 0–15,9 s rehecho (gancho_v2);
- mundo 3D continuo de la encimera (MARCA/anim3d/cocina3d.html) en cada bloque, con travelling de una estación a la siguiente;
- desenfoque de movimiento en el 3D, rótulo «Recreación» y subtítulo cinético mientras dura el 3D;
- transición de zoom a través de la imagen en cada capítulo (sustituye al barrido de papel);
- música con cambio de tono y tempo en cada bloque y subida en las revelaciones; whoosh, golpes y tics sincronizados;
- LUT del canal, grano, viñeteado y −14 LUFS.
Uso: python3 montar_v2.py [render3d|video|audio|final|prueba t1 t2 …]"""
import os, sys, json, math, subprocess, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import montar as M
sys.path.insert(0, '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/anim3d')
sys.path.insert(0, '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/anim')
import acabado as A
sys.path.insert(0, '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA')
import motor2_comun as C2
from cuaderno import subt_karaoke, pill, FB

ANIM = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/anim3d'
F3D = os.path.join(ANIM, 'fotogramas', 'cocina')
SAL = M.SAL; W, H, FPS = M.W, M.H, M.FPS
GANCHO = os.path.join(SAL, 'cocina_gancho_DESPUES_v2.mp4'); T_GANCHO = 15.9
SALIDA = os.path.join(SAL, 'cocina_v2_4_PELI.mp4')

# v2.1 (D-ESTUDIO-046): la encimera 3D es la BASE de todo el vídeo. Cada estación cubre su capítulo entero
# (estación, inicio, duración, TACC = segundo de la ventana en que arranca la acción, para que caiga en su frase).
t_rev = M.t_de('revienta', 25)
_c = [T_GANCHO] + [M.t_de(a) for a in ('segunda el picante', 'tercera la cebolla', 'el pan duro', 'quinta el hielo flota',
                                        'sexta la sal y el hielo', 'y la septima', 'recapitulemos')] + [M.VOZ + 0.6]
_acc = [t_rev - 3.15, M.t_de('encaja en ese sensor') - 3.6, M.t_de('cuando la cortas') - 0.6, M.t_de('ahora viene lo que haces mal') - 4.0,
        _c[4] + 0.3, M.t_de('con sal de cocina') - 0.5, _c[6], _c[7]]
VENT = [(e, _c[e], round(_c[e + 1] - _c[e], 2), round(max(0.0, _acc[e] - _c[e]), 2)) for e in range(8)]
# Banco de imágenes solo donde enseña exactamente lo que se dice (≤25 %): el pájaro, la carretera con sal y el helado.
# Revisión fotograma a fotograma (ampliación de D-047, 23/12): las fotos del pájaro VETADAS (comían bayas, no una guindilla) → 3D.
FOTOS = [(M.t_de('por eso echan sal'), 2.8), (M.t_de('y por lo mismo el helado'), 4.6)]
CAPS_T = [M.t_de(a) if k else 0.0 for k, (a, _) in enumerate(M.CAPS)]


def render3d():
    js = os.path.join(ANIM, 'render3d.js')
    for e, t0, d, tacc in VENT:
        out = os.path.join(F3D, str(e)); os.makedirs(out, exist_ok=True)
        if len(glob.glob(os.path.join(out, '*.jpg'))) >= int(d * FPS):
            continue
        html = os.path.join(F3D, f'est{e}.html')
        src = open(os.path.join(ANIM, 'cocina3d.html')).read().replace('node_modules/', os.path.join(ANIM, 'node_modules') + '/')
        src = src.replace('<script>\n//', f'<script>window.ESTACION={e};window.DUR={d};window.TACC={tacc};</script>\n<script>\n//', 1)
        open(html, 'w').write(src)
        subprocess.run(['node', js, html, str(d), str(FPS), out, str(W), str(H)], check=True, cwd=ANIM)
        print('3D estación', e, 'lista')


def en_3d(t):
    if any(a <= t < a + d for a, d in FOTOS):
        return None
    for e, t0, d, tacc in VENT:
        if t0 <= t < t0 + d:
            return e, t - t0, d
    return None


GDIR = os.path.join(F3D, 'gancho')   # fotogramas del gancho v2 (ffmpeg -i cocina_gancho_DESPUES_v2.mp4 -q:v 2 %05d.jpg)


def gancho_v23(i):
    n = len(os.listdir(GDIR)); return Image.open(os.path.join(GDIR, '%05d.jpg' % (min(i, n - 1) + 1))).convert('RGB')


# v2.4 (D-ESTUDIO-049, OK de Muse 26/12): gancho PELÍCULA en 3D (MARCA/anim3d/cocina_peli.html): persona sin cara en su cocina,
# el grano revienta en «atmósferas», la olla estalla en «explosión», travelling por las 7 cosas y el pan a la nevera en «la estás haciendo mal».
PDIR = os.path.join(F3D, 'peli')
LOGO_DIR = os.path.join(ANIM, 'fotogramas', 'logo_jager')
T_LOGO = M.t_de('haciendo mal', 14) + 0.65          # justo después de «…la estás haciendo mal.» (gancho completo)


def gancho(i):
    n = len(os.listdir(PDIR)); k = min(i, n - 1)
    cur = Image.open(os.path.join(PDIR, '%05d.jpg' % k)).convert('RGB')
    prev = Image.open(os.path.join(PDIR, '%05d.jpg' % (k - 1))).convert('RGB') if k > 0 else None
    img = (Image.blend(prev, cur, 0.6) if prev else cur).convert('RGBA'); t = i / FPS
    subt_karaoke(img, [p for p in PAL_ALL if t - 6 <= p[1] <= t + 6 and p[1] < T_GANCHO], t, H - 230, W, grande=86, peq=62)
    d0 = ImageDraw.Draw(img); d0.text((W - 230, H - 52), 'Recreación', font=M.FT['m24'], fill=(255, 255, 255, 220))
    return img


def logo(img, t):
    k = int((t - T_LOGO) * FPS)
    if 0 <= k < 30:
        L = Image.open(os.path.join(LOGO_DIR, '%05d.png' % k)).convert('RGBA'); img.alpha_composite(L)
        if k > 14:
            d = ImageDraw.Draw(img); f = FB(72); s = 'JAGER EXPLICA'; w = d.textlength(s, font=f)
            d.text(((W - w) / 2, 760), s, font=f, fill=(255, 212, 0), stroke_width=5, stroke_fill=(0, 0, 0))


def foto3d(e, i):
    f = os.path.join(F3D, str(e), '%05d.jpg' % i)
    return Image.open(f).convert('RGB') if os.path.exists(f) else None


PAL_ALL = C2.arreglar(M.WORDS, M.VID)


def zoom(img, z, blur=0):
    if z != 1:
        cw, ch = W / z, H / z; img = img.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
    return img.filter(ImageFilter.GaussianBlur(blur)) if blur else img


frame_v1 = M.frame


def frame(i, P, ts, caps_t, post):
    t = i / FPS
    if t >= M.VOZ + 0.6:
        return A.grano_vineta(C2.pantalla_final_3d(t, M.VOZ + 0.6, os.path.join(F3D, '7'), puente='el cocodrilo que no lo es'), i).convert('RGB')
    if t < T_GANCHO:
        g = gancho(i); logo(g, t); return A.grano_vineta(g.convert('RGB'), i).convert('RGB')
    v = en_3d(t)
    if v:
        e, tl, d = v; k = min(int(tl * FPS), int(d * FPS) - 1); cur = foto3d(e, k); prev = foto3d(e, k - 1)
        base = Image.blend(prev, cur, 0.6) if prev else cur
        img = base.convert('RGBA')
        # overlays del v1 (fichas, titulares, lista…) por encima del 3D
        for kk, (a, temas, s, extras) in enumerate(M.SEG):
            for ex in extras:
                fn = M.EXTRAS_FN[ex[0]]; args = list(ex[1:]); t0, t1 = ts[kk] + args[-2], ts[kk] + args[-1]
                fn(img, t, t0, t1, *args[:-2])
        M.regla(img, t, caps_t)
        d0 = ImageDraw.Draw(img); d0.text((W - 230, H - 52), 'Recreación', font=M.FT['m24'], fill=(255, 255, 255, 220))
        if e != 7:
            subt_karaoke(img, [p for p in PAL_ALL if v[1] >= 0 and t - 6 <= p[1] <= t + 6], t, H - 230, W, grande=86, peq=62)
        logo(img, t); out = img.convert('RGB')
    else:
        cc = [(tc + 0.4 if 0 < tc <= t < tc + 0.36 else tc, n) for tc, n in caps_t]   # sin barrido de papel: lo sustituye el zoom
        out = frame_v1(i, P, ts, cc, post)
    # transición: zoom a través en cada capítulo (0,25 s antes: acercar y desenfocar; 0,25 s después: llegar desde cerca)
    for tc in CAPS_T[1:]:
        u = (t - tc) / 0.25
        if -1 <= u < 0:
            out = zoom(out, 1 + 0.6 * (1 + u) ** 2, blur=6 * (1 + u))
        elif 0 <= u < 1:
            out = zoom(out, 1.35 - 0.35 * (1 - (1 - u) ** 3), blur=5 * (1 - u))
    return A.grano_vineta(out, i).convert('RGB')


M.frame = frame
# el barrido de papel del v1 se sustituye por el zoom (se anulan sus capítulos en la llamada a frame_v1)
_prep = M.preparar


def preparar():
    P, ts, caps_t, post = _prep()
    return P, ts, caps_t, post


def video():
    M.preparar = preparar
    M.video()
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(SAL, 'video_mudo.mp4'), '-vf', 'lut3d=' + A.lut_canal(),
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', os.path.join(SAL, 'video_mudo_v2.mp4')], check=True)
    print('vídeo v2 listo')


# ---------- audio ----------
SR = M.SR


def musica_bloques(dur):
    """La marimba del canal, con cambio de tono y tempo en cada bloque (capítulos)."""
    cortes = CAPS_T + [dur]; out = np.zeros(int(dur * SR))
    trans = [0, 3, -2, 5, -4, 2, 7, 0]; bpm = [96, 104, 88, 100, 110, 92, 106, 96]
    for k in range(len(cortes) - 1):
        a, b = cortes[k], cortes[k + 1]
        rng = np.random.default_rng(10 + k); beat = 60 / bpm[k]
        esc = [m + trans[k] for m in [67, 69, 71, 74, 76, 79, 81, 83]]; acs = [[x + trans[k] for x in ac] for ac in [[55, 59, 62], [52, 55, 59], [48, 52, 55], [50, 54, 57]]]
        t, j = a, 0
        while t < b - 0.2:
            ac = acs[(j // 8) % 4]
            for m, d, amp, dt in ([(ac[0] - 12, 1.2, 0.18, 0)] if j % 2 == 0 else []) + [(esc[rng.integers(0, 8)] if rng.random() < 0.7 else ac[1] + 12, 0.6, 0.12, beat / 2 if rng.random() < 0.3 else 0)]:
                f = 440 * 2 ** ((m - 69) / 12); i0 = int((t + dt) * SR); L = min(int(d * SR), len(out) - i0)
                if L > 0:
                    tt = np.arange(L) / SR; out[i0:i0 + L] += amp * np.exp(-tt * 7) * (np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(8 * np.pi * f * tt) * np.exp(-tt * 20))
            t += beat; j += 1
    tt = np.arange(len(out)) / SR; out += 0.03 * np.sin(2 * np.pi * 196 * tt) * (0.5 + 0.5 * np.sin(2 * np.pi * tt / 8))
    return out / max(1e-6, np.abs(out).max())


def eventos_sfx():
    ts = M.tiempos(); ev = []
    for tc in CAPS_T[1:]:
        ev.append((max(0, tc - 0.3), 'whoosh'))
    for e, t0, d, _ in VENT:
        if e: ev.append((t0, 'rumor', min(d, 6.0)))
    ev.append((t_rev, 'golpe'))
    ev += [(M.t_de('atmosferas', 0) + 0.05, 'golpe'), (M.t_de('explosion', 0), 'golpe'), (T_LOGO, 'whoosh'), (T_LOGO + 0.8, 'golpe')]   # v2.4
    for k, (a, temas, s, extras) in enumerate(M.SEG):
        for ex in extras:
            t0 = ts[k] + ex[-2]
            if t0 < T_GANCHO: continue
            ev.append((t0, 'golpe' if ex[0] == 'titular' else 'tic'))
    return ev


def audio():
    voz = []
    for b in (1, 2):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(M.VID, 'AUDIO', f'voz_{b}.mp3'), '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                             capture_output=True, check=True).stdout
        voz.append(np.frombuffer(raw, np.float32))
        if b == 1: voz.append(np.zeros(int(M.HUECO * SR), np.float32))
    n = int(M.TOTAL * SR); v = np.concatenate(voz); v = np.pad(v, (0, max(0, n - len(v))))[:n].astype(np.float64)
    v = v / max(1e-6, np.abs(v).max()) * 0.9
    m = musica_bloques(M.TOTAL)[:n]

    def media(x, k):
        c = np.cumsum(np.insert(x, 0, 0.0)); y = (c[k:] - c[:-k]) / k
        return np.pad(y, (k // 2, len(x) - len(y) - k // 2), mode='edge')
    env = media(np.abs(v), int(0.3 * SR))
    duck = media(np.where(env > 0.01, 0.09, 0.2), int(0.5 * SR))   # música ≈ −20 dB bajo la voz
    for e, t0, d, _ in VENT:                                         # sube un poco en las revelaciones 3D
        a, b = int(t0 * SR), int((t0 + d) * SR); duck[a:b] *= 1.25
    duck[int((M.VOZ + 0.6) * SR):] = 0.3
    s48 = A.sfx(M.TOTAL, eventos_sfx()); s = np.interp(np.arange(n) / SR, np.arange(len(s48)) / A.SR, s48)
    mez = v + m * duck + s * 0.3
    mez[-int(2 * SR):] *= np.linspace(1, 0, int(2 * SR))
    mez = np.clip(mez / max(1.0, np.abs(mez).max() / 0.95), -1, 1)
    import wave
    with wave.open(os.path.join(SAL, 'mezcla_v2.wav'), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mez * 32767).astype('<i2').tobytes())
    print('audio v2 listo')


def final():
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(SAL, 'video_mudo_v2.mp4'), '-i', os.path.join(SAL, 'mezcla_v2.wav'),
                    '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=none', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                    '-movflags', '+faststart', SALIDA + '.tmp.mp4'], check=True)
    subprocess.run(['bash', '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/normalizar_audio.sh', SALIDA + '.tmp.mp4', SALIDA], check=True)
    os.remove(SALIDA + '.tmp.mp4'); print('final:', SALIDA)


if __name__ == '__main__':
    modo = sys.argv[1] if len(sys.argv) > 1 else 'video'
    if modo == 'prueba':
        P, ts, caps_t, post = preparar()
        for x in sys.argv[2:]:
            frame(int(float(x) * FPS), P, ts, caps_t, post).save(os.path.join(SAL, f'v2_prueba_{x}.jpg'), quality=85)
        print('ventanas 3D', VENT)
    else:
        {'render3d': render3d, 'video': video, 'audio': audio, 'final': final}[modo]()
