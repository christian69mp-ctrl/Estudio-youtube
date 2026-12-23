"""Generador común de Shorts 9:16 de Jager Explica a partir de un tramo de la voz de un largo.
Estilo «cuaderno de laboratorio»: foto ilustrativa con zoom, rótulos de papel, subtítulos palabra a palabra con palabras clave en amarillo.

Uso: python3 vshort.py CONFIG.json
CONFIG: {"video_dir", "bloque", "desde", "hasta", "salida", "portada": {"foto", "lineas"}, "escenas": [{"t", "foto", "rotulos": [[texto, fondo, tam]], "postit": [...]}], "final": [[texto, fondo, tam]], "claves": [...]}
Las fotos son rutas relativas a MATERIAL/ del vídeo.
"""
import os, sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont

MARCA = os.path.dirname(os.path.abspath(__file__))
FU = os.path.join(MARCA, 'fuentes')
W, H, FPS = 1080, 1920, 25
PAPEL = (246, 241, 228); TINTA = (31, 75, 255); AMARILLO = (255, 212, 0); CORAL = (255, 90, 78); NEGRO = (25, 25, 30); BLANCO = (255, 255, 255)
FONDOS = dict(coral=(CORAL, BLANCO), amarillo=(AMARILLO, NEGRO), tinta=(TINTA, BLANCO), papel=(PAPEL, TINTA), blanco=(BLANCO, TINTA))
FB = lambda s: ImageFont.truetype(os.path.join(FU, 'Fredoka-Bold.ttf'), s)
FC = lambda s: ImageFont.truetype(os.path.join(FU, 'Caveat-Bold.ttf'), s)

cfg = json.load(open(sys.argv[1]))
VID = cfg['video_dir']; SAL = os.path.join(VID, 'VERTICAL', 'SALIDA'); os.makedirs(SAL, exist_ok=True)
D0, D1 = cfg['desde'], cfg['hasta']; DUR = D1 - D0 + cfg.get('cola', 3.5)
PAL = [[w, s - D0, e - D0] for w, s, e in json.load(open(os.path.join(VID, 'AUDIO', 'palabras_whisper.json')))[str(cfg['bloque'])] if s >= D0 - 0.05 and e <= D1 + 0.05]
for w in PAL:
    for a, b in cfg.get('arreglos', {}).items():
        w[0] = w[0].replace(a, b)
CLAVES = [c.lower() for c in cfg.get('claves', [])]
KARAOKE = cfg.get('karaoke', False)


def frases_de(pal, corte_largo=4.0):
    """Inicios de frase (y de tramo tras coma si la frase dura más de corte_largo s)."""
    ini, out, start = [], [], None
    for k, (w, a, e) in enumerate(pal):
        if start is None:
            start = a; ini = [a]
        if w.rstrip().endswith((',', ';', ':')) and e - start > corte_largo * 0.5 and k + 1 < len(pal):
            ini.append(pal[k + 1][1])
        if w.rstrip().endswith(('.', '?', '!', '…')) or k == len(pal) - 1:
            dur = e - start
            out += ini if dur > corte_largo else ini[:1]; start = None
    return sorted(set(round(max(0, x), 2) for x in out))


if cfg.get('frases'):
    T0 = frases_de(PAL, cfg.get('corte_largo', 4.0)); F = cfg['frases']
    cfg['escenas'] = [dict(t=(0 if i == 0 else t0), **F[min(i, len(F) - 1)]) for i, t0 in enumerate(T0)]
    for k, e in enumerate(cfg['escenas']):
        e['fin'] = cfg['escenas'][k + 1]['t'] if k + 1 < len(cfg['escenas']) else D1 - D0

_c = {}


def foto(ruta, u):
    if ruta not in _c:
        im = Image.open(os.path.join(VID, 'MATERIAL', ruta)).convert('RGB'); r = max(W * 1.15 / im.width, H * 1.15 / im.height)
        _c[ruta] = im.resize((int(im.width * r), int(im.height * r)))
    im = _c[ruta]; z = 1.0 + 0.12 * u; cw, ch = W * 1.1 / z, H * 1.1 / z; cx, cy = im.width / 2, im.height / 2
    return im.resize((W, H), box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)).convert('RGBA')


