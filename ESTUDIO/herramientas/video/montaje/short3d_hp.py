"""Shorts 3D de HistoriasProhibidas (D-ESTUDIO-047): vertical NATIVO 1080x1920 hecho solo con escenas 3D propias.

Cada tramo es un «plato» 3D renderizado en vertical (hp3d/render.js, 15 fps): un diorama (aldea, sillas, mesa…) o el
TELEVISOR DE 1990 (novedad 3D), cuya pantalla recibe con la perspectiva real un «telediario» dibujado aquí, con brillo
de tubo y líneas de barrido. Encima: sello de texto con el dato (todo lo que se dice se ve) y subtítulo de una palabra
(D-ESTUDIO-038). Sonido: voz del largo + música propia por bloques a unos −20 dB bajo la voz + golpes en los sellos;
final con loudnorm (−14 LUFS, −1,5 dBTP o menos). Recreación rotulada, sin personas.

Uso: python3 short3d_hp.py config.json [t …]   (con tiempos: fotogramas de prueba)
config: {"voz", "linea", "desfase": 0.35, "t0", "t1" (o "trozos": [[a, b], …] + "pausas": [s, …]), "tramos": [{"hasta": s, "plato": carpeta, "tele": {"banda", "titular", "sub"}}],
         "sellos": [{"desde", "hasta", "lineas": [["TXT", "h|r"]], "golpe"}], "clave": [...], "etiqueta", "cierre": [[...]], "salida"}
"""
import os, sys, json, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fuentes')
f = lambda n, s: ImageFont.truetype(os.path.join(FD, n), s)
HUESO = (240, 230, 210); LACRE = (200, 40, 34); OSCURO = (18, 15, 13)
COL = {'h': HUESO, 'r': LACRE}
W, H, FPS = 1080, 1920, 30
_L = {}; _E = {}


def lista(d):
    if d not in _L:
        _L[d] = sorted(os.path.join(d, x) for x in os.listdir(d) if x.endswith('.jpg'))
        e = os.path.join(d, 'esquinas.json')
        _E[d] = json.load(open(e)) if os.path.exists(e) else None
    return _L[d], _E[d]


def coef(dst, src):
    A = []; B = []
    for (x, y), (X, Y) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -X * x, -X * y], [0, 0, 0, x, y, 1, -Y * x, -Y * y]]; B += [X, Y]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


def telediario(spec, u):
    """Pantalla 4:3 de un informativo de 1990, dibujada (no imita ninguna cadena real)."""
    w, h = 1024, 768
    im = Image.new('RGB', (w, h), (28, 36, 52)); d = ImageDraw.Draw(im)
    for y in range(0, h, 4):
        d.line([(0, y), (w, y)], fill=(18, 24, 36))
    if spec.get('banda'):
        d.rectangle([0, 520, w, 600], fill=(170, 30, 30)); d.text((40, 560), spec['banda'], font=f('CourierPrime-Bold.ttf', 52), fill=(250, 245, 235), anchor='lm')
    t = spec.get('titular', '')
    ft = f('EBGaramond-ExtraBold.ttf', 96)
    lineas = []; act = ''
    for p in t.split():
        if ft.getlength((act + ' ' + p).strip()) > w - 80:
            lineas.append(act); act = p
        else:
            act = (act + ' ' + p).strip()
    lineas.append(act)
    y = 140
    for ln in lineas:
        d.text((w / 2, y), ln, font=ft, fill=(250, 245, 235), anchor='ma'); y += 108
    if spec.get('sub'):
        d.text((w / 2, 640), spec['sub'], font=f('SpecialElite-Regular.ttf', 40), fill=(220, 210, 190), anchor='ma')
    d.text((w - 30, 30), 'RECREACIÓN', font=f('CourierPrime-Bold.ttf', 26), fill=(200, 190, 170), anchor='ra')
    if int(u * 2) % 2 == 0 and spec.get('banda'):
        d.ellipse([w - 70, 548, w - 46, 572], fill=(255, 60, 60))
    return im


