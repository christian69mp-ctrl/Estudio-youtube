"""Montaje de Lewisuchus con el estilo propio de Jager Explica: «cuaderno de laboratorio».

Paleta: papel crema, tinta azul, amarillo subrayador y coral para lo que importa.
Recursos del canal: sello CIENCIA / IMAGINANDO, post-it con la pregunta abierta,
regla de capítulos arriba, fichas de papel con letra de mano y la pantalla final
«SIGUIENTE EXPERIMENTO». No usa nada de Código Mafia ni de Aviación (D-ESTUDIO-020).

Uso: python3 montar.py [video|audio|final|prueba SEG]
"""
import os, sys, json, math, random, subprocess
import numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter

VID = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FUENTES = os.path.join(VID, '..', '..', 'MARCA', 'fuentes')
SAL = os.path.join(VID, 'MONTAJE', 'SALIDA'); os.makedirs(SAL, exist_ok=True)
W, H, FPS = 1920, 1080, 25
FIN = 16.0  # segundos de pantalla final

PAPEL = (246, 241, 228); TINTA = (31, 75, 255); AMARILLO = (255, 212, 0); CORAL = (255, 90, 78); NEGRO = (25, 25, 30)


def F(nombre, t):
    return ImageFont.truetype(os.path.join(FUENTES, nombre), t)


FT = {k: F(*v) for k, v in dict(b90=('Fredoka-Bold.ttf', 90), b70=('Fredoka-Bold.ttf', 70), b54=('Fredoka-Bold.ttf', 54),
                                 b40=('Fredoka-Bold.ttf', 40), b30=('Fredoka-Bold.ttf', 30), m30=('Fredoka-Medium.ttf', 30),
                                 m24=('Fredoka-Medium.ttf', 24), c70=('Caveat-Bold.ttf', 70), c56=('Caveat-Bold.ttf', 56),
                                 c44=('Caveat-Bold.ttf', 44), c38=('Caveat-Bold.ttf', 38)).items()}

# ---------- palabras y anclas ----------
PAL = json.load(open(os.path.join(VID, 'AUDIO', 'palabras_whisper.json')))
DUR1 = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                             os.path.join(VID, 'AUDIO', 'voz_1.mp3')], capture_output=True, text=True).stdout)
DUR2 = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                             os.path.join(VID, 'AUDIO', 'voz_2.mp3')], capture_output=True, text=True).stdout)
HUECO = 0.35  # silencio entre bloques
VOZ = DUR1 + HUECO + DUR2
TOTAL = VOZ + 0.6 + FIN
WORDS = [(w, s, e) for w, s, e in PAL['1']] + [(w, s + DUR1 + HUECO, e + DUR1 + HUECO) for w, s, e in PAL['2']]


def norm(s):
    import unicodedata
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if c.isalnum() or c == ' ' and unicodedata.category(c) != 'Mn').replace('  ', ' ')


TOK = [norm(w).strip() for w, _, _ in WORDS]


def t_de(frase, desde=0.0):
    q = [norm(x).strip() for x in frase.split()]
    for i in range(len(TOK) - len(q) + 1):
        if WORDS[i][1] >= desde - 0.01 and all(TOK[i + k] == q[k] for k in range(len(q))):
            return WORDS[i][1]
    raise SystemExit(f'No encuentro el ancla: {frase!r} desde {desde}')


