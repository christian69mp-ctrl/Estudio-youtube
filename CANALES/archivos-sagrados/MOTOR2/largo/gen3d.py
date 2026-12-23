"""Renderiza los planos 3D de rehook de un proyecto: python3 gen3d.py PROYECTO"""
import sys, json, ast, math, os, subprocess
S='/tmp/claude-0/s/239389360154/scratchpad'; P=sys.argv[1]; OUT=f'{S}/m2l/{P}'
cfg=json.load(open(f'{OUT}/cfg.json'))
src=open(f'{S}/{P}/render.py').read(); V={}
for n in ast.parse(src).body:
    if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','') in ('T','DUR'): V[n.targets[0].id]=ast.literal_eval(n.value)
T,DUR=V['T'],V['DUR']; F=cfg['focus']
for k,(idx,d3) in enumerate(sorted(cfg['rehook'].items(),key=lambda x:int(x[0]))):
    i=int(idx); t0=T[i][0]; t1=T[i+1][0] if i+1<len(T) else DUR; d=t1-t0
    a0=math.radians(cfg.get('a0',25)+k*67); a1=a0+math.radians(28); r0,r1=cfg.get('r',[2.7,2.0]); h0,h1=cfg.get('h',[2.0,1.6])
    if k%2: r0,r1=r1*0.9,r0; 
    def P_(a,r,h): return [F[0]+r*math.sin(a),h,F[2]+r*math.cos(a)]
    keys=[[0,P_(a0,r0,h0),F],[d/2,P_((a0+a1)/2,(r0+r1)/2,(h0+h1)/2),F],[d,P_(a1,r1,h1),F]]
    kf=f'{OUT}/k3d_{i}.json'; json.dump(keys,open(kf,'w')); od=f'{OUT}/f3d_{i}'
    if os.path.exists(od) and len(os.listdir(od))>=int(round(d*30)): continue
    env=dict(os.environ,OBJ=json.dumps(cfg['obj']),SCENE='scene2.html')
    subprocess.run(['node',f'{S}/m3d/render3d.js',kf,od,'0',str(d)],env=env,cwd=f'{S}/m3d',capture_output=True)
    print('3d',i,round(d,2),flush=True)
