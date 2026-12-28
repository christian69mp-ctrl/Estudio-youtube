src=open("mini2.py").read().split("# EXPLICA A")[0]
exec(src)
from PIL import ImageOps
mar=Image.open("/root/.claude/uploads/6043a31d-b26d-58ee-a946-2935784e52bf/464064f0-image.jpg").convert("RGB")
print(mar.size)
f=mar.crop((330,120,1010,900))           # cara y hombros
f=ImageEnhance.Contrast(f).enhance(1.25)
f=f.resize((round(f.width*720/f.height),720),Image.LANCZOS)
mask=loadp(FR+"ar_1.png",1.25,1.2,1.1)
im=mask.copy()
im.paste(f,(0,0))
m=Image.new("L",(W,H),0); ImageDraw.Draw(m).rectangle((0,0,f.width-60,H),fill=255); m=m.filter(ImageFilter.GaussianBlur(45))
im=Image.composite(im,mask,m)
im=shade(im,(560,0,1280,720),120)
im=text(im,["¿ESTA","VEZ SÍ?"],1240,170,GARA,200,600,[GOLD,WHITE],7,align="right")
im=text(im,["1852"],40,600,GARA,80,300,[BONE],5)
sv(vignette(im,0.7),"14_Archivos_C_MARIETTE_ESTA_VEZ_SI")
print("ok")
