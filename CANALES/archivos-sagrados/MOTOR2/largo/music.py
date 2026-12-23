"""Música ambiental generada por código (0 créditos, sin derechos): pads con acordes lentos,
cambio de tema (tonalidad/progresión) en cada bloque y subida en las revelaciones.
uso: python3 music.py DUR bloques.json out.wav   (bloques: [[t0, tema], ...], swells: [[t, dur], ...])"""
import numpy as np, wave, sys, json
SR=44100
DUR=float(sys.argv[1]); cfg=json.load(open(sys.argv[2])); out=sys.argv[3]
THEMES=[[[50,57,62,65],[46,53,58,62],[43,50,55,58],[45,52,57,61]],   # Re menor
        [[48,55,60,63],[44,51,56,60],[46,53,58,62],[43,50,55,59]],   # Do menor
        [[45,52,57,60],[41,48,53,57],[43,50,55,59],[40,47,52,56]],   # La menor
        [[52,59,64,67],[48,55,60,64],[50,57,62,65],[47,54,59,62]]]   # Mi menor
def f(m): return 440*2**((m-69)/12)
n=int(DUR*SR); t=np.arange(n)/SR; mix=np.zeros(n)
blocks=cfg['blocks']+[[DUR,0]]
rng=np.random.RandomState(4)
for bi in range(len(blocks)-1):
    a,th=blocks[bi]; b=blocks[bi+1][0]; prog=THEMES[th%len(THEMES)]; cd=8.0
    k=0; s0=a
    while s0<b:
        e=min(b,s0+cd); i0,i1=int(s0*SR),int(min(n,(e+2.5)*SR)); tt=np.arange(i1-i0)/SR; L=e-s0
        env=np.minimum(1,tt/2.0)*np.clip((L+2.5-tt)/2.5,0,1)
        sig=np.zeros(i1-i0)
        for j,m in enumerate(prog[k%len(prog)]):
            for det in (-0.07,0.07):
                ph=rng.rand()*6.28; fr=f(m-12 if j==0 else m)*(1+det/100)
                sig+=np.sin(2*np.pi*fr*tt+ph)*(0.5 if j==0 else 0.22)
        sig+=0.25*np.sin(2*np.pi*f(prog[k%len(prog)][0]-24)*tt)   # sub
        mix[i0:i1]+=sig*env; s0=e; k+=1
# respiración lenta + reverberación sencilla (ecos)
mix*=0.85+0.15*np.sin(2*np.pi*t/11)
for dl,g in ((0.137,0.35),(0.231,0.25),(0.397,0.18)):
    d=int(dl*SR); mix[d:]+=mix[:-d]*g
# subidas en las revelaciones
gain=np.ones(n)
for s,dd in cfg.get('swells',[]):
    i0=int(s*SR); i1=min(n,int((s+dd)*SR)); seg=np.arange(i1-i0)/max(1,i1-i0)
    gain[i0:i1]*=1+0.9*np.sin(np.pi*seg)
mix*=gain; mix/=np.max(np.abs(mix))*1.05
st=np.stack([mix,np.roll(mix,int(0.011*SR))],1)
with wave.open(out,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes())
print('ok',out)
