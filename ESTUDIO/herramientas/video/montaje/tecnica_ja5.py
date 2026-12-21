"""Jager Aviación · animaciones de Qantas 32 (A380, 4/11/2010).

Contenido:
- A380 visto desde arriba: el motor 2 revienta y los daños se marcan uno a uno;
- pantalla de avisos (mensajes genéricos, no los reales);
- carta de Singapur y Batam (despegue, espera, vuelta a Changi);
- pista con el margen de unos 100 m, el peso de más y los neumáticos;
- motor 1 que no se apaga, hasta la espuma;
- tubería de aceite con la pared demasiado fina.

Datos: Wikipedia y resumen de la ATSB (ver INVESTIGACION.md). Todo va rotulado como esquema o recreación.
"""
import math, random
from PIL import Image, ImageDraw
import estilo_ja as J
import vuelo_ja as V
import tecnica_ja as T
from estilo_ja import (W, H, F, B6, B6B, BCX, CYAN, MAG, AMB, WHT, GRY, RED, cl, ease, ease_back)

_base, _pie, _fin = T._base, T._pie, T._fin
_eb0 = ease_back
ease_back = lambda x: max(0.0, _eb0(x))   # sin valores negativos (-0.0) que rompan rectángulos
GRN = (60, 200, 110)

# ------------------------------------------------------------------ A380 desde arriba (morro arriba)
CX = 960
MOT = {1: (CX - 600, 655), 2: (CX - 330, 545), 3: (CX + 330, 545), 4: (CX + 600, 655)}


def _a380(d, sh=0.0, apagados=(), gira=None, u=0.0, col=(214, 220, 230)):
    c = col + (255,)
    for s in (-1, 1):   # alas y estabilizadores
        d.polygon([(CX + s * 50, 430 + sh), (CX + s * 860, 770 + sh), (CX + s * 870, 815 + sh), (CX + s * 50, 650 + sh)], fill=c)
        d.polygon([(CX + s * 40, 920 + sh), (CX + s * 300, 1010 + sh), (CX + s * 300, 1040 + sh), (CX + s * 40, 1000 + sh)], fill=c)
    d.rounded_rectangle([CX - 58, 70 + sh, CX + 58, 1050 + sh], 58, fill=c)
    d.polygon([(CX - 12, 880 + sh), (CX + 12, 880 + sh), (CX + 8, 1060 + sh), (CX - 8, 1060 + sh)], fill=(170, 178, 190, 255))
    for n, (x, y) in MOT.items():
        on = n not in apagados
        d.rounded_rectangle([x - 36, y - 80 + sh, x + 36, y + 80 + sh], 30, fill=(150, 158, 172, 255) if on else (90, 96, 106, 255))
        if gira == n:   # aspas que giran vistas desde arriba: trazos que pasan
            for j in range(4):
                yy = y - 70 + ((u * 900 + j * 35) % 140)
                d.line([(x - 30, yy + sh), (x + 30, yy + sh)], fill=AMB + (220,), width=4)
        d.text((x, y + 100 + sh), str(n), font=F(BCX, 44), fill=WHT + (230,), anchor='ma')


