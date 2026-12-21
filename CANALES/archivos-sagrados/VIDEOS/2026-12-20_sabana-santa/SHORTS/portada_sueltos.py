import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
S=sys.argv[1]
F="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def mk(raw,out,l1,l2):
    src=Image.open(f"{S}/{raw}").convert("RGB")
    bg=src.resize((int(1920*src.width/src.height),1920)).crop((0,0,1080,1920)) if False else src.resize((3413,1920))
    bg=bg.crop(((3413-1080)//2,0,(3413-1080)//2+1080,1920)).filter(ImageFilter.GaussianBlur(30))
    bg=ImageEnhance.Brightness(bg).enhance(0.55)
    fg=src.resize((1240,698)).crop((80,0,1160,698))
    bg.paste(fg,(0,(1920-698)//2+120))
    d=ImageDraw.Draw(bg)
    def box(lines,size,fill,y):
        f=ImageFont.truetype(F,size)
        for t in lines:
            w=d.textlength(t,font=f); x=(1080-w)/2
            bb=d.textbbox((x,y),t,font=f)
            d.rectangle((bb[0]-24,bb[1]-18,bb[2]+24,bb[3]+18),fill=(14,11,8))
            d.text((x,y),t,font=f,fill=fill)
            y=bb[3]+40
        return y
    y=box(l1,(138 if max(len(t) for t in l1)<10 else 118),(255,255,255),170)
    box(l2,76,(232,163,61),y+20)
    bg.save(f"{S}/{out}","JPEG",quality=92)
mk("raw1.png","portada_pastor_short_01_se-venden.jpg",["SE VENDEN"],["2.000 años de Biblia","en un anuncio"])
mk("raw2.png","portada_pastor_short_02_los-16-eran-falsos.jpg",["NO ERAN","AUTÉNTICOS"],["Los 16 fragmentos","de un museo"])
mk("raw_bur2.png","portada_burgos_short_02_su-nieto.jpg",["SU NIETO"],["Un papel de 1544","lo cambia todo"])
mk("raw_sab2.png","portada_sabana_short_02_el-adn.jpg",["SU ADN"],["Lo que tocó la","Sábana Santa"])
mk("raw_jud2.png","portada_judas_short_02_una-palabra.jpg",["UNA","PALABRA"],["¿Espíritu… o demonio?"])
