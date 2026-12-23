"""Motor 2.0 · compone el gancho: 3D + mapa + tipografía cinética + subtítulos + desenfoque de movimiento,
y saca la versión vertical con reencuadre que sigue el foco."""
import sys, os, json
sys.path.insert(0,'/tmp/claude-0/s/239389360154/scratchpad/motor2')
from fx import *
S='/tmp/claude-0/s/239389360154/scratchpad'; M=f'{S}/m3d'
mode=sys.argv[1]  # main | v1 | v3
c=json.load(open(f'{S}/shorts/cfg_obj.json'))[0]; t=c['words'].split()
WORDS=[(float(t[i].split('-')[0]),float(t[i].split('-')[1]),t[i+1]) for i in range(0,len(t),2)]
KEY=('diablo','monje','noche','biblia','manuscrito','leyenda','figura','medieval')
def subs(im,tt,y=H-150,size=64):
    cur=[w for w in WORDS if w[0]<=tt<w[1]+0.25]
    if not cur: return im
    s,e,w=cur[-1]
    band=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(band).rectangle((W/2-420,y-24,W/2+420,y+size+34),fill=(10,7,4,120)); im.alpha_composite(band.filter(ImageFilter.GaussianBlur(22)))
    d=ImageDraw.Draw(im); f=font(FT,size); W_=w.upper(); p=eout((tt-s)/0.12)
    col=AMBAR if any(k in w.lower() for k in KEY) else PERG
    sc=0.85+0.15*p; ff=font(FT,int(size*sc)); tw=d.textlength(W_,font=ff)
    d.text(((W-tw)/2+3,y+3),W_,font=ff,fill=(0,0,0,200)); d.text(((W-tw)/2,y),W_,font=ff,fill=col+(255,))
    return im
def kinetic(im,tt,items):
    """palabras que entran con golpe de escala y quedan escritas"""
    first=min(x[0] for x in items)
    if tt>=first:
        band=Image.new("RGBA",(W,H),(0,0,0,0)); ys=[x[2] for x in items]; hs=max(x[3] for x in items)
        ImageDraw.Draw(band).rectangle((0,min(ys)-40,W,max(ys)+hs+50),fill=(10,7,4,int(165*eout((tt-first)/0.3))))
        im.alpha_composite(band.filter(ImageFilter.GaussianBlur(28)))
    d=ImageDraw.Draw(im)
    for (t0,txt,y,size,col) in items:
        p=tt-t0
        if p<0: continue
        a=eout(p/0.18); sc=lerp(1.35,1.0,eout(p/0.25)); f=font(FT,int(size*sc)); tw=d.textlength(txt,font=f)
        d.text(((W-tw)/2+4,y+4),txt,font=f,fill=(0,0,0,int(170*a))); d.text(((W-tw)/2,y),txt,font=f,fill=col+(int(255*a),))
    return im
def recre(im,tt):  # rótulo «Recreación» fijo, abajo a la derecha
    f=font(FS,30,False); d=ImageDraw.Draw(im); s="RECREACIÓN 3D · páginas: foto real (Kungl. biblioteket)"
    tw=d.textlength(s,font=f); d.rectangle((W-tw-56,H-62,W-24,H-20),fill=(14,11,8,170)); d.text((W-tw-40,H-58),s,font=f,fill=PERG+(230,)); return im
mapa=OldMap(f'{S}/motor2/data/land50.geojson',places=[(15.6,49.9,"BOHEMIA","h. 1204–1230",0.05),(18.07,59.33,"ESTOCOLMO","desde 1649",0.72)],route=[(15.6,49.9),(18.07,59.33)])
FAST=[(0.4,2.0),(6.3,9.0),(12.4,13.6)]
def base(tt,k,prev,frdir):
    if mode=='main' and 9.0<=tt<12.4:
        return mapa.frame(tt,9.0,12.4,cam0=(0.47,0.56),cam1=(0.5,0.38),z=(1.9,1.55)),True
    a=to_np(Image.open(f'{frdir}/f{k:04d}.jpg'))
    if prev is not None and any(x<=tt<y for x,y in FAST): a=a*0.62+prev*0.38   # desenfoque de movimiento
    return a,False
DUR={'main':16.0,'v1':3.0,'v3':3.0}[mode]; frdir={'main':f'{M}/fr_main','v1':f'{M}/fr_v1','v3':f'{M}/fr_main'}[mode]
outH=f'{M}/out_{mode}_16x9_raw.mp4'; outV=f'{M}/out_{mode}_9x16_raw.mp4'
wH=Writer(outH); wV=Writer(outV.replace('.mp4','.tmp.mp4')) if mode=='main' else None
# para el vertical: Writer de 1080x1920
if wV:
    wV.p.stdin.close(); wV.p.wait()
    wV=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p",outV],stdin=subprocess.PIPE)
