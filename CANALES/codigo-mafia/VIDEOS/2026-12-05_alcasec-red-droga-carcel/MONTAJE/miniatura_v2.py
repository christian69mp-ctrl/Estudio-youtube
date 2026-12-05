import numpy as np, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
D='/home/user/estudio-youtube/CANALES/codigo-mafia/VIDEOS/2026-12-05_alcasec-red-droga-carcel/'
W,H=1280,720
im=ImageOps.mirror(Image.open(D+'IMAGENES/G6.jpg').convert('RGB'))
s=H/im.height*1.12; im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
x0=0; y0=int((im.height-H)*0.25); im=im.crop((x0,y0,x0+W,y0+H))
im=ImageEnhance.Color(im).enhance(0.8); im=ImageEnhance.Contrast(im).enhance(1.12)
a=np.asarray(im).astype(np.float32)
xx=np.linspace(0,1,W)[None,:,None]; yy=np.linspace(0,1,H)[:,None,None]
# oscurecer izquierda para el texto
a*=1-0.78*np.clip((0.48-xx)/0.36,0,1)
# viñeta
a*=1-0.45*np.clip(((xx-0.62)**2*1.2+(yy-0.5)**2*1.6),0,1)
# luz policía: azul izquierda arriba, rojo derecha
a[...,2]+=55*np.exp(-((xx-0.0)**2+(yy-0.1)**2)/0.08)[...,0]
a[...,0]+=45*np.exp(-((xx-1.0)**2+(yy-0.15)**2)/0.06)[...,0]
im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
# barrotes en primer plano (cilindros sombreados), evitando la capucha
bar=Image.new('RGBA',(W,H),(0,0,0,0)); bw=78
prof=np.linspace(-1,1,bw); sh=np.clip(1-prof**2,0,1)**0.6
hi=np.exp(-((prof+0.35)**2)/0.02)
col=(10+38*sh+85*hi)
for xb in [548, 1120]:
    for i in range(bw):
        c=int(min(col[i],255)); ImageDraw.Draw(bar).line([(xb+i,0),(xb+i,H)],fill=(c,c,int(c*1.04),255))
shadow=bar.split()[3].filter(ImageFilter.GaussianBlur(18))
sl=Image.new('RGBA',(W,H),(0,0,0,0)); sl.putalpha(shadow.point(lambda v:int(v*0.6)))
im.alpha_composite(sl,(14,0))
bar=bar.filter(ImageFilter.GaussianBlur(4.5)); im.alpha_composite(bar)
im=im.convert('RGB')
F='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
def linea(txt,size,col,cond=0.82):
    f=ImageFont.truetype(F,size); b=f.getbbox(txt)
    t=Image.new('RGBA',(b[2]-b[0]+40,b[3]-b[1]+40),(0,0,0,0))
    ImageDraw.Draw(t).text((20-b[0],20-b[1]),txt,font=f,fill=col)
    return t.resize((int(t.width*cond),t.height),Image.LANCZOS)
def pegar(t,x,y):
    a=t.split()[3]; s=Image.new('RGBA',t.size,(0,0,0,0)); s.putalpha(a.filter(ImageFilter.GaussianBlur(12)).point(lambda v:min(255,int(v*1.7))))
    im.paste(s,(x+5,y+8),s); im.paste(t,(x,y),t)
lines=sys.argv[1:3] if len(sys.argv)>2 else ['DESDE SU','CELDA']
A=linea(lines[0],150,(255,255,255),0.70); B=linea(lines[1],232,(255,210,0),0.74)
x=30; pegar(A,x,170); pegar(B,x-6,170+A.height-34)
out=sys.argv[3] if len(sys.argv)>3 else D+'MINIATURAS/mini_v2_hacker_celda.jpg'
im.save(out,quality=92); im.resize((320,180),Image.LANCZOS).save('/tmp/claude-0/-home-user/2eb7ef78-281d-5c35-a2a0-24dfc7fb6039/scratchpad/v2s.jpg')
