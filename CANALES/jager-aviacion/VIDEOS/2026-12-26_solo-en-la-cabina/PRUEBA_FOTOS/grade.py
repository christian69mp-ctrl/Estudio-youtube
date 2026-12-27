import sys,numpy as np,cv2
from PIL import Image
def grade(src,dst,exp=0.62,azul=0.18,cx=0.5,cy=0.5,zoom=1.0,gamma=1.15):
    im=Image.open(src).convert('RGB'); w,h=im.size
    tw=int(min(w,h*16/9)/zoom); th=int(tw*9/16)
    x0=int(np.clip(cx*w-tw/2,0,w-tw)); y0=int(np.clip(cy*h-th/2,0,h-th))
    im=im.crop((x0,y0,x0+tw,y0+th)).resize((1920,1080),Image.LANCZOS)
    a=np.asarray(im).astype(np.float32)/255
    a=cv2.addWeighted(a,1.5,cv2.GaussianBlur(a,(0,0),2),-0.5,0)   # nitidez tras el reescalado
    a=np.clip(a,0,1)**gamma*exp
    lum=a.mean(2,keepdims=True)
    tinte=np.array([0.55,0.8,1.15])          # sombras frías, azul noche
    a=a*(1-azul)+lum*tinte*azul+ (a*np.array([1.0,0.98,0.95]))*0.0
    a=np.clip((a-0.5)*1.12+0.5,0,1)
    H,W=a.shape[:2]; yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)
    a*= (1-0.6*np.clip(d-0.35,0,1)**1.5)[...,None]
    a+=np.random.default_rng(1).normal(0,0.022,(H,W,1))
    Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).save(dst,quality=92)
if __name__=='__main__':
    a=sys.argv; kw={k:float(v) for k,v in (x.split('=') for x in a[3:])}
    grade(a[1],a[2],**kw)
