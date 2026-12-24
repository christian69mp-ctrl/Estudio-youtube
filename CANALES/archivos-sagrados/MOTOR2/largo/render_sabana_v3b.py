"""Montaje de «La cripta que nadie buscaba» (Archivos Sagrados). Estilo «archivo iluminado»."""
import sys, os, subprocess, json
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw
import frames as F

B = os.path.dirname(os.path.abspath(__file__))
OUT = f"{B}/segs"; os.makedirs(OUT, exist_ok=True); os.makedirs(f"{B}/ov", exist_ok=True)
DUR = 368.35
W, H = 1920, 1080

# (inicio, tipo, contenido, etiqueta, rótulo/overlay)
T = [
 (0.00, "clipimg", "img/esquema_sabana.png", "ESQUEMA · no es la imagen real", {"big": ["NO ESTÁ CERRADO"]}),
 (2.28, "card", {"lines": ["1988"], "size": 200, "sub": ["3 laboratorios · 3 países"]}, "HECHO", None),
 (9.62, "card", {"lines": ["1260–1390"], "size": 170, "sub": ["veredicto: Edad Media"]}, "HECHO", None),
 (16.08, "clip", "L1", None, None),
 (19.20, "clip", "D1", None, {"lower": ("2026: ADN atrapado en sus fibras", "plantas · animales · personas")}),
 (29.94, "card", {"lines": ["¿QUÉ ES REALMENTE", "ESTE LIENZO?"], "size": 110}, None, None),
 (34.30, "clipimg", "img/esquema_sabana.png", "ESQUEMA · no es la imagen real", {"lower": ("Lino · algo más de 4 metros", "una figura por delante y por detrás")}),
 (44.72, "clip", "T1", "TURÍN", {"lower": ("Turín", "donde se conserva hoy")}),
 (49.46, "card", {"lines": ["MT 27,59 · MC 15,46", "LC 23,53 · JN 19,40"], "size": 80, "sub": ["una sábana limpia… y ninguna mención de una imagen"]}, "TEXTO", None),
 (62.18, "card", {"lines": ["¿DÓNDE ESTUVO", "1.300 AÑOS?"], "size": 120}, None, None),
 (68.60, "clip", "F1", None, {"lower": ("Lirey (Francia), hacia 1354", "primera aparición documentada")}),
 (78.28, "card", {"lines": ["GEOFFROI DE CHARNY"], "size": 100, "sub": ["caballero · murió en Poitiers (1356)"]}, "HISTORIA", None),
 (84.04, "clip", "M2", None, {"lower": ("Hacia 1389: el obispo Pierre d'Arcis", "«es una pintura»")}),
 (97.52, "card", {"lines": ["NICOLOTTI · 2025"], "size": 110, "sub": ["la acusación de fraude ya circulaba antes (Nicole Oresme)"]}, "HISTORIA", None),
 (109.30, "card", {"lines": ["VENERACIÓN", "O FALSIFICACIÓN"], "size": 110}, None, None),
 (116.72, "card", {"lines": ["SUSCRÍBETE"], "size": 130, "sub": ["Archivos Sagrados"]}, None, None),
 (121.50, "clip", "P1", None, {"big": ["LA PRUEBA", "QUE PARECÍA DEFINITIVA"]}),
 (124.84, "clip", "L2", None, {"lower": ("1988: una tira de una esquina", "dividida en partes")}),
 (132.28, "card", {"lines": ["ARIZONA · OXFORD · ZÚRICH"], "size": 84, "sub": ["datación por carbono 14"]}, "HECHO", None),
 (141.98, "card", {"lines": ["1260–1390"], "size": 170, "sub": ["Nature, febrero de 1989 · 95 % de confianza"]}, "HECHO", None),
 (153.08, "timeline", {"points": [(560, "1260–1390", "carbono 14"), (1360, "≈ 1354", "Lirey")]}, "HECHO", None),
 (159.62, "card", {"lines": ["¿CASO CERRADO?"], "size": 140}, None, None),
 (164.80, "card", {"lines": ["2019"], "size": 200, "sub": ["los datos en bruto, del Museo Británico"]}, "HECHO", None),
 (174.96, "clip", "S1", None, {"lower": ("Muestras heterogéneas", "«no se puede dar por definitivo»")}),
 (189.93, "card", {"lines": ["NO DIJERON", "«ES DEL SIGLO I»"], "size": 100}, "HECHO", None),
 (196.69, "card", {"lines": ["2022 · RAYOS X"], "size": 120, "sub": ["propone unos 2.000 años · método discutido"]}, "HIPÓTESIS", None),
 (210.57, "card", {"lines": ["¿EDAD MEDIA…", "O SIGLO I?"], "size": 120, "sub": ["Déjamelo en los comentarios"]}, None, None),
 (222.85, "clip", "M1", None, {"lower": ("1978: muestras de polvo y fibras", "guardadas durante décadas")}),
 (232.47, "clip", "D1", None, {"lower": ("2026: el ADN de esas muestras", "genetistas italianos")}),
 (241.85, "card", {"lines": ["PLANTAS · ANIMALES", "PERSONAS"], "size": 100, "sub": ["linajes de Oriente Próximo y Europa"]}, "HECHO", None),
 (250.85, "card", {"lines": ["¿VIENE DE ORIENTE?"], "size": 110, "sub": ["no necesariamente"]}, None, None),
 (254.89, "clip", "C2", None, {"lower": ("Siglos de exposición", "peregrinos, restauradores, científicos")}),
 (265.07, "card", {"lines": ["SU VIAJE,", "NO SU ORIGEN"], "size": 120}, "INTERPRETACIÓN", None),
 (272.13, "timeline", {"points": [(560, "1451–1622", "hilo 1 del relicario"), (1360, "1642–1800", "hilo 2 del relicario")]}, "HECHO", None),
 (285.89, "clip", "X1", None, {"lower": ("Chambéry, 1532", "la sábana sobrevive a un incendio")}),
 (291.85, "clip", "N1", None, {"lower": ("Quemada, cosida y reparada", "los hilos encajan con los remiendos")}),
 (305.21, "clip", "X2", None, None),
 (311.01, "card", {"lines": ["¿QUÉ ES", "ESTE LIENZO?"], "size": 120}, None, None),
 (312.57, "two", {"left": ("LO QUE SABEMOS", ["C14: Edad Media (1260–1390)", "la prueba tiene críticos", "ninguna fecha la sustituye", "el ADN cuenta su viaje"]), "right": ("LO QUE NO", [])}, "HECHO", None),
 (332.73, "two", {"left": ("LO QUE SABEMOS", ["C14: Edad Media (1260–1390)", "la prueba tiene críticos", "ninguna fecha la sustituye", "el ADN cuenta su viaje"]), "right": ("LO QUE NO", ["cómo se formó la imagen"])}, "HECHO", None),
 (337.85, "clip", "I3", None, {"lower": ("La Iglesia nunca ha declarado", "oficialmente que sea auténtica")}),
 (346.27, "card", {"lines": ["UNA RESPUESTA", "PROVISIONAL"], "size": 120}, None, None),
 (350.65, "card", {"lines": ["¿EDAD MEDIA", "O SIGLO I?"], "size": 120, "sub": ["Te leo en los comentarios"]}, None, None),
 (356.49, "card", {"lines": ["PRÓXIMO CAPÍTULO"], "size": 110, "sub": ["El Evangelio de Judas"]}, None, None),
]