def a380(img, u, D, p):
    """p: estalla (s, momento del estallido; None = sin estallido), danos=[(t, texto, (x,y))], titulo, apagados, gira, foco (n motor)."""
    im, d = _base()
    est = p.get('estalla')
    sh = 0.0
    if est is not None and est <= u < est + 0.8:
        sh = 8 * math.sin(u * 60) * (1 - (u - est) / 0.8)
    _a380(d, sh, p.get('apagados', ()), p.get('gira'), u)
    if p.get('foco'):
        x, y = MOT[p['foco']]; r = 120 + 10 * math.sin(u * 6)
        d.ellipse([x - r, y - r, x + r, y + r], outline=AMB + (255,), width=6)
    if est is not None and u >= est:
        x, y = MOT[2]; k = u - est
        random.seed(11)
        for i in range(26):     # metralla
            a = random.uniform(-0.6, 3.6); vel = random.uniform(500, 1100)
            r0 = min(vel * k, random.uniform(180, 520))
            d.line([(x, y), (x + r0 * math.cos(a), y - r0 * math.sin(a) * 0.8)], fill=(255, 200 - i * 4, 60, 220), width=4)
        rr = 40 + 160 * ease(cl(k / 0.5))
        al = int(230 * (1 - cl((k - 0.4) / 1.2)))
        if al > 0:
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 150, 40, al))
        d.ellipse([x - 30, y - 30, x + 30, y + 30], fill=RED + (255,))
        if k > 0.6:   # fuga de combustible por detrás del ala
            for j in range(18):
                yy = 640 + ((u * 300 + j * 40) % 420)
                d.ellipse([x - 120 - j % 3 * 30 - 5, yy - 5, x - 120 - j % 3 * 30 + 5, yy + 5], fill=(200, 170, 255, 170))
    for i, (t, txt, (lx, ly)) in enumerate(p.get('danos', [])):
        k = ease_back(cl((u - t) / 0.4))
        if k <= 0:
            continue
        d.ellipse([lx - 16 * k, ly - 16 * k, lx + 16 * k, ly + 16 * k], fill=RED + (255,))
        ty = 190 + i * 74
        d.line([(lx, ly), (330, ty + 22)], fill=RED + (170,), width=3)
        d.text((60, ty), txt, font=F(BCX, 46), fill=WHT + (int(255 * cl((u - t) / 0.3)),))
    if p.get('titulo'):
        d.text((60, 50), p['titulo'], font=F(BCX, 66), fill=WHT + (255,))
    _pie(d, 'RECREACIÓN · ESQUEMA DEL A380, NO ES EL AVIÓN REAL')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ pantalla de avisos
def avisos(img, u, D, p):
    """Cascada de avisos con contador. p: hasta (n final, 80), dur_cuenta (s), titulo."""
    im = Image.new('RGB', (W, H), (4, 6, 10)); d = ImageDraw.Draw(im, 'RGBA')
    x0, y0, x1, y1 = 360, 120, 1560, 940
    d.rounded_rectangle([x0 - 30, y0 - 30, x1 + 30, y1 + 30], 30, fill=(28, 30, 36, 255))
    d.rectangle([x0, y0, x1, y1], fill=(0, 0, 0, 255))
    n_fin = p.get('hasta', 80); dc = p.get('dur_cuenta', max(D - 1.2, 1.5))
    k = cl(u / dc); n = int(n_fin * (k ** 1.3))
    cols = [AMB, AMB, RED, AMB, CYAN, AMB, RED]
    lineas = min(n, 13)
    for i in range(lineas):
        idx = n - lineas + i + 1
        c = cols[idx % len(cols)]
        y = y0 + 30 + i * 60
        d.text((x0 + 40, y), f'AVISO {idx:02d}', font=F(B6B, 40), fill=c + (255,))
        w = 260 + (idx * 97) % 420
        d.rectangle([x0 + 330, y + 12, x0 + 330 + w, y + 34], fill=c + (150,))
    if n > 0 and int(u * 4) % 2 == 0:
        d.rectangle([x0 + 10, y0 + 20 + (lineas - 1) * 60, x0 + 24, y0 + 70 + (lineas - 1) * 60], fill=WHT + (255,))
    s = f'{n}' + ('+' if n >= n_fin else '')
    d.text((x1 + 60, 400), s, font=F(BCX, 220), fill=(RED if n >= n_fin else WHT) + (255,), anchor='la')
    d.text((x1 + 64, 640), 'AVISOS', font=F(BCX, 56), fill=GRY + (255,), anchor='la')
    if p.get('titulo'):
        d.text((W / 2, 1010), p['titulo'], font=F(BCX, 54), fill=WHT + (255,), anchor='mm')
    _pie(d, 'RECREACIÓN · MENSAJES GENÉRICOS, NO SON LOS DEL VUELO')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ carta Singapur / Batam
