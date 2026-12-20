"""Short de apoyo 1 de Urquijo «¿Estaba solo?» (HistoriasProhibidas, orden de Jager 20/12/2026).

Vertical nativo 1080x1920 con estilo propio «El expediente» (no usa el MP4 de Pixelido): material de Pixabay
virado a sepia, rótulo tecleado, etiquetas, cifra, cita de la sentencia en papel, subtítulos palabra a palabra
(tiempos de ElevenLabs) y cierre en bucle hacia el largo. Música y efectos de audio_hp.
Uso: python3 short_1.py [prueba t1 t2 ...]
"""
import os, sys, json, glob, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
AQUI = os.path.dirname(os.path.abspath(__file__))
HERR = os.path.join(AQUI, '../../../../../ESTUDIO/herramientas/video')
sys.path.insert(0, os.path.join(HERR, 'montaje'))
from estilo_hp import BancoHP          # noqa: E402
import audio_hp as AU                  # noqa: E402

FD = os.path.join(HERR, 'fuentes')
f = lambda n, s: ImageFont.truetype(os.path.join(FD, n), s)
GAR_SUB = f('EBGaramond-ExtraBold.ttf', 88); GAR_BIG = f('EBGaramond-ExtraBold.ttf', 170); GAR_MED = f('EBGaramond-ExtraBold.ttf', 120)
ELI = f('SpecialElite-Regular.ttf', 50); ELI_S = f('SpecialElite-Regular.ttf', 42); COUR = f('CourierPrime-Bold.ttf', 44)
HUESO = (240, 230, 210); LACRE = (190, 38, 34); TINTA = (28, 22, 18); PAPEL = (228, 216, 190); OSCURO = (18, 15, 13)
W, H, FPS = 1080, 1920, 30
OFF = 0.35                                  # la voz entra a los 0,35 s (mezclar)
VOZ = os.path.join(AQUI, 'AUDIO', 'voz_short_1.mp3')
PAL = [(w, s + OFF, e + OFF) for w, s, e in json.load(open(os.path.join(AQUI, 'AUDIO', 'palabras_short_1.json')))]
DUR = PAL[-1][2] + 1.4
CLAVE = {'solo', 'tiros', 'escobedo', 'cincuenta', 'tres', 'otros', 'anastasio', 'brasil', 'juzgado', 'encubridor', 'inocente', 'ahorcado'}
T_HOOK = PAL[2][1]                          # «Primero…»
T_FIN = next(s for w, s, e in PAL if w.startswith('Entonces'))

# tramos de imagen (tiempo de voz + OFF) y temas
TRAMOS = [(T_HOOK, 6.55, ['mansion', 'noche']), (6.55, 10.55, ['dormitorio', 'mansion', 'noche']), (10.55, 18.35, ['justicia']),
          (18.35, 25.4, ['archivo', 'maquina']), (25.4, 30.75, ['huida', 'pantano']), (30.75, 33.2, ['archivo', 'pruebas']),
          (33.2, T_FIN, ['prision']), (T_FIN, DUR, ['prision', 'memoria'])]
# rótulos: (tipo, t0, t1, datos)
ROT = [('tecleado', T_HOOK + 0.1, 6.5, ['1 DE AGOSTO DE 1980', 'SOMOSAGUAS · MADRID']),
       ('etiqueta', 13.4, 16.0, 'RAFAEL ESCOBEDO · EL YERNO'),
       ('cifra', 16.0, 18.4, ('53 AÑOS', 'DE CÁRCEL')),
       ('cita', 20.9, 24.2, ('«SOLO O', 'EN COMPAÑÍA', 'DE OTROS»', 'LA SENTENCIA (1983)')),
       ('grande', 24.2, 25.4, ('¿QUÉ OTROS?',)),
       ('etiqueta', 25.9, 30.7, 'JAVIER ANASTASIO · ACUSADO · NUNCA JUZGADO'),
       ('etiqueta', 30.8, 33.1, 'OTRO AMIGO · CONDENADO COMO ENCUBRIDOR'),
       ('tecleado', 35.9, 39.9, ['1988', 'AHORCADO EN SU CELDA'])]
