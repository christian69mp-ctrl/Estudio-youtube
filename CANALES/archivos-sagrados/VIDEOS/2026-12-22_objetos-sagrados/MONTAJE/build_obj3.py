"""Shorts de objetos v3 · FÓRMULA viral (D-ESTUDIO-038): objeto real con destello en el fotograma 0,
un solo mundo (0-3 cortes), cambio de encuadre cada ≤2,4 s, una palabra cada vez, cifras en pantalla
con etiqueta HECHO/TRADICIÓN, sin tarjeta numerada y sin voz nueva."""
import sys, os, json, subprocess, ast
D=os.path.dirname(os.path.abspath(__file__)); O=os.path.abspath(f"{D}/../objetos"); WM=os.path.abspath(f"{D}/../wm")
sys.argv=[sys.argv[0], O]+sys.argv[1:]
sys.path.insert(0,O); sys.path.insert(0,D)
import frames as F
from PIL import Image, ImageDraw, ImageOps, ImageEnhance
from build_obj_parse import parse, ts
SRC=f"{D}/src/objetos_src.mp4"
GRADE="eq=brightness=-0.04:saturation=0.85:contrast=1.06,colorbalance=rs=0.08:gs=0.02:bs=-0.08:rm=0.06:bm=-0.06,vignette=PI/5"
T=[n for n in ast.parse(open(f"{O}/render.py").read()).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='T']
T=ast.literal_eval(T[0].value)
PH={'devil':'devil.jpg','lance1':'I09_524_Reichskreuz_und_Heilige_Lanze.jpg','lance2':'Holy_Lance.jpg',
    'bota':'px_bota.jpg',
    'galgano':'San_Galgano_Spada_nella_roccia.JPG','clock':'px_clock2.jpg'}
FALL={'devil':'BK','lance1':'VI','lance2':'VI','bota':'SA','galgano':'SW','clock':'PR'}
PLAN={'obj_short_01':[('devil',.45),('DO',.30),('devil',.25)],
      'obj_short_02':[('lance1',.45),('TR',.25),('lance2',.30)],
      'obj_short_03':[('bota',.55),('SA',.15),('bota',.30)],
      'obj_short_04':[('galgano',.60),('TO',.20),('galgano',.20)],
      'obj_short_05':[('clock',.40),('PR',.40),('clock',.20)],
      'obj_short_06':[('BU2',.50),('BU1',.50)]}
FOCUS={'devil':(.62,.5,.5),'galgano':(.39,.73,1.0),'bota':(.66,.41,.5),'clock':(.55,.45,.5)}
CROPS=[(1.00,1.12,.5,.5),(1.30,1.40,.35,.45),(1.25,1.35,.65,.55),(1.45,1.55,.5,.35),(1.15,1.25,.4,.6),(1.35,1.45,.6,.4)]
def ok_photo(k):
    p=f"{WM}/{PH[k]}"
    try: Image.open(p).verify(); return p
    except Exception: return None
def run(c):
    r=subprocess.run(c,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-1500:]); raise SystemExit(1)
def chunks_for(W,total):
    starts=[0.0]; cs=0.0
    for k,(s,e,w) in enumerate(W):
        if k==0: continue
        if (W[k-1][2][-1] in '.,?!…:;' and s-cs>=0.8) or (W[k][1]-cs>2.4 and s-cs>=0.6):
            starts.append(s); cs=s
    b=starts+[total]; out=[]
    for x,y in zip(b,b[1:]):
        n=max(1,int((y-x)/2.4+0.999))
        out+=[(x+(y-x)*i/n, x+(y-x)*(i+1)/n) for i in range(n)]
    return out
def t_entry(t):
    e=None
    for x in T:
        if x[0]<=t+1e-6: e=x
    return e
def overlay(path, src_t, is_broll):
    im=Image.new("RGBA",(1920,1080),(0,0,0,0)); d=ImageDraw.Draw(im,"RGBA")
    e=t_entry(src_t); tags=[]
    if e and e[1]=='card':
        lines=e[2]['lines']
        if not (lines[0][:1].isdigit() and '·' in lines[0] and len(lines)==1 and not lines[0].replace('·','').replace(' ','').isdigit()) and 'OBJETOS' not in lines[0]:
            d.rectangle((0,330,1920,750),fill=(14,11,8,150))
            F.centrado(d,lines,None,150 if len(lines)==1 else 110,F.PERG)
            if e[3]: tags.append(e[3])
    elif e and e[3] in ('TRADICIÓN','HECHO'): tags.append(e[3])
    if is_broll: tags.append('IMAGEN DE RECURSO')
    F.etiqueta(ImageDraw.Draw(im,"RGBA")," · ".join(tags) if tags else None)
    im.save(path)
def graded_photo(p,out,cent=.5):
    im=Image.open(p).convert("RGB"); im=ImageOps.fit(im,(3200,1800),Image.LANCZOS,centering=(.5,cent))
    im=ImageEnhance.Contrast(im).enhance(1.08); im=ImageEnhance.Brightness(im).enhance(0.9)
    im=Image.blend(im,Image.new("RGB",im.size,(40,25,8)),0.12); im.save(out,quality=92)
