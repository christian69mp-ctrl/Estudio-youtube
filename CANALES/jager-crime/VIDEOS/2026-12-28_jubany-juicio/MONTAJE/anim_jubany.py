"""Animaciones propias de «Helena Jubany» (HP, D-080: 0 créditos externos). Firma del motor HP: f(img, u, D, p) con u en segundos.
Tinta sobre papel + un único acento lacre (GUIA_ESTILO HP). Sin caras: las personas son siluetas de tinta sin rasgos.
  jersey        jersey de punto dibujado a tinta; círculo lacre en la zona lateral izquierda inferior; hisopo que la frota (frotis)
  mezcla        del hisopo salen tres hilos que se trenzan: «MEZCLA · varias personas»
  dos_pruebas   tarjeta AUTOSÓMICO (padre + madre, mitad y mitad) frente a CROMOSOMA Y (solo línea paterna)
  barras        perfil de la mezcla: barras de marcadores; se encienden en lacre las que coinciden (p['encender'])
  arbol_y       árbol familiar de siluetas: el mismo Y (lacre) se reparte por abuelo, padre, hijos, hermanos, sobrinos
  partida       pantalla partida PRUEBA (hueso) / NO PRUEBA (lacre)
  custodia      cadena de eslabones 2001 → 2023 sobre la bolsa; un eslabón se parte (tesis de la defensa)
  reloj         reloj de prescripción: la aguja lacre se acerca al final
  sala          sala de vistas dibujada a tinta; la bancada del jurado se ilumina (sin personas ni número de sillas)
Todas llevan rótulo «ESQUEMA» o «RECREACIÓN» cuando corresponde."""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', '..', 'ESTUDIO', 'herramientas', 'video', 'montaje'))
import estilo_hp as S
from estilo_hp import W, H, F, GAR, GARB, ELI, CPB, TINTA, LACRE, LACRE_V, PAPEL, HUESO, CARBON, GRIS, cl, ease, ease_back, fade, capa, pegar, textura_papel

def _fondo(L, seed=71, tono=PAPEL):
    h = textura_papel(W, H, tono, seed).convert('RGBA'); L.paste(h, (0, 0), h)

def _nota(d, txt='ESQUEMA · NO A ESCALA'):
    d.text((W - 60, H - 46), txt, font=F(ELI, 30), fill=TINTA + (235,), anchor='rd')

def _rotulo(d, txt, k, y=110, col=TINTA, size=58):
    d.text((W / 2, y), txt, font=F(GAR, size), fill=col + (int(255 * k),), anchor='mm')

def _poli_parcial(pts, k):
    """Devuelve el tramo inicial de una polilínea (fracción k de su longitud): trazo que se dibuja solo."""
    if k <= 0: return pts[:1]
    seg = [math.dist(a, b) for a, b in zip(pts, pts[1:])]; tot = sum(seg) or 1; obj = tot * k; out = [pts[0]]; acc = 0
    for (a, b), s in zip(zip(pts, pts[1:]), seg):
        if acc + s >= obj:
            f = (obj - acc) / s if s else 0; out.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)); return out
        out.append(b); acc += s
    return out

def _pluma(d, pts, col, w, seed=0):
    """Trazo de pluma: grosor variable a lo largo del trazo (presión) y extremos finos."""
    n = len(pts)
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        f = i / max(n - 2, 1); pres = 0.55 + 0.45 * math.sin(math.pi * f) + 0.18 * math.sin(i * 0.7 + seed)
        ww = max(1, int(w * pres)); d.line([a, b], fill=col, width=ww)
        r = ww / 2; d.ellipse([b[0] - r, b[1] - r, b[0] + r, b[1] + r], fill=col)

def _densificar(pts, paso=8):
    out = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        n = max(1, int(math.dist(a, b) / paso))
        out += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(1, n + 1)]
    return out

def _contorno_jersey(cx, cy, s):
    # silueta de jersey de punto (vista frontal), en coordenadas relativas
    P = [(-0.30, -0.42), (-0.12, -0.46), (-0.06, -0.38), (0.06, -0.38), (0.12, -0.46), (0.30, -0.42), (0.62, -0.18), (0.70, 0.30),
         (0.56, 0.34), (0.46, 0.00), (0.40, 0.50), (-0.40, 0.50), (-0.46, 0.00), (-0.56, 0.34), (-0.70, 0.30), (-0.62, -0.18), (-0.30, -0.42)]
    return [(cx + x * s, cy + y * s) for x, y in P]

