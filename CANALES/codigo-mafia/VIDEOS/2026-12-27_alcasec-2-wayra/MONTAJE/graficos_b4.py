"""Gráficos propios · BLOQUE 4 (capítulos 3-5 y cierre) de Alcasec 2, con el nivel aprobado en los bloques 1-3:
materia real (corcho, papel, mesa, hormigón), pantallas dentro de un monitor o móvil, fotogramas reales cuando existen,
«RECREACIÓN» o «FICTICIO» visibles, ningún titular ni frase inventada y hechos con su fuente.
Uso: python3 graficos_b4.py  → MUESTRAS/B4_*.png
"""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import graficos_v2 as G
import graficos_b1 as B1
import graficos_b2 as B2
import graficos_b3 as B3
from graficos_v2 import S, W, H, F, FA, FI, FIB, FM, FMB, YEL, RED, ruido, luz_flexo, pegar_con_sombra, vineta, papel, brillo, tarjeta_foto
from graficos_b1 import ease, titular, hormigon, salida
from graficos_b2 import mesa, fondo_foto, pantalla_real, sello_ejemplo


def corcho_base(cx=0.5, cy=0.45):
    base = G.textura_corcho2(H, W) * luz_flexo(H, W, W * cx, H * cy, W * 0.55, 0.30, 1.22)[..., None] * np.array([1.0, 0.95, 0.86])
    return Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA')


def pin(img, x, y, col=(200, 30, 30)):
    pegar_con_sombra(img, G.chincheta(col), (x, y), 0, off=(6, 10), blur=6, opac=0.7, contacto=False)


# ------------------------------------------------------------------ 101 · 4 de diciembre de 2026 (calendario con el día rodeado)
def dia_clave(u, mes='DICIEMBRE 2026', dias=31, ini=1, dia=4, titulo='4 DE DICIEMBRE DE 2026'):
    fondo = hormigon(H, W, 191, (104, 106, 110)) * luz_flexo(H, W, W * 0.5, H * 0.38, W * 0.5, 0.32, 1.25)[..., None]
    img = Image.fromarray(fondo.clip(0, 255).astype(np.uint8)).convert('RGBA')
    pw, ph = 900 * S, 860 * S; p = papel(pw, ph, (246, 244, 238), 301); d = ImageDraw.Draw(p)
    d.rectangle([0, 0, pw, 150 * S], fill=(190, 28, 28, 255)); d.text((pw / 2, 78 * S), mes, font=F(FA, 80), fill=(255, 255, 255, 255), anchor='mm')
    for j, ds in enumerate('LMXJVSD'): d.text((80 * S + j * 122 * S, 205 * S), ds, font=F(FIB, 30), fill=(90, 90, 90, 255), anchor='mm')
    for n in range(dias):
        c = (n + ini) % 7; f = (n + ini) // 7; cx, cy = 80 * S + c * 122 * S, 290 * S + f * 104 * S
        d.text((cx, cy), str(n + 1), font=F(FIB, 42), fill=(30, 30, 30, 255), anchor='mm')
        if n + 1 == dia and u > 0.3:
            r = np.random.default_rng(4); t = ease((u - 0.3) / 0.4)
            for k in range(3):
                j = r.normal(0, 3 * S, 4); d.arc([cx - 56 * S + j[0], cy - 48 * S + j[1], cx + 56 * S + j[2], cy + 48 * S + j[3]], -90, -90 + 360 * t, fill=(205, 20, 20, 230), width=7 * S)
    pegar_con_sombra(img, p, (W / 2, H * 0.57), -2, off=(22, 32), blur=34, opac=0.72)
    return titular(img, titulo)