def build(c):
    name=c['name'].split('/')[-1]; base='_'.join(name.split('_')[:3])
    a,b=c['segs'][0]; total=b-a
    W=[(s-a,e-a,w) for s,e,w in parse(c['words']) if a-0.02<=s<b]
    ch=chunks_for(W,total); tmp=f"{D}/tmp3_{name}"; os.makedirs(tmp,exist_ok=True)
    # reparte los planos del mundo
    plan=PLAN[base]; seq=[]; acc=0
    for i,(src,fr) in enumerate(plan):
        n=round(len(ch)*fr) if i<len(plan)-1 else len(ch)-len(seq)
        seq+=[src]*n
    seq=(seq+[plan[-1][0]]*len(ch))[:len(ch)]
    lst=[]
    for k,((t0,t1),src) in enumerate(zip(ch,seq)):
        d=round(t1-t0,3); n=max(1,int(round(d*30))); out=f"{tmp}/c{k:03d}.mp4"; lst.append(out)
        z0,z1,cx,cy=CROPS[k%len(CROPS)]
        if src in FOCUS:
            fx,fy,_=FOCUS[src]
            FC=[(1.0,1.12,.5,.5),(1.7,1.85,fx,fy),(1.3,1.4,fx-.05,fy),(2.1,2.25,fx,fy-.03),(1.2,1.3,.5,.45),(1.9,2.0,fx+.03,fy+.03)]
            z0,z1,cx,cy=FC[k%len(FC)] if k else (1.15,1.35,(fx+.5)/2,(fy+.5)/2)
        if k%2: z0,z1=z1,z0
        ov=f"{tmp}/ov{k:03d}.png"
        burst=",format=gbrp,split[p][q];[q]gblur=sigma=40,eq=brightness=0.25:saturation=1.3[g];[p][g]blend=all_expr='min(255,A+B*0.9*max(0,1-T/0.9))',format=yuv420p" if k==0 else ""
        photo=ok_photo(src) if src in PH else None
        if src in PH and not photo: src=FALL[src]
        if photo:
            overlay(ov,a+t0,False)
            gp=f"{tmp}/ph_{os.path.basename(photo)}.jpg"
            if not os.path.exists(gp): graded_photo(photo,gp,FOCUS.get(src,(0,0,.5))[2])
            zf=f"{z0}+({z1}-{z0})*on/{n}"
            vf=(f"[0:v]zoompan=z='{zf}':x='iw*{cx}-iw/zoom/2':y='ih*{cy}-ih/zoom/2':d={n}:s=1920x1080:fps=30,vignette=PI/5{burst}[v];"
                f"[v][1:v]overlay=0:0,setsar=1,format=yuv420p")
            run(["ffmpeg","-y","-v","error","-loop","1","-i",gp,"-loop","1","-i",ov,"-filter_complex",vf,"-frames:v",str(n),"-c:v","libx264","-preset","veryfast","-crf","18",out])
        else:
            overlay(ov,a+t0,True)
            f=f"{O}/broll/{src}.mp4"
            L=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
            off=(k*2.9)%max(0.1,L-d-0.3); z=(z0+z1)/2
            vf=(f"[0:v]crop=iw/{z}:ih/{z}:(iw-iw/{z})*{cx}:(ih-ih/{z})*{cy},scale=1920:1080,fps=30,{GRADE},setpts=PTS-STARTPTS{burst}[v];"
                f"[v][1:v]overlay=0:0,trim=duration={d},setsar=1,format=yuv420p")
            run(["ffmpeg","-y","-v","error","-ss",f"{off:.2f}","-stream_loop","-1","-i",f,"-loop","1","-i",ov,"-filter_complex",vf,"-t",str(d),"-an","-c:v","libx264","-preset","veryfast","-crf","18",out])
    open(f"{tmp}/l.txt","w").write("".join(f"file '{p}'\n" for p in lst))
    fg=f"{tmp}/fg.mp4"; run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",f"{tmp}/l.txt","-c","copy",fg])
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
        if end-s>0.9 and e+0.15<end: end=max(e+0.15,s+0.3)
        st="Key" if any(kw in w.lower() for kw in c['kw']) else "Sub"
        ass.append(f"Dialogue: 1,{ts(s)},{ts(end)},{st},,0,0,0,,{{\\fad(40,0)}}{w.upper()}")
    ass.append(f"Dialogue: 2,{ts(max(0,total-2.8))},{ts(total)},End,,0,0,0,,{c['end']}")
    assf=f"{tmp}/s.ass"; open(assf,"w").write("\n".join(ass))
    fc=(f"[0:v]split[c1][c2];[c1]scale=3414:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.25[bg];[c2]scale=1080:608[fg];"
        f"[bg][fg]overlay=0:(H-h)/2-40,fps=30,eq=contrast=1.06,ass={assf}[outv];[1:a]loudnorm=I=-14:TP=-1.5:LRA=11[outa]")
    outp=f"{D}/{c['name']}.mp4"
    run(["ffmpeg","-y","-v","error","-i",fg,"-ss",str(a),"-t",str(total),"-i",SRC,"-filter_complex",fc,"-map","[outv]","-map","[outa]","-t",str(total),
         "-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",outp])
    cuts=sum(1 for i in range(1,len(seq)) if seq[i]!=seq[i-1])
    print(name, round(total,2), "encuadres:",len(ch),"max",round(max(y-x for x,y in ch),2),"cortes de mundo:",cuts, "fuentes:",sorted(set(seq)), flush=True)
cfg=json.load(open(f"{D}/cfg_obj.json")); only=sys.argv[2:]
for c in cfg:
    if not only or any(o in c['name'] for o in only): build(c)
