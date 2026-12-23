"""Motor 2 de Archivos Sagrados: efectos por código, 0 créditos.
parallax 2.5D · luz volumétrica y polvo · mapa antiguo con ruta · pergamino que se escribe · etiquetas animadas."""
import math, json, random, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageOps
W, H, FPS = 1920, 1080, 30
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts')
FT, FS = f"{FONTS}/Cinzel.ttf", f"{FONTS}/CormorantGaramond.ttf"
PERG=(233,220,192); ORO=(201,162,91); AMBAR=(232,163,61); NEGRO=(14,11,8); TINTA=(58,34,14)
_fc={}
def font(p,s,bold=True):
    k=(p,s,bold)
    if k not in _fc:
        f=ImageFont.truetype(p,s)
        try: f.set_variation_by_name("Bold" if bold else "Regular")
        except Exception: pass
        _fc[k]=f
    return _fc[k]
def clamp(x,a=0.,b=1.): return max(a,min(b,x))
def smooth(x): x=clamp(x); return x*x*(3-2*x)
def eout(x): x=clamp(x); return 1-(1-x)**3
def lerp(a,b,u): return a+(b-a)*u
def to_np(im): return np.asarray(im.convert("RGB"),dtype=np.float32)/255.
def to_im(a): return Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
def screen(a,b): return 1-(1-a)*(1-b)
def grade(im, warm=0.14, bright=0.92, contrast=1.08):
    im=ImageEnhance.Contrast(im).enhance(contrast); im=ImageEnhance.Brightness(im).enhance(bright)
    return Image.blend(im, Image.new("RGB",im.size,(48,28,8)), warm)
def vignette_arr(strength=0.55):
    y,x=np.mgrid[0:H,0:W]; d=np.sqrt(((x-W/2)/(W/2))**2+((y-H/2)/(H/2))**2)
    return (1-strength*np.clip(d-0.35,0,1)**1.5)[...,None].astype(np.float32)
VIG=None
def vig(a):
    global VIG
    if VIG is None: VIG=vignette_arr()
    return a*VIG

# ---------- PARALLAX 2.5D ----------
class Parallax:
    """Separa el objeto (máscara por luminancia o dada) del fondo y mueve la cámara:
    el primer plano se acerca más deprisa que el fondo -> profundidad."""
    BW,BH=2496,1404
    def __init__(self, path, thr=58, mask=None, cent=(0.5,0.5), sharpen=True):
        im=Image.open(path).convert("RGB")
        im=ImageOps.fit(im,(self.BW,self.BH),Image.LANCZOS,centering=cent)
        if sharpen: im=im.filter(ImageFilter.UnsharpMask(radius=3,percent=90,threshold=2))
        im=grade(im)
        if mask is None:
            L=im.convert("L").filter(ImageFilter.GaussianBlur(4))
            m=L.point(lambda v:255 if v>thr else 0)
            m=m.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.MinFilter(15)).filter(ImageFilter.GaussianBlur(10))
        else: m=mask
        self.fg=im; self.mask=m
        self.bg=ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(5))).enhance(0.72)
    def _view(self, img, z, cx, cy, resample=Image.BILINEAR):
        cw,ch=self.BW/z, self.BH/z
        x0=clamp(cx*self.BW-cw/2,0,self.BW-cw); y0=clamp(cy*self.BH-ch/2,0,self.BH-ch)
        return img.resize((W,H),resample,box=(x0,y0,x0+cw,y0+ch))
    def frame(self,u,zb=(1.0,1.05),zf=(1.02,1.20),c0=(0.5,0.5),c1=(0.5,0.5),dfx=0.025):
        u=smooth(u); cx=lerp(c0[0],c1[0],u); cy=lerp(c0[1],c1[1],u)
        b=self._view(self.bg,lerp(*zb,u),cx,cy)
        f=self._view(self.fg,lerp(*zf,u),cx+dfx*(u-0.5),cy)
        m=self._view(self.mask,lerp(*zf,u),cx+dfx*(u-0.5),cy)
        out=Image.composite(f,b,m)
        return to_np(out)

