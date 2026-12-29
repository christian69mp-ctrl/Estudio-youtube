"""Miniatura B de Haneda: plano propio de las 8 puertas (5 rojas con X, 3 verdes) + «3 DE 8» (puertas usadas L1, R1 y L4; JTSB p. 131). 1280x720."""
import math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/BarlowCondensed-ExtraBold.ttf'
W,H=1280,720; S=2
im=Image.new('RGBA',(W*S,H*S)); d=ImageDraw.Draw(im)
yy,xx=np.mgrid[0:H*S,0:W*S]; r=np.sqrt(((xx-W*S*0.6)/(W*S))**2+((yy-H*S*0.62)/(H*S))**2)
bg=np.stack([10+30*(1-r),22+40*(1-r),40+55*(1-r)],-1).clip(0,255).astype(np.uint8)
# fondo: fuego real de archivo (Pixabay v21531), oscurecido y frío arriba para que lea el texto
cap=cv2.VideoCapture('/tmp/claude-0/s/681878284490/scratchpad/pxb/big/v21531.mp4'); cap.set(1,90); ok,fr=cap.read(); cap.release()
fr=cv2.resize(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB),(W*S,H*S)).astype(np.float32)
grad=np.clip((yy/(H*S)-0.15)/0.85,0,1)[...,None]
mez=bg.astype(np.float32)*(1-0.85*grad)+fr*0.75*grad
im=Image.fromarray(np.clip(mez,0,255).astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(im)
# avión cenital, morro a la izquierda, abajo-centro
ox,oy=120*S,360*S; L=1080*S; A=170*S
cy=oy+A/2
glow=Image.new('RGBA',im.size); g=ImageDraw.Draw(glow)
g.rounded_rectangle([ox,oy,ox+L,oy+A],A//2,fill=(63,208,255,90)); glow=glow.filter(ImageFilter.GaussianBlur(30*S)); im.alpha_composite(glow); d=ImageDraw.Draw(im)
for sgn in (-1,1):
    y0=oy if sgn<0 else oy+A
    d.polygon([(ox+0.35*L,y0),(ox+0.55*L,y0+sgn*230*S),(ox+0.63*L,y0+sgn*230*S),(ox+0.52*L,y0)],fill=(22,44,66,255),outline=(63,208,255,200),width=3*S)
    d.polygon([(ox+0.9*L,y0),(ox+0.98*L,y0+sgn*90*S),(ox+1.02*L,y0+sgn*90*S),(ox+0.97*L,y0)],fill=(22,44,66,255),outline=(63,208,255,160),width=3*S)
d.rounded_rectangle([ox,oy,ox+L,oy+A],A//2,fill=(18,38,60,255),outline=(63,208,255,255),width=5*S)
for i in range(46):
    for j in range(7):
        x=ox+0.10*L+i*0.0175*L; y=oy+22*S+j*20*S
        if 0.3<(x-ox)/L<0.33 or 0.62<(x-ox)/L<0.65: continue
        d.ellipse([x-4*S,y-4*S,x+4*S,y+4*S],fill=(220,230,240,200))
pos={'1':0.10,'2':0.33,'3':0.645,'4':0.93}
rojo={('L','2'),('R','2'),('L','3'),('R','3'),('R','4')}
fo=ImageFont.truetype(F,34*S)
for lado in 'LR':
    for n,fx in pos.items():
        x=ox+fx*L; y=oy+A if lado=='L' else oy
        if (lado,n) in rojo:
            c=(255,50,40)
            d.rectangle([x-26*S,y-12*S,x+26*S,y+12*S],fill=c)
            for k in (-1,1):
                d.line([(x-30*S,y-30*S*k),(x+30*S,y+30*S*k)],fill=(255,255,255),width=9*S)
                d.line([(x-30*S,y-30*S*k),(x+30*S,y+30*S*k)],fill=c,width=5*S)
        else:
            c=(60,235,120)
            gl=Image.new('RGBA',im.size); ImageDraw.Draw(gl).ellipse([x-45*S,y-45*S,x+45*S,y+45*S],fill=(60,235,120,160)); im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(16*S))); d=ImageDraw.Draw(im)
            d.rectangle([x-26*S,y-12*S,x+26*S,y+12*S],fill=c)
        t=f'{lado}{n}'; w=d.textlength(t,font=fo); d.text((x-w/2,(y+22*S) if lado=='L' else (y-60*S)),t,font=fo,fill=c)
# texto enorme
ft=ImageFont.truetype(F,175*S); t1='3 DE 8'
w=d.textlength(t1,font=ft); x=(W*S-w)/2; y=18*S
sh=Image.new('RGBA',im.size); ImageDraw.Draw(sh).text((x+8*S,y+10*S),t1,font=ft,fill=(0,0,0,220)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6*S))); d=ImageDraw.Draw(im)
d.text((x,y),'3',font=ft,fill=(60,235,120)); w5=d.textlength('3 ',font=ft); d.text((x+w5,y),'DE 8',font=ft,fill=(255,255,255))
fo2=ImageFont.truetype(F,22*S); d.text((24*S,(H-40)*S),'RECREACIÓN · datos JTSB (borrador)',font=fo2,fill=(200,215,230))
im=im.convert('RGB').resize((W,H),Image.LANCZOS); im.save('B_3_DE_8.jpg',quality=93)
im.resize((320,180),Image.LANCZOS).save('B3_movil.jpg')
print('ok')