# ---------- guion visual: (ancla, temas, sello, extras) ----------
SEG = [
    ('se llama cocodrilo', ['cocodrilo'], 'C', [('titular', 'NO ES UN COCODRILO', 0.2, 3.2)]),
    ('es un bicho de un metro', ['fosil', 'argentina'], 'C', [('ficha', '236 MILLONES DE AÑOS', 'Argentina', 0.6, 5.5)]),
    ('y esta misma semana', ['ciencia', 'revista'], 'C', [('ficha', 'EL PARIENTE MÁS CERCANO', 'de los dinosaurios', 2.0, 7.0)]),
    ('pero lo mas raro', ['dino_esq', 'dino_crane'], 'C', []),
    ('hoy te cuento', ['lupa', 'fosil'], 'C', []),
    ('se llama leuisucus', ['libros'], 'C', [('nombre', 'Lewisuchus admixtus', 'Romer, 1972', 0.0, 5.0)]),
    ('lewis es por arnold', ['pincel', 'taller', 'roca'], 'C', [('ficha', 'LEWIS', 'Arnold D. Lewis, preparador', 0.0, 4.5)]),
    ('sucus viene del griego', ['cocodrilo'], 'C', [('ficha', '-SUCHUS', '= cocodrilo (griego)', 0.0, 4.5)]),
    ('y admixtus significa', ['roca', 'calcetin'], 'C', [('ficha', 'ADMIXTUS', '= mezclado', 0.0, 4.0)]),
    ('lo describio en 1972', ['libros', 'museo'], 'C', [('ficha', '1972', 'Alfred S. Romer', 0.2, 4.5)]),
    ('hasta ahora', ['lupa'], 'C', []),
    ('si te gusta saber', ['cena', 'colegio'], 'C', [('suscribe', 0.3, 5.5)]),
    ('ponte en contexto', ['triasico', 'helecho'], 'C', [('ficha', 'TRIÁSICO', 'hace 236 millones de años', 0.3, 5.0)]),
    ('los restos de', ['argentina', 'roca', 'museo'], 'C', [('ficha', 'FORMACIÓN CHAÑARES', 'Argentina', 0.2, 4.5),
                                                                       ('ficha', 'MUSEO DE LA PLATA + HARVARD', 'años sesenta', 5.0, 9.5)]),
    ('para que te hagas', ['perro', 'vertebras'], 'C', [('ficha', '≈ 1 METRO', 'como un perro mediano', 0.6, 6.0)]),
    ('si lo vieras hoy', ['parque', 'lagarto', 'lagarto_corre'], 'I', []),
    ('aqui esta el problema', ['puzzle', 'fosil', 'vertebras', 'mano'], 'C', []),
    ('es como intentar entender', ['calcetin', 'foto_vieja'], 'I', []),
    ('y eso importa mucho', ['genealogia', 'arbol_familia'], 'C', []),
    ('el 16 de diciembre', ['revista', 'ciencia'], 'C', [('ficha', '16 DE DICIEMBRE DE 2026', 'Nature Ecology & Evolution · Ezcurra et al.', 0.2, 8.0)]),
    ('y esta vez no son trozos', ['dino_crane', 'mano', 'fosil'], 'C', [('lista', ['Esqueleto entero', '1.er cráneo casi completo', '1.ª mano casi completa'], 2.0, 11.0)]),
    ('es pasar del calcetin', ['album'], 'I', []),
    ('y que dice ese album', ['dino_esq', 'museo'], 'C', [('ficha', 'EL PARIENTE MÁS CERCANO', 'de los dinosaurios · NO es un dinosaurio', 1.0, 9.0)]),
    ('antes de seguir una pregunta', ['perro', 'noche'], 'I', [('encuesta', '¿Lewisuchus o perro?', 1.0, 10.0)]),
    ('ahora viene lo gordo', ['lupa'], 'C', []),
    ('durante mucho tiempo se penso', ['dino_esq', 'dientes'], 'C', []),
    ('pues el estudio demuestra', ['fosil', 'dino_crane'], 'C', [('ficha', 'APARECIERON ANTES', 'rasgos «de dinosaurio» en sus parientes', 1.5, 8.0)]),
    ('es como descubrir que la receta', ['receta', 'pueblo'], 'I', []),
    ('y hay otra consecuencia', ['museo', 'dino_esq', 'vertebras'], 'C', [('ficha', 'SILESÁURIDOS', '→ precursores más lejanos', 6.0, 14.0)]),
    ('y como era su vida', ['ojo', 'corredor'], 'C', [('lista', ['Forma del cráneo', 'Patas traseras', 'Anillo esclerótico'], 1.0, 8.0)]),
    ('el anillo esclerotico es', ['ojo', 'ave', 'noche'], 'C', []),
    ('la conclusion', ['corredor', 'lagarto_corre'], 'C', [('lista', ['Muy corredor', 'Como un terópodo', 'Probablemente nocturno'], 0.5, 9.5)]),
    ('asi que imagina una noche', ['noche', 'luna', 'vecino'], 'I', []),
    ('volvamos al principio', ['cocodrilo', 'dino_esq'], 'C', [('titular', 'NO ES UN COCODRILO', 0.3, 3.5)]),
    ('a veces el que se lleva', ['foto_vieja', 'album'], 'C', []),
    ('y ahora te toca a ti', ['debate', 'cena'], 'C', [('encuesta', '¿Toda la fama para los dinosaurios?', 0.5, 9.0)]),
    ('y si te ha gustado', ['lupa', 'fosil'], 'C', []),
]
CAPS = [('se llama cocodrilo', 'El nombre'), ('ponte en contexto', 'Triásico'), ('aqui esta el problema', 'El problema'),
        ('el 16 de diciembre', 'El hallazgo'), ('ahora viene lo gordo', 'Los «inventos»'), ('y como era su vida', 'Su vida'),
        ('volvamos al principio', 'Final')]