def jersey(img, u, D, p):
    L, d = capa(); _fondo(L, 72); a = fade(u, D, 0.01, 0.3)
    cx, cy, s = W * 0.46, H * 0.55, 760
    k = ease(cl(u / 1.4))
    pts = _contorno_jersey(cx, cy, s)
    _pluma(d, _poli_parcial(_densificar(pts), k), TINTA + (255,), 8, 1)
    # punto (trama) que aparece después del contorno
    kt = cl((u - 1.0) / 1.0)
    if kt > 0:
        for yy in range(int(cy - 0.30 * s), int(cy + 0.46 * s), 26):
            for xx in range(int(cx - 0.36 * s), int(cx + 0.36 * s), 30):
                if (xx * 7 + yy * 3) % 97 / 97 < kt:
                    d.arc([xx, yy, xx + 16, yy + 14], 200, 340, fill=TINTA + (90,), width=2)
        d.line([(cx - 0.40 * s, cy + 0.44 * s), (cx + 0.40 * s, cy + 0.44 * s)], fill=TINTA + (int(200 * kt),), width=4)
    # zona lateral izquierda inferior (izquierda de quien lo lleva = derecha en pantalla en vista frontal → se marca y se rotula)
    zx, zy, zr = cx + 0.27 * s, cy + 0.33 * s, 92
    kc = cl((u - p.get('t_circulo', 2.0)) / 0.8)
    if kc > 0:
        circ = [(zx + zr * math.cos(t) * (1 + 0.04 * math.sin(3 * t)), zy + zr * 0.8 * math.sin(t)) for t in np.linspace(-0.4, 2 * math.pi + 0.3, 60)]
        d.line(_poli_parcial(circ, ease(kc)), fill=LACRE_V + (255,), width=8, joint='curve')
        d.multiline_text((zx - zr - 30, zy - 70), 'LATERAL\nIZQUIERDO\nINFERIOR', font=F(ELI, 46), fill=LACRE + (int(255 * kc),), anchor='ra', spacing=6, align='right')
    # hisopo que frota (frotis)
    kh = cl((u - p.get('t_hisopo', 3.0)) / 0.6)
    if kh > 0 and p.get('hisopo', True):
        osc = math.sin((u - p.get('t_hisopo', 3.0)) * 9) * 26 * cl(kh * 2)
        hx, hy = zx + osc, zy - 10
        x0, y0 = hx + 300 * (1 - ease(kh)) + 40, hy - 330 * (1 - ease(kh)) - 280
        d.line([(x0, y0), (hx + 10, hy - 30)], fill=TINTA + (255,), width=10)
        d.ellipse([hx - 18, hy - 50, hx + 30, hy - 4], fill=HUESO + (255,), outline=TINTA + (255,), width=4)
        if kh >= 1: d.text((W * 0.80, H * 0.25), 'FROTIS', font=F(GAR, 76), fill=TINTA + (255,), anchor='mm')
    _rotulo(d, p.get('titulo', 'EL JERSEY'), cl(u / 0.6))
    _nota(d, 'RECREACIÓN · ESQUEMA')
    return pegar(img, S.__dict__.get('_camara', lambda L, *a, **k: L)(L, u, D) if False else L, a)

def mezcla(img, u, D, p):
    L, d = capa(); _fondo(L, 73); a = fade(u, D, 0.01, 0.3)
    cols = [TINTA, GRIS, LACRE_V]
    x0, x1, yc = 260, W - 260, H * 0.55
    k = ease(cl(u / 1.8))
    for j, c in enumerate(cols):
        pts = [(x0 + (x1 - x0) * t, yc + math.sin(t * 9 + j * 2.1) * 90 * (1 - t * 0.7) + (j - 1) * 120 * (1 - t)) for t in np.linspace(0, 1, 120)]
        _pluma(d, _poli_parcial(pts, k), c + (255,), 11, j)
    _rotulo(d, 'UNA MEZCLA', cl(u / 0.6), size=70)
    d.text((W / 2, H - 150), 'restos de varias personas', font=F(ELI, 46), fill=TINTA + (int(255 * cl((u - 1.2) / 0.6)),), anchor='mm')
    _nota(d)
    return pegar(img, L, a)

def _silueta(d, x, y, s, col, al=255):
    d.ellipse([x - 0.16 * s, y - 0.62 * s, x + 0.16 * s, y - 0.30 * s], fill=col + (al,))
    d.rounded_rectangle([x - 0.26 * s, y - 0.26 * s, x + 0.26 * s, y + 0.30 * s], int(0.12 * s), fill=col + (al,))

