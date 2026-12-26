"""Montaje de «La cripta que nadie buscaba» (Archivos Sagrados). Estilo «archivo iluminado»."""
import sys, os, subprocess, json
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw
import frames as F

B = os.path.dirname(os.path.abspath(__file__))
OUT = f"{B}/segs"; os.makedirs(OUT, exist_ok=True); os.makedirs(f"{B}/ov", exist_ok=True)
DUR = 313.92
W, H = 1920, 1080

# (inicio, tipo, contenido, etiqueta, rótulo/overlay)
T = [(0.0, 'clip', 'H1', None, {'big': ['¿NO FUE UN TRAIDOR?']}), (2.36, 'card', {'lines': ['ABRIL DE 2006'], 'size': 130, 'sub': ['un papiro de 1.700 años: el Evangelio de Judas']}, 'HECHO', None), (13.41, 'clip', 'C1', 'INTERPRETACIÓN', {'lower': ('Primera traducción (2006)', 'Judas, el discípulo que mejor entendía a Jesús')}), (21.31, 'clip', 'Q1', None, {'lower': ('Un año después', 'una sola palabra lo cambia todo')}), (28.71, 'card', {'lines': ['¿HÉROE', 'O DEMONIO?'], 'size': 130}, None, None), (30.59, 'clip', 'Y1', 'TEXTO', {'lower': ('Mt 26,14-16 · Jn 13,27', 'treinta monedas de plata')}), (41.99, 'clip', 'C2', None, None), (48.44, 'card', {'lines': ['UN EVANGELIO', 'CON SU NOMBRE'], 'size': 110}, None, None), (53.58, 'clip', 'E1', None, {'lower': ('Egipto, años 70', 'cerca de Beni Mazar · un códice en copto')}), (68.31, 'clip', 'V1', None, {'lower': ('Casi 30 años en el mercado', 'una caja de seguridad en Nueva York')}), (80.12, 'card', {'lines': ['CÓDICE TCHACOS'], 'size': 110, 'sub': ['Fundación Mecenas (Basilea) + National Geographic']}, 'HECHO', None), (96.81, 'card', {'lines': ['SUSCRÍBETE'], 'size': 130, 'sub': ['Archivos Sagrados']}, None, None), (107.25, 'card', {'lines': ['220–340 d. C.'], 'size': 150, 'sub': ['radiocarbono · Universidad de Arizona']}, 'HECHO', None), (118.48, 'clip', 'Q1', 'HECHO', {'lower': ('Ireneo de Lyon, hacia el año 180', 'Contra las herejías I,31,1')}), (132.95, 'card', {'lines': ['SIGLO II'], 'size': 170, 'sub': ['fecha probable del original']}, 'HIPÓTESIS', None), (140.97, 'card', {'lines': ['NO LO ESCRIBIÓ', 'JUDAS'], 'size': 120}, 'HECHO', None), (145.41, 'clip', 'I3', None, {'lower': ('Los gnósticos', 'la salvación por un conocimiento secreto')}), (158.6, 'clip', 'H1', None, {'lower': ('Jesús se ríe de los discípulos', 'y habla a solas con Judas')}), (165.32, 'card', {'lines': ['«SACRIFICARÁS EL CUERPO', 'QUE ME REVISTE»'], 'size': 76}, 'HECHO', None), (174.84, 'card', {'lines': ['¿LA TRAICIÓN', 'ERA UN FAVOR?'], 'size': 110, 'sub': ['la lectura de 2006']}, 'INTERPRETACIÓN', None), (185.25, 'card', {'lines': ['¿TRAIDOR…', 'O INCOMPRENDIDO?'], 'size': 110, 'sub': ['Déjamelo en los comentarios']}, None, None), (195.35, 'card', {'lines': ['APRIL DECONICK · 2007'], 'size': 96, 'sub': ['Universidad Rice · The Thirteenth Apostle']}, 'HECHO', None), (204.39, 'card', {'lines': ['DAIMON'], 'size': 170, 'sub': ['¿espíritu… o demonio?']}, 'INTERPRETACIÓN', None), (220.53, 'card', {'lines': ['EL DECIMOTERCER', 'DEMONIO'], 'size': 120}, 'INTERPRETACIÓN', None), (225.59, 'clip', 'M2', 'INTERPRETACIÓN', {'lower': ('¿Apartado para… o separado de?', 'para DeConick, una parodia que lo condena')}), (237.72, 'card', {'lines': ['EL DEBATE', 'SIGUE ABIERTO'], 'size': 120}, None, None), (246.29, 'clip', 'P1', None, {'big': ['¿QUÉ NOS ENSEÑA?']}), (248.2, 'card', {'lines': ['TEOLOGÍA DEL SIGLO II', 'NO UNA CRÓNICA'], 'size': 84}, 'HECHO', None), (254.16, 'clip', 'I2', None, {'lower': ('Los primeros siglos', 'muchas maneras de contar la misma historia')}), (270.1, 'card', {'lines': ['UNA SOLA PALABRA'], 'size': 120, 'sub': ['puede convertir a un traidor en un héroe']}, None, None), (280.63, 'card', {'lines': ['¿HÉROE', 'O DEMONIO?'], 'size': 130}, None, None), (284.53, 'two', {'left': ('LO QUE SABEMOS', ['papiro auténtico (siglos III–IV)', 'copia de un texto del siglo II', 'no lo escribió Judas']), 'right': ('LO QUE NO', [])}, 'HECHO', None), (293.67, 'two', {'left': ('LO QUE SABEMOS', ['papiro auténtico (siglos III–IV)', 'copia de un texto del siglo II', 'no lo escribió Judas']), 'right': ('LO QUE NO', ['qué quería decir su autor'])}, 'HECHO', None), (303.42, 'card', {'lines': ['¿HÉROE', 'O DEMONIO?'], 'size': 130, 'sub': ['Te leo en los comentarios']}, None, None), (307.98, 'card', {'lines': ['PRÓXIMO CAPÍTULO'], 'size': 110, 'sub': ['Archivos Sagrados']}, None, None)]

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
BURGOS = set()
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
