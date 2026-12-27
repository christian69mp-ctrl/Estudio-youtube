"""Gráficos propios · BLOQUE 5 (integración del montaje v10 de Alcasec 2): versiones ANIMADAS y parametrizables de las
muestras aprobadas M1 (tablero), M2 (diagrama) y M3 v3 (ficha «lo que dice la nota»), más piezas pequeñas que pide el
guion visual (iconos, pantalla partida, red, líneas de tiempo, superposiciones sobre clip). Mismo lenguaje visual.
Cada función devuelve una imagen RGB(A) a W×H (escala S de graficos_v2; el montaje usa GRAF_S=1)."""
import os, math, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import graficos_v2 as G
import graficos_b1 as B1
import graficos_b2 as B2
from graficos_v2 import (S, W, H, F, FA, FI, FIB, FM, FMB, YEL, RED, ruido, luz_flexo, pegar_con_sombra, vineta, papel, brillo,
                         icono, tarjeta_foto, ficha_indice, polaroid, nota_adhesiva, recorte_prensa, foto_impresa, chincheta, hilo, partir)
from graficos_b1 import ease, titular

AQUI = os.path.dirname(os.path.abspath(__file__))


@functools.lru_cache(maxsize=64)
def foto(clip, pos=0.5):
    if clip.endswith('.jpg'):
        return Image.open(os.path.join(AQUI, '..', 'MATERIAL', 'fotos', clip)).convert('RGB')
    return G.fotograma(clip, pos)


@functools.lru_cache(maxsize=4)
def _corcho(seed=0):
    base = G.textura_corcho2(int(H * 1.3), int(W * 1.3)) * luz_flexo(int(H * 1.3), int(W * 1.3), W * 0.62, H * 0.5, W * 0.7, 0.30, 1.22)[..., None]
    base *= np.array([1.0, 0.95, 0.86])
    return Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA')


# ------------------------------------------------------------------ M1 animado · el tablero del caso
# (clave, constructor, posición relativa en el tablero grande 1.3×, ángulo)
def _mapa_ruta():
    p = os.path.join(AQUI, 'FILAS', 'mapa_atl.png')
    mapa = Image.open(p).convert('RGB') if os.path.exists(p) else Image.new('RGB', (1200, 700), (20, 30, 44))
    a_ = np.asarray(mapa, np.float32); a_ = 40 + a_ * 1.9; mapa = Image.fromarray(a_.clip(0, 255).astype(np.uint8)); dmp = ImageDraw.Draw(mapa)
    mw, mh = mapa.size; ruta = [(0.20, 0.78), (0.33, 0.50), (0.78, 0.30)]
    dmp.line([(x * mw, y * mh) for x, y in ruta], fill=(220, 30, 30), width=max(4, mw // 160), joint='curve')
    for x, y in ruta: dmp.ellipse([x * mw - mw / 80, y * mh - mw / 80, x * mw + mw / 80, y * mh + mw / 80], fill=(255, 210, 0))
    return mapa


PIEZAS = {
    'ALCASEC': (lambda: polaroid('ALCASEC', 'J. L. Huertas · apodo', 5), (0.50, 0.50), 2),
    'ESTREMERA': (lambda: ficha_indice('ESTREMERA', 'prisión · módulos 5 y 6', 1), (0.22, 0.30), -5),
    'CELDA': (lambda: ficha_indice('UNA CELDA', 'y un móvil escondido', 11), (0.22, 0.62), 4),
    'HUERTAS': (lambda: ficha_indice('J. L. HUERTAS', '18 años · octubre de 2022', 12), (0.36, 0.16), -3),
    'PNJ': (lambda: nota_adhesiva([('PUNTO NEUTRO', FA, 50), ('JUDICIAL', FA, 50), ('oct. 2022', FM, 30)], 2), (0.78, 0.24), 6),
    'DETENCIONES': (lambda: recorte_prensa('DETENIDO', 'detenciones · 2022-2025', 13), (0.64, 0.12), -4),
    'BORRASKA': (lambda: ficha_indice('BORRASKA', 'Audiencia Nacional · mayo 2025', 14), (0.80, 0.52), 3),
    'MARTINEZ': (lambda: polaroid('F. MARTÍNEZ', 'ex n.º 2 de Interior', 15), (0.93, 0.30), -4),
    'VALYRIO': (lambda: ficha_indice('VALYRIO', 'detenido en Andorra', 16), (0.95, 0.74), 5),
    'MOLINA': (lambda: ficha_indice('A. MOLINA', 'prisión provisional', 17), (0.70, 0.80), -6),
    'NUEVE': (lambda: nota_adhesiva([('9.ª', FA, 96), ('detención', FM, 34), ('según El Independiente', FM, 22)], 18), (0.64, 0.40), -7),
    'WAYRA': (lambda: recorte_prensa('7 DETENIDOS', 'Madrid y Cantabria · 04/12/2026', 3), (0.30, 0.84), 3),
    'MADRE': (lambda: ficha_indice('SU MADRE', 'detenida · según la prensa', 19), (0.10, 0.84), -4),
    'NOVIA': (lambda: ficha_indice('SU NOVIA', 'detenida · según la prensa', 20), (0.12, 0.50), 5),
    'TV': (lambda: ficha_indice('COLABORADOR TV', 'falsedad doc. · en libertad', 21), (0.44, 0.92), -2),
    'PUERTO': (lambda: ficha_indice('EL PUERTO', 'acceso a la intranet', 22), (0.56, 0.72), 4),
    'PLATANOS': (lambda: foto_impresa(_mapa_ruta(), 520 * S, 360 * S, 'Ecuador › Jamaica › Barcelona', 4), (0.86, 0.90), -4),
    'BOCAABAJO': (lambda: papel(470 * S, 290 * S, (205, 196, 176), 23, 0.04), (0.42, 0.40), 3),
    'FINAL': (lambda: ficha_indice('CÓMO ACABÓ', 'el plan se frustró antes', 24), (0.42, 0.40), 3),
    'PIEZA': (lambda: ficha_indice('PIEZA SEPARADA', 'narcotráfico · falsedad doc.', 25), (0.30, 0.10), -3),
}
HILOS = [('ALCASEC', 'ESTREMERA'), ('ESTREMERA', 'CELDA'), ('ALCASEC', 'HUERTAS'), ('HUERTAS', 'PNJ'), ('ALCASEC', 'BORRASKA'), ('BORRASKA', 'MARTINEZ'),
         ('BORRASKA', 'VALYRIO'), ('BORRASKA', 'MOLINA'), ('CELDA', 'WAYRA'), ('WAYRA', 'MADRE'), ('WAYRA', 'NOVIA'), ('ALCASEC', 'PUERTO'), ('PUERTO', 'PLATANOS'),
         ('ALCASEC', 'DETENCIONES'), ('WAYRA', 'TV'), ('ALCASEC', 'PIEZA')]


@functools.lru_cache(maxsize=48)
def _pieza(k):
    return PIEZAS[k][0]()


@functools.lru_cache(maxsize=24)
def tablero_png(visibles, foco):
    """Tablero 1.3× con las piezas visibles; las que no están en foco, algo desenfocadas (profundidad de campo)."""
    img = _corcho().copy(); BW, BH = img.size
    lejos = Image.new('RGBA', img.size, (0, 0, 0, 0)); cerca = Image.new('RGBA', img.size, (0, 0, 0, 0)); pins = {}
    for k in visibles:
        cap = _pieza(k); (rx, ry), ang = PIEZAS[k][1], PIEZAS[k][2]; c = (rx * BW, ry * BH)
        enfoque = (not foco) or k in foco
        pegar_con_sombra(cerca if enfoque else lejos, cap, c, ang, off=(18, 28), blur=26, opac=0.72)
        pins[k] = (c[0], c[1] - cap.height / 2 + 22 * S)
    img.alpha_composite(lejos.filter(ImageFilter.GaussianBlur(2.4 * S)))
    capa = Image.new('RGBA', img.size, (0, 0, 0, 0)); dh = ImageDraw.Draw(capa)
    for a, b in HILOS:
        if a in pins and b in pins: hilo(dh, pins[a], pins[b], sag=40, grosor=4)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 255)); sh.putalpha(capa.split()[-1].point(lambda v: int(v * 0.45)))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5 * S)), (9 * S, 16 * S)); img.alpha_composite(capa); img.alpha_composite(cerca)
    for k, p in pins.items():
        pegar_con_sombra(img, chincheta((200, 30, 30) if (foco and k in foco) else (40, 90, 200)), p, 0, off=(6, 10), blur=6, opac=0.7, contacto=False)
    return img, {k: (PIEZAS[k][1][0] * BW, PIEZAS[k][1][1] * BH) for k in visibles}


