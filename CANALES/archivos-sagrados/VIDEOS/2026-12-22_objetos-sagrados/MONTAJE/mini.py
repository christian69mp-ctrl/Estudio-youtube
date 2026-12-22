from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
S="/tmp/claude-0/s/239389360154/scratchpad"
def font(n):
    f=ImageFont.truetype(f"{S}/fonts/Cinzel.ttf",n)
    try: f.set_variation_by_name("Black")
    except Exception:
        try: f.set_variation_by_name("Bold")
        except Exception: pass
    return f
def mk(src,out,lines,dark,x0=60,y0=60,size=170):
    im=Image.open(src).convert("RGB").resize((1280,720),Image.LANCZOS); im=ImageEnhance.Brightness(im).enhance(dark)
    d=ImageDraw.Draw(im); y=y0
    for t,col in lines:
        f=font(size)
        sh=Image.new("L",im.size,0); ImageDraw.Draw(sh).text((x0+6,y+8),t,font=f,fill=230); sh=sh.filter(ImageFilter.GaussianBlur(10))
        im.paste((0,0,0),(0,0),sh); d=ImageDraw.Draw(im)
        d.text((x0,y),t,font=f,fill=col,stroke_width=6,stroke_fill=(0,0,0))
        y=d.textbbox((x0,y),t,font=f)[3]+20
    d.text((1280-330,690),"IMAGEN DE RECURSO",font=ImageFont.truetype(f"{S}/fonts/Cinzel.ttf",18),fill=(233,220,192))
    im.save(out,"JPEG",quality=90)
mk(f"{S}/objetos/srcA.png",f"{S}/objetos/objetos_A_biblia-del-diablo.jpg",[("BIBLIA",(233,220,192)),("DEL DIABLO",(232,163,61))],1.0,y0=50,size=160)
mk(f"{S}/objetos/srcB.png",f"{S}/objetos/objetos_B_en-una-noche.jpg",[("¿EN UNA",(233,220,192)),("NOCHE?",(232,163,61))],1.1,y0=50,size=170)
