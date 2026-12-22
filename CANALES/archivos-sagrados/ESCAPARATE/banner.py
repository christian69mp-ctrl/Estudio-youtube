import sys
sys.argv=['x','/tmp/claude-0/s/239389360154/scratchpad/objetos']
sys.path.insert(0,sys.argv[1])
import frames as F
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps
W,H=2560,1440
bg=ImageOps.fit(Image.open('do.png').convert('RGB'),(W,H))
bg=ImageEnhance.Brightness(bg).enhance(0.45).filter(ImageFilter.GaussianBlur(3))
bg=Image.blend(bg,Image.new('RGB',(W,H),(40,25,8)),0.2)
d=ImageDraw.Draw(bg,'RGBA')
# franja zona segura 1546x423 centrada
x0,y0=(W-1546)//2,(H-423)//2
d.rectangle((0,y0-30,W,y0+423+30),fill=(14,11,8,170))
def c(text,y,size,font,col):
    f=F.font(font,size); w=d.textlength(text,font=f); d.text(((W-w)/2,y),text,font=f,fill=col)
c("MISTERIOS SAGRADOS",y0+20,120,F.FT,F.PERG)
c("con fuentes: lo que se cuenta y lo que se sabe",y0+170,62,F.FS,F.AMBAR)
d.line((W/2-300,y0+268,W/2+300,y0+268),fill=F.ORO,width=3)
c("Reliquias · Textos perdidos · Lugares ocultos",y0+290,50,F.FS,F.PERG)
c("UN DOCUMENTAL NUEVO CADA SEMANA",y0+355,44,F.FT,F.ORO)
bg.save('BANNER_archivos-sagrados_2560x1440.jpg',quality=92)
# vista de móvil (zona segura) para comprobar
bg.crop((x0,y0,x0+1546,y0+423)).save('banner_zona_segura.png')
