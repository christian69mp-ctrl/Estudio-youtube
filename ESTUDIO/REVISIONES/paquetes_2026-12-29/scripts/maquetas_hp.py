"""Maquetas de miniatura · Historias Prohibidas · Helena Jubany (laboratorio de paquetes, 29/12/2026).
Todo generado aquí con PIL/numpy (0 créditos, sin IA, sin material de terceros): mesa, papel, punto del jersey, bolsa de pruebas,
nota manuscrita (Caveat/Reenie Beanie, OFL) y textos en EB Garamond ExtraBold (hueso + lacre, GUIA_ESTILO HP / ESTILO.md D-044).
Son MAQUETAS DE COMPOSICIÓN Y LECTURA: la imagen final la hace Christian (prompt de Gemini en el informe).
Sin caras, sin logos, sin nombres de investigados. Recreaciones rotuladas.
Uso: python3 maquetas_hp.py carpeta_salida"""
import sys, os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = '/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/'
G = lambda s: ImageFont.truetype(R + 'EBGaramond-ExtraBold.ttf', s)
E = lambda s: ImageFont.truetype(R + 'SpecialElite-Regular.ttf', s)
MANO = lambda s: ImageFont.truetype(R + 'ReenieBeanie-Regular.ttf', s)
CAV = lambda s: ImageFont.truetype(R + 'Caveat-Variable.ttf', s)
HUESO = (244, 236, 218); LACRE = (205, 32, 28); LACRE_O = (122, 30, 30)
S = 2; W, H = 1280 * S, 720 * S
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
rng = np.random.default_rng(7)


