"""Miniaturas A/B Bolivia (D-ESTUDIO-072): foto real Pixabay + texto Anton (patrón Redsys «¿LA TUYA?»)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
F='/root/.fonts/Anton-Regular.ttf'; W,H=1280,720; AM=(255,206,0)
def base(path, cx=0.5, cy=0.5, zoom=1.0, ventana=None):
    im=Image.open(path).convert('RGB'); r=max(W/im.width,H/im.height); im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x=int((im.width-W)*cx); y=int((im.height-H)*cy); im=im.crop((x,y,x+W,y+H))
    if ventana:  # (x0,y0) normalizados de la ventana de zoom
        w,h=W/zoom,H/zoom; x0,y0=ventana[0]*W,ventana[1]*H; im=im.crop((int(x0),int(y0),int(x0+w),int(y0+h))).resize((W,H),Image.LANCZOS)
    return im
def difuminar(im, cajas):
    for (x0,y0,x1,y1) in cajas:
        b=(int(x0*W),int(y0*H),int(x1*W),int(y1*H)); im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(9)),b[:2])
    return im
def grade(im, tint, dark=0.55, foco=(0.5,0.5), rad=0.55):
    a=np.asarray(im).astype(np.float32)/255
    a=a**1.25*dark; a=a*np.array(tint)  # oscurecer y teñir
    yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt(((xx/W-foco[0])*1.6)**2+((yy/H-foco[1]))**2)
    v=np.clip(1.25-d/rad*0.8,0.25,1.25)[...,None]; a=np.clip(a*v,0,1)
    return Image.fromarray((a*255).astype(np.uint8))
def texto(im, lineas, x, y, sizes, colores):
    d=ImageDraw.Draw(im)
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ds=ImageDraw.Draw(sh)
    yy=y
    for t,s,c in zip(lineas,sizes,colores):
        f=ImageFont.truetype(F,s); bb=d.textbbox((0,0),t,font=f); w=bb[2]-bb[0]
        xx=x-w if x>W/2 else x
        ds.text((xx+6,yy+8),t,font=f,fill=(0,0,0,230)); yy+=int(s*1.02)
    sh=sh.filter(ImageFilter.GaussianBlur(7)); im=Image.alpha_composite(im.convert('RGBA'),sh).convert('RGB'); d=ImageDraw.Draw(im)
    yy=y
    for t,s,c in zip(lineas,sizes,colores):
        f=ImageFont.truetype(F,s); bb=d.textbbox((0,0),t,font=f); w=bb[2]-bb[0]
        xx=x-w if x>W/2 else x
        d.text((xx,yy),t,font=f,fill=c,stroke_width=3,stroke_fill=(0,0,0)); yy+=int(s*1.02)
    return im
def luz(im, x, y, col, r, k):
    a=np.asarray(im).astype(np.float32); yy,xx=np.mgrid[0:H,0:W]
    g=np.exp(-(((xx-x)/r)**2+((yy-y)/(r*0.8))**2))[...,None]*k
    return Image.fromarray(np.clip(a+g*np.array(col),0,255).astype(np.uint8))
# A · pasillo de hospital de noche, luz azul/roja de policía al fondo (único foco) + «7 POLICÍAS»
a=base('fotos/A_5979689.jpg',0.5,0.5); a=difuminar(a,[(0.39,0.17,0.45,0.24),(0.50,0.20,0.54,0.24),(0.59,0.25,0.62,0.29),(0.505,0.31,0.535,0.38),(0.64,0.36,0.70,0.48),(0.76,0.25,0.81,0.33)]); a=grade(a,(0.55,0.75,1.15),0.6,(0.32,0.45),0.5)
a=luz(a,int(W*0.30),int(H*0.42),(60,110,255),150,1.0); a=luz(a,int(W*0.36),int(H*0.40),(255,40,40),90,0.7)
a=ImageEnhance.Contrast(a).enhance(1.15)
a=texto(a,['7','POLICÍAS'],W-50,70,[330,170],[AM,(255,255,255)])
a.save('BOLIVIA_A_7_policias.jpg',quality=92)
# B · monitor de constantes en la penumbra, rojo + «¿RESCATE?»
b=base('fotos/B_3089883.jpg',0.35,0.45,1.6,(0.10,0.245)); b=grade(b,(1.15,0.7,0.65),0.75,(0.32,0.45),0.55)
b=ImageEnhance.Contrast(b).enhance(1.2)
b=texto(b,['¿RES','CATE?'],W-45,95,[260,260],[(255,255,255),AM])
b.save('BOLIVIA_B_rescate.jpg',quality=92)
# vista móvil: miniaturas a 246x138 junto a las 3 de la competencia (sin sus imágenes: solo nuestras dos para revisar legibilidad)
m=Image.new('RGB',(2*262,150),(15,15,15))
for i,f in enumerate(['BOLIVIA_A_7_policias.jpg','BOLIVIA_B_rescate.jpg']):
    t=Image.open(f); t.thumbnail((246,138)); m.paste(t,(8+i*262,6))
m.save('/tmp/claude-0/s/598501019953/scratchpad/movil.png')

# ---- v2 (feedback de Operaciones del 28/12): acción en la A, una sola línea en la B
# A2 · hombres armados con equipo táctico (foto real de airsoft, caras cubiertas) en noche azul con destello policial + «7 CONTRA 30»
a=base('fotos/C_3774826.jpg',0.5,0.35)
a=difuminar(a,[(0.10,0.58,0.16,0.70),(0.29,0.60,0.36,0.72),(0.13,0.19,0.18,0.25),(0.72,0.28,0.84,0.40)])
a=grade(a,(0.5,0.7,1.2),0.55,(0.35,0.4),0.6)
a=luz(a,int(W*0.97),int(H*0.25),(255,40,40),260,0.9); a=luz(a,int(W*0.02),int(H*0.15),(50,100,255),300,0.9)
a=ImageEnhance.Contrast(a).enhance(1.2)
a=texto(a,['7','CONTRA 30'],W-40,40,[330,150],[AM,AM])
a.save('BOLIVIA_A2_7_contra_30.jpg',quality=92)
# B2 · monitor + «¿RESCATE?» en una sola línea a todo el ancho abajo
b=base('fotos/B_3089883.jpg',0.35,0.45,1.6,(0.10,0.245)); b=grade(b,(1.15,0.7,0.65),0.75,(0.40,0.35),0.55)
b=ImageEnhance.Contrast(b).enhance(1.2)
f=ImageFont.truetype(F,300); d=ImageDraw.Draw(b); bb=d.textbbox((0,0),'¿RESCATE?',font=f); s=int(300*(W-80)/(bb[2]-bb[0]))
b=texto(b,['¿RESCATE?'],40,H-int(s*1.12),[s],[AM])
b.save('BOLIVIA_B2_rescate.jpg',quality=92)

# ---- v3 (Operaciones 28/12): A más expuesta, con contorno de luz azul/rojo y la figura al ~60 % del alto
def rim(im, col_izq, col_der, k=1.0):
    g=np.asarray(im.convert('L').filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(3))).astype(np.float32)/255
    g=np.clip(g*3.0,0,1)[...,None]; xx=np.linspace(0,1,W)[None,:,None]
    col=np.array(col_izq)*(1-xx)+np.array(col_der)*xx
    a=np.asarray(im).astype(np.float32)+g*col*k
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
a=base('fotos/C_3774826.jpg',0.5,0.35,1.3,(0.02,0.08))
a=difuminar(a,[(0.08,0.62,0.18,0.80),(0.33,0.66,0.42,0.80),(0.12,0.16,0.19,0.24)])
a=grade(a,(0.62,0.8,1.25),0.95,(0.33,0.42),0.75)
a=rim(a,(70,130,255),(255,50,50),1.6)
a=luz(a,int(W*0.98),int(H*0.30),(255,40,40),230,0.8); a=luz(a,0,int(H*0.10),(50,100,255),280,0.8)
a=ImageEnhance.Brightness(a).enhance(1.15); a=ImageEnhance.Contrast(a).enhance(1.15)
for (x0,y0,x1,y1),k in [((0.10,0.76,0.19,0.88),0.25),((0.33,0.78,0.43,0.92),0.25),((0.14,0.12,0.20,0.18),0.6)]:
    b_=(int(x0*W),int(y0*H),int(x1*W),int(y1*H)); r_=a.crop(b_).filter(ImageFilter.GaussianBlur(10)); r_=ImageEnhance.Brightness(r_).enhance(k)
    m_=Image.new('L',r_.size,0); ImageDraw.Draw(m_).ellipse((0,0,r_.size[0],r_.size[1]),fill=255); a.paste(r_,b_[:2],m_.filter(ImageFilter.GaussianBlur(8)))
a.save('BOLIVIA_A3_sin_texto.jpg',quality=95)
a=texto(a,['7','CONTRA 30'],W-35,30,[330,150],[AM,AM])
a.save('BOLIVIA_A3_7_contra_30.jpg',quality=92)

# ---- v3 (informe de empaquetado, 28/12)
# B3 · el mismo monitor sin rótulos en noruego ni el «63» (difuminados)
b=base('fotos/B_3089883.jpg',0.35,0.45,1.6,(0.10,0.245))
b=difuminar(b,[(0.42,0.0,0.64,0.19),(0.31,0.04,0.43,0.21),(0.66,0.0,0.83,0.15),(0.31,0.53,0.83,0.63),(0.70,0.44,0.83,0.54),(0.22,0.06,0.31,0.60),(0.88,0.24,1.0,0.60)])
for (x0,y0,x1,y1) in [(0.40,0.0,0.66,0.21),(0.31,0.52,0.84,0.64),(0.30,0.03,0.44,0.22),(0.65,0.0,0.84,0.16)]:
    bx=(int(x0*W),int(y0*H),int(x1*W),int(y1*H)); pz=b.crop(bx).filter(ImageFilter.GaussianBlur(28)); b.paste(ImageEnhance.Brightness(pz).enhance(0.35),bx[:2])
b=b.filter(ImageFilter.GaussianBlur(0)) 
b=grade(b,(1.15,0.7,0.65),0.75,(0.40,0.35),0.55); b=ImageEnhance.Contrast(b).enhance(1.2)
f=ImageFont.truetype(F,300); d=ImageDraw.Draw(b); bb=d.textbbox((0,0),'¿RESCATE?',font=f); s=int(300*(W-80)/(bb[2]-bb[0]))
b=texto(b,['¿RESCATE?'],40,H-int(s*1.12),[s],[AM])
b.save('BOLIVIA_B3_rescate.jpg',quality=92)
# A4 · pasillo de hospital a contraluz (Pixabay, con licencia), destello rojo y azul; el «30» mucho más grande que el «7». Sin figuras dibujadas.
a=base('fotos/PASILLO_20837.jpg',0.5,0.5)
a=grade(a,(0.75,0.85,1.25),0.75,(0.5,0.45),0.65)
a=luz(a,int(W*0.52),int(H*0.40),(255,50,40),170,0.8); a=luz(a,int(W*0.05),int(H*0.2),(50,100,255),260,0.7)
a=ImageEnhance.Contrast(a).enhance(1.2)
a.save('BOLIVIA_A4_sin_texto.jpg',quality=95)   # primer fotograma del vídeo
a=texto(a,['30'],40,10,[560],[(255,60,50)])
a=texto(a,['CONTRA','7'],W-50,150,[130,300],[(240,240,240),(120,170,255)])
a.save('BOLIVIA_A4_30_contra_7.jpg',quality=92)
