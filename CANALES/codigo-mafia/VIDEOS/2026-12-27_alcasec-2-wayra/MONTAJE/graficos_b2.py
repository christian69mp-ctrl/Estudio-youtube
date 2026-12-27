"""Gráficos propios · BLOQUE 2 (capítulo 2) de Alcasec 2. Mismos criterios que el bloque 1 aprobado y condiciones de Operaciones:
nada que replique documentos oficiales (DNI, carné, escudos, hologramas) ni marcas de bancos; estilo ilustrativo,
«EJEMPLO» o «FICTICIO» visible y datos inventados obvios («Ciudadano Ejemplo», XXXXXXXX).
Ninguna frase atribuida que no esté en el guion: el foro y el chat son recreaciones sin texto legible inventado.
Uso: python3 graficos_b2.py  → MUESTRAS/B2_*.png
"""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import graficos_v2 as G
import graficos_b1 as B1
from graficos_v2 import S, W, H, F, FA, FI, FIB, FM, FMB, YEL, RED, ruido, luz_flexo, pegar_con_sombra, vineta, papel, brillo, icono
from graficos_b1 import ease, titular, hormigon, salida

AZ = (120, 180, 255)


def mesa(seed=41):
    vet = ruido(H, W, 18, 4, seed); lin = (np.sin(np.linspace(0, 70, W))[None, :] * 0.5 + 0.5) * 0.12
    t = 0.5 + 0.38 * vet + lin
    m = np.stack([74 * t, 49 * t, 32 * t], -1) * luz_flexo(H, W, W * 0.45, H * 0.40, W * 0.55, 0.22, 1.35)[..., None]
    return Image.fromarray(m.clip(0, 255).astype(np.uint8)).convert('RGBA')


def fondo_foto(clip, pos=0.5, osc=0.30, tinte=(0.75, 0.9, 1.15)):
    bg = G.fotograma(clip, pos).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(14 * S))
    a = np.asarray(bg, np.float32) * osc * np.array(tinte); return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA')


def sello_ejemplo(d, x, y, txt='EJEMPLO', ang=0, col=(205, 30, 30, 200), tam=54):
    capa = Image.new('RGBA', (int(560 * S), int(140 * S)), (0, 0, 0, 0)); dc = ImageDraw.Draw(capa)
    dc.rounded_rectangle([6 * S, 6 * S, capa.width - 6 * S, capa.height - 6 * S], radius=14 * S, outline=col, width=8 * S)
    dc.text((capa.width / 2, capa.height / 2), txt, font=F(FA, tam), fill=col, anchor='mm')
    a = np.asarray(capa, np.float32); a[..., 3] *= 0.7 + 0.3 * ruido(capa.height, capa.width, 6, 2, 9); capa = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    return capa.rotate(ang, resample=Image.BICUBIC, expand=True)


# ------------------------------------------------------------------ 44 · Punto Neutro Judicial
def pnj(u):
    img = fondo_foto('PANTALLA_391370', 0.5, 0.26)
    cx, cy = W / 2, H * 0.55
    nodos = [('JUZGADOS', -0.30, -0.20), ('HACIENDA', 0.30, -0.22), ('TRÁFICO', 0.33, 0.20), ('SEGURIDAD SOCIAL', -0.33, 0.22), ('REGISTROS', 0.0, 0.33)]
    lin = Image.new('RGBA', img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lin)
    pts = [(cx + dx * W, cy + dy * H) for _, dx, dy in nodos]
    for p in pts: dl.line([(cx, cy), p], fill=AZ + (170,), width=5 * S)
    img.alpha_composite(brillo(lin, 14, 1.2)); img.alpha_composite(lin)
    # intruso: un punto rojo que viaja desde fuera hasta el centro
    t = ease(u / 0.8); ix, iy = W * 0.05 + (cx - W * 0.05) * t, H * 0.92 + (cy - H * 0.92) * t
    r_ = Image.new('RGBA', img.size, (0, 0, 0, 0)); dr = ImageDraw.Draw(r_)
    dr.line([(W * 0.05, H * 0.92), (ix, iy)], fill=(230, 40, 40, 220), width=6 * S)
    dr.ellipse([ix - 20 * S, iy - 20 * S, ix + 20 * S, iy + 20 * S], fill=(255, 70, 60, 255))
    img.alpha_composite(brillo(r_, 18, 1.6)); img.alpha_composite(r_)
    def tarj(t_, w_, h_, borde, grande=False):
        c = Image.new('RGBA', (w_, h_), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
        d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=24 * S, fill=(16, 26, 44, 225), outline=borde, width=4 * S)
        d.rounded_rectangle([0, 0, w_ - 1, h_ * 0.45], radius=24 * S, fill=(255, 255, 255, 14))
        d.text((w_ / 2, h_ / 2), t_, font=F(FA, 54 if grande else 40), fill=(255, 255, 255, 255), anchor='mm')
        return c
    for (n, dx, dy), p in zip(nodos, pts):
        pegar_con_sombra(img, tarj(n, int(400 * S), int(120 * S), AZ + (160,)), p, 0, off=(0, 18), blur=26, opac=0.7, contacto=False)
    hub = tarj('PUNTO NEUTRO JUDICIAL', int(620 * S), int(170 * S), (255, 70, 60, 255) if u > 0.8 else (255, 204, 0, 255), True)
    if u > 0.8: img.alpha_composite(brillo(hub, 30, 1.4), (int(cx - hub.width / 2), int(cy - hub.height / 2)))
    pegar_con_sombra(img, hub, (cx, cy), 0, off=(0, 22), blur=34, opac=0.8, contacto=False)
    return titular(img, 'EL SISTEMA QUE CONECTA A LA JUSTICIA')