def tablero(u, visibles, foco=(), titulo=None, circulo=True, nueva=None):
    """Cámara sobre el tablero: empujón del 4 % hacia el foco; el círculo de rotulador se dibuja en 0,4 del plano."""
    visibles = tuple(visibles); foco = tuple(foco)
    base, pos = tablero_png(visibles, foco)
    BW, BH = base.size
    if foco:
        fx = sum(pos[k][0] for k in foco) / len(foco); fy = sum(pos[k][1] for k in foco) / len(foco); z = 1.18 + 0.06 * ease(u)
    else:
        fx, fy = BW * 0.5 + 60 * S * math.sin(u * 2), BH * 0.5; z = 1.30 + 0.06 * u
    cw, ch = BW / z, BH / z
    cx = min(max(fx, cw / 2), BW - cw / 2); cy = min(max(fy, ch / 2), BH - ch / 2)
    img = base.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((W, H), Image.BILINEAR)
    if foco and circulo:
        d = ImageDraw.Draw(img); r = np.random.default_rng(8); kk = ease((u - 0.1) / 0.4)
        for k in foco:
            px = (pos[k][0] - (cx - cw / 2)) * W / cw; py = (pos[k][1] - (cy - ch / 2)) * H / ch
            cap = _pieza(k); rw = cap.width * W / cw * 0.62; rh = cap.height * H / ch * 0.62
            if kk > 0:
                for j in range(2):
                    jj = r.normal(0, 3 * S, 2)
                    d.arc([px - rw + jj[0], py - rh + jj[1], px + rw + jj[0], py + rh + jj[1]], -100, -100 + 360 * kk, fill=(205, 20, 20, 225), width=6 * S)
    img = vineta(img, 0.9).convert('RGBA')
    if titulo: img = titular(img, titulo)
    return img


