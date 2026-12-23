"""Diseño de sonido sintético (0 créditos): whoosh en transiciones, golpe en revelaciones, ambiente de nave y silencio tras la frase clave."""
import numpy as np, wave, sys, json
SR=48000
def whoosh(d=0.9,f0=300,f1=3000,amp=0.35,rev=False):
    n=int(d*SR); t=np.arange(n)/SR; x=np.random.RandomState(1).randn(n)
    # filtro paso banda barrido (biquad simple por bloques)
    out=np.zeros(n); y1=y2=x1=x2=0.
    for i in range(n):
        u=i/n; u=1-u if rev else u; fc=f0*(f1/f0)**u; q=1.2
        w=2*np.pi*fc/SR; al=np.sin(w)/(2*q); b0=al; a0=1+al; a1=-2*np.cos(w); a2=1-al
        y=(b0*x[i]-b0*x2-a1*y1-a2*y2)/a0; x2=x1; x1=x[i]; y2=y1; y1=y; out[i]=y
    env=np.sin(np.pi*np.clip(t/d,0,1))**1.5
    return out/np.max(np.abs(out))*env*amp
def hit(d=1.6,amp=0.6):
    n=int(d*SR); t=np.arange(n)/SR
    boom=np.sin(2*np.pi*(52*t+8*(1-np.exp(-t*6))))*np.exp(-t*3.2)
    click=np.random.RandomState(2).randn(n)*np.exp(-t*60)*0.4
    return (boom+click)*amp
def room(d,amp=0.05):
    n=int(d*SR); x=np.cumsum(np.random.RandomState(3).randn(n)); x-=np.convolve(x,np.ones(4800)/4800,'same'); x/=np.max(np.abs(x))
    return x*amp
def build(events,dur,out,silences=()):
    L=np.zeros(int(dur*SR)); amb=room(dur)
    env=np.ones_like(L)
    for a,b in silences:
        ia,ib=int(a*SR),int(b*SR); env[ia:ib]=0.0
        r=int(0.08*SR); env[max(0,ia-r):ia]=np.linspace(1,0,min(r,ia)); env[ib:ib+r]=np.linspace(0,1,len(env[ib:ib+r]))
    L+=amb*env
    for kind,t0,kw in events:
        s={'whoosh':whoosh,'hit':hit}[kind](**kw); i=int(t0*SR); j=min(len(L),i+len(s)); L[i:j]+=s[:j-i]
    L=np.clip(L,-1,1); st=np.stack([L,L],1)
    with wave.open(out,'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes())
if __name__=='__main__':
    cfg=json.load(open(sys.argv[1])); build([tuple(e) for e in cfg['events']],cfg['dur'],sys.argv[2],cfg.get('silences',[]))