def plato_frame(tramo, u):
    fs, esq = lista(tramo['plato'])
    u = u + tramo.get('desde', 0.0)                                            # retomar el plato a mitad
    n = len(fs); k = int(u * 15) % (2 * n - 2); k = k if k < n else 2 * n - 2 - k
    im = Image.open(fs[k]).convert('RGB')
    if im.size != (W, H):
        im = im.resize((W, H), Image.BICUBIC)
    if tramo.get('tele') and esq:
        q = [(x * W / 1080, y * H / 1920) for x, y in esq[k]]
        g = telediario(tramo['tele'], u)
        warp = g.transform((W, H), Image.PERSPECTIVE, coef(q, [(0, 0), (g.width, 0), (g.width, g.height), (0, g.height)]), Image.BICUBIC)
        mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).polygon(q, fill=255)
        brillo = warp.filter(ImageFilter.GaussianBlur(18))                     # resplandor del tubo
        im = Image.blend(im, Image.composite(brillo, im, mask.filter(ImageFilter.GaussianBlur(30))), 0.35)
        im = Image.composite(warp, im, mask.filter(ImageFilter.GaussianBlur(1.5)))
    return im


def grado(im, t, sep=0.7):
    a = np.asarray(im).astype(np.float32)
    g = a.mean(-1, keepdims=True) / 255
    sep_c = np.array([24, 19, 16]) + (np.array([238, 222, 192]) - np.array([24, 19, 16])) * g ** 0.95
    a = sep_c * sep + a * (1 - sep)                                             # sepia del canal, con algo de color (tramo: "sep")
    return a


VIG = None


def frame(cfg, pal, t, dur_voz):
    global VIG
    t0 = 0.0; tramo = cfg['tramos'][-1]; u = t
    for tr in cfg['tramos']:
        if t < tr['hasta']:
            tramo = tr; u = t - t0; break
        t0 = tr['hasta']
    else:
        u = t - (cfg['tramos'][-2]['hasta'] if len(cfg['tramos']) > 1 else 0)
    a = grado(plato_frame(tramo, u), t, tramo.get('sep', 0.7))
    if VIG is None:
        yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        VIG = np.clip(1.1 - 0.45 * r ** 2, 0.4, 1)[..., None]
    a = a * VIG + np.random.default_rng(int(t * 8)).normal(0, 5, (H, W, 1))
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, 'RGBA')
    d.text((W / 2, 110), cfg['etiqueta'], font=f('SpecialElite-Regular.ttf', 46), fill=HUESO + (230,), anchor='ma')
    d.line([(W / 2 - 220, 175), (W / 2 + 220, 175)], fill=LACRE + (220,), width=4)
    for s in cfg['sellos']:
        if s['desde'] <= t < s['hasta']:
            k = min(1, (t - s['desde']) / 0.12); y = s.get('y', 300)
            for txt, c in s['lineas']:
                ft = f('EBGaramond-ExtraBold.ttf', int(s.get('tam', 130) * (1 + 0.25 * (1 - k))))
                while ft.getlength(txt) > W - 90:
                    ft = f('EBGaramond-ExtraBold.ttf', ft.size - 6)
                d.text((W / 2, y), txt, font=ft, fill=COL[c] + (int(255 * k),), anchor='ma', stroke_width=6, stroke_fill=(0, 0, 0, int(200 * k)))
                y += ft.size + 16
    if t < dur_voz:
        for w, s, e in pal:
            if s - 0.03 <= t < max(e, s + 0.18):
                ft = f('EBGaramond-ExtraBold.ttf', 140)
                while ft.getlength(w) > W - 120:
                    ft = f('EBGaramond-ExtraBold.ttf', ft.size - 10)
                col = LACRE if w.lower().strip('.,;:«»"¿?¡!') in cfg.get('clave', []) else HUESO
                d.text((W / 2, 1460), w, font=ft, fill=col, anchor='ma', stroke_width=7, stroke_fill=(0, 0, 0))
                break
    else:
        k = min(1, (t - dur_voz) / 0.3)
        d.rectangle([0, 0, W, H], fill=OSCURO + (int(215 * k),)); y = 640
        for txt, c in cfg['cierre']:
            ft = f('EBGaramond-ExtraBold.ttf', 150)
            while ft.getlength(txt) > W - 100:
                ft = f('EBGaramond-ExtraBold.ttf', ft.size - 6)
            d.text((W / 2, y), txt, font=ft, fill=COL[c] + (int(255 * k),), anchor='ma'); y += ft.size + 30
        d.text((W / 2, y + 60), 'La historia completa, en el canal', font=f('SpecialElite-Regular.ttf', 46), fill=HUESO + (int(255 * k),), anchor='ma')
        d.text((W / 2, y + 130), 'Sigue el canal: hay más expedientes', font=f('SpecialElite-Regular.ttf', 46), fill=LACRE + (int(255 * k),), anchor='ma')
    d.text((W - 40, H - 40), 'RECREACIÓN 3D', font=f('CourierPrime-Bold.ttf', 24), fill=HUESO + (170,), anchor='rs')
    return im