JOHOR = [(103.2, 1.75), (103.2, 1.42), (103.45, 1.33), (103.62, 1.35), (103.72, 1.45), (103.85, 1.47), (104.0, 1.44), (104.1, 1.42),
         (104.28, 1.36), (104.32, 1.55), (104.2, 1.75)]
SINGAPUR = [(103.62, 1.30), (103.70, 1.25), (103.85, 1.26), (103.98, 1.31), (104.04, 1.36), (103.98, 1.41), (103.82, 1.44), (103.68, 1.40)]
BATAM = [(103.92, 1.18), (104.10, 1.18), (104.15, 1.08), (104.08, 0.98), (103.97, 1.00), (103.90, 1.08)]
BINTAN = [(104.25, 1.18), (104.55, 1.20), (104.65, 1.05), (104.55, 0.88), (104.35, 0.90), (104.22, 1.02)]
CHANGI = (103.99, 1.36); SOBRE_BATAM = (104.05, 1.08)
SALIDA = [CHANGI, (104.08, 1.26), SOBRE_BATAM]
ESPERA = [SOBRE_BATAM, (104.30, 0.98), (104.75, 1.05), (104.95, 1.25), (104.75, 1.45), (104.40, 1.40), (104.25, 1.20), (104.50, 1.05),
          (104.85, 1.12), (104.95, 1.30), (104.70, 1.48), (104.35, 1.50)]
VUELTA = [(104.35, 1.50), (104.20, 1.42), (104.05, 1.38), CHANGI]


def singapur(img, u, D, p):
    """p: fase 'salida' | 'espera' | 'vuelta'."""
    fase = p.get('fase', 'salida')
    cap = [('costa', JOHOR, 0), ('isla', SINGAPUR, 0), ('isla', BATAM, 0), ('isla', BINTAN, 0),
           ('punto', CHANGI, '' if fase == 'vuelta' else 'CHANGI', CYAN, 0.2), ('texto', (60, 120), 'SINGAPUR · INDONESIA', GRY, 0.2, 30)]
    if fase == 'salida':
        cap += [('ruta', SALIDA, CYAN, 0.3, 2.6, '', False), ('avion', SALIDA, 0.3, 2.6), ('punto', SOBRE_BATAM, '10:01 · SOBRE BATAM', RED, 2.6)]
        cams = p.get('cams', [(0, 103.95, 1.30, 1500), (2.6, 104.03, 1.15, 2200)])
        tit = p.get('titulo', '4 NOV 2010 · DESPEGUE HACIA SÍDNEY')
    elif fase == 'espera':
        cap += [('ruta', SALIDA, CYAN, 0, 0.1, '', False), ('punto', SOBRE_BATAM, 'ESTALLIDO', RED, 0.1),
                ('ruta', ESPERA, AMB, 0.3, max(D - 0.6, 1), '', True), ('avion', ESPERA, 0.3, max(D - 0.6, 1))]
        cams = p.get('cams', [(0, 104.35, 1.22, 1250)])
        tit = p.get('titulo', 'EN ESPERA · CASI DOS HORAS')
    else:
        cap += [('ruta', VUELTA, MAG, 0.3, 2.8, '', False), ('avion', VUELTA, 0.3, 2.8), ('punto', CHANGI, '11:45 · ATERRIZA', GRN, 2.8)]
        cams = p.get('cams', [(0, 104.15, 1.38, 1800), (2.8, 104.0, 1.36, 2600)])
        tit = p.get('titulo', 'VUELTA A CHANGI')
    return J.carta(img, u, D, dict(cams=cams, capas=cap, titulo=tit))


