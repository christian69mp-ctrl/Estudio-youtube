"""Gráficos propios · BLOQUE 3 (pantallas, puerto y dinero; capítulos 1, 3 y 4) de Alcasec 2.
Criterios aprobados en los bloques 1-2: materia real, pantallas DENTRO de un monitor o móvil en penumbra, vidrio con volumen,
nada que imite documentos o sistemas reales, «RECREACIÓN» o «FICTICIO» visibles y hechos atribuidos con su fuente.
Uso: python3 graficos_b3.py  → MUESTRAS/B3_*.png
"""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import graficos_v2 as G
import graficos_b1 as B1
import graficos_b2 as B2
from graficos_v2 import S, W, H, F, FA, FI, FIB, FM, FMB, YEL, RED, ruido, luz_flexo, pegar_con_sombra, vineta, papel, brillo, icono, tarjeta_foto
from graficos_b1 import ease, titular, hormigon, salida
from graficos_b2 import mesa, fondo_foto, pantalla_real, sello_ejemplo

MONO = '/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf'


def pantalla_vacia(w=1400, h=760, titulo='SISTEMA · RECREACIÓN'):
    sw, sh = w * S, h * S; p = Image.new('RGBA', (sw, sh), (12, 14, 20, 255)); d = ImageDraw.Draw(p)
    d.rectangle([0, 0, sw, 70 * S], fill=(26, 30, 40, 255)); d.text((30 * S, 35 * S), titulo, font=F(FIB, 28), fill=(170, 180, 200, 255), anchor='lm')
    return p, d, sw, sh


# ------------------------------------------------------------------ 37 · chat en el móvil (recreación, sin texto inventado)
def chat(u):
    img = fondo_foto('CELDA_202987', 0.4, 0.22)
    w, h = 540 * S, 1020 * S; m = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=80 * S, fill=(14, 14, 18, 255), outline=(60, 62, 70, 255), width=3 * S)
    d.rounded_rectangle([24 * S, 24 * S, w - 24 * S, h - 24 * S], radius=60 * S, fill=(18, 22, 30, 255))
    d.text((w / 2, 110 * S), 'CHAT · RECREACIÓN', font=F(FIB, 30), fill=(150, 160, 180, 255), anchor='mm')
    r = np.random.default_rng(6); n = int(round(7 * ease(u / 0.85)))
    for k in range(max(1, n)):
        izq = k % 2 == 0; y = (170 + 112 * k) * S; bw_ = (220 + r.integers(0, 170)) * S
        x0 = 60 * S if izq else w - 60 * S - bw_
        d.rounded_rectangle([x0, y, x0 + bw_, y + 88 * S], radius=30 * S, fill=(44, 52, 68, 255) if izq else (40, 110, 80, 255))
        for j in range(2): d.rounded_rectangle([x0 + 24 * S, y + (24 + 26 * j) * S, x0 + bw_ - (40 + 50 * j) * S, y + (38 + 26 * j) * S], radius=7 * S, fill=(120, 130, 150, 255) if izq else (150, 210, 175, 255))
    m = m.filter(ImageFilter.GaussianBlur(0.6 * S))
    img.alpha_composite(brillo(m, 50, 0.5), (int(W / 2 - w / 2), int(H * 0.60 - h / 2)))
    pegar_con_sombra(img, m, (W / 2, H * 0.60), -6, off=(0, 30), blur=50, opac=0.8, contacto=False)
    return titular(img, 'CONVERSACIONES CON REDES DEL NARCO')


# ------------------------------------------------------------------ 38 / 125 · acceso a la intranet (genérica)
def login(u):
    p, d, sw, sh = pantalla_vacia(titulo='INTRANET · TERMINAL DE CONTENEDORES · RECREACIÓN')
    cx = sw / 2; d.rounded_rectangle([cx - 360 * S, 150 * S, cx + 360 * S, 650 * S], radius=24 * S, fill=(22, 28, 40, 255), outline=(60, 74, 100, 255), width=3 * S)
    d.text((cx, 220 * S), 'ACCESO', font=F(FA, 64), fill=(255, 255, 255, 255), anchor='mm')
    for k, (lab, val) in enumerate([('USUARIO', '••••••••'), ('CONTRASEÑA', '•' * int(1 + 11 * ease(u / 0.7)))]):
        y = (300 + 130 * k) * S; d.text((cx - 300 * S, y), lab, font=F(FIB, 24), fill=(140, 150, 170, 255), anchor='lm')
        d.rounded_rectangle([cx - 300 * S, y + 24 * S, cx + 300 * S, y + 84 * S], radius=10 * S, fill=(12, 14, 20, 255), outline=(70, 84, 110, 255), width=2 * S)
        d.text((cx - 280 * S, y + 54 * S), val, font=F(MONO, 30), fill=(220, 230, 245, 255), anchor='lm')
    ok = u > 0.75
    d.rounded_rectangle([cx - 300 * S, 570 * S, cx + 300 * S, 630 * S], radius=10 * S, fill=(40, 150, 80, 255) if ok else (60, 74, 100, 255))
    d.text((cx, 600 * S), 'ACCESO CONCEDIDO' if ok else 'ENTRAR', font=F(FIB, 30), fill=(255, 255, 255, 255), anchor='mm')
    return titular(pantalla_real(p, (int(cx + 200 * S), int(600 * S))), 'ACCESO A LA INTRANET DE UN PUERTO')


# ------------------------------------------------------------------ 129 / 144 · tabla de la terminal: cambia una fila
def tabla(u, titulo='MOVÍA LA INFORMACIÓN'):
    p, d, sw, sh = pantalla_vacia(titulo='GESTIÓN DE CONTENEDORES · RECREACIÓN')
    cols = [('CONTENEDOR', 40), ('MERCANCÍA', 420), ('PUERTA', 760), ('HORA', 920), ('CONDUCTOR', 1080)]
    for n, x in cols: d.text((x * S, 110 * S), n, font=F(FIB, 24), fill=(140, 150, 170, 255), anchor='lm')
    filas = [('XXXU 000001 0', 'Fruta', 'B3', '06:40', 'Conductor A'), ('XXXU 000002 0', 'Textil', 'A1', '07:15', 'Conductor B'), ('XXXU 000003 0', 'Plátanos', 'C2', '08:05', 'Conductor C'),
             ('XXXU 000004 0', 'Maquinaria', 'B1', '08:30', 'Conductor D'), ('XXXU 000005 0', 'Café', 'A3', '09:10', 'Conductor E')]
    cambio = ease((u - 0.4) / 0.4)
    for k, f in enumerate(filas):
        y = (170 + 100 * k) * S; sel = k == 2
        d.rectangle([20 * S, y - 40 * S, sw - 20 * S, y + 40 * S], fill=(60, 40, 20, 255) if sel and cambio > 0 else ((20, 24, 34, 255) if k % 2 else (16, 19, 27, 255)))
        for j, ((n, x), v) in enumerate(zip(cols, f)):
            col = (230, 236, 245, 255)
            if sel and j == 4 and cambio > 0:
                v = 'Conductor A' if cambio < 0.5 else 'Conductor X'; col = YEL + (255,)
            d.text((x * S, y), v, font=F(MONO, 28), fill=col, anchor='lm')
    return titular(pantalla_real(p, (int(1150 * S), int(380 * S))), titulo)


