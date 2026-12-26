"""TIERRA AL REVÉS · v2_MOTOR2 (D-ESTUDIO-043 y 046) con la misma voz (0 créditos).
Base: animación 3D propia (MARCA/anim3d/tierra3d.html), con la Tierra, el superordenador, el amanecer por el oeste, el huracán,
la pizza, los alisios, la cinta del Atlántico, el Índico, Europa y Siberia, y las tormentas. Banco de imágenes: 0 %.
Encima se mantienen las fichas, titulares, listas, encuestas, la regla de capítulos y el post-it del v1. Hay cambio de encuadre cada 6 s
dentro de cada escena, zoom a través en los capítulos, música por bloques, sonido, LUT y grano, y −14 LUFS.
Uso: python3 montar_v2.py [render3d|video|audio|final|prueba t1 t2 …]"""
import os, sys, glob, subprocess, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import montar as M
sys.path.insert(0, '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/anim3d')
sys.path.insert(0, '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/anim')
import acabado as A
sys.path.insert(0, '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA')
import motor2_comun as C2
from cuaderno import subt_karaoke

ANIM = '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/anim3d'
F3D = os.path.join(ANIM, 'fotogramas', 'tierra')
SAL = M.SAL; W, H, FPS = M.W, M.H, M.FPS
SALIDA = os.path.join(SAL, 'tierra_v2_MOTOR2.mp4')
t = M.t_de
# (frase ancla, escena 3D, segundo de la acción: None, o la frase en la que debe ocurrir, o el número de segundos)
PLAN = [('si la tierra girara al reves', 'globo_sol', -1.0), ('el sol no saldria', 'peli_balcon', ('lo de menos', -0.2)),   # gancho estilo película (D-ESTUDIO-049)
        ('porque unos cientificos', 'peli_cientifico', None),
        ('lluvias que cambian', 'mapa_caos', None), ('y hay una pregunta', 'espana', 0.2), ('empecemos por lo facil', 'amanecer', 1.0),
        ('pero hay algo mas interesante', 'huracan', ('girarian al otro lado', -0.8)), ('vale hasta aqui', 'globo_sol', 0.5),
        ('si te gusta imaginar otros', 'superordenador', None), ('en 2018 un equipo', 'superordenador', None), ('usaron el modelo', 'mapa_caos', None),
        ('es como darle la vuelta', 'pizza', ('tiene los mismos ingredientes', -1.0)), ('los vientos se dan', 'vientos', ('soplarian al reves', -3.8)),
        ('pregunta para los comentarios', 'espana', 0.2), ('y ahora lo mas gordo', 'cinta', ('colapsa', -0.6)), ('esto dice algo precioso', 'vientos', 999),
        ('y hay mas', 'indico', 0.5), ('vamos con la pregunta del principio', 'europa_siberia', ('se invierte el contraste', -0.2)),
        ('y un ultimo detalle', 'tormentas', ('las tormentas pasarian', -0.3)), ('volvamos al principio', 'final', 0.3),
        ('y ahora te toca a ti', 'espana', 0.2), ('y si te gusta imaginar la tierra', 'final', 0.3)]
_ini, d = [], 0.0
for a, *_ in PLAN:
    x = t(a, d) if _ini else 0.0; _ini.append(x); d = x + 0.1
_fin = _ini[1:] + [M.VOZ + 0.6]
VENT = []
for k, (a, esc, acc) in enumerate(PLAN):
    t0, dur = _ini[k], round(_fin[k] - _ini[k], 2)
    tacc = 0.0 if acc is None else (acc if isinstance(acc, (int, float)) else max(0.0, t(acc[0], t0) + acc[1] - t0))
    VENT.append((k, esc, t0, dur, round(tacc, 2)))
FOTOS = []
FONDO_FINAL = '0'   # v4: el globo con la textura real de la NASA (el '2' era el maniquí del superordenador)
CAPS_T = [t(a) if k else 0.0 for k, (a, _) in enumerate(M.CAPS)]