# ------------------------------------------------------------------ pista y margen
def pista(img, u, D, p):
    """Pista vista desde arriba; el avión frena y se para a unos 100 m del final. p: peso, velocidad, ruedas (t), titulo."""
    im, d = _base()
    x0, x1, y = 120, 1800, 560
    d.rectangle([x0, y - 110, x1, y + 110], fill=(46, 50, 58, 255))
    for x in range(x0 + 60, x1 - 60, 120):
        d.rectangle([x, y - 6, x + 60, y + 6], fill=WHT + (220,))
    for i in range(8):
        d.rectangle([x0 + 10, y - 95 + i * 25, x0 + 70, y - 82 + i * 25], fill=WHT + (230,))
    fin = x1 - 120          # 100 m (esquema): la franja final
    d.rectangle([fin, y - 110, x1, y + 110], fill=(80, 40, 40, 255))
    k = ease(cl((u - 0.3) / max(p.get('frena', 3.0), 0.5)))
    xa = x0 + 140 + (fin - 30 - x0 - 140) * (1 - (1 - k) ** 2)
    random.seed(5)
    # marcas de neumático
    rt = p.get('ruedas')
    if rt is not None and u > rt:
        for j in range(4):
            yy = y - 50 + j * 33
            d.line([(x0 + 500, yy), (xa - 40, yy)], fill=(20, 20, 20, 200), width=7)
    J.avion_icono(d, xa, y, 70, math.pi / 2)
    if k > 0.98:
        q = ease_back(cl((u - 0.3 - p.get('frena', 3.0)) / 0.5))
        d.line([(xa + 40, y + 170), (x1, y + 170)], fill=AMB + (255,), width=5)
        for xx in (xa + 40, x1):
            d.line([(xx, y + 150), (xx, y + 190)], fill=AMB + (255,), width=5)
        d.text(((xa + x1) / 2, y + 205), '≈100 m', font=F(BCX, int(70 * q) + 1), fill=AMB + (255,), anchor='ma')
    filas = [p.get('peso'), p.get('velocidad')]
    for i, s in enumerate([f for f in filas if f]):
        a = int(255 * cl((u - 0.4 - i * 0.6) / 0.4))
        d.text((x0, 150 + i * 80), s, font=F(BCX, 62), fill=(RED if i == 0 else WHT) + (a,))
    if rt is not None and u > rt:
        q = ease_back(cl((u - rt) / 0.4))
        d.text((x1, 160), '4 NEUMÁTICOS REVENTADOS', font=F(BCX, int(56 * q) + 1), fill=RED + (255,), anchor='ra')
    if p.get('titulo'):
        d.text((W / 2, 960), p['titulo'], font=F(BCX, 60), fill=WHT + (255,), anchor='mm')
    _pie(d, 'ESQUEMA · NO A ESCALA')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ motor 1 visto de frente
def motor(img, u, D, p):
    """Fan girando. p: espuma (t inicio), apaga (t en que se para), titulo, sub."""
    im, d = _base()
    cx, cy, R = W / 2, 540, 360
    d.ellipse([cx - R - 40, cy - R - 40, cx + R + 40, cy + R + 40], fill=(120, 126, 138, 255))
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(14, 16, 20, 255))
    ap = p.get('apaga')
    vel = 9.0 if ap is None or u < ap else 9.0 * max(0.0, 1 - (u - ap) / 1.5)
    ang0 = u * vel if ap is None or u < ap else ap * 9.0 + 9.0 * (1.5 / 2) * (1 - (1 - min(1, (u - ap) / 1.5)) ** 2)
    for i in range(22):
        a = ang0 + i * 2 * math.pi / 22
        pts = [(cx + 70 * math.cos(a), cy + 70 * math.sin(a)), (cx + R * 0.96 * math.cos(a + 0.18), cy + R * 0.96 * math.sin(a + 0.18)),
               (cx + R * 0.96 * math.cos(a + 0.30), cy + R * 0.96 * math.sin(a + 0.30)), (cx + 70 * math.cos(a + 0.2), cy + 70 * math.sin(a + 0.2))]
        d.polygon(pts, fill=(150, 156, 168, 255))
    d.ellipse([cx - 80, cy - 80, cx + 80, cy + 80], fill=(200, 205, 215, 255))
    d.line([(cx - 20, cy - 60), (cx + 20, cy + 60)], fill=(40, 40, 40, 255), width=10)
    es = p.get('espuma')
    if es is not None and u > es:
        random.seed(3); k = cl((u - es) / 2.5)
        for _ in range(int(500 * k)):
            a = random.uniform(0, 2 * math.pi); r = random.uniform(0, R + 60) * (0.4 + 0.6 * k)
            x, y = cx + r * math.cos(a), cy + r * math.sin(a) * 0.9 + 60 * k
            rr = random.uniform(10, 34)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(240, 244, 248, 200))
    d.text((60, 50), p.get('titulo', 'MOTOR 1'), font=F(BCX, 72), fill=WHT + (255,))
    if p.get('sub'):
        d.text((60, 140), p['sub'], font=F(B6B, 40), fill=AMB + (255,))
    _pie(d, 'RECREACIÓN · ESQUEMA')
    return _fin(img, im, u, D)


