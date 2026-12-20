"""Short 9:16 de apoyo, Starship Flight 16 (antes del lanzamiento). Estilo «cuaderno de laboratorio» de Jager Explica.
Esquemas dibujados (torre con «palillos», cohete y nave), fotos ilustrativas y subtítulos palabra a palabra.
Uso: python3 short.py [prueba t...]"""
import os, sys, json, math, subprocess, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

VID = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FU = os.path.join(VID, '..', '..', 'MARCA', 'fuentes')
SAL = os.path.join(VID, 'VERTICAL', 'SALIDA'); os.makedirs(SAL, exist_ok=True)
W, H, FPS = 1080, 1920, 25
PAPEL = (246, 241, 228); TINTA = (31, 75, 255); AMARILLO = (255, 212, 0); CORAL = (255, 90, 78); NEGRO = (25, 25, 30)
VERDE = (40, 170, 90)
F = lambda n, s: ImageFont.truetype(os.path.join(FU, n), s)
FB = {s: F('Fredoka-Bold.ttf', s) for s in (54, 64, 80, 96, 110, 130)}
FC = {s: F('Caveat-Bold.ttf', s) for s in (50, 60, 70, 84)}
PAL = [w for w in json.load(open(os.path.join(VID, 'AUDIO', 'palabras_whisper.json')))['1'] if w[2] <= 29.45]
for w in PAL: w[0] = w[0].replace('leuisucus', 'Lewisuchus')
DUR = 33.5
FOTOS = {k: os.path.join(VID, 'MATERIAL', 'fotos', v) for k, v in dict(cocodrilo='px9846352.jpg', argentina='px3800458.jpg', craneo='px60588.jpg', fosil='px4314035.jpg').items()}


def ease(x):
    x = max(0, min(1, x)); return 1 - (1 - x) ** 3


_c = {}


def foto(k, t, z0=1.0, z1=1.12):
    if k not in _c:
        im = Image.open(FOTOS[k]).convert('RGB'); r = max(W * 1.15 / im.width, H * 1.15 / im.height)
        _c[k] = im.resize((int(im.width * r), int(im.height * r)))
    im = _c[k]; z = z0 + (z1 - z0) * t
    cw, ch = W * 1.1 / z, H * 1.1 / z
    cx, cy = im.width / 2, im.height / 2
    return im.resize((W, H), box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)).convert('RGBA')


def papel():
    im = Image.new('RGBA', (W, H), PAPEL + (255,)); d = ImageDraw.Draw(im)
    for y in range(80, H, 56):
        d.line([(0, y), (W, y)], fill=(200, 210, 235, 255), width=2)
    d.line([(110, 0), (110, H)], fill=(255, 150, 150, 255), width=3)
    return im


def torre(d, x, y0, y1, cierre, col=NEGRO, brazo_y=None):
    """Torre de lanzamiento esquemática con dos brazos ('palillos'). cierre 0 abierto → 1 cerrado."""
    d.rectangle([x - 45, y0, x + 45, y1], outline=col, width=7)
    for yy in range(y0, y1, 70):
        d.line([(x - 45, yy), (x + 45, yy + 70)], fill=col, width=4); d.line([(x + 45, yy), (x - 45, yy + 70)], fill=col, width=4)
    by = brazo_y or y0 + 260
    ang = math.radians(35 * (1 - cierre))
    for s in (-1, 1):
        L = 330; ex = x + 45 + L * math.cos(ang * s); ey = by + L * math.sin(ang * s) * 0.6
        d.line([(x + 45, by + s * 18), (ex, ey + s * 18)], fill=col, width=16)


def cohete(d, cx, cy, h=520, w=92, col=(180, 185, 195), nave=False):
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 30 if nave else 14, fill=col, outline=NEGRO, width=6)
    if nave:
        d.polygon([(cx - w / 2, cy - h / 2 + 40), (cx, cy - h / 2 - 70), (cx + w / 2, cy - h / 2 + 40)], fill=col, outline=NEGRO)
        for s in (-1, 1):
            d.polygon([(cx + s * w / 2, cy - h / 2 + 60), (cx + s * (w / 2 + 40), cy - h / 2 + 110), (cx + s * w / 2, cy - h / 2 + 150)], fill=(120, 125, 135))
    else:
        for i in range(6):
            d.line([(cx - w / 2 + 10, cy - h / 2 + 20 + i * 12), (cx + w / 2 - 10, cy - h / 2 + 20 + i * 12)], fill=(120, 120, 130), width=3)


def llama(d, cx, y, k):
    for i in range(3):
        r = 30 + 18 * i + 10 * math.sin(k * 20 + i)
        d.ellipse([cx - r * 0.6, y - 10, cx + r * 0.6, y + r * 2.2], fill=[(255, 220, 90), (255, 150, 40), (255, 90, 40)][i])