# ------------------------------------------------------------------ 126 · ficha de recogida (ficticia): cambia el conductor
def ficha_recogida(u):
    img = mesa(53); pw, ph = 1150 * S, 720 * S; p = papel(pw, ph, (244, 242, 234), 95); d = ImageDraw.Draw(p)
    d.rectangle([0, 0, pw, 96 * S], fill=(44, 48, 58, 255)); d.text((40 * S, 48 * S), 'ORDEN DE RECOGIDA · EJEMPLO', font=F(FIB, 36), fill=(255, 255, 255, 255), anchor='lm')
    filas = [('CONTENEDOR', 'XXXU 000003 0'), ('MERCANCÍA', 'legal (ejemplo)'), ('TERMINAL', 'Puerto español'), ('CONDUCTOR', 'Conductor A')]
    for k, (a, b) in enumerate(filas):
        y = (170 + 110 * k) * S; d.text((50 * S, y), a, font=F(FIB, 26), fill=(110, 110, 116, 255), anchor='lm'); d.text((360 * S, y), b, font=F(FM, 40), fill=(24, 24, 28, 255), anchor='lm')
        d.line([(50 * S, y + 44 * S), (pw - 50 * S, y + 44 * S)], fill=(200, 200, 205, 255), width=2 * S)
    t = ease((u - 0.3) / 0.4)
    if t > 0:
        y = (170 + 330) * S; x0 = 360 * S; x1 = x0 + d.textlength('Conductor A', font=F(FM, 40))
        d.line([(x0 - 6 * S, y), (x0 + (x1 - x0 + 12 * S) * t, y - 4 * S)], fill=(205, 25, 25, 255), width=7 * S)
        if t > 0.9: d.text((x1 + 40 * S, y - 6 * S), 'Conductor X', font=F(FMB, 40), fill=(205, 25, 25, 255), anchor='lm')
    pegar_con_sombra(img, p, (W / 2, H * 0.57), -2, off=(24, 36), blur=40, opac=0.75)
    st = sello_ejemplo(None, 0, 0, 'FICTICIO', -8, tam=60); img.alpha_composite(st, (int(W * 0.72 - st.width / 2), int(H * 0.86 - st.height / 2)))
    img = titular(img, 'CAMBIAR AL CONDUCTOR')
    ImageDraw.Draw(img).text((W / 2, 178 * S), 'según la investigación citada por EFE', font=F(FIB, 30), fill=YEL + (255,), anchor='mm')
    return img


# ------------------------------------------------------------------ 118 · rejilla cenital de contenedores: ¿cuál miran?
def rejilla(u):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    suelo = hormigon(H, W, 161, (70, 72, 76)) * 0.7 * luz_flexo(H, W, W * 0.5, H * 0.5, W * 0.6, 0.5, 1.1)[..., None]
    img = Image.fromarray(suelo.clip(0, 255).astype(np.uint8)).convert('RGBA')
    r = np.random.default_rng(8); paleta = [(150, 50, 40), (40, 80, 130), (60, 110, 70), (170, 120, 40), (110, 110, 116), (120, 60, 90)]
    cw, ch = 170 * S, 64 * S; filas, cols = 14, 10; sel = (6, 4); t = ease((u - 0.5) / 0.4)
    for f in range(filas):
        for c in range(cols):
            if r.random() < 0.08: continue
            x0 = W / 2 + (c - cols / 2) * (cw + 22 * S) + (40 * S if f % 2 else 0); y0 = H * 0.16 + f * (ch + 14 * S)
            col = paleta[r.integers(0, len(paleta))]
            if (f, c) == sel: col = (196, 60, 46)
            cont = Image.new('RGBA', (int(cw), int(ch)), col + (255,)); dc = ImageDraw.Draw(cont)
            for k in range(1, 14): dc.line([(cw * k / 14, 0), (cw * k / 14, ch)], fill=tuple(int(v * 0.8) for v in col) + (255,), width=2 * S)
            if (f, c) != sel and t > 0: cont = Image.fromarray((np.asarray(cont, np.float32) * np.array([1 - 0.62 * t] * 3 + [1])).astype(np.uint8))
            pegar_con_sombra(img, cont, (x0, y0), 0, off=(8, 10), blur=8, opac=0.6, contacto=False)
            if (f, c) == sel and t > 0:
                halo = Image.new('RGBA', (int(cw + 120 * S), int(ch + 120 * S)), (0, 0, 0, 0)); ImageDraw.Draw(halo).rectangle([60 * S, 60 * S, 60 * S + cw, 60 * S + ch], outline=(255, 204, 0, 255), width=8 * S)
                img.alpha_composite(brillo(halo, 18, 2.4 * t), (int(x0 - cw / 2 - 60 * S), int(y0 - ch / 2 - 60 * S))); img.alpha_composite(halo, (int(x0 - cw / 2 - 60 * S), int(y0 - ch / 2 - 60 * S)))
    return titular(vineta(img, 1.0), '¿CUÁL VAN A MIRAR?')


# ------------------------------------------------------------------ 132 · arco de control: el contenedor pasa y la luz sigue verde
def tubo(w, h, horizontal=False):
    """Perfil metálico con sombreado cilíndrico."""
    n = h if horizontal else w; g = np.linspace(-1, 1, n); prof = (0.35 + 0.65 * np.sqrt(np.clip(1 - g ** 2, 0, 1))) ** 1.2
    col = np.array([150, 156, 168], np.float32)
    arr = (col[None, :] * prof[:, None]) if horizontal else (col[None, :] * prof[:, None])
    if horizontal: a = np.repeat(arr[:, None, :], w, 1)
    else: a = np.repeat(arr[None, :, :], h, 0)
    return Image.fromarray(np.dstack([a.clip(0, 255), np.full(a.shape[:2], 255)]).astype(np.uint8), 'RGBA')


