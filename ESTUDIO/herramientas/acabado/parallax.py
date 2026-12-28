#!/usr/bin/env python3
"""Paralaje 2,5D: convierte una foto fija en un plano con profundidad (primer plano / fondo).

Pasos:
  1. Máscara del primer plano:
     - la que des con --mascara (PNG: blanco = primer plano; vale el canal alfa), o
     - automática: mapa de «cercanía» heurístico (enfoque local + saliencia espectral + prior de
       centro y de parte baja), umbral de Otsu y refinado con GrabCut de OpenCV. Es visión clásica,
       no IA generativa. Revisa siempre la máscara con --guardar-mascara.
  2. Placa de fondo: se borra el primer plano (dilatado) y se rellena el hueco con inpainting
     de OpenCV (Telea) + desenfoque; sin OpenCV, con un relleno por difusión (numpy).
  3. Animación: zoom y paneo con easing (ease-in-out cúbico) distintos por capa: el primer plano
     se mueve más que el fondo. Transformaciones subpíxel, sin jitter. Salida H.264 1080p.

Ejemplos:
  python3 parallax.py foto.jpg plano.mp4                         # acercar, 6 s, máscara automática
  python3 parallax.py foto.jpg plano.mp4 --mov derecha --duracion 7 --guardar-mascara m.png
  python3 parallax.py foto.jpg plano.mp4 --mascara sujeto.png --desenfoque-fondo 2
  python3 parallax.py foto.jpg plano.mp4 --zoom-fondo 1.02 1.06 --zoom-frente 1.04 1.16 --pan 0.02,0
"""
from __future__ import annotations

import argparse
import os
import sys
import time

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import EASINGS, HAY_CV2, EscritorFFmpeg, cargar_rgb, cv2, deformar, matriz_camara, redimensionar  # noqa: E402

# Movimientos predefinidos: (zoom fondo ini, fin), (zoom frente ini, fin), pan (x, y) en fracción del ancho
# El pan del frente es `ratio_pan` veces el del fondo.
MOVIMIENTOS = {
    "acercar": ((1.03, 1.08), (1.03, 1.16), (0.0, 0.0)),
    "alejar": ((1.08, 1.03), (1.16, 1.03), (0.0, 0.0)),
    "derecha": ((1.07, 1.08), (1.10, 1.13), (0.018, 0.0)),
    "izquierda": ((1.07, 1.08), (1.10, 1.13), (-0.018, 0.0)),
    "arriba": ((1.07, 1.08), (1.10, 1.13), (0.0, -0.016)),
    "abajo": ((1.07, 1.08), (1.10, 1.13), (0.0, 0.016)),
}


# ------------------------------------------------------------------ máscara automática
def _norm(x: np.ndarray) -> np.ndarray:
    lo, hi = np.percentile(x, 2), np.percentile(x, 98)
    return np.clip((x - lo) / (hi - lo + 1e-9), 0, 1)


def _desenfocar(x: np.ndarray, sigma: float) -> np.ndarray:
    if HAY_CV2:
        return cv2.GaussianBlur(x.astype(np.float32), (0, 0), sigma)
    # Sin OpenCV: PIL no desenfoca imágenes en modo «F» («image has wrong mode»),
    # así que se escala a 8 bits («L»), se desenfoca y se devuelve al rango original.
    x = x.astype(np.float32)
    lo, hi = float(x.min()), float(x.max())
    if hi - lo < 1e-12:
        return x.copy()
    u8 = np.clip((x - lo) / (hi - lo) * 255.0, 0, 255).astype(np.uint8)
    im = Image.fromarray(u8, "L").filter(ImageFilter.GaussianBlur(sigma))
    return np.asarray(im, dtype=np.float32) / 255.0 * (hi - lo) + lo