# ---------- LUZ VOLUMÉTRICA Y POLVO ----------
class LightDust:
    def __init__(self, seed=3, n=220, src=(0.18,-0.25), color=(255,214,150), beams=6):
        r=random.Random(seed); self.r=r
        lw,lh=W//2,H//2; lay=Image.new("L",(lw,lh),0); d=ImageDraw.Draw(lay)
        sx,sy=src[0]*lw,src[1]*lh
        for i in range(beams):
            a=math.radians(48+i*9+r.uniform(-3,3)); wd=math.radians(r.uniform(2.0,4.5)); L=lw*2
            p=[(sx,sy),(sx+L*math.cos(a-wd),sy+L*math.sin(a-wd)),(sx+L*math.cos(a+wd),sy+L*math.sin(a+wd))]
            d.polygon(p,fill=int(r.uniform(70,140)))
        lay=lay.filter(ImageFilter.GaussianBlur(28)).resize((W+120,H),Image.BILINEAR)
        self.rays=np.asarray(lay,dtype=np.float32)/255.; self.col=np.array(color,dtype=np.float32)/255.
        self.n=n; self.px=np.array([r.random() for _ in range(n)]); self.py=np.array([r.random() for _ in range(n)])
        self.vx=np.array([r.uniform(-0.004,0.010) for _ in range(n)]); self.vy=np.array([r.uniform(-0.018,-0.004) for _ in range(n)])
        self.sz=np.array([r.choice([1,1,1,2,2,3]) for _ in range(n)]); self.ph=np.array([r.uniform(0,6.28) for _ in range(n)])
    def apply(self,a,t,amt=0.32,dust=1.0,tint=None):
        sh=int(60+50*math.sin(t*0.35)); R=self.rays[:,sh:sh+W]
        k=amt*(0.8+0.2*math.sin(t*1.3)+0.06*math.sin(t*7.1))
        col=self.col if tint is None else np.array(tint,dtype=np.float32)/255.
        a=screen(a,(R*k)[...,None]*col)
        if dust>0:
            lw,lh=W//2,H//2; L=Image.new("L",(lw,lh),0); d=ImageDraw.Draw(L)
            xs=((self.px+self.vx*t)%1)*lw; ys=((self.py+self.vy*t)%1)*lh
            tw=0.55+0.45*np.sin(self.ph+t*2.2)
            for x,y,s,w in zip(xs,ys,self.sz,tw):
                lit=0.25+0.75*self.rays[min(H-1,int(y*2)),min(W+119,int(x*2)+sh)]*3
                v=int(255*clamp(w*lit)); d.ellipse((x-s/2,y-s/2,x+s/2,y+s/2),fill=v)
            L=L.filter(ImageFilter.GaussianBlur(0.8)).resize((W,H),Image.BILINEAR)
            D=np.asarray(L,dtype=np.float32)[...,None]/255.*dust*0.9
            a=screen(a,D*np.array([1.0,0.93,0.8],dtype=np.float32))
        return a
def burst(a,t,t0=0.0,dur=0.7):
    p=(t-t0)/dur
    if p<0 or p>1: return a
    k=(1-eout(p))
    glow=np.asarray(to_im(a).filter(ImageFilter.GaussianBlur(40)),dtype=np.float32)/255.
    return screen(a,glow*1.3*k+np.array([1,.92,.75],dtype=np.float32)*0.5*k**2)

# ---------- ETIQUETAS ANIMADAS ----------
def tag(im, text, t, t0, x=60, y=54, color=ORO):
    """Barra dorada que crece y el texto que se descubre con un barrido."""
    p=t-t0
    if p<0: return im
    f=font(FT,34); tw=int(ImageDraw.Draw(im).textlength(text,font=f)); bw=tw+56; bh=64
    lay=Image.new("RGBA",(bw+12,bh),(0,0,0,0)); d=ImageDraw.Draw(lay)
    g=eout(p/0.22); d.rectangle((0,0,8,int(bh*g)),fill=color+(255,))
    rv=eout((p-0.12)/0.35)
    if rv>0:
        d.rectangle((8,0,8+int((bw)*rv),bh),fill=NEGRO+(225,))
        tl=Image.new("RGBA",lay.size,(0,0,0,0)); ImageDraw.Draw(tl).text((30,12),text,font=f,fill=PERG+(255,))
        cm=Image.new("L",lay.size,0); ImageDraw.Draw(cm).rectangle((0,0,8+int(bw*rv),bh),fill=255)
        lay.alpha_composite(Image.composite(tl,Image.new("RGBA",lay.size,(0,0,0,0)),cm))
    im.alpha_composite(lay,(x+int(-18*(1-eout(p/0.3))),y))
    return im

