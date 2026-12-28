import importlib.util,sys
spec=importlib.util.spec_from_file_location("m","mini.py")
src=open("mini.py").read().split("# 1 Explica A")[0]
exec(src)
FR="/tmp/claude-0/s/936823203060/scratchpad/fr/"
OUT2="/home/user/Estudio-youtube/SUBIDAS/miniaturas_v2"; os.makedirs(OUT2,exist_ok=True)
def loadp(p,sat=1.15,con=1.12,bri=1.0):
    im=Image.open(p).convert("RGB")
    r=max(W/im.width,H/im.height); im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    x=(im.width-W)//2;y=(im.height-H)//2; im=im.crop((x,y,x+W,y+H))
    im=ImageEnhance.Color(im).enhance(sat); im=ImageEnhance.Contrast(im).enhance(con); return ImageEnhance.Brightness(im).enhance(bri)
def ring(im,c,r,col=(230,30,30),w=12):
    d=ImageDraw.Draw(im); d.ellipse((c[0]-r,c[1]-r,c[0]+r,c[1]+r),outline=col,width=w); return im
def arrow(im,a,b,col=(230,30,30),w=16):
    import math
    d=ImageDraw.Draw(im); d.line([a,b],fill=col,width=w)
    ang=math.atan2(b[1]-a[1],b[0]-a[0]); L=48
    p1=(b[0]-L*math.cos(ang-0.5),b[1]-L*math.sin(ang-0.5)); p2=(b[0]-L*math.cos(ang+0.5),b[1]-L*math.sin(ang+0.5))
    d.polygon([b,p1,p2],fill=col); return im
def sv(im,n): im.save(f"{OUT2}/{n}.jpg",quality=93)
U2=U
# EXPLICA A: globo con la franja sobre España (frame propio)
im=loadp(FR+"ex_325.png",1.2,1.15); ImageDraw.Draw(im).rectangle((0,0,200,60),fill=(0,0,0))
im=shade(im,(0,0,1280,250),170)
im=text(im,["¿DÓNDE CAE?"],640,30,FRED,180,1180,[YEL],10,align="center")
im=arrow(im,(980,560),(1255-640+40,430-20)) if False else im
sv(vignette(im,0.75),"01_Explica_A_DONDE_CAE")
# EXPLICA B: meteoro sobre Madrid (Gemini)
im=load("8dc3b540-image.png",1.2,1.15); im=shade(im,(0,300,780,720),160)
im=text(im,["¿QUÉ", "HARÍAS?"],50,330,FRED,170,700,[WHITE,YEL],10)
sv(vignette(im,0.7),"02_Explica_B_QUE_HARIAS")
# AVIACION A: puerta (render propio)
im=loadp(FR+"av_2.png",1.25,1.25,1.15); im=shade(im,(560,0,1280,720),120)
im=ring(im,(497,330),75,(255,60,50),12)
im=text(im,["NADIE","ABRE"],1240,160,BARLOW,250,600,[WHITE,(255,70,60)],9,align="right")
sv(vignette(im,0.7),"03_Aviacion_A_NADIE_ABRE")
# AVIACION B: cabina (Gemini) con círculo en el asiento vacío del comandante
im=load("cf774005-image.png",1.15,1.15); im=shade(im,(0,0,1280,250),160)
im=text(im,["¿Y EL COMANDANTE?"],640,30,BARLOW,170,1200,[WHITE],9,align="center")
im=ring(im,(330,470),170,(255,214,0),12)
sv(vignette(im,0.65),"04_Aviacion_B_Y_EL_COMANDANTE")
# CM A: móvil en la celda + nombre
im=load("a90646a1-image.png",1.1,1.25); im=shade(im,(0,0,760,720),170)
im=text(im,["ALCASEC"],50,110,ANTON,230,700,[WHITE],9)
im=text(im,["DESDE LA CELDA"],55,420,ANTON,95,690,[YEL],7)
sv(vignette(im,0.6),"05_CM_A_ALCASEC")
# CM B
im=load("98c34861-image.png",1.15,1.2,1.05); im=shade(im,(0,0,1280,300),150)
im=text(im,["¿PARA QUIÉN?"],640,40,ANTON,190,1150,[YEL],8,align="center")
im=ring(im,(790,528),120,(255,214,0),10)
sv(vignette(im,0.6),"06_CM_B_PARA_QUIEN")
# HP A
im=load("a8d425dd-image.png",1.05,1.15); im=shade(im,(0,0,840,720),165)
im=text(im,["¿TE HABRÍAS","METIDO?"],50,190,GARA,150,760,[BONE,LACRE],7)
sv(vignette(im,0.6),"07_HP_A_TE_HABRIAS_METIDO")
# HP B (carpetas reaprovechada)
import shutil; shutil.copy("/home/user/Estudio-youtube/SUBIDAS/miniaturas/08_HP_B_NO_ES_EL_PRIMERO.jpg",f"{OUT2}/08_HP_B_NO_ES_EL_PRIMERO.jpg")
# ARCHIVOS A: máscara REAL (Louvre)
im=loadp(FR+"ar_1.png",1.2,1.2,1.05); im=shade(im,(700,0,1280,720),170)
im=text(im,["¿ESTA","VEZ SÍ?"],1240,170,GARA,200,560,[GOLD,WHITE],7,align="right")
sv(vignette(im,0.7),"09_Archivos_A_ESTA_VEZ_SI")
# ARCHIVOS B: toro (Gemini)
im=load("c08da681-image.png",1.1,1.15); im=shade(im,(620,0,1280,720),150)
im=text(im,["174","AÑOS"],1230,150,GARA,230,560,[GOLD,WHITE],7,align="right")
sv(vignette(im,0.6),"10_Archivos_B_174_ANOS")
# STICKMAN A: Jager con asco (frame propio); tapar rótulo de arriba
im=loadp(FR+"st_405.png",1.2,1.15); d=ImageDraw.Draw(im); d.rectangle((0,0,1280,150),fill=(12,10,8))
im=shade(im,(0,0,1280,190),200,30)
im=text(im,["¿TE LO COMERÍAS?"],640,18,ANTON,150,1200,[YEL],9,align="center")
sv(vignette(im,0.75),"11_Stickman_A_TE_LO_COMERIAS")
# STICKMAN B
im=load("bcc58e82-image.png",1.15,1.1); im=shade(im,(640,0,1280,720),130)
im=text(im,["¿POR","DÓNDE?"],1230,170,ANTON,200,520,[WHITE,YEL],8,align="right")
sv(vignette(im,0.65),"12_Stickman_B_POR_DONDE")
print("ok")
