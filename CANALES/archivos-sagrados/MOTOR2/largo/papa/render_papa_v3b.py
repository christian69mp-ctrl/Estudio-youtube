"""Montaje del diario del papa Francisco (Archivos Sagrados). Estilo «archivo iluminado»."""
import sys, os, subprocess, json
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw
import frames as F

B = os.path.dirname(os.path.abspath(__file__))
OUT = f"{B}/segs"; os.makedirs(OUT, exist_ok=True); os.makedirs(f"{B}/ov", exist_ok=True)
DUR = 297.5
W, H = 1920, 1080

# (inicio, tipo, contenido, etiqueta, rótulo/overlay)
T = [
(0.0,'clip','FI',None,{'big':['ESCRIBIÓ QUE VIO','AL DIABLO 3 VECES']}),
(5.5,'clip','N1',None,{'lower':('Escrito a mano','una agenda negra · 1992–2024')}),
(16.0,'card',{'lines':['24 · 11 · 2026'],'size':140,'sub':['El diario íntimo del papa Francisco','5 idiomas · 94 países']},'HECHO',None),
(25.2,'card',{'lines':['¿QUÉ DICE','DE VERDAD?'],'size':130},None,None),
(31.8,'card',{'lines':['22 × 15 cm'],'size':150,'sub':['una agenda con tapas de plástico negro']},'HECHO',None),
(39.0,'clip','BA','HECHO',{'lower':('Buenos Aires · 20/12/1992','primera anotación · la última, 18/08/2024')}),
(52.7,'clip','V1',None,{'lower':('Marzo de 2013 · al Vaticano','86 páginas antes de ser papa · 55 después')}),
(64.8,'card',{'lines':['¿QUÉ HABÍA','DENTRO?'],'size':130},None,None),
(69.9,'card',{'lines':['¿CÓMO SE','PUBLICÓ?'],'size':130},None,None),
(73.0,'card',{'lines':['CARDENAL','VÍCTOR MANUEL FERNÁNDEZ'],'size':96,'sub':['prefecto del Dicasterio para la Doctrina de la Fe']},'HECHO',None),
(85.3,'card',{'lines':['«SI SIRVE','PARA EDIFICAR»'],'size':120,'sub':['según el cardenal Fernández']},'HECHO',None),
(89.5,'card',{'lines':['LEÓN XIV'],'size':150,'sub':['le entregó el cuaderno · según el cardenal Fernández']},'HECHO',None),
(97.3,'card',{'lines':['NO ES EL','DIARIO COMPLETO'],'size':120},'HECHO',None),
(107.3,'card',{'lines':['FUERA DEL LIBRO'],'size':110,'sub':['lo escrito en clave · lo que nombra a personas vivas']},'HECHO',None),
(113.7,'card',{'lines':['LO QUE ALGUIEN','DECIDIÓ QUE LEYÉRAMOS'],'size':100},'INTERPRETACIÓN',None),
(117.6,'clip','CA',None,None),
(120.9,'clip','SP',None,{'lower':('El otro Francisco','el que no salía en la plaza de San Pedro')}),
(126.1,'card',{'lines':['«MEJOR MORIRSE','Y DEJAR DE HACER DAÑO»'],'size':96,'sub':['finales de los 90 · arzobispo de Buenos Aires']},'HECHO',None),
(136.2,'clip','PE','HECHO',{'lower':('2022','«el orgulloso, autosuficiente, cínico y autoengañado Jorge»')}),
(150.9,'card',{'lines':['LAS PÁGINAS','DEL DIABLO'],'size':130},None,None),
(155.7,'card',{'lines':['3 VECES'],'size':170,'sub':['2 como arzobispo · 1 como papa · según el libro']},'HECHO',None),
(163.0,'clip','WI',None,{'lower':('1 · Desde un coche','según la prensa que ha leído el libro')}),
(166.8,'clip','DO','HECHO',{'lower':('2 · Una capilla carmelita','«ojos llameantes… como destellos de fuego»')}),
(176.4,'card',{'lines':['3 · 2018'],'size':160,'sub':['la más inquietante']},None,None),
(179.9,'clip','ST','HECHO',{'lower':('Chile · 15–18 de enero de 2018','preguntas por el obispo Juan Barros')}),
(190.5,'card',{'lines':['«LA PODEROSA RONQUERA','DE SU VOZ»'],'size':96,'sub':['en una reunión, de vuelta en Roma']},'HECHO',None),
(198.2,'clip','FI','HECHO',{'lower':('«La entrada del infierno»','también en el diario')}),
(202.8,'clip','RO',None,{'lower':('Junio de 2018 · según EFE','las «puertas del infierno» · el rosario')}),
(212.3,'clip','PR','HECHO',{'lower':('La última entrada','una oración a la Virgen pidiendo protección')}),
(220.7,'card',{'lines':['LO QUE SABEMOS','Y LO QUE NO'],'size':120},None,None),
(223.5,'two',{'left':('LO QUE SABEMOS',['el libro existe (24/11/2026)','lo editó el cardenal Fernández']),'right':('LO QUE NO',[]),'show_right':False},'HECHO',None),
(232.2,'two',{'left':('LO QUE SABEMOS',['el libro existe (24/11/2026)','lo editó el cardenal Fernández','Francisco escribió que lo vio']),'right':('LO QUE NO',[]),'show_right':False},'HECHO',None),
(237.6,'two',{'left':('LO QUE SABEMOS',['el libro existe (24/11/2026)','lo editó el cardenal Fernández','Francisco escribió que lo vio']),'right':('LO QUE NO',['qué vio exactamente','un diario no es una prueba'])},'HECHO',None),
(247.7,'clip','CA',None,{'lower':('Obispos de Etiopía','prudencia al interpretar · según ACI África')}),
(257.9,'clip','BK',None,{'lower':('Las críticas','«fragmentos sueltos» y comentarios del cardenal')}),
(268.4,'clip','PG',None,{'lower':('Un papa que creíamos conocer','dudaba de sí mismo · rezaba contra el mal')}),
(283.2,'card',{'lines':['¿PRESENCIA REAL…','O SUS CRISIS?'],'size':110,'sub':['Te leo en los comentarios']},None,None),
(289.4,'card',{'lines':['UNA SOLA PALABRA'],'size':120,'sub':['Judas: ¿héroe o demonio? · el vídeo, aquí al lado']},None,None)]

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
