import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
src, out, l1, l2 = sys.argv[1:5]
Z = float(sys.argv[5]) if len(sys.argv) > 5 else 1.08   # zoom
AX = float(sys.argv[6]) if len(sys.argv) > 6 else 0.15  # ancla horizontal 0-1
AY = float(sys.argv[7]) if len(sys.argv) > 7 else 0.6   # ancla vertical 0-1
W,H=1280,720
im=Image.open(src).convert('RGB')
s=max(W/im.width,H/im.height)*Z
im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
x0=int((im.width-W)*AX); y0=int((im.height-H)*AY)
im=im.crop((x0,y0,x0+W,y0+H))
im=ImageEnhance.Color(im).enhance(0.75); im=ImageEnhance.Contrast(im).enhance(1.15)
a=np.asarray(im).astype(np.float32)
xx=np.linspace(0,1,W)[None,:,None]; yy=np.linspace(0,1,H)[:,None,None]
# oscurecer derecha (zona de texto) y viñeta
a*= (1-0.62*np.clip((xx-0.45)/0.35,0,1))
a*= 1-0.35*(((xx-0.4)**2+(yy-0.55)**2)*1.6)
# brillo azul policía arriba izq y rojo arriba dcha
a[...,2]+=40*np.exp(-((xx-0.05)**2+(yy-0.0)**2)/0.06)[...,0]
a[...,0]+=30*np.exp(-((xx-0.98)**2+(yy-0.0)**2)/0.05)[...,0]
im=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
F='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
def linea(txt,size,col):
    f=ImageFont.truetype(F,size); b=f.getbbox(txt)
    t=Image.new('RGBA',(b[2]-b[0]+40,b[3]-b[1]+40),(0,0,0,0)); d=ImageDraw.Draw(t)
    d.text((20-b[0],20-b[1]),txt,font=f,fill=col)
    t=t.resize((int(t.width*0.8),t.height),Image.LANCZOS)   # condensado
    return t
A=linea(l1,190,(255,255,255)); B=linea(l2,250,(255,212,0))
ancho=max(A.width,B.width); xr=W-36
ya=70; yb=ya+A.height-30
for t,(x,y) in ((A,(xr-A.width,ya)),(B,(xr-B.width,yb))):
    sh=Image.new('RGBA',t.size,(0,0,0,0)); sh.putalpha(t.split()[3].filter(ImageFilter.GaussianBlur(10)))
    blk=Image.new('RGBA',t.size,(0,0,0,255)); blk.putalpha(sh.split()[3].point(lambda v:min(255,int(v*1.6))))
    im.paste(blk,(x+6,y+8),blk); im.paste(t,(x,y),t)
im.save(out,quality=92)
