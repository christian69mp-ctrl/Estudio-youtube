from PIL import Image, ImageDraw, ImageFont, ImageEnhance
F='/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/BarlowCondensed-ExtraBold.ttf'
W,H=1280,720
def fit(src):
    im=Image.open(src).convert('RGB'); r=max(W/im.width,H/im.height)
    im=im.resize((int(im.width*r)+1,int(im.height*r)+1)); x=(im.width-W)//2; y=(im.height-H)//2
    return im.crop((x,y,x+W,y+H))
def txt(im,lines,x,y,size):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(F,size)
    for t,col in lines:
        d.text((x,y),t,font=f,fill=col,stroke_width=size//13,stroke_fill=(0,0,0)); y+=int(size*0.98)
# A: cocodrilo + negación
a=fit('9846352.jpg'); a=ImageEnhance.Contrast(a).enhance(1.15)
d=ImageDraw.Draw(a)
f=ImageFont.truetype(F,140); wmax=ImageDraw.Draw(a).textlength('COCODRILO',font=f)
txt(a,[('NO ES',(255,255,255)),('COCODRILO',(255,40,40))],int(W-wmax-40),30,140)
d.line([(30,640),(250,420)],fill=(255,40,40),width=0)
a.save('mini_A_no_es_cocodrilo.jpg',quality=93)
# B: cráneo de terópodo sobre negro
b=fit('60588.jpg'); b=b.transpose(Image.FLIP_LEFT_RIGHT)
txt(b,[('SU PARIENTE',(255,255,255)),('OCULTO',(255,214,0))],40,20,125)
b.save('mini_B_pariente_oculto.jpg',quality=93)
