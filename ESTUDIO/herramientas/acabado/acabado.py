#!/usr/bin/env python3
"""Acabado cinematográfico por canal con ffmpeg (gratis, local, sin IA generativa).

Aplica en una sola pasada de vídeo:
  LUT 3D del canal (con intensidad) · halation/bloom en altas luces · aberración cromática
  radial sutil · viñeta · bandas de cine (letterbox) · grano temporal fino
y, si se pide, normaliza el audio a −14 LUFS / −1 dBTP con loudnorm en dos pasadas.

Ejemplos:
  python3 acabado.py bruto.mp4 final.mp4 --canal jager-aviacion --recomendado --audio
  python3 acabado.py bruto.mp4 final.mp4 --canal codigo-mafia --intensidad 0.8 --grano --vineta
  python3 acabado.py bruto.mp4 prueba.mp4 --canal archivos-sagrados --recomendado --previa 10

Valores por defecto de cada efecto cuando se activa sin número: ver RECOMENDADO y README.md.
"""
from __future__ import annotations

import argparse
import atexit
import json
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import luts  # noqa: E402

# Ajustes recomendados por canal (lo que activa --recomendado).
# grano: fuerza del ruido de luma (0-20) · vineta: oscurecimiento en las esquinas (0-1; 0.25 = −25 %)
# halation: opacidad del brillo (0-1) · aberracion: desplazamiento radial en tanto por mil
RECOMENDADO = {
    "codigo-mafia": {"intensidad": 0.9, "grano": 6, "vineta": 0.30, "halation": 0.22, "aberracion": 0.0, "letterbox": None},
    "jager-aviacion": {"intensidad": 0.85, "grano": 5, "vineta": 0.22, "halation": 0.28, "aberracion": 0.0, "letterbox": None},
    "jager-crime": {"intensidad": 0.9, "grano": 7, "vineta": 0.28, "halation": 0.18, "aberracion": 0.0, "letterbox": None},
    "jager-explica": {"intensidad": 0.8, "grano": 0, "vineta": 0.0, "halation": 0.0, "aberracion": 0.0, "letterbox": None},
    "archivos-sagrados": {"intensidad": 0.9, "grano": 6, "vineta": 0.35, "halation": 0.32, "aberracion": 0.0, "letterbox": None},
    "jager-stickman": {"intensidad": 0.75, "grano": 4, "vineta": 0.15, "halation": 0.0, "aberracion": 0.0, "letterbox": None},
}
DEF_GRANO, DEF_VINETA, DEF_HALATION, DEF_ABERRACION = 6.0, 0.25, 0.25, 1.2


def run(cmd: list[str], capturar: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, check=True, text=True, capture_output=capturar)


def sondear(ruta: str) -> dict:
    out = run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", ruta], capturar=True).stdout
    info = json.loads(out)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    if v is None:
        raise SystemExit(f"No hay pista de vídeo en {ruta}")
    return {"v": v, "a": a, "dur": float(info["format"].get("duration", 0) or 0)}


def matriz_entrada(v: dict) -> tuple[str, str]:
    """Matriz y rango de la entrada para convertir YUV->RGB sin el error BT.601 por defecto de swscale."""
    pix = v.get("pix_fmt", "")
    if pix.startswith(("rgb", "bgr", "gbr", "argb", "abgr")):
        return "", ""
    cs = v.get("color_space", "")
    mapa = {"bt709": "bt709", "bt470bg": "bt601", "smpte170m": "bt601", "bt2020nc": "bt2020", "fcc": "fcc", "smpte240m": "smpte240m"}
    matriz = mapa.get(cs) or ("bt709" if int(v.get("height", 1080)) >= 720 else "bt601")
    rango = "full" if (v.get("color_range") == "pc" or pix.startswith("yuvj")) else "tv"
    return matriz, rango


# ------------------------------------------------------------------ audio
def medir_loudnorm(ruta: str, I: float, TP: float, LRA: float, previa: float | None) -> dict:
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", ruta]
    if previa:
        cmd += ["-t", str(previa)]
    cmd += ["-map", "0:a:0", "-af", f"loudnorm=I={I}:TP={TP}:LRA={LRA}:print_format=json", "-f", "null", "-"]
    err = subprocess.run(cmd, text=True, capture_output=True).stderr
    bloque = err[err.rfind("{"): err.rfind("}") + 1]
    return json.loads(bloque)