# ------------------------------------------------------------------ 45-46 · fichas ficticias de ciudadano y fiscal
def ficha_ficticia(u, tipo='ciudadano'):
    img = mesa(43)
    pw, ph = 1100 * S, 700 * S; p = papel(pw, ph, (240, 240, 236), 70 if tipo == 'ciudadano' else 71); d = ImageDraw.Draw(p)
    d.rectangle([0, 0, pw, 96 * S], fill=(44, 48, 58, 255))
    d.text((40 * S, 48 * S), 'FICHA DE DATOS · EJEMPLO' if tipo == 'ciudadano' else 'DATOS FISCALES · EJEMPLO', font=F(FIB, 38), fill=(255, 255, 255, 255), anchor='lm')
    filas = ([('NOMBRE', 'Ciudadano Ejemplo'), ('DNI', 'XXXXXXXX-X'), ('DIRECCIÓN', 'Calle Ejemplo, 0'), ('TELÉFONO', '600 000 000'), ('CORREO', 'ejemplo@ejemplo.es')] if tipo == 'ciudadano'
             else [('TITULAR', 'Ciudadano Ejemplo'), ('NIF', 'XXXXXXXX-X'), ('EJERCICIO', '20XX'), ('BASE IMPONIBLE', '00.000,00 EUR'), ('CUENTA', 'ES00 0000 0000 00 0000000000')])
    n = int(round(len(filas) * ease(u / 0.7)) + 0.0)
    for k, (a, b) in enumerate(filas[:max(1, n)]):
        y = (160 + 96 * k) * S
        d.text((50 * S, y), a, font=F(FIB, 26), fill=(110, 110, 116, 255), anchor='lm')
        d.text((380 * S, y), b, font=F(FM, 40), fill=(24, 24, 28, 255), anchor='lm')
        d.line([(50 * S, y + 40 * S), (pw - 50 * S, y + 40 * S)], fill=(200, 200, 205, 255), width=2 * S)
    pegar_con_sombra(img, p, (W * 0.5, H * 0.57), -2, off=(24, 36), blur=40, opac=0.75)
    st = sello_ejemplo(None, 0, 0, 'DATOS FICTICIOS', -9, tam=50); img.alpha_composite(st, (int(W * 0.68 - st.width / 2), int(H * 0.82 - st.height / 2)))
    return titular(img, 'DATOS DE CIUDADANOS' if tipo == 'ciudadano' else 'DATOS FISCALES')