SAL = os.path.join(AQUI, 'SALIDA')


def catalogo():
    cat = json.load(open(os.path.join(AQUI, 'MATERIAL', 'catalogo.json')))
    rv = os.path.join(AQUI, 'MATERIAL', 'revision.json')
    rv = json.load(open(rv)) if os.path.exists(rv) else {'descartes': [], 'retemas': {}}
    out = []
    for x in cat:
        if x['id'] in rv['descartes']:
            continue
        fs = sorted(glob.glob(os.path.join(AQUI, 'MATERIAL', 'clips', x['id'], 'f_*.jpg'))) if x['tipo'] == 'clip' else \
            glob.glob(os.path.join(AQUI, 'MATERIAL', 'fotos', x['id'] + '.*'))
        if fs:
            out.append(dict(id=x['id'], temas=rv['retemas'].get(x['id'], x['temas']), fs=fs))
    return out


def reparto():
    pool = catalogo(); usados = {}; planos = []
    for a, b, temas in TRAMOS:
        n = max(1, round((b - a) / 1.7)); d = (b - a) / n
        cand = [p for p in pool if set(p['temas']) & set(temas)] or pool
        for i in range(n):
            cand.sort(key=lambda p: (usados.get(p['id'], 0), temas.index(next(t for t in temas if t in p['temas'])) if set(p['temas']) & set(temas) else 9, p['id']))
            prev = planos[-1]['p']['id'] if planos else None
            p = next(c for c in cand if c['id'] != prev)
            usados[p['id']] = usados.get(p['id'], 0) + 1
            planos.append(dict(t0=a + i * d, t1=a + (i + 1) * d, p=p))
    return planos, usados


_cache = {}


def cubrir(path, z, dx):
    if path not in _cache:
        if len(_cache) > 64:
            _cache.clear()
        _cache[path] = BancoHP._grado(Image.open(path).convert('RGB'))
    im = _cache[path]
    s = max(W / im.width, H / im.height) * z
    nw, nh = int(im.width * s), int(im.height * s)
    im = im.resize((nw, nh), Image.BILINEAR)
    x0 = int((nw - W) / 2 + dx * (nw - W) / 2); y0 = (nh - H) // 2
    return im.crop((x0, y0, x0 + W, y0 + H))


VIN = None


def vineta():
    global VIN
    if VIN is None:
        v = Image.new('L', (W, H), 0); ImageDraw.Draw(v).ellipse((-300, -200, W + 300, H + 200), fill=255)
        VIN = v.filter(ImageFilter.GaussianBlur(220))
    return VIN