# ------------------------------------------------------------------ M3 v3 animado · «lo que dice…» (ficha del canal, no documento oficial)
def nota(u, titulo, fuente, filas, clave, rodear=None, cabecera='LO QUE DICE LA NOTA', etiqueta='RESUMEN', scroll=False):
    img = _corcho().crop((0, 0, W, H)).copy()
    lejos = Image.new('RGBA', img.size, (0, 0, 0, 0))
    pegar_con_sombra(lejos, recorte_prensa('7 DETENIDOS', 'Madrid y Cantabria', 3), (W * 0.10, H * 0.30), -6, opac=0.6)
    pegar_con_sombra(lejos, _pieza('ALCASEC'), (W * 0.92, H * 0.72), 7, opac=0.6)
    img.alpha_composite(lejos.filter(ImageFilter.GaussianBlur(4 * S)))
    fw, fh = 1240 * S, 660 * S; fi = papel(fw, fh, (244, 238, 222), 61, 0.03); d = ImageDraw.Draw(fi)
    for k in range(14): d.line([(0, (210 + 40 * k) * S), (fw, (210 + 40 * k) * S)], fill=(150, 175, 210, 110), width=2 * S)
    d.line([(90 * S, 0), (90 * S, fh)], fill=(210, 80, 80, 150), width=3 * S)
    d.rectangle([0, 0, fw, 118 * S], fill=(26, 26, 30, 255))
    d.text((120 * S, 60 * S), cabecera, font=F(FA, 62), fill=(255, 255, 255, 255), anchor='lm')
    d.text((fw - 40 * S, 60 * S), etiqueta, font=F(FIB, 30), fill=(255, 204, 0, 255), anchor='rm')
    d.text((120 * S, 166 * S), fuente, font=F(FIB, 28), fill=(120, 40, 40, 255), anchor='lm')
    fn = F(FM, 34); fb = F(FMB, 36); x = 120 * S; ancho = fw - x - 60 * S; y = 250 * S
    for t in filas:
        for ln in partir(t, fn, ancho, d):
            d.text((x, y), ln, font=fn, fill=(38, 38, 40, 255), anchor='lm'); y += 56 * S
        y += 6 * S
    y += 20 * S
    lineas = []
    for c_ in ([clave] if isinstance(clave, str) else clave):
        lineas += partir(c_, fb, ancho, d)
    capa = Image.new('RGBA', fi.size, (0, 0, 0, 0)); dm = ImageDraw.Draw(capa); r = np.random.default_rng(5)
    n = len(lineas)
    for k, ln in enumerate(lineas):
        wl = d.textlength(ln, font=fb) * ease((u * 1.25 - 0.12 - k * 0.55 / max(1, n)) / (0.5 / max(1, n)))
        yy = y + k * 60 * S
        if wl > 1:
            for j in range(5):
                o = r.normal(0, 2 * S); dm.line([(x - 10 * S, yy + o), (x + wl + 12 * S, yy + o + r.normal(0, 3 * S))], fill=(255, 224, 30, 70), width=44 * S)
    fi.alpha_composite(capa.filter(ImageFilter.GaussianBlur(1.2 * S))); d = ImageDraw.Draw(fi)
    cpos = None
    for k, ln in enumerate(lineas):
        yy = y + k * 60 * S; d.text((x, yy), ln, font=fb, fill=(18, 18, 20, 255), anchor='lm')
        if rodear and rodear in ln:
            x0 = x + d.textlength(ln.split(rodear)[0], font=fb); x1 = x0 + d.textlength(rodear, font=fb); cpos = (x0, x1, yy)
    if cpos and u > 0.55:
        kk = ease((u - 0.55) / 0.3); x0, x1, yy = cpos
        for j in range(3):
            jj = r.normal(0, 3 * S, 4); d.arc([x0 - 22 * S + jj[0], yy - 40 * S + jj[1], x1 + 22 * S + jj[2], yy + 40 * S + jj[3]], -100, -100 + 360 * kk, fill=(200, 22, 22, 225), width=6 * S)
    cy = H * 0.56 - (120 * S * ease(u) if scroll else 0)
    pegar_con_sombra(img, fi, (W * 0.50, cy), -1.5, off=(22, 34), blur=34, opac=0.75)
    for p_ in [(W * 0.50 - 560 * S, cy - fh / 2 + 20 * S), (W * 0.50 + 560 * S, cy - fh / 2 + 4 * S)]:
        pegar_con_sombra(img, chincheta((200, 30, 30)), p_, 0, off=(6, 10), blur=6, opac=0.7, contacto=False)
    z = 1.0 + 0.05 * ease(u)
    if z > 1.001:
        cw, ch = W / z, H / z; img = img.crop((int((W - cw) / 2), int((H - ch) / 2 + 30 * S), int((W + cw) / 2), int((H + ch) / 2 + 30 * S))).resize((W, H), Image.BILINEAR)
    img = vineta(img, 1.0).convert('RGBA')
    return titular(img, titulo) if titulo else img