# ------------------------------------------------------------------ 51 · foro recreado (sin texto legible inventado)
def foro(u):
    img = fondo_foto('HABITACION_181093', 0.5, 0.35, (0.9, 0.9, 1.1))
    sw, sh = 1300 * S, 760 * S; pant = Image.new('RGBA', (sw, sh), (14, 16, 22, 255)); d = ImageDraw.Draw(pant)
    d.rectangle([0, 0, sw, 70 * S], fill=(28, 32, 42, 255)); d.text((30 * S, 35 * S), 'FORO · RECREACIÓN', font=F(FIB, 28), fill=(170, 180, 200, 255), anchor='lm')
    r = np.random.default_rng(4)
    for k in range(4):
        y0 = (100 + 160 * k) * S; activo = k == 2
        d.rounded_rectangle([30 * S, y0, sw - 30 * S, y0 + 140 * S], radius=14 * S, fill=(30, 36, 50, 255) if not activo else (52, 40, 30, 255), outline=(255, 204, 0, 255) if activo else (50, 56, 70, 255), width=3 * S)
        d.ellipse([50 * S, y0 + 22 * S, 106 * S, y0 + 78 * S], fill=(70, 76, 92, 255))
        for j in range(3):
            d.rounded_rectangle([130 * S, y0 + (26 + 32 * j) * S, (130 + r.integers(500, 1000)) * S, y0 + (44 + 32 * j) * S], radius=8 * S, fill=(90, 96, 112, 255) if not activo else (190, 170, 130, 255))
        if activo:
            likes = int(1200 * ease(u / 0.8))
            d.text((sw - 60 * S, y0 + 110 * S), f'♥ {likes:,}'.replace(',', '.'), font=F(FIB, 30), fill=(255, 204, 0, 255), anchor='rm')
    pegar_con_sombra(img, pant, (W / 2, H * 0.57), 0, off=(0, 30), blur=44, opac=0.8, contacto=False)
    return titular(img, 'Y PRESUME')


# ------------------------------------------------------------------ 52-53 · 90 de cada 100 (gráfico de unidades, más exacto que un mapa)
def noventa(u):
    img = B1.hormigon(H, W, 151, (52, 54, 60)) * luz_flexo(H, W, W * 0.5, H * 0.5, W * 0.6, 0.3, 1.1)[..., None]
    img = Image.fromarray(img.clip(0, 255).astype(np.uint8)).convert('RGBA')
    on = int(round(90 * ease(u / 0.85))); hf = int(92 * S)
    for k in range(100):
        c, f = k % 20, k // 20; x = W / 2 + (c - 9.5) * hf * 0.60; y = H * 0.52 + (f - 2) * hf * 1.18
        col = (215, 35, 35, 255) if k < on else (140, 140, 146, 255)
        fg = B1.figura(hf, col); pegar_con_sombra(img, fg, (x, y), 0, off=(3, 5), blur=5, opac=0.6, contacto=False)
    d = ImageDraw.Draw(img); d.text((W / 2, H * 0.86), f'{on} DE CADA 100 · SEGÚN LOS TITULARES DE LA ÉPOCA', font=F(FA, 54), fill=(240, 240, 240, 255), anchor='mm')
    return titular(img, 'DECÍA TENER LOS DATOS DEL 90 %')


# ------------------------------------------------------------------ 56 · préstamo, identidad y SMS (maquetas de ejemplo)
def movil_sms(texto_lineas):
    w, h = 520 * S, 1000 * S; m = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=70 * S, fill=(18, 18, 22, 255)); d.rounded_rectangle([22 * S, 22 * S, w - 22 * S, h - 22 * S], radius=54 * S, fill=(236, 238, 242, 255))
    d.text((w / 2, 90 * S), 'MENSAJES', font=F(FIB, 28), fill=(80, 80, 90, 255), anchor='mm')
    d.rounded_rectangle([50 * S, 160 * S, w - 50 * S, 560 * S], radius=30 * S, fill=(255, 255, 255, 255))
    for k, t_ in enumerate(texto_lineas): d.text((80 * S, (210 + 58 * k) * S), t_, font=F(FI, 30), fill=(30, 30, 34, 255), anchor='lm')
    return m


