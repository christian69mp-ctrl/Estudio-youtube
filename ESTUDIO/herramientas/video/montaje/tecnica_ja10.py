"""Jager Aviación · ja10_doc (D-ESTUDIO-055, 26/12/2026): material REAL del informe oficial en pantalla.

Una página escaneada del informe (dominio público) se coloca como papel sobre la mesa del expediente y la cámara viaja
por ella (encuadres en fracciones de página), con marcas que se dibujan (caja, círculo o subrayado en ámbar), título del
documento arriba a la izquierda y la fuente siempre visible abajo. En modo 'foto' la imagen ocupa la pantalla
(fotografías del propio informe) con empuje lento, limpieza del tramado del escaneo y grano.

p: img (ruta), modo 'pagina' | 'foto', cam=[[k, cx, cy, ancho], ...] (k 0-1 a lo largo del plano; cx, cy centro en
fracciones de la imagen; ancho = fracción del ancho de la imagen que se ve), marcas=[dict(tipo, rect=(x, y, w, h), t0,
texto)], titulo, pie, invertir (bool: tinta clara sobre fondo oscuro, para fotos muy blancas).
Firma: f(img, u, D, p).
"""
import functools, math
import numpy as np, cv2, skia
from PIL import Image
import estilo_ja as J
import vuelo_ja as V
import tecnica_ja8 as T8
from estilo_ja import W, H, B6, B6B, BCX, cl, ease

PAPEL = np.array([236, 230, 214], np.float32); TINTA = np.array([18, 24, 34], np.float32)
MESA = (11, 27, 43)