def _saliencia_espectral(gris: np.ndarray) -> np.ndarray:
    """Saliencia por residuo espectral (Hou & Zhang 2007), en 64 px de lado."""
    h, w = gris.shape
    peq = np.asarray(Image.fromarray((gris * 255).astype(np.uint8)).resize((64, int(64 * h / w) or 1), Image.BILINEAR), dtype=np.float64) / 255
    F = np.fft.fft2(peq)
    amp = np.log(np.abs(F) + 1e-9)
    fase = np.angle(F)
    k = np.ones((3, 3)) / 9.0
    pad = np.pad(amp, 1, mode="wrap")
    media = sum(pad[i:i + amp.shape[0], j:j + amp.shape[1]] * k[i, j] for i in range(3) for j in range(3))
    sal = np.abs(np.fft.ifft2(np.exp(amp - media + 1j * fase))) ** 2
    sal = np.asarray(Image.fromarray(sal.astype(np.float32), "F").resize((w, h), Image.BILINEAR))
    return _norm(_desenfocar(sal, max(2.0, w / 80)))


def _kmeans(x: np.ndarray, k: int, iters: int = 12, semilla: int = 0) -> np.ndarray:
    rng = np.random.default_rng(semilla)
    c = x[rng.choice(len(x), size=min(k, len(x)), replace=False)]
    for _ in range(iters):
        d = ((x[:, None, :] - c[None]) ** 2).sum(-1)
        lab = d.argmin(1)
        for j in range(len(c)):
            sel = x[lab == j]
            if len(sel):
                c[j] = sel.mean(0)
    return c


def _contraste_con_borde(x: np.ndarray) -> np.ndarray:
    """Distancia de color de cada píxel a los colores del borde superior, izquierdo y derecho
    (el «fondo» probable). El borde inferior se excluye: los sujetos suelen tocarlo."""
    h, w = x.shape[:2]
    b = max(2, int(0.05 * min(h, w)))
    borde = np.concatenate([x[:b].reshape(-1, 3), x[:, :b].reshape(-1, 3), x[:, -b:].reshape(-1, 3)])
    c = _kmeans(borde[:: max(1, len(borde) // 4000)], 5)
    d = np.sqrt(((x.reshape(-1, 1, 3) - c[None]) ** 2).sum(-1)).min(1).reshape(h, w)
    return _norm(_desenfocar(d, max(1.5, w / 200)))


def mapa_cercania(rgb: np.ndarray) -> np.ndarray:
    """Heurística de profundidad: más alto = más cerca. rgb uint8 en tamaño de trabajo."""
    x = rgb.astype(np.float64) / 255.0
    h, w = x.shape[:2]
    gris = x @ np.array([0.2126, 0.7152, 0.0722])
    # enfoque local: energía del laplaciano suavizada (el fondo desenfocado puntúa bajo)
    lap = np.abs(4 * gris[1:-1, 1:-1] - gris[:-2, 1:-1] - gris[2:, 1:-1] - gris[1:-1, :-2] - gris[1:-1, 2:])
    lap = np.pad(lap, 1, mode="edge")
    enfoque = _norm(_desenfocar(lap, max(3.0, w / 60)))
    sal = _saliencia_espectral(gris)
    borde = _contraste_con_borde(x)
    yy, xx = np.mgrid[0:h, 0:w]
    centro = np.exp(-(((xx - w / 2) / (0.35 * w)) ** 2 + ((yy - h * 0.55) / (0.45 * h)) ** 2))
    abajo = yy / (h - 1)
    return np.clip(0.34 * borde + 0.24 * enfoque + 0.20 * sal + 0.16 * centro + 0.06 * abajo, 0, 1)


def _otsu(v: np.ndarray) -> float:
    hist, bordes = np.histogram(v, bins=256, range=(0, 1))
    p = hist / hist.sum()
    w0 = np.cumsum(p)
    mu = np.cumsum(p * np.arange(256))
    mut = mu[-1]
    sb = (mut * w0 - mu) ** 2 / (w0 * (1 - w0) + 1e-12)
    return bordes[int(np.argmax(sb))]


def _mayores_componentes(m: np.ndarray, min_frac: float = 0.015) -> np.ndarray:
    if not HAY_CV2:
        return m
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    if n <= 1:
        return m
    area = m.size
    keep = np.zeros(n, bool)
    grandes = [i for i in range(1, n) if stats[i, cv2.CC_STAT_AREA] >= min_frac * area]
    if not grandes:
        grandes = [1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))]
    keep[grandes] = True
    return keep[lab]


def _rellenar_agujeros(m: np.ndarray) -> np.ndarray:
    if not HAY_CV2:
        return m
    inv = (~m).astype(np.uint8)
    h, w = m.shape
    flood = inv.copy()
    msk = np.zeros((h + 2, w + 2), np.uint8)
    for (x, y) in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        if flood[y, x]:
            cv2.floodFill(flood, msk, (x, y), 2)
    return m | (flood == 1)


def _limpiar(m: np.ndarray, min_frac: float = 0.003) -> np.ndarray:
    if HAY_CV2:
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
        m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, k).astype(bool)
        m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, k, iterations=2).astype(bool)
    return _rellenar_agujeros(_mayores_componentes(m, min_frac))


