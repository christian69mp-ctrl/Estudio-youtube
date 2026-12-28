#!/usr/bin/env python3
"""Genera LUTs 3D (.cube, 33³) de «acabado cinematográfico» para cada canal del estudio.

Solo numpy. Sin IA generativa ni servicios externos (D-ESTUDIO-080/081).

Cada LUT es una cadena de operaciones de etalonaje clásicas, aplicadas sobre RGB
Rec.709 en rango completo (0-1):

  1. Balance global (temperatura / tinte).
  2. Curva de contraste en S con pivote (toe y shoulder suaves).
  3. Ruedas de color: sombras / medios / altas luces (lift-gamma-gain simplificado).
  4. Selección por tono (girar y saturar un rango de tonos, p. ej. pieles a naranja).
  5. Saturación global, vibrance y saturación por luminancia.
  6. Sepia selectivo (lleva a monocromo tonado lo que no es del rango cálido).
  7. Punto de negro (negros levantados o profundos) y hombro de altas luces.

Uso:
  python3 luts.py                       # escribe luts/<canal>.cube para todos los canales
  python3 luts.py --canal jager-aviacion --intensidad 0.7 --salida /tmp/x.cube
  python3 luts.py --listar
"""
from __future__ import annotations

import argparse
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
DIR_LUTS = os.path.join(AQUI, "luts")
TAM = 33

# Pesos de luminancia Rec.709
KR, KG, KB = 0.2126, 0.7152, 0.0722


# ---------------------------------------------------------------- utilidades
def luma(rgb: np.ndarray) -> np.ndarray:
    return rgb[..., 0] * KR + rgb[..., 1] * KG + rgb[..., 2] * KB


def smoothstep(a: float, b: float, x: np.ndarray) -> np.ndarray:
    t = np.clip((x - a) / (b - a), 0.0, 1.0)
    return t * t * (3 - 2 * t)


def a_croma(rgb: np.ndarray):
    """RGB -> (Y, Cb, Cr) sin escalar: Cb = B - Y, Cr = R - Y. Conserva la luminancia al volver."""
    y = luma(rgb)
    return y, rgb[..., 2] - y, rgb[..., 0] - y


def de_croma(y, cb, cr) -> np.ndarray:
    r = y + cr
    b = y + cb
    g = (y - KR * r - KB * b) / KG
    return np.stack([r, g, b], axis=-1)


def angulo_de(color) -> float:
    """Ángulo de tono (grados) de un color de referencia en el plano (Cb, Cr)."""
    c = np.asarray(color, dtype=np.float64)[None, :]
    _, cb, cr = a_croma(c)
    return float(np.degrees(np.arctan2(cr, cb))[0])


def tinte(color, cantidad: float) -> np.ndarray:
    """Vector de desplazamiento neutro en luminancia que empuja hacia `color`."""
    c = np.asarray(color, dtype=np.float64)
    c = c - (c[0] * KR + c[1] * KG + c[2] * KB)
    n = np.max(np.abs(c)) or 1.0
    return c / n * cantidad


def curva_contraste(x: np.ndarray, c: float, pivote: float) -> np.ndarray:
    """S con pendiente `c` en el pivote; mapea 0->0 y 1->1, monótona."""
    x = np.clip(x, 0.0, 1.0)
    bajo = pivote * np.power(x / pivote, c)
    alto = 1 - (1 - pivote) * np.power((1 - x) / (1 - pivote), c)
    return np.where(x < pivote, bajo, alto)


def hombro(x: np.ndarray, rodilla: float, blanco: float) -> np.ndarray:
    """Hombro racional: pendiente 1 en `rodilla` (sin escalón), cóncavo, y x=1 -> `blanco`."""
    k, w = rodilla, blanco
    if k >= 1.0 or w <= k:
        return x
    b = ((1 - k) / (w - k) - 1) / (1 - k)
    t = np.maximum(x - k, 0.0)
    return np.where(x > k, k + t / (1 + b * t), x)