def dos_pruebas(img, u, D, p):
    L, d = capa(); _fondo(L, 74); a = fade(u, D, 0.01, 0.3)
    for i, (tit, sub) in enumerate([('AUTOSÓMICO', 'padre + madre'), ('CROMOSOMA Y', 'solo la línea paterna')]):
        k = ease_back(cl((u - 0.3 - i * 0.6) / 0.6)); cx = W * (0.28 + 0.44 * i)
        if k <= 0: continue
        w, h = 620 * k, 640 * k
        d.rounded_rectangle([cx - w / 2, H * 0.55 - h / 2, cx + w / 2, H * 0.55 + h / 2], 18, fill=HUESO + (255,), outline=(LACRE if i else TINTA) + (255,), width=6)
        if k > 0.9:
            d.text((cx, H * 0.55 - 250), tit, font=F(GAR, 58), fill=(LACRE if i else TINTA) + (255,), anchor='mm')
            d.text((cx, H * 0.55 + 250), sub, font=F(ELI, 46), fill=TINTA + (255,), anchor='mm')
            if i == 0:
                _silueta(d, cx - 130, H * 0.55 - 40, 200, TINTA); _silueta(d, cx + 130, H * 0.55 - 40, 200, GRIS)
                _silueta(d, cx, H * 0.55 + 140, 150, TINTA, 255)
                d.text((cx, H * 0.55 + 30), '½ + ½', font=F(CPB, 46), fill=TINTA + (255,), anchor='mm')
            else:
                _silueta(d, cx, H * 0.55 - 50, 200, LACRE_V)
                d.line([(cx, H * 0.55 + 20), (cx, H * 0.55 + 90)], fill=LACRE_V + (255,), width=8)
                _silueta(d, cx, H * 0.55 + 170, 150, LACRE_V)
    _rotulo(d, '2 PRUEBAS', cl(u / 0.5))
    _nota(d)
    return pegar(img, L, a)

def barras(img, u, D, p):
    L, d = capa(); _fondo(L, 75); a = fade(u, D, 0.01, 0.3)
    r = np.random.default_rng(p.get('seed', 4)); n = 22
    alturas = r.uniform(0.25, 1.0, n); on = set(p.get('encender', [2, 5, 6, 9, 13, 14, 18]))
    x0, x1, yb = 220, W - 220, H * 0.78; bw = (x1 - x0) / n * 0.6
    for i in range(n):
        k = ease(cl((u - i * 0.03) / 0.5)); x = x0 + (x1 - x0) * (i + 0.5) / n; h = 520 * alturas[i] * k
        lit = i in on and u >= p.get('t_on', 1.2) + (sorted(on).index(i) * 0.08 if i in on else 0)
        col = LACRE_V if (lit and p.get('modo', 'si') == 'si') else (GRIS if (i in on and p.get('modo') == 'no') else TINTA)
        d.rectangle([x - bw / 2, yb - h, x + bw / 2, yb], fill=col + (255 if col != GRIS else 120,))
    d.line([(x0 - 20, yb), (x1 + 20, yb)], fill=TINTA + (255,), width=4)
    _rotulo(d, p.get('titulo', 'COINCIDENCIAS'), cl((u - p.get('t_on', 1.2)) / 0.5), col=LACRE if p.get('modo', 'si') == 'si' else TINTA, size=70)
    _nota(d, 'ESQUEMA · NO SON LOS DATOS DEL INFORME')
    return pegar(img, L, a)

def _silueta_m(d, x, y, s, col, al=255):
    """Mujer: cabeza + falda trapezoidal (distinta de la silueta de hombre)."""
    d.ellipse([x - 0.16 * s, y - 0.62 * s, x + 0.16 * s, y - 0.30 * s], fill=col + (al,))
    d.polygon([(x - 0.14 * s, y - 0.26 * s), (x + 0.14 * s, y - 0.26 * s), (x + 0.32 * s, y + 0.30 * s), (x - 0.32 * s, y + 0.30 * s)], fill=col + (al,))