def refinar_borde(rgb: np.ndarray, m: np.ndarray, lado: int = 1400, banda_frac: float = 0.012, iters: int = 4) -> np.ndarray:
    """Segunda pasada de GrabCut a más resolución solo en una banda alrededor del contorno:
    recupera detalles finos (puntas de ala, deriva, dedos) que la pasada a 640 px pierde."""
    if not HAY_CV2 or not m.any():
        return m
    h, w = m.shape
    esc = min(1.0, lado / max(h, w))
    tw, th = max(32, int(w * esc)), max(32, int(h * esc))
    peq = redimensionar(rgb, tw, th)
    mp = cv2.resize(m.astype(np.uint8), (tw, th), interpolation=cv2.INTER_LINEAR) > 0
    r = max(2, int(banda_frac * tw))
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    dent = cv2.erode(mp.astype(np.uint8), k) > 0
    fuera = cv2.dilate(mp.astype(np.uint8), k) == 0
    gc = np.where(mp, cv2.GC_PR_FGD, cv2.GC_PR_BGD).astype(np.uint8)
    gc[dent] = cv2.GC_FGD
    gc[fuera] = cv2.GC_BGD
    bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    try:
        cv2.grabCut(cv2.cvtColor(peq, cv2.COLOR_RGB2BGR), gc, None, bgd, fgd, iters, cv2.GC_INIT_WITH_MASK)
    except cv2.error:
        return m
    mr = _limpiar((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD))
    return cv2.resize(mr.astype(np.uint8) * 255, (w, h), interpolation=cv2.INTER_LINEAR) > 127


def _ajuste_a_bordes(m: np.ndarray, grad: np.ndarray, caja_px=None) -> float:
    """Calidad de una máscara: gradiente medio de la imagen en su contorno (sin contar el marco).
    Un buen recorte sigue bordes reales; uno malo corta zonas lisas (cielo, pared) en línea recta."""
    if not m.any() or m.all():
        return 0.0
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    contorno = (cv2.dilate(m.astype(np.uint8), k) - cv2.erode(m.astype(np.uint8), k)) > 0
    contorno[:2, :] = contorno[-2:, :] = False
    contorno[:, :2] = contorno[:, -2:] = False
    if contorno.sum() < 20:
        return 0.0
    nota = float(grad[contorno].mean())
    if caja_px:
        # penaliza contornos que calcan el rectángulo de partida (recorte «en caja»)
        x0, y0, x1, y1 = caja_px
        hh, ww = m.shape
        lineas = np.zeros_like(contorno)
        for x in (x0, x1 - 1):
            if 2 < x < ww - 3:
                lineas[:, max(0, x - 2): x + 3] = True
        for y in (y0, y1 - 1):
            if 2 < y < hh - 3:
                lineas[max(0, y - 2): y + 3, :] = True
        frac = (contorno & lineas).sum() / contorno.sum()
        nota *= max(0.0, 1 - 2.5 * frac)
    return nota


