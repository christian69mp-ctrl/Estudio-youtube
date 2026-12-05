import math,random,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS=1920,1080,30
B='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
M='/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf'
if not os.path.exists(M):
    import glob; M=(glob.glob('/usr/share/fonts/truetype/jetbrains-mono/*Bold*.ttf') or glob.glob('/usr/share/fonts/truetype/jetbrains-mono/*.ttf'))[0]
f=lambda p,s:ImageFont.truetype(p,s)
YEL=(255,214,0); RED=(230,30,40); GRN=(60,255,120); WHT=(245,245,245)
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
def glitch(img,amt):
    if amt<=0: return img
    out=img.copy()
    for _ in range(int(12*amt)):
        y=random.randint(0,H-40); h=random.randint(4,40); dx=random.randint(-60,60)
        out.paste(img.crop((0,y,W,y+h)),(dx,y))
    r,g,b=out.split(); r=r.transform(out.size,Image.AFFINE,(1,0,int(8*amt),0,1,0))
    return Image.merge('RGB',(r,g,b))
def scan(img):
    d=ImageDraw.Draw(img,'RGBA')
    for y in range(0,H,4): d.line([(0,y),(W,y)],fill=(0,0,0,40))
    return img
def text_c(d,txt,font,y,fill,stroke=6,x=None):
    w=d.textlength(txt,font=font); x=(W-w)/2 if x is None else x
    d.text((x,y),txt,font=font,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
# contorno aproximado de la península (lon,lat)
SP=[(-9.3,43.0),(-8.2,43.7),(-7.0,43.6),(-5.8,43.6),(-4.5,43.4),(-3.0,43.4),(-1.8,43.4),(-1.5,43.0),(0.0,42.7),(1.4,42.5),(3.2,42.4),(3.2,41.9),(2.0,41.3),(0.9,41.0),(0.2,40.2),(-0.3,39.5),(0.2,38.8),(-0.5,38.3),(-0.8,37.6),(-1.6,37.3),(-2.1,36.7),(-3.5,36.7),(-4.7,36.5),(-5.6,36.0),(-6.3,36.6),(-7.4,37.2),(-7.5,38.0),(-7.0,38.9),(-7.5,39.6),(-7.0,40.2),(-6.9,41.0),(-8.2,42.0),(-8.9,42.1),(-9.3,43.0)]
def proj(lon,lat,cx,cy,s): return (cx+(lon+3.7)*s, cy-(lat-40.2)*s*1.25)
frames=[]
N=int(26*FPS)
terminal=["> objetivo: José Luis Huertas, alias ALCASEC","> situación: INTERNO · prisión de Estremera","> AVISO: el objetivo ya está ENCARCELADO","> analizando actividad ......","> nueva alerta: posible RED DE DROGA",">"]
for i in range(N):
    t=i/FPS; img=Image.new('RGB',(W,H),(8,10,14)); d=ImageDraw.Draw(img)
    g=0
    if t<4:  # terminal + fecha
        for k,l in enumerate(terminal):
            n=int(max(0,(t-k*0.45))*40)
            col=RED if ('ENCARCELADO' in l or 'RED DE' in l) else GRN
            d.text((120,140+k*70),l[:n],font=f(M,44),fill=col)
        if t>2.3:
            a=ease((t-2.3)/0.5)
            text_c(d,"04 / 12 / 2026",f(B,150),int(560+40*(1-a)),WHT)
            text_c(d,"CÁRCEL DE ESTREMERA · MADRID",f(B,70),760,YEL,4)
        g=0.8 if 3.85<t<4 else 0
    elif t<9:  # mapa
        u=t-4; s=110*(1+0.6*ease(u/4)); cx,cy=W/2-(s-110)*0.2,H/2+20
        pts=[proj(lo,la,cx,cy,s) for lo,la in SP]
        d.polygon(pts,fill=(26,32,40),outline=(90,110,130)); d.line(pts,fill=(120,150,170),width=4)
        ex,ey=proj(-3.1,40.18,cx,cy,s)
        for r0 in range(3):
            r=((u*60+r0*40)%120)
            d.ellipse([ex-r,ey-r,ex+r,ey+r],outline=RED,width=5)
        d.ellipse([ex-14,ey-14,ex+14,ey+14],fill=RED)
        if u>0.8: d.text((ex+30,ey-40),"ESTREMERA",font=f(B,56),fill=WHT,stroke_width=5,stroke_fill=(0,0,0))
        if u>2.0:
            a=ease((u-2)/0.6)
            text_c(d,"YA ESTABA ENCERRADO",f(B,120),int(80-60*(1-a)),YEL)
        g=0.9 if 8.85<t<9 else 0
    elif t<15:  # celda + sello
        u=t-9
        d.rectangle([0,0,W,H],fill=(20,22,26))
        z=1+0.04*u
        for k in range(-1,12):
            x=int(W/2+(k*170-W/2)*z)
            d.rectangle([x,0,x+34,H],fill=(70,74,80)); d.rectangle([x+6,0,x+14,H],fill=(120,124,130))
        d.rectangle([0,180,W,214],fill=(70,74,80)); d.rectangle([0,860,W,894],fill=(70,74,80))
        yy=360 if u<1.6 else int(360-200*ease((u-1.6)/0.4))
        text_c(d,"Y DESDE DENTRO...",f(B,140),yy,WHT)
        if u>1.6:
            a=ease((u-1.6)/0.35); sc=2.0-1.0*a
            ft=f(B,140); tw=int(ImageDraw.Draw(Image.new('RGB',(1,1))).textlength("DETENIDO OTRA VEZ",font=ft))
            bw,bh=tw+140,300
            st=Image.new('RGBA',(bw,bh),(0,0,0,0)); sd=ImageDraw.Draw(st)
            sd.rounded_rectangle([10,10,bw-10,bh-10],radius=30,outline=RED,width=22)
            sd.text((70,60),"DETENIDO OTRA VEZ",font=ft,fill=RED)
            st=st.rotate(-7,expand=True); st=st.resize((int(st.width*sc),int(st.height*sc)))
            img.paste(st,(int(W/2-st.width/2),int(600-st.height/2)),st); d=ImageDraw.Draw(img)
            if u<2.0: g=1.0
        if u>3.2:
            d.text((80,H-110),"Acusado de dirigir una red de droga dentro de la prisión (según la investigación)",font=f(B,40),fill=WHT,stroke_width=3,stroke_fill=(0,0,0))
    elif t<20.5:  # 90%
        u=t-15
        for k in range(24):
            y=(k*48+int(u*260))%(H+48)-48
            line="".join(random.choice("0123456789ABCDEF ") for _ in range(70))
            d.text((60,y),line,font=f(M,34),fill=(30,90,50))
        n=int(90*ease(u/1.6))
        text_c(d,f"{n} %",f(B,330),180,YEL,10)
        text_c(d,"DE LOS ESPAÑOLES",f(B,110),560,WHT)
        if u>1.8: text_c(d,"Decía tener sus datos",f(B,70),700,WHT,4)
        if u>2.4: text_c(d,"(según lo publicado)",f(B,44),810,(200,200,200),3)
        g=0.9 if 20.3<t<20.5 else 0
    else:  # pregunta final
        u=t-20.5
        text_c(d,"¿CÓMO SE MONTA",f(B,130),250,WHT)
        text_c(d,"UNA RED DE DROGA",f(B,130),420,YEL)
        text_c(d,"DESDE UNA CELDA?",f(B,130),590,WHT)
        if u>3.2:
            a=ease((u-3.2)/0.6); d.rectangle([0,0,W,H],fill=(0,0,0)) if a>0.99 else None
        g=0.5 if u<0.25 else 0
        if u>3.6:
            img=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(img)
            text_c(d,"CÓDIGO MAFIA",f(B,150),440,WHT)
    img=glitch(img,g); img=scan(img)
    img.save(f"f{i:04d}.jpg",quality=88)
print("frames",N)