# ------------------------------------------------------------------ 97 / 159 · la celda como oficina: iconos que flotan sobre la celda real
def celda_oficina(u, iconos=(('MÓVIL', 'movil'), ('LA RED', 'sistema'), ('EL PUERTO', 'puerto')), titulo='UNA OFICINA EN UNA CELDA'):
    bg = G.fotograma('CELDA_202987', 0.4).resize((W, H), Image.LANCZOS)
    a = np.asarray(bg, np.float32) * 0.42 * np.array([0.85, 0.92, 1.1]); img = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA')
    bar = Image.new('RGBA', img.size, (0, 0, 0, 0)); db = ImageDraw.Draw(bar)  # barrotes en primer plano, desenfocados
    for k in range(7): x = W * (0.08 + 0.14 * k); db.rectangle([x - 18 * S, 0, x + 18 * S, H], fill=(14, 14, 16, 235))
    img.alpha_composite(bar.filter(ImageFilter.GaussianBlur(16 * S)))
    n = len(iconos); cx, cy = W / 2, H * 0.55
    lin = Image.new('RGBA', img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lin)
    pos = []
    for k in range(n):
        ang = -math.pi / 2 + 2 * math.pi * k / n; pos.append((cx + math.cos(ang) * 470 * S, cy + math.sin(ang) * 250 * S + 40 * S))
    vis = ease(u / 0.8)
    for k, p_ in enumerate(pos[:max(1, int(round(n * vis + 0.4)))]):
        dl.line([(cx, cy + 40 * S), p_], fill=(255, 204, 0, 150), width=5 * S)
    img.alpha_composite(brillo(lin, 14, 1.4)); img.alpha_composite(lin)
    centro = Image.new('RGBA', (int(260 * S), int(260 * S)), (0, 0, 0, 0)); dcen = ImageDraw.Draw(centro)
    dcen.ellipse([0, 0, centro.width - 1, centro.height - 1], fill=(14, 18, 28, 235), outline=(255, 204, 0, 255), width=6 * S)
    dcen.text((centro.width / 2, centro.height / 2), 'CELDA', font=F(FA, 64), fill=YEL + (255,), anchor='mm')
    pegar_con_sombra(img, centro, (cx, cy + 40 * S), 0, off=(0, 16), blur=24, opac=0.8, contacto=False)
    for k, ((t_, ic), p_) in enumerate(zip(iconos, pos)):
        if k >= max(1, int(round(n * vis + 0.4))): break
        b = Image.new('RGBA', (int(230 * S), int(230 * S)), (0, 0, 0, 0)); dbb = ImageDraw.Draw(b)
        dbb.rounded_rectangle([0, 0, b.width - 1, b.height - 1], radius=36 * S, fill=(20, 32, 52, 225), outline=(200, 220, 255, 170), width=4 * S)
        if ic:
            icn = G.icono(ic, 150); b.alpha_composite(icn, (int((b.width - icn.width) / 2), int(12 * S)))
            dbb.text((b.width / 2, b.height - 36 * S), t_, font=F(FA, 38), fill=(255, 255, 255, 255), anchor='mm')
        else:
            dbb.text((b.width / 2, b.height / 2), t_, font=F(FA, 56), fill=(255, 255, 255, 255), anchor='mm')
        pegar_con_sombra(img, b, p_, 0, off=(0, 18), blur=26, opac=0.75, contacto=False)
    img.alpha_composite(Image.new('RGBA', img.size, (0, 0, 0, 0)))
    d = ImageDraw.Draw(img); d.text((W - 44 * S, 40 * S), 'RECREACIÓN', font=F(FI, 26), fill=(255, 255, 255, 150), anchor='ra')
    return titular(img, titulo)


# ------------------------------------------------------------------ 166 / 197 · causa secreta: carpeta con sello
def secreto(u):
    img = mesa(57); w, h = 1200 * S, 800 * S
    cp = Image.new('RGBA', (w, h), (0, 0, 0, 0)); tono = np.array([205, 170, 110], np.float32); t = 0.9 + 0.1 * ruido(h, w, 30, 3, 71)
    base = Image.fromarray(np.dstack([(tono * t[..., None]).clip(0, 255), np.full((h, w), 255)]).astype(np.uint8), 'RGBA')
    m = Image.new('L', (w, h), 0); dm = ImageDraw.Draw(m); dm.rounded_rectangle([0, 60 * S, w, h], radius=18 * S, fill=255); dm.rounded_rectangle([40 * S, 0, 420 * S, 120 * S], radius=18 * S, fill=255)
    cp.paste(base, (0, 0), m)
    et = papel(700 * S, 180 * S, (246, 244, 236), 72); de = ImageDraw.Draw(et)
    de.text((40 * S, 70 * S), 'CAUSA · OPERACIÓN WAYRA', font=F(FA, 60), fill=(20, 20, 22, 255), anchor='lm'); de.text((40 * S, 136 * S), 'Audiencia Nacional · pieza separada', font=F(FM, 30), fill=(70, 66, 60, 255), anchor='lm')
    cp.alpha_composite(et, (int(250 * S), int(200 * S)))
    pegar_con_sombra(img, cp, (W / 2, H * 0.58), -2, off=(24, 36), blur=40, opac=0.75)
    if u > 0.35:
        st = sello_ejemplo(None, 0, 0, 'SECRETO', -12, col=(205, 25, 25, 235), tam=120); sc = 1.25 - 0.25 * ease((u - 0.35) / 0.15)
        st = st.resize((int(st.width * sc), int(st.height * sc)), Image.LANCZOS); img.alpha_composite(st, (int(W * 0.55 - st.width / 2), int(H * 0.66 - st.height / 2)))
    return titular(img, 'LA CAUSA ES SECRETA')


