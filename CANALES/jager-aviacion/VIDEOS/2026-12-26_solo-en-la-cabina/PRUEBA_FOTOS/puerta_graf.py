import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
K=2; W,H=1920*K,1080*K
F=lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf' if False else '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s*K)
bg=np.zeros((H,W,3),np.float32); yy,xx=np.mgrid[0:H,0:W]
d=np.sqrt(((xx-W*0.45)/W)**2+((yy-H*0.5)/H)**2)
for i,c in enumerate((11,27,43)): bg[...,i]=c*(1.25-d)
im=Image.fromarray(np.clip(bg,0,255).astype(np.uint8)).convert('RGBA'); dr=ImageDraw.Draw(im)
CY=(63,208,255,255); CYb=(63,208,255,60); AMB=(255,176,0,255)
for x in range(0,W,48*K): dr.line([(x,0),(x,H)],fill=(63,208,255,14),width=1)
for y in range(0,H,48*K): dr.line([(0,y),(W,y)],fill=(63,208,255,14),width=1)
# puerta en perspectiva ligera
P=[(640,170),(1180,200),(1180,960),(640,990)]
P=[(x*K,y*K) for x,y in P]
dr.line(P+[P[0]],fill=CY,width=4*K)
# capas del blindaje (líneas internas)
for t in (0.06,0.12):
    Q=[(P[0][0]+(P[1][0]-P[0][0])*t, P[0][1]+(P[3][1]-P[0][1])*t*0.6),(P[1][0]-(P[1][0]-P[0][0])*t,P[1][1]+(P[2][1]-P[1][1])*t*0.6),
       (P[2][0]-(P[2][0]-P[3][0])*t,P[2][1]-(P[2][1]-P[1][1])*t*0.6),(P[3][0]+(P[2][0]-P[3][0])*t,P[3][1]-(P[3][1]-P[0][1])*t*0.6)]
    dr.line(Q+[Q[0]],fill=(63,208,255,120),width=2*K)
# cerrojo
dr.rounded_rectangle([1120*K,560*K,1160*K,640*K],8*K,outline=CY,width=3*K)
dr.line([(1160*K,600*K),(1260*K,600*K)],fill=CY,width=6*K)
# teclado
kx,ky=1300*K,470*K
dr.rounded_rectangle([kx,ky,kx+150*K,ky+230*K],12*K,outline=CY,width=4*K)
for i in range(4):
    for j in range(3):
        x,y=kx+(20+j*42)*K,ky+(20+i*46)*K
        dr.rounded_rectangle([x,y,x+30*K,y+34*K],5*K,outline=CY,width=2*K)
led=Image.new('RGBA',(W,H),(0,0,0,0)); dl=ImageDraw.Draw(led); dl.ellipse([kx+65*K,ky+205*K,kx+85*K,ky+225*K],fill=(255,40,40,255))
la=np.asarray(led).astype(np.float32); led=Image.fromarray(np.clip(la+cv2.GaussianBlur(la,(0,0),12*K)*2,0,255).astype(np.uint8))
im=Image.alpha_composite(im,led); dr=ImageDraw.Draw(im)
# cotas y etiquetas
def etiqueta(x,y,x2,y2,txt,col=CY):
    dr.line([(x*K,y*K),(x2*K,y2*K)],fill=col,width=2*K); dr.ellipse([x*K-6*K,y*K-6*K,x*K+6*K,y*K+6*K],fill=col)
    dr.text((x2*K+12*K,y2*K-22*K),txt,font=F(30),fill=col)
etiqueta(1450,520,1490,430,'TECLADO DE ACCESO')
etiqueta(1375,690,1490,780,'LUZ: CERRADO',(255,90,90,255))
etiqueta(900,300,1490,300,'BLINDAJE')
etiqueta(1240,600,1490,610,'CERROJO')
dr.text((120*K,110*K),'PUERTA DE CABINA',font=F(54),fill=(235,245,255,255))
dr.text((120*K,180*K),'SOLO SE ABRE DESDE DENTRO',font=F(34),fill=AMB)
a=np.asarray(im.convert('RGB')).astype(np.float32)
a=a+cv2.GaussianBlur(a,(0,0),6*K)*0.35
out=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).resize((1920,1080),Image.LANCZOS)
b=np.asarray(out).astype(np.float32)+np.random.default_rng(2).normal(0,5,(1080,1920,1))
Image.fromarray(np.clip(b,0,255).astype(np.uint8)).save('cab2/puerta_grafico.jpg',quality=92)