def caja(img, txt, y, f, fg=NEGRO, bg=(255, 255, 255), rot=0):
    w = int(f.getlength(txt)) + 80; L = Image.new('RGBA', (w + 30, f.size + 70), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([10, 10, w + 10, f.size + 50], 18, fill=bg + (250,))
    d.text((50, 22), txt, font=f, fill=fg)
    L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(L, ((W - L.width) // 2, int(y)))


def subtitulo(img, t):
    i = max([k for k, w in enumerate(PAL) if w[1] <= t + 0.05] or [0])
    ini = i - (i % 3); grupo = PAL[ini:ini + 3]
    if t > PAL[-1][2] + 0.4:
        return
    d = ImageDraw.Draw(img); f = FB[80]
    txt = [w[0].replace('Jáguer', 'Jager') for w in grupo]
    anchos = [f.getlength(x + ' ') for x in txt]; x = (W - sum(anchos)) / 2; y = 1330
    for (w, s, e), a in zip([(x, g[1], g[2]) for x, g in zip(txt, grupo)], anchos):
        clave = any(c in w.lower() for c in ('cocodrilo', '236', 'pariente', 'cercano', 'dinosaurios', 'inventado', 'raro'))
        col = AMARILLO if (s <= t + 0.05 and clave) else (255, 255, 255)
        if s > t + 0.05:
            col = (255, 255, 255, 120)
        d.text((x, y), w, font=f, fill=col, stroke_width=8, stroke_fill=NEGRO); x += a


def frame(t):
    if t < 3.7:
        img = foto('cocodrilo', t / 3.7)
        caja(img, 'NO ES UN', 330, FB[110], fg=(255, 255, 255), bg=CORAL, rot=-2)
        caja(img, 'COCODRILO', 480, FB[110], fg=(255, 255, 255), bg=CORAL, rot=-2)
    elif t < 10.2:
        img = foto('argentina', (t - 3.7) / 6.5)
        caja(img, '236 MILLONES', 330, FB[96], bg=AMARILLO, rot=-2)
        caja(img, 'DE AÑOS', 480, FB[96], bg=AMARILLO, rot=2)
        caja(img, 'Argentina', 660, FC[84], fg=TINTA, bg=PAPEL, rot=-1)
    elif t < 18.9:
        img = foto('craneo', (t - 10.2) / 8.7)
        caja(img, 'EL PARIENTE', 300, FB[96], fg=(255, 255, 255), bg=TINTA, rot=-2)
        caja(img, 'MÁS CERCANO', 450, FB[96], fg=(255, 255, 255), bg=TINTA, rot=2)
        caja(img, 'de los dinosaurios', 630, FC[84], fg=TINTA, bg=PAPEL, rot=-1)
    elif t < 29.5:
        img = foto('fosil', (t - 18.9) / 10.6)
        L = Image.new('RGBA', (620, 430), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        d.rectangle([10, 10, 600, 410], fill=(255, 232, 92, 255)); d.rectangle([10, 10, 600, 60], fill=(245, 214, 60, 255))
        y = 90
        for ln in ['¿Quién inventó', 'las cosas de los', 'dinosaurios?']:
            d.text((40, y), ln, font=FC[84], fill=TINTA); y += 95
        L = L.rotate(4, expand=True, resample=Image.BICUBIC); img.alpha_composite(L, (W - L.width - 60, 260))
    else:
        img = papel()
        caja(img, 'LA RESPUESTA', 520, FB[96], fg=(255, 255, 255), bg=CORAL, rot=-2)
        caja(img, 'en el vídeo completo', 700, FC[84], fg=TINTA, bg=(255, 255, 255), rot=1.5)
        caja(img, 'Jager Explica', 900, FB[80], bg=AMARILLO, rot=-1)
    d = ImageDraw.Draw(img)
    d.text((W - 360, H - 120), 'imagen ilustrativa', font=FC[50], fill=(255, 255, 255), stroke_width=3, stroke_fill=NEGRO)
    subtitulo(img, t)
    return img.convert('RGB')


def portada():
    img = foto('cocodrilo', 0.3)
    caja(img, 'NO ES', 420, FB[130], fg=(255, 255, 255), bg=CORAL, rot=-3)
    caja(img, 'COCODRILO', 600, FB[130], fg=(255, 255, 255), bg=CORAL, rot=2)
    img.convert('RGB').save(os.path.join(VID, 'VERTICAL', 'portada_short_no_es_cocodrilo.jpg'), quality=92)


def render():
    a = os.path.join(SAL, 'gancho.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(VID, 'AUDIO', 'voz_1.mp3'), '-t', '29.45', '-af', 'afade=t=out:st=29.1:d=0.35', a], check=True)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', a, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '128k', '-af', 'apad', '-t', str(DUR), '-movflags', '+faststart',
                          os.path.join(SAL, 'lewisuchus_short.mp4')], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()


if __name__ == '__main__':
    portada(); render(); print('listo')