POSTIT = ('pero lo mas raro', 'aparecieron antes')   # aparece / se despega
EXCLUIR = {'px': set()}


def tiempos():
    ts, desde = [], 0.0
    for a, *_ in SEG:
        t = t_de(a, desde); ts.append(t); desde = t + 0.1
    ts[0] = 0.0
    return ts


# ---------- material ----------
CAT = json.load(open(os.path.join(VID, 'MATERIAL', 'catalogo.json')))
VETO = set(json.load(open(os.path.join(VID, 'MATERIAL', 'veto.json')))) if os.path.exists(os.path.join(VID, 'MATERIAL', 'veto.json')) else set()
POOL = {}
for c in CAT:
    if c['id'] in VETO:
        continue
    POOL.setdefault(c['tema'], [])
    if c['id'] not in [x['id'] for x in POOL[c['tema']]]:
        POOL[c['tema']].append(c)


def planos():
    ts = tiempos() + [VOZ + 0.6]
    out, usos, ult = [], {}, {}
    rng = random.Random(7)
    for k, (a, temas, sello, extras) in enumerate(SEG):
        t0, t1 = ts[k], ts[k + 1]
        n = max(1, round((t1 - t0) / 2.6))
        d = (t1 - t0) / n
        for j in range(n):
            tema = temas[j % len(temas)]
            cands = [c for c in POOL.get(tema, []) if usos.get(c['id'], 0) < 3 and t0 + j * d - ult.get(c['id'], -999) > 60]
            if not cands:
                cands = [c for tt in temas for c in POOL.get(tt, []) if t0 + j * d - ult.get(c['id'], -999) > 25] or POOL[temas[0]]
            cands.sort(key=lambda c: (usos.get(c['id'], 0), rng.random()))
            c = cands[0]; usos[c['id']] = usos.get(c['id'], 0) + 1; ult[c['id']] = t0 + j * d
            out.append(dict(t0=t0 + j * d, t1=t0 + (j + 1) * d, ruta=os.path.join(VID, 'MATERIAL', c['ruta']), id=c['id'],
                            seed=len(out), sello=sello))
    return out, ts


# ---------- dibujo ----------
_cache = {}


def foto(ruta):
    if ruta not in _cache:
        im = Image.open(ruta).convert('RGB')
        r = max(W * 1.18 / im.width, H * 1.18 / im.height)
        _cache[ruta] = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
        if len(_cache) > 12:
            _cache.pop(next(iter(_cache)))
    return _cache[ruta]