# ------------------------------------------------------------------ M2 animado · MÓVIL → SISTEMA → PUERTO
def diagrama(u, encendido=False):
    bg = foto('PUERTO_N_380829', 0.5).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(14 * S))
    a = np.asarray(bg, np.float32) * 0.32 * np.array([0.75, 0.9, 1.15]); img = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA')
    fotos = [foto('CELDA_202987', 0.4), foto('PANTALLA_391370', 0.5), foto('GRUAS_AMANECER_360823', 0.5)]
    nodos = [('movil', 'EL MÓVIL', 'una celda de Estremera'), ('sistema', 'EL SISTEMA', 'la intranet de la terminal'), ('puerto', 'EL PUERTO', 'contenedores y conductores')]
    xs = [W * 0.18, W * 0.50, W * 0.82]; cy = H * 0.50; tw, th = 420 * S, 300 * S
    vis = [ease((u - 0.30 * k) / 0.25) for k in range(3)] if not encendido else [1, 1, 1]
    pulso = ease(u / 0.85) if encendido else None
    flujo = Image.new('RGBA', img.size, (0, 0, 0, 0)); df = ImageDraw.Draw(flujo)
    for j, (a_, b_) in enumerate(((xs[0], xs[1]), (xs[1], xs[2]))):
        if vis[j + 1] <= 0: continue
        x0, x1 = a_ + tw / 2 + 14 * S, b_ - tw / 2 - 14 * S; x1v = x0 + (x1 - x0) * vis[j + 1]
        df.line([(x0, cy), (x1v, cy)], fill=(255, 204, 0, 90), width=4 * S)
        for k in range(int((x1v - x0) / (34 * S))):
            xx = x0 + k * 34 * S; df.line([(xx, cy), (xx + 16 * S, cy)], fill=(255, 214, 40, 255), width=8 * S)
    if pulso is not None:
        tot = (xs[2] - xs[0]); px = xs[0] + tw / 2 + pulso * (tot - tw)
        df.ellipse([px - 18 * S, cy - 18 * S, px + 18 * S, cy + 18 * S], fill=(255, 246, 200, 255))
    img.alpha_composite(brillo(flujo, 22, 1.8)); img.alpha_composite(flujo)
    for k, ((tipo, tit, sub), x, f) in enumerate(zip(nodos, xs, fotos)):
        if vis[k] <= 0: continue
        on = encendido and k == 2 and pulso > 0.92
        borde = (255, 204, 0, 255) if on else (200, 220, 255, 140)
        sc = 0.96 + 0.04 * vis[k]
        t = tarjeta_foto(f, int(tw * sc), int(th * sc), borde, k)
        a_ = np.asarray(t, np.float32); a_[..., 3] *= vis[k]; t = Image.fromarray(a_.astype(np.uint8))
        ic = icono(tipo, 120); badge = Image.new('RGBA', (150 * S, 150 * S), (0, 0, 0, 0)); db = ImageDraw.Draw(badge)
        db.ellipse([0, 0, 150 * S - 1, 150 * S - 1], fill=(12, 18, 30, 230), outline=borde, width=4 * S); badge.alpha_composite(ic, (15 * S, 15 * S))
        if on:
            halo = Image.new('RGBA', (tw + 240 * S, th + 240 * S), (0, 0, 0, 0)); ImageDraw.Draw(halo).rounded_rectangle([120 * S, 120 * S, 120 * S + tw, 120 * S + th], radius=26 * S, outline=(255, 204, 0, 255), width=12 * S)
            img.alpha_composite(brillo(halo, 34, 1.7), (int(x - tw / 2 - 120 * S), int(cy - th / 2 - 120 * S)))
        pegar_con_sombra(img, t, (x, cy), 0, off=(0, 34), blur=44, opac=0.8 * vis[k], contacto=False)
        pegar_con_sombra(img, badge, (x, cy - th / 2), 0, off=(0, 10), blur=14, opac=0.7, contacto=False)
        d = ImageDraw.Draw(img)
        d.text((x, cy + th / 2 + 72 * S), tit, font=F(FA, 70), fill=YEL + (int(255 * vis[k]),) if on else (255, 255, 255, int(255 * vis[k])), anchor='mm')
        d.text((x, cy + th / 2 + 128 * S), sub, font=F(FI, 30), fill=(190, 205, 225, int(255 * vis[k])), anchor='mm')
    z = 1.0 + 0.03 * u; cw, ch = W / z, H / z
    img = img.crop((int((W - cw) / 2), int((H - ch) / 2), int((W + cw) / 2), int((H + ch) / 2))).resize((W, H), Image.BILINEAR)
    return titular(img, 'DEL MÓVIL AL PUERTO')


