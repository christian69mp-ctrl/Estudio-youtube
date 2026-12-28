#!/usr/bin/env python3
"""Ken Burns sin jitter: zoom y paneo con easing sobre una foto fija -> MP4 1080p 30 fps.

Por qué no usar zoompan de ffmpeg: zoompan redondea la ventana a píxeles enteros en cada
fotograma y el plano «tiembla». Aquí cada fotograma es una transformación afín con precisión
subpíxel (OpenCV warpAffine o PIL), sobre una copia de la foto preescalada con calidad.

Ejemplos:
  python3 kenburns.py foto.jpg plano.mp4                                  # acercamiento suave 6 s
  python3 kenburns.py foto.jpg plano.mp4 --duracion 8 --zoom 1.15 1.0     # alejamiento
  python3 kenburns.py foto.jpg plano.mp4 --zoom 1.12 1.12 --desde 0.35,0.5 --hasta 0.65,0.5   # paneo lateral
  python3 kenburns.py mapa.png plano.mp4 --zoom 1.0 1.6 --hasta 0.42,0.38  # entrar hacia un punto
"""
from __future__ import annotations

import argparse
import sys
import time

import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import EASINGS, HAY_CV2, EscritorFFmpeg, cargar_rgb, deformar, matriz_camara, redimensionar  # noqa: E402


def par(s: str) -> tuple[float, float]:
    x, y = s.split(",")
    return float(x), float(y)


def plan_camara(w0: int, h0: int, W: int, H: int, z0: float, z1: float, p0, p1):
    """Devuelve el factor de preescalado y una función t->(cx, cy, escala) en píxeles del preescalado."""
    zmax = max(z0, z1, 1.0)
    cubrir = max(W / w0, H / h0)  # escala a la que la foto cubre el cuadro con zoom 1
    f = cubrir * zmax  # preescalado: con el zoom máximo se muestrea 1:1 (nunca se amplía en tiempo real)
    wb, hb = int(round(w0 * f)), int(round(h0 * f))

    def limitar(p, z):
        # la ventana no puede salirse de la foto: se limitan los centros de los extremos. Como el
        # semiancho de la ventana (∝ 1/zoom) es convexo en t, interpolar entre extremos válidos
        # nunca se sale, así que no hay «frenazos» a mitad de plano.
        escala = z / zmax
        mw, mh = (W / escala) / 2, (H / escala) / 2
        return min(max(p[0] * wb, mw), wb - mw), min(max(p[1] * hb, mh), hb - mh)

    c0, c1 = limitar(p0, z0), limitar(p1, z1)

    def en(t_e: float):
        z = z0 * (z1 / z0) ** t_e  # zoom geométrico: velocidad de acercamiento percibida constante
        return c0[0] + (c1[0] - c0[0]) * t_e, c0[1] + (c1[1] - c0[1]) * t_e, z / zmax

    return (wb, hb), en


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Ken Burns con easing y sin jitter.")
    ap.add_argument("entrada")
    ap.add_argument("salida")
    ap.add_argument("--duracion", type=float, default=6.0)
    ap.add_argument("--fps", type=float, default=30.0)
    ap.add_argument("--ancho", type=int, default=1920)
    ap.add_argument("--alto", type=int, default=1080)
    ap.add_argument("--zoom", type=float, nargs=2, default=(1.0, 1.12), metavar=("INICIO", "FIN"), help="1.0 = foto encajada a sangre (def. 1.0 1.12)")
    ap.add_argument("--desde", type=par, default=(0.5, 0.5), help="centro inicial x,y en fracción de la foto (def. 0.5,0.5)")
    ap.add_argument("--hasta", type=par, default=None, help="centro final x,y (def. = --desde)")
    ap.add_argument("--easing", choices=list(EASINGS), default="cubica", help="cubica = ease-in-out cúbico (def.)")
    ap.add_argument("--crf", type=float, default=18)
    ap.add_argument("--preset", default="medium")
    a = ap.parse_args(argv)
    hasta = a.hasta or a.desde

    t0 = time.time()
    foto = cargar_rgb(a.entrada)
    h0, w0 = foto.shape[:2]
    (wb, hb), en = plan_camara(w0, h0, a.ancho, a.alto, a.zoom[0], a.zoom[1], a.desde, hasta)
    base = redimensionar(foto, wb, hb)
    ease = EASINGS[a.easing]
    n = max(1, int(round(a.duracion * a.fps)))
    esc = EscritorFFmpeg(a.salida, a.ancho, a.alto, a.fps, a.crf, a.preset)
    for i in range(n):
        t = i / (n - 1) if n > 1 else 1.0
        cx, cy, s = en(ease(t))
        esc.escribir(deformar(base, matriz_camara(cx, cy, s, a.ancho, a.alto), a.ancho, a.alto))
    esc.cerrar()
    dt = time.time() - t0
    print(f"[kenburns] {a.salida}: {n} fotogramas {a.ancho}x{a.alto}@{a.fps:g} en {dt:.1f}s "
          f"({'OpenCV' if HAY_CV2 else 'PIL'}) · zoom {a.zoom[0]}→{a.zoom[1]} · {a.desde}→{hasta} · {a.easing}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
