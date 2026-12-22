"""Montaje del 6 objetos sagrados (Archivos Sagrados). Estilo «archivo iluminado»."""
import sys, os, subprocess, json
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw
import frames as F

B = os.path.dirname(os.path.abspath(__file__))
OUT = f"{B}/segs"; os.makedirs(OUT, exist_ok=True); os.makedirs(f"{B}/ov", exist_ok=True)
DUR = 294.4
W, H = 1920, 1080

# (inicio, tipo, contenido, etiqueta, rótulo/overlay)
T = [
(0.0,'clip','BK',None,{'big':['¿ESCRITO','EN UNA NOCHE?']}),
(6.3,'card',{'lines':['LA BIBLIA','DEL DIABLO'],'size':140,'sub':['Codex Gigas · se le considera el mayor manuscrito medieval conservado']},'HECHO',None),
(13.5,'clip','FI',None,{'lower':('Una página entera','el diablo, de cuerpo entero')}),
(19.9,'clip','DO','TRADICIÓN',{'lower':('Según la leyenda','un monje, una noche… y un pacto')}),
(33.2,'card',{'lines':['BOHEMIA','1204–1230'],'size':140,'sub':['según la Biblioteca Nacional de Suecia, que lo guarda']},'HECHO',None),
(45.0,'card',{'lines':['1648'],'size':180,'sub':['botín de guerra sueco · en Estocolmo desde 1649']},'HECHO',None),
(57.8,'clip','BK',None,{'lower':('Una noche, no','pero el diablo sigue en su página')}),
(62.2,'card',{'lines':['6 OBJETOS SAGRADOS','IMPOSIBLES'],'size':110},None,None),
(68.0,'card',{'lines':['2 · LA LANZA'],'size':150,'sub':['que se llevaron de Viena en un tren especial']},None,None),
(71.6,'clip','VI','TRADICIÓN',{'lower':('Viena · tesoro imperial','la tradición la une a la lanza de Juan 19,34')}),
(81.9,'card',{'lines':['13 · 10 · 1938'],'size':140,'sub':['por orden de Hitler, a Núremberg en un tren custodiado por las SS']},'HECHO',None),
(92.0,'clip','TR',None,{'lower':('Núremberg','hasta el final de la guerra · después, de vuelta a Viena')}),
(99.6,'card',{'lines':['SIGLOS VII–VIII'],'size':140,'sub':['lo que dicen los análisis del metal que se citan']},'HECHO',None),
(108.7,'card',{'lines':['3 · EL BOTAFUMEIRO'],'size':120,'sub':['el incensario de más de 50 kilos que vuela']},None,None),
(113.2,'clip','SA',None,{'lower':('Catedral de Santiago','unos 1,5 m · más de 50 kg vacío')}),
(121.6,'clip','BE',None,{'lower':('Los tiraboleiros','un arco de decenas de metros de lado a lado del crucero')}),
(130.5,'card',{'lines':['+60 KM/H'],'size':170,'sub':['según las cifras que se suelen citar']},'HECHO',None),
(135.9,'clip','FI','TRADICIÓN',{'lower':('Se cuenta…','que alguna vez la cuerda cedió')}),
(146.5,'card',{'lines':['4 · LA ESPADA'],'size':150,'sub':['clavada en una roca desde hace más de 800 años']},None,None),
(150.5,'clip','TO',None,{'lower':('Montesiepi (Toscana)','cerca de Siena')}),
(158.4,'clip','SW','TRADICIÓN',{'lower':('Galgano Guidotti','según la leyenda, la roca dejó entrar la espada')}),
(173.1,'card',{'lines':['2001'],'size':180,'sub':['Luigi Garlaschelli: metal compatible con la época de la leyenda']},'HECHO',None),
(181.0,'card',{'lines':['1960'],'size':180,'sub':['intento de robo · hoy, fijada con cemento']},'HECHO',None),
(188.2,'card',{'lines':['5 · EL RELOJ'],'size':150,'sub':['cuyo creador, según la leyenda, fue cegado']},None,None),
(192.4,'clip','PR',None,{'lower':('Praga · 1410','los doce apóstoles y un esqueleto con campana')}),
(204.1,'clip','CL','TRADICIÓN',{'lower':('La leyenda (siglo XIX)','cegaron al maestro Hanuš')}),
(215.2,'clip','PQ','HECHO',{'lower':('La historia','Mikuláš de Kadaň, 1410 · Hanuš lo reformó después')}),
(226.6,'card',{'lines':['6 · EL PAPAMOSCAS'],'size':120,'sub':['el muñeco que abre la boca cada hora']},None,None),
(230.4,'clip','BU1',None,{'lower':('Catedral de Burgos','a unos 15 m de altura, en la nave')}),
(238.8,'card',{'lines':['12 CAMPANADAS'],'size':140,'sub':['a mediodía abre la boca doce veces · la figura actual es del s. XVIII']},'HECHO',None),
(254.2,'clip','BU2',None,{'lower':('Y en la misma catedral…','una cripta que nadie buscaba (2026)')}),
(263.4,'card',{'lines':['UN LIBRO · UNA LANZA','UN INCENSARIO · UNA ESPADA'],'size':84,'sub':['un reloj · un muñeco']},None,None),
(276.7,'card',{'lines':['LO QUE SE CUENTA','≠ LO QUE SE SABE'],'size':100},'INTERPRETACIÓN',None),
(282.0,'card',{'lines':['¿CUÁL ES MÁS','INCREÍBLE?'],'size':120,'sub':['Te leo en los comentarios']},None,None),
(286.0,'card',{'lines':['LA CRIPTA DE BURGOS'],'size':110,'sub':['lo que apareció bajo la catedral del Papamoscas · el vídeo, aquí']},None,None)]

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