def suplantacion(u):
    img = mesa(47)
    # 1 · solicitud de préstamo de ejemplo
    p = papel(620 * S, 780 * S, (244, 242, 236), 81); d = ImageDraw.Draw(p)
    d.rectangle([0, 0, p.width, 90 * S], fill=(40, 44, 54, 255)); d.text((30 * S, 45 * S), 'SOLICITUD DE PRÉSTAMO', font=F(FIB, 32), fill=(255, 255, 255, 255), anchor='lm')
    for k, (a, b) in enumerate([('Nombre', 'Ciudadano Ejemplo'), ('DNI', 'XXXXXXXX-X'), ('Importe', '00.000 EUR'), ('Firma', '—')]):
        y = (170 + 120 * k) * S; d.text((40 * S, y), a, font=F(FIB, 24), fill=(110, 110, 116, 255), anchor='lm'); d.text((40 * S, y + 44 * S), b, font=F(FM, 36), fill=(24, 24, 28, 255), anchor='lm')
    pegar_con_sombra(img, p, (W * 0.20, H * 0.58), -4, off=(20, 30), blur=34, opac=0.7)
    # 2 · tarjeta de identidad ILUSTRATIVA (no el diseño del DNI)
    c = papel(700 * S, 440 * S, (226, 230, 236), 82); d = ImageDraw.Draw(c)
    d.text((30 * S, 50 * S), 'IDENTIDAD · EJEMPLO', font=F(FIB, 32), fill=(40, 44, 54, 255), anchor='lm')
    d.rectangle([30 * S, 100 * S, 230 * S, 360 * S], fill=(70, 72, 80, 255)); cx = 130 * S
    d.ellipse([cx - 44 * S, 140 * S, cx + 44 * S, 228 * S], fill=(30, 30, 34, 255)); d.pieslice([cx - 90 * S, 230 * S, cx + 90 * S, 420 * S], 180, 360, fill=(30, 30, 34, 255))
    for k, t_ in enumerate(['Ciudadano Ejemplo', 'XXXXXXXX-X', '00/00/0000']): d.text((270 * S, (150 + 70 * k) * S), t_, font=F(FM, 34), fill=(24, 24, 28, 255), anchor='lm')
    pegar_con_sombra(img, c, (W * 0.50, H * 0.50), 3, off=(20, 30), blur=34, opac=0.7)
    # 3 · SMS falso de «tu banco» (sin marca)
    s_ = movil_sms(['TU BANCO:', 'Hemos detectado un', 'acceso inusual.', 'Pulsa aquí para', 'verificar tu cuenta.'])
    pegar_con_sombra(img, s_.resize((int(s_.width * 0.78), int(s_.height * 0.78)), Image.LANCZOS), (W * 0.80, H * 0.58), -3, off=(20, 30), blur=34, opac=0.75, contacto=False)
    st = sello_ejemplo(None, 0, 0, 'EJEMPLOS FICTICIOS', -6, tam=48); img.alpha_composite(st, (int(W * 0.50 - st.width / 2), int(H * 0.86 - st.height / 2)))
    return titular(img, 'PRÉSTAMO · SUPLANTACIÓN · SMS')


# ------------------------------------------------------------------ 58 · mercado de datos (sin precios inventados)
def mercado(u):
    img = fondo_foto('DATOS_5364', 0.5, 0.28)
    sw, sh = 1400 * S, 720 * S; pant = Image.new('RGBA', (sw, sh), (12, 14, 20, 255)); d = ImageDraw.Draw(pant)
    d.rectangle([0, 0, sw, 70 * S], fill=(26, 30, 40, 255)); d.text((30 * S, 35 * S), 'MERCADO DE DATOS · RECREACIÓN', font=F(FIB, 28), fill=(170, 180, 200, 255), anchor='lm')
    lotes = [('LOTE A', 'nombres y DNI'), ('LOTE B', 'teléfonos'), ('LOTE C', 'direcciones'), ('LOTE D', 'datos bancarios')]
    vis = int(round(len(lotes) * ease(u / 0.7)))
    for k, (a, b) in enumerate(lotes[:max(1, vis)]):
        y0 = (100 + 150 * k) * S
        d.rounded_rectangle([30 * S, y0, sw - 30 * S, y0 + 130 * S], radius=14 * S, fill=(28, 34, 48, 255), outline=(60, 70, 90, 255), width=3 * S)
        d.text((60 * S, y0 + 45 * S), a, font=F(FA, 46), fill=(255, 255, 255, 255), anchor='lm'); d.text((60 * S, y0 + 95 * S), b, font=F(FI, 28), fill=(170, 185, 210, 255), anchor='lm')
        d.rounded_rectangle([sw - 330 * S, y0 + 35 * S, sw - 60 * S, y0 + 95 * S], radius=10 * S, fill=(255, 204, 0, 255)); d.text((sw - 195 * S, y0 + 65 * S), 'EN VENTA', font=F(FIB, 30), fill=(20, 20, 20, 255), anchor='mm')
    pegar_con_sombra(img, pant, (W / 2, H * 0.57), 0, off=(0, 30), blur=44, opac=0.8, contacto=False)
    return titular(img, 'SE COMPRAN Y SE VENDEN')