def mascara_auto(rgb: np.ndarray, iter_grabcut: int = 5, caja=None, informe: dict | None = None) -> np.ndarray:
    """Devuelve máscara booleana del primer plano en el tamaño de `rgb`.

    Prueba dos arranques de GrabCut (semillas del mapa de cercanía / rectángulo clásico) y se queda
    con el que mejor sigue los bordes reales de la imagen. `caja` (x0, y0, x1, y1 en fracciones)
    fija el rectángulo del sujeto: es la pista más barata y eficaz cuando la heurística falla."""
    h, w = rgb.shape[:2]
    escala = 640 / max(h, w)
    tw, th = max(32, int(w * escala)), max(32, int(h * escala))
    peq = redimensionar(rgb, tw, th)
    score = mapa_cercania(peq)
    umbral = _otsu(score)
    base = score > umbral
    if not HAY_CV2:
        return np.asarray(Image.fromarray((_limpiar(base) * 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)) > 127

    semillas = _mayores_componentes(score > np.percentile(score, 94), 0.004)
    ys, xs = np.nonzero(semillas)
    if len(xs) == 0:
        ys, xs = np.nonzero(base)
    if caja:
        x0, y0, x1, y1 = int(caja[0] * tw), int(caja[1] * th), int(caja[2] * tw), int(caja[3] * th)
    else:  # caja de las semillas principales, ampliada un 12 %
        x0, x1 = np.percentile(xs, 1), np.percentile(xs, 99)
        y0, y1 = np.percentile(ys, 1), np.percentile(ys, 99)
        mx, my = 0.12 * (x1 - x0) + 0.03 * tw, 0.12 * (y1 - y0) + 0.03 * th
        x0, x1 = int(max(0, x0 - mx)), int(min(tw, x1 + mx))
        y0, y1 = int(max(0, y0 - my)), int(min(th, y1 + my))
    dentro = np.zeros((th, tw), bool)
    dentro[y0:y1, x0:x1] = True
    bgr = cv2.cvtColor(peq, cv2.COLOR_RGB2BGR)
    gris = cv2.cvtColor(peq, cv2.COLOR_RGB2GRAY).astype(np.float32)
    grad = np.hypot(cv2.Sobel(gris, cv2.CV_32F, 1, 0), cv2.Sobel(gris, cv2.CV_32F, 0, 1))
    r = max(3, int(0.035 * tw))
    cerca = cv2.dilate(base.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))) > 0

    def grabcut(gc):
        bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
        try:
            cv2.grabCut(bgr, gc, None, bgd, fgd, iter_grabcut, cv2.GC_INIT_WITH_MASK)
        except cv2.error:
            return None
        return (gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD)

    candidatos = {}
    # A) semillas: solo lo muy «cercano» arranca como primer plano
    gc = np.full((th, tw), cv2.GC_BGD, np.uint8)
    gc[dentro] = cv2.GC_PR_BGD
    gc[dentro & (score > umbral + 0.35 * (score.max() - umbral))] = cv2.GC_PR_FGD
    gc[dentro & semillas & (score > umbral + 0.6 * (score.max() - umbral))] = cv2.GC_FGD
    mA = grabcut(gc)
    if mA is not None:
        candidatos["semillas"] = _limpiar(mA if caja else (mA & cerca))
    # B) rectángulo clásico: todo lo de dentro de la caja arranca como primer plano probable
    gc = np.full((th, tw), cv2.GC_BGD, np.uint8)
    gc[dentro] = cv2.GC_PR_FGD
    mB = grabcut(gc)
    if mB is not None:
        candidatos["rectángulo"] = _limpiar(mB)
    if not candidatos:
        candidatos["umbral"] = _limpiar(base)
    notas = {k: _ajuste_a_bordes(v, grad, (x0, y0, x1, y1)) for k, v in candidatos.items()}
    # se descartan máscaras absurdas (casi vacías o casi toda la foto)
    validos = {k: v for k, v in notas.items() if 0.015 < candidatos[k].mean() < 0.8} or notas
    elegido = max(validos, key=validos.get)
    if informe is not None:
        informe.update({"metodo": elegido, "notas": {k: round(float(v), 1) for k, v in notas.items()}})
    m = candidatos[elegido]
    m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)) > 127
    return refinar_borde(rgb, m)