@functools.lru_cache(16)
def _mundo(path, modo):
    g = cv2.imread(path, cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255.0
    if modo == 'foto':                                                        # quita el tramado de 1 bit del escaneo
        g = cv2.medianBlur((g * 255).astype(np.uint8), 5).astype(np.float32) / 255.0
        g = cv2.GaussianBlur(g, (0, 0), 1.9)
        g = cv2.addWeighted(g, 1.15, cv2.GaussianBlur(g, (0, 0), 3), -0.15, 0)
    elif modo == 'impresa':                                                   # foto del informe como copia en papel
        g = cv2.GaussianBlur(g, (0, 0), 1.3)
        lo, hi = np.percentile(g, 1), np.percentile(g, 99.5); g = np.clip((g - lo) / max(hi - lo, 1e-3), 0, 1) * 0.92 + 0.05
    else:
        g = cv2.GaussianBlur(g, (0, 0), 0.6)
    if modo == 'foto':
        lo, hi = np.percentile(g, 2), np.percentile(g, 98)
        g = 0.08 + 0.84 * np.clip((g - lo) / max(hi - lo, 1e-3), 0, 1) ** 1.1
        rgb = np.dstack([g * 238 + 8, g * 236 + 10, g * 230 + 16])            # blanco y negro frío, como copia de archivo
        return rgb.astype(np.float32), (0, 0, rgb.shape[1], rgb.shape[0])
    h, w = g.shape
    papel = PAPEL[None, None, :] * g[..., None] + TINTA[None, None, :] * (1 - g[..., None])
    # textura de papel suave
    rng = np.random.default_rng(3)
    papel += cv2.GaussianBlur(rng.normal(0, 6, (h, w)).astype(np.float32), (0, 0), 2)[..., None]
    mw, mh = int(w * 0.35), int(h * 0.25)
    Wm, Hm = w + 2 * mw, h + 2 * mh
    yy, xx = np.mgrid[0:Hm, 0:Wm].astype(np.float32)
    r = np.sqrt(((xx - Wm / 2) / Wm) ** 2 + ((yy - Hm / 2) / Hm) ** 2)
    mesa = np.dstack([np.full((Hm, Wm), c, np.float32) for c in MESA]) * (1.25 - 0.9 * r[..., None])
    sombra = np.zeros((Hm, Wm), np.float32); sombra[mh + 18:mh + h + 18, mw + 12:mw + w + 12] = 1
    sombra = cv2.GaussianBlur(sombra, (0, 0), 28)
    mesa *= (1 - 0.65 * sombra[..., None])
    mesa[mh:mh + h, mw:mw + w] = papel
    return np.clip(mesa, 0, 255), (mw, mh, w, h)


def doc(img, u, D, p):
    modo = p.get('modo', 'pagina')
    mundo, (ox, oy, pw, ph) = _mundo(p['img'], modo)
    k = cl(u / max(D, 0.1))
    cams = p.get('cam') or [[0, 0.5, 0.5, 1.0], [1, 0.5, 0.45, 0.8]]
    cx, cy, an = T8.kf(cams, k)
    an *= 1 + 0.004 * math.sin(u * 1.7)                                       # respiración de cámara de mano
    vw = an * pw; vh = vw * H / W
    x0 = ox + cx * pw - vw / 2; y0 = oy + cy * ph - vh / 2
    s = W / vw
    M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
    fr = cv2.warpAffine(mundo, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    sk = T8.superficie(); c = sk.getCanvas()
    c.drawImage(skia.Image.fromarray(np.ascontiguousarray(np.dstack([np.clip(fr, 0, 255).astype(np.uint8), np.full((H, W), 255, np.uint8)])),
                                     colorType=skia.kRGBA_8888_ColorType), 0, 0)
    a_scr = lambda fx, fy: ((ox + fx * pw - x0) * s, (oy + fy * ph - y0) * s)
    for m in p.get('marcas', []):
        t0 = m.get('t0', 0.4); q = ease(cl((u - t0) / 0.6))
        if q <= 0:
            continue
        x, y, w, h = m['rect']; (X0, Y0), (X1, Y1) = a_scr(x, y), a_scr(x + w, y + h)
        col = m.get('color', T8.AMB); tipo = m.get('tipo', 'caja')
        if tipo == 'caja':
            pa = skia.Path(); pa.addRect(skia.Rect(X0, Y0, X1, Y1))
            ef = skia.PathMeasure(pa, False); L = ef.getLength(); seg = skia.Path(); ef.getSegment(0, L * q, seg, True)
            c.drawPath(seg, T8.pintura(col, 255, stroke=5)); c.drawPath(seg, T8.pintura(col, 120, stroke=14, blur=10))
        elif tipo == 'circulo':
            rr = skia.Rect(X0, Y0, X1, Y1); c.drawArc(rr, -90, 360 * q, False, T8.pintura(col, 255, stroke=6))
            c.drawArc(rr, -90, 360 * q, False, T8.pintura(col, 110, stroke=16, blur=10))
        else:                                                                 # subrayado (rotulador)
            c.drawRect(skia.Rect(X0, Y1 - (Y1 - Y0) * 0.9, X0 + (X1 - X0) * q, Y1), T8.pintura(col, 90))
        if m.get('texto') and q > 0.5:
            al = int(255 * cl((q - 0.5) * 2)); xm = (X0 + X1) / 2; wt = T8.ancho(m['texto'], BCX, 46)
            yb = Y0 - 22 if Y0 > 120 else Y1 + 62                              # etiqueta encima de la marca (o debajo si no cabe)
            c.drawRect(skia.Rect(xm - wt / 2 - 16, yb - 46, xm + wt / 2 + 16, yb + 12), T8.pintura(MESA, int(al * 0.88)))
            T8.texto(c, m['texto'], xm, yb, BCX, 46, col, al, brillo=6, sombra=False)
    if p.get('titulo'):
        a = int(255 * ease(cl((u - 0.05) / 0.4)))
        c.drawRect(skia.Rect(56, 60, 56 + 10 + T8.ancho(p['titulo'], BCX, 46) + 24, 124), T8.pintura(MESA, int(a * 0.82)))
        c.drawRect(skia.Rect(56, 60, 62, 124), T8.pintura(T8.CYAN, a))
        T8.texto(c, p['titulo'], 78, 107, BCX, 46, T8.WHT, a, alinear='l', sombra=False)
    pie = p.get('pie', 'FIGURA: NTSB, INFORME AAR-89/03 (DOMINIO PÚBLICO)')
    if pie:   # pie=None o '' → sin rótulo de fuente (regla de créditos, 27/12: créditos al final y en la descripción)
        fp = T8.fuente(B6, 22); wpie = fp.measureText(pie)
        c.drawRect(skia.Rect(W - 60 - wpie, H - 66, W - 24, H - 26), T8.pintura(MESA, 200))
        T8.texto(c, pie, W - 42, H - 38, B6, 22, (220, 226, 232), 240, alinear='r', sombra=False)
    return T8.acabado(sk, u, grano=0.02 if modo != 'pagina' else 0.012, vineta=0.5)


ANIM = dict(ja10_doc=doc)
J.M.ANIM.update(ANIM)
J.M.CENTRALES |= set(ANIM)
V.LLENAS |= set(ANIM)
J.MotorJA.LLENAS = V.LLENAS
J.M.CONVIVEN |= {(a, b) for a in ANIM for b in V.ENCIMA}
try:                                    # ja10_doc ya lleva su propia cámara: que la «cámara viva» no la envuelva
    import tecnica_ja9 as _G9
    _G9._PROPIA |= set(ANIM) if isinstance(_G9._PROPIA, set) else set()
except Exception:
    pass