def peso_tono(ang: np.ndarray, centro: float, ancho: float) -> np.ndarray:
    d = (ang - centro + 180.0) % 360.0 - 180.0
    return np.exp(-0.5 * (d / ancho) ** 2)


# ---------------------------------------------------------------- motor
def aplicar_receta(rgb: np.ndarray, r: dict) -> np.ndarray:
    """Aplica una receta de etalonaje a un array (..., 3) en 0-1."""
    x = rgb.astype(np.float64).copy()

    # 1. temperatura / tinte (ganancias por canal, ligeras)
    temp = r.get("temperatura", 0.0)  # + cálido, - frío
    tint = r.get("tinte", 0.0)  # + magenta, - verde
    if temp or tint:
        x[..., 0] *= 1 + 0.10 * temp + 0.03 * tint
        x[..., 1] *= 1 - 0.06 * tint
        x[..., 2] *= 1 - 0.10 * temp + 0.03 * tint

    # 2. exposición y contraste
    x *= 2 ** r.get("exposicion", 0.0)
    c = r.get("contraste", 1.0)
    if c != 1.0:
        piv = r.get("pivote", 0.42)
        por_canal = curva_contraste(x, c, piv)
        # mezcla per-canal (más "película", satura) con conservación de tono
        y0 = np.maximum(luma(np.clip(x, 0, 1)), 1e-5)
        y1 = curva_contraste(y0, c, piv)
        conserva = np.clip(x, 0, None) * (y1 / y0)[..., None]
        m = r.get("contraste_por_canal", 0.5)
        x = por_canal * m + conserva * (1 - m)

    # 3. ruedas de color por zona
    y = np.clip(luma(np.clip(x, 0, 1)), 0, 1)
    w_s = 1 - smoothstep(0.0, 0.45, y)
    w_h = smoothstep(0.55, 1.0, y)
    w_m = np.clip(1 - w_s - w_h, 0, 1)
    for zona, w in (("sombras", w_s), ("medios", w_m), ("luces", w_h)):
        spec = r.get(zona)
        if spec:
            col, cant = spec
            x = x + w[..., None] * tinte(col, cant)

    # 4. selección por tono en plano croma (conserva luminancia)
    yy, cb, cr = a_croma(x)
    for sel in r.get("selectivos", []):
        ang = np.degrees(np.arctan2(cr, cb))
        croma = np.hypot(cb, cr)
        w = peso_tono(ang, angulo_de(sel["color"]), sel.get("ancho", 25.0))
        w = w * smoothstep(0.01, 0.08, croma)  # no tocar neutros
        giro = np.radians(sel.get("giro", 0.0)) * w
        sat = 1 + (sel.get("sat", 1.0) - 1) * w
        cs, sn = np.cos(giro), np.sin(giro)
        cb, cr = (cb * cs - cr * sn) * sat, (cb * sn + cr * cs) * sat
    x = de_croma(yy, cb, cr)

    # 5. saturación global, vibrance y por luminancia
    yv = luma(x)[..., None]
    sat = r.get("saturacion", 1.0)
    vib = r.get("vibrance", 0.0)
    if vib:
        mx = np.max(x, axis=-1, keepdims=True)
        mn = np.min(x, axis=-1, keepdims=True)
        s_act = np.clip((mx - mn) / np.maximum(mx, 1e-4), 0, 1)
        sat = sat * (1 + vib * (1 - s_act))
    ylum = np.clip(yv[..., 0], 0, 1)
    sat_s = 1 + (r.get("sat_sombras", 1.0) - 1) * (1 - smoothstep(0.0, 0.35, ylum))
    sat_h = 1 + (r.get("sat_luces", 1.0) - 1) * smoothstep(0.65, 1.0, ylum)
    sat = sat * (sat_s * sat_h)[..., None]
    x = yv + (x - yv) * sat

    # 6. sepia selectivo: lo que no es cálido se lleva a monocromo tonado
    sep = r.get("sepia")
    if sep:
        yy, cb, cr = a_croma(x)
        ang = np.degrees(np.arctan2(cr, cb))
        conserva = peso_tono(ang, angulo_de(sep.get("conserva", (1.0, 0.62, 0.2))), sep.get("ancho", 30.0))
        cant = sep["cantidad"] * (1 - conserva * sep.get("respeto", 0.75))
        y1 = luma(x)
        tono = np.asarray(sep.get("tono", (1.0, 0.86, 0.66)))
        mono = y1[..., None] * tono / luma(tono[None, :])[0]
        x = x * (1 - cant[..., None]) + mono * cant[..., None]

    # 7. punto de negro y hombro
    x = np.clip(x, 0, None)
    hl = r.get("hombro")
    if hl:
        x = hombro(x, hl[0], hl[1])
    negro = np.asarray(r.get("negro", (0.0, 0.0, 0.0)), dtype=np.float64)
    if np.any(negro):
        x = negro + x * (1 - negro)
    return np.clip(x, 0.0, 1.0)