# ---------- TÍTULO QUE SE CIERRA ----------
_TB={}
def title(im, lines, t, t0, size=150, y=None, color=PERG, sub=None):
    p=t-t0
    if p<0: return im
    f=font(FT,size); a=eout(p/0.6)
    hh0=len(lines)*(size+20)+(90 if sub else 0); yb=(y if y is not None else (H-len(lines)*(size+20))//2)
    key=(yb,hh0)
    if key not in _TB:
        m=Image.new("L",(W,H),0); ImageDraw.Draw(m).rectangle((0,yb-40,W,yb+hh0+30),fill=255); _TB[key]=m.filter(ImageFilter.GaussianBlur(30))
    lay=Image.new("RGBA",(W,H),(10,7,4,0)); lay.putalpha(_TB[key].point(lambda v:int(v*0.59*a))); im.alpha_composite(lay); d=ImageDraw.Draw(im)
    track=lerp(40,6,eout(p/0.9)); hh=len(lines)*(size+20); y0=y if y is not None else (H-hh)//2
    for i,ln in enumerate(lines):
        ws=[d.textlength(c,font=f) for c in ln]; tw=sum(ws)+track*(len(ln)-1); x=(W-tw)/2
        for c,w in zip(ln,ws):
            d.text((x+3,y0+i*(size+20)+4),c,font=f,fill=(0,0,0,int(160*a)))
            d.text((x,y0+i*(size+20)),c,font=f,fill=color+(int(255*a),)); x+=w+track
    if sub:
        fs=font(FS,54); sa=eout((p-0.5)/0.5)
        sw=d.textlength(sub,font=fs); d.text(((W-sw)/2,y0+hh+10),sub,font=fs,fill=AMBAR+(int(255*sa),))
    return im

# ---------- PERGAMINO QUE SE ESCRIBE SOLO ----------
class Parchment:
    def __init__(self, lines, size=96, seed=5):
        r=random.Random(seed)
        base=Image.new("RGB",(W,H),(222,200,152))
        n=Image.effect_noise((W//4,H//4),40).convert("L").resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))
        base=Image.composite(base,Image.new("RGB",(W,H),(188,158,108)),n.point(lambda v:int(150+v*0.4)))
        fib=Image.effect_noise((W,H),60).convert("L").filter(ImageFilter.GaussianBlur(1))
        base=Image.blend(base,Image.merge("RGB",[fib]*3),0.05)
        # bordes quemados irregulares
        m=Image.new("L",(W,H),0); d=ImageDraw.Draw(m)
        pts=[]
        for i in range(60): pts.append((lerp(90,W-90,i/59),70+r.uniform(-18,18)))
        for i in range(34): pts.append((W-80+r.uniform(-18,18),lerp(70,H-70,i/33)))
        for i in range(60): pts.append((lerp(W-90,90,i/59),H-70+r.uniform(-18,18)))
        for i in range(34): pts.append((80+r.uniform(-18,18),lerp(H-70,70,i/33)))
        d.polygon(pts,fill=255); m=m.filter(ImageFilter.GaussianBlur(9))
        edge=m.filter(ImageFilter.GaussianBlur(40))
        burn=Image.new("RGB",(W,H),(92,58,26))
        paper=Image.composite(base,burn,edge.point(lambda v:min(255,int(v*1.5))))
        bg=Image.new("RGB",(W,H),NEGRO)
        self.base=Image.composite(paper,bg,m)
        self.f=font(FS,size,False); d=ImageDraw.Draw(self.base)
        self.chars=[]; y=(H-len(lines)*(size+28))//2
        for ln in lines:
            tw=d.textlength(ln,font=self.f); x=(W-tw)/2
            for c in ln:
                self.chars.append((x,y,c)); x+=d.textlength(c,font=self.f)
            y+=size+28
    def frame(self,t,t0,t1,zoom=(1.0,1.05)):
        u=clamp((t-t0)/(t1-t0)); n=len(self.chars)
        im=self.base.copy().convert("RGBA"); lay=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
        head=u*n
        for i,(x,y,c) in enumerate(self.chars):
            a=clamp(head-i)
            if a<=0: break
            d.text((x,y),c,font=self.f,fill=TINTA+(int(255*a),))
        im.alpha_composite(lay)
        if head<n and head>0:  # punta de pluma: brillo de tinta fresca
            i=int(head); x,y,c=self.chars[min(i,n-1)]
            g=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(g).ellipse((x-6,y+40,x+12,y+58),fill=(255,220,150,150))
            im.alpha_composite(g.filter(ImageFilter.GaussianBlur(6)))
        z=lerp(*zoom,smooth((t-t0)/max(0.01,(t1-t0)+0.6)))
        im=im.convert("RGB")
        if z>1.0:
            cw,ch=W/z,H/z; im=im.resize((W,H),Image.BILINEAR,box=((W-cw)/2,(H-ch)/2,(W+cw)/2,(H+ch)/2))
        return to_np(im)

# ---------- MAPA ANTIGUO CON RUTA ----------
class OldMap:
    def __init__(self, geojson, bbox=(-8,43,45.5,62.5), places=None, route=None, size=(2496,1404)):
        self.MW,self.MH=size; lo0,lo1,la0,la1=bbox; self.bbox=bbox
        def P(lon,lat): return ((lon-lo0)/(lo1-lo0)*self.MW,(la1-lat)/(la1-la0)*self.MH)
        self.P=P
        sea=Image.new("RGB",size,(226,206,160))
        n=Image.effect_noise((self.MW//4,self.MH//4),40).convert("L").resize(size,Image.BICUBIC).filter(ImageFilter.GaussianBlur(5))
        sea=Image.composite(sea,Image.new("RGB",size,(196,168,118)),n.point(lambda v:int(140+v*0.45)))
        land=Image.new("L",size,0); dl=ImageDraw.Draw(land)
        g=json.load(open(geojson))
        rings=[]
        for ft in g['features']:
            geo=ft['geometry']; polys=geo['coordinates'] if geo['type']=='MultiPolygon' else [geo['coordinates']]
            for poly in polys:
                ring=poly[0]
                xs=[p[0] for p in ring]; ys=[p[1] for p in ring]
                if max(xs)<lo0-5 or min(xs)>lo1+5 or max(ys)<la0-5 or min(ys)>la1+5: continue
                pts=[P(x,y) for x,y in ring]; dl.polygon(pts,fill=255); rings.append(pts)
        base=Image.composite(Image.new("RGB",size,(205,180,128)),sea,land)
        d=ImageDraw.Draw(base)
        # líneas de costa con eco (estilo grabado)
        for pts in rings:
            d.line(pts+[pts[0]],fill=(120,88,50),width=3)
        # retícula
        for lon in range(-10,46,5):
            x,_=P(lon,0); d.line((x,0,x,self.MH),fill=(160,130,85),width=1)
        for lat in range(45,64,5):
            _,y=P(0,lat); d.line((0,y,self.MW,y),fill=(160,130,85),width=1)
        # rótulos de mares
        fi=font(FS,46,False)
        for txt,lon,lat in [("Mare Balticum",19.5,57.0),("Mare Germanicum",3.0,56.5)]:
            x,y=P(lon,lat); d.text((x,y),txt,font=fi,fill=(110,82,48))
        self.base=ImageEnhance.Contrast(base).enhance(1.05)
        self.places=places or []; self.route=route or []
    def frame(self,t,t0,t1,cam0,cam1,z=(1.25,1.6)):
        u=clamp((t-t0)/(t1-t0)); im=self.base.copy().convert("RGBA"); d=ImageDraw.Draw(im)
        pts=[self.P(*p) for p in self.route]
        # curva suave (Bezier cuadrática por tramo)
        curve=[]
        for i in range(len(pts)-1):
            (x0,y0),(x1,y1)=pts[i],pts[i+1]; mx,my=(x0+x1)/2-(y1-y0)*0.25,(y0+y1)/2+(x1-x0)*0.12
            for k in range(60):
                s=k/59; curve.append(((1-s)**2*x0+2*(1-s)*s*mx+s*s*x1,(1-s)**2*y0+2*(1-s)*s*my+s*s*y1))
        rp=eout(clamp((u-0.12)/0.7)); nn=max(2,int(len(curve)*rp))
        for i in range(0,nn-1,2):  # trazo discontinuo de tinta
            d.line((curve[i],curve[i+1]),fill=(120,24,18,255),width=9)
        hx,hy=curve[nn-1]
        gl=Image.new("RGBA",im.size,(0,0,0,0)); ImageDraw.Draw(gl).ellipse((hx-30,hy-30,hx+30,hy+30),fill=(255,200,110,200))
        im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(14)))
        fp=font(FT,52)
        for pl in self.places:
            lon,lat,name,when,ta=pl[:5]; ox,oy=(pl[5],pl[6]) if len(pl)>6 else (0,0)
            a=eout(clamp((u-ta)/0.15))
            if a<=0: continue
            x,y=self.P(lon,lat); r=14
            d.ellipse((x-r,y-r,x+r,y+r),fill=(120,24,18,int(255*a)),outline=(60,30,10,int(255*a)),width=3)
            d.text((x+26+ox,y-62+oy),name,font=fp,fill=(50,28,10,int(255*a)))
            if when: d.text((x+28+ox,y-4+oy),when,font=font(FS,44),fill=(90,40,20,int(255*a)))
        im=im.convert("RGB")
        cx=lerp(cam0[0],cam1[0],smooth(u)); cy=lerp(cam0[1],cam1[1],smooth(u)); zz=lerp(z[0],z[1],smooth(u))
        cw,ch=self.MW/zz,self.MH/zz; x0=clamp(cx*self.MW-cw/2,0,self.MW-cw); y0=clamp(cy*self.MH-ch/2,0,self.MH-ch)
        out=im.resize((W,H),Image.BILINEAR,box=(x0,y0,x0+cw,y0+ch))
        return to_np(out)

# ---------- VÍDEO DE RECURSO ----------
class Clip:
    def __init__(self,path,start,dur,zoom=(1.0,1.08)):
        cmd=["ffmpeg","-v","error","-ss",str(start),"-i",path,"-t",str(dur+0.2),"-vf",f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}","-f","rawvideo","-pix_fmt","rgb24","-"]
        raw=subprocess.run(cmd,capture_output=True,check=True).stdout
        self.fr=np.frombuffer(raw,dtype=np.uint8).reshape(-1,H,W,3); self.zoom=zoom
    def frame(self,u):
        i=min(len(self.fr)-1,int(u*(len(self.fr)-1))); im=grade(Image.fromarray(self.fr[i]),0.16,0.85)
        z=lerp(*self.zoom,smooth(u))
        if z>1: cw,ch=W/z,H/z; im=im.resize((W,H),Image.BILINEAR,box=((W-cw)/2,(H-ch)/2,(W+cw)/2,(H+ch)/2))
        return to_np(im)

class Writer:
    def __init__(self,out,audio=None,ss=0,dur=None):
        cmd=["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-"]
        if audio: cmd+=["-ss",str(ss),"-t",str(dur),"-i",audio,"-map","0:v","-map","1:a","-c:a","aac","-b:a","192k"]
        cmd+=["-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p","-movflags","+faststart","-shortest",out]
        self.p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    def write(self,a):
        if isinstance(a,Image.Image): a=to_np(a.convert("RGB"))
        self.p.stdin.write((np.clip(a,0,1)*255).astype(np.uint8).tobytes())
    def close(self): self.p.stdin.close(); self.p.wait()