# ------------------------------------------------------------------ 165-171 · lo que no sabemos (libreta con preguntas a mano)
def preguntas(u):
    img = mesa(59); pw, ph = 1000 * S, 860 * S; p = papel(pw, ph, (247, 245, 236), 311, 0.02); d = ImageDraw.Draw(p)
    for k in range(18): d.line([(0, (120 + 42 * k) * S), (pw, (120 + 42 * k) * S)], fill=(150, 175, 210, 120), width=2 * S)
    d.line([(110 * S, 0), (110 * S, ph)], fill=(210, 80, 80, 150), width=3 * S)
    for k in range(9): d.ellipse([28 * S, (60 + 90 * k) * S, 58 * S, (90 + 90 * k) * S], fill=(60, 50, 40, 255))  # espiral
    d.text((140 * S, 86 * S), 'LO QUE NO SABEMOS', font=F(FA, 60), fill=(25, 25, 28, 255), anchor='lm')
    qs = ['¿Cómo entró el móvil en la celda?', '¿Qué organizaciones pagaron, si alguna?', '¿Qué puerto era? (la nota no lo dice)', '¿Completaron otras operaciones?']
    n = int(round(len(qs) * ease(u / 0.85)))
    for k, q in enumerate(qs[:max(1, n)]): d.text((150 * S, (210 + 120 * k) * S), q, font=F(FMB, 33), fill=(30, 40, 110, 255), anchor='lm')
    pegar_con_sombra(img, p, (W / 2, H * 0.58), 1.5, off=(22, 34), blur=36, opac=0.72)
    return titular(img, 'HAY QUE SER HONESTOS')


# ------------------------------------------------------------------ 176 · el plan se frustró (sistema congelado + sello)
def frustrado(u):
    p, d, sw, sh = B3.pantalla_vacia(titulo='GESTIÓN DE CONTENEDORES · RECREACIÓN')
    for k in range(6):
        y = (140 + 95 * k) * S; d.rectangle([20 * S, y - 38 * S, sw - 20 * S, y + 38 * S], fill=(20, 24, 34, 255) if k % 2 else (16, 19, 27, 255))
        d.text((40 * S, y), f'XXXU 00000{k + 1} 0', font=F(B3.MONO, 28), fill=(160, 170, 185, 255), anchor='lm')
    gris = Image.new('RGBA', p.size, (30, 30, 36, int(170 * ease((u - 0.2) / 0.3)))); p.alpha_composite(gris)
    if u > 0.45:
        st = sello_ejemplo(None, 0, 0, 'FRUSTRADO', -10, col=(220, 30, 30, 240), tam=120); p.alpha_composite(st, (int(sw / 2 - st.width / 2), int(sh / 2 - st.height / 2)))
    img = titular(pantalla_real(p), 'EL PLAN SE FRUSTRÓ ANTES')
    ImageDraw.Draw(img).text((W / 2, 178 * S), 'según El Independiente (12/12/2026)', font=F(FIB, 30), fill=YEL + (255,), anchor='mm')
    return img