def papel():
    im = Image.new('RGBA', (W, H), PAPEL + (255,)); d = ImageDraw.Draw(im)
    for y in range(80, H, 56):
        d.line([(0, y), (W, y)], fill=(200, 210, 235, 255), width=2)
    d.line([(110, 0), (110, H)], fill=(255, 150, 150, 255), width=3)
    return im


def caja(img, txt, y, fondo, tam, rot=0, mano=False):
    bg, fg = FONDOS[fondo]; f = FC(tam) if mano else FB(tam)
    w = int(f.getlength(txt)) + 80; L = Image.new('RGBA', (w + 30, tam + 70), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([10, 10, w + 10, tam + 50], 18, fill=bg + (250,)); d.text((50, 22), txt, font=f, fill=fg)
    L = L.rotate(rot, expand=True, resample=Image.BICUBIC); img.alpha_composite(L, ((W - L.width) // 2, int(y)))


def postit(img, lineas):
    L = Image.new('RGBA', (640, 120 + 95 * len(lineas)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle([10, 10, 630, L.height - 10], fill=(255, 232, 92, 255)); d.rectangle([10, 10, 630, 60], fill=(245, 214, 60, 255))
    for k, ln in enumerate(lineas):
        d.text((40, 80 + k * 95), ln, font=FC(84), fill=TINTA)
    L = L.rotate(4, expand=True, resample=Image.BICUBIC); img.alpha_composite(L, (W - L.width - 50, 260))


def garabato(img, g, p):
    """Trazo de cuaderno que se dibuja con el progreso p (0-1) de la frase."""
    import math
    p = max(0.0, min(1.0, p)); d = ImageDraw.Draw(img); col = g.get('color', 'amarillo'); c = FONDOS.get(col, (AMARILLO, NEGRO))[0] + (255,)
    tipo = g['tipo']; x, y = g.get('x', W // 2), g.get('y', 900)
    if tipo == 'circulo':
        rx, ry = g.get('rx', 300), g.get('ry', 200); n = int(60 * p)
        pts = [(x + rx * math.cos(-math.pi / 2 + 2.1 * math.pi * i / 60) * (1 + 0.04 * math.sin(i)), y + ry * math.sin(-math.pi / 2 + 2.1 * math.pi * i / 60)) for i in range(n + 1)]
        if len(pts) > 1: d.line(pts, fill=c, width=16, joint='curve')
    elif tipo == 'flecha':
        x0, y0, x1, y1 = g.get('desde', (180, 1180)) + g.get('hasta', (620, 820)); q = min(1, p * 1.3)
        xe, ye = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q; d.line([(x0, y0), (xe, ye)], fill=c, width=18)
        if q >= 1:
            a = math.atan2(y1 - y0, x1 - x0)
            for s_ in (2.6, -2.6): d.line([(x1, y1), (x1 + 70 * math.cos(a + s_), y1 + 70 * math.sin(a + s_))], fill=c, width=18)
    elif tipo == 'subrayado':
        L = g.get('largo', 700); x0 = x - L // 2; d.line([(x0, y), (x0 + L * p, y + 6 * math.sin(p * 9))], fill=c, width=18)
    elif tipo == 'texto':
        f = FC(g.get('tam', 170)); txt = g['texto']; tw = f.getlength(txt)
        L = Image.new('RGBA', (int(tw) + 40, g.get('tam', 170) + 80), (0, 0, 0, 0)); ImageDraw.Draw(L).text((20, 10), txt, font=f, fill=c, stroke_width=6, stroke_fill=NEGRO + (255,))
        L = L.crop((0, 0, max(1, int(L.width * min(1, p * 1.5))), L.height)).rotate(g.get('rot', -4), expand=True, resample=Image.BICUBIC)
        img.alpha_composite(L, (int(x - tw / 2), int(y)))


def subtitulo(img, t):
    if KARAOKE:
        return karaoke(img, t)
    if not PAL or t > PAL[-1][2] + 0.4:
        return
    i = max([k for k, w in enumerate(PAL) if w[1] <= t + 0.05] or [0]); ini = i - (i % 3); grupo = PAL[ini:ini + 3]
    d = ImageDraw.Draw(img); f = FB(80); anchos = [f.getlength(w[0] + ' ') for w in grupo]; x = (W - sum(anchos)) / 2
    for (w, s, e), a in zip(grupo, anchos):
        col = BLANCO + (255,)
        if s > t + 0.05:
            col = (255, 255, 255, 120)
        elif any(c in w.lower() for c in CLAVES):
            col = AMARILLO + (255,)
        d.text((x, 1330), w, font=f, fill=col, stroke_width=8, stroke_fill=NEGRO); x += a


def karaoke(img, t):
    if not PAL or t > PAL[-1][2] + 0.4:
        return
    i = max([k for k, w in enumerate(PAL) if w[1] <= t + 0.03] or [0]); ini = i - (i % 3); grupo = PAL[ini:ini + 3]
    d = ImageDraw.Draw(img); fs = [FB(118) if ini + j == i else FB(84) for j in range(len(grupo))]
    anchos = [f.getlength(w + ' ') for f, (w, s, e) in zip(fs, grupo)]; x = (W - sum(anchos)) / 2
    for j, ((w, s, e), a, f) in enumerate(zip(grupo, anchos, fs)):
        actual = ini + j == i; rebote = int(14 * max(0, 1 - (t - s) / 0.15)) if actual else 0
        col = AMARILLO + (255,) if actual else ((255, 255, 255, 255) if s <= t else (255, 255, 255, 110))
        d.text((x, 1320 - rebote - (17 if actual else 0)), w, font=f, fill=col, stroke_width=9, stroke_fill=NEGRO); x += a


def frame(t):
    esc = [e for e in cfg['escenas'] if e['t'] <= t]
    if t > D1 - D0 + 0.3:
        img = papel(); y = 520
        for txt, fondo, tam in cfg['final']:
            caja(img, txt, y, fondo, tam, rot=-1.5); y += tam + 110
    else:
        e = esc[-1]; nxt = [x['t'] for x in cfg['escenas'] if x['t'] > e['t']]
        u = (t - e['t']) / max(0.5, ((nxt[0] if nxt else D1 - D0) - e['t']))
        img = foto(e['foto'], u); y = 300
        for txt, fondo, tam in (e.get('rotulos') or ([e['rotulo']] if e.get('rotulo') else [])):
            mano = fondo in ('papel', 'blanco'); caja(img, txt, y, fondo, tam, rot=(-2 if y % 2 == 0 else 2), mano=mano); y += tam + 85
        if e.get('postit'):
            postit(img, e['postit'])
        if e.get('garabato'):
            fin = e.get('fin', e['t'] + 2); garabato(img, e['garabato'], (t - e['t']) / max(0.6, min(1.6, (fin - e['t']) * 0.7)))
    d = ImageDraw.Draw(img)
    d.text((W - 360, H - 120), 'imagen ilustrativa', font=FC(50), fill=BLANCO, stroke_width=3, stroke_fill=NEGRO)
    subtitulo(img, t)
    return img.convert('RGB')


def portada():
    img = foto(cfg['portada']['foto'], 0.3); y = 420
    for txt, fondo, tam in cfg['portada']['lineas']:
        caja(img, txt, y, fondo, tam, rot=(-3 if y < 500 else 2)); y += tam + 60
    img.convert('RGB').save(os.path.join(VID, 'VERTICAL', cfg['salida'].replace('.mp4', '_portada.jpg')), quality=92)


def render():
    a = os.path.join(SAL, 'tramo_' + cfg['salida'].replace('.mp4', '') + '.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(D0), '-to', str(D1 + 0.25), '-i', os.path.join(VID, 'AUDIO', f"voz_{cfg['bloque']}.mp3"),
                    '-af', f'afade=t=out:st={D1 - D0 - 0.1}:d=0.35', a], check=True)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', a,
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-af', 'apad,loudnorm=I=-14:TP=-1.5:LRA=11',
                          '-t', str(DUR), '-movflags', '+faststart', os.path.join(SAL, cfg['salida'])], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()


if __name__ == '__main__':
    portada(); render(); print('listo', cfg['salida'], round(DUR, 1), 's')
