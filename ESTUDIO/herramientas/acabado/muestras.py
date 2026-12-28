#!/usr/bin/env python3
"""Prueba integral y fotogramas comparativos antes/después por canal.

Para cada canal: foto del repo -> plano con kenburns.py (o parallax.py) + tono de audio a −30 LUFS
-> acabado.py --recomendado --audio -> fotograma antes/después en muestras/<canal>.jpg (≤300 KB).
Los vídeos intermedios se quedan en un directorio temporal (no se suben al repo).

  python3 muestras.py                  # todos los canales
  python3 muestras.py --canal jager-crime --conservar /tmp/pruebas
"""
from __future__ import annotations

import argparse
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, AQUI)
import acabado  # noqa: E402

AV = "CANALES/jager-aviacion/VIDEOS/2026-12-06_air-new-zealand-901-erebus/MATERIAL/fotos"
FUENTES = {
    # canal: (ruta relativa al repo, generador, opciones del generador, opciones extra de acabado)
    "codigo-mafia": ("CANALES/codigo-mafia/VIDEOS/2026-12-05_alcasec-red-droga-carcel/IMAGENES/originales/G8.jpg",
                     "kenburns", ["--zoom", "1.0", "1.06"], []),
    "jager-aviacion": (f"{AV}/pf3702676.jpg", "parallax",
                       ["--mov", "derecha", "--caja", "0.15,0,0.85,0.55"], ["--letterbox", "2.39"]),
    "jager-crime": ("CANALES/jager-crime/VIDEOS/2026-12-26_murio-por-defender/MATERIAL/commons/cc06_policia_local_valencia.jpg",
                    "kenburns", ["--zoom", "1.04", "1.0"], []),
    "jager-explica": ("CANALES/jager-explica/VIDEOS/2026-12-26_piloto-asteroide-20-horas/MATERIAL/reales/etretat_fotograma.jpg",
                      "kenburns", ["--zoom", "1.0", "1.06", "--desde", "0.45,0.5", "--hasta", "0.55,0.5"], []),
    "archivos-sagrados": (f"{AV}/pf2946959.jpg", "kenburns", ["--zoom", "1.0", "1.08", "--hasta", "0.62,0.4"], []),
    "jager-stickman": ("<stickman>", "kenburns", ["--zoom", "1.0", "1.05"], []),
}


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, text=True, capture_output=True, **kw)


def tipografia(tam: int):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, tam)
    return ImageFont.load_default()


def dibujar_stickman(ruta: str) -> None:
    """Fotograma de prueba plano estilo animación (no hay material de Stickman en el repo)."""
    W, H = 1920, 1080
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):  # cielo degradado
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(120 + 90 * t), int(190 + 45 * t), int(240 + 10 * t)))
    d.ellipse([1500, 110, 1700, 310], fill=(255, 214, 70), outline=(30, 30, 30), width=6)
    d.ellipse([-300, 700, 1300, 1400], fill=(110, 190, 90), outline=(30, 30, 30), width=6)
    d.ellipse([900, 760, 2300, 1500], fill=(90, 170, 80), outline=(30, 30, 30), width=6)
    # casa
    d.rectangle([1250, 560, 1650, 860], fill=(240, 90, 70), outline=(30, 30, 30), width=6)
    d.polygon([(1220, 570), (1450, 380), (1680, 570)], fill=(140, 70, 50), outline=(30, 30, 30))
    d.rectangle([1400, 700, 1490, 860], fill=(255, 230, 170), outline=(30, 30, 30), width=6)
    d.rectangle([1290, 620, 1370, 690], fill=(170, 220, 255), outline=(30, 30, 30), width=6)
    # nubes
    for cx, cy in ((400, 200), (900, 140)):
        for dx, r in ((-70, 55), (0, 75), (80, 55)):
            d.ellipse([cx + dx - r, cy - r, cx + dx + r, cy + r], fill=(255, 255, 255))
    # stickman saludando
    x, y = 640, 560
    neg = (25, 25, 25)
    d.ellipse([x - 55, y - 170, x + 55, y - 60], fill=(255, 255, 255), outline=neg, width=9)
    d.line([(x, y - 60), (x, y + 120)], fill=neg, width=10)
    d.line([(x, y - 20), (x - 90, y + 50)], fill=neg, width=10)
    d.line([(x, y - 20), (x + 80, y - 110)], fill=neg, width=10)
    d.line([(x, y + 120), (x - 70, y + 250)], fill=neg, width=10)
    d.line([(x, y + 120), (x + 70, y + 250)], fill=neg, width=10)
    d.ellipse([x - 25, y - 130, x - 10, y - 115], fill=neg)
    d.ellipse([x + 12, y - 130, x + 27, y - 115], fill=neg)
    d.arc([x - 25, y - 115, x + 28, y - 80], 20, 160, fill=neg, width=6)
    # pelota roja y bocadillo
    d.ellipse([880, 760, 990, 870], fill=(220, 40, 50), outline=neg, width=6)
    d.rounded_rectangle([720, 300, 1060, 430], radius=40, fill=(255, 255, 255), outline=neg, width=6)
    d.polygon([(760, 425), (700, 480), (810, 428)], fill=(255, 255, 255), outline=neg)
    d.text((890, 365), "¡HOLA!", fill=neg, font=tipografia(64), anchor="mm")
    im.save(ruta, quality=95)