prev=None; fx_=0.5; fy_=0.5
for k in range(int(DUR*FPS)):
    tt=k/FPS; a,ismap=base(tt,k,prev,frdir); prev=a; a=burst(a,tt,0,0.6) if tt<0.7 else a; a=vig(a)
    im=to_im(a).convert("RGBA")
    if not ismap: im=recre(im,tt)
    if mode=='main' or mode=='v3':
        im=tag(im,"TRADICIÓN · SEGÚN LA LEYENDA",tt,0.9) if tt<4.3 else im
        im=kinetic(im,tt,[(2.62,"UN MONJE.",250,120,PERG),(3.62,"UNA SOLA NOCHE.",400,120,AMBAR)]) if 2.0<=tt<4.3 else im
        if 4.3<=tt<6.3: im=tag(im,"TRADICIÓN",tt,4.4)
        if 6.3<=tt<9.0: im=title(im,["LA BIBLIA","DEL DIABLO"],tt,6.75,size=150,sub="Codex Gigas")
        if ismap: im=tag(im,"HECHO · BIBLIOTECA NACIONAL DE SUECIA",tt,9.35)
        if tt>=12.4: im=tag(im,"HECHO · CODEX GIGAS",tt,12.6)
    if mode=='v1': im=tag(im,"TRADICIÓN · SEGÚN LA LEYENDA",tt,0.9)
    im=subs(im,tt,y=120 if ismap else H-150); wH.write(im)
    if wV:
        # reencuadre: foco = centroide de luz (luminancia^3), suavizado
        sm=np.asarray(to_im(a).convert("L").resize((192,108)),dtype=np.float32)/255.; w8=sm**3+1e-6
        cx=float((w8*np.arange(192)[None,:]).sum()/w8.sum()/192); cy=float((w8*np.arange(108)[:,None]).sum()/w8.sum()/108)
        if ismap: cx=0.55
        fx_=fx_*0.9+cx*0.1 if k else cx
        cw=int(H*9/16); x0=int(clamp(fx_*W-cw/2,0,W-cw))
        v=to_im(a).crop((x0,0,x0+cw,H)).resize((1080,1920),Image.LANCZOS).convert("RGBA")
        # rótulos y subtítulos propios del vertical
        dv=ImageDraw.Draw(v); 
        def tagv(txt,t0):
            p=tt-t0
            if p<0: return
            f=font(FT,40); tw=dv.textlength(txt,font=f); rv=eout(p/0.4)
            dv.rectangle((50,150,50+10,214),fill=ORO+(255,)); dv.rectangle((60,150,60+int((tw+50)*rv),214),fill=NEGRO+(225,))
            if rv>0.6: dv.text((84,160),txt,font=f,fill=PERG+(255,))
        if tt<4.3 and tt>=0.9: tagv("TRADICIÓN",0.9)
        if 4.3<=tt<6.3: tagv("TRADICIÓN",4.4)
        if ismap: tagv("HECHO",9.35)
        if tt>=12.4: tagv("HECHO",12.6)
        if not ismap:
            f=font(FS,32,False); s="RECREACIÓN 3D"; dv.text((60,1760),s,font=f,fill=PERG+(220,))
        cur=[w for w in WORDS if w[0]<=tt<w[1]+0.25]
        if cur:
            s_,e_,w_=cur[-1]; W_=w_.upper(); col=AMBAR if any(x in w_.lower() for x in KEY) else PERG
            f=font(FT,96); tw=dv.textlength(W_,font=f); dv.text(((1080-tw)/2+4,1324),W_,font=f,fill=(0,0,0,200)); dv.text(((1080-tw)/2,1320),W_,font=f,fill=col+(255,))
        if 6.3<=tt<9.0:
            p=tt-6.75
            if p>0:
                f=font(FT,110); al=int(255*eout(p/0.6))
                for i,ln in enumerate(["LA BIBLIA","DEL DIABLO"]):
                    tw=dv.textlength(ln,font=f); dv.text(((1080-tw)/2,560+i*130),ln,font=f,fill=PERG+(al,))
        wV.stdin.write(np.asarray(v.convert("RGB"),dtype=np.uint8).tobytes())
    if k%60==0: print(mode,round(tt,1),flush=True)
wH.close()
if wV: wV.stdin.close(); wV.wait()
print("ok")