def arbol_y(img, u, D, p):
    """Abuelo → hijos → nietos → bisnietos. El Y (lacre) solo pasa de padre a hijo VARÓN: las mujeres y los hijos de las mujeres quedan en gris."""
    L, d = capa(); _fondo(L, 76); a = fade(u, D, 0.01, 0.3)
    niveles = [[0.5], [0.33, 0.67], [0.2, 0.4, 0.6, 0.8], [0.12, 0.28, 0.44, 0.56, 0.72, 0.88]]
    sexo = [['H'], ['H', 'H'], ['H', 'M', 'H', 'M'], ['H', 'M', 'H', 'H', 'M', 'H']]
    ys = [0.22, 0.40, 0.58, 0.75]; padres = {1: [0, 0], 2: [0, 0, 1, 1], 3: [0, 0, 1, 1, 2, 3]}
    lleva = [[True]]
    for lv in range(1, 4):
        lleva.append([lleva[lv - 1][padres[lv][j]] and sexo[lv - 1][padres[lv][j]] == 'H' and sexo[lv][j] == 'H' for j in range(len(niveles[lv]))])
    tv = p.get('t_lacre', 1.0)
    for lv, xs in enumerate(niveles):
        for j, x in enumerate(xs):
            X, Y = W * x, H * ys[lv]
            ke = ease(cl((u - lv * 0.35) / 0.5))
            if ke <= 0: continue
            if lv > 0:
                pa = niveles[lv - 1][padres[lv][j]]
                d.line([(W * pa, H * ys[lv - 1] + 60), (X, Y - 90)], fill=TINTA + (int(200 * ke),), width=4)
            kl = cl((u - tv - lv * 0.45) / 0.4) if lleva[lv][j] else 0
            base = TINTA if sexo[lv][j] == 'H' else GRIS
            col = tuple(int(base[c] + (LACRE_V[c] - base[c]) * kl) for c in range(3))
            (_silueta if sexo[lv][j] == 'H' else _silueta_m)(d, X, Y, 150 if lv < 3 else 120, col, int(255 * ke))
    k2 = cl((u - tv - 1.8) / 0.6)
    _rotulo(d, 'EL CROMOSOMA Y: SOLO DE PADRE A HIJO', cl(u / 0.5), size=54, y=70)
    if k2 > 0:
        d.rounded_rectangle([W / 2 - 780, H - 190, W / 2 + 780, H - 100], 12, fill=HUESO + (int(240 * k2),), outline=LACRE + (int(255 * k2),), width=4)
        d.text((W / 2, H - 145), 'no identifica a una persona: señala una línea de varones', font=F(ELI, 46), fill=LACRE + (int(255 * k2),), anchor='mm')
    d.text((80, H - 60), 'hombre', font=F(ELI, 30), fill=TINTA + (235,), anchor='ld'); _silueta(d, 50, H - 78, 40, TINTA)
    d.text((280, H - 60), 'mujer', font=F(ELI, 30), fill=TINTA + (235,), anchor='ld'); _silueta_m(d, 250, H - 78, 40, GRIS)
    d.text((450, H - 60), 'en rojo: el mismo Y', font=F(ELI, 30), fill=LACRE + (235,), anchor='ld')
    _nota(d, 'ESQUEMA · SILUETAS SIN RASGOS')
    return pegar(img, L, a)

def partida(img, u, D, p):
    L, d = capa(); a = fade(u, D, 0.01, 0.3)
    d.rectangle([0, 0, W / 2, H], fill=HUESO + (255,)); d.rectangle([W / 2, 0, W, H], fill=(46, 14, 14, 255))
    k1 = ease_back(cl(u / 0.5)); k2 = ease_back(cl((u - p.get('t2', 1.0)) / 0.5))
    d.text((W / 4, H / 2), p.get('izq', 'PRUEBA'), font=F(GAR, int(130 * max(k1, 0.01))), fill=TINTA + (255,), anchor='mm')
    luz = 255 if k2 > 0 else 70
    d.text((3 * W / 4, H / 2), p.get('der', 'NO PRUEBA'), font=F(GAR, int(130 * max(k2, 0.6))), fill=(LACRE_V[0], LACRE_V[1], LACRE_V[2], luz) if k2 > 0 else (120, 60, 60, 90), anchor='mm')
    return pegar(img, L, a)

def custodia(img, u, D, p):
    L, d = capa(); _fondo(L, 77); a = fade(u, D, 0.01, 0.3)
    n = 9; x0, x1, y = 200, W - 200, H * 0.52; rompe = p.get('rompe', 5); tr = p.get('t_rompe', 2.2)
    for i in range(n):
        k = ease(cl((u - i * 0.12) / 0.4)); x = x0 + (x1 - x0) * i / (n - 1)
        if k <= 0: continue
        off = 0
        if i in (rompe, rompe + 1) and u > tr: off = (-1 if i == rompe else 1) * 40 * ease(cl((u - tr) / 0.4))
        col = LACRE_V if (u > tr and i in (rompe, rompe + 1)) else TINTA
        d.ellipse([x - 90 + off, y - 46, x + 90 + off, y + 46], outline=col + (int(255 * k),), width=14)
    d.text((x0, y + 120), '2001', font=F(GAR, 60), fill=TINTA + (255,), anchor='mm')
    d.text((x1, y + 120), '2023', font=F(GAR, 60), fill=TINTA + (255,), anchor='mm')
    _rotulo(d, 'CADENA DE CUSTODIA', cl(u / 0.5))
    if u > tr - 0.5:
        d.text((W / 2, H - 150), 'TESIS DE LA DEFENSA', font=F(ELI, 46), fill=LACRE + (255,), anchor='mm')
    _nota(d)
    return pegar(img, L, a)

