"""Gancho del Codex Gigas (0-16 s) con el Motor 2. Misma voz y mismo audio que el largo entregado."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fx import *
S="/tmp/claude-0/s/239389360154/scratchpad"
AUD=f"{S}/objetos/objetos_final_v2.mp4"; DUR=16.0
codex=Parallax(f"{S}/wm/devil.jpg",thr=58)
ld=LightDust(seed=3); ld2=LightDust(seed=9,src=(0.8,-0.3),color=(255,190,120))
perg=Parchment(["Un monje.","Una sola noche."],size=120)
temple=Clip(f"{S}/objetos/broll/DO.mp4",1.0,2.8,zoom=(1.02,1.12))
mapa=OldMap(f"{S}/motor2/data/land50.geojson",places=[(15.6,49.9,"BOHEMIA","h. 1204–1230",0.05),(18.07,59.33,"ESTOCOLMO","desde 1649",0.72)],route=[(15.6,49.9),(18.07,59.33)])
out=sys.argv[1] if len(sys.argv)>1 else f"{S}/motor2/despues_codex_0-16s.mp4"
w=Writer(out,AUD,0,DUR); t0=time.time()
for k in range(int(DUR*FPS)):
    t=k/FPS
    if t<2.0:            # A · el Codex se despega de su fondo, destello
        a=codex.frame(t/2.0,zb=(1.0,1.04),zf=(1.0,1.14),c0=(0.5,0.5),c1=(0.52,0.5)); a=ld.apply(a,t,0.30,1.0); a=burst(a,t,0,0.8); a=vig(a)
        im=to_im(a).convert("RGBA"); im=tag(im,"TRADICIÓN · SEGÚN LA LEYENDA",t,0.9)
    elif t<4.3:          # B · pergamino que se escribe solo
        a=perg.frame(t,2.05,4.05); a=vig(a); im=to_im(a).convert("RGBA"); im=tag(im,"TRADICIÓN",t,2.15)
    elif t<6.3:          # C · el diablo, luz roja que tiembla
        u=(t-4.3)/2.0; a=codex.frame(u,zb=(1.55,1.65),zf=(1.62,1.95),c0=(0.62,0.45),c1=(0.64,0.5),dfx=0.02)
        a=ld2.apply(a,t,0.38,1.0,tint=(255,120,70)); a=vig(a); im=to_im(a).convert("RGBA"); im=tag(im,"TRADICIÓN",t,4.4)
    elif t<9.0:          # D · templo: luz y polvo + título
        a=temple.frame((t-6.3)/2.7); a=ld.apply(a,t,0.42,1.3); a=vig(a)
        im=to_im(a).convert("RGBA"); im=title(im,["LA BIBLIA","DEL DIABLO"],t,6.75,size=150,sub="Codex Gigas"); im=tag(im,"IMAGEN DE RECURSO",t,6.4)
    elif t<12.4:         # E · mapa: de Bohemia a Estocolmo
        a=mapa.frame(t,9.0,12.4,cam0=(0.47,0.56),cam1=(0.5,0.38),z=(1.9,1.55)); a=vig(a)
        im=to_im(a).convert("RGBA"); im=tag(im,"HECHO · BIBLIOTECA NACIONAL DE SUECIA",t,9.35)
    else:                # F · de vuelta al libro: la cámara busca la figura
        u=(t-12.4)/3.6; a=codex.frame(u,zb=(1.08,1.4),zf=(1.12,1.7),c0=(0.5,0.5),c1=(0.63,0.48),dfx=0.03)
        a=ld.apply(a,t,0.34,1.0); a=vig(a); im=to_im(a).convert("RGBA"); im=tag(im,"HECHO · CODEX GIGAS",t,12.6)
    w.write(im)
    if k%60==0: print(f"{t:5.1f}s  {time.time()-t0:5.1f}s", flush=True)
w.close(); print("ok", out)
