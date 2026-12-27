"""Estilo de montaje de HistoriasProhibidas: «El expediente» (D-ESTILO-HP, CANALES/jager-crime/GUIA_ESTILO.md).

Usa el motor común (planos, reparto anti-repetición, sincronía, render) con identidad propia:
papel, sepia y un único acento rojo lacre; EB Garamond (títulos) y Special Elite / Courier Prime (datos);
rótulo tecleado, pestañas de archivo, nota en el margen (bucle abierto), croquis a tinta, hoja «lo que consta /
lo que no consta», recorte de prensa recreado y carpeta que se cierra. Transiciones: fundido a negro, destello de
proyector y paso de página. Nada de Código Mafia (sellos, candado, terminal, whip, Inter, amarillo) ni de
Jager Aviación (cian, cartas aeronáuticas, Barlow, B612).
"""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
import motor as M

W, H, FPS = M.W, M.H, M.FPS
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fuentes')
GAR = os.path.join(FD, 'EBGaramond-ExtraBold.ttf'); GARB = os.path.join(FD, 'EBGaramond-Bold.ttf')
GARR = os.path.join(FD, 'EBGaramond-Regular.ttf'); ELI = os.path.join(FD, 'SpecialElite-Regular.ttf')
CPB = os.path.join(FD, 'CourierPrime-Bold.ttf')

CARBON = (20, 17, 16); PAPEL = (232, 220, 197); PAPEL2 = (214, 199, 170); AMBAR = (176, 128, 70)
LACRE = (150, 28, 28); LACRE_V = (190, 38, 34); TINTA = (38, 30, 26); HUESO = (240, 230, 210); GRIS = (150, 138, 120)

_FC = {}


def F(path, size):
    k = (path, int(size))
    if k not in _FC:
        _FC[k] = ImageFont.truetype(path, int(size))
    return _FC[k]


ease = M.ease; ease_back = M.ease_back; fade = M.fade


def cl(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def capa():
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); return L, ImageDraw.Draw(L)


def pegar(img, L, alpha=1.0):
    if alpha <= 0:
        return img
    if alpha < 1:
        L.putalpha(L.getchannel('A').point(lambda v: int(v * alpha)))
    img = img.convert('RGB') if img.mode != 'RGB' else img
    img.paste(L, (0, 0), L)
    return img


def tw(s, ft):
    return ft.getlength(s)


def ajustar(s, path, size, ancho):
    ft = F(path, size)
    return ft if tw(s, ft) <= ancho else F(path, size * ancho / tw(s, ft))


def sombra_txt(d, xy, s, ft, col, a=255, anchor='la', sombra=170):
    x, y = xy
    if sombra:
        d.text((x + 4, y + 5), s, font=ft, fill=(0, 0, 0, int(sombra * a / 255)), anchor=anchor)
    d.text((x, y), s, font=ft, fill=col + (int(a),), anchor=anchor)


def escribir(s, u, cps=22):
    return s[:max(0, int(u * cps))]


_PAPEL = {}


