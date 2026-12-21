import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
src=open('../code/anillo.py').read().split("modo=sys.argv[1]")[0]
exec(src)
FB='/home/user/Estudio-youtube/CANALES/jager-explica/MARCA/fuentes/Fredoka-Bold.ttf'
OUT='/home/user/Estudio-youtube/CANALES/jager-explica/VIDEOS/2026-10-23_si-la-tierra-tuviera-anillos/MINIATURAS/'
def pills(im,lines,x,y,size):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(FB,size)
    for t,bg,fg in lines:
        l,tp,r,b=d.textbbox((0,0),t,font=f); pw,ph=r-l+60,b-tp+44
        px=W-pw-40 if x=='r' else x
        d.rounded_rectangle((px+8,y+8,px+pw+8,y+ph+8),radius=22,fill=(0,0,0))
        d.rounded_rectangle((px,y,px+pw,y+ph),radius=22,fill=bg)
        d.text((px+30-l,y+22-tp),t,font=f,fill=fg); y+=ph+18
AMA=(255,214,0); NG=(20,20,20); AZ=(30,90,255); BL=(255,255,255)
# A: Tierra gigante con anillo + COMO SATURNO
base=Image.open('5382601.jpg').convert('RGB').resize((W,H))
cx,cy,R=640,470,430
y,x=np.mgrid[0:H,0:W]; disco=(((x-cx)**2+(y-cy)**2)<R**2).astype(float)
detras=capa_anillo(cx,cy,R*1.3,R*2.0,0.2,-12,(215,205,190),0.9,'detras',oculta=disco)
delante=capa_anillo(cx,cy,R*1.3,R*2.0,0.2,-12,(235,225,210),0.97,'delante')
im=base.convert('RGBA'); im.alpha_composite(detras.filter(ImageFilter.GaussianBlur(1))); im.alpha_composite(delante.filter(ImageFilter.GaussianBlur(1)))
glow=delante.filter(ImageFilter.GaussianBlur(14)); im.alpha_composite(Image.blend(Image.new('RGBA',(W,H),(0,0,0,0)),glow,0.5))
im=im.convert('RGB'); pills(im,[('¿YA LOS TUVO?',AMA,NG)],40,30,110)
im.save(OUT+'mini_A_v2_ya_los_tuvo.jpg',quality=93)
# B: pueblo de noche con arco gigante + ¿Y TU CIELO?
b=Image.open('px/5568829.jpg').convert('RGB'); r=max(W/b.width,H/b.height); b=b.resize((int(b.width*r)+1,int(b.height*r)+1)); oy=min(int(b.height*0.15),b.height-H); b=b.crop((0,oy,W,oy+H))
a=np.array(b).astype(float)
sky=((a[...,2]>a[...,0]+20)&(np.mgrid[0:H,0:W][0]<H*0.8)).astype(np.uint8)*255
sk=np.array(Image.fromarray(sky).filter(ImageFilter.MedianFilter(9)))>128
col=np.argmin(sk,axis=0)  # first non-sky row per column
col=np.array(Image.fromarray(col.astype(np.uint8).reshape(1,-1) if False else None) if False else col)
yy=np.mgrid[0:H,0:W][0]; mm=(yy<col[None,:]-4).astype(np.uint8)*255
m=np.array(Image.fromarray(mm).filter(ImageFilter.GaussianBlur(2)))/255
arco=capa_anillo(640,1100,1000,1300,0.75,-6,(255,248,230),1.0)
ar=np.array(arco).astype(float); ar[...,3]*=m; arco=Image.fromarray(ar.astype(np.uint8),'RGBA')
im=b.convert('RGBA'); g=arco.filter(ImageFilter.GaussianBlur(22)); im.alpha_composite(Image.blend(Image.new('RGBA',(W,H),(0,0,0,0)),g,0.7))
im.alpha_composite(arco.filter(ImageFilter.GaussianBlur(1)))
im=im.convert('RGB'); pills(im,[('¿Y TU CIELO?',AMA,NG)],40,560,105)
im.save(OUT+'mini_B_v2_tu_cielo.jpg',quality=93)
s=Image.new('RGB',(1280,360)); s.paste(Image.open(OUT+'mini_A_v2_ya_los_tuvo.jpg').resize((640,360)),(0,0)); s.paste(im.resize((640,360)),(640,0)); s.save('../v/anillo_v2.jpg')