# ------------------------------------------------------------------ tubería de aceite en corte
def tuberia(img, u, D, p):
    """Corte de la tubería: taladro descentrado, pared fina, grieta, fuga y fuego. p: fase 'corte' | 'grieta'."""
    im, d = _base()
    fase = p.get('fase', 'corte')
    cx, cy, R = 700, 540, 300
    k = ease(cl(u / 1.2))
    off = 95 * k                      # el taladro se desplaza hacia un lado
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(180, 160, 120, 255))
    r = 190
    d.ellipse([cx - r + off, cy - r, cx + r + off, cy + r], fill=(30, 26, 18, 255))
    d.ellipse([cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6], outline=(255, 255, 255, int(140 * (1 - k))), width=4)
    if u > 1.3:
        q = ease_back(cl((u - 1.3) / 0.4))
        xw = cx + R - 4
        d.line([(xw - 2, cy - 140), (xw - 2, cy + 140)], fill=RED + (255,), width=6)
        d.line([(xw + 10, cy - 120), (1180, 260)], fill=RED + (200,), width=4)
        d.text((1190, 200), 'PARED', font=F(BCX, int(64 * q) + 1), fill=RED + (255,))
        d.text((1190, 270), 'DEMASIADO FINA', font=F(BCX, int(64 * q) + 1), fill=RED + (255,))
    if fase == 'grieta':
        t1 = 0.4
        g = cl((u - t1) / 0.8)
        if g > 0:
            pts = [(cx + R - 4, cy - 10), (cx + R - 30 * g, cy + 6), (cx + R - 60 * g, cy - 8), (cx + R - 85 * g, cy + 4)]
            d.line(pts, fill=(10, 10, 10, 255), width=7)
        f = cl((u - 1.4) / 0.6)
        if f > 0:
            for j in range(12):
                yy = cy + ((u * 260 + j * 45) % 420)
                d.ellipse([cx + R + 10 - 8, yy - 12, cx + R + 10 + 8, yy + 12], fill=(140, 100, 30, int(220 * f)))
        q = cl((u - 2.4) / 0.8)
        if q > 0:
            random.seed(9)
            for _ in range(90):
                x = cx + R + random.uniform(-40, 260); y = cy + 300 - random.uniform(0, 380) * q
                rr = random.uniform(14, 44) * q
                c = random.choice([(255, 120, 30), (255, 190, 60), (230, 60, 30)])
                d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=c + (170,))
    d.text((60, 50), p.get('titulo', 'TUBERÍA DE ACEITE · MOTOR 2'), font=F(BCX, 66), fill=WHT + (255,))
    _pie(d, 'ESQUEMA · CORTE NO A ESCALA · ATSB / ROLLS-ROYCE')
    return _fin(img, im, u, D)


ANIM = dict(jq_a380=a380, jq_avisos=avisos, jq_mapa=singapur, jq_pista=pista, jq_motor=motor, jq_tuberia=tuberia)
J.M.ANIM.update(ANIM)
J.M.CENTRALES |= set(ANIM)
V.LLENAS |= set(ANIM)
J.MotorJA.LLENAS = V.LLENAS
J.M.CONVIVEN |= {(a, b) for a in ANIM for b in V.ENCIMA}