def arco(u):
    img = fondo_foto('PUERTO_N_380829', 0.5, 0.30)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); hz = H * 0.80
    suelo = hormigon(H, W, 171, (60, 62, 66)) * 0.6
    a = np.asarray(img.convert('RGB'), np.float32); a[y > hz] = suelo[y > hz]; img = Image.fromarray(a.astype(np.uint8)).convert('RGBA')
    gx = W * 0.56; pw_ = int(60 * S)
    post_l = tubo(pw_, int(H * 0.56)); post_r = tubo(pw_, int(H * 0.56)); viga = tubo(int(800 * S), int(70 * S), True)
    pegar_con_sombra(img, post_l, (gx - 360 * S, H * 0.52), 0, off=(10, 0), blur=16, opac=0.6, contacto=False)
    # contenedor con nervaduras y canto superior iluminado, pasando por el arco
    cx = W * (0.05 + 0.9 * ease(u)); cw, ch = int(860 * S), int(320 * S)
    cont = Image.new('RGBA', (cw, ch), (150, 48, 38, 255)); dc = ImageDraw.Draw(cont)
    for k in range(1, 26): dc.line([(cw * k / 26, 0), (cw * k / 26, ch)], fill=(112, 36, 28, 255) if k % 2 else (168, 56, 44, 255), width=6 * S)
    dc.rectangle([0, 0, cw, 14 * S], fill=(190, 80, 64, 255)); dc.rectangle([0, ch - 16 * S, cw, ch], fill=(80, 24, 20, 255))
    dc.text((40 * S, 60 * S), 'XXXU 000003 0', font=F(FIB, 40), fill=(240, 236, 226, 230), anchor='lm')
    pegar_con_sombra(img, cont, (cx, hz - ch / 2), 0, off=(0, 14), blur=20, opac=0.75, contacto=False)
    refl = cont.transpose(Image.FLIP_TOP_BOTTOM); ra = np.asarray(refl, np.float32); ra[..., 3] *= np.linspace(0.35, 0, ch)[:, None]; ra[..., :3] *= 0.5
    img.alpha_composite(Image.fromarray(ra.astype(np.uint8)).filter(ImageFilter.GaussianBlur(4 * S)), (int(cx - cw / 2), int(hz)))
    pegar_con_sombra(img, post_r, (gx + 360 * S, H * 0.52), 0, off=(10, 0), blur=16, opac=0.6, contacto=False)
    pegar_con_sombra(img, viga, (gx, H * 0.25), 0, off=(0, 12), blur=16, opac=0.6, contacto=False)
    luz = Image.new('RGBA', img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(luz)
    dl.ellipse([gx - 30 * S, H * 0.25 + 30 * S, gx + 30 * S, H * 0.25 + 90 * S], fill=(40, 230, 90, 255))
    cono = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(cono).polygon([(gx - 30 * S, H * 0.25 + 70 * S), (gx + 30 * S, H * 0.25 + 70 * S), (gx + 300 * S, hz), (gx - 300 * S, hz)], fill=(40, 230, 90, 34))
    img.alpha_composite(cono.filter(ImageFilter.GaussianBlur(20 * S))); img.alpha_composite(brillo(luz, 22, 1.8)); img.alpha_composite(luz)
    return titular(img, 'PASAR SIN LLAMAR LA ATENCIÓN')


# ------------------------------------------------------------------ 20 / 95 · escáner de control: la hoja pasa y no salta nada
def escaner(u, objeto='hoja'):
    p, d, sw, sh = pantalla_vacia(titulo='ESCÁNER DE CONTROL · RECREACIÓN')
    d.rectangle([40 * S, 100 * S, sw - 40 * S, sh - 40 * S], fill=(8, 22, 34, 255))
    for k in range(0, int(sw), int(60 * S)): d.line([(k, 100 * S), (k, sh - 40 * S)], fill=(20, 50, 70, 255), width=1 * S)
    ox = 80 * S + (sw - 560 * S) * ease(u)
    if objeto == 'hoja':
        d.rectangle([ox, 240 * S, ox + 360 * S, 600 * S], outline=(120, 220, 255, 255), width=4 * S)
        for k in range(8): d.line([(ox + 30 * S, (280 + 38 * k) * S), (ox + 330 * S, (280 + 38 * k) * S)], fill=(80, 160, 200, 200), width=3 * S)
    else:
        d.rectangle([ox, 220 * S, ox + 420 * S, 620 * S], outline=(120, 220, 255, 255), width=4 * S); d.line([(ox, 320 * S), (ox + 420 * S, 320 * S)], fill=(120, 220, 255, 255), width=4 * S)
    d.rounded_rectangle([sw - 420 * S, 120 * S, sw - 60 * S, 190 * S], radius=10 * S, fill=(30, 140, 70, 255)); d.text((sw - 240 * S, 155 * S), 'SIN ALERTAS', font=F(FIB, 30), fill=(255, 255, 255, 255), anchor='mm')
    return titular(pantalla_real(p), 'MUY DIFÍCIL DE DETECTAR' if objeto == 'hoja' else 'TODO SE MIRA DOS VECES')


# ------------------------------------------------------------------ 152 / 158 · efectivo → cripto → «sin preguntas»
def flujo_cripto(u):
    img = fondo_foto('BILLETES_3816', 0.5, 0.22)
    fotos = [G.fotograma('BILLETES_133501', 0.5), G.fotograma('CRIPTO_34616', 0.5)]
    xs = [W * 0.25, W * 0.75]; cy = H * 0.50; tw, th = 520 * S, 360 * S
    fl = Image.new('RGBA', img.size, (0, 0, 0, 0)); df = ImageDraw.Draw(fl)
    x0, x1 = xs[0] + tw / 2 + 20 * S, xs[1] - tw / 2 - 20 * S
    for k in range(int((x1 - x0) / (34 * S))): xx = x0 + k * 34 * S; df.line([(xx, cy), (xx + 16 * S, cy)], fill=(255, 214, 40, 255), width=8 * S)
    px = x0 + (x1 - x0) * ease(u / 0.8); df.ellipse([px - 18 * S, cy - 18 * S, px + 18 * S, cy + 18 * S], fill=(255, 246, 200, 255))
    img.alpha_composite(brillo(fl, 22, 1.8)); img.alpha_composite(fl)
    com = Image.new('RGBA', (int(300 * S), int(110 * S)), (0, 0, 0, 0)); dc = ImageDraw.Draw(com)
    dc.rounded_rectangle([0, 0, com.width - 1, com.height - 1], radius=20 * S, fill=(20, 26, 40, 230), outline=(255, 204, 0, 255), width=4 * S); dc.text((com.width / 2, com.height / 2), 'COMISIÓN', font=F(FA, 50), fill=YEL + (255,), anchor='mm')
    pegar_con_sombra(img, com, (W / 2, cy - 120 * S), 0, off=(0, 14), blur=20, opac=0.7, contacto=False)
    for k, (x, f, tit, sub) in enumerate(zip(xs, fotos, ['EFECTIVO', 'CRIPTOMONEDAS'], ['de actividades delictivas', 'se mueven sin preguntas'])):
        t = tarjeta_foto(f, tw, th, (255, 204, 0, 255) if k == 1 else (200, 220, 255, 140), k); pegar_con_sombra(img, t, (x, cy), 0, off=(0, 34), blur=44, opac=0.8, contacto=False)
        d = ImageDraw.Draw(img); d.text((x, cy + th / 2 + 72 * S), tit, font=F(FA, 70), fill=YEL + (255,) if k == 1 else (255, 255, 255, 255), anchor='mm')
        d.text((x, cy + th / 2 + 128 * S), sub, font=F(FI, 30), fill=(190, 205, 225, 255), anchor='mm')
    img = titular(img, 'TAMBIÉN CAMBIABA DINERO')
    ImageDraw.Draw(img).text((W / 2, 178 * S), 'según lo publicado', font=F(FIB, 30), fill=YEL + (255,), anchor='mm')
    return img


# ------------------------------------------------------------------ 161 · lo hallado en los registros (ficha del canal en el corcho)
def lista_registros(u):
    base = G.textura_corcho2(H, W) * luz_flexo(H, W, W * 0.5, H * 0.45, W * 0.55, 0.30, 1.22)[..., None] * np.array([1.0, 0.95, 0.86])
    img = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA')
    fw, fh = 1150 * S, 780 * S; fi = papel(fw, fh, (244, 238, 222), 66, 0.03); d = ImageDraw.Draw(fi)
    for k in range(16): d.line([(0, (200 + 36 * k) * S), (fw, (200 + 36 * k) * S)], fill=(150, 175, 210, 110), width=2 * S)
    d.rectangle([0, 0, fw, 118 * S], fill=(26, 26, 30, 255)); d.text((40 * S, 60 * S), 'LO QUE HALLARON EN LOS REGISTROS', font=F(FA, 58), fill=(255, 255, 255, 255), anchor='lm')
    d.text((40 * S, 160 * S), 'según lo publicado · Infobae, 05/12/2026', font=F(FIB, 28), fill=(120, 40, 40, 255), anchor='lm')
    items = ['Más de 3,5 kg de hachís', 'MDMA', 'Máquinas de envasado', 'Criptoactivos', 'Un coche de alta gama', 'Placas con emblemas policiales']
    n = int(round(len(items) * ease(u / 0.85)))
    for k, it in enumerate(items[:max(1, n)]):
        y = (232 + 88 * k) * S; d.rectangle([50 * S, y - 22 * S, 94 * S, y + 22 * S], outline=(40, 40, 44, 255), width=4 * S)
        d.line([(56 * S, y), (70 * S, y + 16 * S), (100 * S, y - 26 * S)], fill=(200, 25, 25, 255), width=7 * S)
        d.text((130 * S, y), it, font=F(FMB, 40), fill=(24, 24, 28, 255), anchor='lm')
    pegar_con_sombra(img, fi, (W / 2, H * 0.56), -1.5, off=(22, 34), blur=34, opac=0.75)
    for p_ in [(W / 2 - 520 * S, H * 0.56 - 372 * S), (W / 2 + 520 * S, H * 0.56 - 388 * S)]:
        pegar_con_sombra(img, G.chincheta((200, 30, 30)), p_, 0, off=(6, 10), blur=6, opac=0.7, contacto=False)
    return titular(vineta(img, 1.0), 'NO PARECE COSA DE UN CHAVAL CON UN PORTÁTIL', size=80)




# ================================================================== v2 tras revisión (rejilla con clip aéreo real, escáner de rayos X en falso color)
def fotograma_t(clip, t):
    import subprocess, io
    f = os.path.join(G.CLIPS, clip + '.mp4')
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', f, '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True)
    return Image.open(io.BytesIO(r.stdout)).convert('RGB')


