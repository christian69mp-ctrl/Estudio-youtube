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
PAL = json.load(open(os.path.join(VID, 'AUDIO', 'palabras_short.json')))
DUR = 36.2
FOTOS = {k: os.path.join(VID, 'MATERIAL', 'fotos', v) for k, v in dict(despegue='px67646.jpg', mar='px2762111.jpg', noche='px2757781.jpg').items()}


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
        clave = any(c in w.lower() for c in ('nunca', 'cohete', 'nave', 'primera', 'destruido', 'seis', 'día', 'mosca', 'conseguirá', 'palillos'))
        col = AMARILLO if (s <= t + 0.05 and clave) else (255, 255, 255)
        if s > t + 0.05:
            col = (255, 255, 255, 120)
        d.text((x, y), w, font=f, fill=col, stroke_width=8, stroke_fill=NEGRO); x += a


def frame(t):
    if t < 6.5:   # gancho: despegue + texto grande
        img = foto('despegue', t / 6.5)
        k = ease(t / 0.3)
        caja(img, 'NUNCA LO HA', 300, FB[110], fg=(255, 255, 255), bg=CORAL, rot=-2)
        caja(img, 'CONSEGUIDO', 450, FB[110], fg=(255, 255, 255), bg=CORAL, rot=-2)
        if t > 2.4:
            caja(img, 'cohete + nave', 640, FC[84], fg=TINTA, bg=PAPEL, rot=2)
    elif t < 11.7:   # noviembre: la torre atrapa la nave
        img = papel(); d = ImageDraw.Draw(img); u = (t - 6.5) / 5.2
        torre(d, 330, 420, 1250, ease((u - 0.45) / 0.3))
        y = 160 + 380 * ease(u / 0.55)
        cohete(d, 640, y + 260, h=480, nave=True)
        if u < 0.55: llama(d, 640, y + 500, t)
        caja(img, 'NOVIEMBRE', 150, FB[80], bg=AMARILLO, rot=-2)
        if u > 0.75:
            caja(img, 'NAVE: SÍ', 1000, FB[96], fg=(255, 255, 255), bg=VERDE, rot=2)
    elif t < 15.8:   # el cohete cae al mar
        u = (t - 11.7) / 4.1
        img = foto('mar', u); d = ImageDraw.Draw(img)
        cohete(d, 540 + 120 * u, 300 + 700 * ease(u), h=420, w=86)
        if u > 0.6:
            r = 200 * (u - 0.6) / 0.4
            d.ellipse([660 - r, 1000 - r, 660 + r, 1000 + r], fill=(255, 140, 40, 200))
        caja(img, 'COHETE: NO', 1050, FB[96], fg=(255, 255, 255), bg=CORAL, rot=-2)
    elif t < 23.5:   # plan: el cohete vuelve a la torre en T+6:29
        img = papel(); d = ImageDraw.Draw(img); u = (t - 15.8) / 7.7
        torre(d, 330, 420, 1250, ease((u - 0.6) / 0.25))
        y = 120 + 470 * ease(u / 0.65)
        cohete(d, 640, y + 260, h=520)
        if u < 0.65: llama(d, 640, y + 520, t)
        caja(img, 'AHORA', 140, FB[80], bg=AMARILLO, rot=-2)
        if t > 20.7:
            caja(img, 'COHETE: ~6,5 MIN', 1000, FB[64], fg=(255, 255, 255), bg=TINTA, rot=1.5)
    elif t < 26.2:   # la nave, casi un día después
        img = foto('noche', (t - 23.5) / 2.7)
        caja(img, 'NAVE:', 380, FB[110], fg=(255, 255, 255), bg=TINTA, rot=-2)
        caja(img, 'CASI UN DÍA DESPUÉS', 560, FB[64], bg=AMARILLO, rot=2)
    elif t < 31.2:   # palillos y mosca
        img = papel(); d = ImageDraw.Draw(img); u = (t - 26.2) / 5.0
        a = math.radians(14 * (1 - ease((u - 0.4) / 0.3)))
        for s in (-1, 1):
            d.line([(140, 900 + s * 40), (140 + 760 * math.cos(a * s), 900 + s * 40 + 760 * math.sin(a * s) * 0.5)], fill=(160, 110, 60), width=26)
        fx = 860 - 40 * math.sin(u * 30) * (1 - ease((u - 0.4) / 0.3)); fy = 900 + 50 * math.cos(u * 23) * (1 - ease((u - 0.4) / 0.3))
        d.ellipse([fx - 22, fy - 14, fx + 22, fy + 14], fill=NEGRO)
        for s in (-1, 1):
            d.ellipse([fx - 10, fy + s * 14 - 18, fx + 26, fy + s * 14 + 4], outline=NEGRO, width=3)
        caja(img, 'COMO UNA MOSCA', 300, FB[80], bg=AMARILLO, rot=-2)
        caja(img, 'con palillos', 450, FC[84], fg=TINTA, bg=PAPEL, rot=2)
    else:   # pregunta final
        img = papel(); d = ImageDraw.Draw(img)
        torre(d, 330, 520, 1250, 1.0)
        cohete(d, 640, 820, h=480)
        caja(img, '¿LO CONSEGUIRÁ?', 220, FB[96], fg=(255, 255, 255), bg=CORAL, rot=-2)
        if t > 32.9:
            caja(img, 'resultado en Jager Explica', 1050, FC[70], fg=TINTA, bg=(255, 255, 255), rot=1.5)
    d = ImageDraw.Draw(img)
    d.text((W - 400, H - 120), 'esquema / ilustrativo', font=FC[50], fill=(255, 255, 255), stroke_width=3, stroke_fill=NEGRO)
    subtitulo(img, t)
    return img.convert('RGB')


def portada():
    img = foto('despegue', 0.3)
    caja(img, '¿ATRAPA', 420, FB[130], fg=(255, 255, 255), bg=CORAL, rot=-3)
    caja(img, 'LOS DOS?', 600, FB[130], fg=(255, 255, 255), bg=CORAL, rot=2)
    caja(img, 'cohete + nave', 820, FC[84], fg=TINTA, bg=PAPEL, rot=-1)
    img.convert('RGB').save(os.path.join(VID, 'VERTICAL', 'portada_short_atrapa_los_dos.jpg'), quality=92)


def render():
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', os.path.join(VID, 'AUDIO', 'short.mp3'), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '128k', '-af', 'apad', '-t', str(DUR), '-movflags', '+faststart',
                          os.path.join(SAL, 'starship16_short.mp4')], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'prueba':
        for s in sys.argv[2:]:
            frame(float(s)).save(os.path.join(SAL, f'p_{s}.jpg'), quality=80)
    else:
        portada(); render(); print('listo')