# ------------------------------------------------------------------ 178-180 · el acceso existía, el plan existía, lo pararon (tres fichas)
def recapitulacion(u):
    img = corcho_base()
    fichas = [('EL ACCESO', 'existía', (40, 150, 70)), ('EL PLAN', 'existía', (40, 150, 70)), ('LO PARARON', 'antes', (205, 25, 25))]
    vis = int(round(3 * ease(u / 0.85)))
    for k, (a_, b_, col) in enumerate(fichas[:max(1, vis)]):
        w, h = 470 * S, 330 * S; f = papel(w, h, (244, 238, 222), 320 + k); d = ImageDraw.Draw(f)
        d.text((w / 2, 120 * S), a_, font=F(FA, 74), fill=(22, 22, 24, 255), anchor='mm'); d.text((w / 2, 210 * S), b_, font=F(FM, 40), fill=(60, 56, 50, 255), anchor='mm')
        d.rounded_rectangle([w / 2 - 90 * S, 250 * S, w / 2 + 90 * S, 300 * S], radius=10 * S, fill=col + (255,))
        d.text((w / 2, 275 * S), 'SÍ' if k < 2 else 'STOP', font=F(FIB, 30), fill=(255, 255, 255, 255), anchor='mm')
        x = W * (0.22 + 0.28 * k); pegar_con_sombra(img, f, (x, H * 0.56), (-3, 2, -1)[k], off=(18, 28), blur=28, opac=0.7); pin(img, x, H * 0.56 - 150 * S)
    return titular(vineta(img, 1.0), 'LO QUE SÍ SE HA PUBLICADO')


# ------------------------------------------------------------------ 168 · dos móviles en dos celdas contiguas (pantalla partida)
def dos_moviles(u):
    a = G.fotograma('CELDA_202987', 0.35); b = G.fotograma('MOVIL2_169445', 0.5)
    img = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    for k, fr in enumerate((a, b)):
        t = tarjeta_foto(fr, int(W * 0.46), int(H * 0.66), (200, 220, 255, 140) if k == 0 else (255, 204, 0, 255), k)
        pegar_con_sombra(img, t, (W * (0.26 + 0.48 * k), H * 0.56), 0, off=(0, 30), blur=40, opac=0.8, contacto=False)
        d = ImageDraw.Draw(img); d.text((W * (0.26 + 0.48 * k), H * 0.94), ('SU CELDA', 'LA CELDA DE AL LADO')[k], font=F(FA, 54), fill=(255, 255, 255, 255) if k == 0 else YEL + (255,), anchor='mm')
    ImageDraw.Draw(img).text((W - 44 * S, 40 * S), 'RECREACIÓN', font=F(FI, 26), fill=(255, 255, 255, 150), anchor='ra')
    img = titular(img, 'UN SEGUNDO MÓVIL')
    ImageDraw.Draw(img).text((W / 2, 178 * S), 'según El Independiente (05/12/2026)', font=F(FIB, 30), fill=YEL + (255,), anchor='mm')
    return img


