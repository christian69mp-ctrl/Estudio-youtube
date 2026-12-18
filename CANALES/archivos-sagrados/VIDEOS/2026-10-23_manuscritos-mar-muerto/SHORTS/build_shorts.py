import sys, subprocess, json
D=sys.argv[1]
def parse(words):
    toks=words.split(); out=[]; i=0
    while i<len(toks):
        t=toks[i]; w=toks[i+1]; i+=2
        if '-' in t[1:]:
            a,b=t.split('-'); out.append([float(a),float(b),w])
        else: out.append([float(t),None,w])
    for k in range(len(out)):
        if out[k][1] is None: out[k][1]=out[k+1][0] if k+1<len(out) else out[k][0]+0.5
    return out
def ts(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
def build(name, src, segs, words, hook1, hook2, endtxt, keywords):
    # map source times -> output times
    W=[]; off=0.0
    for a,b in segs:
        for s,e,w in words:
            if s>=a-0.02 and s<b: W.append((s-a+off, min(e,b)-a+off, w))
        off+=b-a
    dur=off
    # chunks of up to 3 words, break at punctuation
    chunks=[]; cur=[]
    for x in W:
        cur.append(x)
        if len(cur)==3 or x[2][-1] in '.,?!': chunks.append(cur); cur=[]
    if cur: chunks.append(cur)
    ass=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","",
    "[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    "Style: Sub,DejaVu Sans,74,&H00C0DCE9,&H00C0DCE9,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,6,2,2,60,60,400,1",
    "Style: Hook,DejaVu Serif,118,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64080B0E,1,0,0,0,100,100,0,0,3,18,0,8,50,50,170,1",
    "Style: Hook2,DejaVu Serif,74,&H003DA3E8,&H003DA3E8,&H00000000,&H64080B0E,1,0,0,0,100,100,0,0,3,14,0,8,60,60,410,1",
    "Style: End,DejaVu Serif,70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64080B0E,1,0,0,0,100,100,0,0,3,14,0,8,60,60,300,1",
    "","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    ass.append(f"Dialogue: 2,{ts(0)},{ts(2.8)},Hook,,0,0,0,,{hook1}")
    ass.append(f"Dialogue: 2,{ts(0)},{ts(2.8)},Hook2,,0,0,0,,{hook2}")
    for ci,c in enumerate(chunks):
        nxt = chunks[ci+1][0][0] if ci+1<len(chunks) else dur
        for j,(s,e,w) in enumerate(c):
            end = c[j+1][0] if j+1<len(c) else min(e+0.15, nxt)
            parts=[]
            for k,(s2,e2,w2) in enumerate(c):
                ww=w2.upper()
                key=any(kw in w2.lower() for kw in keywords)
                if k==j: parts.append("{\\c&H003DA3E8&\\fscx108\\fscy108}"+ww+"{\\r}")
                elif key: parts.append("{\\c&H003DA3E8&}"+ww+"{\\r}")
                else: parts.append(ww)
            ass.append(f"Dialogue: 1,{ts(s)},{ts(end)},Sub,,0,0,0,,{' '.join(parts)}")
    ass.append(f"Dialogue: 2,{ts(max(0,dur-2.8))},{ts(dur)},End,,0,0,0,,{endtxt}")
    open(f"{D}/{name}.ass","w").write("\n".join(ass))
    # ffmpeg: concat segments, crop 9:16 with slow zoom, subs
    fc=[]; n=len(segs)
    for i,(a,b) in enumerate(segs):
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}]")
    fc.append("".join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[cv][ca]")
    fc.append(f"[cv]split[c1][c2];[c1]scale=3414:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.25[bg];[c2]scale=1240:-2,crop=1080:ih,zoompan=z='min(1+0.0005*on,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x698:fps=30[fg];[bg][fg]overlay=0:(H-h)/2-40,fps=30,eq=contrast=1.06,ass={D}/{name}.ass[outv]")
    fc.append("[ca]loudnorm=I=-14:TP=-1.5:LRA=11[outa]")
    cmd=["ffmpeg","-y","-v","error","-i",f"{D}/src/{src}","-filter_complex",";".join(fc),"-map","[outv]","-map","[outa]","-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",f"{D}/{name}.mp4"]
    subprocess.run(cmd,check=True)
    print(name, round(dur,2))
cfg=json.load(open(f"{D}/cfg.json"))
for c in cfg: build(c['name'],c['src'],c['segs'],parse(c['words']),c['hook1'],c['hook2'],c['end'],c['kw'])