def render3d():
    js = os.path.join(ANIM, 'render3d.js')
    for k, esc, t0, dur, tacc in VENT:
        out = os.path.join(F3D, str(k)); os.makedirs(out, exist_ok=True)
        if k in REAL or len(glob.glob(os.path.join(out, '*.jpg'))) >= int(dur * FPS):
            continue
        html = os.path.join(ANIM, f'_tierra_{k}.html')
        src = open(os.path.join(ANIM, 'tierra3d.html')).read().replace('<script>\n//', f"<script>window.ESCENA='{esc}';window.DUR={dur};window.TACC={tacc};</script>\n<script>\n//", 1)
        open(html, 'w').write(src)
        subprocess.run(['node', js, html, str(dur), str(FPS), out, str(W), str(H)], check=True, cwd=ANIM)
        os.remove(html); print('3D', k, esc, 'listo')


def en_3d(tt):
    for k, esc, t0, dur, tacc in VENT:
        if t0 <= tt < t0 + dur:
            return k, tt - t0, dur
    return None


def foto3d(k, i):
    f = os.path.join(F3D, str(k), '%05d.jpg' % i)
    return Image.open(f).convert('RGB') if os.path.exists(f) else None


PAL_ALL = C2.arreglar(M.WORDS, M.VID)


def zoom(img, z, blur=0):
    if z != 1:
        cw, ch = W / z, H / z; img = img.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
    return img.filter(ImageFilter.GaussianBlur(blur)) if blur else img


frame_v1 = M.frame

# ---------- v4 (D-ESTUDIO-055): material REAL con licencia en lugar de maniquíes y objetos primitivos ----------
# REAL[k] = lista de (archivo en MATERIAL/reales, crédito en pantalla). Cada foto ~4 s con movimiento de cámara y fundido de 0,4 s.
RDIR = os.path.join(M.VID, 'MATERIAL', 'reales')
REAL = json.load(open(os.path.join(RDIR, 'reales.json'))) if os.path.exists(os.path.join(RDIR, 'reales.json')) else {}
REAL = {int(k): v for k, v in REAL.items()}
_cache = {}


def _foto(nombre):
    if nombre not in _cache:
        im = Image.open(os.path.join(RDIR, nombre)).convert('RGB'); r = max(W * 1.25 / im.width, H * 1.25 / im.height)
        _cache[nombre] = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    return _cache[nombre]


def _kb(nombre, u, j):
    im = _foto(nombre); z = 1.0 + 0.12 * u if j % 2 == 0 else 1.12 - 0.12 * u          # acercar / alejar, alternando
    cw, ch = im.width / (1.25 * z) * 1.0, im.height / (1.25 * z)
    cw, ch = min(cw, im.width), min(ch, im.height); dx = (im.width - cw) * (0.3 + 0.4 * (u if j % 3 else 1 - u)); dy = (im.height - ch) * 0.5
    return im.resize((W, H), Image.BILINEAR, box=(dx, dy, dx + cw, dy + ch))