# ------------------------------------------------------------------ iconos en tarjetas (controles genéricos, con tachado opcional)
def _dibuja_icono(d, tipo, cx, cy, c=(40, 40, 44, 255), g=None):
    g = g or 9 * S; s = S
    if tipo == 'wifi':
        for k, r in enumerate((150, 105, 60)): d.arc([cx - r * s, cy - r * s + 40 * s, cx + r * s, cy + r * s + 40 * s], 225, 315, fill=c, width=g)
        d.ellipse([cx - 14 * s, cy + 26 * s, cx + 14 * s, cy + 54 * s], fill=c)
    elif tipo == 'portatil':
        d.rounded_rectangle([cx - 110 * s, cy - 80 * s, cx + 110 * s, cy + 50 * s], radius=10 * s, outline=c, width=g)
        d.line([(cx - 150 * s, cy + 80 * s), (cx + 150 * s, cy + 80 * s)], fill=c, width=g)
    elif tipo == 'cable':
        d.line([(cx - 120 * s, cy + 60 * s), (cx - 20 * s, cy + 60 * s), (cx + 20 * s, cy - 40 * s), (cx + 80 * s, cy - 40 * s)], fill=c, width=g)
        d.rectangle([cx + 80 * s, cy - 70 * s, cx + 140 * s, cy - 10 * s], outline=c, width=g)
    elif tipo == 'repetir':
        d.arc([cx - 100 * s, cy - 100 * s, cx + 100 * s, cy + 100 * s], 30, 330, fill=c, width=g)
        d.polygon([(cx + 70 * s, cy - 90 * s), (cx + 120 * s, cy - 40 * s), (cx + 50 * s, cy - 30 * s)], fill=c)
    elif tipo == 'bocadillo':
        d.rounded_rectangle([cx - 120 * s, cy - 90 * s, cx + 120 * s, cy + 50 * s], radius=40 * s, outline=c, width=g)
        d.polygon([(cx - 60 * s, cy + 45 * s), (cx - 90 * s, cy + 110 * s), (cx - 10 * s, cy + 45 * s)], fill=c)
    elif tipo == 'cara':
        d.ellipse([cx - 100 * s, cy - 100 * s, cx + 100 * s, cy + 100 * s], outline=c, width=g)
        d.ellipse([cx - 45 * s, cy - 35 * s, cx - 25 * s, cy - 15 * s], fill=c); d.ellipse([cx + 25 * s, cy - 35 * s, cx + 45 * s, cy - 15 * s], fill=c)
        d.arc([cx - 55 * s, cy - 10 * s, cx + 55 * s, cy + 60 * s], 20, 160, fill=c, width=g)
    elif tipo == 'billete':
        d.rectangle([cx - 140 * s, cy - 70 * s, cx + 140 * s, cy + 70 * s], outline=c, width=g); d.ellipse([cx - 40 * s, cy - 40 * s, cx + 40 * s, cy + 40 * s], outline=c, width=g)
    elif tipo == 'acceso':
        d.rounded_rectangle([cx - 90 * s, cy - 20 * s, cx + 90 * s, cy + 110 * s], radius=14 * s, outline=c, width=g)
        d.arc([cx - 60 * s, cy - 110 * s, cx + 60 * s, cy + 20 * s], 180, 360, fill=c, width=g)
    elif tipo == 'comentario':
        d.rounded_rectangle([cx - 130 * s, cy - 90 * s, cx + 130 * s, cy + 60 * s], radius=26 * s, outline=c, width=g)
        for k in range(3): d.ellipse([cx + (-60 + 60 * k) * s - 12 * s, cy - 27 * s, cx + (-60 + 60 * k) * s + 12 * s, cy - 3 * s], fill=c)
        d.polygon([(cx + 40 * s, cy + 55 * s), (cx + 90 * s, cy + 120 * s), (cx + 90 * s, cy + 55 * s)], fill=c)
    elif tipo == 'coche':
        d.rounded_rectangle([cx - 140 * s, cy - 20 * s, cx + 140 * s, cy + 60 * s], radius=20 * s, outline=c, width=g)
        d.polygon([(cx - 80 * s, cy - 20 * s), (cx - 40 * s, cy - 80 * s), (cx + 50 * s, cy - 80 * s), (cx + 90 * s, cy - 20 * s)], outline=c, width=g)
        for dx in (-80, 80): d.ellipse([cx + dx * s - 30 * s, cy + 40 * s, cx + dx * s + 30 * s, cy + 100 * s], outline=c, width=g)
    elif tipo == 'mano':
        d.rounded_rectangle([cx - 80 * s, cy - 40 * s, cx + 80 * s, cy + 110 * s], radius=40 * s, outline=c, width=g)
        for k in range(4): d.rounded_rectangle([cx + (-75 + 42 * k) * s, cy - 130 * s, cx + (-45 + 42 * k) * s, cy - 20 * s], radius=14 * s, outline=c, width=g)
    else:
        d.text((cx, cy), tipo, font=F(FA, 120), fill=c, anchor='mm')


def iconos(u, items, titulo, tachar=(), cabecera='CONTROL', fondo='hormigon', ok=()):
    """items: [(nombre, tipo)]. tachar: índices que reciben una X roja (escalonada); ok: índices con OK verde."""
    if fondo == 'hormigon':
        f = B1.hormigon(H, W, 111, (96, 98, 104)) * luz_flexo(H, W, W * 0.5, H * 0.4, W * 0.6, 0.3, 1.2)[..., None]
        img = Image.fromarray(f.clip(0, 255).astype(np.uint8)).convert('RGBA')
    else:
        img = B2.fondo_foto(fondo, 0.5, 0.35)
    n = len(items)
    for k, (nombre, tipo) in enumerate(items):
        vis = ease((u * (n + 1) - k * 0.8) / 0.6)
        if vis <= 0: continue
        w, h = 430 * S, 520 * S; p = papel(w, h, (238, 236, 228), 400 + k); d = ImageDraw.Draw(p)
        st = None
        if k in tachar:
            t_ = ease((u - 0.45 - 0.12 * k) / 0.15)
            if t_ > 0: st = B1.sello('X', (205, 25, 25, int(240 * t_)), -8 + 6 * k)
        if k in ok:
            t_ = ease((u * (n + 1) - k * 0.8 - 0.5) / 0.4)
            if t_ > 0: st = B1.sello('OK', (30, 150, 60, int(230 * t_)), -12 + 8 * k)
        if st is not None: p.alpha_composite(st, (int(w - st.width - 6 * S), int(96 * S)))
        d = ImageDraw.Draw(p)
        d.rectangle([0, 0, w, 86 * S], fill=(36, 38, 44, 255)); d.text((w / 2, 44 * S), cabecera, font=F(FIB, 30), fill=(220, 220, 220, 255), anchor='mm')
        _dibuja_icono(d, tipo, w / 2, 236 * S)
        d.text((w / 2, 430 * S), nombre, font=F(FA, 56 if len(nombre) < 12 else 44), fill=(20, 20, 22, 255), anchor='mm')
        x = W * ((k + 0.5) / n * 0.84 + 0.08); y = H * 0.57 + 30 * S * (1 - vis)
        pegar_con_sombra(img, p, (x, y), (-2, 1, 3, -1)[k % 4], off=(16, 26), blur=26, opac=0.7)
    return titular(vineta(img, 0.9), titulo)


