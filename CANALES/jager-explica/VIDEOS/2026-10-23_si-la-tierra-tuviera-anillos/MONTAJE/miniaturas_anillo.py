import numpy as np, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/BarlowCondensed-ExtraBold.ttf'
W,H=1280,720
rng=np.random.default_rng(7)
def bandas(n=900):
    # perfil radial del anillo: bandas con huecos (tipo Saturno, pero gris rocoso)
    r=np.linspace(0,1,n); p=0.55+0.45*np.sin(r*37)**2*np.cos(r*11+1)**2
    p*=np.clip((r-0.0)/0.05,0,1)*np.clip((1-r)/0.05,0,1)
    p[(r>0.62)&(r<0.66)]*=0.15; p[(r>0.30)&(r<0.315)]*=0.3
    p*=0.75+0.25*rng.random(n); return np.convert_to_tensor(p) if False else p
def capa_anillo(cx,cy,r_in,r_out,ratio,ang,color,alpha_max,mitad=None,oculta=None):
    y,x=np.mgrid[0:H,0:W].astype(float)
    a=np.deg2rad(ang); dx,dy=x-cx,y-cy
    u=dx*np.cos(a)+dy*np.sin(a); v=(-dx*np.sin(a)+dy*np.cos(a))/ratio
    rr=np.sqrt(u*u+v*v); t=(rr-r_in)/(r_out-r_in)
    p=bandas(); idx=np.clip((t*(len(p)-1)).astype(int),0,len(p)-1)
    al=np.where((t>=0)&(t<=1),p[idx],0)*alpha_max
    if mitad=='delante': al*=(v>0)
    if mitad=='detras': al*=(v<=0)
    if oculta is not None: al*=1-oculta
    img=np.zeros((H,W,4)); img[...,:3]=color; img[...,3]=al*255
    return Image.fromarray(img.astype(np.uint8),'RGBA')
def texto(im,txt,size,pos,fill=(255,214,0)):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(F,size)
    d.text(pos,txt,font=f,fill=fill,stroke_width=max(6,size//14),stroke_fill=(0,0,0))
modo=sys.argv[1]
if modo=='A':
    base=Image.open('5382601.jpg').convert('RGB').resize((W,H))
    cx,cy,R=585,400,468
    y,x=np.mgrid[0:H,0:W]; disco=(((x-cx)**2+(y-cy)**2)<R**2).astype(float)
    detras=capa_anillo(cx,cy,R*1.3,R*1.95,0.2,-14,(215,205,190),0.9,'detras',oculta=disco)
    delante=capa_anillo(cx,cy,R*1.3,R*1.95,0.2,-14,(230,220,205),0.97,'delante')
    # sombra del anillo sobre el planeta (franja oscura)
    sombra=capa_anillo(cx,cy+40,R*1.3,R*1.95,0.2,-14,(0,0,0),0.5,'detras')
    s=np.array(sombra); s[...,3]=(s[...,3]*disco).astype(np.uint8); sombra=Image.fromarray(s,'RGBA').filter(ImageFilter.GaussianBlur(6))
    im=base.convert('RGBA'); im.alpha_composite(sombra); im.alpha_composite(detras.filter(ImageFilter.GaussianBlur(1)))
    im.alpha_composite(delante.filter(ImageFilter.GaussianBlur(1)))
    # brillo
    glow=delante.filter(ImageFilter.GaussianBlur(14)); im.alpha_composite(Image.blend(Image.new('RGBA',(W,H),(0,0,0,0)),glow,0.5))
    im=im.convert('RGB'); texto(im,'¿YA PASÓ?',170,(W-ImageDraw.Draw(im).textlength('¿YA PASÓ?',font=ImageFont.truetype(F,170))-45,25)); im.save('mini_A_ya_paso.jpg',quality=93)
else:
    base=Image.open('4827988.jpg').convert('RGB').resize((W,int(W*Image.open('4827988.jpg').height/Image.open('4827988.jpg').width)))
    base=base.crop((0,0,W,H))
    arr=np.array(base).astype(float)
    # máscara de cielo: zona alta y clara/cálida
    yy=np.mgrid[0:H,0:W][0]
    poly=[(0,0),(826,0),(826,300),(790,260),(745,240),(700,262),(655,262),(610,300),(560,292),(545,300),(505,345),(450,400),(412,405),(330,320),(262,262),(240,245),(160,205),(60,175),(0,195)]
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(poly,fill=255); cielo=np.array(m.filter(ImageFilter.GaussianBlur(2)))/255
    xs=np.arange(W); fade=np.clip((xs-150)/140,0,1)*np.clip((826-xs)/70,0,1); cielo*=fade[None,:]
    arco=capa_anillo(520,1180,1230,1390,0.8,7,(255,245,225),0.95)
    a=np.array(arco).astype(float); a[...,3]*=cielo; arco=Image.fromarray(a.astype(np.uint8),'RGBA')
    im=Image.fromarray((arr*0.82).astype(np.uint8)).convert('RGBA')
    im.alpha_composite(arco.filter(ImageFilter.GaussianBlur(1.2)))
    g=arco.filter(ImageFilter.GaussianBlur(18)); im.alpha_composite(Image.blend(Image.new('RGBA',(W,H),(0,0,0,0)),g,0.6))
    im=im.convert('RGB'); texto(im,'¿DESDE ESPAÑA?',150,(40,520)); im.save('mini_B_desde_espana.jpg',quality=93)
