"""Shorts de objetos v2: subtítulo de UNA palabra y cambio de imagen ≤2,5 s."""
import sys, os, json, subprocess
D=os.path.dirname(os.path.abspath(__file__)); O=f"{D}/../objetos"
sys.argv=[sys.argv[0], O]+sys.argv[1:]
sys.path.insert(0,O)
import frames as F
from PIL import Image, ImageDraw
SRC=f"{D}/src/objetos_src.mp4"
GRADE="eq=brightness=-0.06:saturation=0.8:contrast=1.05,colorbalance=rs=0.08:gs=0.02:bs=-0.08:rm=0.06:bm=-0.06,vignette=PI/4"
POOL={'obj_short_01':['BK','FI','DO'],'obj_short_02':['VI','TR'],'obj_short_03':['SA','BE'],
      'obj_short_04':['TO','SW'],'obj_short_05':['PR','CL','PQ'],'obj_short_06':['BU1','BU2']}
BLEN={}
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
lab=f"{O}/ov/label_recurso.png"
im=Image.new("RGBA",(1920,1080),(0,0,0,0)); F.etiqueta(ImageDraw.Draw(im,"RGBA"),"IMAGEN DE RECURSO"); im.save(lab)
def run(c):
    r=subprocess.run(c,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-1500:]); raise SystemExit(1)
from build_obj_parse import parse, ts
def chunks_for(W,total):
    starts=[0.0]; cs=0.0
    for k,(s,e,w) in enumerate(W):
        if k==0: continue
        prev=W[k-1][2]
        if (prev[-1] in '.,?!…:;' and s-cs>=0.8) or (W[k][1]-cs>2.4 and s-cs>=0.6):
            starts.append(s); cs=s
    bounds=starts+[total]; out=[]
    for a,b in zip(bounds,bounds[1:]):
        n=max(1,int((b-a)/2.4+0.999))
        for i in range(n): out.append((a+(b-a)*i/n, a+(b-a)*(i+1)/n))
    return out
def build(c):
    name=c['name'].split('/')[-1]; base='_'.join(name.split('_')[:3])
    a,b=c['segs'][0]; total=b-a
    W=[(s-a,e-a,w) for s,e,w in parse(c['words']) if a-0.02<=s<b]
    ch=chunks_for(W,total); pool=POOL[base]
    tmp=f"{D}/tmp_{name}"; os.makedirs(tmp,exist_ok=True); lst=[]
    zooms=[(1.0,0.5,0.5),(1.3,0.3,0.4),(1.25,0.7,0.6),(1.4,0.5,0.3)]
    for k,(t0,t1) in enumerate(ch):
        d=round(t1-t0,3); out=f"{tmp}/c{k:03d}.mp4"; lst.append(out)
        if k%2==0:
            run(["ffmpeg","-y","-v","error","-ss",str(a+t0),"-i",SRC,"-t",str(d),"-an","-vf","fps=30,setsar=1,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","18",out])
        else:
            key=pool[(k//2)%len(pool)]; f=f"{O}/broll/{key}.mp4"
            L=BLEN.setdefault(key,dur(f)); off=((k*3.7)%max(0.1,L-d-0.2))
            z,x,y=zooms[(k//2)%len(zooms)]
            cw=f"iw/{z}"; chh=f"ih/{z}"
            vf=f"[0:v]crop={cw}:{chh}:(iw-iw/{z})*{x}:(ih-ih/{z})*{y},scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,{GRADE},setpts=PTS-STARTPTS[v];[v][1:v]overlay=0:0,trim=duration={d},setsar=1,format=yuv420p"
            run(["ffmpeg","-y","-v","error","-ss",f"{off:.2f}","-stream_loop","-1","-i",f,"-loop","1","-i",lab,"-filter_complex",vf,"-t",str(d),"-an","-c:v","libx264","-preset","veryfast","-crf","18",out])
    open(f"{tmp}/l.txt","w").write("".join(f"file '{p}'\n" for p in lst))
    fg=f"{tmp}/fg.mp4"
    run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",f"{tmp}/l.txt","-c","copy",fg])
    # subtítulos: una palabra cada vez
    ass=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","",
    "[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    "Style: Sub,DejaVu Sans,96,&H00C0DCE9,&H00C0DCE9,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,7,2,2,60,60,400,1",
    "Style: Key,DejaVu Sans,104,&H003DA3E8,&H003DA3E8,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,7,2,2,60,60,400,1",
    "Style: Hook,DejaVu Serif,118,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64080B0E,1,0,0,0,100,100,0,0,3,18,0,8,50,50,170,1",
    "Style: Hook2,DejaVu Serif,74,&H003DA3E8,&H003DA3E8,&H00000000,&H64080B0E,1,0,0,0,100,100,0,0,3,14,0,8,60,60,410,1",
    "Style: End,DejaVu Serif,70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64080B0E,1,0,0,0,100,100,0,0,3,14,0,8,60,60,300,1",
    "","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    ass.append(f"Dialogue: 2,{ts(0)},{ts(2.8)},Hook,,0,0,0,,{c['hook1']}")
    ass.append(f"Dialogue: 2,{ts(0)},{ts(2.8)},Hook2,,0,0,0,,{c['hook2']}")
    for j,(s,e,w) in enumerate(W):
        end=W[j+1][0] if j+1<len(W) else min(e+0.3,total)
        if end-s>0.9: end=max(e+0.15,s+0.3) if e+0.15<end else end
        st="Key" if any(kw in w.lower() for kw in c['kw']) else "Sub"
        ass.append(f"Dialogue: 1,{ts(s)},{ts(end)},{st},,0,0,0,,{{\\fad(40,0)}}{w.upper()}")
    ass.append(f"Dialogue: 2,{ts(max(0,total-2.8))},{ts(total)},End,,0,0,0,,{c['end']}")
    assf=f"{tmp}/s.ass"; open(assf,"w").write("\n".join(ass))
    fc=(f"[0:v]split[c1][c2];[c1]scale=3414:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.25[bg];[c2]scale=1080:608[fg];"
        f"[bg][fg]overlay=0:(H-h)/2-40,fps=30,eq=contrast=1.06,ass={assf}[outv];[1:a]loudnorm=I=-14:TP=-1.5:LRA=11[outa]")
    outp=f"{D}/{c['name']}.mp4"
    run(["ffmpeg","-y","-v","error","-i",fg,"-ss",str(a),"-t",str(total),"-i",SRC,"-filter_complex",fc,"-map","[outv]","-map","[outa]","-t",str(total),
         "-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",outp])
    mx=max(t1-t0 for t0,t1 in ch)
    print(name, round(total,2), "planos:",len(ch),"max",round(mx,2), flush=True)
cfg=json.load(open(f"{D}/cfg_obj.json"))
only=sys.argv[2:]
for c in cfg:
    if not only or any(o in c['name'] for o in only): build(c)
