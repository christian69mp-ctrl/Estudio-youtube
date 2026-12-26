"""«Dato absurdo, explicado en serio» · vertical 9:16 nativo en 3D (Jager Explica, orden del 26/12).
0–2 s: el dato a pantalla completa en letras grandes · explicación en 3–4 pasos con cifra o comparación · cierre que vuelve al dato (bucle) y pregunta.
Sin logo dentro. Karaoke palabra a palabra con la voz de ElevenLabs (tiempos de la propia generación), música −20 dB bajo la voz, sonido, LUT, grano y desenfoque de movimiento.
Uso: python3 dato_short.py wombat|venus|pulpo [render|montar|todo]"""
import os, sys, json, subprocess, re
import numpy as np
from PIL import Image, ImageDraw
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'anim')); sys.path.insert(0, os.path.join(AQUI, 'anim3d'))
from cuaderno import FB, subt_karaoke
import acabado as A
VID = os.path.join(AQUI, '..', 'VIDEOS', '2026-12-26_dato-absurdo-explicado-en-serio')
W, H, FPS, SR = 1080, 1920, 25, 48000
COL = dict(coral=(255, 90, 78), amarillo=(255, 212, 0), blanco=(255, 255, 255), azul=(120, 190, 255), rojo=(255, 70, 60), cobre=(255, 160, 90))

