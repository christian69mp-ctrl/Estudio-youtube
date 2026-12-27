"""Jager Aviación · gráfico de la puerta blindada de cabina, v2 (27/12/2026) para «Solo en la cabina».
Vista 3/4 con proyección de cámara real. Se ve el grosor del blindaje en corte, el panel del teclado
tiene volumen y el LED ilumina la pared. Los textos dicen lo que dice el informe: desde fuera se pide acceso
de emergencia (código + espera) y desde dentro se puede bloquear. Las cifras van aparte, cuando llegue el PDF.
Uso: python3 grafico_puerta.py salida.png [--led rojo|ambar] [--sin-textos]
"""
import sys, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, K = 1920, 1080, 2
WW, HH = W * K, H * K
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
CY = (63, 208, 255); AMB = (255, 176, 0); ROJO = (255, 50, 40); NOCHE = (11, 27, 43)

# ---- cámara con look-at: desde la izquierda y algo por delante, mirando al centro de la puerta
CAM = np.array([-1.35, 1.3, 2.7]); OBJ = np.array([0.5, 1.0, 0.0]); FOC = 1350 * K
_f = OBJ - CAM; _f = _f / np.linalg.norm(_f)
_r = np.cross(_f, np.array([0.0, 1.0, 0.0])); _r = _r / np.linalg.norm(_r)
_u = np.cross(_r, _f)


FOCO = (0.35, 1.2, 0)   # punto enfocado (profundidad de campo)


def poner_camara(cam, obj, foc):
    """Cambia la cámara (para animar un dolly fotograma a fotograma)."""
    global CAM, OBJ, FOC, _f, _r, _u
    CAM, OBJ, FOC = np.array(cam, float), np.array(obj, float), foc * K
    _f = OBJ - CAM; _f = _f / np.linalg.norm(_f)
    _r = np.cross(_f, np.array([0.0, 1.0, 0.0])); _r = _r / np.linalg.norm(_r)
    _u = np.cross(_r, _f)


def proy(p):
    v = np.asarray(p, float) - CAM
    x, y, z = v @ _r, v @ _u, v @ _f
    return (WW / 2 + FOC * x / z, HH / 2 - FOC * y / z)


def poli(dr, pts3, **kw):
    dr.polygon([proy(p) for p in pts3], **kw)


def linea(dr, pts3, col, w):
    dr.line([proy(p) for p in pts3], fill=col, width=w)


def capa():
    return Image.new('RGBA', (WW, HH), (0, 0, 0, 0))


def degradado_poli(img, pts3, c0, c1, eje=1):
    """Rellena un polígono proyectado con un degradado vertical u horizontal (aspecto de material)."""
    m = Image.new('L', (WW, HH), 0); ImageDraw.Draw(m).polygon([proy(p) for p in pts3], fill=255)
    xs = [proy(p) for p in pts3]; lo = min(v[eje] for v in xs); hi = max(v[eje] for v in xs)
    g = np.zeros((HH, WW, 4), np.float32)
    t = np.clip(((np.arange(HH)[:, None] if eje else np.arange(WW)[None, :]) - lo) / max(1, hi - lo), 0, 1)
    for i in range(3):
        g[..., i] = c0[i] + (c1[i] - c0[i]) * t
    g[..., 3] = 255
    gi = Image.fromarray(g.astype(np.uint8), 'RGBA')
    img.paste(gi, (0, 0), m)