def foto_real(k, tl, dur):
    lista = REAL[k]; n = len(lista); seg = dur / n; j = min(int(tl // seg), n - 1); u = (tl - j * seg) / seg
    img = _kb(lista[j][0], u, j)
    if j + 1 < n and (j + 1) * seg - tl < 0.4:
        img = Image.blend(img, _kb(lista[j + 1][0], 0.0, j + 1), 1 - ((j + 1) * seg - tl) / 0.4)
    return img, lista[j][1]
T_LOGO = t('final', t('la respuesta')) + 0.45   # logo 3D tras el gancho completo («La respuesta, al final.»), sin cortar ninguna frase (D-ESTUDIO-049)
LOGO_DIR = os.path.join(ANIM, 'fotogramas', 'logo_jager')


def logo(img, tt):
    k = int((tt - T_LOGO) * FPS)
    if 0 <= k < 30:
        L = Image.open(os.path.join(LOGO_DIR, '%05d.png' % k)).convert('RGBA'); img.alpha_composite(L)
        if k > 14:
            from cuaderno import FB as _FB
            d = ImageDraw.Draw(img); f = _FB(72); s = 'JAGER EXPLICA'; w = d.textlength(s, font=f)
            for dx in (-4, 0, 4):
                for dy in (-4, 0, 4): d.text(((W - w) / 2 + dx, 760 + dy), s, font=f, fill=(0, 0, 0))
            d.text(((W - w) / 2, 760), s, font=f, fill=(255, 212, 0))



def frame(i, P, ts, caps_t, post):
    tt = i / FPS
    if tt >= M.VOZ + 0.6:
        return A.grano_vineta(C2.pantalla_final_3d(tt, M.VOZ + 0.6, os.path.join(F3D, FONDO_FINAL), puente='la Tierra con anillos'), i).convert('RGB')
    v = en_3d(tt)
    if v:
        k, tl, dur = v; n = int(dur * FPS); j = min(int(tl * FPS), n - 1); credito = None
        if k in REAL:
            base, credito = foto_real(k, tl, dur)
        else:
            cur = foto3d(k, j); prev = foto3d(k, j - 1)
            base = Image.blend(prev, cur, 0.6) if prev else cur
            base = zoom(base, [1.0, 1.16, 1.07][int(tl // 6) % 3])          # cambio de encuadre cada 6 s
        img = base.convert('RGBA')
        for kk, (a, temas, s, extras) in enumerate(M.SEG):
            for ex in extras:
                fn = M.EXTRAS_FN[ex[0]]; args = list(ex[1:]); t0, t1 = ts[kk] + args[-2], ts[kk] + args[-1]
                fn(img, tt, t0, t1, *args[:-2])
        M.regla(img, tt, caps_t); M.postit(img, tt, *post)
        if credito:
            dd = ImageDraw.Draw(img); wcr = dd.textlength(credito, font=M.FT['m24'])
            dd.text((W - wcr - 30, H - 52), credito, font=M.FT['m24'], fill=(255, 255, 255, 230), stroke_width=2, stroke_fill=(0, 0, 0))
        else:
            ImageDraw.Draw(img).text((W - 230, H - 52), 'Animación', font=M.FT['m24'], fill=(255, 255, 255, 220))
        subt_karaoke(img, [p for p in PAL_ALL if tt - 6 <= p[1] <= tt + 6], tt, H - 230, W, grande=86, peq=62)
        logo(img, tt)
        out = img.convert('RGB')
    else:
        out = frame_v1(i, P, ts, caps_t, post)
    for tc in CAPS_T[1:]:
        u = (tt - tc) / 0.25
        if -1 <= u < 0:
            out = zoom(out, 1 + 0.6 * (1 + u) ** 2, blur=6 * (1 + u))
        elif 0 <= u < 1:
            out = zoom(out, 1.35 - 0.35 * (1 - (1 - u) ** 3), blur=5 * (1 - u))
    return A.grano_vineta(out, i).convert('RGB')


M.frame = frame


def video():
    M.video()
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(SAL, 'video_mudo.mp4'), '-vf', 'lut3d=' + A.lut_canal(),
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', os.path.join(SAL, 'video_mudo_v2.mp4')], check=True)
    print('vídeo v2 listo')


SR = M.SR


def musica_bloques(dur):
    cortes = CAPS_T + [dur]; out = np.zeros(int(dur * SR))
    trans = [0, -3, 2, -5, 4, 0, 0]; bpm = [92, 100, 108, 86, 96, 92, 92]
    for k in range(len(cortes) - 1):
        a, b = cortes[k], cortes[k + 1]; rng = np.random.default_rng(20 + k); beat = 60 / bpm[k % len(bpm)]
        esc = [m + trans[k % 7] for m in [67, 69, 71, 74, 76, 79, 81, 83]]; acs = [[x + trans[k % 7] for x in ac] for ac in [[55, 59, 62], [52, 55, 59], [48, 52, 55], [50, 54, 57]]]
        tt, j = a, 0
        while tt < b - 0.2:
            ac = acs[(j // 8) % 4]
            for m, dd, amp, dt in ([(ac[0] - 12, 1.2, 0.18, 0)] if j % 2 == 0 else []) + [(esc[rng.integers(0, 8)] if rng.random() < 0.7 else ac[1] + 12, 0.6, 0.12, beat / 2 if rng.random() < 0.3 else 0)]:
                f = 440 * 2 ** ((m - 69) / 12); i0 = int((tt + dt) * SR); L = min(int(dd * SR), len(out) - i0)
                if L > 0:
                    x = np.arange(L) / SR; out[i0:i0 + L] += amp * np.exp(-x * 7) * (np.sin(2 * np.pi * f * x) + 0.25 * np.sin(8 * np.pi * f * x) * np.exp(-x * 20))
            tt += beat; j += 1
    x = np.arange(len(out)) / SR; out += 0.03 * np.sin(2 * np.pi * 196 * x) * (0.5 + 0.5 * np.sin(2 * np.pi * x / 8))
    return out / max(1e-6, np.abs(out).max())


def eventos_sfx():
    ts = M.tiempos(); ev = [(max(0, tc - 0.3), 'whoosh') for tc in CAPS_T[1:]] + [(T_LOGO, 'whoosh'), (T_LOGO + 0.8, 'golpe')]
    for k, esc, t0, dur, tacc in VENT:
        if k: ev.append((t0, 'whoosh'))
        if tacc and tacc < dur: ev.append((t0 + tacc, 'golpe'))
    for k, (a, temas, s, extras) in enumerate(M.SEG):
        for ex in extras:
            ev.append((ts[k] + ex[-2], 'golpe' if ex[0] == 'titular' else 'tic'))
    return ev


def audio():
    voz = []
    for b in (1, 2):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(M.VID, 'AUDIO', f'voz_{b}.mp3'), '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
        voz.append(np.frombuffer(raw, np.float32))
        if b == 1: voz.append(np.zeros(int(M.HUECO * SR), np.float32))
    n = int(M.TOTAL * SR); v = np.concatenate(voz); v = np.pad(v, (0, max(0, n - len(v))))[:n].astype(np.float64); v = v / max(1e-6, np.abs(v).max()) * 0.9
    m = musica_bloques(M.TOTAL)[:n]

    def media(x, k):
        c = np.cumsum(np.insert(x, 0, 0.0)); y = (c[k:] - c[:-k]) / k
        return np.pad(y, (k // 2, len(x) - len(y) - k // 2), mode='edge')
    env = media(np.abs(v), int(0.3 * SR)); duck = media(np.where(env > 0.01, 0.1, 0.2), int(0.5 * SR)); duck[int((M.VOZ + 0.6) * SR):] = 0.3
    s48 = A.sfx(M.TOTAL, eventos_sfx()); s = np.interp(np.arange(n) / SR, np.arange(len(s48)) / A.SR, s48)
    mez = v + m * duck + s * 0.3; mez[-int(2 * SR):] *= np.linspace(1, 0, int(2 * SR)); mez = np.clip(mez / max(1.0, np.abs(mez).max() / 0.95), -1, 1)
    import wave
    with wave.open(os.path.join(SAL, 'mezcla_v2.wav'), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mez * 32767).astype('<i2').tobytes())
    print('audio v2 listo')


def final():
    tmp = SALIDA + '.tmp.mp4'; lim = SALIDA + '.lim.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(SAL, 'video_mudo_v2.mp4'), '-i', os.path.join(SAL, 'mezcla_v2.wav'), '-c:v', 'copy',
                    '-af', 'alimiter=limit=0.5:attack=3:release=60:level=false', '-ar', '48000', '-c:a', 'aac', '-b:a', '256k', '-shortest', tmp], check=True)
    subprocess.run(['bash', '/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/normalizar_audio.sh', tmp, SALIDA.replace('.mp4', '_audioOK.mp4')], check=True)
    os.remove(tmp); print('final:', SALIDA.replace('.mp4', '_audioOK.mp4'))


if __name__ == '__main__':
    modo = sys.argv[1] if len(sys.argv) > 1 else 'video'
    if modo == 'prueba':
        P, ts, caps_t, post = M.preparar()
        for x in sys.argv[2:]:
            frame(int(float(x) * FPS), P, ts, caps_t, post).save(os.path.join(SAL, f'v2_prueba_{x}.jpg'), quality=85)
        for vv in VENT: print(vv)
    elif modo == 'plan':
        for vv in VENT: print(vv)
    else:
        {'render3d': render3d, 'video': video, 'audio': audio, 'final': final}[modo]()
