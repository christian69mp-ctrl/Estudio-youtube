import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
S=sys.argv[1]
F=f"{S}/fonts/Cinzel.ttf"
def font(n):
    f=ImageFont.truetype(F,n); f.set_variation_by_name("Black") if "Black" in [x.decode() if isinstance(x,bytes) else x for x in f.get_variation_names()] else f.set_variation_by_name("Bold"); return f
def mk(out,lines,crop,dark,x0=48,y0=40,size=150):
    im=Image.open(f"{S}/thumbs/src/c.jpg").convert("RGB")
    if crop: im=im.crop(crop)
    im=im.resize((1280,720),Image.LANCZOS); im=ImageEnhance.Brightness(im).enhance(dark)
    d=ImageDraw.Draw(im); y=y0
    for t,col in lines:
        f=font(size)
        sh=Image.new("L",im.size,0); ImageDraw.Draw(sh).text((x0+6,y+8),t,font=f,fill=230); sh=sh.filter(ImageFilter.GaussianBlur(10))
        im.paste((0,0,0),(0,0),sh); d=ImageDraw.Draw(im)
        d.text((x0,y),t,font=f,fill=col,stroke_width=5,stroke_fill=(0,0,0))
        y=d.textbbox((x0,y),t,font=f)[3]+18
    im.save(f"{S}/thumbs/{out}","JPEG",quality=90)
mk("burgos_A_nadie-la-buscaba.jpg",[("NADIE LA",(233,220,192)),("BUSCABA",(232,163,61))],None,1.0,size=140)
mk("burgos_B_quien-esta-aqui.jpg",[("¿QUIÉN",(233,220,192)),("ESTÁ AQUÍ?",(232,163,61))],(160,300,1660,1144),0.9,size=140)
