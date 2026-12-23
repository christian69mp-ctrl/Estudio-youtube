import sys,json,os,subprocess
sys.argv=[sys.argv[0],sys.argv[1],'plan']; exec(open('/tmp/claude-0/s/239389360154/scratchpad/shorts3d/short3d.py').read())
pv=f'{OUT}/pv'; os.makedirs(pv,exist_ok=True)
env=dict(os.environ,OBJ=json.dumps(OBJ),SCENE='scene2.html',PORT=str(int(C.get('port',8900))+7),VW='1080',VH='1920')
from PIL import Image
ims=[]
for i,(a,b,mv) in enumerate(shots):
    kf=f'{OUT}/k_{i:02d}.json'; json.dump(keys_for(a,b,mv),open(kf,'w'))
    for u in (0.1,0.9):
        t=a+u*(b-a); d=f'{pv}/{i}_{u}'
        subprocess.run(['node',f'{S}/m3d/render3d.js',kf,d,str(t),str(t+0.034)],env=env,cwd=f'{S}/m3d',capture_output=True)
        fs=os.listdir(d); ims.append(Image.open(f'{d}/{fs[0]}').resize((180,320)) if fs else Image.new('RGB',(180,320)))
n=len(ims); cols=min(n,11); rows=(n+cols-1)//cols
sh=Image.new('RGB',(cols*180,rows*320))
for k,im in enumerate(ims): sh.paste(im,((k//2)*180,(k%2)*320))
sh.save(f'{OUT}/preview.png')
