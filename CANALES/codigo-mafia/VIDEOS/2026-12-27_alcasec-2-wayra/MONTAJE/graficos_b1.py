"""Gráficos propios · BLOQUE 1 (gancho y capítulo 1) de Alcasec 2. Cada gráfico es una función frame(u) con u de 0 a 1 que
devuelve una imagen RGB a 1920×1080, lista para el montaje. Mismo lenguaje visual que las muestras aprobadas
(graficos_v2.py): materia real (papel, metal, hormigón), luz de flexo, sombras, grano y tipografía del canal.
Uso: python3 graficos_b1.py  → MUESTRAS/B1_*.png (fotograma al 85 % de cada animación)
"""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import graficos_v2 as G
from graficos_v2 import S, W, H, F, FA, FI, FIB, FM, FMB, YEL, RED, ruido, luz_flexo, pegar_con_sombra, vineta, grano, papel, brillo

SAL = G.SAL


def ease(u): u = min(1, max(0, u)); return 1 - (1 - u) ** 3


def titular(img, txt, y=100, size=104, col=(255, 255, 255, 255)):
    img = img.convert('RGBA'); band = Image.new('RGBA', img.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
    for k in range(220 * S): bd.line([(0, k), (W, k)], fill=(0, 0, 0, int(180 * (1 - k / (220 * S)) ** 1.6)))
    img.alpha_composite(band); ImageDraw.Draw(img).text((W / 2, y * S), txt, font=F(FA, size), fill=col, anchor='mm'); return img


def hormigon(h, w, seed=0, tono=(120, 118, 114)):
    a = ruido(h, w, 120, 4, seed); b = ruido(h, w, 8, 2, seed + 1)
    poros = (np.random.default_rng(seed).random((h, w)) > 0.992).astype(np.float32)
    poros = np.asarray(Image.fromarray((poros * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)), np.float32) / 255
    t = 0.7 + 0.25 * a + 0.12 * (b - 0.5) - 0.6 * poros
    return np.stack([tono[0] * t, tono[1] * t, tono[2] * t], -1)


def salida(img, nombre=None):
    img = vineta(img, 0.8).resize((1920, 1080), Image.LANCZOS); img = grano(img, 5)
    if nombre: img.save(os.path.join(SAL, nombre), quality=95)
    return img


# ------------------------------------------------------------------ fila 5 · puerta de contenedor genérica con linterna
def contenedor(u):
    """Contenedor genérico (sin naviera) en tres cuartos, sobre el muelle de noche; una linterna barre la puerta."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); hz = H * 0.70
    cielo = np.stack([10 + 8 * (y / H), 13 + 10 * (y / H), 20 + 14 * (y / H)], -1)
    suelo = hormigon(H, W, 131, (70, 72, 76)) * (0.25 + 0.75 * ((y - hz) / (H - hz)).clip(0, 1)[..., None] * 0.5)
    base = np.where((y > hz)[..., None], suelo, cielo)
    img = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(img)
    # luces lejanas de la terminal
    for k in range(18):
        lx = W * (0.02 + 0.055 * k); d.ellipse([lx - 4 * S, hz - 120 * S - 30 * S * (k % 3), lx + 4 * S, hz - 112 * S - 30 * S * (k % 3)], fill=(255, 190, 110, 200))
    # geometría: puerta (frente) a la izquierda, costado que se aleja a la derecha
    fx0, fx1, fy0, fy1 = W * 0.18, W * 0.50, H * 0.22, hz + 40 * S
    sx1, sy0, sy1 = W * 0.92, H * 0.30, hz - 10 * S
    rojo = (150, 48, 38)
    costado = [(fx1, fy0), (sx1, sy0), (sx1, sy1), (fx1, fy1)]
    d.polygon(costado, fill=(110, 36, 30, 255))
    for k in range(1, 34):  # nervaduras del costado, con perspectiva
        t = k / 34; xx = fx1 + (sx1 - fx1) * t; ya = fy0 + (sy0 - fy0) * t; yb = fy1 + (sy1 - fy1) * t
        d.line([(xx, ya), (xx, yb)], fill=(135, 44, 36, 255) if k % 2 else (82, 26, 22, 255), width=max(2, int(10 * S * (1 - t * 0.6))))
    d.rectangle([fx0, fy0, fx1, fy1], fill=rojo + (255,))
    for k in range(1, 12): d.line([(fx0 + (fx1 - fx0) * k / 12, fy0), (fx0 + (fx1 - fx0) * k / 12, fy1)], fill=(128, 40, 32, 255), width=4 * S)
    d.rectangle([fx0, fy0, fx1, fy1], outline=(60, 20, 16, 255), width=18 * S); d.line([((fx0 + fx1) / 2, fy0), ((fx0 + fx1) / 2, fy1)], fill=(40, 12, 10, 255), width=7 * S)
    for cxp, cyp in ((fx0, fy0), (fx1, fy0), (fx0, fy1), (fx1, fy1), (sx1, sy0), (sx1, sy1)):  # cantoneras
        d.rectangle([cxp - 18 * S, cyp - 16 * S, cxp + 18 * S, cyp + 16 * S], fill=(70, 70, 74, 255))
    for bx in [fx0 + (fx1 - fx0) * t for t in (0.16, 0.36, 0.64, 0.84)]:  # barras de cierre y manillas
        d.rectangle([bx - 8 * S, fy0 + 20 * S, bx + 8 * S, fy1 - 20 * S], fill=(150, 150, 156, 255))
        d.rounded_rectangle([bx - 20 * S, fy0 + (fy1 - fy0) * 0.52, bx + 20 * S, fy0 + (fy1 - fy0) * 0.60], radius=6 * S, fill=(120, 120, 126, 255))
        d.rectangle([bx + 8 * S, fy0 + (fy1 - fy0) * 0.555, bx + 52 * S, fy0 + (fy1 - fy0) * 0.575], fill=(130, 130, 136, 255))
    d.text((fx0 + 40 * S, fy0 + 60 * S), 'XXXU 000000 0', font=F(FIB, 40), fill=(238, 234, 224, 235), anchor='lm')
    d.text((fx0 + 40 * S, fy0 + 110 * S), '45G1', font=F(FIB, 34), fill=(238, 234, 224, 210), anchor='lm')
    bx3 = fx0 + (fx1 - fx0) * 0.64; d.rounded_rectangle([bx3 + 16 * S, fy0 + (fy1 - fy0) * 0.60, bx3 + 40 * S, fy0 + (fy1 - fy0) * 0.68], radius=5 * S, fill=(235, 196, 20, 255))
    # sombra de contacto en el suelo
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(fx0 - 20 * S, fy1), (fx1, fy1 + 10 * S), (sx1 + 30 * S, sy1 + 10 * S), (sx1, sy1)], fill=(0, 0, 0, 200))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14 * S)))
    # hormigón mojado: reflejo del contenedor, desenfocado y roto por el agua
    reg = img.crop((0, int(fy0), W, int(fy1))).transpose(Image.FLIP_TOP_BOTTOM)
    rf = np.asarray(reg, np.float32); rf[..., :3] *= 0.45
    rf[..., 3] = 255 * np.linspace(0.75, 0, rf.shape[0])[:, None] * (0.6 + 0.4 * ruido(rf.shape[0], W, 6, 2, 141))
    refl = Image.fromarray(rf.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3 * S)); refl = refl.resize((W, int(refl.height * 0.55)))
    img.alpha_composite(refl, (0, int(fy1)))
    # linterna: cono volumétrico desde abajo a la izquierda + mancha definida en la puerta
    cx = fx0 + (fx1 - fx0) * (0.15 + 0.7 * ease(u)); cy = fy0 + (fy1 - fy0) * 0.50
    a = np.asarray(img.convert('RGB'), np.float32)
    amb = 0.42
    spot = np.exp(-(((x - cx) / (175 * S)) ** 2 + ((y - cy) / (150 * S)) ** 2) ** 2)
    borde = np.exp(-(((x - cx) / (300 * S)) ** 2 + ((y - cy) / (260 * S)) ** 2))
    suelo_luz = np.exp(-(((x - cx) / (260 * S)) ** 2 + ((y - (fy1 + 90 * S)) / (70 * S)) ** 2)) * (y > fy1)
    luz = amb + 1.25 * spot + 0.35 * borde + 0.9 * suelo_luz
    a = a * luz[..., None]
    ox, oy = -60 * S, H + 40 * S  # origen de la linterna (fuera de cuadro)
    ang = np.arctan2(y - oy, x - ox) - np.arctan2(cy - oy, cx - ox); dist = np.hypot(x - ox, y - oy) / np.hypot(cx - ox, cy - oy)
    cono = np.exp(-(ang / 0.07) ** 2) * (dist < 1.0) * dist * 0.18
    a += np.array([255, 244, 220]) * cono[..., None] * 60 / 255 * 255 / 60
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


# ------------------------------------------------------------------ fila 16 · calendario de pared: febrero y marzo se tachan
def calendario(u, meses=(('FEBRERO', 28, 6), ('MARZO', 31, 6))):
    fondo = hormigon(H, W, 81, (104, 106, 110)) * luz_flexo(H, W, W * 0.5, H * 0.35, W * 0.55, 0.35, 1.2)[..., None]
    img = Image.fromarray(fondo.clip(0, 255).astype(np.uint8)).convert('RGBA')
    total = sum(m[1] for m in meses); tachados = int(total * ease(u / 0.9))
    for k, (mes, dias, ini) in enumerate(meses):
        pw, ph = 760 * S, 820 * S; p = papel(pw, ph, (246, 244, 238), 90 + k); d = ImageDraw.Draw(p)
        d.rectangle([0, 0, pw, 150 * S], fill=(190, 28, 28, 255)); d.text((pw / 2, 78 * S), mes, font=F(FA, 84), fill=(255, 255, 255, 255), anchor='mm')
        for j, ds in enumerate('LMXJVSD'): d.text((70 * S + j * 103 * S, 200 * S), ds, font=F(FIB, 30), fill=(90, 90, 90, 255), anchor='mm')
        for n in range(dias):
            c = (n + ini) % 7; f = (n + ini) // 7; cx, cy = 70 * S + c * 103 * S, 280 * S + f * 100 * S
            d.text((cx, cy), str(n + 1), font=F(FIB, 40), fill=(30, 30, 30, 255), anchor='mm')
            idx = n + sum(m[1] for m in meses[:k])
            if idx < tachados:
                r = np.random.default_rng(idx); j1, j2 = r.normal(0, 4 * S, 2)
                d.line([(cx - 26 * S, cy - 24 * S + j1), (cx + 26 * S, cy + 24 * S + j2)], fill=(200, 30, 30, 150), width=4 * S)
                d.line([(cx + 26 * S, cy - 24 * S + j2), (cx - 26 * S, cy + 24 * S + j1)], fill=(200, 30, 30, 150), width=4 * S)
        pegar_con_sombra(img, p, (W * (0.29 + 0.42 * k), H * 0.57), (-3, 2.5)[k], off=(20, 30), blur=30, opac=0.7)
    return titular(img, 'FEBRERO · MARZO')


# ------------------------------------------------------------------ fila 14 · contador 0 → 28
def contador(u, valor=28, etiqueta='INTOXICADOS'):
    fondo = hormigon(H, W, 91, (58, 60, 66)) * luz_flexo(H, W, W * 0.5, H * 0.42, W * 0.45, 0.25, 1.15)[..., None]
    img = Image.fromarray(fondo.clip(0, 255).astype(np.uint8)).convert('RGBA')
    n = int(round(valor * ease(u / 0.75)))
    capa = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    d.text((W / 2, H * 0.47), str(n), font=F(FA, 520), fill=YEL + (255,), anchor='mm')
    img.alpha_composite(brillo(capa, 40, 0.7)); img.alpha_composite(capa)
    d = ImageDraw.Draw(img); d.text((W / 2, H * 0.80), etiqueta, font=F(FA, 96), fill=(240, 240, 240, int(255 * ease((u - 0.6) / 0.3))), anchor='mm')
    return img


# ------------------------------------------------------------------ filas 53, 100, 181, 188 · siluetas (28 o 10)
def figura(h, col):
    w = int(h * 0.42); im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([w * 0.30, 0, w * 0.70, h * 0.22], fill=col); d.rounded_rectangle([w * 0.12, h * 0.24, w * 0.88, h * 0.68], radius=int(w * 0.22), fill=col)
    d.rounded_rectangle([w * 0.18, h * 0.62, w * 0.46, h], radius=int(w * 0.1), fill=col); d.rounded_rectangle([w * 0.54, h * 0.62, w * 0.82, h], radius=int(w * 0.1), fill=col)
    return im


def ficha_interno(n, marcado, seed, etiqueta='INTOXICADO', quien='INTERNO'):
    w, h = 190 * S, 240 * S; p = papel(w, h, (244, 241, 232), seed, 0.02); d = ImageDraw.Draw(p)
    d.rectangle([12 * S, 12 * S, w - 12 * S, 168 * S], fill=(64, 66, 72, 255))
    cx = w / 2; d.ellipse([cx - 30 * S, 40 * S, cx + 30 * S, 100 * S], fill=(26, 27, 30, 255)); d.pieslice([cx - 62 * S, 100 * S, cx + 62 * S, 230 * S], 180, 360, fill=(26, 27, 30, 255))
    d.rectangle([12 * S, 12 * S, w - 12 * S, 168 * S], outline=(0, 0, 0, 70), width=2 * S)
    d.text((w / 2, 200 * S), f'{quien} {n:02d}', font=F(FMB, 22), fill=(40, 38, 34, 255), anchor='mm')
    if marcado:  # marco rojo y cinta con la etiqueta (no una X: no se insinúa nada que no sea el dato)
        d.rectangle([12 * S, 12 * S, w - 12 * S, 168 * S], outline=(205, 25, 25, 255), width=7 * S)
        d.rectangle([12 * S, 128 * S, w - 12 * S, 166 * S], fill=(205, 25, 25, 235))
        d.text((w / 2, 147 * S), etiqueta, font=F(FIB, 19), fill=(255, 255, 255, 255), anchor='mm')
    return p


def siluetas(u, total=28, encendidas=28, titulo='28 INTERNOS', etiqueta='INTOXICADO', quien='INTERNO'):
    base = G.textura_corcho2(H, W) * luz_flexo(H, W, W * 0.5, H * 0.5, W * 0.6, 0.30, 1.2)[..., None] * np.array([1.0, 0.95, 0.86])
    img = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA')
    cols = 7 if total > 10 else 5; filas = math.ceil(total / cols); r = np.random.default_rng(3)
    on = int(round(encendidas * ease(u / 0.85)))
    esc = 1.0 if total > 10 else 1.35
    dx, dy = 232 * S * esc, (196 if total > 10 else 300) * S * esc
    for k in range(total):
        c, f = k % cols, k // cols
        x = W / 2 + (c - (cols - 1) / 2) * dx + r.normal(0, 8 * S); y = H * 0.57 + (f - (filas - 1) / 2) * dy + r.normal(0, 6 * S)
        fi = ficha_interno(k + 1, k < on, 300 + k, etiqueta, quien)
        if esc != 1.0: fi = fi.resize((int(fi.width * esc), int(fi.height * esc)), Image.LANCZOS)
        if total > 10: fi = fi.resize((int(fi.width * 0.80), int(fi.height * 0.80)), Image.LANCZOS)
        pegar_con_sombra(img, fi, (x, y), r.normal(0, 3), off=(10, 16), blur=16, opac=0.65)
        pegar_con_sombra(img, G.chincheta((200, 30, 30) if k < on else (60, 90, 190)).resize((int(30 * S), int(30 * S)), Image.LANCZOS), (x, y - fi.height / 2 + 14 * S), 0, off=(4, 6), blur=4, opac=0.7, contacto=False)
    return titular(vineta(img, 0.9), titulo)


# ------------------------------------------------------------------ filas 22-25 · controles de la cárcel (✔ y luego ✖)
def tarjeta_control(nombre, icono, estado, seed, st=None):
    w, h = 430 * S, 520 * S; p = papel(w, h, (238, 236, 228), seed); d = ImageDraw.Draw(p)
    if st is not None: p.alpha_composite(st, (int(w - st.width - 6 * S), int(96 * S))); d = ImageDraw.Draw(p)
    d.rectangle([0, 0, w, 86 * S], fill=(36, 38, 44, 255)); d.text((w / 2, 44 * S), 'CONTROL', font=F(FIB, 30), fill=(220, 220, 220, 255), anchor='mm')
    cx, cy = w / 2, 236 * S; c = (40, 40, 44, 255); g = 9 * S
    if icono == 'visitas':
        for dx in (-70, 70):
            d.ellipse([cx + dx * S - 34 * S, cy - 90 * S, cx + dx * S + 34 * S, cy - 22 * S], outline=c, width=g); d.arc([cx + dx * S - 66 * S, cy - 10 * S, cx + dx * S + 66 * S, cy + 120 * S], 180, 360, fill=c, width=g)
        d.line([(cx, cy - 100 * S), (cx, cy + 70 * S)], fill=c, width=g)
    if icono == 'paquetes':
        d.rectangle([cx - 100 * S, cy - 70 * S, cx + 100 * S, cy + 90 * S], outline=c, width=g); d.line([(cx - 100 * S, cy - 20 * S), (cx + 100 * S, cy - 20 * S)], fill=c, width=g)
        d.line([(cx, cy - 70 * S), (cx, cy + 90 * S)], fill=c, width=g)
    if icono == 'cartas':
        d.rectangle([cx - 115 * S, cy - 70 * S, cx + 115 * S, cy + 80 * S], outline=c, width=g); d.line([(cx - 115 * S, cy - 70 * S), (cx, cy + 10 * S), (cx + 115 * S, cy - 70 * S)], fill=c, width=g)
    d.text((w / 2, 410 * S), nombre, font=F(FA, 62), fill=(20, 20, 22, 255), anchor='mm')
    return p


def sello(txt, col, ang):
    s = 180 * S; im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([8 * S, 8 * S, s - 8 * S, s - 8 * S], outline=col, width=9 * S); d.text((s / 2, s / 2 + 4 * S), txt, font=F(FA, 96), fill=col, anchor='mm')
    a = np.asarray(im, np.float32); a[..., 3] *= (0.75 + 0.25 * ruido(s, s, 6, 2, 5)); im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    return im.rotate(ang, resample=Image.BICUBIC, expand=True)


def controles(u, fallan=False):
    fondo = hormigon(H, W, 111, (96, 98, 104)) * luz_flexo(H, W, W * 0.5, H * 0.4, W * 0.6, 0.3, 1.2)[..., None]
    img = Image.fromarray(fondo.clip(0, 255).astype(np.uint8)).convert('RGBA')
    items = [('LAS VISITAS', 'visitas'), ('LOS PAQUETES', 'paquetes'), ('LAS CARTAS', 'cartas')]
    for k, (n, ic) in enumerate(items):
        x = W * (0.22 + 0.28 * k); y = H * 0.56; ok_u = ease((u * 3 - k) / 0.6); st = None
        if ok_u > 0:
            st = sello('OK', (30, 150, 60, int(230 * ok_u)), -12 + 8 * k)
            if fallan and u > 0.5 + 0.15 * k:
                st = sello('X', (205, 25, 25, 240), -8 + 6 * k)
        t = tarjeta_control(n, ic, None, 120 + k, st)
        pegar_con_sombra(img, t, (x, y), (-2, 1, 3)[k], off=(16, 26), blur=26, opac=0.7)
    return titular(img, 'TODO LO QUE ENTRA SE REVISA' if not fallan else 'Y AUN ASÍ, ENTRABA')


if __name__ == '__main__':
    for nombre, f in [('B1_fila05_contenedor.png', lambda: contenedor(0.55)), ('B1_fila16_calendario.png', lambda: calendario(0.85)),
                      ('B1_fila14_contador.png', lambda: contador(0.85)), ('B1_fila100_siluetas28.png', lambda: siluetas(0.85)),
                      ('B1_fila53_siluetas10.png', lambda: siluetas(0.95, 10, 9, '9 DE CADA 10', 'SUS DATOS', 'CIUDADANO')), ('B1_fila24_controles.png', lambda: controles(0.95)),
                      ('B1_fila25_controles_fallan.png', lambda: controles(0.98, True))]:
        salida(f(), nombre); print(nombre)
