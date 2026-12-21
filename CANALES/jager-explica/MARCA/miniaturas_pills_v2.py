from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import math
B='/home/user/Estudio-youtube/CANALES/jager-explica/'
F=B+'MARCA/fuentes/Fredoka-Bold.ttf'
V=B+'VIDEOS/'
T=V+'2026-12-20_si-la-tierra-girara-al-reves/'
D=V+'2026-12-20_si-los-dinosaurios-no-se-hubieran-extinguido/'
W,H=1280,720
def fit(src,zoom=1.0,cx=.5,cy=.5,flip=False):
    im=Image.open(src).convert('RGB')
    if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT)
    r=max(W/im.width,H/im.height)*zoom
    im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x=int((im.width-W)*cx); y=int((im.height-H)*cy)
    return im.crop((x,y,x+W,y+H))
def pills(im,lines,x,y,size=120):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(F,size,layout_engine=ImageFont.Layout.BASIC)
    for t,bg,fg in lines:
        l,tp,r,b=d.textbbox((0,0),t,font=f)
        pw,ph=r-l+60,b-tp+44
        if x=='r': px=W-pw-40
        else: px=x
        d.rounded_rectangle((px+8,y+8,px+pw+8,y+ph+8),radius=22,fill=(0,0,0))
        d.rounded_rectangle((px,y,px+pw,y+ph),radius=22,fill=bg)
        d.text((px+30-l,y+22-tp),t,font=f,fill=fg,stroke_width=6 if fg==(255,255,255) else 0,stroke_fill=(0,0,0))
        y+=ph+18
CORAL=(244,91,80); AMA=(255,214,0); AZUL=(30,90,255); BL=(255,255,255); NG=(20,20,20)
# Tierra A: tejados nevados + ¿Y TU INVIERNO?
a=fit(T+'MATERIAL/fotos/px8449752.jpg',1.15,.35,.7); a=ImageEnhance.Contrast(a).enhance(1.12)
pills(a,[('¿Y TU',AZUL,BL),('INVIERNO?',AZUL,BL)],40,40,130)
a.save(T+'MINIATURAS/mini_A_v2_tu_invierno.jpg',quality=93)
# Tierra B: Tierra gigante con flecha al revés + ¿EUROPA MÁS FRÍA?
b=fit(T+'MATERIAL/fotos/px4427437.jpg',1.0,.9,.5)
d=ImageDraw.Draw(b)
cx,cy,R=1000,420,300
d.arc((cx-R,cy-R,cx+R,cy+R),200,330,fill=AMA,width=22)
ang=math.radians(200); ex,ey=cx+R*math.cos(ang),cy+R*math.sin(ang)
d.polygon([(ex-38,ey-10),(ex+30,ey-30),(ex+8,ey+45)],fill=AMA)
pills(b,[('¿EUROPA',AMA,NG),('MÁS FRÍA?',AMA,NG)],40,40,115)
b.save(T+'MINIATURAS/mini_B_v2_europa_mas_fria.jpg',quality=93)
# Dinos A: paloma en la ventana + ES UN DINOSAURIO
c=fit(D+'MATERIAL/fotos/px7226981.jpg',1.7,.5,.62); c=ImageEnhance.Contrast(c).enhance(1.1)
pills(c,[('ES UN',CORAL,BL),('DINOSAURIO',CORAL,BL)],40,420,120)
c.save(D+'MINIATURAS/mini_A_v2_es_un_dinosaurio.jpg',quality=93)
# Dinos B: paloma en el alféizar + DINO CON PLUMAS
e=fit(D+'MATERIAL/fotos/px3130398.jpg',1.1,.85,.3)
pills(e,[('DINO',AMA,NG),('CON PLUMAS',AMA,NG)],40,420,120)
e.save(D+'MINIATURAS/mini_B_v2_dino_con_plumas.jpg',quality=93)
ims=[Image.open(p).resize((640,360)) for p in [T+'MINIATURAS/mini_A_v2_tu_invierno.jpg',T+'MINIATURAS/mini_B_v2_europa_mas_fria.jpg',D+'MINIATURAS/mini_A_v2_es_un_dinosaurio.jpg',D+'MINIATURAS/mini_B_v2_dino_con_plumas.jpg']]
s=Image.new('RGB',(1280,720))
for i,im in enumerate(ims): s.paste(im,((i%2)*640,(i//2)*360))
s.save('/tmp/claude-0/s/559610332127/scratchpad/v/v2.jpg')