# ---------------------------------------------------------------- recetas
# Ángulos de referencia: color dado en RGB; el motor calcula el tono.
NARANJA_PIEL = (0.95, 0.60, 0.40)
AMARILLO = (1.0, 0.85, 0.10)
AMBAR = (0.91, 0.64, 0.24)  # #E8A33D
AZUL_CIELO = (0.25, 0.50, 0.95)
CIAN = (0.10, 0.75, 0.90)
VERDE = (0.25, 0.70, 0.25)
ROJO = (0.90, 0.12, 0.12)
OLIVA = (0.50, 0.52, 0.28)
TEAL = (0.10, 0.55, 0.60)
AZUL_FRIO = (0.25, 0.42, 0.70)

RECETAS: dict[str, dict] = {
    # Noticia impactante: contraste alto, sombras frías, acentos amarillos/ámbar vivos.
    "codigo-mafia": {
        "descripcion": "Noticia impactante: contraste alto, sombras frías, acentos amarillos y ámbar, rojo conservado.",
        "contraste": 1.32,
        "pivote": 0.40,
        "contraste_por_canal": 0.35,
        "sombras": (AZUL_FRIO, 0.035),
        "medios": (TEAL, 0.008),
        "luces": (AMARILLO, 0.018),
        "selectivos": [
            {"color": AMARILLO, "ancho": 22, "giro": 0, "sat": 1.22},
            {"color": NARANJA_PIEL, "ancho": 18, "giro": 4, "sat": 1.05},
            {"color": VERDE, "ancho": 30, "giro": 12, "sat": 0.72},
            {"color": AZUL_CIELO, "ancho": 30, "giro": -8, "sat": 0.85},
        ],
        "saturacion": 0.90,
        "sat_sombras": 0.75,
        "sat_luces": 0.90,
        "hombro": (0.85, 0.985),
        "negro": (0.004, 0.006, 0.012),
    },
    # Documental tipo plataforma: teal-orange contenido, negros levantados ~3 %, altas luces suaves.
    "jager-aviacion": {
        "descripcion": "Documental: teal-orange contenido, negros levantados ~3 %, altas luces suaves, pieles protegidas.",
        "contraste": 1.10,
        "pivote": 0.42,
        "contraste_por_canal": 0.3,
        "temperatura": 0.04,
        "sombras": (TEAL, 0.040),
        "medios": (NARANJA_PIEL, 0.008),
        "luces": (NARANJA_PIEL, 0.022),
        "selectivos": [
            {"color": AZUL_CIELO, "ancho": 32, "giro": -14, "sat": 0.92},
            {"color": CIAN, "ancho": 25, "giro": 0, "sat": 0.95},
            {"color": NARANJA_PIEL, "ancho": 22, "giro": 0, "sat": 1.06},
            {"color": VERDE, "ancho": 28, "giro": 18, "sat": 0.78},
        ],
        "saturacion": 0.94,
        "sat_sombras": 0.85,
        "sat_luces": 0.85,
        "hombro": (0.72, 0.965),
        "negro": (0.026, 0.030, 0.034),
    },
    # Historias Prohibidas (crimen): sobrio, desaturado cálido, sombras verde oliva leves.
    "jager-crime": {
        "descripcion": "Historias Prohibidas: sobrio, desaturado y cálido, sombras con un toque oliva, rojo (lacre) contenido.",
        "contraste": 1.12,
        "pivote": 0.45,
        "contraste_por_canal": 0.25,
        "temperatura": 0.10,
        "sombras": (OLIVA, 0.030),
        "medios": ((0.85, 0.70, 0.52), 0.012),
        "luces": ((1.0, 0.90, 0.75), 0.014),
        "selectivos": [
            {"color": AZUL_CIELO, "ancho": 35, "giro": -6, "sat": 0.60},
            {"color": VERDE, "ancho": 30, "giro": 10, "sat": 0.70},
            {"color": ROJO, "ancho": 16, "giro": 0, "sat": 1.05},
        ],
        "saturacion": 0.70,
        "sat_sombras": 0.70,
        "sat_luces": 0.80,
        "hombro": (0.80, 0.975),
        "negro": (0.022, 0.024, 0.018),
    },
    # Divulgación alegre: saturación viva, limpio, blancos neutros. Sin grano (guía de edición).
    "jager-explica": {
        "descripcion": "Divulgación alegre: color vivo (vibrance), contraste limpio, blancos neutros, sin dominantes.",
        "contraste": 1.10,
        "pivote": 0.45,
        "contraste_por_canal": 0.5,
        "luces": ((0.92, 0.96, 1.0), 0.006),
        "selectivos": [
            {"color": AZUL_CIELO, "ancho": 28, "giro": -4, "sat": 1.08},
            {"color": AMARILLO, "ancho": 22, "giro": 0, "sat": 1.08},
            {"color": NARANJA_PIEL, "ancho": 16, "giro": 0, "sat": 0.98},
        ],
        "saturacion": 1.06,
        "vibrance": 0.22,
        "sat_luces": 0.92,
        "hombro": (0.90, 1.0),
        "negro": (0.004, 0.004, 0.004),
    },
    # El archivo iluminado: ámbar, sepia selectivo, negros profundos cálidos (#0E0B08 como suelo).
    "archivos-sagrados": {
        "descripcion": "Archivo iluminado: ámbar y oro viejo, sepia selectivo (el cálido se conserva), negros profundos y cálidos.",
        "contraste": 1.20,
        "pivote": 0.38,
        "contraste_por_canal": 0.4,
        "temperatura": 0.10,
        "sombras": ((0.55, 0.40, 0.25), 0.012),
        "medios": (AMBAR, 0.022),
        "luces": ((1.0, 0.80, 0.50), 0.030),
        "selectivos": [
            {"color": AMBAR, "ancho": 26, "giro": 0, "sat": 1.12},
            {"color": ROJO, "ancho": 14, "giro": 0, "sat": 1.0},
        ],
        "sepia": {"cantidad": 0.55, "conserva": AMBAR, "ancho": 34, "respeto": 0.85, "tono": (1.0, 0.82, 0.58)},
        "saturacion": 1.0,
        "sat_sombras": 0.75,
        "hombro": (0.80, 0.97),
        "negro": (0.012, 0.009, 0.006),
    },
    # Stickman: cálido vintage cómico (papel crema, colores amables, sin negros duros).
    "jager-stickman": {
        "descripcion": "Stickman: cálido vintage de cómic, papel crema en blancos, negros suaves, colores amables.",
        "contraste": 1.04,
        "pivote": 0.5,
        "contraste_por_canal": 0.5,
        "temperatura": 0.10,
        "sombras": ((0.45, 0.30, 0.30), 0.020),
        "luces": ((1.0, 0.94, 0.80), 0.030),
        "selectivos": [
            {"color": AZUL_CIELO, "ancho": 30, "giro": -12, "sat": 0.85},
            {"color": ROJO, "ancho": 20, "giro": 6, "sat": 0.95},
            {"color": AMARILLO, "ancho": 24, "giro": -4, "sat": 1.05},
        ],
        "saturacion": 0.92,
        "hombro": (0.80, 0.965),
        "negro": (0.045, 0.035, 0.030),
    },
}
# Alias cómodos
ALIAS = {
    "cm": "codigo-mafia",
    "mafia": "codigo-mafia",
    "aviacion": "jager-aviacion",
    "crime": "jager-crime",
    "historias-prohibidas": "jager-crime",
    "hp": "jager-crime",
    "explica": "jager-explica",
    "archivos": "archivos-sagrados",
    "stickman": "jager-stickman",
}