def overlay_png(i, label, ov):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im, "RGBA")
    if ov:
        if ov.get("big"):
            d.rectangle((0, 0, W, H), fill=(14, 11, 8, 90))
            F.centrado(d, ov["big"], None, 120, F.PERG)
        if ov.get("lower"):
            F.rotulo_inferior(im, *ov["lower"])
        if ov.get("note"):
            f = F.font(F.FS, 30, False)
            d.text((W - 300, 50), ov["note"], font=f, fill=(233, 220, 192, 200))
    F.etiqueta(ImageDraw.Draw(im, "RGBA"), label)
    p = f"{B}/ov/ov{i:03d}.png"; im.save(p); return p

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); raise SystemExit(1)

GRADE = "eq=brightness=-0.06:saturation=0.8:contrast=1.05,colorbalance=rs=0.08:gs=0.02:bs=-0.08:rm=0.06:bm=-0.06,vignette=PI/4"
BURGOS = {"T1"}
ONLY = set(map(int, sys.argv[2].split(","))) if len(sys.argv) > 2 else None
segs = []
for i, (t0, kind, content, label, ov) in enumerate(T):
    if kind == "clip" and content not in BURGOS:
        label = "IMAGEN DE RECURSO"
        if ov and ov.get("note"): ov = {k: v for k, v in ov.items() if k != "note"} or None
    t1 = T[i + 1][0] if i + 1 < len(T) else DUR
    d = round(t1 - t0, 3)
    out = f"{OUT}/s{i:03d}.mp4"; segs.append(out)
    frames_n = int(round(d * 30))
    if ONLY is not None and i not in ONLY: continue
    if kind == "clip":
        ovp = overlay_png(i, label, ov)
        crop = "crop=iw*0.8:ih*0.8:iw*0.2:ih*0.2," if (ov and ov.get("crop")) else ""
        vf = f"[0:v]{crop}scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,{GRADE},setpts=PTS-STARTPTS[v];[v][1:v]overlay=0:0,trim=duration={d},format=yuv420p"
        run(["ffmpeg", "-y", "-v", "error", "-stream_loop", "-1", "-i", f"{B}/broll/{content}.mp4", "-loop", "1", "-i", ovp,
             "-filter_complex", vf, "-t", str(d), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", out])
    else:
        if kind == "clipimg":
            base = F.foto(f"{B}/{content}", 0.85)
        else:
            spec = dict(content); spec["kind"] = kind
            base = F.tarjeta(spec)
        png = f"{B}/ov/base{i:03d}.png"
        base.save(png)
        ovp = overlay_png(i, label, ov)
        z = "min(1+0.0004*on,1.10)" if kind == "clipimg" else "min(1+0.00015*on,1.04)"
        vf = f"[0:v]scale=2880:1620,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames_n}:s=1920x1080:fps=30[v];[v][1:v]overlay=0:0,format=yuv420p"
        run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", png, "-loop", "1", "-i", ovp,
             "-filter_complex", vf, "-frames:v", str(frames_n), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", out])
    print(i, kind, d, flush=True)

with open(f"{B}/segs.txt", "w") as f:
    for s in segs: f.write(f"file '{s}'\n")
print("ok", len(segs))
