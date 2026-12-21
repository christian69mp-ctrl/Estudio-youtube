"""Montaje del Sudario de Oviedo (Archivos Sagrados). Estilo «archivo iluminado»."""
import sys, os, subprocess, json
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw
import frames as F

B = os.path.dirname(os.path.abspath(__file__))
OUT = f"{B}/segs"; os.makedirs(OUT, exist_ok=True); os.makedirs(f"{B}/ov", exist_ok=True)
DUR = 331.0
W, H = 1920, 1080

# (inicio, tipo, contenido, etiqueta, rótulo/overlay)
T = [
(0.0,'clip','LI',None,{'big':['SIN ROSTRO','SOLO SANGRE']}),
(4.4,'clip','OV',None,{'lower':('Oviedo','un paño de lino de unos 85 cm')}),
(14.7,'card',{'lines':['SIGLO VIII','vs. 1260–1390'],'size':120,'sub':['carbono 14 del Sudario frente al de la Sábana']},'HECHO',None),
(23.8,'card',{'lines':['¿LA MISMA','SANGRE?'],'size':140},None,None),
(32.3,'clip','TO2',None,{'lower':('Juan 20,7','«el sudario que había estado sobre su cabeza»')}),
(42.6,'card',{'lines':['«SUDARIO»'],'size':160,'sub':['el origen del nombre de la reliquia']},'TRADICIÓN',None),
(46.4,'clip','JE','TRADICIÓN',{'lower':('Según la tradición','Jerusalén → norte de África → Toledo')}),
(51.4,'clip','TO','TRADICIÓN',{'lower':('Toledo','y, huyendo de la invasión, hacia el norte')}),
(54.9,'clip','BO','TRADICIÓN',{'lower':('El Arca Santa','un cofre camino de Asturias')}),
(58.0,'card',{'lines':['14 · 03 · 1075'],'size':140,'sub':['Alfonso VI abre el arca en Oviedo (según el documento)']},'HECHO',None),
(71.9,'card',{'lines':['ORIGINAL PERDIDO'],'size':120,'sub':['quedan dos copias del siglo XIII, de autenticidad dudosa']},'HECHO',None),
(79.6,'clip','CA',None,{'lower':('Tres días al año','Viernes Santo · 14 de septiembre · 21 de septiembre')}),
(87.6,'card',{'lines':['COMPARAR','CON TURÍN'],'size':130},None,None),
(93.8,'card',{'lines':['CENTRO ESPAÑOL','DE SINDONOLOGÍA'],'size':100,'sub':['fundado en 1987 · equipo de investigación desde 1989']},'HECHO',None),
(109.7,'card',{'lines':['GRUPO AB'],'size':170,'sub':['lo que afirmaron los sindonólogos en las dos telas']},'HIPÓTESIS',None),
(114.2,'card',{'lines':['¿LA MISMA','CABEZA?'],'size':130,'sub':['superposición de manchas · conclusión de sus defensores']},'HIPÓTESIS',None),
(126.6,'clip','PR',None,{'lower':('Juan Manuel Miñarro','escultor y catedrático de la Universidad de Sevilla')}),
(143.8,'card',{'lines':['MISMA CABEZA =','MISMA EDAD'],'size':120},'INTERPRETACIÓN',None),
(155.7,'clip','LA','HECHO',{'lower':('Arizona y Toronto (1990–1992)','y Madrid (2007): cuatro dataciones')}),
(166.2,'card',{'lines':['SIGLOS VI–IX'],'size':150,'sub':['con más probabilidad, el VIII']},'HECHO',None),
(175.9,'card',{'lines':['DESPUÉS DEL SIGLO I','ANTES QUE LA SÁBANA'],'size':96},'INTERPRETACIÓN',None),
(181.5,'clip','AS','INTERPRETACIÓN',{'lower':('El carbono y la leyenda','fecha del tejido ≠ origen del sepulcro')}),
(194.6,'card',{'lines':['ANDREA NICOLOTTI'],'size':110,'sub':['historiador · Universidad de Turín']},'HECHO',None),
(203.2,'card',{'lines':['«EL PRÍNCIPE DE','LOS FALSIFICADORES»'],'size':96,'sub':['así llamaron algunos historiadores al obispo Pelayo (s. XII)']},'HECHO',None),
(215.5,'card',{'lines':['2009'],'size':170,'sub':['Instituto Nacional de Toxicología: ni sangre ni ADN nuclear']},'HECHO',None),
(228.5,'card',{'lines':['¿FALSOS','POSITIVOS?'],'size':130,'sub':['Kelly Kearse (2025): bacterias y hongos']},'HECHO',None),
(243.2,'clip','LI','HECHO',{'lower':('Tejidos distintos','Sábana: sarga en espiga · Sudario: tafetán')}),
(249.7,'card',{'lines':['SEPTIEMBRE 2026'],'size':120,'sub':['Journal of Cultural Heritage · coautor: Miñarro']},'HECHO',None),
(261.9,'card',{'lines':['¿UN VENDAJE?'],'size':150,'sub':['la hipótesis del título del estudio']},'HIPÓTESIS',None),
(268.7,'card',{'lines':['CÓMO SE FORMÓ ≠','DE QUIÉN ERA'],'size':110},'INTERPRETACIÓN',None),
(275.4,'card',{'lines':['LO HONESTO'],'size':150},None,None),
(279.5,'two',{'left':('SE SABE',['venerado desde la Edad Media','carbono 14: hacia el siglo VIII']),'right':('SE AFIRMA',[]),'show_right':False},'HECHO',None),
(287.9,'two',{'left':('SE SABE',['venerado desde la Edad Media','carbono 14: hacia el siglo VIII']),'right':('SE AFIRMA',['grupo AB','manchas que encajan con Turín'])},'HECHO',None),
(296.2,'card',{'lines':['NO SE SABE'],'size':140,'sub':['si el grupo sanguíneo es fiable… y de quién es la sangre']},None,None),
(301.9,'clip','CH',None,{'lower':('Para el creyente','memoria de la Pasión')}),
(313.5,'card',{'lines':['¿LA MISMA CABEZA…','O DOS HISTORIAS?'],'size':100,'sub':['Te leo en los comentarios']},None,None),
(319.2,'card',{'lines':['LA SÁBANA SANTA'],'size':120,'sub':['el carbono 14 de 1988 y el ADN de 2026 · el vídeo, aquí']},None,None)]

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