def papel(w, h):
    rng = np.random.default_rng(w * 7 + h)
    a = np.ones((h, w, 3)) * np.array(PAPEL) + rng.normal(0, 7, (h, w, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')


def cl(x):
    return max(0.0, min(1.0, x))


def rotulos(L, d, t):
    for tipo, a, b, dat in ROT:
        if not (a <= t < b):
            continue
        u = t - a; k = cl(u / 0.25) * cl((b - t) / 0.25)
        if tipo == 'tecleado':
            vis_t = u - 0.15; y = 300
            w = max(d.textlength(s, font=ELI) for s in dat) + 100; h = len(dat) * 70 + 50
            pp = papel(int(w), h); pp.putalpha(int(235 * k)); L.alpha_composite(pp, (70, y))
            d.rectangle([70, y, 78, y + h], fill=LACRE + (int(255 * k),))
            for i, s in enumerate(dat):
                n = int(cl(vis_t * 24 / max(1, len(s))) * len(s)); vis_t -= len(s) / 24 + 0.15
                d.text((110, y + 25 + i * 70), s[:n], font=ELI, fill=TINTA + (int(255 * k),))
        elif tipo == 'etiqueta':
            ft = ELI_S; tw = d.textlength(dat, font=ft)
            if tw > W - 160:
                ft = f('SpecialElite-Regular.ttf', 34); tw = d.textlength(dat, font=ft)
            x = (W - tw) / 2; y = 1110
            pp = papel(int(tw + 60), 80); pp.putalpha(int(235 * k)); L.alpha_composite(pp, (int(x - 30), y))
            d.rectangle([x - 30, y, x - 22, y + 80], fill=LACRE + (int(255 * k),))
            d.text((x, y + 18), dat, font=ft, fill=TINTA + (int(255 * k),))
        elif tipo == 'cifra':
            d.rectangle([0, 0, W, H], fill=OSCURO + (int(150 * k),))
            d.text((W / 2, 620), dat[0], font=GAR_BIG, fill=HUESO + (int(255 * k),), anchor='ma')
            d.text((W / 2, 830), dat[1], font=ELI, fill=LACRE + (int(255 * k),), anchor='ma')
        elif tipo == 'cita':
            pp = papel(900, 640); pp.putalpha(int(245 * k)); L.alpha_composite(pp.rotate(-1.5, expand=True, fillcolor=(0, 0, 0, 0)), (80, 400))
            d.text((W / 2, 460), dat[3], font=COUR, fill=(110, 95, 80, int(255 * k)), anchor='ma')
            d.text((W / 2, 550), dat[0], font=GAR_MED, fill=TINTA + (int(255 * k),), anchor='ma')
            d.text((W / 2, 690), dat[1], font=GAR_MED, fill=TINTA + (int(255 * k),), anchor='ma')
            d.text((W / 2, 830), dat[2], font=GAR_MED, fill=LACRE + (int(255 * k),), anchor='ma')
            ancho = cl((u - 0.3) / 0.6) * 520
            d.rectangle([W / 2 - 260, 975, W / 2 - 260 + ancho, 983], fill=LACRE + (int(255 * k),))
        elif tipo == 'grande':
            d.rectangle([0, 0, W, H], fill=OSCURO + (int(200 * k),))
            d.text((W / 2, 700), dat[0], font=GAR_MED, fill=LACRE + (int(255 * k),), anchor='ma')


grupos = [PAL[i:i + 3] for i in range(0, len(PAL), 3)]


def subt(d, t):
    if t < T_HOOK or t >= T_FIN - 0.1:
        return
    for g in grupos:
        if g[0][1] - 0.05 <= t < g[-1][2] + 0.25:
            ws = [w for w, _, _ in g]; FT = GAR_SUB
            ancho = sum(d.textlength(w + ' ', font=FT) for w in ws)
            if ancho > W - 120:
                FT = f('EBGaramond-ExtraBold.ttf', 70); ancho = sum(d.textlength(w + ' ', font=FT) for w in ws)
            x = (W - ancho) / 2; y = 1340
            d.rounded_rectangle([x - 30, y - 16, x + ancho + 10, y + 112], 18, fill=OSCURO + (255,))
            for w, s, e in g:
                limpio = w.lower().strip('.,;:«»"¿?¡!')
                col = LACRE if limpio in CLAVE else HUESO
                if t < s:
                    col = (150, 140, 125)
                d.text((x + 3, y + 4), w, font=FT, fill=(0, 0, 0)); d.text((x, y), w, font=FT, fill=col)
                x += d.textlength(w + ' ', font=FT)
            return


def tarjeta(d, k, sub=False):
    d.rectangle([0, 0, W, H], fill=OSCURO + (int(255 * k),))
    d.text((W / 2, 560), '¿ESTABA', font=GAR_BIG, fill=HUESO + (int(255 * k),), anchor='ma')
    d.text((W / 2, 760), 'SOLO?', font=GAR_BIG, fill=LACRE + (int(255 * k),), anchor='ma')
    d.text((W / 2, 1010), 'CASO URQUIJO · 1980', font=ELI, fill=HUESO + (int(200 * k),), anchor='ma')
    if sub:
        d.text((W / 2, 1180), 'La historia completa, en el canal', font=ELI_S, fill=HUESO + (int(255 * k),), anchor='ma')


def frame(planos, t):
    pl = next((p for p in planos if p['t0'] <= t < p['t1']), planos[-1] if t >= planos[-1]['t0'] else planos[0])
    u = (t - pl['t0']) / max(0.01, pl['t1'] - pl['t0']); fs = pl['p']['fs']
    path = fs[min(len(fs) - 1, int((t - pl['t0']) * 15))] if len(fs) > 1 else fs[0]
    z = 1.04 + 0.06 * u; dx = 0.25 * (u - 0.5) * (1 if hash(pl['p']['id']) % 2 else -1)
    im = cubrir(path, z, dx).convert('RGBA')
    im = Image.composite(im, Image.new('RGBA', (W, H), (10, 8, 8, 255)), vineta())
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if t >= T_HOOK:
        d.text((W / 2, 150), 'CASO URQUIJO · 1980', font=ELI, fill=HUESO + (220,), anchor='ma')
    rotulos(L, d, t)
    subt(d, t)
    if t < T_HOOK:
        tarjeta(d, 1.0)
    elif t >= T_FIN:
        tarjeta(d, cl((t - T_FIN) / 0.4) * 0.93 + 0.07 * cl((t - T_FIN) / 0.4), sub=t >= PAL[-6][1])
    # grano
    im.alpha_composite(L)
    return np.asarray(im.convert('RGB'))


def audio(planos):
    os.makedirs(SAL, exist_ok=True)
    mus = AU.componer_musica(DUR, [(0, 'gancho'), (10.5, 'juicio'), (24.2, 'misterio'), (33.2, 'duelo'), (T_FIN, 'final')])
    N = int(DUR * AU.SR); fx = np.zeros((N, 2))
    for tipo, a, b, dat in ROT:
        if tipo == 'tecleado':
            AU.poner(fx, a + 0.15, AU.maquina(min(b - a - 0.5, sum(len(s) for s in dat) / 24), 0.9))
        elif tipo in ('cifra', 'grande'):
            AU.poner(fx, a, AU.golpe_sordo(1.0))
        elif tipo == 'cita':
            AU.poner(fx, a - 0.1, AU.pagina(1.0))
        elif tipo == 'etiqueta':
            AU.poner(fx, a, AU.pluma(0.7, 0.7))
    AU.poner(fx, T_HOOK - 0.05, AU.proyector(0.9)); AU.poner(fx, T_FIN, AU.golpe_sordo(1.1))
    AU.guardar(os.path.join(SAL, 'musica.wav'), mus[:N] * 0.9); AU.guardar(os.path.join(SAL, 'efectos.wav'), fx * 0.9)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VOZ, os.path.join(SAL, 'locucion.wav')], check=True)


if __name__ == '__main__':
    planos, usados = reparto()
    print(len(planos), 'planos ·', len(usados), 'piezas · máx usos', max(usados.values()))
    if len(sys.argv) > 1 and sys.argv[1] == 'prueba':
        for s in sys.argv[2:]:
            Image.fromarray(frame(planos, float(s))).save(os.path.join(SAL, f'prueba_{float(s):05.1f}.jpg'), quality=85)
        sys.exit()
    os.makedirs(SAL, exist_ok=True)
    mudo = os.path.join(SAL, 'video_mudo.mp4')
    esc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', mudo], stdin=subprocess.PIPE)
    for n in range(int(DUR * FPS)):
        esc.stdin.write(frame(planos, n / FPS).tobytes())
    esc.stdin.close(); esc.wait()
    audio(planos)
    AU.mezclar(None, SAL, SAL, 'short_1_estaba_solo.mp4')
    Image.fromarray(frame(planos, 0.2)).save(os.path.join(SAL, 'portada_short_1_estaba_solo.jpg'), quality=92)
    for x in ('video_mudo.mp4', 'musica.wav', 'efectos.wav', 'mezcla.wav', 'locucion.wav'):
        os.remove(os.path.join(SAL, x))
    print('ok')