def trozos(cfg):
    """[(a, b, inicio_local)]: un tramo (t0, t1) o varios ("trozos": [[a, b], …] con "pausas" antes de cada uno)."""
    if 'trozos' not in cfg:
        return [(cfg['t0'], cfg['t1'], 0.0)]
    out = []; L = 0.0
    for (a, b), pz in zip(cfg['trozos'], cfg.get('pausas', [0] * len(cfg['trozos']))):
        L += pz; out.append((a, b, L)); L += b - a
    return out


def audio(cfg, dur, sal):
    import audio_hp as A
    voz = A.leer(cfg['voz'])
    voz = np.stack([voz, voz], 1) if voz.ndim == 1 else voz
    d = cfg.get('desfase', 0.35); n = int((dur + 0.1) * A.SR)
    partes = []
    for a, b, L in trozos(cfg):
        sg = voz[int((a - d) * A.SR):int((b - d) * A.SR)]; partes.append((int(L * A.SR), sg))
    seg = np.concatenate([sg for _, sg in partes])
    y = np.zeros((n, 2))
    for j, sg in partes:
        m = min(len(sg), n - j); y[j:j + m] += sg[:m]
    mus = A.componer_musica(dur + 0.1, cfg.get('cues', [(0, 'tension')]))[:n]
    rv = np.sqrt((seg ** 2).mean()) + 1e-9; rm = np.sqrt((mus ** 2).mean()) + 1e-9
    y[:len(mus)] += mus * (rv / rm) * 10 ** (-20 / 20)                           # música −20 dB bajo la voz
    for s in cfg['sellos']:
        if s.get('golpe'):
            g = A.golpe_sordo(0.5); j = int(s['desde'] * A.SR); y[j:j + len(g)] += g[:n - j]
    y /= max(1.0, np.abs(y).max() / 0.95)
    A.guardar(sal, y)


def main():
    cfg = json.load(open(sys.argv[1]))
    lin = [p for fr in json.load(open(cfg['linea'])) for p in fr['palabras']]
    pal = [(w.strip(), s - a + L, e - a + L) for a, b, L in trozos(cfg) for w, s, e in lin if s >= a - 0.01 and e <= b + 0.01]
    from subtitulos_hp import comprobar; comprobar(pal, sys.argv[1])           # para si hay alfabeto fonético
    a, b, L = trozos(cfg)[-1]; dur_voz = L + b - a; total = dur_voz + 2.6
    if len(sys.argv) > 2:
        for t in sys.argv[2:]:
            frame(cfg, pal, float(t), dur_voz).save(cfg['salida'].replace('.mp4', f'_t{t}.jpg'), quality=88)
        return
    import audio_hp as A
    os.makedirs(os.path.dirname(cfg['salida']), exist_ok=True)
    wav = cfg['salida'].replace('.mp4', '.wav'); audio(cfg, total, wav)
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', wav, '-vf', "tmix=frames=2:weights='1 1'", '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p',
                          '-af', A.AF_LIMITE, '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', cfg['salida']], stdin=subprocess.PIPE)
    for i in range(int(total * FPS)):
        p.stdin.write(frame(cfg, pal, i / FPS, dur_voz).tobytes())
    p.stdin.close(); p.wait(); os.remove(wav)
    print(cfg['salida'], round(total, 1), 's')


if __name__ == '__main__':
    main()
