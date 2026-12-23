"""Mezcla final: voz original + música (unos -20 dB bajo la voz) + sonido (whoosh en cada corte, golpe en cifras/revelaciones, ambiente).
uso: python3 mezcla.py PROYECTO"""
import sys, json, ast, subprocess, os
S='/tmp/claude-0/s/239389360154/scratchpad'; P=sys.argv[1]; O=f'{S}/m2l/{P}'
src=open(f'{S}/{P}/render.py').read(); V={}
for n in ast.parse(src).body:
    if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','') in ('T','DUR'): V[n.targets[0].id]=ast.literal_eval(n.value)
T,DUR=V['T'],V['DUR']; cfg=json.load(open(f'{O}/cfg.json')); reh=sorted(int(k) for k in cfg['rehook'])
# bloques de música: cambian en cada rehook
blocks=[[0,0]]+[[T[i][0],k+1] for k,i in enumerate(reh) if i>0]
swells=[[T[i][0],4.0] for i,x in enumerate(T) if x[3] in ('HECHO',) and x[1] in ('card','timeline')]
json.dump({'blocks':blocks,'swells':swells},open(f'{O}/music.json','w'))
subprocess.run(['python3',f'{S}/m2l/music.py',str(DUR),f'{O}/music.json',f'{O}/music.wav'],check=True)
ev=[]
for i,x in enumerate(T):
    if i>0: ev.append(['whoosh',max(0,x[0]-0.3),{'d':0.6,'amp':0.22,'rev':bool(i%2)}])
    if x[3]=='HECHO' and x[1] in ('card','timeline'): ev.append(['hit',x[0]+0.1,{'amp':0.32}])
    if i in reh: ev.append(['hit',x[0],{'amp':0.45}])
json.dump({'dur':DUR,'events':ev},open(f'{O}/sfx.json','w'))
subprocess.run(['python3',f'{S}/m3d/sfx.py',f'{O}/sfx.json',f'{O}/sfx.wav'],check=True)
# voz a 0 dB; música -20 dB respecto a la voz (medido en LUFS); sfx tal cual
def lufs(f):
    r=subprocess.run(['ffmpeg','-nostdin','-nostats','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float([l for l in r.split('\n') if l.strip().startswith('I:')][-1].split()[1])
lv=lufs(f'{S}/{P}/locucion.mp3'); lm=lufs(f'{O}/music.wav'); gm=(lv-20)-lm
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f'{S}/{P}/locucion.mp3','-i',f'{O}/music.wav','-i',f'{O}/sfx.wav','-filter_complex',
  f'[0:a]aresample=48000,aformat=channel_layouts=stereo[v];[1:a]aresample=48000,volume={gm:.2f}dB[m];[2:a]aresample=48000,volume=0.7[s];[v][m][s]amix=3:normalize=0:duration=first[a]',
  '-map','[a]','-c:a','pcm_s16le',f'{O}/mezcla.wav'],check=True)
print('voz',lv,'musica',lm,'ganancia musica',round(gm,1))
