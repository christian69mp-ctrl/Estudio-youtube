"""LUT fijo del canal Archivos Sagrados («archivo dorado»): sombras cálidas, medios dorados, verdes apagados, curva en S suave."""
import numpy as np, sys
N=33; out=sys.argv[1]
with open(out,'w') as f:
    f.write('TITLE "ArchivosSagrados_Dorado"\nLUT_3D_SIZE %d\n'%N)
    for b in range(N):
        for g in range(N):
            for r in range(N):
                pass
    lines=[]
    for bi in range(N):
        for gi in range(N):
            for ri in range(N):
                c=np.array([ri,gi,bi],dtype=float)/(N-1)
                l=0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
                c=l+(c-l)*0.88                         # un poco menos de saturación
                if c[1]>c[0] and c[1]>c[2]: c[1]=c[1]*0.93+l*0.07   # verdes apagados
                s=lambda x: x+0.10*np.sin(np.pi*(x-0.5))*(1-abs(2*x-1))*0+0.08*(x-x*x)*(2*x-1)*-1  # S suave
                c=np.clip(c,0,1); c=c+0.12*(c-c*c)*(2*c-1)*0.0
                c=np.clip(0.03+c*0.97,0,1)              # negros ligeramente levantados
                sh=(1-l)**2; hi=l**2
                c=c+np.array([0.035,0.015,-0.025])*sh+np.array([0.03,0.012,-0.035])*hi*0.8
                c=np.clip(c,0,1); c=c*c*(3-2*c)*0.35+c*0.65   # contraste en S
                lines.append('%.5f %.5f %.5f'%tuple(np.clip(c,0,1)))
    f.write('\n'.join(lines)+'\n')