def filtro_loudnorm(m: dict, I: float, TP: float, LRA: float) -> str:
    return (
        f"loudnorm=I={I}:TP={TP}:LRA={LRA}:measured_I={m['input_i']}:measured_TP={m['input_tp']}"
        f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}"
        f":linear=true:print_format=summary"
    )


# ------------------------------------------------------------------ vídeo
def mascara_vineta(W: int, H: int, fuerza: float):
    """PNG gris de 16 bits: 1 en el centro, 1 − fuerza en las esquinas, transición suave y elíptica."""
    import numpy as np
    from PIL import Image

    y, x = np.mgrid[0:H, 0:W].astype(np.float64)
    r = np.sqrt(((x + 0.5) / W * 2 - 1) ** 2 + ((y + 0.5) / H * 2 - 1) ** 2) / np.sqrt(2)
    t = np.clip((r - 0.30) / 0.70, 0, 1)
    f = 1 - fuerza * (t * t * (3 - 2 * t))
    return Image.fromarray((f * 65535 + 0.5).astype(np.uint16))


def construir_filtro(a, info: dict, lut_path: str | None, W: int, H: int) -> str:
    v = info["v"]
    matriz, rango = matriz_entrada(v)
    cad = []  # cadena principal
    ent = "[0:v]"
    pre = []
    if a.escalar:
        pre.append(f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}")
    if matriz:
        pre.append(f"scale=in_color_matrix={matriz}:in_range={rango}:flags=accurate_rnd+full_chroma_int")
    pre.append("format=gbrpf32le")
    partes = [f"{ent}{','.join(pre)}"]
    if lut_path:
        partes[-1] += f",lut3d=file='{lut_path}':interp=tetrahedral"
    etiqueta = "[c0]"
    partes[-1] += etiqueta
    grafo = [partes[-1]]
    n = 0

    # halation / bloom: altas luces -> 1/4 de resolución -> tinte cálido -> desenfoque -> screen
    if a.halation and a.halation > 0:
        sw, sh = max(2, W // 4 // 2 * 2), max(2, H // 4 // 2 * 2)
        umbral = a.umbral_halation
        sigma = max(2.0, sw / 96.0 * a.radio_halation)
        grafo.append(f"{etiqueta}split[h_base][h_src]")
        grafo.append(
            f"[h_src]scale={sw}:{sh}:flags=area,"
            f"colorlevels=rimin={umbral}:gimin={umbral}:bimin={umbral},"
            f"colorchannelmixer=rr=1.0:rg=0.10:gg=0.55:gb=0.05:bb=0.30,"
            f"gblur=sigma={sigma:.2f}:steps=3,scale={W}:{H}:flags=bicubic,format=gbrpf32le[h_glow]"
        )
        n += 1
        etiqueta = f"[c{n}]"
        grafo.append(f"[h_base][h_glow]blend=all_mode=screen:all_opacity={a.halation:.3f}{etiqueta}")

    # aberración cromática radial: R se agranda, G la mitad, B queda (borde rojo/azul hacia las esquinas)
    if a.aberracion and a.aberracion > 0:
        k = a.aberracion / 1000.0
        px, py = max(1, round(W * k / 2)), max(1, round(H * k / 2))
        gx, gy = round(px / 2), round(py / 2)
        grafo.append(f"{etiqueta}format=gbrp16le,extractplanes=r+g+b[pr][pg][pb]")
        grafo.append(f"[pr]scale={W + 2 * px}:{H + 2 * py}:flags=bicubic,crop={W}:{H},setsar=1[pr2]")
        if gx or gy:
            grafo.append(f"[pg]scale={W + 2 * gx}:{H + 2 * gy}:flags=bicubic,crop={W}:{H},setsar=1[pg2]")
        else:
            grafo.append("[pg]setsar=1[pg2]")
        grafo.append("[pb]setsar=1[pb2]")
        n += 1
        etiqueta = f"[c{n}]"
        grafo.append(f"[pg2][pb2][pr2]mergeplanes=map0s=0:map0p=0:map1s=1:map1p=0:map2s=2:map2p=0:format=gbrp16le,format=gbrpf32le{etiqueta}")

    if a.vineta and a.vineta > 0 and a.ruta_vineta:
        # viñeta propia: máscara elíptica que sigue la forma del cuadro (la de ffmpeg es circular y,
        # con aspect, ennegrece las esquinas del todo); se multiplica en RGB lineal de coma flotante
        grafo.append(f"[1:v]format=gray16le,format=rgb48le,format=gbrpf32le,setsar=1[v_mask]")
        n += 1
        grafo.append(f"{etiqueta}[v_mask]blend=all_mode=multiply:shortest=1[c{n}]")
        etiqueta = f"[c{n}]"
    post = ["scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int", "format=yuv420p"]
    post.append("setsar=1")
    n += 1
    grafo.append(f"{etiqueta}{','.join(post)}[c{n}]")
    etiqueta = f"[c{n}]"
    if a.grano and a.grano > 0:
        # grano: ruido gaussiano temporal en una capa gris, suavizado (grano orgánico, no píxel digital)
        # y fundido en modo «overlay» solo sobre la luma: pesa más en medios tonos que en negros y blancos
        fps = info["v"].get("r_frame_rate", "30/1")
        grafo.append(
            f"color=c=0x808080:s={W}x{H}:r={fps},format=yuv420p,"
            f"noise=c0s={min(60.0, a.grano * 2.4):.1f}:c0f=t,gblur=sigma={0.45 * a.tam_grano:.2f}:planes=1[g_capa]"
        )
        n += 1
        grafo.append(
            f"{etiqueta}[g_capa]blend=c0_mode=overlay:c0_opacity=1:c1_mode=normal:c1_opacity=1:"
            f"c2_mode=normal:c2_opacity=1:shortest=1[c{n}]"
        )
        etiqueta = f"[c{n}]"
    fin = []
    if a.letterbox:
        alto = int(round(W / a.letterbox / 2) * 2)
        barra = max(0, (H - alto) // 2)
        if barra > 0:
            fin.append(f"drawbox=x=0:y=0:w=iw:h={barra}:color=black:t=fill")
            fin.append(f"drawbox=x=0:y=ih-{barra}:w=iw:h={barra}:color=black:t=fill")
    fin.append("setsar=1")
    post = fin
    grafo.append(f"{etiqueta}{','.join(post)}[vout]")
    return ";".join(grafo)


def resolver_opciones(a) -> None:
    rec = RECOMENDADO[a.canal] if a.recomendado else {}

    def val(nombre, defecto):
        actual = getattr(a, nombre)
        if actual is None:  # no se pasó la opción
            return rec.get(nombre, 0.0) if a.recomendado else 0.0
        if actual is True:  # se pasó sin número
            r = rec.get(nombre)
            return r if r else defecto
        return float(actual)

    a.grano = val("grano", DEF_GRANO)
    a.vineta = val("vineta", DEF_VINETA)
    a.halation = val("halation", DEF_HALATION)
    a.aberracion = val("aberracion", DEF_ABERRACION)
    if a.intensidad is None:
        a.intensidad = rec.get("intensidad", 1.0) if a.recomendado else 1.0
    if a.letterbox is None and a.recomendado:
        a.letterbox = rec.get("letterbox")


def opcional_num(s: str | None):
    return True if s is None else s


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Acabado cinematográfico por canal (ffmpeg).")
    ap.add_argument("entrada")
    ap.add_argument("salida")
    ap.add_argument("--canal", required=True, help="codigo-mafia, jager-aviacion, jager-crime, jager-explica, archivos-sagrados, jager-stickman (o alias)")
    ap.add_argument("--intensidad", type=float, help="0-1, mezcla de la LUT con la imagen original (def. 1, o la recomendada)")
    ap.add_argument("--recomendado", action="store_true", help="activa los valores recomendados del canal (se pueden sobrescribir)")
    ap.add_argument("--lut", help="usar este .cube en lugar del del canal")
    ap.add_argument("--grano", nargs="?", const=True, type=float, help=f"grano temporal fino; fuerza opcional 0-20 (def. {DEF_GRANO})")
    ap.add_argument("--tam-grano", type=float, default=1.5, help="tamaño del grano (1 = fino, 2 = 16 mm; def. 1.5)")
    ap.add_argument("--vineta", nargs="?", const=True, type=float, help=f"viñeta; oscurecimiento de esquinas 0-1 (def. {DEF_VINETA})")
    ap.add_argument("--halation", nargs="?", const=True, type=float, help=f"halation/bloom cálido en altas luces; opacidad 0-1 (def. {DEF_HALATION})")
    ap.add_argument("--umbral-halation", type=float, default=0.72, help="a partir de qué luminancia brilla (0-1, def. 0.72)")
    ap.add_argument("--radio-halation", type=float, default=1.0, help="multiplicador del radio del brillo (def. 1)")
    ap.add_argument("--aberracion", nargs="?", const=True, type=float, help=f"aberración cromática radial en ‰ (def. {DEF_ABERRACION}); usar con mesura")
    ap.add_argument("--letterbox", type=float, help="relación de aspecto de las bandas negras, p. ej. 2.39 o 2.0")
    ap.add_argument("--audio", action="store_true", help="loudnorm −14 LUFS / −1 dBTP en dos pasadas (si no, el audio se copia)")
    ap.add_argument("--lufs", type=float, default=-14.0)
    ap.add_argument("--tp", type=float, default=-1.0)
    ap.add_argument("--lra", type=float, default=11.0)
    ap.add_argument("--escalar", action="store_true", help="reencuadra a --ancho x --alto (recorte centrado)")
    ap.add_argument("--ancho", type=int, default=1920)
    ap.add_argument("--alto", type=int, default=1080)
    ap.add_argument("--preset", default="medium", help="x264: veryfast (borradores) · medium (final, def.)")
    ap.add_argument("--crf", type=float, default=18)
    ap.add_argument("--previa", type=float, help="procesar solo los N primeros segundos")
    ap.add_argument("--mostrar", action="store_true", help="imprime el comando de ffmpeg")
    a = ap.parse_args(argv)

    a.canal = luts.canal_canonico(a.canal)
    resolver_opciones(a)
    info = sondear(a.entrada)
    W, H = (a.ancho, a.alto) if a.escalar else (int(info["v"]["width"]), int(info["v"]["height"]))

    tmpdir = tempfile.mkdtemp(prefix="acabado_")
    atexit.register(shutil.rmtree, tmpdir, True)
    lut_path = None
    if a.lut:
        lut_path = os.path.abspath(a.lut)
    elif a.intensidad > 0:
        lut_path = os.path.join(tmpdir, f"{a.canal}_{a.intensidad:.2f}.cube")
        luts.generar(a.canal, lut_path, a.intensidad)
    if lut_path and ("'" in lut_path or ":" in lut_path):
        raise SystemExit("La ruta de la LUT no puede contener comillas ni dos puntos.")

    a.ruta_vineta = None
    if a.vineta and a.vineta > 0:
        a.ruta_vineta = os.path.join(tmpdir, "vineta.png")
        mascara_vineta(W, H, a.vineta).save(a.ruta_vineta)
    grafo = construir_filtro(a, info, lut_path, W, H)
    cmd = ["ffmpeg", "-hide_banner", "-y", "-loglevel", "error", "-stats", "-i", a.entrada]
    if a.ruta_vineta:
        cmd += ["-loop", "1", "-i", a.ruta_vineta]
    if a.previa:
        cmd += ["-t", str(a.previa)]
    cmd += ["-filter_complex", grafo, "-map", "[vout]"]

    if info["a"] is not None:
        cmd += ["-map", "0:a:0"]
        if a.audio:
            t0 = time.time()
            m = medir_loudnorm(a.entrada, a.lufs, a.tp, a.lra, a.previa)
            print(f"[audio] medido: I={m['input_i']} LUFS · TP={m['input_tp']} dBTP · LRA={m['input_lra']} ({time.time()-t0:.1f}s)")
            cmd += ["-af", filtro_loudnorm(m, a.lufs, a.tp, a.lra), "-ar", "48000", "-c:a", "aac", "-b:a", "256k"]
        else:
            cmd += ["-c:a", "copy"]
    elif a.audio:
        print("[audio] la entrada no tiene audio; se ignora --audio")

    cmd += [
        "-c:v", "libx264", "-preset", a.preset, "-crf", str(a.crf), "-pix_fmt", "yuv420p",
        "-profile:v", "high", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-color_range", "tv", "-movflags", "+faststart", a.salida,
    ]
    print(f"[acabado] canal={a.canal} intensidad={a.intensidad:.2f} grano={a.grano:g} viñeta={a.vineta:g} "
          f"halation={a.halation:g} aberración={a.aberracion:g}‰ letterbox={a.letterbox or '-'} audio={'loudnorm' if a.audio else 'copia'}")
    if a.mostrar:
        print(" ".join(shlex.quote(c) for c in cmd))
    t0 = time.time()
    run(cmd)
    dur = min(info["dur"], a.previa) if a.previa else info["dur"]
    t = time.time() - t0
    print(f"[acabado] listo: {a.salida} · {t:.1f}s para {dur:.1f}s de vídeo ({dur / t if t else 0:.2f}x tiempo real)")
    if a.audio and info["a"] is not None:
        m2 = medir_loudnorm(a.salida, a.lufs, a.tp, a.lra, None)
        print(f"[audio] resultado: I={m2['input_i']} LUFS · TP={m2['input_tp']} dBTP · LRA={m2['input_lra']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