def rejilla(u):
    """Plano aéreo REAL de una terminal (CONT_CERCA_23544, tramo de 6 a 12 s, sin marcas legibles): la cámara baja hacia un contenedor
    mientras el resto se apaga y el elegido queda con halo amarillo."""
    fr = fotograma_t('CONT_CERCA_23544', 6 + 5 * ease(u)).resize((W, H), Image.LANCZOS)
    tx, ty = W * 0.25, H * 0.70  # contenedor elegido, en el patio
    z = 1 + 0.55 * ease(u / 0.9)
    w2, h2 = W / z, H / z; cx = W / 2 + (tx - W / 2) * min(1, ease(u / 0.9) * 1.2); cy = H / 2 + (ty - H / 2) * min(1, ease(u / 0.9) * 1.2)
    cx = min(max(cx, w2 / 2), W - w2 / 2); cy = min(max(cy, h2 / 2), H - h2 / 2)
    img = fr.crop((int(cx - w2 / 2), int(cy - h2 / 2), int(cx + w2 / 2), int(cy + h2 / 2))).resize((W, H), Image.LANCZOS).convert('RGBA')
    px, py = (tx - (cx - w2 / 2)) * z, (ty - (cy - h2 / 2)) * z
    t = ease((u - 0.45) / 0.45)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); d2 = ((x - px) / (140 * S)) ** 2 + ((y - py) / (110 * S)) ** 2
    a = np.asarray(img.convert('RGB'), np.float32) * (1 - 0.72 * t * (1 - np.exp(-d2)))[..., None]
    a = a * np.array([0.85, 0.92, 1.08]); img = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA')
    if t > 0:
        hw, hh = 46 * S * z / 1.5, 22 * S * z / 1.5
        halo = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(halo).rectangle([px - hw, py - hh, px + hw, py + hh], outline=(255, 204, 0, int(255 * t)), width=6 * S)
        img.alpha_composite(brillo(halo, 16, 2.2)); img.alpha_composite(halo)
    return titular(img, '¿CUÁL VAN A MIRAR?')