def cargar_mascara(ruta: str, w: int, h: int) -> np.ndarray:
    im = Image.open(ruta)
    if im.mode in ("RGBA", "LA"):
        a = np.asarray(im.getchannel("A"))
    else:
        a = np.asarray(im.convert("L"))
    return np.asarray(Image.fromarray(a).resize((w, h), Image.BILINEAR)) > 127


# ------------------------------------------------------------------ placa de fondo
def _difusion(img: np.ndarray, hueco: np.ndarray, niveles: int = 9) -> np.ndarray:
    """Relleno por pirámide (push-pull) sin OpenCV: suave, sin costuras."""
    x = img.astype(np.float64)
    pesos = (~hueco).astype(np.float64)
    pir = []
    cx, cw = x * pesos[..., None], pesos
    for _ in range(niveles):
        pir.append((cx, cw))
        h, w = cw.shape
        if min(h, w) < 4:
            break
        cx = cx[: h // 2 * 2, : w // 2 * 2].reshape(h // 2, 2, w // 2, 2, -1).sum((1, 3))
        cw = cw[: h // 2 * 2, : w // 2 * 2].reshape(h // 2, 2, w // 2, 2).sum((1, 3))
    rell = cx / np.maximum(cw, 1e-9)[..., None]
    for cx, cw in reversed(pir):
        h, w = cw.shape
        ups = [np.asarray(Image.fromarray(rell.astype(np.float32)[..., c], "F").resize((w, h), Image.BILINEAR)) for c in range(rell.shape[2])]
        up = np.stack(ups, -1)
        conocido = cx / np.maximum(cw, 1e-9)[..., None]
        a = np.clip(cw, 0, 1)[..., None]
        rell = conocido * a + up * (1 - a)
    return np.clip(rell, 0, 255).astype(np.uint8)


def placa_fondo(rgb: np.ndarray, mascara: np.ndarray, margen_px: int, metodo: str = "difusion") -> np.ndarray:
    """Fondo sin el primer plano. El hueco es la máscara + un margen pequeño (el halo de color del
    sujeto en su borde); lo que el movimiento descubre está siempre dentro de la máscara original."""
    h, w = mascara.shape
    hueco = mascara.copy()
    if HAY_CV2 and margen_px > 0:
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * margen_px + 1, 2 * margen_px + 1))
        hueco = cv2.dilate(mascara.astype(np.uint8), k).astype(bool)
    # relleno a resolución reducida (rápido) y luego se sube: el hueco se ve desenfocado a propósito
    esc = min(1.0, 900 / max(h, w))
    tw, th = max(16, int(w * esc)), max(16, int(h * esc))
    peq = redimensionar(rgb, tw, th)
    hpeq = np.asarray(Image.fromarray((hueco * 255).astype(np.uint8)).resize((tw, th), Image.BILINEAR)) > 20
    if metodo == "telea" and HAY_CV2:
        rell = cv2.inpaint(peq, hpeq.astype(np.uint8) * 255, max(3, int(tw / 60)), cv2.INPAINT_TELEA)
        suave = cv2.GaussianBlur(rell, (0, 0), max(2.0, tw / 120))  # Telea deja vetas
        a = cv2.GaussianBlur(hpeq.astype(np.float32), (0, 0), 3)[..., None]
        rell = (rell * (1 - a) + suave * a).astype(np.uint8)
    else:
        # difusión piramidal: promedio suave del entorno, sin vetas ni costuras (buena para cielos,
        # paredes, fondos desenfocados)
        rell = _difusion(peq, hpeq)
        if HAY_CV2:
            rell = np.where(hpeq[..., None], cv2.GaussianBlur(rell, (0, 0), max(1.5, tw / 300)), rell)
    grande = redimensionar(rell, w, h)
    alfa = _desenfocar(hueco.astype(np.float32), max(1.5, w / 800))[..., None]
    alfa = np.clip(alfa * 2.0, 0, 1)
    return (rgb * (1 - alfa) + grande * alfa).astype(np.uint8)


