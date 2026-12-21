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


def subtitulo(img, t):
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
        for txt, fondo, tam in e.get('rotulos', []):
            mano = fondo in ('papel', 'blanco'); caja(img, txt, y, fondo, tam, rot=(-2 if y % 2 == 0 else 2), mano=mano); y += tam + 85
        if e.get('postit'):
            postit(img, e['postit'])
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
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-af', 'apad',
                          '-t', str(DUR), '-movflags', '+faststart', os.path.join(SAL, cfg['salida'])], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()


if __name__ == '__main__':
    portada(); render(); print('listo', cfg['salida'], round(DUR, 1), 's')