CFG = {
 'wombat': dict(
  dato=[('EL WOMBAT', 'blanco'), ('HACE CACAS', 'blanco'), ('CON FORMA', 'amarillo'), ('DE CUBO', 'amarillo')],
  planos=[('w_cubos', 0, 2.9), ('w_fisica', 2.9, 5.2), ('w_wombat', 5.2, 7.7), ('w_cien', 7.7, 12.5), ('w_pregunta', 12.5, 13.8), ('w_intestino', 13.8, 20.0),
          ('w_apretar', 20.0, 24.8), ('w_territorio', 24.8, 31.4), ('w_ignobel', 31.4, 37.2), ('w_final', 37.2, 41.3), ('w_cubos', 41.3, 44.0)],
  rotulos=[(5.4, 7.7, [('MARSUPIAL', 'blanco'), ('AUSTRALIANO', 'amarillo')]), (9.5, 11.3, [('HASTA 100', 'amarillo'), ('CADA NOCHE', 'blanco')]),
           (11.3, 12.5, [('UNOS 2 cm', 'amarillo'), ('CADA UNO', 'blanco')]), (14.9, 17.5, [('UNOS 10 m', 'amarillo'), ('DE INTESTINO', 'blanco')]),
           (17.5, 20.0, [('2 FRANJAS', 'amarillo'), ('MÁS ELÁSTICAS', 'blanco')]), (20.0, 24.8, [('ELÁSTICO', 'amarillo'), ('Y RÍGIDO', 'coral')]),
           (25.4, 28.4, [('MARCA SU', 'blanco'), ('TERRITORIO', 'amarillo')]), (29.8, 31.4, [('UN CUBO', 'blanco'), ('NO RUEDA', 'amarillo')]),
           (32.4, 37.2, [('IG NOBEL', 'amarillo'), ('DE FÍSICA 2019', 'blanco'), ('P. Yang y D. Hu', 'blanco')])],
  pregunta=(41.3, [('¿QUÉ ANIMAL', 'amarillo'), ('GANA EN RAREZA?', 'amarillo'), ('COMÉNTALO', 'blanco')]),
  golpes=[2.0, 9.6, 15.1, 23.3, 30.6, 34.7]),
 'venus': dict(
  dato=[('EN VENUS', 'blanco'), ('UN DÍA DURA', 'blanco'), ('MÁS QUE', 'amarillo'), ('UN AÑO', 'amarillo')],
  planos=[('v_dato', 0, 3.0), ('v_error', 3.0, 5.7), ('v_orbita', 5.7, 12.6), ('v_giro', 12.6, 18.0), ('v_carrera', 18.0, 21.8), ('v_reves', 21.8, 28.3),
          ('v_atmosfera', 28.3, 34.4), ('v_final', 34.4, 38.6), ('v_dato', 38.6, 41.7)],
  rotulos=[(12.3, 12.6, [('1 AÑO', 'amarillo'), ('224,7 DÍAS', 'blanco')]),
           (18.0, 21.8, [('AÑO: 224,7', 'amarillo'), ('ANTES QUE', 'blanco'), ('DÍA: 243', 'coral')]), (22.4, 25.0, [('GIRA', 'blanco'), ('AL REVÉS', 'coral')]),
           (25.6, 28.3, [('EL SOL SALE', 'blanco'), ('POR EL OESTE', 'amarillo')]), (29.6, 31.8, [('ATMÓSFERA', 'amarillo'), ('ENORME Y DENSA', 'blanco')]),
           (31.8, 34.4, [('+ TIRÓN DEL SOL', 'amarillo'), ('= FRENO', 'coral')])],
  contador=(5.7, 11.7, 224.7, 'DÍA'), contador2=(13.2, 17.3, 243.0, 'GIRO: DÍA'),
  pregunta=(38.9, [('¿QUÉ HARÍAS', 'amarillo'), ('CON UN DÍA', 'amarillo'), ('TAN LARGO?', 'amarillo'), ('COMÉNTALO', 'blanco')]),
  golpes=[2.0, 7.0, 16.1, 21.2, 23.2, 32.0]),
 'pulpo': dict(
  dato=[('EL PULPO TIENE', 'blanco'), ('3 CORAZONES', 'amarillo'), ('Y SANGRE', 'blanco'), ('AZUL', 'azul')],
  planos=[('p_dato', 0, 3.8), ('p_serio', 3.8, 5.1), ('p_branquiales', 5.1, 10.0), ('p_sistemico', 10.0, 12.9), ('p_color', 12.9, 18.2),
          ('p_hemocianina', 18.2, 23.0), ('p_frio', 23.0, 28.7), ('p_final', 28.7, 33.1), ('p_dato', 33.1, 37.1)],
  rotulos=[(5.2, 10.0, [('2 CORAZONES', 'amarillo'), ('A LAS BRANQUIAS', 'blanco')]), (10.0, 12.9, [('1 CORAZÓN', 'amarillo'), ('A TODO EL CUERPO', 'blanco')]),
           (14.0, 18.2, [('HEMOGLOBINA', 'blanco'), ('HIERRO = ROJA', 'rojo')]), (18.4, 23.0, [('HEMOCIANINA', 'blanco'), ('COBRE = AZUL', 'azul')]),
           (23.0, 28.7, [('AGUA FRÍA', 'azul'), ('POCO OXÍGENO', 'blanco')])],
  pregunta=(33.1, [('¿QUÉ ES', 'amarillo'), ('MÁS RARO?', 'amarillo'), ('COMÉNTALO', 'blanco')]),
  golpes=[2.0, 6.6, 10.2, 17.6, 22.2, 27.0]),
}

N = sys.argv[1]; C = CFG[N]; MODO = sys.argv[2] if len(sys.argv) > 2 else 'todo'
DUR = C['planos'][-1][2]
F3D = os.path.join(AQUI, 'anim3d', 'fotogramas', 'dato_' + N)
SAL = os.path.join(VID, 'SALIDA'); os.makedirs(SAL, exist_ok=True)


def render():
    lista = [dict(html='dato3d.html', escena=e, desde=0, dur=round(b - a, 2)) for e, a, b in C['planos']]
    lf = os.path.join(SAL, f'lista_{N}.json'); json.dump(lista, open(lf, 'w'))
    subprocess.run(['node', 'render_lista.js', lf, F3D, str(W), str(H), str(FPS)], cwd=os.path.join(AQUI, 'anim3d'), check=True)


def palabras():
    w = json.load(open(os.path.join(VID, 'AUDIO', f'{N}_palabras.json')))
    pal = [[x['text'], x['start'], x['end']] for x in w]
    malas = [p[0] for p in pal if re.search(r'[/ˈˌːɒəʃʒθðŋɪʊʌæɔɑɛɜɐʔ]', p[0])]
    if malas: raise SystemExit(f'Karaoke con caracteres fonéticos: {malas}')
    return pal