def reloj(img, u, D, p):
    L, d = capa(); _fondo(L, 78); a = fade(u, D, 0.01, 0.3)
    cx, cy, R = W / 2, H * 0.55, 330
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=TINTA + (255,), width=10)
    for i in range(12):
        t = i / 12 * 2 * math.pi; d.line([(cx + (R - 40) * math.sin(t), cy - (R - 40) * math.cos(t)), (cx + (R - 10) * math.sin(t), cy - (R - 10) * math.cos(t))], fill=TINTA + (255,), width=6)
    d.pieslice([cx - R + 14, cy - R + 14, cx + R - 14, cy + R - 14], 235, 270, fill=LACRE + (70,))
    fin = p.get('hasta', 0.985); ang = 2 * math.pi * (0.55 + (fin - 0.55) * ease(cl(u / max(D - 0.6, 0.5))))
    d.line([(cx, cy), (cx + (R - 60) * math.sin(ang), cy - (R - 60) * math.cos(ang))], fill=LACRE_V + (255,), width=12)
    d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=TINTA + (255,))
    d.text((cx, cy - R - 50), p.get('titulo', 'PRESCRIPCIÓN'), font=F(GAR, 60), fill=LACRE + (255,), anchor='mm')
    return pegar(img, L, a)

def sala(img, u, D, p):
    """Sala de vistas a tinta, sin personas; la bancada del jurado se enciende (sin contar sillas: el número no está verificado)."""
    L, d = capa(); _fondo(L, 79, (226, 212, 186)); a = fade(u, D, 0.01, 0.3)
    k = ease(cl(u / 1.4)); fx, fy = W / 2, H * 0.30
    for x0_, x1_ in ((W * 0.04, W * 0.34), (W * 0.62, W * 0.66)):
        d.line(_poli_parcial([(x0_, H * 0.98), (x1_, H * 0.40)], k), fill=TINTA + (160,), width=4)
    d.rectangle([W * 0.34, H * 0.28, W * 0.66, H * 0.40], outline=TINTA + (int(255 * k),), width=6)       # estrado
    d.text((W / 2, H * 0.34), 'TRIBUNAL', font=F(ELI, 46), fill=TINTA + (int(200 * k),), anchor='mm')
    kl = cl((u - p.get('t_jurado', 1.6)) / 0.6)                                                        # bancada del jurado (sin contar sillas: el número no está verificado)
    col = tuple(int(TINTA[c] + (LACRE_V[c] - TINTA[c]) * kl) for c in range(3))
    for r_ in range(2):
        y = H * (0.52 + r_ * 0.13)
        d.rounded_rectangle([W * 0.70, y, W * 0.92, y + 60], 12, outline=col + (255,), width=7)
        d.line([(W * 0.71, y + 60), (W * 0.71, y + 95)], fill=col + (255,), width=6); d.line([(W * 0.91, y + 60), (W * 0.91, y + 95)], fill=col + (255,), width=6)
    for r in range(3):                                                                                  # bancos del público
        y = H * (0.62 + r * 0.11); d.line([(W * 0.08, y), (W * 0.58, y)], fill=TINTA + (int(220 * k),), width=8)
    d.text((W * 0.82, H * 0.45), 'JURADO', font=F(GAR, 48), fill=LACRE + (int(255 * cl((u - 1.6) / 0.5)),), anchor='mm')
    _nota(d, 'ESQUEMA · SALA GENÉRICA')
    return pegar(img, L, a)

FUNCS = dict(jersey=jersey, mezcla=mezcla, dos_pruebas=dos_pruebas, barras=barras, arbol_y=arbol_y, partida=partida, custodia=custodia, reloj=reloj, sala=sala)

if __name__ == '__main__':
    # hoja de prueba: un fotograma tardío de cada animación
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/anim_jubany.jpg'
    tiles = []
    for n, f in FUNCS.items():
        base = Image.new('RGB', (W, H), CARBON)
        im = f(base, 3.6, 5.0, {})
        im = im.convert('RGB').resize((640, 360)); ImageDraw.Draw(im).text((10, 10), n, fill=(255, 0, 0)); tiles.append(im)
    sh = Image.new('RGB', (640 * 3, 360 * 3))
    for i, t in enumerate(tiles): sh.paste(t, ((i % 3) * 640, (i // 3) * 360))
    sh.save(out, quality=85); print(out)