def ken(p, t):
    im = foto(p['ruta']); u = (t - p['t0']) / max(0.01, p['t1'] - p['t0'])
    rng = random.Random(p['seed']); z0, z1 = (1.0, 1.12) if rng.random() < 0.5 else (1.12, 1.0)
    z = z0 + (z1 - z0) * u
    cw, ch = W * 1.0 / z * (im.width / (W * 1.18)), H * 1.0 / z * (im.height / (H * 1.18))
    cw, ch = min(cw, im.width), min(ch, im.height)
    dx, dy = rng.uniform(-1, 1), rng.uniform(-0.6, 0.6)
    cx = im.width / 2 + dx * (im.width - cw) / 2 * (u - 0.5) * 2 * 0.8
    cy = im.height / 2 + dy * (im.height - ch) / 2 * (u - 0.5) * 2 * 0.8
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    return im.resize((W, H), Image.BILINEAR, box=box)


def ease(x):
    x = min(1, max(0, x)); return 1 - (1 - x) ** 3


def caja_papel(w, h, rot=0, sombra=True, color=PAPEL):
    L = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if sombra:
        d.rounded_rectangle([24, 26, w + 24, h + 26], 14, fill=(0, 0, 0, 90))
        L = L.filter(ImageFilter.GaussianBlur(6)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([16, 16, w + 16, h + 16], 14, fill=color + (255,))
    for y in range(16 + 44, h + 16, 44):   # renglones de cuaderno
        d.line([(30, y), (w + 2, y)], fill=(200, 210, 235, 120), width=2)
    return L, d


def pegar(base, L, x, y, rot=0, alpha=1.0):
    if rot:
        L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    if alpha < 1:
        a = L.split()[3].point(lambda v: int(v * alpha)); L.putalpha(a)
    base.alpha_composite(L, (int(x), int(y)))


def sello(img, s):
    txt, col = ('CIENCIA', TINTA) if s == 'C' else ('IMAGINANDO', AMARILLO)
    f = FT['b30']; w = int(f.getlength(txt)) + 70
    L = Image.new('RGBA', (w + 10, 64), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([0, 0, w, 56], 28, fill=PAPEL + (240,), outline=col + (255,), width=4)
    d.ellipse([16, 16, 40, 40], fill=col + (255,))
    d.text((52, 9), txt, font=f, fill=NEGRO)
    pegar(img, L, 40, 92, rot=-3)


def regla(img, t, caps_t):
    d = ImageDraw.Draw(img)
    y0 = 22; d.rectangle([0, y0, W, y0 + 46], fill=PAPEL + (235,))
    for x in range(0, W, 24):
        d.line([(x, y0), (x, y0 + (14 if x % 120 else 24))], fill=(120, 120, 130, 255), width=2)
    p = min(1, t / VOZ)
    d.rectangle([0, y0 + 28, int(W * p), y0 + 44], fill=AMARILLO + (220,))
    for tc, nom in caps_t:
        x = int(W * tc / VOZ); d.line([(x, y0), (x, y0 + 46)], fill=TINTA + (255,), width=3)
        d.text((x + 8, y0 + 18), nom, font=FT['m24'], fill=TINTA + (255,) if t >= tc else (110, 110, 120, 255))


def ilustrativa(img):
    d = ImageDraw.Draw(img); txt = 'imagen ilustrativa'; f = FT['c38']
    w = f.getlength(txt); d.text((W - w - 40, H - 70), txt, font=f, fill=(255, 255, 255, 230), stroke_width=3, stroke_fill=(0, 0, 0, 200))


def postit(img, t, t_in, t_out):
    if t < t_in or t > t_out + 1.2:
        return
    L = Image.new('RGBA', (420, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle([20, 24, 400, 290], fill=(0, 0, 0, 70)); L = L.filter(ImageFilter.GaussianBlur(5)); d = ImageDraw.Draw(L)
    d.rectangle([10, 10, 390, 276], fill=(255, 232, 92, 255))
    d.rectangle([10, 10, 390, 44], fill=(245, 214, 60, 255))
    y = 58
    for ln in ['¿Quién inventó', 'de verdad las cosas', 'de los dinosaurios?']:
        d.text((30, y), ln, font=FT['c44'], fill=TINTA); y += 62
    k = ease((t - t_in) / 0.5)
    x, yy, rot = W - 470, 120 + (1 - k) * -340, 4
    if t > t_out:   # se despega y cae
        u = (t - t_out) / 1.2; yy += 1400 * u * u; rot += 40 * u
    pegar(img, L, x, yy, rot=rot)


def ficha(img, t, t0, t1, a, b):
    u = (t - t0) / (t1 - t0)
    if not 0 <= u <= 1:
        return
    k = ease((t - t0) / 0.35); out = ease((t1 - t) / 0.3)
    fa, fb = FT['b70'] if len(a) < 18 else FT['b54'], FT['c44']
    w = int(max(fa.getlength(a), fb.getlength(b))) + 90; h = 190
    L, d = caja_papel(w, h)
    d.text((56, 30), a, font=fa, fill=NEGRO)
    wa = fa.getlength(a); d.rectangle([56, 112, 56 + wa * min(1, (t - t0) / 0.8), 124], fill=AMARILLO)   # subrayador
    d.text((58, 124), b, font=fb, fill=TINTA)
    pegar(img, L, 70, H - 330 + (1 - k) * 60, rot=-1.5, alpha=min(k, out))


def titular(img, t, t0, t1, txt):
    if not t0 <= t <= t1:
        return
    k = ease((t - t0) / 0.25); f = FT['b90']
    w = int(f.getlength(txt)) + 100
    L = Image.new('RGBA', (w, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([0, 0, w - 1, 160], 20, fill=CORAL + (245,))
    d.text((50, 22), txt, font=f, fill=(255, 255, 255), stroke_width=4, stroke_fill=NEGRO)
    s = 0.6 + 0.4 * k; L = L.resize((int(L.width * s), int(L.height * s)))
    pegar(img, L, (W - L.width) / 2, H / 2 - L.height / 2 + 80, rot=-2)


def nombre(img, t, t0, t1, a, b):
    if not t0 <= t <= t1:
        return
    k = ease((t - t0) / 0.4)
    L, d = caja_papel(900, 220)
    d.text((60, 26), a, font=FT['c70'], fill=TINTA)
    d.text((60, 120), b, font=FT['m30'], fill=NEGRO)
    pegar(img, L, (W - 940) / 2, H / 2 - 110 + (1 - k) * 40, rot=1.5, alpha=k)


def lista(img, t, t0, t1, items):
    if not t0 <= t <= t1:
        return
    L, d = caja_papel(720, 80 + 90 * len(items))
    for i, it in enumerate(items):
        ti = t0 + 0.4 + i * (t1 - t0 - 1.5) / len(items)
        if t < ti:
            continue
        y = 40 + i * 90
        d.ellipse([50, y + 10, 100, y + 60], outline=TINTA, width=5)
        d.line([(60, y + 34), (74, y + 50), (96, y + 14)], fill=CORAL, width=7)
        d.text((122, y + 8), it, font=FT['c56'], fill=NEGRO)
    pegar(img, L, W - 820, 440, rot=1.2, alpha=ease((t - t0) / 0.3))


def encuesta(img, t, t0, t1, q):
    if not t0 <= t <= t1:
        return
    L, d = caja_papel(860, 230, color=(255, 255, 255))
    d.text((50, 30), q, font=FT['b40'] if len(q) < 26 else FT['b30'], fill=NEGRO)
    d.text((50, 120), '↓ responde en los comentarios', font=FT['c44'], fill=CORAL)
    pegar(img, L, (W - 900) / 2, 150, rot=-1, alpha=ease((t - t0) / 0.3))


def suscribe(img, t, t0, t1):
    if not t0 <= t <= t1:
        return
    k = ease((t - t0) / 0.4)
    L, d = caja_papel(560, 150, color=(255, 255, 255))
    d.rounded_rectangle([40, 40, 330, 120], 40, fill=CORAL)
    d.text((70, 52), 'SUSCRÍBETE', font=FT['b40'], fill=(255, 255, 255))
    d.text((350, 50), 'Jager\nExplica', font=FT['c38'], fill=TINTA)
    pegar(img, L, W - 640, H - 290 + (1 - k) * 80, rot=-2, alpha=k)


def pantalla_final(t):
    img = Image.new('RGBA', (W, H), PAPEL + (255,)); d = ImageDraw.Draw(img)
    for y in range(60, H, 48):
        d.line([(0, y), (W, y)], fill=(200, 210, 235, 255), width=2)
    d.line([(150, 0), (150, H)], fill=(255, 150, 150, 255), width=3)
    d.text((220, 90), 'SIGUIENTE EXPERIMENTO', font=FT['b90'], fill=NEGRO)
    d.rectangle([220, 200, 220 + FT['b90'].getlength('SIGUIENTE EXPERIMENTO'), 214], fill=AMARILLO)
    # huecos para los elementos de YouTube: vídeo (izquierda) y suscripción (derecha)
    d.rounded_rectangle([220, 330, 220 + 880, 330 + 495], 18, outline=TINTA, width=5)
    d.text((240, 840), 'la Tierra con anillos', font=FT['c56'], fill=TINTA)
    d.ellipse([1350, 420, 1650, 720], outline=CORAL, width=6)
    d.text((1360, 740), 'suscríbete', font=FT['c56'], fill=CORAL)
    return img.convert('RGB')


EXTRAS_FN = dict(ficha=ficha, titular=titular, nombre=nombre, lista=lista, encuesta=encuesta, suscribe=suscribe)


def frame(i, P, ts, caps_t, post):
    t = i / FPS
    if t >= VOZ + 0.6:
        return pantalla_final(t)
    p = next(x for x in P if x['t0'] <= t < x['t1']) if t < P[-1]['t1'] else P[-1]
    base = ken(p, t)
    # transición de capítulo: hoja de papel que barre la pantalla (0,35 s)
    img = base.convert('RGBA')
    sello(img, p['sello']); regla(img, t, caps_t); ilustrativa(img)
    postit(img, t, *post)
    for k, (a, temas, s, extras) in enumerate(SEG):
        for e in extras:
            fn = EXTRAS_FN[e[0]]
            args = list(e[1:]); t0, t1 = ts[k] + args[-2], ts[k] + args[-1]
            fn(img, t, t0, t1, *args[:-2])
    for tc, _ in caps_t[1:]:
        u = (t - tc) / 0.35
        if 0 <= u <= 1:
            x = int(W * (1 - u * 2)) if u < 0.5 else 0
            if u < 0.5:
                ImageDraw.Draw(img).rectangle([x, 0, W, H], fill=PAPEL + (255,))
            else:
                ImageDraw.Draw(img).rectangle([0, 0, int(W * (2 - u * 2)), H], fill=PAPEL + (255,))
    return img.convert('RGB')


def render_tramo(args):
    a, b, P, ts, caps_t, post, ruta = args
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', ruta], stdin=subprocess.PIPE)
    for i in range(a, b):
        pr.stdin.write(frame(i, P, ts, caps_t, post).tobytes())
    pr.stdin.close(); pr.wait()
    return ruta


def preparar():
    P, ts = planos()
    caps_t = [(t_de(a) if k else 0.0, n) for k, (a, n) in enumerate(CAPS)]
    post = (t_de(POSTIT[0]) + 1.0, t_de(POSTIT[1]))
    return P, ts, caps_t, post


def video():
    P, ts, caps_t, post = preparar()
    json.dump(dict(planos=[{k: v for k, v in p.items() if k != 'ruta'} for p in P], capitulos=caps_t, total=TOTAL),
              open(os.path.join(VID, 'MONTAJE', 'linea_tiempo.json'), 'w'), ensure_ascii=False, indent=0)
    n = int(TOTAL * FPS); partes = 8; paso = math.ceil(n / partes)
    trabajos = [(k * paso, min(n, (k + 1) * paso), P, ts, caps_t, post, os.path.join(SAL, f'parte_{k}.mp4')) for k in range(partes)]
    with Pool(4) as pool:
        rutas = pool.map(render_tramo, trabajos)
    with open(os.path.join(SAL, 'lista.txt'), 'w') as f:
        f.writelines(f"file '{r}'\n" for r in rutas)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', os.path.join(SAL, 'lista.txt'), '-c', 'copy',
                    os.path.join(SAL, 'video_mudo.mp4')], check=True)
    print('vídeo mudo listo', len(P), 'planos,', len({p['id'] for p in P}), 'piezas distintas')


# ---------- audio: voz + música ligera de curiosidad (marimba en sol mayor, sintetizada) ----------
SR = 44100


def musica(dur):
    rng = np.random.default_rng(3); n = int(dur * SR); out = np.zeros(n)
    bpm = 96; beat = 60 / bpm
    escala = [67, 69, 71, 74, 76, 79, 81, 83]
    acordes = [[55, 59, 62], [52, 55, 59], [48, 52, 55], [50, 54, 57]]
    def nota(m, t0, d, amp):
        f = 440 * 2 ** ((m - 69) / 12); i0 = int(t0 * SR); L = int(d * SR)
        if i0 >= n: return
        L = min(L, n - i0); tt = np.arange(L) / SR
        env = np.exp(-tt * 7)
        out[i0:i0 + L] += amp * env * (np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(2 * np.pi * 4 * f * tt) * np.exp(-tt * 20))
    t, k = 0.0, 0
    while t < dur:
        ac = acordes[(k // 8) % 4]
        if k % 2 == 0:
            nota(ac[0] - 12, t, 1.2, 0.18)
        nota(escala[rng.integers(0, len(escala))] if rng.random() < 0.7 else ac[1] + 12, t + (beat / 2 if rng.random() < 0.3 else 0), 0.6, 0.12)
        t += beat; k += 1
    # colchón suave
    tt = np.arange(n) / SR
    out += 0.03 * np.sin(2 * np.pi * 196 * tt) * (0.5 + 0.5 * np.sin(2 * np.pi * tt / 8))
    out /= max(1e-6, np.abs(out).max())
    return out


def audio():
    voz = []
    for b in (1, 2):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(VID, 'AUDIO', f'voz_{b}.mp3'), '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                             capture_output=True, check=True).stdout
        voz.append(np.frombuffer(raw, np.float32))
        if b == 1:
            voz.append(np.zeros(int(HUECO * SR), np.float32))
    v = np.concatenate(voz); n = int(TOTAL * SR)
    v = np.pad(v, (0, max(0, n - len(v))))[:n]
    m = musica(TOTAL)[:n]
    # la música baja cuando habla (ducking) y sube en la pantalla final
    def media(x, k):
        c = np.cumsum(np.insert(x, 0, 0.0)); y = (c[k:] - c[:-k]) / k
        return np.pad(y, (k // 2, len(x) - len(y) - k // 2), mode='edge')
    env = media(np.abs(v).astype(np.float64), int(0.3 * SR))
    duck = media(np.where(env > 0.01, 0.10, 0.22), int(0.5 * SR))
    duck[int((VOZ + 0.6) * SR):] = 0.30
    mezcla = v * 0.95 + m * duck
    mezcla[-int(2 * SR):] *= np.linspace(1, 0, int(2 * SR))
    mezcla = np.clip(mezcla / max(1.0, np.abs(mezcla).max() / 0.95), -1, 1)
    import wave
    with wave.open(os.path.join(SAL, 'mezcla.wav'), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mezcla * 32767).astype('<i2').tobytes())
    print('audio listo', round(TOTAL, 2), 's')


def final():
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(SAL, 'video_mudo.mp4'), '-i', os.path.join(SAL, 'mezcla.wav'),
                    '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart',
                    os.path.join(SAL, 'lewisuchus_montaje.mp4')], check=True)
    print('final:', os.path.join(SAL, 'lewisuchus_montaje.mp4'))


if __name__ == '__main__':
    modo = sys.argv[1] if len(sys.argv) > 1 else 'video'
    if modo == 'prueba':
        P, ts, caps_t, post = preparar()
        for s in sys.argv[2:]:
            frame(int(float(s) * FPS), P, ts, caps_t, post).save(os.path.join(SAL, f'prueba_{s}.jpg'), quality=85)
        print('tiempos', [round(x, 1) for x in ts]); print('capítulos', caps_t)
    else:
        {'video': video, 'audio': audio, 'final': final}[modo]()