def _rx_objeto(d, tipo, x, y, s_):
    if tipo == 'botella':
        d.rounded_rectangle([x, y + 40 * s_, x + 70 * s_, y + 220 * s_], radius=20 * s_, fill=(40, 140, 255, 200)); d.rectangle([x + 22 * s_, y, x + 48 * s_, y + 46 * s_], fill=(40, 140, 255, 200))
        d.rounded_rectangle([x + 12 * s_, y + 90 * s_, x + 58 * s_, y + 210 * s_], radius=14 * s_, fill=(120, 200, 255, 160))  # líquido (más denso)
    if tipo == 'libro':
        d.rectangle([x, y, x + 220 * s_, y + 150 * s_], fill=(255, 150, 40, 180))
        for k in range(6): d.line([(x + 10 * s_, y + (20 + 22 * k) * s_), (x + 210 * s_, y + (20 + 22 * k) * s_)], fill=(255, 190, 90, 220), width=int(3 * s_))
    if tipo == 'cable':
        pts = [(x + 30 * s_ * k, y + 40 * s_ * math.sin(k * 0.9)) for k in range(9)]; d.line(pts, fill=(60, 220, 120, 230), width=int(7 * s_), joint='curve')
    if tipo == 'ropa':
        d.polygon([(x, y), (x + 260 * s_, y + 20 * s_), (x + 240 * s_, y + 140 * s_), (x + 20 * s_, y + 120 * s_)], fill=(255, 170, 60, 90))
    if tipo == 'folios':
        for k in range(9):
            d.rectangle([x + 9 * k * s_, y + 7 * k * s_, x + (320 + 9 * k) * s_, y + (220 + 7 * k) * s_], outline=(255, 170, 70, 170), width=int(3 * s_), fill=(255, 150, 40, 22))
        for k in range(10): d.line([(x + 110 * s_, y + (90 + 14 * k) * s_), (x + 380 * s_, y + (90 + 14 * k) * s_)], fill=(255, 190, 110, 90), width=int(2 * s_))
        d.rectangle([x + 300 * s_, y + 40 * s_, x + 330 * s_, y + 70 * s_], fill=(60, 150, 255, 200))  # grapa metálica


def escaner(u, objeto='hoja'):
    """Monitor de un escáner de rayos X de paquetería (recreación): imagen en falso color con siluetas dentro del bulto,
    barrido de la cinta y «SIN ALERTAS»."""
    p, d, sw, sh = pantalla_vacia(titulo='ESCÁNER DE RAYOS X · RECREACIÓN')
    d.rectangle([30 * S, 90 * S, sw - 30 * S, sh - 30 * S], fill=(6, 14, 30, 255))
    capa = Image.new('RGBA', (sw, sh), (0, 0, 0, 0)); dc = ImageDraw.Draw(capa)
    for k in range(int(sw / (90 * S)) + 2):  # rodillos de la cinta
        xr = ((k * 90 * S - u * 600 * S) % (sw + 90 * S)) - 45 * S; dc.line([(xr, sh - 120 * S), (xr + 40 * S, sh - 120 * S)], fill=(60, 90, 130, 160), width=6 * S)
    ox = 60 * S + (sw - 1180 * S) * ease(u); k_ = 1.65 * S
    if objeto == 'hoja':
        dc.rectangle([ox, 130 * S, ox + 1060 * S, 600 * S], outline=(120, 200, 255, 150), width=3 * S, fill=(40, 90, 160, 45))
        _rx_objeto(dc, 'folios', ox + 180 * S, 170 * S, k_)
    else:
        dc.rounded_rectangle([ox, 120 * S, ox + 1100 * S, 610 * S], radius=14 * S, outline=(120, 200, 255, 170), width=4 * S, fill=(30, 70, 140, 55))
        _rx_objeto(dc, 'ropa', ox + 40 * S, 150 * S, k_); _rx_objeto(dc, 'libro', ox + 470 * S, 330 * S, k_ * 0.9)
        _rx_objeto(dc, 'botella', ox + 900 * S, 180 * S, k_); _rx_objeto(dc, 'cable', ox + 60 * S, 470 * S, k_)
    # textura de detector: grano fino
    gr = (np.random.default_rng(3).random((sh, sw)) * 26).astype(np.uint8)
    capa.alpha_composite(Image.fromarray(np.dstack([gr, gr, gr, (gr * 0.6).astype(np.uint8)]), 'RGBA'))
    capa = capa.filter(ImageFilter.GaussianBlur(1.4 * S)); p.alpha_composite(brillo(capa, 6, 0.7)); p.alpha_composite(capa)
    d = ImageDraw.Draw(p); bx = 30 * S + (sw - 60 * S) * ((u * 1.6) % 1)
    d.line([(bx, 90 * S), (bx, sh - 30 * S)], fill=(120, 255, 200, 150), width=3 * S)  # barrido
    d.rounded_rectangle([sw - 420 * S, 110 * S, sw - 60 * S, 180 * S], radius=10 * S, fill=(30, 140, 70, 255)); d.text((sw - 240 * S, 145 * S), 'SIN ALERTAS', font=F(FIB, 30), fill=(255, 255, 255, 255), anchor='mm')
    d.text((60 * S, sh - 60 * S), 'ORGÁNICO', font=F(FIB, 22), fill=(255, 160, 60, 255), anchor='lm'); d.text((240 * S, sh - 60 * S), 'INORGÁNICO', font=F(FIB, 22), fill=(60, 220, 120, 255), anchor='lm')
    d.text((450 * S, sh - 60 * S), 'METAL', font=F(FIB, 22), fill=(60, 150, 255, 255), anchor='lm')
    im = pantalla_real(p)
    z = 1.32; cx, cy = W * 0.53, H * 0.54; w2, h2 = W / z, H / z  # cámara más cerca del monitor
    im = im.crop((int(cx - w2 / 2), int(cy - h2 / 2), int(cx + w2 / 2), int(cy + h2 / 2))).resize((W, H), Image.LANCZOS)
    return titular(im, 'MUY DIFÍCIL DE DETECTAR' if objeto == 'hoja' else 'TODO SE MIRA DOS VECES')