# ------------------------------------------------------------------ 62 · carné ficticio con sello FALSO
def carne(u):
    img = mesa(49)
    c = papel(860 * S, 540 * S, (222, 214, 236), 91); d = ImageDraw.Draw(c)
    d.text((40 * S, 60 * S), 'PERMISO DE CONDUCIR · FICTICIO', font=F(FIB, 34), fill=(50, 40, 70, 255), anchor='lm')
    d.rectangle([40 * S, 110 * S, 260 * S, 400 * S], fill=(70, 72, 80, 255)); cx = 150 * S
    d.ellipse([cx - 50 * S, 160 * S, cx + 50 * S, 260 * S], fill=(30, 30, 34, 255)); d.pieslice([cx - 100 * S, 262 * S, cx + 100 * S, 470 * S], 180, 360, fill=(30, 30, 34, 255))
    for k, t_ in enumerate(['Ciudadano Ejemplo', 'XXXXXXXX-X', 'Clase: X']): d.text((300 * S, (170 + 74 * k) * S), t_, font=F(FM, 36), fill=(24, 24, 28, 255), anchor='lm')
    ang = 4 - 10 * ease(u)
    pegar_con_sombra(img, c, (W / 2, H * 0.56), ang, off=(22, 34), blur=38, opac=0.75)
    if u > 0.35:
        st = sello_ejemplo(None, 0, 0, 'FALSO', -14, tam=110); img.alpha_composite(st, (int(W * 0.58 - st.width / 2), int(H * 0.60 - st.height / 2)))
    return titular(img, 'UN CARNÉ HECHO POR ÉL (SEGÚN LA PRENSA)', size=84)


# ------------------------------------------------------------------ 70 · carpeta «Operación Borraska»
def carpeta(u, titulo='OPERACIÓN BORRASKA', sub='Audiencia Nacional · mayo de 2025'):
    img = mesa(51); w, h = 1200 * S, 800 * S
    cp = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(cp)
    tono = np.array([205, 170, 110], np.float32); t = 0.9 + 0.1 * ruido(h, w, 30, 3, 61)
    base = Image.fromarray(np.dstack([(tono * t[..., None]).clip(0, 255), np.full((h, w), 255)]).astype(np.uint8), 'RGBA')
    m = Image.new('L', (w, h), 0); dm = ImageDraw.Draw(m); dm.rounded_rectangle([0, 60 * S, w, h], radius=18 * S, fill=255); dm.rounded_rectangle([40 * S, 0, 420 * S, 120 * S], radius=18 * S, fill=255)
    cp.paste(base, (0, 0), m); d = ImageDraw.Draw(cp)
    et = papel(760 * S, 220 * S, (246, 244, 236), 62); de = ImageDraw.Draw(et)
    de.text((40 * S, 80 * S), titulo, font=F(FA, 80), fill=(20, 20, 22, 255), anchor='lm'); de.text((40 * S, 160 * S), sub, font=F(FM, 32), fill=(70, 66, 60, 255), anchor='lm')
    cp.alpha_composite(et, (int(220 * S), int(300 * S)))
    pegar_con_sombra(img, cp, (W / 2, H * 0.58), -2, off=(24, 36), blur=40, opac=0.75)
    return titular(img, titulo)


if __name__ == '__main__':
    for nombre, f in [('B2_fila44_pnj.png', lambda: pnj(0.9)), ('B2_fila45_ficha_ciudadano.png', lambda: ficha_ficticia(0.9)),
                      ('B2_fila46_ficha_fiscal.png', lambda: ficha_ficticia(0.9, 'fiscal')), ('B2_fila51_foro.png', lambda: foro(0.9)),
                      ('B2_fila52_noventa.png', lambda: noventa(0.95)), ('B2_fila56_suplantacion.png', lambda: suplantacion(0.9)),
                      ('B2_fila58_mercado.png', lambda: mercado(0.9)), ('B2_fila62_carne.png', lambda: carne(0.9)), ('B2_fila70_carpeta.png', lambda: carpeta(0.9))]:
        salida(f(), nombre); print(nombre)