# ------------------------------------------------------------------ pantalla partida con dos imágenes reales
def partida(u, a, b, la, lb, titulo, sub=None, rec=True):
    img = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    for k, fr in enumerate((a, b)):
        v = ease((u - 0.15 * k) / 0.3)
        t = tarjeta_foto(fr, int(W * 0.46), int(H * 0.66), (200, 220, 255, 140) if k == 0 else (255, 204, 0, 255), k)
        pegar_con_sombra(img, t, (W * (0.26 + 0.48 * k), H * 0.56 + 30 * S * (1 - v)), 0, off=(0, 30), blur=40, opac=0.8, contacto=False)
        d = ImageDraw.Draw(img); d.text((W * (0.26 + 0.48 * k), H * 0.94), (la, lb)[k], font=F(FA, 54), fill=(255, 255, 255, 255) if k == 0 else YEL + (255,), anchor='mm')
    if rec: ImageDraw.Draw(img).text((W - 44 * S, 40 * S), 'RECREACIÓN', font=F(FI, 26), fill=(255, 255, 255, 150), anchor='ra')
    img = titular(img, titulo)
    if sub: ImageDraw.Draw(img).text((W / 2, 178 * S), sub, font=F(FIB, 30), fill=YEL + (255,), anchor='mm')
    return img


# ------------------------------------------------------------------ red de nodos (organismos → comprador) sobre foto oscurecida
def red(u, fondo='DATOS_5364', origen=('ORGANISMOS', 'EMPRESAS'), destino='COMPRADORES', titulo='UNA RED QUE VENDÍA DATOS', sub='según la acusación'):
    img = B2.fondo_foto(fondo, 0.5, 0.30); d = ImageDraw.Draw(img)
    dest = (W * 0.78, H * 0.56); ors = [(W * 0.22, H * (0.42 + 0.26 * k)) for k in range(len(origen))]
    capa = Image.new('RGBA', img.size, (0, 0, 0, 0)); dc = ImageDraw.Draw(capa)
    for k, (x, y) in enumerate(ors):
        v = ease((u - 0.1 - 0.15 * k) / 0.35)
        if v <= 0: continue
        dc.line([(x, y), (x + (dest[0] - x) * v, y + (dest[1] - y) * v)], fill=(255, 204, 0, 230), width=6 * S)
        p = (u * 1.4 + k * 0.3) % 1; px, py = x + (dest[0] - x) * p * v, y + (dest[1] - y) * p * v
        dc.ellipse([px - 12 * S, py - 12 * S, px + 12 * S, py + 12 * S], fill=(255, 240, 190, 255))
    img.alpha_composite(brillo(capa, 18, 1.5)); img.alpha_composite(capa); d = ImageDraw.Draw(img)
    for k, (x, y) in enumerate(ors):
        d.rounded_rectangle([x - 190 * S, y - 50 * S, x + 190 * S, y + 50 * S], radius=24 * S, fill=(14, 20, 32, 220), outline=(200, 220, 255, 160), width=3 * S)
        d.text((x, y), origen[k], font=F(FA, 50), fill=(255, 255, 255, 255), anchor='mm')
    v = ease((u - 0.55) / 0.25)
    d.rounded_rectangle([dest[0] - 210 * S, dest[1] - 70 * S, dest[0] + 210 * S, dest[1] + 70 * S], radius=30 * S, fill=(30, 12, 12, 230), outline=(214, 32, 32, int(120 + 135 * v)), width=5 * S)
    d.text(dest, destino, font=F(FA, 62), fill=YEL + (255,) if v > 0.5 else (255, 255, 255, 255), anchor='mm')
    img = titular(vineta(img, 0.9), titulo)
    if sub: ImageDraw.Draw(img).text((W / 2, 178 * S), sub, font=F(FIB, 30), fill=YEL + (255,), anchor='mm')
    return img


# ------------------------------------------------------------------ línea de tiempo (tarjeta de fecha) sobre foto
def linea_tiempo(u, hitos, activo, fondo='PRISION_EXT_12411', titulo=None, nota_=None):
    """hitos: [(etiqueta, sub)]; activo: índice del hito que se enciende."""
    img = B2.fondo_foto(fondo, 0.5, 0.34); d = ImageDraw.Draw(img)
    y = H * 0.60; x0, x1 = W * 0.10, W * 0.90; n = len(hitos)
    d.line([(x0, y), (x0 + (x1 - x0) * ease(u / 0.5), y)], fill=(255, 255, 255, 200), width=5 * S)
    for k, (lab, sub) in enumerate(hitos):
        x = x0 + (x1 - x0) * (k + 0.5) / n; v = ease((u - 0.1 - 0.12 * k) / 0.3)
        if v <= 0: continue
        on = k == activo
        r = (26 if on else 14) * S; col = RED + (255,) if on else (220, 220, 220, 255)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=(255, 255, 255, 255), width=3 * S)
        d.text((x, y - 70 * S), lab, font=F(FA, 84 if on else 52), fill=(YEL if on else (230, 230, 230)) + (int(255 * v),), anchor='mm')
        d.text((x, y + 70 * S), sub, font=F(FIB, 30 if on else 24), fill=(235, 235, 235, int(255 * v)), anchor='mm')
    img = vineta(img, 0.9).convert('RGBA')
    if titulo: img = titular(img, titulo)
    if nota_: ImageDraw.Draw(img).text((W / 2, 178 * S), nota_, font=F(FIB, 30), fill=YEL + (255,), anchor='mm')
    return img