def canal_canonico(nombre: str) -> str:
    n = nombre.strip().lower()
    n = ALIAS.get(n, n)
    if n not in RECETAS:
        raise SystemExit(f"Canal desconocido: {nombre}. Opciones: {', '.join(RECETAS)} (alias: {', '.join(ALIAS)})")
    return n


# ---------------------------------------------------------------- .cube
def rejilla(tam: int = TAM) -> np.ndarray:
    """Rejilla (tam³, 3) en el orden de .cube: R varía más rápido, luego G, luego B."""
    v = np.linspace(0.0, 1.0, tam)
    b, g, r = np.meshgrid(v, v, v, indexing="ij")
    return np.stack([r, g, b], axis=-1).reshape(-1, 3)


def construir_lut(canal: str, intensidad: float = 1.0, tam: int = TAM) -> np.ndarray:
    canal = canal_canonico(canal)
    base = rejilla(tam)
    out = aplicar_receta(base, RECETAS[canal])
    i = float(np.clip(intensidad, 0.0, 1.0))
    return base * (1 - i) + out * i


def escribir_cube(ruta: str, tabla: np.ndarray, titulo: str, tam: int = TAM) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(ruta)), exist_ok=True)
    with open(ruta, "w", encoding="ascii") as f:
        f.write(f'TITLE "{titulo}"\n')
        f.write("# Estudio - acabado cinematografico - generado con luts.py (numpy)\n")
        f.write(f"LUT_3D_SIZE {tam}\nDOMAIN_MIN 0.0 0.0 0.0\nDOMAIN_MAX 1.0 1.0 1.0\n")
        np.savetxt(f, tabla, fmt="%.5f")