def main(salida, led='rojo', textos=True, grande=False, led_rgb=None, led_gan=1.0, tecla=None, apertura=0.0, anillo=None):
    """apertura 0-1: rendija de luz desde dentro (la puerta se entreabre). anillo 0-1: espera del código de emergencia alrededor del teclado."""
    base = np.zeros((HH, WW, 3), np.float32)
    yy, xx = np.mgrid[0:HH, 0:WW]
    d = np.sqrt(((xx - WW * 0.55) / WW) ** 2 + ((yy - HH * 0.5) / HH) ** 2)
    for i in range(3):
        base[..., i] = NOCHE[i] * (1.35 - 1.1 * d)
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert('RGBA')

    # suelo con rejilla en perspectiva
    rej = capa(); dg = ImageDraw.Draw(rej)
    for xg in np.arange(-3, 4.01, 0.25):
        linea(dg, [(xg, 0, 0), (xg, 0, 3)], (*CY, 22), 1 * K)
    for zg in np.arange(0, 3.01, 0.25):
        linea(dg, [(-3, 0, zg), (4, 0, zg)], (*CY, 22), 1 * K)
    img = Image.alpha_composite(img, rej)

    # pared (mamparo) con material: degradado y ruido fino
    pared = [(-1.6, 0, 0), (2.6, 0, 0), (2.6, 2.35, 0), (-1.6, 2.35, 0)]
    degradado_poli(img, pared, (52, 62, 74), (24, 30, 38))
    # sombra de contacto en el suelo, delante de la puerta y del mamparo (que no flote)
    som = capa(); ds_ = ImageDraw.Draw(som)
    poli(ds_, [(-1.6, 0, 0), (2.6, 0, 0), (2.6, 0, 0.35), (-1.6, 0, 0.35)], fill=(0, 0, 0, 150))
    poli(ds_, [(-0.05, 0, 0), (0.91, 0, 0), (0.95, 0, 0.18), (-0.09, 0, 0.18)], fill=(0, 0, 0, 230))
    som = Image.fromarray(cv2.GaussianBlur(np.asarray(som), (0, 0), 14 * K))
    img = Image.alpha_composite(img, som)
    hueco = [(0, 0, 0), (0.86, 0, 0), (0.86, 2.0, 0), (0, 2.0, 0)]
    poli(ImageDraw.Draw(img), hueco, fill=(8, 12, 18, 255))
    # hoja de la puerta (retranqueada 3 cm) con grosor visible en el canto izquierdo
    e = 0.13; r = -0.03   # grosor exagerado para que se lea el corte (el rótulo lo dice: «en corte»)
    cara = [(0.03, 0.02, r), (0.83, 0.02, r), (0.83, 1.98, r), (0.03, 1.98, r)]
    canto = [(0.03, 0.02, r), (0.03, 0.02, r - e), (0.03, 1.98, r - e), (0.03, 1.98, r)]
    degradado_poli(img, cara, (96, 106, 118), (46, 52, 60), eje=0)
    dr = ImageDraw.Draw(img)
    # corte del blindaje: tres capas en el canto (acero, núcleo compuesto, acero)
    for k, (z0, z1, col) in enumerate([(r, r - 0.015, (150, 160, 172)), (r - 0.015, r - 0.055, (70, 90, 60)), (r - 0.055, r - e, (150, 160, 172))]):
        poli(dr, [(0.03, 0.02, z0), (0.03, 0.02, z1), (0.03, 1.98, z1), (0.03, 1.98, z0)], fill=(*col, 255))
    # rayado del núcleo (aspecto de material compuesto)
    for yv in np.arange(0.06, 1.96, 0.06):
        linea(dr, [(0.03, yv, r - 0.017), (0.03, yv + 0.04, r - 0.053)], (40, 55, 35, 255), 2 * K)
    # textura cepillada de la cara
    cep = capa(); dc = ImageDraw.Draw(cep)
    rng = np.random.default_rng(3)
    for yv in np.arange(0.04, 1.97, 0.012):
        a = int(rng.uniform(8, 26))
        linea(dc, [(0.04, yv, r), (0.82, yv, r)], (255, 255, 255, a), 1 * K)
    img = Image.alpha_composite(img, cep); dr = ImageDraw.Draw(img)
    # refuerzos, manilla, mirilla y ventilación
    linea(dr, [(0.03, 0.02, r), (0.83, 0.02, r), (0.83, 1.98, r), (0.03, 1.98, r), (0.03, 0.02, r)], (*CY, 255), 3 * K)
    linea(dr, [(0.09, 0.1, r), (0.77, 0.1, r), (0.77, 1.9, r), (0.09, 1.9, r), (0.09, 0.1, r)], (*CY, 90), 2 * K)
    poli(dr, [(0.72, 0.95, r + 0.005), (0.77, 0.95, r + 0.005), (0.77, 1.1, r + 0.005), (0.72, 1.1, r + 0.005)], fill=(20, 24, 30, 255))
    cxm, cym = proy((0.43, 1.6, r)); dr.ellipse([cxm - 9 * K, cym - 9 * K, cxm + 9 * K, cym + 9 * K], fill=(6, 8, 10, 255), outline=(*CY, 160), width=2 * K)
    for yv in np.arange(0.18, 0.34, 0.03):
        linea(dr, [(0.25, yv, r), (0.6, yv, r)], (18, 22, 28, 255), 4 * K)

    if apertura > 0:
        # la hoja gira hacia dentro: aparece una rendija de luz cálida en el canto derecho y una cuña de luz en el suelo
        wr = 0.03 + 0.16 * apertura
        luzc = capa(); dl = ImageDraw.Draw(luzc)
        poli(dl, [(0.86 - wr, 0.0, 0.002), (0.86, 0.0, 0.002), (0.86, 2.0, 0.002), (0.86 - wr, 2.0, 0.002)], fill=(255, 236, 200, 255))
        poli(dl, [(0.86 - wr, 0, 0.003), (0.86, 0, 0.003), (1.2 + 0.6 * apertura, 0, 1.6), (0.5 - 0.2 * apertura, 0, 1.6)], fill=(255, 226, 180, int(90 + 60 * apertura)))
        la = np.asarray(luzc).astype(np.float32)
        glow = cv2.GaussianBlur(la, (0, 0), 40 * K)
        base_ = np.asarray(img).astype(np.float32)
        al = la[..., 3:4] / 255.0
        rgb = base_[..., :3] * (1 - al) + la[..., :3] * al + glow[..., :3] * (glow[..., 3:4] / 255.0) * 0.9
        img = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), base_[..., 3:4]]).astype(np.uint8), 'RGBA'); dr = ImageDraw.Draw(img)

    # panel del teclado con volumen (caja de 4 cm) a la derecha del hueco
    x0, x1, y0, y1, pz = -0.34, -0.19, 1.05, 1.3, 0.045
    frente = [(x0, y0, pz), (x1, y0, pz), (x1, y1, pz), (x0, y1, pz)]
    lado = [(x1, y0, 0), (x1, y0, pz), (x1, y1, pz), (x1, y1, 0)]
    arriba = [(x0, y1, 0), (x1, y1, 0), (x1, y1, pz), (x0, y1, pz)]
    lado_i = [(x0, y0, 0), (x0, y0, pz), (x0, y1, pz), (x0, y1, 0)]
    abajo = [(x0, y0, 0), (x1, y0, 0), (x1, y0, pz), (x0, y0, pz)]
    poli(dr, lado_i, fill=(30, 34, 40, 255)); poli(dr, abajo, fill=(10, 12, 15, 255))
    poli(dr, lado, fill=(14, 17, 21, 255)); poli(dr, arriba, fill=(60, 66, 74, 255))
    degradado_poli(img, frente, (44, 48, 54), (22, 25, 30)); dr = ImageDraw.Draw(img)
    teclas = capa(); dt = ImageDraw.Draw(teclas)
    for i in range(4):
        for j in range(3):
            tx, ty = x0 + 0.018 + j * 0.042, y1 - 0.03 - i * 0.045
            poli(dt, [(tx, ty - 0.03, pz + 0.004), (tx + 0.032, ty - 0.03, pz + 0.004), (tx + 0.032, ty, pz + 0.004), (tx, ty, pz + 0.004)], fill=((120, 230, 255, 255) if tecla == i * 3 + j else (20, 60, 80, 255)), outline=(*CY, 255))
    tl = np.asarray(teclas).astype(np.float32)
    teclas = Image.fromarray(np.clip(tl + cv2.GaussianBlur(tl, (0, 0), 6 * K) * 0.8, 0, 255).astype(np.uint8))
    img = Image.alpha_composite(img, teclas); dr = ImageDraw.Draw(img)
    linea(dr, [frente[0], frente[1], frente[2], frente[3], frente[0]], (*CY, 200), 2 * K)

    # LED que ilumina de verdad: luz aditiva sobre la pared y la puerta
    col = led_rgb if led_rgb is not None else (ROJO if led == 'rojo' else AMB)
    lx, ly = proy((x0 + 0.075, y0 + 0.02, pz + 0.005))
    luz = np.zeros((HH, WW, 3), np.float32)
    rr = np.sqrt((xx - lx) ** 2 + ((yy - ly) * 1.15) ** 2)
    for i in range(3):
        luz[..., i] = col[i] * led_gan * (np.exp(-(rr / (300 * K)) ** 2) * 0.5 + np.exp(-(rr / (30 * K)) ** 2) * 0.7)
    a = np.asarray(img.convert('RGB')).astype(np.float32) + luz
    dr2 = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    ImageDraw.Draw(dr2).ellipse([lx - 9 * K, ly - 9 * K, lx + 9 * K, ly + 9 * K], fill=(*[min(255, c + 60) for c in col], 255))
    img = dr2
    if anillo is not None:
        # anillo de espera del código de emergencia: arco que se completa (sin cifra: el informe no da la duración)
        dra = ImageDraw.Draw(img); cx_, cy_ = proy(((x0 + x1) / 2, (y0 + y1) / 2, pz)); rad = 150 * K
        dra.ellipse([cx_ - rad, cy_ - rad, cx_ + rad, cy_ + rad], outline=(*AMB, 70), width=6 * K)
        dra.arc([cx_ - rad, cy_ - rad, cx_ + rad, cy_ + rad], -90, -90 + 360 * min(1, anillo), fill=(*AMB, 255), width=10 * K)

    # profundidad de campo: lo lejano (izquierda y fondo) desenfocado y la puerta nítida
    a = np.asarray(img.convert('RGB')).astype(np.float32)
    borroso = cv2.GaussianBlur(a, (0, 0), 7 * K)
    px, _ = proy(FOCO)
    mascara = np.clip((np.abs(xx - px) - 520 * K) / (500 * K), 0, 1)[..., None]
    a = a * (1 - mascara) + borroso * mascara
    a = a + cv2.GaussianBlur(a, (0, 0), 10 * K) * 0.18          # bloom suave
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')

    if textos:
        dr = ImageDraw.Draw(img)
        ft, fs, fl = ImageFont.truetype(FB, 44 * K), ImageFont.truetype(FB, 30 * K), ImageFont.truetype(FR, 26 * K)
        dr.text((90 * K, 80 * K), 'LA PUERTA BLINDADA', font=ft, fill=(236, 244, 255, 255))
        dr.line([(92 * K, 140 * K), (380 * K, 140 * K)], fill=(*CY, 255), width=4 * K)

        def nota(p3, tx, ty, t1, t2, c):
            ax, ay = proy(p3)
            dr.ellipse([ax - 7 * K, ay - 7 * K, ax + 7 * K, ay + 7 * K], fill=(*c, 255))
            dr.line([(ax, ay), (tx - 14 * K, ty + 20 * K)], fill=(*c, 220), width=2 * K)
            dr.rounded_rectangle([tx - 14 * K, ty - 12 * K, tx + 560 * K, ty + 84 * K], 10 * K, fill=(6, 14, 24, 215), outline=(*c, 160), width=2 * K)
            dr.text((tx, ty), t1, font=fs, fill=(*c, 255)); dr.text((tx, ty + 42 * K), t2, font=fl, fill=(220, 230, 240, 255))
        nota((x0, (y0 + y1) / 2, pz), 90 * K, 560 * K, 'DESDE FUERA', 'Código de emergencia + espera', AMB)
        nota((0.74, 1.02, r), 1290 * K, 420 * K, 'DESDE DENTRO', 'Se puede abrir o bloquear', CY)
        nota((0.03, 0.6, r - 0.035), 1290 * K, 820 * K, 'BLINDAJE EN CORTE', 'Capas de acero y núcleo (no a escala)', (180, 190, 200))

    w_, h_ = (WW, HH) if grande else (W, H)       # grande: 3840x2160 para planos con zoom
    im = img.convert('RGB') if grande else img.convert('RGB').resize((W, H), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    dd = np.sqrt(((np.mgrid[0:h_, 0:w_][1] - w_ / 2) / (w_ / 2)) ** 2 + ((np.mgrid[0:h_, 0:w_][0] - h_ / 2) / (h_ / 2)) ** 2)
    a *= (1 - 0.5 * np.clip(dd - 0.4, 0, 1) ** 1.5)[..., None]
    a += np.random.default_rng(4).normal(0, 4.5, (h_, w_, 1))
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(salida, quality=92)


if __name__ == '__main__':
    a = sys.argv
    main(a[1], led=a[a.index('--led') + 1] if '--led' in a else 'rojo', textos='--sin-textos' not in a, grande='--grande' in a)