# ------------------------------------------------------------------ superposiciones sobre un fotograma de clip (RGB np → RGBA)
def capa_barrotes(img, u):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    off = 30 * S * u
    for k in range(-1, 9):
        x = k * 250 * S + off; d.rectangle([x, 0, x + 46 * S, H], fill=(8, 8, 10, 235))
    L = L.filter(ImageFilter.GaussianBlur(18 * S)); img.alpha_composite(L); return img


def capa_lineas(img, u, origen=(0.18, 0.82), destinos=((0.55, 0.40), (0.72, 0.55), (0.40, 0.30), (0.85, 0.35))):
    capa = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(capa); ox, oy = origen[0] * W, origen[1] * H
    for k, (x, y) in enumerate(destinos):
        v = ease((u - 0.1 * k) / 0.4)
        if v <= 0: continue
        X, Y = ox + (x * W - ox) * v, oy + (y * H - oy) * v; d.line([(ox, oy), (X, Y)], fill=(255, 204, 0, 230), width=5 * S)
        d.ellipse([X - 12 * S, Y - 12 * S, X + 12 * S, Y + 12 * S], fill=(255, 230, 150, 255))
    d.ellipse([ox - 22 * S, oy - 22 * S, ox + 22 * S, oy + 22 * S], fill=(70, 150, 255, 255))
    img.alpha_composite(brillo(capa, 18, 1.6)); img.alpha_composite(capa); return img


def capa_candado(img, u):
    cx, cy = W * 0.5, H * 0.58; L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cierre = ease((u - 0.25) / 0.3); c = (255, 204, 0, 255); g = 16 * S
    d.rounded_rectangle([cx - 150 * S, cy - 40 * S, cx + 150 * S, cy + 200 * S], radius=26 * S, fill=(14, 16, 22, 230), outline=c, width=g)
    lift = 70 * S * (1 - cierre)
    d.arc([cx - 100 * S, cy - 210 * S - lift, cx + 100 * S, cy - 10 * S - lift], 180, 360, fill=c, width=g)
    d.line([(cx - 100 * S, cy - 110 * S - lift), (cx - 100 * S, cy - 30 * S - lift * (0 if cierre > 0.99 else 1))], fill=c, width=g)
    d.line([(cx + 100 * S, cy - 110 * S - lift), (cx + 100 * S, cy - 30 * S)], fill=c, width=g)
    d.ellipse([cx - 22 * S, cy + 50 * S, cx + 22 * S, cy + 94 * S], fill=c)
    img.alpha_composite(brillo(L, 20, 1.2)); img.alpha_composite(L); return img


def capa_contador_barra(img, u, txt='MILLONES', sub='de contenedores al año', barra='REVISADOS', frac=0.12):
    d = ImageDraw.Draw(img, 'RGBA'); v = ease(u / 0.4)
    d.rectangle([0, H * 0.44, W, H * 0.80], fill=(0, 0, 0, int(150 * v)))
    d.text((W / 2, H * 0.53), txt, font=F(FA, 170), fill=YEL + (int(255 * v),), anchor='mm', stroke_width=6 * S, stroke_fill=(0, 0, 0, 200))
    d.text((W / 2, H * 0.63), sub, font=F(FIB, 40), fill=(240, 240, 240, int(255 * v)), anchor='mm')
    bx0, bx1, by = W * 0.25, W * 0.75, H * 0.72; b = ease((u - 0.35) / 0.4)
    d.rounded_rectangle([bx0, by - 18 * S, bx1, by + 18 * S], radius=18 * S, outline=(255, 255, 255, int(200 * v)), width=3 * S)
    if b > 0: d.rounded_rectangle([bx0, by - 18 * S, bx0 + (bx1 - bx0) * frac * b, by + 18 * S], radius=18 * S, fill=RED + (255,))
    d.text((bx0 - 20 * S, by), barra, font=F(FIB, 30), fill=(255, 255, 255, int(255 * v)), anchor='rm')
    d.text((bx1 + 20 * S, by), 'solo una parte', font=F(FIB, 30), fill=(255, 255, 255, int(255 * b)), anchor='lm')
    return img


def capa_etiquetas(img, u, etiquetas=(('CONTENEDOR', 0.30, 0.30), ('CONDUCTOR', 0.62, 0.42), ('PUERTA · HORA', 0.40, 0.70))):
    d = ImageDraw.Draw(img, 'RGBA')
    for k, (t, x, y) in enumerate(etiquetas):
        v = ease((u - 0.15 - 0.2 * k) / 0.2)
        if v <= 0: continue
        X, Y = x * W, y * H; tw = d.textlength(t, font=F(FIB, 34))
        d.line([(X, Y), (X + 60 * S, Y - 60 * S)], fill=(255, 204, 0, int(255 * v)), width=4 * S); d.ellipse([X - 9 * S, Y - 9 * S, X + 9 * S, Y + 9 * S], fill=(255, 204, 0, int(255 * v)))
        d.rounded_rectangle([X + 60 * S, Y - 100 * S, X + 60 * S + tw + 40 * S, Y - 40 * S], radius=10 * S, fill=(10, 14, 22, int(220 * v)), outline=(255, 204, 0, int(255 * v)), width=3 * S)
        d.text((X + 80 * S, Y - 70 * S), t, font=F(FIB, 34), fill=(255, 255, 255, int(255 * v)), anchor='lm')
    return img


