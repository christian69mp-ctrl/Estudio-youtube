# auditoría D-047: planos quietos >4 s a 5 fps (diferencia media entre fotogramas consecutivos, sin la franja de subtítulos)
import sys, subprocess, numpy as np
f=sys.argv[1]; W,H=320,180
p=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'fps=5,scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(p,np.uint8).reshape(-1,H,W)[:, :int(H*0.78), :].astype(np.int16)
d=np.abs(np.diff(a,axis=0)).mean(axis=(1,2))
thr=float(sys.argv[2]) if len(sys.argv)>2 else 0.6
run=0; worst=0; bad=[]
for i,x in enumerate(d):
    if x<thr: run+=1
    else:
        if run/5>4: bad.append(((i-run)/5,run/5))
        worst=max(worst,run/5); run=0
worst=max(worst,run/5)
print(f'muestras {len(a)} · mediana dif {np.median(d):.2f} · plano quieto más largo {worst:.1f} s · >4 s: {bad}')