# ------------------------------------------------------------------ 185 / 192 · la leyenda: recortes que se apagan (sin titulares inventados)
def leyenda(u, apagar=False):
    img = corcho_base(); r = np.random.default_rng(14)
    for k in range(9):
        w, h = int((360 + r.integers(0, 140)) * S), int((220 + r.integers(0, 90)) * S); rc = papel(w, h, (226, 222, 210), 330 + k, 0.05); d = ImageDraw.Draw(rc)
        d.text((24 * S, 50 * S), 'ALCASEC', font=F(FA, 58), fill=(16, 16, 16, 255), anchor='lm')
        for c in range(2):
            for j in range(5):
                d.line([((24 + c * (w / S / 2)) * S, (100 + 22 * j) * S), ((24 + c * (w / S / 2) + w / S / 2 - 50) * S, (100 + 22 * j) * S)], fill=(90, 90, 90, 200), width=5 * S)
        if apagar:
            t = ease((u - k * 0.06) / 0.4); a = np.asarray(rc, np.float32); a[..., :3] *= 1 - 0.75 * t; rc = Image.fromarray(a.astype(np.uint8))
        x, y = W * (0.18 + 0.32 * (k % 3)) + r.normal(0, 40) * S, H * (0.32 + 0.26 * (k // 3)) + r.normal(0, 20) * S
        pegar_con_sombra(img, rc, (x, y), r.normal(0, 8), off=(14, 22), blur=22, opac=0.65); pin(img, x, y - h / 2 + 16 * S)
    return titular(vineta(img, 1.0), 'SE ACABÓ LA GRACIA' if apagar else 'EL CHAVAL IMPOSIBLE DE PILLAR')


# ------------------------------------------------------------------ 201-202 · encuesta y comentarios
def encuesta(u):
    img = fondo_foto('PUERTO_N_380829', 0.5, 0.26)
    w, h = 1300 * S, 620 * S; c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=36 * S, fill=(16, 22, 34, 235), outline=(200, 220, 255, 140), width=4 * S)
    d.text((60 * S, 90 * S), 'TU OPINIÓN', font=F(FIB, 32), fill=(170, 185, 210, 255), anchor='lm')
    d.text((60 * S, 170 * S), '¿Qué harías tú?', font=F(FA, 70), fill=(255, 255, 255, 255), anchor='lm')
    for k, (letra, txt) in enumerate([('A', 'Proteger más los sistemas de los puertos'), ('B', 'Fue un caso aislado')]):
        y = (290 + 140 * k) * S; sel = k == 0 and u > 0.6
        d.rounded_rectangle([60 * S, y, w - 60 * S, y + 110 * S], radius=20 * S, fill=(52, 44, 20, 255) if sel else (26, 34, 50, 255), outline=(255, 204, 0, 255) if sel else (60, 74, 100, 255), width=4 * S)
        d.text((110 * S, y + 55 * S), letra, font=F(FA, 60), fill=YEL + (255,), anchor='mm'); d.text((170 * S, y + 55 * S), txt, font=F(FIB, 38), fill=(240, 240, 245, 255), anchor='lm')
    pegar_con_sombra(img, c, (W / 2, H * 0.56), 0, off=(0, 30), blur=44, opac=0.8, contacto=False)
    return titular(img, 'TE LEO EN LOS COMENTARIOS')




# ================================================================== retoques de legibilidad (Operaciones, 27/12)
def preguntas(u):
    """Cada pregunta entra una a una con la voz, grande, y la cámara se sitúa sobre la línea que se escribe."""
    img = mesa(59); pw, ph = 1500 * S, 1100 * S; p = papel(pw, ph, (247, 245, 236), 311, 0.02); d = ImageDraw.Draw(p)
    for k in range(18): d.line([(0, (140 + 56 * k) * S), (pw, (140 + 56 * k) * S)], fill=(150, 175, 210, 120), width=2 * S)
    d.line([(130 * S, 0), (130 * S, ph)], fill=(210, 80, 80, 150), width=3 * S)
    for k in range(11): d.ellipse([34 * S, (60 + 96 * k) * S, 70 * S, (96 + 96 * k) * S], fill=(60, 50, 40, 255))
    d.text((170 * S, 96 * S), 'LO QUE NO SABEMOS', font=F(FA, 72), fill=(25, 25, 28, 255), anchor='lm')
    qs = ['¿Cómo entró el móvil en la celda?', '¿Qué organizaciones pagaron, si alguna?', '¿Qué puerto era? (la nota no lo dice)', '¿Completaron otras operaciones?']
    tot = u * len(qs); k_act = min(len(qs) - 1, int(tot)); frac = tot - int(tot)
    for k, q in enumerate(qs[:k_act + 1]):
        txt = q if k < k_act else q[:max(1, int(len(q) * min(1, frac * 1.4)))]
        d.text((180 * S, (260 + 168 * k) * S), txt, font=F(FMB, 52), fill=(30, 40, 110, 255), anchor='lm')
    pegar_con_sombra(img, p, (W / 2, H * 0.60), 1.0, off=(22, 34), blur=36, opac=0.72)
    # cámara: encuadre sobre la línea que se está escribiendo
    ly = H * 0.60 - ph / 2 + (260 + 168 * k_act) * S; z = 1.3; w2, h2 = W / z, H / z
    cx = W / 2 + 40 * S; cy = min(max(ly + 20 * S - 0 * S, h2 / 2), H - h2 / 2) - 90 * S
    img = img.crop((int(cx - w2 / 2), int(cy - h2 / 2), int(cx + w2 / 2), int(cy + h2 / 2))).resize((W, H), Image.LANCZOS)
    return titular(img, 'LO QUE NO SABEMOS')


def frustrado(u):
    """La terminal se ve con claridad, se congela (cursor parado, filas que se apagan, viraje a rojo) y después cae el sello."""
    p, d, sw, sh = B3.pantalla_vacia(titulo='GESTIÓN DE CONTENEDORES · RECREACIÓN')
    p = Image.new('RGBA', p.size, (22, 28, 40, 255)); d = ImageDraw.Draw(p)
    d.rectangle([0, 0, sw, 70 * S], fill=(34, 40, 54, 255)); d.text((30 * S, 35 * S), 'GESTIÓN DE CONTENEDORES · RECREACIÓN', font=F(FIB, 28), fill=(190, 200, 220, 255), anchor='lm')
    filas = [('XXXU 000001 0', 'Fruta', 'Conductor A'), ('XXXU 000002 0', 'Textil', 'Conductor B'), ('XXXU 000003 0', 'Plátanos', 'Conductor X'), ('XXXU 000004 0', 'Café', 'Conductor D'), ('XXXU 000005 0', 'Maquinaria', 'Conductor E')]
    for k, (a, b, c) in enumerate(filas):
        y = (150 + 105 * k) * S; sel = k == 2
        d.rectangle([20 * S, y - 42 * S, sw - 20 * S, y + 42 * S], fill=(70, 50, 24, 255) if sel else ((30, 36, 50, 255) if k % 2 else (26, 32, 44, 255)))
        for x, v in ((40, a), (520, b), (900, c)): d.text((x * S, y), v, font=F(B3.MONO, 32), fill=YEL + (255,) if sel and x == 900 else (230, 236, 245, 255), anchor='lm')
    d.rectangle([1250 * S, (150 + 210 - 26) * S, 1262 * S, (150 + 210 + 26) * S], fill=(255, 255, 255, 255))  # cursor parado
    fr = ease((u - 0.15) / 0.35)  # congelación: desaturación, líneas de error y viraje a rojo
    if fr > 0:
        a = np.asarray(p, np.float32); g = a[..., :3].mean(-1, keepdims=True); a[..., :3] = a[..., :3] * (1 - 0.6 * fr) + g * 0.6 * fr
        a[..., 0] = np.minimum(255, a[..., 0] + 70 * fr); a[..., 1] *= 1 - 0.25 * fr; a[..., 2] *= 1 - 0.3 * fr
        p = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(p)
        r = np.random.default_rng(7)
        for k in range(int(10 * fr)): yy = r.integers(80, int(sh / S) - 20) * S; d.line([(0, yy), (sw, yy)], fill=(255, 80, 80, 90), width=3 * S)
        d.rounded_rectangle([sw / 2 - 330 * S, sh - 120 * S, sw / 2 + 330 * S, sh - 50 * S], radius=12 * S, fill=(170, 30, 30, int(230 * fr)))
        d.text((sw / 2, sh - 85 * S), 'SISTEMA NO RESPONDE', font=F(FIB, 32), fill=(255, 255, 255, int(255 * fr)), anchor='mm')
    if u > 0.6:
        st = sello_ejemplo(None, 0, 0, 'FRUSTRADO', -10, col=(230, 30, 30, 245), tam=130); p.alpha_composite(st, (int(sw / 2 - st.width / 2), int(sh / 2 - st.height / 2 - 40 * S)))
    im = pantalla_real(p); z = 1.25; cx, cy = W * 0.53, H * 0.54; w2, h2 = W / z, H / z
    im = im.crop((int(cx - w2 / 2), int(cy - h2 / 2), int(cx + w2 / 2), int(cy + h2 / 2))).resize((W, H), Image.LANCZOS)
    img = titular(im, 'EL PLAN SE FRUSTRÓ ANTES')
    ImageDraw.Draw(img).text((W / 2, 178 * S), 'según El Independiente (12/12/2026)', font=F(FIB, 30), fill=YEL + (255,), anchor='mm')
    return img


if __name__ == '__main__':
    for nombre, f in [('B4_fila101_dia_clave.png', lambda: dia_clave(0.9)), ('B4_fila97_celda_oficina.png', lambda: celda_oficina(0.95)),
                      ('B4_fila159_droga_puerto_dinero.png', lambda: celda_oficina(0.95, (('DROGA', None), ('PUERTO', 'puerto'), ('DINERO', None)), 'DROGA · PUERTO · DINERO')),
                      ('B4_fila166_secreto.png', lambda: secreto(0.9)), ('B4_fila165_preguntas.png', lambda: preguntas(0.95)), ('B4_fila176_frustrado.png', lambda: frustrado(0.9)),
                      ('B4_fila178_recapitulacion.png', lambda: recapitulacion(0.95)), ('B4_fila168_dos_moviles.png', lambda: dos_moviles(0.9)),
                      ('B4_fila185_leyenda.png', lambda: leyenda(0.5)), ('B4_fila192_leyenda_apagada.png', lambda: leyenda(0.9, True)), ('B4_fila201_encuesta.png', lambda: encuesta(0.9))]:
        salida(f(), nombre); print(nombre)