# ------------------------------------------------------------------ render
def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Paralaje 2,5D desde una foto fija.")
    ap.add_argument("entrada")
    ap.add_argument("salida")
    ap.add_argument("--mascara", help="PNG con el primer plano en blanco (o con alfa); si no, automática")
    ap.add_argument("--caja", help="x0,y0,x1,y1 (fracciones) del rectángulo que contiene al sujeto; mejora mucho la máscara automática")
    ap.add_argument("--guardar-mascara", help="guarda la máscara usada (PNG) para revisarla")
    ap.add_argument("--guardar-fondo", help="guarda la placa de fondo rellenada (JPG/PNG) para revisarla")
    ap.add_argument("--duracion", type=float, default=6.0)
    ap.add_argument("--fps", type=float, default=30.0)
    ap.add_argument("--ancho", type=int, default=1920)
    ap.add_argument("--alto", type=int, default=1080)
    ap.add_argument("--mov", choices=list(MOVIMIENTOS), default="acercar")
    ap.add_argument("--zoom-fondo", type=float, nargs=2, metavar=("INI", "FIN"))
    ap.add_argument("--zoom-frente", type=float, nargs=2, metavar=("INI", "FIN"))
    ap.add_argument("--pan", help="desplazamiento del fondo x,y en fracción del ancho (p. ej. 0.02,0)")
    ap.add_argument("--ratio-pan", type=float, default=2.2, help="cuánto más se desplaza el frente que el fondo (def. 2.2)")
    ap.add_argument("--foco", default="0.5,0.5", help="centro de la cámara x,y en fracción de la foto")
    ap.add_argument("--pluma", type=float, default=0.0035, help="suavizado del borde de la máscara en fracción del ancho")
    ap.add_argument("--desenfoque-fondo", type=float, default=0.0, help="sigma en px (1080p) para separar más los planos")
    ap.add_argument("--relleno", choices=["difusion", "telea"], default="difusion", help="cómo rellenar el hueco del fondo (def. difusión)")
    ap.add_argument("--easing", choices=list(EASINGS), default="cubica")
    ap.add_argument("--crf", type=float, default=18)
    ap.add_argument("--preset", default="medium")
    a = ap.parse_args(argv)

    t0 = time.time()
    W, H = a.ancho, a.alto
    zf, zp, pan = MOVIMIENTOS[a.mov]
    if a.zoom_fondo:
        zf = tuple(a.zoom_fondo)
    if a.zoom_frente:
        zp = tuple(a.zoom_frente)
    if a.pan:
        pan = tuple(float(v) for v in a.pan.split(","))
    fx, fy = (float(v) for v in a.foco.split(","))

    foto = cargar_rgb(a.entrada)
    h0, w0 = foto.shape[:2]
    zmax = max(*zf, *zp, 1.0)
    cubrir = max(W / w0, H / h0)
    wb, hb = int(round(w0 * cubrir * zmax)), int(round(h0 * cubrir * zmax))
    base = redimensionar(foto, wb, hb)

    # máscara
    if a.mascara:
        m = cargar_mascara(a.mascara, wb, hb)
        origen = "dada"
    else:
        caja = tuple(float(v) for v in a.caja.split(",")) if a.caja else None
        inf: dict = {}
        m = mascara_auto(base, caja=caja, informe=inf)
        origen = (f"automática (GrabCut · {inf.get('metodo')} · notas {inf.get('notas')})" if HAY_CV2
                  else "automática (heurística sin OpenCV)")
    frac = m.mean()
    if frac < 0.02 or frac > 0.75:
        print(f"[parallax] AVISO: la máscara cubre el {frac:.0%} de la foto; el efecto puede no convencer. "
              "Revisa con --guardar-mascara o da una con --mascara.")
    pluma = max(1.0, a.pluma * wb)
    alfa = np.clip(_desenfocar(m.astype(np.float32), pluma), 0, 1)
    # el borde suavizado no debe "comerse" el sujeto: se recentra la rampa hacia fuera
    alfa = np.clip((alfa - 0.15) / 0.85, 0, 1).astype(np.float32)

    # placa de fondo: el hueco debe cubrir el máximo desplazamiento relativo entre capas
    margen = int(pluma * 2 + 0.004 * wb + 2)
    fondo = placa_fondo(base, m, margen, a.relleno)
    if a.desenfoque_fondo > 0:
        s = a.desenfoque_fondo * zmax * (hb / (H * zmax))
        if HAY_CV2:
            fondo = cv2.GaussianBlur(fondo, (0, 0), s)
        else:
            fondo = np.asarray(Image.fromarray(fondo).filter(ImageFilter.GaussianBlur(s)))
    if a.guardar_mascara:
        Image.fromarray((alfa * 255).astype(np.uint8)).save(a.guardar_mascara)
    if a.guardar_fondo:
        Image.fromarray(fondo).save(a.guardar_fondo, quality=90)

    frente = base
    ease = EASINGS[a.easing]
    n = max(1, int(round(a.duracion * a.fps)))
    esc = EscritorFFmpeg(a.salida, W, H, a.fps, a.crf, a.preset)

    def centro(z, px, py):
        escala = z / zmax
        mw, mh = (W / escala) / 2, (H / escala) / 2
        cx = fx * wb + px * wb
        cy = fy * hb + py * wb
        return min(max(cx, mw), wb - mw), min(max(cy, mh), hb - mh), escala

    for i in range(n):
        t = ease(i / (n - 1) if n > 1 else 1.0)
        z_b = zf[0] * (zf[1] / zf[0]) ** t
        z_f = zp[0] * (zp[1] / zp[0]) ** t
        # el pan va de -pan/2 a +pan/2 para que el plano quede centrado en su punto medio
        pb = ((t - 0.5) * pan[0], (t - 0.5) * pan[1])
        pf = (pb[0] * a.ratio_pan, pb[1] * a.ratio_pan)
        cbx, cby, sb = centro(z_b, *pb)
        # el frente comparte el centro del fondo + su desplazamiento extra (sin limitar: puede salirse,
        # el borde se replica, así un sujeto cortado por el borde inferior no «flota»)
        cfx, cfy = cbx + (pf[0] - pb[0]) * wb, cby + (pf[1] - pb[1]) * wb
        sf = z_f / zmax
        Mb = matriz_camara(cbx, cby, sb, W, H)
        Mf = matriz_camara(cfx, cfy, sf, W, H)
        fb = deformar(fondo, Mb, W, H, "reflejo").astype(np.float32)
        ff = deformar(frente, Mf, W, H, "replica").astype(np.float32)
        af = deformar(alfa, Mf, W, H, "replica")
        if af.ndim == 3:
            af = af[..., 0]
        af = np.clip(af, 0, 1)[..., None]
        esc.escribir(np.clip(fb + (ff - fb) * af + 0.5, 0, 255).astype(np.uint8))
    esc.cerrar()
    print(f"[parallax] {a.salida}: {n} fotogramas {W}x{H}@{a.fps:g} en {time.time() - t0:.1f}s · máscara {origen} "
          f"({frac:.0%} de la foto) · mov={a.mov} zoom fondo {zf} frente {zp} pan {pan}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