def capa_congelar_rojo(img, u, sello_txt='FALLÓ'):
    a = np.asarray(img.convert('RGB'), np.float32); t = ease((u - 0.35) / 0.25)
    g = a.mean(-1, keepdims=True); rojo = np.concatenate([g * 1.25, g * 0.35, g * 0.35], -1)
    img = Image.fromarray((a * (1 - t) + rojo * t).clip(0, 255).astype(np.uint8)).convert('RGBA')
    if u > 0.55:
        s = B1.sello(sello_txt if len(sello_txt) <= 2 else 'X', (230, 30, 30, 255), -10)
        L = Image.new('RGBA', (900 * S, 260 * S), (0, 0, 0, 0)); dl = ImageDraw.Draw(L)
        dl.rounded_rectangle([10 * S, 10 * S, 890 * S, 250 * S], radius=24 * S, outline=(235, 30, 30, 255), width=14 * S)
        dl.text((450 * S, 130 * S), sello_txt, font=F(FA, 150), fill=(235, 30, 30, 255), anchor='mm')
        sc = 1.5 - 0.5 * ease((u - 0.55) / 0.12); L = L.rotate(-8, expand=True, resample=Image.BICUBIC)
        L = L.resize((int(L.width * sc * 0.8), int(L.height * sc * 0.8)), Image.BILINEAR)
        img.alpha_composite(L, (int(W / 2 - L.width / 2), int(H * 0.55 - L.height / 2)))
    return img


def capa_glitch(img, u):
    a = np.asarray(img.convert('RGB')).copy(); r = np.random.default_rng(int(u * 200))
    fuerza = ease((u - 0.2) / 0.5)
    if fuerza > 0:
        sh = int(30 * S * fuerza); a[..., 0] = np.roll(a[..., 0], sh, 1); a[..., 2] = np.roll(a[..., 2], -sh, 1)
        for _ in range(int(12 * fuerza)):
            y0 = r.integers(0, H - 20); hh = r.integers(4, 40) * S; a[y0:y0 + hh] = np.roll(a[y0:y0 + hh], r.integers(-200, 200) * S, 1)
    apag = ease((u - 0.75) / 0.2)
    a = (a.astype(np.float32) * (1 - apag)).astype(np.uint8)
    if 0.75 < u < 0.95:
        yy = int(H / 2); a[yy - 3 * S: yy + 3 * S] = 255
    return Image.fromarray(a).convert('RGBA')


def rastro(u):
    """Un rastro digital (ruta de puntos y registros) que se borra de izquierda a derecha."""
    img = Image.new('RGBA', (W, H), (6, 9, 14, 255)); d = ImageDraw.Draw(img); r = np.random.default_rng(31)
    pts = [(W * (0.06 + 0.88 * k / 23), H * (0.55 + 0.18 * math.sin(k * 0.7) + r.normal(0, 0.03))) for k in range(24)]
    borra = W * (1.1 * ease((u - 0.3) / 0.6)) if u > 0.3 else -1
    for k in range(len(pts) - 1):
        if pts[k + 1][0] < borra: continue
        d.line([pts[k], pts[k + 1]], fill=(80, 255, 170, 200), width=4 * S)
    for k, (x, y) in enumerate(pts):
        if x < borra: continue
        d.ellipse([x - 10 * S, y - 10 * S, x + 10 * S, y + 10 * S], fill=(80, 255, 170, 255))
        d.text((x, y - 34 * S), f'{r.integers(10, 99)}.{r.integers(0, 255)}.x.x', font=F(FI, 20), fill=(120, 200, 160, 160), anchor='mm')
    if borra > 0: d.rectangle([0, 0, min(W, borra), H], fill=(6, 9, 14, 255))
    img = brillo(img, 6, 0.6) if False else img
    return titular(vineta(img, 0.9), 'NO FUE UN RASTRO DIGITAL')


if __name__ == '__main__':
    out = os.path.join(AQUI, 'MUESTRAS')
    for nombre, f in [('B5_tablero_alcasec.png', lambda: tablero(0.8, ('ALCASEC', 'ESTREMERA', 'PNJ', 'WAYRA', 'PLATANOS'), ('ALCASEC',), 'CÓMO LOS PILLAN')),
                      ('B5_nota.png', lambda: nota(0.9, 'LA ÚLTIMA FRASE', 'Policía Nacional · 04/12/2026 · vía Infobae / EFE', ['·  Siete detenidos en Madrid y Cantabria.'], '·  Uno de los internos, según la policía, accedía a la intranet de un puerto español y ofrecía sus servicios al narcotráfico.', 'un puerto español')),
                      ('B5_diagrama.png', lambda: diagrama(0.95, True)), ('B5_iconos.png', lambda: iconos(0.9, [('WIFI', 'wifi'), ('PORTÁTIL', 'portatil'), ('CABLE', 'cable')], 'SIN CONEXIONES', tachar=(0, 1, 2))),
                      ('B5_red.png', lambda: red(0.9)), ('B5_linea.png', lambda: linea_tiempo(0.9, [('2022', 'Punto Neutro'), ('MAYO 2025', 'Borraska'), ('DIC 2026', 'Wayra')], 0)),
                      ('B5_rastro.png', lambda: rastro(0.5))]:
        B1.salida(f(), nombre); print(nombre)