def texto(d, s, y, tam, col, ancho=W - 90):
    f = FB(tam); w = d.textlength(s, font=f)
    while w > ancho and tam > 40: tam -= 4; f = FB(tam); w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=COL[col], stroke_width=max(6, tam // 12), stroke_fill=(0, 0, 0))
    return tam


def frame(i, pal, idx):
    t = i / FPS
    fs = idx[min(i, len(idx) - 1)]; cur = Image.open(fs).convert('RGB')
    prev = Image.open(idx[i - 1]).convert('RGB') if i > 0 else None
    img = (Image.blend(prev, cur, 0.6) if prev else cur).convert('RGBA')
    d = ImageDraw.Draw(img)
    if t < 2.0:                                                     # el dato a pantalla completa
        a = 0.62 if t < 1.75 else 0.62 * (2.0 - t) / 0.25
        capa = Image.new('RGBA', (W, H), (0, 0, 0, int(255 * a))); img.alpha_composite(capa); d = ImageDraw.Draw(img)
        n = len(C['dato']); y = H / 2 - n * 210 / 2 - 60
        for k, (s, col) in enumerate(C['dato']):
            pop = min(1, max(0, (t - k * 0.12) / 0.18));
            if pop > 0: texto(d, s, y + k * 210 + (1 - pop) * 40, int(190 * (0.85 + 0.15 * pop)), col)
    for a, b, lineas in C['rotulos']:
        if a <= t < b:
            pop = min(1, (t - a) / 0.2); y = 250
            for s, col in lineas:
                tam = 120 if len(lineas) < 3 or s not in ('P. Yang y D. Hu',) else 70
                texto(d, s, y + (1 - pop) * 30, int(tam * (0.8 + 0.2 * pop)), col); y += tam + 20
    for key in ('contador', 'contador2'):
        if key in C:
            a, b, v, et = C[key]
            if a <= t < b + 0.6:
                x = v * min(1, (t - a) / (b - a)); s = f'{et} {x:,.1f}'.replace(',', ' ').replace('.', ',') if x < v else f'{et} {v:,.1f}'.replace('.', ',')
                texto(d, s, 300, 130, 'amarillo')
    pa, lineas = C['pregunta']
    if t >= pa:
        pop = min(1, (t - pa) / 0.25); y = 230
        for s, col in lineas: texto(d, s, y + (1 - pop) * 40, int(120 * (0.8 + 0.2 * pop)), col); y += 140
    if t >= 2.0:
        i = max([k for k, w in enumerate(pal) if w[1] <= t + 0.03] or [0]); g = pal[i - i % 4:i - i % 4 + 4]
        ancho = max(sum((FB(100) if k == j else FB(72)).getlength(x[0] + ' ') for k, x in enumerate(g)) for j in range(len(g)))
        e = min(1.0, 990 / ancho)
        subt_karaoke(img, pal, t, 1400, W, grande=int(100 * e), peq=int(72 * e))
    d.text((W - 200, H - 80), 'Recreación', font=FB(32), fill=(255, 255, 255, 210))
    return A.grano_vineta(img.convert('RGB'), i)


def musica(dur, semilla):
    out = np.zeros(int(dur * SR)); rng = np.random.default_rng(semilla); bpm = 100; beat = 60 / bpm
    esc = [67, 69, 71, 74, 76, 79, 81, 83]; acs = [[55, 59, 62], [52, 55, 59], [48, 52, 55], [50, 54, 57]]; tt, j = 0.0, 0
    while tt < dur - 0.2:
        ac = acs[(j // 8) % 4]
        for m, dd, amp, dt in ([(ac[0] - 12, 1.2, 0.18, 0)] if j % 2 == 0 else []) + [(esc[rng.integers(0, 8)] if rng.random() < 0.7 else ac[1] + 12, 0.6, 0.12, beat / 2 if rng.random() < 0.3 else 0)]:
            f = 440 * 2 ** ((m - 69) / 12); i0 = int((tt + dt) * SR); L = min(int(dd * SR), len(out) - i0)
            if L > 0:
                x = np.arange(L) / SR; out[i0:i0 + L] += amp * np.exp(-x * 7) * (np.sin(2 * np.pi * f * x) + 0.25 * np.sin(8 * np.pi * f * x) * np.exp(-x * 20))
        tt += beat; j += 1
    return out / max(1e-6, np.abs(out).max())


def audio(wav):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(VID, 'AUDIO', f'{N}.mp3'), '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    n = int(DUR * SR); v = np.frombuffer(raw, np.float32).astype(np.float64); v = np.pad(v, (0, max(0, n - len(v))))[:n]; v = v / max(1e-6, np.abs(v).max()) * 0.9
    m = musica(DUR, {'wombat': 3, 'venus': 5, 'pulpo': 8}[N])

    def media(x, k):
        c = np.cumsum(np.insert(x, 0, 0.0)); y = (c[k:] - c[:-k]) / k
        return np.pad(y, (k // 2, len(x) - len(y) - k // 2), mode='edge')
    env = media(np.abs(v), int(0.3 * SR)); duck = media(np.where(env > 0.01, 0.1, 0.18), int(0.5 * SR))
    ev = [(max(0, a - 0.25), 'whoosh') for _, a, _ in C['planos'][1:]] + [(g, 'golpe') for g in C['golpes']] + [(0.0, 'golpe')]
    s = A.sfx(DUR, ev)[:n]; s = np.pad(s, (0, n - len(s)))
    mez = v + m * duck + s * 0.3; mez[-int(0.5 * SR):] *= np.linspace(1, 0, int(0.5 * SR)); mez = np.clip(mez / max(1.0, np.abs(mez).max() / 0.95), -1, 1)
    A.escribir_wav(wav, mez)


def medir(f):
    m = subprocess.run(['ffmpeg', '-nostats', '-i', f, '-af', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m)[-1]); P = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m)[-1]); return I, P


def masterizar(mudo, wav, out):
    """Limitador previo, ganancia y limitador final a 192 kHz (pico real): busca −14 LUFS con pico ≤ −1,5 dBTP."""
    g, lim = 12.0, 0.68
    for _ in range(6):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', mudo, '-i', wav, '-c:v', 'copy', '-af',
                        f'aresample=192000,alimiter=limit=0.28:attack=1:release=40:level=false,volume={g:.2f}dB,alimiter=limit={lim}:attack=0.5:release=50:level=false,aresample=48000',
                        '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', out], check=True)
        I, P = medir(out); print('  master', round(g, 2), lim, I, P)
        if P > -1.5: lim *= 0.9; continue
        if abs(I + 14) <= 0.15: return
        g += (-14 - I) * 2.0


def montar():
    import glob
    idx = sorted(glob.glob(os.path.join(F3D, '*.jpg'))); nf = int(round(DUR * FPS))
    if len(idx) < nf - 2: raise SystemExit(f'faltan fotogramas: {len(idx)} de {nf}')
    pal = palabras(); mudo = os.path.join(SAL, f'{N}_mudo.mp4')
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-vf', 'lut3d=' + A.lut_canal() + ',format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', mudo], stdin=subprocess.PIPE)
    for i in range(nf): pr.stdin.write(frame(i, pal, idx).tobytes())
    pr.stdin.close(); pr.wait()
    wav = os.path.join(SAL, f'{N}_mezcla.wav'); audio(wav)
    out = os.path.join(SAL, f'DATO_{N.upper()}_9x16.mp4'); masterizar(mudo, wav, out)
    m = subprocess.run(['ffmpeg', '-nostats', '-i', out, '-af', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr
    print('listo', out, [l.strip() for l in m.splitlines() if 'I:' in l or 'Peak:' in l][-2:])


if __name__ == '__main__':
    if MODO in ('render', 'todo'): render()
    if MODO in ('montar', 'todo'): montar()
