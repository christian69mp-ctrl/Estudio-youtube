"""Biblioteca de planos 3D (base del largo, D-ESTUDIO-046): 8 movimientos de cámara de 15 s alrededor del objeto.
uso: python3 gen3dlib.py PROYECTO PUERTO idx0 idx1"""
import sys, json, math, os, subprocess
S='/tmp/claude-0/s/239389360154/scratchpad'; P=sys.argv[1]; PORT=sys.argv[2]; a,b=int(sys.argv[3]),int(sys.argv[4])
cfg=json.load(open(f'{S}/m2l/{P}/cfg.json')); F=cfg['focus']; fx,fy,fz=F; L=15.0
def orb(ang,r,h): a=math.radians(ang); return [fx+r*math.sin(a),h,fz+r*math.cos(a)]
MOVES=[
 [[0,[0,2.6,-9],[0,1.2,0]],[L,[0,1.9,-2.6],[fx,fy,fz]]],
 [[0,orb(200,2.4,1.3),F],[L/2,orb(225,2.3,1.35),F],[L,orb(250,2.2,1.4),F]],
 [[0,[fx-1.2,fy+2.2,fz],[fx-0.6,fy,fz]],[L,[fx+1.2,fy+2.0,fz+0.05],[fx+0.6,fy,fz]]],
 [[0,[fx-1.2,fy+0.32,fz+0.6],[fx-1.0,fy,fz]],[L,[fx+1.2,fy+0.32,fz+0.6],[fx+1.0,fy,fz]]],
 [[0,[0.5,1.1,2.8],[0,3,-15]],[L,[-0.5,1.6,2.2],[0,2.5,-15]]],
 [[0,orb(30,3.0,2.3),F],[L/2,orb(55,2.9,2.3),F],[L,orb(80,2.8,2.2),F]],
 [[0,[fx+1.9,fy+0.36,fz+0.7],F],[L,[fx+1.4,fy+0.22,fz+0.25],[fx-0.3,fy,fz]]],
 [[0,[-2.6,2.0,-4],F],[L,[2.6,2.0,-4],F]],
]
env=dict(os.environ,OBJ=json.dumps(cfg['obj']),SCENE='scene2.html',PORT=PORT)
for k in range(a,b):
    kf=f'{S}/m2l/{P}/klib_{k}.json'; json.dump(MOVES[k],open(kf,'w')); od=f'{S}/m2l/{P}/lib_{k}'
    if os.path.exists(od) and len(os.listdir(od))>=450: continue
    subprocess.run(['node',f'{S}/m3d/render3d.js',kf,od,'0',str(L)],env=env,cwd=f'{S}/m3d',capture_output=True)
    print('lib',k,flush=True)
