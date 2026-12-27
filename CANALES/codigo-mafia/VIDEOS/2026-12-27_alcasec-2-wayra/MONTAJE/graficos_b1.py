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
    """Puerta trasera de un contenedor genérico (sin naviera), de noche, barrida por una linterna."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    fondo = np.stack([14 + 0 * x, 16 + 0 * x, 22 + 0 * x], -1)
    img = Image.fromarray(fondo.astype(np.uint8)).convert('RGBA')
    dw, dh = 1500 * S, 1000 * S; x0, y0 = (W - dw) / 2, H * 0.10
    yy, xx = np.mgrid[0:dh, 0:dw].astype(np.float32)
    onda = (np.sin(xx / (dw / 34) * math.pi * 2) * 0.5 + 0.5) ** 0.7
    base = np.array([150, 46, 36], np.float32) * (0.62 + 0.38 * onda[..., None]) * (0.85 + 0.3 * ruido(dh, dw, 50, 3, 71)[..., None])
    ox = ruido(dh, dw, 20, 4, 72); m = (ox > 0.64)[..., None]; base = base * (1 - 0.4 * m) + np.array([110, 62, 30]) * 0.4 * m
    puerta = Image.fromarray(np.dstack([base.clip(0, 255), np.full((dh, dw), 255)]).astype(np.uint8), 'RGBA'); d = ImageDraw.Draw(puerta)
    d.rectangle([0, 0, dw - 1, dh - 1], outline=(70, 22, 18, 255), width=26 * S); d.line([(dw / 2, 0), (dw / 2, dh)], fill=(40, 12, 10, 255), width=10 * S)
    for bx in (dw * 0.20, dw * 0.38, dw * 0.62, dw * 0.80):
        d.rectangle([bx - 11 * S, 20 * S, bx + 11 * S, dh - 20 * S], fill=(92, 92, 96, 255)); d.rectangle([bx - 11 * S, 20 * S, bx - 4 * S, dh - 20 * S], fill=(140, 140, 145, 255))
        d.rounded_rectangle([bx - 28 * S, dh * 0.50, bx + 28 * S, dh * 0.62], radius=8 * S, fill=(110, 110, 116, 255))
        d.rectangle([bx + 10 * S, dh * 0.555, bx + 70 * S, dh * 0.575], fill=(120, 120, 126, 255))
    d.text((dw * 0.06, dh * 0.10), 'XXXU 000000 0', font=F(FIB, 54), fill=(240, 236, 226, 235), anchor='lm')
    d.text((dw * 0.06, dh * 0.17), '45G1', font=F(FIB, 44), fill=(240, 236, 226, 210), anchor='lm')
    d.text((dw * 0.56, dh * 0.10), 'MAX. GROSS  30.480 KG', font=F(FI, 30), fill=(240, 236, 226, 190), anchor='lm')
    d.rounded_rectangle([dw * 0.62 + 30 * S, dh * 0.60, dw * 0.62 + 62 * S, dh * 0.70], radius=6 * S, fill=(235, 196, 20, 255))
    img.alpha_composite(puerta, (int(x0), int(y0)))
    cx = W * (0.18 + 0.64 * ease(u)); cy = H * 0.52
    haz = np.exp(-(((x - cx) / (W * 0.20)) ** 2 + ((y - cy) / (H * 0.34)) ** 2))
    luz = 0.22 + 1.05 * haz
    a = np.asarray(img.convert('RGB'), np.float32) * luz[..., None]
    a += np.array([255, 240, 210]) * 0.10 * haz[..., None] ** 3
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
                d.line([(cx - 34 * S, cy - 30 * S + j1), (cx + 34 * S, cy + 30 * S + j2)], fill=(200, 20, 20, 230), width=7 * S)
                d.line([(cx + 34 * S, cy - 30 * S + j2), (cx - 34 * S, cy + 30 * S + j1)], fill=(200, 20, 20, 230), width=7 * S)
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


def siluetas(u, total=28, encendidas=28, titulo='28 INTERNOS'):
    fondo = hormigon(H, W, 101, (54, 56, 62)) * luz_flexo(H, W, W * 0.5, H * 0.5, W * 0.6, 0.3, 1.1)[..., None]
    img = Image.fromarray(fondo.clip(0, 255).astype(np.uint8)).convert('RGBA')
    cols = 14 if total > 14 else total; filas = math.ceil(total / cols); hf = int((300 if filas == 1 else 230) * S)
    on = int(round(encendidas * ease(u / 0.85)))
    for k in range(total):
        c, f = k % cols, k // cols
        x = W / 2 + (c - (cols - 1) / 2) * hf * 0.52; y = H * 0.55 + (f - (filas - 1) / 2) * hf * 1.12
        col = (215, 35, 35, 255) if k < on else (150, 150, 155, 255)
        fg = figura(hf, col)
        if k < on: img.alpha_composite(brillo(fg, 10, 0.6), (int(x - fg.width / 2), int(y - fg.height / 2)))
        pegar_con_sombra(img, fg, (x, y), 0, off=(6, 10), blur=10, opac=0.6, contacto=False)
    return titular(img, titulo)


# ------------------------------------------------------------------ filas 22-25 · controles de la cárcel (✔ y luego ✖)
def tarjeta_control(nombre, icono, estado, seed):
    w, h = 430 * S, 520 * S; p = papel(w, h, (238, 236, 228), seed); d = ImageDraw.Draw(p)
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
    s = 210 * S; im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([8 * S, 8 * S, s - 8 * S, s - 8 * S], outline=col, width=10 * S); d.text((s / 2, s / 2), txt, font=F(FA, 110), fill=col, anchor='mm')
    a = np.asarray(im, np.float32); a[..., 3] *= (0.75 + 0.25 * ruido(s, s, 6, 2, 5)); im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    return im.rotate(ang, resample=Image.BICUBIC)


def controles(u, fallan=False):
    fondo = hormigon(H, W, 111, (96, 98, 104)) * luz_flexo(H, W, W * 0.5, H * 0.4, W * 0.6, 0.3, 1.2)[..., None]
    img = Image.fromarray(fondo.clip(0, 255).astype(np.uint8)).convert('RGBA')
    items = [('LAS VISITAS', 'visitas'), ('LOS PAQUETES', 'paquetes'), ('LAS CARTAS', 'cartas')]
    for k, (n, ic) in enumerate(items):
        x = W * (0.22 + 0.28 * k); y = H * 0.56; t = tarjeta_control(n, ic, None, 120 + k)
        pegar_con_sombra(img, t, (x, y), (-2, 1, 3)[k], off=(16, 26), blur=26, opac=0.7)
        ok_u = ease((u * 3 - k) / 0.6)
        if ok_u > 0:
            st = sello('✓' if False else 'OK', (30, 150, 60, int(230 * ok_u)), -12 + 8 * k)
            if fallan and u > 0.5 + 0.15 * k:
                st = sello('X', (205, 25, 25, 240), -8 + 6 * k)
            img.alpha_composite(st, (int(x + 80 * S), int(y - 250 * S)))
    return titular(img, 'TODO LO QUE ENTRA SE REVISA' if not fallan else 'Y AUN ASÍ, ENTRABA')


if __name__ == '__main__':
    for nombre, f in [('B1_fila05_contenedor.png', lambda: contenedor(0.55)), ('B1_fila16_calendario.png', lambda: calendario(0.85)),
                      ('B1_fila14_contador.png', lambda: contador(0.85)), ('B1_fila100_siluetas28.png', lambda: siluetas(0.85)),
                      ('B1_fila53_siluetas10.png', lambda: siluetas(0.95, 10, 9, '9 DE CADA 10')), ('B1_fila24_controles.png', lambda: controles(0.95)),
                      ('B1_fila25_controles_fallan.png', lambda: controles(0.98, True))]:
        salida(f(), nombre); print(nombre)