def camion(cw):
    """Camión con chasis y contenedor genérico, de perfil (sin marcas). Devuelve RGBA."""
    L, Hh = int(cw), int(cw * 0.36); im = Image.new('RGBA', (L, Hh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cab_w = int(L * 0.20); cont_x0 = int(L * 0.24); cont_y0 = int(Hh * 0.08); cont_y1 = int(Hh * 0.70)
    # contenedor con nervaduras
    d.rectangle([cont_x0, cont_y0, L - 6, cont_y1], fill=(150, 48, 38, 255))
    for k in range(1, 30):
        xx = cont_x0 + (L - 6 - cont_x0) * k / 30; d.line([(xx, cont_y0), (xx, cont_y1)], fill=(112, 36, 28, 255) if k % 2 else (170, 58, 46, 255), width=max(2, int(L / 260)))
    d.rectangle([cont_x0, cont_y0, L - 6, cont_y0 + int(Hh * 0.025)], fill=(195, 86, 70, 255)); d.rectangle([cont_x0, cont_y1 - int(Hh * 0.03), L - 6, cont_y1], fill=(80, 24, 20, 255))
    for cx_ in (cont_x0, L - 6):
        d.rectangle([cx_ - 8, cont_y0, cx_ + 8, cont_y0 + 16], fill=(70, 70, 74, 255)); d.rectangle([cx_ - 8, cont_y1 - 16, cx_ + 8, cont_y1], fill=(70, 70, 74, 255))
    d.text((cont_x0 + 30, cont_y0 + int(Hh * 0.12)), 'XXXU 000003 0', font=F(FIB, int(L / 40 / S) + 1), fill=(240, 236, 226, 230), anchor='lm')
    # chasis
    d.rectangle([int(L * 0.16), cont_y1, L - 20, cont_y1 + int(Hh * 0.06)], fill=(40, 40, 44, 255))
    # cabina
    cy0 = int(Hh * 0.22); d.rounded_rectangle([10, cy0, cab_w, int(Hh * 0.80)], radius=int(L * 0.015), fill=(210, 212, 216, 255))
    d.polygon([(28, cy0 + 20), (cab_w - 40, cy0 + 20), (cab_w - 40, int(Hh * 0.46)), (20, int(Hh * 0.46))], fill=(60, 80, 100, 255))  # ventanilla
    d.rectangle([4, int(Hh * 0.62), 30, int(Hh * 0.68)], fill=(255, 220, 140, 255))  # faro
    # ruedas
    r = int(Hh * 0.13); yW = int(Hh * 0.82)
    for xw in (int(L * 0.10), int(L * 0.30), int(L * 0.75), int(L * 0.84), int(L * 0.93)):
        d.ellipse([xw - r, yW - r, xw + r, yW + r], fill=(18, 18, 20, 255)); d.ellipse([xw - r * 0.45, yW - r * 0.45, xw + r * 0.45, yW + r * 0.45], fill=(120, 122, 128, 255))
    return im


def arco(u):
    """Control de salida de una terminal de noche (recreación por código): asfalto con marcas, farolas, garita, pórtico con luz verde
    y el camión con el contenedor ENTERO que lo cruza sin que salte nada."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); hz = H * 0.46
    cielo = np.stack([8 + 10 * (y / H), 11 + 12 * (y / H), 20 + 18 * (y / H)], -1)
    asf = hormigon(H, W, 181, (46, 47, 50)) * (0.35 + 0.65 * ((y - hz) / (H - hz)).clip(0, 1))[..., None]
    img = Image.fromarray(np.where((y > hz)[..., None], asf, cielo).clip(0, 255).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(img)
    # skyline de grúas y luces lejanas
    for k in range(9):
        gx_ = W * (0.05 + 0.11 * k); d.line([(gx_, hz), (gx_, hz - 150 * S)], fill=(40, 44, 52, 255), width=6 * S); d.line([(gx_ - 70 * S, hz - 150 * S), (gx_ + 110 * S, hz - 150 * S)], fill=(40, 44, 52, 255), width=6 * S)
        d.ellipse([gx_ + 100 * S, hz - 158 * S, gx_ + 112 * S, hz - 146 * S], fill=(255, 80, 60, 255))
    # marcas viales en perspectiva
    for k in range(-1, 12):
        t0, t1 = k / 11, (k + 0.45) / 11
        if t1 <= 0: continue
        ya, yb = hz + (H - hz) * max(t0, 0) ** 1.6, hz + (H - hz) * t1 ** 1.6
        d.polygon([(W * 0.5 - 4 * S - 30 * S * max(t0, 0), ya), (W * 0.5 + 4 * S + 30 * S * max(t0, 0), ya), (W * 0.5 + 4 * S + 30 * S * t1, yb), (W * 0.5 - 4 * S - 30 * S * t1, yb)], fill=(220, 210, 150, 150))
    d.line([(0, H * 0.80), (W, H * 0.80)], fill=(230, 230, 230, 120), width=6 * S)  # línea de stop
    # farolas con charco de luz
    luzc = Image.new('RGBA', img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(luzc)
    for fx in (W * 0.12, W * 0.88):
        d.line([(fx, H * 0.86), (fx, H * 0.30)], fill=(70, 72, 78, 255), width=10 * S); d.line([(fx, H * 0.30), (fx + (60 if fx < W / 2 else -60) * S, H * 0.30)], fill=(70, 72, 78, 255), width=10 * S)
        lx = fx + (60 if fx < W / 2 else -60) * S; dl.ellipse([lx - 16 * S, H * 0.30 - 4 * S, lx + 16 * S, H * 0.30 + 20 * S], fill=(255, 210, 150, 255))
        dl.ellipse([lx - 260 * S, H * 0.80, lx + 260 * S, H * 0.95], fill=(255, 200, 130, 60))
    img.alpha_composite(luzc.filter(ImageFilter.GaussianBlur(26 * S))); img.alpha_composite(luzc)
    # garita
    d = ImageDraw.Draw(img); gx0 = W * 0.70
    d.rectangle([gx0, H * 0.48, gx0 + 230 * S, H * 0.72], fill=(170, 172, 176, 255)); d.rectangle([gx0 - 10 * S, H * 0.46, gx0 + 240 * S, H * 0.49], fill=(120, 122, 126, 255))
    d.rectangle([gx0 + 30 * S, H * 0.52, gx0 + 200 * S, H * 0.62], fill=(255, 220, 160, 255))
    # pórtico de control
    gx = W * 0.50; pw_ = int(54 * S); top = H * 0.30; base = H * 0.80
    post = tubo(pw_, int(base - top)); viga = tubo(int(980 * S), int(64 * S), True)
    pegar_con_sombra(img, post, (gx - 470 * S, (top + base) / 2), 0, off=(10, 0), blur=14, opac=0.6, contacto=False)
    # camión que cruza (entero)
    cw = int(1200 * S); tr = camion(cw); cx = -cw / 2 + (W + cw) * ease(u); cyb = base - tr.height / 2 + 10 * S
    pegar_con_sombra(img, tr, (cx, cyb), 0, off=(0, 10), blur=16, opac=0.8, contacto=False)
    refl = tr.transpose(Image.FLIP_TOP_BOTTOM); ra = np.asarray(refl, np.float32); ra[..., 3] *= np.linspace(0.25, 0, refl.height)[:, None]; ra[..., :3] *= 0.5
    img.alpha_composite(Image.fromarray(ra.astype(np.uint8)).filter(ImageFilter.GaussianBlur(5 * S)), (int(cx - cw / 2), int(cyb + tr.height / 2 - 10 * S)))
    pegar_con_sombra(img, post, (gx + 470 * S, (top + base) / 2), 0, off=(10, 0), blur=14, opac=0.6, contacto=False)
    pegar_con_sombra(img, viga, (gx, top), 0, off=(0, 10), blur=14, opac=0.6, contacto=False)
    luz = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(luz).ellipse([gx - 28 * S, top + 34 * S, gx + 28 * S, top + 90 * S], fill=(40, 235, 95, 255))
    cono = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(cono).polygon([(gx - 26 * S, top + 70 * S), (gx + 26 * S, top + 70 * S), (gx + 330 * S, base), (gx - 330 * S, base)], fill=(40, 230, 90, 30))
    img.alpha_composite(cono.filter(ImageFilter.GaussianBlur(18 * S))); img.alpha_composite(brillo(luz, 22, 1.8)); img.alpha_composite(luz)
    return titular(vineta(img, 0.9), 'PASAR SIN LLAMAR LA ATENCIÓN')




def camion_frente(w):
    """Camión con contenedor visto de frente (se acerca a cámara). Sin marcas."""
    h = int(w * 1.05); im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([int(w * 0.04), 0, int(w * 0.96), int(h * 0.42)], fill=(150, 48, 38, 255))  # frontal del contenedor asomando por encima
    for k in range(1, 9): d.line([(w * 0.04 + w * 0.92 * k / 9, 0), (w * 0.04 + w * 0.92 * k / 9, h * 0.42)], fill=(115, 36, 28, 255), width=max(2, w // 120))
    d.rounded_rectangle([int(w * 0.10), int(h * 0.30), int(w * 0.90), int(h * 0.90)], radius=w // 20, fill=(205, 208, 212, 255))  # cabina
    d.polygon([(w * 0.16, h * 0.36), (w * 0.84, h * 0.36), (w * 0.80, h * 0.56), (w * 0.20, h * 0.56)], fill=(40, 56, 74, 255))  # parabrisas
    for k in range(5): d.line([(w * 0.30, h * (0.64 + 0.035 * k)), (w * 0.70, h * (0.64 + 0.035 * k))], fill=(90, 92, 98, 255), width=max(2, w // 90))  # rejilla
    for xx in (0.17, 0.83): d.ellipse([w * xx - w * 0.06, h * 0.70, w * xx + w * 0.06, h * 0.78], fill=(255, 240, 200, 255))
    d.rectangle([int(w * 0.12), int(h * 0.88), int(w * 0.88), int(h * 0.94)], fill=(40, 40, 44, 255))
    for xx in (0.16, 0.84): d.rounded_rectangle([w * xx - w * 0.06, h * 0.86, w * xx + w * 0.06, h], radius=w // 60, fill=(18, 18, 20, 255))
    return im


def arco(u):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); hz = H * 0.46
    cielo = np.stack([8 + 10 * (y / H), 11 + 12 * (y / H), 20 + 18 * (y / H)], -1)
    asf = hormigon(H, W, 181, (46, 47, 50)) * (0.35 + 0.65 * ((y - hz) / (H - hz)).clip(0, 1))[..., None]
    img = Image.fromarray(np.where((y > hz)[..., None], asf, cielo).clip(0, 255).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(img)
    for k in range(9):
        gx_ = W * (0.05 + 0.11 * k); d.line([(gx_, hz), (gx_, hz - 150 * S)], fill=(40, 44, 52, 255), width=6 * S); d.line([(gx_ - 70 * S, hz - 150 * S), (gx_ + 110 * S, hz - 150 * S)], fill=(40, 44, 52, 255), width=6 * S)
        d.ellipse([gx_ + 100 * S, hz - 158 * S, gx_ + 112 * S, hz - 146 * S], fill=(255, 80, 60, 255))
    d.polygon([(W * 0.44, hz), (W * 0.56, hz), (W * 0.98, H), (W * 0.02, H)], fill=(38, 39, 42, 255))  # calzada
    for k in range(12):
        t0, t1 = k / 12, (k + 0.45) / 12; ya, yb = hz + (H - hz) * t0 ** 1.6, hz + (H - hz) * t1 ** 1.6
        d.polygon([(W * 0.5 - (2 + 26 * t0) * S, ya), (W * 0.5 + (2 + 26 * t0) * S, ya), (W * 0.5 + (2 + 26 * t1) * S, yb), (W * 0.5 - (2 + 26 * t1) * S, yb)], fill=(220, 210, 150, 160))
    for sgn in (-1, 1): d.line([(W * 0.5 + sgn * W * 0.06, hz), (W * 0.5 + sgn * W * 0.48, H)], fill=(230, 230, 230, 140), width=5 * S)
    luzc = Image.new('RGBA', img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(luzc)
    for fx in (W * 0.14, W * 0.86):
        d.line([(fx, H * 0.88), (fx, H * 0.30)], fill=(70, 72, 78, 255), width=10 * S); lx = fx + (70 if fx < W / 2 else -70) * S
        d.line([(fx, H * 0.30), (lx, H * 0.30)], fill=(70, 72, 78, 255), width=10 * S); dl.ellipse([lx - 16 * S, H * 0.30 - 4 * S, lx + 16 * S, H * 0.30 + 20 * S], fill=(255, 210, 150, 255))
        dl.ellipse([lx - 280 * S, H * 0.82, lx + 280 * S, H * 0.97], fill=(255, 200, 130, 60))
    img.alpha_composite(luzc.filter(ImageFilter.GaussianBlur(26 * S))); img.alpha_composite(luzc)
    d = ImageDraw.Draw(img); gx0 = W * 0.70
    d.rectangle([gx0, H * 0.47, gx0 + 200 * S, H * 0.64], fill=(160, 162, 166, 255)); d.rectangle([gx0 - 10 * S, H * 0.455, gx0 + 210 * S, H * 0.475], fill=(110, 112, 116, 255))
    d.rectangle([gx0 + 26 * S, H * 0.50, gx0 + 174 * S, H * 0.58], fill=(255, 220, 160, 255))
    gx = W * 0.50; top = H * 0.30; base = H * 0.78; pw_ = int(54 * S)
    post = tubo(pw_, int(base - top)); viga = tubo(int(900 * S), int(60 * S), True)
    t = ease(u); esc = 0.28 + 0.95 * t; tw = int(560 * S * esc); tr = camion_frente(tw)
    ty = hz + (base - hz + 120 * S) * (t ** 1.4) - tr.height * 0.98 + 40 * S
    detras = t < 0.62
    def puerta():
        pegar_con_sombra(img, post, (gx - 430 * S, (top + base) / 2), 0, off=(10, 0), blur=14, opac=0.6, contacto=False)
        pegar_con_sombra(img, post, (gx + 430 * S, (top + base) / 2), 0, off=(10, 0), blur=14, opac=0.6, contacto=False)
        pegar_con_sombra(img, viga, (gx, top), 0, off=(0, 10), blur=14, opac=0.6, contacto=False)
    def truck():
        hl = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(hl).ellipse([gx - tw * 0.6, ty + tr.height * 0.6, gx + tw * 0.6, ty + tr.height * 1.4], fill=(255, 235, 190, 70))
        img.alpha_composite(hl.filter(ImageFilter.GaussianBlur(30 * S)))
        pegar_con_sombra(img, tr, (gx, ty + tr.height / 2), 0, off=(0, 8), blur=12, opac=0.8, contacto=False)
    if detras: truck(); puerta()
    else: puerta(); truck()
    luz = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(luz).ellipse([gx - 28 * S, top + 30 * S, gx + 28 * S, top + 86 * S], fill=(40, 235, 95, 255))
    cono = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(cono).polygon([(gx - 26 * S, top + 66 * S), (gx + 26 * S, top + 66 * S), (gx + 300 * S, base), (gx - 300 * S, base)], fill=(40, 230, 90, 30))
    img.alpha_composite(cono.filter(ImageFilter.GaussianBlur(18 * S))); img.alpha_composite(brillo(luz, 22, 1.8)); img.alpha_composite(luz)
    return titular(vineta(img, 0.9), 'PASAR SIN LLAMAR LA ATENCIÓN')




def arco(u):
    """v3 (Operaciones: nada de camión dibujado). Clip REAL de un camión con contenedor que sale de una terminal (CAMION_145455, s. 5-10,
    sin marcas legibles) con una marca de control superpuesta que lo sigue: «CONTROL · SIN ALERTAS» en verde. La capa es RECREACIÓN."""
    dur = 11.07; t0 = dur * (0.45 + 0.45 * u)
    fr = fotograma_t('CAMION_145455', t0).resize((W, H), Image.LANCZOS)
    kp = [(0.45, (1770, 960)), (0.60, (1560, 900)), (0.75, (1335, 870)), (0.90, (1155, 825))]  # posición del camión (px a 1920)
    q = 0.45 + 0.45 * u
    for (a_, pa), (b_, pb) in zip(kp[:-1], kp[1:]):
        if a_ <= q <= b_ or q > kp[-1][0]:
            f_ = min(1, (q - a_) / (b_ - a_)); tx = (pa[0] + (pb[0] - pa[0]) * f_) * S; ty = (pa[1] + (pb[1] - pa[1]) * f_) * S
            if a_ <= q <= b_: break
    z = 1.18; w2, h2 = W / z, H / z; cx = min(max(tx, w2 / 2), W - w2 / 2); cy = min(max(ty - 120 * S, h2 / 2), H - h2 / 2)
    img = fr.crop((int(cx - w2 / 2), int(cy - h2 / 2), int(cx + w2 / 2), int(cy + h2 / 2))).resize((W, H), Image.LANCZOS)
    a = np.asarray(img, np.float32) * np.array([0.82, 0.9, 1.05]) * 0.8; img = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA')
    px, py = (tx - (cx - w2 / 2)) * z, (ty - (cy - h2 / 2)) * z
    hud = Image.new('RGBA', img.size, (0, 0, 0, 0)); dh = ImageDraw.Draw(hud); g = (60, 240, 110, 255); bw, bh = 200 * S, 90 * S; L = 40 * S
    for sx in (-1, 1):
        for sy in (-1, 1):
            x0, y0 = px + sx * bw, py + sy * bh
            dh.line([(x0, y0), (x0 - sx * L, y0)], fill=g, width=6 * S); dh.line([(x0, y0), (x0, y0 - sy * L)], fill=g, width=6 * S)
    dh.rounded_rectangle([px - 230 * S, py - bh - 110 * S, px + 230 * S, py - bh - 30 * S], radius=12 * S, fill=(10, 40, 20, 220), outline=g, width=3 * S)
    dh.text((px, py - bh - 70 * S), 'CONTROL · SIN ALERTAS', font=F(FIB, 34), fill=g, anchor='mm')
    img.alpha_composite(brillo(hud, 10, 1.2)); img.alpha_composite(hud)
    ImageDraw.Draw(img).text((W - 44 * S, 40 * S), 'RECREACIÓN', font=F(FI, 26), fill=(255, 255, 255, 150), anchor='ra')
    return titular(img, 'PASAR SIN LLAMAR LA ATENCIÓN')


if __name__ == '__main__':
    for nombre, f in [('B3_fila37_chat.png', lambda: chat(0.9)), ('B3_fila38_login.png', lambda: login(0.9)), ('B3_fila129_tabla.png', lambda: tabla(0.9)),
                      ('B3_fila126_recogida.png', lambda: ficha_recogida(0.95)), ('B3_fila118_rejilla.png', lambda: rejilla(0.95)), ('B3_fila132_arco.png', lambda: arco(0.5)),
                      ('B3_fila20_escaner.png', lambda: escaner(0.6)), ('B3_fila95_escaner_paquete.png', lambda: escaner(0.55, 'paquete')), ('B3_fila152_cripto.png', lambda: flujo_cripto(0.6)), ('B3_fila161_registros.png', lambda: lista_registros(0.95))]:
        salida(f(), nombre); print(nombre)