def plano(canal: str, tmp: str) -> tuple[str, float]:
    rel, gen, opc, _ = FUENTES[canal]
    if rel == "<stickman>":
        img = os.path.join(tmp, "stickman.jpg")
        dibujar_stickman(img)
    else:
        img = os.path.join(REPO, rel)
    sin_audio = os.path.join(tmp, f"{canal}_plano.mp4")
    t0 = time.time()
    run([sys.executable, os.path.join(AQUI, f"{gen}.py"), img, sin_audio, "--duracion", "4", "--preset", "veryfast", "--crf", "12", *opc])
    t_gen = time.time() - t0
    con_audio = os.path.join(tmp, f"{canal}_entrada.mp4")
    # tono + ruido rosa suave a un nivel bajo (≈ −30 LUFS) para probar loudnorm
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", sin_audio,
         "-f", "lavfi", "-i", "sine=frequency=220:sample_rate=48000:duration=4,volume=0.05",
         "-f", "lavfi", "-i", "anoisesrc=color=pink:sample_rate=48000:duration=4:amplitude=0.02",
         "-filter_complex", "[1][2]amix=inputs=2:normalize=0[a]", "-map", "0:v", "-map", "[a]",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", con_audio])
    return con_audio, t_gen


def fotograma_bin(ruta: str, t: float) -> Image.Image:
    p = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{t}", "-i", ruta, "-frames:v", "1",
                        "-vf", "scale=in_color_matrix=bt709:in_range=tv:out_range=full,format=rgb24",
                        "-f", "image2pipe", "-vcodec", "png", "-"], check=True, capture_output=True)
    return Image.open(io.BytesIO(p.stdout)).convert("RGB")


def componer(antes: Image.Image, despues: Image.Image, canal: str, rotulo: str, destino: str, max_kb: int = 300) -> int:
    w, h = 960, 540
    a, b = antes.resize((w, h), Image.LANCZOS), despues.resize((w, h), Image.LANCZOS)
    cab = 46
    lienzo = Image.new("RGB", (2 * w + 6, h + cab), (12, 12, 12))
    lienzo.paste(a, (0, cab))
    lienzo.paste(b, (w + 6, cab))
    d = ImageDraw.Draw(lienzo)
    f = tipografia(22)
    d.text((14, cab // 2), "ANTES", fill=(235, 235, 235), font=f, anchor="lm")
    d.text((w + 20, cab // 2), f"DESPUÉS · {canal}", fill=(255, 205, 60), font=f, anchor="lm")
    d.text((2 * w - 8, cab // 2), rotulo, fill=(170, 170, 170), font=tipografia(15), anchor="rm")
    for q in (88, 84, 80, 76, 72, 68, 64, 60):
        buf = io.BytesIO()
        lienzo.save(buf, "JPEG", quality=q, optimize=True, progressive=True, subsampling="4:2:0")
        if buf.tell() <= max_kb * 1000:
            break
    with open(destino, "wb") as fh:
        fh.write(buf.getvalue())
    return buf.tell() // 1000


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--canal", action="append")
    ap.add_argument("--conservar", help="copia aquí los vídeos de prueba en vez de borrarlos")
    ap.add_argument("--preset", default="veryfast")
    a = ap.parse_args(argv)
    canales = a.canal or list(FUENTES)
    destino = os.path.join(AQUI, "muestras")
    os.makedirs(destino, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="muestras_acabado_")
    informe = []
    try:
        for canal in canales:
            entrada, t_gen = plano(canal, tmp)
            salida = os.path.join(tmp, f"{canal}_acabado.mp4")
            extra = FUENTES[canal][3]
            t0 = time.time()
            r = run([sys.executable, os.path.join(AQUI, "acabado.py"), entrada, salida, "--canal", canal,
                     "--recomendado", "--audio", "--preset", a.preset, *extra])
            t_ac = time.time() - t0
            res = [l for l in r.stdout.splitlines() if l.startswith("[audio] resultado")]
            rec = acabado.RECOMENDADO[canal]
            rotulo = (f"LUT {rec['intensidad']:.2f} · grano {rec['grano']} · viñeta {rec['vineta']} · halation {rec['halation']}"
                      + (" · letterbox 2.39" if "--letterbox" in extra else ""))
            kb = componer(fotograma_bin(entrada, 2.0), fotograma_bin(salida, 2.0), canal, rotulo,
                          os.path.join(destino, f"{canal}.jpg"))
            informe.append({"canal": canal, "generador": FUENTES[canal][1], "t_plano_s": round(t_gen, 1),
                            "t_acabado_s": round(t_ac, 1), "audio": res[0] if res else "-", "muestra_kb": kb})
            print(json.dumps(informe[-1], ensure_ascii=False))
            if a.conservar:
                os.makedirs(a.conservar, exist_ok=True)
                for f in (entrada, salida):
                    shutil.copy(f, a.conservar)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
