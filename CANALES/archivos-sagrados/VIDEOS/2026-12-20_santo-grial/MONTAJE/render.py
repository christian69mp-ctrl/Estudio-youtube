"""Montaje del Santo Grial (Archivos Sagrados). Estilo «archivo iluminado»."""
import sys, os, subprocess, json
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw
import frames as F

B = os.path.dirname(os.path.abspath(__file__))
OUT = f"{B}/segs"; os.makedirs(OUT, exist_ok=True); os.makedirs(f"{B}/ov", exist_ok=True)
DUR = 336.3
W, H = 1920, 1080

# (inicio, tipo, contenido, etiqueta, rótulo/overlay)
T = [
(0.0,'clip','CU',None,{'big':['NO HAY UN GRIAL','HAY DOS']}),
(3.0,'card',{'lines':['VALENCIA','VS. LEÓN'],'size':140},None,None),
(11.1,'clip','LE',None,{'lower':('León, 2014','un libro dice que la copa de Cristo está allí')}),
(20.3,'card',{'lines':['+ 550.000'],'size':160,'sub':['visitantes en el último año jubilar de Valencia (cifra del arzobispado)']},'HECHO',None),
(26.7,'card',{'lines':['¿CUÁL DE LAS DOS?','¿O NINGUNA?'],'size':110},None,None),
(31.5,'clip','LS',None,{'lower':('La Última Cena','Mateo, Marcos y Lucas: una copa… sin describir')}),
(46.5,'card',{'lines':['«GRIAL»'],'size':170,'sub':['novelas de caballerías, siglo XII · Robert de Boron']},'HECHO',None),
(57.0,'card',{'lines':['¿DE DÓNDE SALE','LA COPA DE VALENCIA?'],'size':100},None,None),
(61.6,'clip','SU','TRADICIÓN',{'lower':('Jerusalén → Roma','los primeros papas')}),
(71.4,'clip','PI','TRADICIÓN',{'lower':('San Lorenzo, siglo III','la habría enviado a Huesca')}),
(77.9,'clip','AI','TRADICIÓN',{'lower':('Por el Pirineo','hasta San Juan de la Peña')}),
(81.5,'card',{'lines':['TRADICIÓN','NO DOCUMENTO'],'size':130},'INTERPRETACIÓN',None),
(88.4,'card',{'lines':['1399'],'size':180,'sub':['acta notarial · Archivo de la Corona de Aragón']},'HECHO',None),
(101.4,'clip','PR',None,{'lower':('Alfonso el Magnánimo','sus reliquias, a Valencia')}),
(105.8,'card',{'lines':['1437'],'size':180,'sub':['a la catedral, como garantía de un préstamo']},'HECHO',None),
(114.2,'clip','CU',None,{'lower':('Un cuenco de piedra rojiza','unos 9 cm · pie y asas de oro medievales')}),
(123.9,'card',{'lines':['S. II a. C. – S. I d. C.'],'size':110,'sub':['taller de Oriente: la época de Jesús']},'HECHO',None),
(128.8,'card',{'lines':['DE LA ÉPOCA…','NO PROBADO QUE SEA LA'],'size':100},'INTERPRETACIÓN',None),
(135.0,'clip','CA',None,{'lower':('Juan Pablo II, 1982 · Benedicto XVI, 2006','misas con el cáliz de Valencia')}),
(147.3,'card',{'lines':['AÑO JUBILAR'],'size':140,'sub':['cada cinco años · el último terminó el 29/10/2026']},'HECHO',None),
(153.1,'card',{'lines':['¿LA COPA','EQUIVOCADA?'],'size':130},None,None),
(159.6,'clip','KN',None,{'lower':('León · el cáliz de doña Urraca','dos cuencos de ónice · oro y perlas del siglo XI')}),
(172.9,'card',{'lines':['«LOS REYES','DEL GRIAL»'],'size':130,'sub':['Margarita Torres y José Miguel Ortega, 2014']},'HECHO',None),
(186.7,'clip','CA2','HIPÓTESIS',{'lower':('Egipto → Denia → León','según su lectura de unos pergaminos árabes')}),
(195.5,'card',{'lines':['LA MUESCA'],'size':160,'sub':['2010: a la copa le falta una esquirla']},'HECHO',None),
(210.6,'card',{'lines':['SE COMPLICA'],'size':150},None,None),
(213.6,'clip','PA','HECHO',{'lower':('Gustavo Turienzo, el traductor','el texto no dice que llegara a León')}),
(223.4,'clip','EG','HECHO',{'lower':('Luis Molina (CSIC)','un poema a un califa de Córdoba, casi un siglo antes')}),
(233.7,'card',{'lines':['NUNCA SE DIJO'],'size':130,'sub':['ni reyes ni clérigos de San Isidoro lo llamaron «el de la Cena» · García Sanjuán']},'HECHO',None),
(241.3,'card',{'lines':['UNA MUESCA','NO ES UN ORIGEN'],'size':120},'INTERPRETACIÓN',None),
(246.1,'card',{'lines':['¿GANA VALENCIA?'],'size':130},None,None),
(249.2,'card',{'lines':['1322'],'size':180,'sub':['Jaime II pide al sultán de Egipto el cáliz de la Cena']},'HECHO',None),
(262.2,'clip','CA2','HIPÓTESIS',{'lower':('Martín Lloris y Gómez-Ferrer','¿la copa de Valencia llegó desde Egipto?')}),
(269.8,'card',{'lines':['LAS DOS MIRAN','A EGIPTO'],'size':130},'INTERPRETACIÓN',None),
(273.5,'clip','CH',None,{'lower':('Ana Mafé · Manuel Zarzo','Valencia, la candidata más verosímil')}),
(286.6,'card',{'lines':['VOLVAMOS A','LA PREGUNTA'],'size':120},None,None),
(288.2,'two',{'left':('HISTORIA',['Valencia: vaso de la época de Jesús','documentado desde 1399','León: cuencos antiguos, oro del s. XI']),'right':('TRADICIÓN',[]),'show_right':False},'HECHO',None),
(301.7,'two',{'left':('HISTORIA',['Valencia: vaso de la época de Jesús','documentado desde 1399','León: cuencos antiguos, oro del s. XI']),'right':('TRADICIÓN',['que estuviera en la Última Cena'])},'HECHO',None),
(306.2,'clip','PG',None,{'lower':('Para el creyente','se reza por lo que representa')}),
(315.9,'card',{'lines':['¿VALENCIA','O LEÓN?'],'size':140,'sub':['Te leo en los comentarios']},None,None),
(320.8,'card',{'lines':['LA SÁBANA SANTA'],'size':120,'sub':['la ciencia ante otra reliquia de la Pasión · el vídeo, aquí']},None,None)]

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
