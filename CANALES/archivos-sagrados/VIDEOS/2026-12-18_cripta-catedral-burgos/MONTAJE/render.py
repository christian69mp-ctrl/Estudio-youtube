"""Montaje de «La cripta que nadie buscaba» (Archivos Sagrados). Estilo «archivo iluminado»."""
import sys, os, subprocess, json
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw
import frames as F

B = os.path.dirname(os.path.abspath(__file__))
OUT = f"{B}/segs"; os.makedirs(OUT, exist_ok=True); os.makedirs(f"{B}/ov", exist_ok=True)
DUR = 552.2
W, H = 1920, 1080

# (inicio, tipo, contenido, etiqueta, rótulo/overlay)
T = [
 (0.00,  "clipimg", "img/cripta.jpg", "RECREACIÓN", {"big": ["NADIE LA BUSCABA"]}),
 (2.02,  "clip", "B1", "HISTORIA", {"lower": ("Catedral de Burgos", "una tumba de 1492, en restauración")}),
 (12.06, "clip", "K3", "RECREACIÓN", {"lower": ("Debajo apareció una cámara", "que nadie conocía")}),
 (18.14, "card", {"lines": ["DOS CONJUNTOS", "DE RESTOS HUMANOS"], "sub": ["en una cripta inédita · diciembre de 2026"]}, "HECHO", None),
 (23.74, "card", {"lines": ["¿QUIÉN ESTÁ", "AHÍ ABAJO?"], "size": 130}, None, None),
 (29.86, "card", {"lines": ["LO QUE SE SABE", "LO QUE SE SOSPECHA", "LO QUE NADIE SABE"], "size": 84}, None, None),
 (34.94, "clip", "B2", "HISTORIA", None),
 (39.30, "clip", "B1", "HISTORIA", {"lower": ("Catedral de Burgos", "desde 1221 · Patrimonio de la Humanidad desde 1984")}),
 (47.22, "clip", "I2", "HISTORIA", {"lower": ("Bajo sus bóvedas", "obispos, canónigos, nobles, benefactores"), "note": "Imagen de recurso"}),
 (61.38, "clip", "I4", "HISTORIA", {"lower": ("Capilla de Santa Ana (o de la Concepción)", "1477–1488 · obispo Luis de Acuña"), "note": "Imagen de recurso"}),
 (73.00, "card", {"lines": ["JUAN DE COLONIA", "SIMÓN DE COLONIA"], "sub": ["padre e hijo, arquitectos de la capilla"]}, "HISTORIA", None),
 (78.86, "clip", "S1", "HISTORIA", {"lower": ("Un sepulcro de piedra", "gótico flamígero"), "note": "Imagen de recurso"}),
 (88.80, "clipimg", "img/cripta.jpg", "RECREACIÓN", None),
 (93.16, "card", {"lines": ["FERNANDO DÍAZ", "DE FUENTEPELAYO"], "sub": ["arcediano del cabildo · † 1492"]}, "HISTORIA", None),
 (103.42, "clip", "C2", "HISTORIA", {"lower": ("Hombre de confianza del obispo", "negoció el espacio de la capilla")}),
 (114.52, "clip", "C1", None, None),
 (118.26, "card", {"lines": ["GIL DE SILOÉ"], "sub": ["autoría atribuida por tradición"]}, "TRADICIÓN", None),
 (124.52, "clipimg", "img/cripta.jpg", "RECREACIÓN", {"big": ["5 SIGLOS", "A LA VISTA DE TODOS"]}),
 (131.76, "clip", "W1", None, {"big": ["EL ENEMIGO: EL AGUA"]}),
 (136.52, "card", {"lines": ["CALIZA DE BRIVIESCA"], "sub": ["bonita, fácil de tallar… y sensible a la humedad"]}, "HECHO", None),
 (143.40, "salts", {}, "HECHO", None),
 (155.44, "card", {"lines": ["221.000 €"], "size": 170, "sub": ["Cabildo de la catedral + Junta de Castilla y León", "limpiar · quitar sales · consolidar"]}, "HECHO", None),
 (167.90, "card", {"lines": ["UNA CÁMARA", "DE AIREACIÓN"], "sub": ["para que la piedra pueda secarse"]}, "HECHO", None),
 (180.00, "clip", "P1", None, {"big": ["…Y TODO CAMBIÓ"]}),
 (182.82, "card", {"lines": ["SUSCRÍBETE"], "size": 130, "sub": ["Archivos Sagrados"]}, None, None),
 (190.00, "clip", "K2", "RECREACIÓN", None),
 (200.24, "clip", "K3", "RECREACIÓN", None),
 (206.42, "clipimg", "img/cripta.jpg", "RECREACIÓN", None),
 (215.06, "card", {"lines": ["«Esperaban encontrar al yacente", "debajo de la escultura»"], "size": 70, "sub": ["Fabiola Monzón, arqueóloga (según la prensa)"]}, "HECHO", None),
 (221.76, "card", {"lines": ["…Y ENCONTRARON", "UNA CRIPTA"], "size": 120}, None, None),
 (224.26, "clipimg", "img/cripta.jpg", "RECREACIÓN", {"lower": ("Una cámara subterránea", "dos conjuntos de restos óseos")}),
 (231.46, "card", {"lines": ["¿REUTILIZADA?"], "size": 140, "sub": ["alguien pudo volver a abrirla para otro entierro"]}, "HIPÓTESIS", None),
 (241.86, "two", {"left": ("LO QUE SABEMOS", []), "right": ("LO QUE NO", []), "show_right": True}, None, None),
 (245.92, "two", {"left": ("LO QUE SABEMOS", ["hay una cripta bajo el sepulcro", "nadie la conocía", "restos de al menos dos personas"]), "right": ("LO QUE NO", []), "show_right": True}, "HECHO", None),
 (253.18, "two", {"left": ("LO QUE SABEMOS", ["hay una cripta bajo el sepulcro", "nadie la conocía", "restos de al menos dos personas"]), "right": ("LO QUE NO", ["quiénes son", "si uno es Fuentepelayo"])}, "HECHO", None),
 (258.96, "card", {"lines": ["¿QUIÉN CREES", "QUE ESTÁ AHÍ?"], "sub": ["el arcediano… o alguien que llegó después", "Déjamelo en los comentarios"]}, None, None),
 (267.38, "clip", "M2", None, {"big": ["LA PISTA ESTÁ EN UN PAPEL"]}),
 (274.22, "card", {"lines": ["1544"], "size": 220, "sub": ["un documento en el archivo de la catedral"]}, "HECHO", None),
 (281.47, "clip", "M1", "RECREACIÓN", {"lower": ("Fernando de Arceo", "pide ser enterrado junto a su abuelo")}),
 (289.43, "card", {"lines": ["SU ABUELO:", "FERNANDO DÍAZ", "DE FUENTEPELAYO"], "size": 96}, "HECHO", None),
 (293.43, "timeline", {"points": [(560, "1492", "muere el arcediano"), (1360, "1544", "el nieto pide su sitio")]}, "HECHO", None),
 (304.63, "clipimg", "img/cripta.jpg", "RECREACIÓN", {"lower": ("Dos conjuntos de huesos", "una cripta que pudo abrirse más de una vez")}),
 (310.69, "card", {"lines": ["¿ABUELO Y NIETO?"], "size": 130, "sub": ["juntos para siempre…"]}, "HIPÓTESIS", None),
 (315.73, "card", {"lines": ["TODAVÍA NO", "SE PUEDE AFIRMAR"], "size": 110}, None, None),
 (320.39, "card", {"lines": ["1"], "size": 200, "sub": ["pedirlo no demuestra que se cumpliera"]}, None, None),
 (328.79, "card", {"lines": ["2"], "size": 200, "sub": ["¿el arcediano o su nieto?", "quizá el arcediano no esté donde se creía"]}, None, None),
 (341.77, "card", {"lines": ["3"], "size": 200, "sub": ["800 años de entierros: los espacios se reutilizaban"]}, None, None),
 (351.49, "card", {"lines": ["UNA PISTA", "NINGUNA PRUEBA"], "size": 120}, None, None),
 (358.21, "clip", "D1", None, {"big": ["PERO TIENE ARREGLO"]}),
 (359.77, "card", {"lines": ["LABORATORIO DE", "EVOLUCIÓN HUMANA"], "size": 96, "sub": ["Universidad de Burgos"]}, "HECHO", None),
 (368.05, "clip", "L2", None, {"lower": ("Antropología", "edad · sexo · estatura · enfermedades")}),
 (379.53, "timeline", {"points": [(560, "1492", "el arcediano"), (1360, "1544", "el nieto")]}, None, None),
 (388.79, "clip", "D1", None, {"lower": ("Genética", "¿abuelo y nieto? El ADN puede confirmarlo… o descartarlo")}),
 (402.35, "card", {"lines": ["1544  ⟷  SIGLO XXI"], "size": 100, "sub": ["un papel escrito a mano y una prueba de laboratorio"]}, None, None),
 (413.63, "card", {"lines": ["SI COINCIDEN", "SE CUMPLIÓ SU VOLUNTAD"], "size": 84, "sub": ["si no: otra persona en esa tumba… o el arcediano en otra parte"]}, "HIPÓTESIS", None),
 (425.39, "card", {"lines": ["RESULTADOS:", "SIN FECHA PÚBLICA"], "size": 100}, "HECHO", None),
 (430.45, "clip", "I3", None, {"note": "Imagen de recurso"}),
 (436.15, "clip", "I2", None, {"note": "Imagen de recurso"}),
 (447.89, "clip", "P1", None, {"big": ["ABRIR UN HUECO…", "Y ENCONTRAR OTRA COSA"]}),
 (458.27, "clip", "B2", "HISTORIA", {"lower": ("No fue una búsqueda de tesoros", "fue un problema de humedad")}),
 (469.19, "clip", "B1", "HISTORIA", {"lower": ("Félix Castro, deán", "próxima intervención: Sacristía Mayor o capilla de Santa Ana")}),
 (480.91, "clipimg", "img/cripta.jpg", "RECREACIÓN", {"big": ["VAN A VOLVER", "A ESA CAPILLA"]}),
 (483.77, "clip", "B3", None, {"lower": ("¿Conoces a alguien de Burgos?", "mándale este vídeo")}),
 (491.45, "card", {"lines": ["¿QUIÉN ESTÁ", "AHÍ ABAJO?"], "size": 130}, None, None),
 (495.17, "two", {"left": ("LO QUE SABEMOS", ["una cripta que nadie conocía", "dos conjuntos de restos", "1544: el nieto pide su sitio", "un laboratorio puede comprobarlo"]), "right": ("LO QUE NO", [])}, "HECHO", None),
 (512.49, "two", {"left": ("LO QUE SABEMOS", ["una cripta que nadie conocía", "dos conjuntos de restos", "1544: el nieto pide su sitio", "un laboratorio puede comprobarlo"]), "right": ("LO QUE NO", ["si se cumplió su voluntad"])}, "HECHO", None),
 (516.31, "clip", "C1", None, None),
 (523.49, "clipimg", "img/cripta.jpg", "RECREACIÓN", None),
 (532.93, "card", {"lines": ["VOLVEREMOS", "A ESTA CRIPTA"], "size": 110}, None, None),
 (536.29, "card", {"lines": ["¿ESTÁ EN SU TUMBA…", "O LLEVA 500 AÑOS VACÍA?"], "size": 84, "sub": ["Te leo en los comentarios"]}, None, None),
 (544.51, "card", {"lines": ["LO QUE ESCONDEN", "LOS TEMPLOS"], "size": 110, "sub": ["Capítulo 1 · Archivos Sagrados"]}, None, None),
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
BURGOS = {"B1", "B2", "B3"}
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