def generar(canal: str, salida: str | None = None, intensidad: float = 1.0, tam: int = TAM) -> str:
    canal = canal_canonico(canal)
    ruta = salida or os.path.join(DIR_LUTS, f"{canal}.cube")
    escribir_cube(ruta, construir_lut(canal, intensidad, tam), f"{canal} i={intensidad:.2f}", tam)
    return ruta


def aplicar_a_imagen(arr_u8: np.ndarray, canal: str, intensidad: float = 1.0) -> np.ndarray:
    """Aplicación directa (sin LUT) para previsualizar en Python."""
    canal = canal_canonico(canal)
    x = arr_u8.astype(np.float64) / 255.0
    y = aplicar_receta(x, RECETAS[canal])
    y = x * (1 - intensidad) + y * intensidad
    return (np.clip(y, 0, 1) * 255 + 0.5).astype(np.uint8)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Genera LUTs .cube por canal.")
    ap.add_argument("--canal", help="un canal (por defecto: todos)")
    ap.add_argument("--intensidad", type=float, default=1.0)
    ap.add_argument("--tam", type=int, default=TAM)
    ap.add_argument("--salida", help="ruta .cube (solo con --canal)")
    ap.add_argument("--listar", action="store_true")
    a = ap.parse_args(argv)
    if a.listar:
        for k, v in RECETAS.items():
            print(f"{k:20s} {v['descripcion']}")
        return 0
    canales = [a.canal] if a.canal else list(RECETAS)
    for c in canales:
        print(generar(c, a.salida if a.canal else None, a.intensidad, a.tam))
    return 0


if __name__ == "__main__":
    sys.exit(main())
