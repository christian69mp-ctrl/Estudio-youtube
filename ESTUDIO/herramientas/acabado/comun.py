"""Utilidades comunes de kenburns.py y parallax.py: easing, carga de imagen y escritura con ffmpeg."""
from __future__ import annotations

import subprocess

import numpy as np
from PIL import Image

try:  # OpenCV es opcional (pip install opencv-python-headless); sin él se usa PIL
    import cv2  # type: ignore

    HAY_CV2 = True
except Exception:  # pragma: no cover
    cv2 = None
    HAY_CV2 = False


# ------------------------------------------------------------------ easing
def ease_in_out_cubic(t: float) -> float:
    t = min(max(t, 0.0), 1.0)
    return 4 * t * t * t if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2


def ease_in_out_sine(t: float) -> float:
    t = min(max(t, 0.0), 1.0)
    return -(np.cos(np.pi * t) - 1) / 2


def lineal(t: float) -> float:
    return min(max(t, 0.0), 1.0)


EASINGS = {"cubica": ease_in_out_cubic, "seno": ease_in_out_sine, "lineal": lineal}


# ------------------------------------------------------------------ imagen
def cargar_rgb(ruta: str) -> np.ndarray:
    im = Image.open(ruta)
    im.load()
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        fondo = Image.new("RGBA", im.size, (0, 0, 0, 255))
        im = Image.alpha_composite(fondo, im)
    return np.asarray(im.convert("RGB"))


def redimensionar(arr: np.ndarray, ancho: int, alto: int) -> np.ndarray:
    """Redimensionado de calidad (área al reducir, Lanczos al ampliar)."""
    h, w = arr.shape[:2]
    if (w, h) == (ancho, alto):
        return arr
    if HAY_CV2:
        interp = cv2.INTER_AREA if ancho < w else cv2.INTER_LANCZOS4
        return cv2.resize(arr, (ancho, alto), interpolation=interp)
    modo = Image.LANCZOS
    if arr.dtype != np.uint8:
        canales = [np.asarray(Image.fromarray(arr[..., c].astype(np.float32), "F").resize((ancho, alto), modo))
                   for c in range(arr.shape[2])] if arr.ndim == 3 else [np.asarray(Image.fromarray(arr.astype(np.float32), "F").resize((ancho, alto), modo))]
        return np.stack(canales, axis=-1) if arr.ndim == 3 else canales[0]
    return np.asarray(Image.fromarray(arr).resize((ancho, alto), modo))


def deformar(arr: np.ndarray, M: np.ndarray, ancho: int, alto: int, borde: str = "reflejo") -> np.ndarray:
    """Transformación afín con precisión subpíxel (sin saltos de píxel entero → sin jitter).

    M es la matriz 2x3 que lleva coordenadas de DESTINO a ORIGEN (mapa inverso)."""
    if HAY_CV2:
        modo = {"reflejo": cv2.BORDER_REFLECT_101, "replica": cv2.BORDER_REPLICATE, "cero": cv2.BORDER_CONSTANT}[borde]
        return cv2.warpAffine(arr, M, (ancho, alto), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=modo)
    # PIL: Image.transform usa el mapa inverso (a, b, c, d, e, f) en coordenadas continuas (centros en +0,5)
    cx = M[0, 2] - 0.5 * (M[0, 0] + M[0, 1]) + 0.5
    cy = M[1, 2] - 0.5 * (M[1, 0] + M[1, 1]) + 0.5
    datos = (M[0, 0], M[0, 1], cx, M[1, 0], M[1, 1], cy)
    if arr.dtype == np.uint8:
        return np.asarray(Image.fromarray(arr).transform((ancho, alto), Image.AFFINE, datos, resample=Image.BICUBIC))
    canales = [np.asarray(Image.fromarray(arr[..., c].astype(np.float32), "F").transform((ancho, alto), Image.AFFINE, datos, resample=Image.BICUBIC))
               for c in range(arr.shape[2])]
    return np.stack(canales, axis=-1)


def matriz_camara(centro_x: float, centro_y: float, escala: float, ancho: int, alto: int) -> np.ndarray:
    """Mapa inverso: píxel de salida (u, v) -> origen = centro + (u - W/2, v - H/2) / escala."""
    inv = 1.0 / escala
    return np.array(
        [[inv, 0.0, centro_x - (ancho / 2.0) * inv + 0.5 * inv - 0.5],
         [0.0, inv, centro_y - (alto / 2.0) * inv + 0.5 * inv - 0.5]],
        dtype=np.float64,
    )


# ------------------------------------------------------------------ vídeo
class EscritorFFmpeg:
    """Recibe fotogramas RGB uint8 y los codifica en H.264 1080p, BT.709, yuv420p."""

    def __init__(self, salida: str, ancho: int, alto: int, fps: float, crf: float = 18, preset: str = "medium"):
        cmd = [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ancho}x{alto}", "-r", f"{fps}", "-i", "-",
            "-vf", "scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p",
            "-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-pix_fmt", "yuv420p",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv",
            "-movflags", "+faststart", salida,
        ]
        self.p = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    def escribir(self, frame: np.ndarray) -> None:
        assert self.p.stdin is not None
        self.p.stdin.write(np.ascontiguousarray(frame, dtype=np.uint8).tobytes())

    def cerrar(self) -> None:
        assert self.p.stdin is not None
        self.p.stdin.close()
        if self.p.wait() != 0:
            raise RuntimeError("ffmpeg terminó con error")