def textura_papel(w, h, tono=PAPEL, seed=3):
    """Papel envejecido (ruido suave + manchas + bordes oscuros), cacheado por tamaño."""
    k = (w, h, tono, seed)
    if k not in _PAPEL:
        r = np.random.default_rng(seed)
        base = np.ones((h, w, 3), np.float32) * np.array(tono, np.float32)
        n = r.normal(0, 7, (h // 4 + 1, w // 4 + 1)).astype(np.float32)
        n = np.asarray(Image.fromarray(np.clip(n + 128, 0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) - 128
        yy, xx = np.mgrid[0:h, 0:w]
        borde = np.clip(1 - 0.35 * (np.maximum(np.abs(xx / w - 0.5), np.abs(yy / h - 0.5)) * 2) ** 3, 0.6, 1)
        a = (base + n[..., None]) * borde[..., None]
        _PAPEL[k] = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    return _PAPEL[k]


# ------------------------------------------------------------------ banco con gradación sepia
class BancoHP(M.Banco):
    @staticmethod
    def _grado(im):
        im = ImageEnhance.Contrast(im).enhance(1.12)
        g = np.asarray(ImageOps.grayscale(im)).astype(np.float32) / 255
        col = np.asarray(im).astype(np.float32)
        sep_os = np.array([24, 19, 16], np.float32); sep_cl = np.array([238, 222, 192], np.float32)
        sep = sep_os + (sep_cl - sep_os) * g[..., None] ** 0.95
        a = sep * 0.82 + col * 0.18          # casi monocromo, con un resto de color
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


# ------------------------------------------------------------------ rótulos
def tecleado(img, u, D, p):
    """Rótulo tecleado letra a letra sobre una tira de papel (arriba a la izquierda). p: lineas=[str]"""
    L, d = capa(); a = fade(u, D, 0.01, 0.35)
    lineas = p['lineas']; ft = F(ELI, p.get('size', 46))
    anchos = [tw(s, ft) for s in lineas]; w = max(anchos) + 90; h = len(lineas) * 64 + 50
    x0, y0 = 90, 90
    k = ease(cl(u / 0.25))
    tira = textura_papel(int(w), int(h), PAPEL, 5).convert('RGBA')
    tira.putalpha(int(235 * k))
    L.paste(tira, (x0, y0), tira)
    d.rectangle([x0, y0, x0 + 8, y0 + h], fill=LACRE + (int(255 * k),))
    t = u - 0.2
    for i, s in enumerate(lineas):
        vis = escribir(s, t, p.get('cps', 26)); t -= len(s) / p.get('cps', 26) + 0.15
        d.text((x0 + 40, y0 + 25 + i * 64), vis, font=ft, fill=TINTA + (255,))
        if 0 < len(vis) < len(s):
            cx = x0 + 40 + tw(vis, ft) + 4
            d.rectangle([cx, y0 + 30 + i * 64, cx + 4, y0 + 74 + i * 64], fill=TINTA + (200,))
    return pegar(img, L, a)


def pestana(img, u, D, p):
    """Pestaña de carpeta de archivo que baja desde arriba: «EXPEDIENTE · PARTE II» + título. ≤ 2 s, no tapa la escena."""
    L, d = capa(); a = fade(u, D, 0.01, 0.35)
    k = ease_back(cl(u / 0.45))
    ft1 = F(CPB, 34); ft2 = ajustar(p['titulo'], GAR, 92, 1100)
    w = max(tw(p['parte'], ft1), tw(p['titulo'], ft2)) + 160; h = 200
    x0 = (W - w) / 2; y0 = -h + (h + 70) * k
    d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(70 * fade(u, D, 0.15, 0.3))))
    hoja = textura_papel(int(w), int(h), PAPEL2, 9).convert('RGBA')
    L.paste(hoja, (int(x0), int(y0)), hoja)
    d.rectangle([x0 + 40, y0 - 30, x0 + 330, y0 + 4], fill=PAPEL2 + (255,))            # lengüeta
    d.text((x0 + 185, y0 - 13), 'EXPEDIENTE', font=F(CPB, 24), fill=TINTA + (255,), anchor='mm')
    d.text((W / 2, y0 + 52), p['parte'], font=ft1, fill=LACRE + (255,), anchor='mm')
    d.text((W / 2, y0 + 128), p['titulo'], font=ft2, fill=TINTA + (255,), anchor='mm')
    return pegar(img, L, a)


def margen(img, u, D, p):
    """Nota manuscrita en el margen (bucle abierto), fija arriba a la derecha. p: texto, respuesta (opc.), resolver (s desde t0)."""
    L, d = capa()
    k = ease(cl(u / 0.6)); a = fade(u, D, 0.01, 0.6)
    res = p.get('resolver'); resuelto = res is not None and u >= res
    s = p['texto']; ft = F(ELI, 40 if not resuelto else 44)
    w = 560; x0 = W - w - 70; y0 = 70
    lineas = _partir(s, ft, w - 60)
    hres = 0
    if resuelto:
        rl = _partir(p['respuesta'], F(ELI, 42), w - 60); hres = len(rl) * 52 + 20
    h = len(lineas) * 50 + 60 + hres
    nota = textura_papel(w, int(h), HUESO, 11).convert('RGBA').rotate(-2, expand=True, resample=Image.BICUBIC)
    nota.putalpha(nota.getchannel('A').point(lambda v: int(v * 0.93)))
    L.paste(nota, (int(x0 + 30 * (1 - k)), y0), nota)
    for i, ln in enumerate(lineas):
        d.text((x0 + 34, y0 + 30 + i * 50), ln, font=ft, fill=TINTA + (255,))
    if resuelto:
        kk = ease(cl((u - res) / 0.6))
        for i, ln in enumerate(lineas):
            yy = y0 + 56 + i * 50
            d.line([(x0 + 30, yy), (x0 + 30 + (tw(ln, ft) + 10) * kk, yy - 6)], fill=LACRE_V + (255,), width=5)
        for i, ln in enumerate(rl):
            d.text((x0 + 34, y0 + 40 + len(lineas) * 50 + i * 52), ln, font=F(ELI, 42), fill=LACRE + (int(255 * kk),))
    else:
        d.line([(x0 + 34, y0 + 36 + len(lineas) * 50), (x0 + 34 + 200 * k, y0 + 36 + len(lineas) * 50)], fill=LACRE_V + (255,), width=4)
    return pegar(img, L, a * k)


def _partir(s, ft, ancho):
    out, cur = [], ''
    for w_ in s.split():
        t = (cur + ' ' + w_).strip()
        if tw(t, ft) > ancho and cur:
            out.append(cur); cur = w_
        else:
            cur = t
    if cur:
        out.append(cur)
    return out


def palabra(img, u, D, p):
    """Texto grande centrado (gancho o golpe). p: lineas=[(str,color)], size, fondo"""
    L, d = capa(); a = fade(u, D, 0.01, 0.3)
    if p.get('fondo', True):
        d.rectangle([0, 0, W, H], fill=CARBON + (int(170 * fade(u, D, 0.1, 0.3)),))
    size = p.get('size', 170); lineas = p['lineas']
    y = H / 2 - len(lineas) * size * 0.64 + p.get('dy', 0)          # interlineado ≥ 1,1 real (v6 HP: los títulos de dos líneas se montaban)
    for i, ln in enumerate(lineas):
        s, col = (ln, HUESO) if isinstance(ln, str) else ln
        ki = ease(cl((u - i * p.get('stagger', 0.25)) / 0.35))
        if ki <= 0:
            continue
        ft = ajustar(s, GAR, size, W - 240)
        sombra_txt(d, (W / 2, y + i * size * 1.28 + 24 * (1 - ki)), s, ft, col, 255 * ki, anchor='ma')
    if p.get('subrayar', True):
        kk = ease(cl((u - 0.3) / 0.5))
        yy = y + len(lineas) * size * 1.28 + 30
        d.line([(W / 2 - 260 * kk, yy), (W / 2 + 260 * kk, yy)], fill=LACRE_V + (255,), width=6)
    return pegar(img, L, a)


def cifra(img, u, D, p):
    """Cifra grande que cuenta hasta n, con pie en máquina de escribir. p: n, pie, sufijo"""
    L, d = capa(); a = fade(u, D, 0.01, 0.3)
    d.rectangle([0, 0, W, H], fill=CARBON + (int(175 * fade(u, D, 0.12, 0.3)),))
    k = ease(cl(u / p.get('dur', 0.9))); v = int(round(p['n'] * k))
    s = f"{v}{p.get('sufijo', '')}"
    sombra_txt(d, (W / 2, 250), s, F(GAR, p.get('size', 300)), p.get('color', HUESO), anchor='ma')
    if p.get('pie'):
        d.text((W / 2, 690), escribir(p['pie'], u - 0.3, 70), font=ajustar(p['pie'], ELI, 50, W - 200), fill=HUESO + (255,), anchor='ma')
    return pegar(img, L, a)


def pregunta(img, u, D, p):
    L, d = capa(); a = fade(u, D, 0.01, 0.3)
    d.rectangle([0, 0, W, H], fill=CARBON + (int(170 * fade(u, D, 0.12, 0.3)),))
    k = ease(cl(u / 0.45))
    for i, s in enumerate(p['lineas']):
        ft = ajustar(s, GAR, p.get('size', 120), W - 260)
        sombra_txt(d, (W / 2, 330 + i * p.get('size', 120) * 1.1 + 20 * (1 - k)), s, ft, HUESO, 255 * k, anchor='ma')
    if p.get('pie'):          # v2 (Fago): pie en hueso, más grande y subrayado en rojo, legible sobre fondo oscuro
        kp = cl((u - 0.8) / 0.4); ftp = F(ELI, 62)
        d.text((W / 2, 790), p['pie'], font=ftp, fill=HUESO + (int(255 * kp),), anchor='ma')
        wp = tw(p['pie'], ftp) * kp
        d.line([(W / 2 - wp / 2, 875), (W / 2 + wp / 2, 875)], fill=LACRE_V + (255,), width=6)
    return pegar(img, L, a)


def etiqueta(img, u, D, p):
    """Ficha mecanografiada pequeña abajo a la izquierda (nombre, cargo, dato). p: texto"""
    L, d = capa(); k = ease(cl(u / 0.3)); s = p['texto']; ft = F(CPB, 34)
    w = tw(s, ft) + 70; x = 70 - 30 * (1 - k); y = H - 190
    tira = textura_papel(int(w), 66, HUESO, 2).convert('RGBA'); L.paste(tira, (int(x), y), tira)
    d.rectangle([x, y, x + 8, y + 66], fill=LACRE + (255,))
    d.text((x + 34, y + 33), escribir(s, u, 40), font=ft, fill=TINTA + (255,), anchor='lm')
    return pegar(img, L, fade(u, D, 0.01, 0.3) * k)


def recreacion(img, u, D, p):
    L, d = capa(); s = p.get('texto', 'RECREACIÓN · IMAGEN GENERADA')
    d.text((70, H - 50), s, font=F(CPB, 26), fill=HUESO + (190,), anchor='ls')
    return pegar(img, L, fade(u, D, 0.2, 0.2))


# ------------------------------------------------------------------ documentos
def consta(img, u, D, p):
    """Hoja mecanografiada a dos columnas: LO QUE CONSTA / LO QUE NO CONSTA (o una sola). p: consta=[..], no=[..], titulo"""
    L, d = capa(); a = fade(u, D, 0.01, 0.35)
    k = ease(cl(u / 0.45))
    w, h = 1560, 820; x0 = (W - w) / 2; y0 = (H - h) / 2 + 60 * (1 - k)
    d.rectangle([0, 0, W, H], fill=CARBON + (int(150 * fade(u, D, 0.15, 0.3)),))
    hoja = textura_papel(w, h, PAPEL, 21).convert('RGBA'); L.paste(hoja, (int(x0), int(y0)), hoja)
    d.text((x0 + 60, y0 + 40), p.get('titulo', 'EXPEDIENTE · HOJA DE RESUMEN'), font=F(CPB, 34), fill=TINTA + (255,))
    d.line([(x0 + 60, y0 + 92), (x0 + w - 60, y0 + 92)], fill=TINTA + (200,), width=2)
    cab = p.get('cabeceras', ('LO QUE CONSTA', 'LO QUE NO CONSTA'))      # opcional (v7 HP: «LO QUE PIDE / LO QUE NO PIDE»)
    cols = [(cab[0], p.get('consta', []), TINTA)]
    if p.get('no'):
        cols.append((cab[1], p['no'], LACRE))
    cw = (w - 120) / len(cols); t = u - 0.4
    for ci, (cab, items, col) in enumerate(cols):
        cx = x0 + 60 + ci * cw
        d.text((cx, y0 + 120), cab, font=F(CPB, 40), fill=col + (255,))
        yy = y0 + 190
        for it in items:
            for ln in _partir('— ' + it, F(ELI, 38), cw - 40):
                vis = escribir(ln, t, 45); t -= len(ln) / 45
                d.text((cx, yy), vis, font=F(ELI, 38), fill=TINTA + (255,)); yy += 52
            yy += 14
    return pegar(img, L, a)


def recorte(img, u, D, p):
    """Recorte de prensa recreado (sin cabecera real), algo girado. p: titular, fecha, cuerpo (opc.)"""
    L, d = capa(); a = fade(u, D, 0.01, 0.35); k = ease(cl(u / 0.5))
    w, h = 980, 640
    pap = textura_papel(w, h, (226, 216, 194), 33)
    dp = ImageDraw.Draw(pap)
    dp.text((40, 30), p.get('fecha', ''), font=F(CPB, 28), fill=GRIS)
    dp.line([(40, 75), (w - 40, 75)], fill=TINTA, width=3)
    y = 100
    for ln in _partir(p['titular'], F(GAR, 74), w - 80):
        dp.text((40, y), ln, font=F(GAR, 74), fill=TINTA); y += 82
    r = random.Random(4)
    for i in range(9):                    # columnas de texto ilegible (no se inventa contenido)
        yy = y + 30 + i * 30
        if yy > h - 40:
            break
        for c in range(2):
            x = 40 + c * (w - 80) / 2; ln = (w - 120) / 2 * r.uniform(0.75, 1.0)
            dp.line([(x, yy), (x + ln, yy)], fill=(120, 110, 95), width=10)
    pap = pap.rotate(p.get('giro', 3) * (1 - 0.3 * k), expand=True, resample=Image.BICUBIC, fillcolor=(0, 0, 0, 0)).convert('RGBA')
    m = Image.new('L', (w, h), 255).rotate(p.get('giro', 3) * (1 - 0.3 * k), expand=True)
    pap.putalpha(m)
    d.rectangle([0, 0, W, H], fill=CARBON + (int(140 * fade(u, D, 0.15, 0.3)),))
    s = 0.85 + 0.15 * k
    pap = pap.resize((int(pap.width * s), int(pap.height * s)), Image.BICUBIC)
    L.paste(pap, (int((W - pap.width) / 2), int((H - pap.height) / 2 + 40 * (1 - k))), pap)
    d.text((70, H - 50), 'RECORTE RECREADO · NO ES UN DOCUMENTO ORIGINAL', font=F(CPB, 24), fill=HUESO + (190,), anchor='ls')
    return pegar(img, L, a)


def croquis(img, u, D, p):
    """Croquis a tinta que se dibuja solo sobre papel. p: modo 'fincas' | 'ruta', titulo, puntos [(x,y,etiqueta)]"""
    L, d = capa(); a = fade(u, D, 0.01, 0.4)
    hoja = textura_papel(W, H, PAPEL, 41).convert('RGBA')
    L.paste(hoja, (0, 0), hoja)
    k = ease(cl(u / p.get('dur', 2.2)))
    if p.get('titulo'):
        d.text((110, 90), p['titulo'], font=F(CPB, 40), fill=TINTA + (255,))
    if p['modo'] == 'fincas':
        A = [(380, 300), (930, 260), (960, 820), (360, 860)]
        B = [(960, 260), (1540, 330), (1560, 840), (990, 820)]
        for poly, nom, kt in ((A, 'IZQUIERDO', 0.0), (B, 'CABANILLAS', 0.25)):
            _trazo(d, poly + [poly[0]], cl((k - kt) / 0.6), TINTA, 6)
            cx = sum(x for x, _ in poly) / 4; cy = sum(y for _, y in poly) / 4
            d.text((cx, cy), nom, font=F(ELI, 56), fill=TINTA + (int(255 * cl((k - kt - 0.4) / 0.3)),), anchor='mm')
        kk = cl((k - 0.75) / 0.25)
        for i in range(14):                                  # linde discontinua en rojo
            t0 = i / 14; t1 = t0 + 0.035
            if t0 < kk:
                y0 = 250 + (850 - 250) * t0; y1 = 250 + (850 - 250) * min(t1, kk)
                d.line([(946 + 6 * math.sin(i), y0), (946 + 6 * math.sin(i + 1), y1)], fill=LACRE_V + (255,), width=8)
        if kk > 0.9:
            d.text((990, 560), 'LA LINDE', font=F(ELI, 44), fill=LACRE + (255,))
    elif p['modo'] == 'ruta':
        pts = p['puntos']
        n = len(pts)
        for i, (x, y, nom) in enumerate(pts):
            ki = cl((k - i / n) / (1 / n))
            if ki > 0:
                d.ellipse([x - 16, y - 16, x + 16, y + 16], outline=TINTA + (255,), width=5)
                d.text((x, y + 34), nom, font=F(ELI, 46), fill=TINTA + (int(255 * ki),), anchor='ma')
            if i + 1 < n and ki > 0:
                x1, y1 = pts[i + 1][:2]
                _trazo(d, [(x, y), ((x + x1) / 2, (y + y1) / 2 - 60), (x1, y1)], cl(ki * 1.2), LACRE_V, 6, punteado=True)
    elif p['modo'] == 'espana':
        # croquis de la península (contorno simplificado) con los lugares del caso, que se van marcando
        X0, X1, Y0, Y1 = -9.8, 4.6, 35.6, 44.2
        sx = 1300 / (X1 - X0); ox, oy = (W - 1300) / 2, 170
        pr = lambda lon, lat: (ox + (lon - X0) * sx * 0.82 + 120, oy + (Y1 - lat) * sx)
        _trazo(d, [pr(*q) for q in ESPANA], cl(k / 0.55), TINTA, 5)
        for isla in BALEARES:
            if k > 0.45:
                d.polygon([pr(*q) for q in isla], outline=TINTA + (255,))
        pts = p['puntos']
        for i, (lon, lat, nom) in enumerate(pts):
            ki = cl((k - 0.55 - i * 0.12) / 0.15)
            if ki <= 0:
                continue
            x, y = pr(lon, lat); r = 14 + 10 * (1 - ki)
            d.ellipse([x - r, y - r, x + r, y + r], fill=LACRE_V + (int(255 * ki),), outline=TINTA + (255,), width=3)
            lado = p.get('lados', {}).get(nom, 'r')
            d.text((x + 30 if lado == 'r' else x - 30, y), nom, font=F(ELI, 44), fill=TINTA + (int(255 * ki),), anchor='lm' if lado == 'r' else 'rm')
    return pegar(img, L, a)


ESPANA = [(-9.3, 43.0), (-8.0, 43.7), (-5.0, 43.6), (-1.8, 43.4), (0.7, 42.8), (3.2, 42.4), (3.3, 42.2), (2.2, 41.4), (0.9, 41.0),
          (0.2, 40.0), (-0.3, 39.4), (0.2, 38.8), (-0.5, 38.2), (-0.8, 37.6), (-1.6, 37.0), (-2.1, 36.7), (-4.4, 36.7), (-5.6, 36.0),
          (-6.3, 36.6), (-7.4, 37.2), (-7.0, 38.0), (-7.3, 39.5), (-6.9, 41.0), (-8.2, 42.0), (-8.9, 42.1), (-9.3, 43.0)]
BALEARES = [[(1.2, 38.9), (1.6, 38.9), (1.6, 39.1), (1.3, 39.1)], [(2.4, 39.4), (3.4, 39.3), (3.3, 39.9), (2.6, 39.8)]]


def _trazo(d, pts, k, col, w, punteado=False):
    if k <= 0:
        return
    seg = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    tot = sum(math.dist(a_, b_) for a_, b_ in seg); falta = tot * k
    for idx, (a_, b_) in enumerate(seg):
        Ls = math.dist(a_, b_)
        if falta <= 0:
            break
        f = min(1, falta / Ls)
        e = (a_[0] + (b_[0] - a_[0]) * f, a_[1] + (b_[1] - a_[1]) * f)
        if punteado:
            n = int(Ls * f / 26)
            for j in range(n):
                if j % 2 == 0:
                    t0, t1 = j / (Ls / 26), (j + 1) / (Ls / 26)
                    d.line([(a_[0] + (b_[0] - a_[0]) * t0, a_[1] + (b_[1] - a_[1]) * t0),
                            (a_[0] + (b_[0] - a_[0]) * t1, a_[1] + (b_[1] - a_[1]) * t1)], fill=col + (255,), width=w)
        else:
            d.line([a_, e], fill=col + (255,), width=w)
        falta -= Ls


# ------------------------------------------------------------------ suscripción y pantalla final
def suscribir(img, u, D, p):
    L, d = capa(); a = fade(u, D, 0.01, 0.4)
    k = ease_back(cl(u / 0.4)); hecho = u > 1.6
    x, y = W / 2 - 300, H - 260 + 60 * (1 - k)
    hoja = textura_papel(600, 120, HUESO if not hecho else PAPEL2, 7).convert('RGBA'); L.paste(hoja, (int(x), int(y)), hoja)
    d.rectangle([x, y, x + 600, y + 120], outline=LACRE + (255,), width=4)
    d.text((x + 300, y + 60), 'SUSCRITO ✓' if hecho else 'SUSCRÍBETE', font=F(GAR, 64), fill=(LACRE if not hecho else TINTA) + (255,), anchor='mm')
    return pegar(img, L, a)


def final(img, u, D, p):
    """La carpeta se cierra; a la izquierda, hueco para el vídeo siguiente; a la derecha, suscripción."""
    L, d = capa(); k = ease(cl(u / 0.8)); al = int(255 * k)
    hoja = textura_papel(W, H, PAPEL2, 51).convert('RGBA'); hoja.putalpha(al); L.paste(hoja, (0, 0), hoja)
    d.text((140, 160), 'SIGUIENTE EXPEDIENTE', font=F(GAR, 86), fill=TINTA + (al,))
    d.text((140, 270), p.get('sub', 'LA ESPAÑA MALDITA'), font=F(CPB, 40), fill=LACRE + (al,))
    d.rectangle([140, 340, 140 + 960, 340 + 540], outline=TINTA + (al,), width=5)
    d.ellipse([1330, 400, 1730, 800], outline=LACRE + (al,), width=6)
    d.text((1530, 860), 'SUSCRÍBETE', font=F(GAR, 62), fill=TINTA + (al,), anchor='mm')
    return pegar(img, L)


# ------------------------------------------------------------------ transiciones propias
def tr_negro(a, b, k):
    n = Image.new('RGB', (W, H), CARBON)
    return Image.blend(a, n, ease(k * 2)) if k < 0.5 else Image.blend(n, b, ease((k - 0.5) * 2))


def tr_proyector(a, b, k):
    """Destello cálido de proyector con un parpadeo y fundido."""
    base = Image.blend(a, b, ease(k))
    fl = max(0.0, 1 - abs(k - 0.35) / 0.35) * 0.55 + (0.12 if 0.55 < k < 0.62 else 0)
    luz = Image.new('RGB', (W, H), (255, 236, 200))
    return Image.blend(base, luz, fl)


def tr_pagina(a, b, k):
    """Paso de página: la nueva imagen entra de derecha a izquierda con un borde de sombra."""
    x = int(W * (1 - ease(k)))
    out = a.copy(); out.paste(b.crop((0, 0, W - x, H)), (x, 0)) if x < W else None
    if 0 < x < W:
        L, d = capa()
        for i in range(40):
            d.line([(x - i, 0), (x - i, H)], fill=(0, 0, 0, int(120 * (1 - i / 40))))
        out = pegar(out, L)
    return out


TR_DUR = {'negro': 0.5, 'proyector': 0.45, 'pagina': 0.45, 'mezcla': 0.3, 'corte': 0.0}
TR_FUNCS = {'negro': tr_negro, 'proyector': tr_proyector, 'pagina': tr_pagina}


# ------------------------------------------------------------------ motor con identidad propia
class MotorHP(M.Motor):
    PERSISTENTES = ('hp_margen',)

    def _tr(self, i, j, img, e):
        if j > 0:
            return ['corte', 'mezcla', 'corte', 'corte'][(i + j) % 4]
        if e.get('tr'):
            return e['tr']
        return ['proyector', 'corte', 'mezcla', 'pagina', 'corte'][i % 5]

    def _plano_img(self, p, t):
        if p['img'] is None:
            return Image.new('RGB', (W, H), CARBON)
        if self.B.es_clip(p['img']):
            src = self.B.frame(p['img'], t - p['t0'] + p['seed'] * 0.37 % max(self.B.duracion_clip(p['img']) - (p['t1'] - p['t0']), 0.01))
            im = M.ken_burns(src, t - p['t0'], p['t1'] - p['t0'], 'in' if p['seed'] % 2 else 'out', (0.5, 0.5), p['seed'])
        else:
            im = M.ken_burns(self.B.get(p['img']), t - p['t0'], p['t1'] - p['t0'], p['mov'], p['foco'], p['seed'])
        if p['oscuro']:
            im = M.oscurecer(im, p['oscuro'])
        return im

    def fondo(self, t):
        idx = len(self.planos) - 1
        for i, p in enumerate(self.planos):
            if p['t0'] <= t < p['t1']:
                idx = i; break
        p = self.planos[idx]; im = self._plano_img(p, t)
        tipo = p.get('tr', 'mezcla'); TR = TR_DUR.get(tipo, 0.3)
        if idx > 0 and TR and t - p['t0'] < TR:
            prev = self._plano_img(self.planos[idx - 1], t); k = (t - p['t0']) / TR
            im = TR_FUNCS.get(tipo, lambda a, b, k: Image.blend(a, b, ease(k)))(prev, im, k)
        return im

    def frame(self, t):
        img = self.fondo(t)
        for ev in self.ev:
            if ev['t0'] <= t < ev['t1'] and ev['tipo'] not in self.PERSISTENTES:
                img = M.ANIM[ev['tipo']](img, t - ev['t0'], ev['t1'] - ev['t0'], ev.get('p', {}))
        central = any(e['t0'] - 0.2 <= t < e['t1'] + 0.2 for e in self.ev if e['tipo'] in M.CENTRALES)
        for ev in self.ev:
            if ev['tipo'] in self.PERSISTENTES and ev['t0'] <= t < ev['t1']:
                u = t - ev['t0']; res = ev.get('p', {}).get('resolver')
                if central and u > 3.0 and not (res is not None and u >= res):
                    continue          # la nota no compite con un rótulo central (salvo al aparecer y al resolverse)
                img = M.ANIM[ev['tipo']](img, u, ev['t1'] - ev['t0'], ev.get('p', {}))
        a = np.asarray(img).astype(np.float32)
        # parpadeo de proyector muy leve + grano de película
        flick = 1 + 0.018 * math.sin(t * 23.0) * math.sin(t * 7.3)
        a = a * self.vig * flick + self.grano[int(t * 8) % 6] * 1.1
        if t < 0.25:
            a = a * (t / 0.25)
        return np.clip(a, 0, 255).astype(np.uint8)


_ANIM_HP = dict(hp_tecleado=tecleado, hp_pestana=pestana, hp_margen=margen, hp_palabra=palabra, hp_cifra=cifra,
                hp_pregunta=pregunta, hp_etiqueta=etiqueta, hp_consta=consta, hp_recorte=recorte, hp_croquis=croquis,
                hp_suscribir=suscribir, hp_final=final)
M.ANIM.update(_ANIM_HP)
M.ANIM['recreacion'] = recreacion
M.CENTRALES |= {'hp_palabra', 'hp_cifra', 'hp_pregunta', 'hp_consta', 'hp_recorte', 'hp_croquis', 'hp_final', 'hp_pestana'}