def ruido(w, h, esc, seed, oct=4):
    r = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); amp = 1; tot = 0
    for o in range(oct):
        s = max(2, int(esc / 2 ** o)); g = r.normal(0, 1, (h // s + 2, w // s + 2)).astype(np.float32)
        out += np.asarray(Image.fromarray(g).resize((w, h), Image.BICUBIC)) * amp; tot += amp; amp *= 0.5
    return out / tot


def mesa(seed=3, frio=True):
    """Mesa de madera oscura con luz de flexo desde arriba a la izquierda; sombras frías (noche)."""
    v = 0.5 + 0.22 * ruido(W, H, 90, seed, 3) + 0.28 * np.sin(np.linspace(0, 70, W)[None, :] + ruido(W, H, 400, seed + 1, 2) * 7) * 0.5
    a = np.stack([34 + 30 * v, 24 + 19 * v, 18 + 12 * v], -1)
    yy, xx = np.mgrid[0:H, 0:W]
    luz = np.exp(-(((xx - W * 0.32) / (W * 0.55)) ** 2 + ((yy - H * 0.40) / (H * 0.75)) ** 2))
    a = a * (0.35 + 1.25 * luz[..., None])
    if frio: a = a * (np.array([0.80, 0.92, 1.12]) * (1 - luz[..., None]) + np.array([1.10, 1.0, 0.86]) * luz[..., None])
    return a


def punto(w, h, seed=5, base=(226, 214, 190), cw=46, ch=34):
    """Punto de media (stockinette): columnas de uves gruesas con relieve, separación oscura, fibras y variación de tono."""
    im = Image.new('L', (w, h), 0); d = ImageDraw.Draw(im)
    r = np.random.default_rng(seed)
    for j in range(-1, h // ch + 2):
        for i in range(-1, w // cw + 2):
            x = i * cw + r.uniform(-1.5, 1.5); y = j * ch + r.uniform(-1.5, 1.5)
            g = int(r.uniform(215, 255))
            d.line([(x - cw * 0.40, y - ch * 0.15), (x - cw * 0.04, y + ch * 0.85)], fill=g, width=int(cw * 0.40))
            d.line([(x + cw * 0.40, y - ch * 0.15), (x + cw * 0.04, y + ch * 0.85)], fill=g, width=int(cw * 0.40))
    rel = np.asarray(im.filter(ImageFilter.GaussianBlur(2.6))).astype(np.float32) / 255
    gy, gx = np.gradient(rel)
    shade = np.clip(0.55 + rel * 0.55 - (gx * 0.8 + gy) * 5.0, 0.40, 1.15)
    fib = ruido(w, h, 5, seed, 2) * 0.07 + ruido(w, h, 220, seed + 1, 3) * 0.06
    a = np.array(base, np.float32)[None, None, :] * (shade + fib)[..., None]
    return np.clip(a, 0, 255)


def pegar_rgba(base, capa, xy, sombra=True, blur=22, off=(18, 26), opac=150):
    if sombra:
        sh = Image.new('RGBA', capa.size, (0, 0, 0, 0)); sh.paste((8, 6, 6, opac), (0, 0, *capa.size), capa.split()[3])
        sh = sh.filter(ImageFilter.GaussianBlur(blur)); base.alpha_composite(sh, (xy[0] + off[0], xy[1] + off[1]))
    base.alpha_composite(capa, xy)


def jersey_doblado(w, h, manga=True, seed=5):
    """Jersey crudo extendido (vista frontal, se reconoce por la silueta en T), cuello y puños canalé. RGBA."""
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    tex = Image.fromarray(punto(w, h, seed).astype(np.uint8))
    P = [(-0.30, -0.46), (-0.11, -0.50), (-0.05, -0.43), (0.05, -0.43), (0.11, -0.50), (0.30, -0.46), (0.62, -0.20), (0.74, 0.34),
         (0.57, 0.40), (0.46, 0.02), (0.42, 0.50), (-0.42, 0.50), (-0.46, 0.02), (-0.57, 0.40), (-0.74, 0.34), (-0.62, -0.20)]
    sx, sy, cx, cy = w * 0.66, h * 0.96, w * 0.5, h * 0.5
    pts = [(cx + x * sx, cy + y * sy) for x, y in P]
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).polygon(pts, fill=255); m = m.filter(ImageFilter.GaussianBlur(3))
    c.paste(tex, (0, 0), m)
    d = ImageDraw.Draw(c)
    # canalé: cuello, bajo y puños (rayas verticales más oscuras)
    for k in range(6):
        d.arc([cx - 0.12 * sx - 6 + k * 3, cy - 0.56 * sy + k * 4, cx + 0.12 * sx + 6 - k * 3, cy - 0.36 * sy - k * 2], 0, 180, fill=(150, 138, 114, 230), width=7)
    yb = cy + 0.50 * sy
    for x in np.arange(cx - 0.42 * sx + 10, cx + 0.42 * sx - 6, 15):
        d.line([(x, yb - 0.07 * sy), (x, yb - 4)], fill=(160, 147, 122, 200), width=6)
    # pliegues y volumen
    sh = Image.new('L', (w, h), 0); ds = ImageDraw.Draw(sh)
    ds.line([(cx - 0.46 * sx, cy - 0.05 * sy), (cx + 0.46 * sx, cy + 0.08 * sy)], fill=150, width=50)
    ds.line([(cx - 0.20 * sx, cy - 0.40 * sy), (cx - 0.28 * sx, cy + 0.48 * sy)], fill=110, width=40)
    ds.line([(cx + 0.47 * sx, cy - 0.15 * sy), (cx + 0.47 * sx, cy + 0.45 * sy)], fill=170, width=30)
    sh = sh.filter(ImageFilter.GaussianBlur(30))
    a = np.asarray(c).astype(np.float32); a[..., :3] *= (1 - np.asarray(sh)[..., None] / 255 * 0.5)
    return Image.fromarray(a.astype(np.uint8))


def bolsa(w, h, etiqueta='PRUEBA · DIC 2001'):
    """Bolsa de pruebas transparente: velo, brillos, costura, cierre con banda lacre y etiqueta impresa."""
    b = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=26, fill=(225, 232, 240, 38), outline=(235, 240, 245, 140), width=5)
    d.rectangle([0, 0, w, 64], fill=(LACRE_O[0], LACRE_O[1], LACRE_O[2], 235)); d.text((30, 32), 'EVIDENCIA · NO ABRIR', font=E(40), fill=HUESO + (235,), anchor='lm')
    br = Image.new('RGBA', (w, h), (0, 0, 0, 0)); db = ImageDraw.Draw(br)
    for x0, an, al in ((0.12, 70, 70), (0.55, 40, 55), (0.78, 22, 80)):
        db.polygon([(w * x0, h), (w * x0 + an, h), (w * x0 + an + h * 0.55, 0), (w * x0 + h * 0.55, 0)], fill=(255, 255, 255, al))
    br = br.filter(ImageFilter.GaussianBlur(14)); b.alpha_composite(br)
    lw, lh = int(w * 0.42), 150; lx, ly = int(w * 0.52), h - lh - 40
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=(238, 234, 224, 240), outline=(40, 40, 40, 255), width=3)
    d.text((lx + 20, ly + 20), 'EXP. ············', font=E(30), fill=(40, 40, 40, 255))
    d.text((lx + 20, ly + 78), etiqueta, font=E(46), fill=LACRE_O + (255,))
    return b


def circulo(d, cx, cy, r, w=12, ry=None):
    ry = ry if ry else r * 0.85
    pts = [(cx + r * 1.15 * math.cos(a) * (1 + 0.05 * math.sin(a * 3)), cy + ry * math.sin(a)) for a in np.linspace(-0.5, 2 * math.pi + 0.35, 80)]
    d.line(pts, fill=(0, 0, 0, 130), width=w * S + 8, joint='curve'); d.line(pts, fill=LACRE + (255,), width=w * S, joint='curve')


def texto_hp(d, lineas, x, y_base, ancho, rojas=(), alin='l', tam_max=200):
    """Todas las líneas al mismo cuerpo (el mayor que cabe en el ancho), de abajo arriba sobre la línea base."""
    s = tam_max * S
    while max(G(s).getlength(ln) for ln in lineas) > ancho and s > 40: s -= 4
    f = G(s); y = y_base
    for ln in reversed(lineas):
        xx = x if alin == 'l' else x + ancho - f.getlength(ln)
        for pal in ln.split(' '):
            col = LACRE if pal.strip('.,…¿?¡!:').upper() in rojas else HUESO
            d.text((xx, y), pal, font=f, fill=col, stroke_width=max(6, s // 16), stroke_fill=(0, 0, 0), anchor='ls')
            xx += f.getlength(pal + ' ')
        y -= int(s * 0.92)
    return y


def sello(d, txt='LA ESPAÑA MALDITA'):
    f = E(30 * S); w = f.getlength(txt) + 40 * S
    d.rectangle([28 * S, 26 * S, 28 * S + w, 78 * S], fill=LACRE + (235,)); d.text((48 * S, 52 * S), txt, font=f, fill=HUESO, anchor='lm')


def rotulo(d, txt='RECREACIÓN'):
    d.text((W - 24 * S, H - 18 * S), txt, font=E(18 * S), fill=(230, 222, 205, 200), anchor='rd')


def acabar(im, nombre):
    a = np.asarray(im.convert('RGB')).astype(np.float32) / 255
    yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= np.clip(1.12 - 0.5 * r ** 1.8, 0.3, 1)[..., None]
    a = np.clip((a - 0.5) * 1.12 + 0.5 + rng.normal(0, 0.012, a.shape), 0, 1)
    out = Image.fromarray((a * 255).astype(np.uint8)).resize((1280, 720), Image.LANCZOS)
    p = os.path.join(OUT, nombre); out.save(p, quality=93); print('ok', p); return p


def nota(w, h, lineas, giro=-4, seed=9):
    hoja = Image.new('RGBA', (w, h), (0, 0, 0, 0)); dh = ImageDraw.Draw(hoja)
    pap = np.clip(np.array([236, 228, 208], np.float32)[None, None] + ruido(w, h, 40, seed, 3)[..., None] * 7, 0, 255).astype(np.uint8)
    hoja.paste(Image.fromarray(pap), (0, 0)); dh = ImageDraw.Draw(hoja)
    dh.line([(0, h // 2), (w, h // 2 + 6)], fill=(196, 184, 160, 255), width=4)
    y = int(h * 0.16)
    for ln, tam in lineas:
        dh.text((int(w * 0.07), y), ln, font=CAV(tam), fill=(30, 32, 66, 255)); y += int(tam * 1.15)
    hoja = hoja.rotate(giro, Image.BICUBIC, expand=True)
    return hoja


# ---------- HP-1 · «La nota» + nombre ----------
def hp1():
    im = Image.fromarray(np.clip(mesa(4), 0, 255).astype(np.uint8)).convert('RGBA')
    # botella de cristal con bebida blanca, desenfocada al fondo derecha (RECREACIÓN, sin marca)
    bt = Image.new('RGBA', (W, H), (0, 0, 0, 0)); db = ImageDraw.Draw(bt)
    bx = int(W * 0.60)
    t, b_ = int(H * 0.10), int(H * 0.82)
    db.polygon([(bx + 118, t), (bx + 182, t), (bx + 186, t + 150), (bx + 290, t + 300), (bx + 290, b_), (bx + 10, b_), (bx + 10, t + 300), (bx + 114, t + 150)], fill=(236, 232, 220, 205))
    db.rectangle([bx + 112, t - 30, bx + 188, t + 10], fill=(120, 110, 96, 200))
    bt = bt.filter(ImageFilter.GaussianBlur(18)); im.alpha_composite(bt)
    n = nota(1300, 820, [('A la tercera', 165), ('te destaparemos', 140), ('el misterio', 140)], giro=-5)
    pegar_rgba(im, n, (int(W * 0.02), int(H * 0.14)))
    d = ImageDraw.Draw(im)
    circulo(d, 540, 425, 430, 13, ry=165)
    sello(d)
    texto_hp(d, ['HELENA', 'JUBANY'], int(W * 0.50), int(H * 0.93), int(W * 0.47), rojas=('JUBANY',), alin='r', tam_max=190)
    d.text((24 * S, H - 14 * S), 'RECREACIÓN · TEXTO LITERAL DE LA PRENSA', font=E(16 * S), fill=(230, 222, 205, 190), anchor='ld')
    return acabar(im, 'HP1_nota_HELENA_JUBANY.jpg')


# ---------- HP-2 · jersey en bolsa + «ADN: ¿BASTA?» (FICHA §17, ahora renderizada) ----------
def hp2(texto=('ADN:', '¿BASTA?'), rojas=('¿BASTA?', 'BASTA'), nombre='HP2_jersey_ADN_BASTA.jpg', etiqueta='PRUEBA · DIC 2001'):
    im = Image.fromarray(np.clip(mesa(6), 0, 255).astype(np.uint8)).convert('RGBA')
    j = jersey_doblado(int(W * 0.56), int(H * 0.80), manga=True)
    pegar_rgba(im, j, (int(W * 0.02), int(H * 0.12)))
    bg = bolsa(int(W * 0.46), int(H * 0.84), etiqueta)
    pegar_rgba(im, bg, (int(W * 0.015), int(H * 0.08)), sombra=False)
    d = ImageDraw.Draw(im)
    circulo(d, int(W * 0.25), int(H * 0.72), 150, 11)
    sello(d)
    texto_hp(d, list(texto), int(W * 0.55), int(H * 0.86), int(W * 0.42), rojas=rojas, alin='r', tam_max=210)
    rotulo(d, 'RECREACIÓN')
    return acabar(im, nombre)


# ---------- HP-3 · «¿TE BASTARÍA?» (pregunta al espectador, el cierre del vídeo) ----------
def hp3():
    im = Image.fromarray(np.clip(mesa(8), 0, 255).astype(np.uint8)).convert('RGBA')
    j = jersey_doblado(int(W * 0.44), int(H * 0.64), manga=False, seed=8)
    pegar_rgba(im, j, (int(W * 0.03), int(H * 0.20)))
    bg = bolsa(int(W * 0.40), int(H * 0.72))
    pegar_rgba(im, bg, (int(W * 0.02), int(H * 0.16)), sombra=False)
    # papeleta del jurado: dos casillas vacías SÍ / NO (sin nombres)
    pap = Image.new('RGBA', (760, 420), (238, 232, 218, 255)); dp = ImageDraw.Draw(pap)
    dp.rectangle([0, 0, 759, 419], outline=(40, 40, 40, 255), width=4)
    dp.text((380, 70), '¿BASTA ESTA PRUEBA?', font=E(46), fill=(40, 40, 40, 255), anchor='mm')
    for k, t in enumerate(('SÍ', 'NO')):
        x = 140 + k * 300; dp.rectangle([x, 160, x + 150, 310], outline=(30, 30, 30, 255), width=8); dp.text((x + 75, 365), t, font=G(60), fill=(30, 30, 30, 255), anchor='mm')
    pap = pap.rotate(6, Image.BICUBIC, expand=True)
    pegar_rgba(im, pap, (int(W * 0.30), int(H * 0.50)))
    d = ImageDraw.Draw(im)
    sello(d)
    texto_hp(d, ['¿TE', 'BASTARÍA?'], int(W * 0.52), int(H * 0.50), int(W * 0.46), rojas=('BASTARÍA?', 'BASTARÍA'), alin='r', tam_max=200)
    rotulo(d, 'RECREACIÓN')
    return acabar(im, 'HP3_papeleta_TE_BASTARIA.jpg')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    hp1(); hp2(); hp3()
