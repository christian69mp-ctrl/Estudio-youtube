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


if __name__ == '__main__':
    for nombre, f in [('B3_fila37_chat.png', lambda: chat(0.9)), ('B3_fila38_login.png', lambda: login(0.9)), ('B3_fila129_tabla.png', lambda: tabla(0.9)),
                      ('B3_fila126_recogida.png', lambda: ficha_recogida(0.95)), ('B3_fila118_rejilla.png', lambda: rejilla(0.95)), ('B3_fila132_arco.png', lambda: arco(0.55)),
                      ('B3_fila20_escaner.png', lambda: escaner(0.6)), ('B3_fila152_cripto.png', lambda: flujo_cripto(0.6)), ('B3_fila161_registros.png', lambda: lista_registros(0.95))]:
        salida(f(), nombre); print(nombre)
