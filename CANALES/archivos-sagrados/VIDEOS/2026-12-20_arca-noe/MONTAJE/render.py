"""Montaje del Arca de Noé (Archivos Sagrados). Estilo «archivo iluminado»."""
import sys, os, subprocess, json
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw
import frames as F

B = os.path.dirname(os.path.abspath(__file__))
OUT = f"{B}/segs"; os.makedirs(OUT, exist_ok=True); os.makedirs(f"{B}/ov", exist_ok=True)
DUR = 351.0
W, H = 1920, 1080

# (inicio, tipo, contenido, etiqueta, rótulo/overlay)
T = [
(0.0,'clip','SE',None,{'big':['¿EL ARCA','DE NOÉ?']}),
(2.5,'card',{'lines':['NO.'],'size':220,'sub':['al menos, no todavía']},None,None),
(4.7,'clip','WO',None,{'lower':('Noviembre de 2026','dos trozos de madera quemada · a unos 9 m')}),
(16.1,'card',{'lines':['≈ 4.300 AÑOS'],'size':150,'sub':['según el propio equipo · sin estudio revisado']},'HIPÓTESIS',None),
(21.8,'clip','FL',None,{'lower':('Una vieja cronología bíblica','sitúa ahí el diluvio')}),
(24.3,'card',{'lines':['¿PRUEBA…','O PISTA FALSA?'],'size':120},None,None),
(34.1,'clip','BI',None,{'lower':('Génesis 6–9','lo que dice el texto')}),
(38.7,'card',{'lines':['300 × 50 × 30'],'size':140,'sub':['codos: las medidas del arca en el Génesis']},'TRADICIÓN',None),
(45.3,'clip','RA',None,{'lower':('Génesis 8,4','«sobre los montes de Ararat»')}),
(51.4,'card',{'lines':['MONTES'],'size':170,'sub':['en plural: una región, no un pico']},'HECHO',None),
(60.3,'card',{'lines':['URARTU'],'size':170,'sub':['el reino entre Turquía, Armenia e Irán']},'HECHO',None),
(64.7,'clip','MT',None,{'lower':('El «monte Ararat»','ese nombre llegó en la Edad Media')}),
(69.9,'card',{'lines':['NO ES EL','ÚNICO DILUVIO'],'size':120},None,None),
(75.1,'clip','MU',None,{'lower':('1872 · George Smith','Museo Británico · una tablilla de Nínive')}),
(90.0,'card',{'lines':['GILGAMESH'],'size':150,'sub':['tablilla XI · copia del siglo VII a. C.']},'HECHO',None),
(95.7,'card',{'lines':['ATRAHASIS'],'size':150,'sub':['copias de hacia el siglo XVIII a. C.']},'HECHO',None),
(101.0,'clip','AN','INTERPRETACIÓN',{'lower':('¿Memoria de un suceso real…','o reelaboración de una tradición más antigua?')}),
(112.5,'card',{'lines':['SUSCRÍBETE'],'size':130,'sub':['Archivos Sagrados']},None,None),
(122.0,'clip','AE',None,{'lower':('1959 · fotografías aéreas','un capitán turco, İlhan Durupınar')}),
(132.5,'card',{'lines':['FORMACIÓN','DE DURUPINAR'],'size':120,'sub':['una mancha con forma de barco al sur del Ararat']},'HECHO',None),
(137.1,'clip','TU',None,{'lower':('David Fasold','defendió el sitio en un libro')}),
(146.3,'card',{'lines':['1996'],'size':170,'sub':['Collins y Fasold: «no pudo ser el arca de Noé»']},'HECHO',None),
(158.9,'card',{'lines':['«ANCLAS»'],'size':150,'sub':['roca volcánica de la zona']},'HECHO',None),
(162.3,'card',{'lines':['NO ERA','UN BARCO'],'size':130,'sub':['lo firmó quien más lo había defendido']},'HECHO',None),
(166.2,'card',{'lines':['2026:','PERFORAR'],'size':140},None,None),
(173.0,'clip','ST',None,{'lower':("Univ. Sivas Cumhuriyet + Noah's Ark Scans",'dirigido por Andrew Jones')}),
(180.4,'clip','WO',None,{'lower':('Según Jones','sobre todo tierra · madera quemada a unos 9 m')}),
(193.3,'clip','LA',None,{'lower':('Carbono 14','un laboratorio de EE. UU. sin nombrar')}),
(201.0,'card',{'lines':['≈ 4.300 AÑOS'],'size':150,'sub':['lo que anunció el equipo']},'HIPÓTESIS',None),
(206.8,'card',{'lines':['¿ABETO?'],'size':160,'sub':['identificación provisional · laboratorio turco']},'HIPÓTESIS',None),
(208.9,'card',{'lines':['LAS GRIETAS'],'size':140},None,None),
(213.0,'card',{'lines':['1 · EL CARBONO 14','FECHA EL ÁRBOL'],'size':96,'sub':['no su uso: ¿barco, casa… u hoguera?']},'INTERPRETACIÓN',None),
(225.3,'card',{'lines':['2 · SIN ESTUDIO','REVISADO'],'size':110,'sub':['Newsweek: no ha podido verificarlo']},'HECHO',None),
(235.2,'card',{'lines':['FECHAS QUE','NO CUADRAN'],'size':110,'sub':['cada medio da una horquilla distinta']},'HECHO',None),
(239.4,'clip','ST',None,{'lower':('3 · ¿Abeto en la estepa?','según Wood Central, no crece ahí')}),
(247.3,'clip','FO',None,{'lower':('¿Llegó desde lejos?','nadie lo ha explicado')}),
(253.0,'card',{'lines':['¿MADERA DEL ARCA…','O DE OTRA HISTORIA?'],'size':100,'sub':['Déjamelo en los comentarios']},None,None),
(261.9,'card',{'lines':['YA PASÓ','ANTES'],'size':140},None,None),
(265.2,'clip','MT',None,{'lower':('1955 · Fernand Navarra','bajó del Ararat con madera')}),
(276.1,'card',{'lines':['SIGLO VIII d. C.'],'size':130,'sub':['lo que dio la mayoría de los laboratorios']},'HECHO',None),
(280.6,'clip','SH',None,{'lower':('2010 · un grupo de Hong Kong','«una estructura de 4.800 años»')}),
(288.1,'card',{'lines':['«UN MONTAJE»'],'size':140,'sub':['según el arqueólogo Randall Price']},'HECHO',None),
(296.4,'card',{'lines':['EL GRUPO','LO NEGÓ'],'size':130,'sub':['nunca se confirmó']},None,None),
(299.0,'card',{'lines':['¿Y AHORA?'],'size':150},None,None),
(300.6,'two',{'left':('LO QUE SABEMOS',['Ararat: una región, no un pico','Mesopotamia ya tenía un diluvio','los geólogos: formación natural']),'right':('SE AFIRMA',[]),'show_right':False},'HECHO',None),
(314.5,'two',{'left':('LO QUE SABEMOS',['Ararat: una región, no un pico','Mesopotamia ya tenía un diluvio','los geólogos: formación natural']),'right':('SE AFIRMA',['madera quemada de ≈ 4.300 años'])},'HECHO',None),
(320.8,'two',{'left':('SE AFIRMA',['madera quemada de ≈ 4.300 años']),'right':('LO QUE FALTA',['el informe completo','otros laboratorios','primavera de 2027'])},'HIPÓTESIS',None),
(333.2,'card',{'lines':['MADERA ANTIGUA: SÍ','EL ARCA: NO'],'size':100},'INTERPRETACIÓN',None),
(339.2,'card',{'lines':['LA SÁBANA SANTA'],'size':120,'sub':['cuando el carbono 14 se enfrentó a una reliquia · el vídeo, aquí']},None,None)]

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
