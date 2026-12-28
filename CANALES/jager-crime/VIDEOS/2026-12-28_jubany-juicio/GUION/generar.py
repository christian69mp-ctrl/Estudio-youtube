"""Regenera los cuerpos de GUION.md y GUION_VISUAL.md desde guion.py y plano.py (las cabeceras se conservan)."""
import importlib.util,re,os
D=os.path.dirname(os.path.abspath(__file__))
def L(n,f):
    s=importlib.util.spec_from_file_location(n,os.path.join(D,f));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
g=L('g','guion.py');p=L('p','plano.py');src=open(os.path.join(D,'guion.py')).read()
R=2.45;f=lambda x:f"{int(x//60)}:{x%60:04.1f}"
t=0;k=0;A=[];B=[]
for name,desc,its in g.G:
    A.append(f"\n### {name} — {desc}")
    B.append(f"\n### {name} — {desc}\n\n| t | voz | tipo | imagen (base · capa) | texto | animación | sonido |\n|---|---|---|---|---|---|---|")
    for it in its:
        if isinstance(it,tuple):
            kk,v=it;d={'S':v,'L':v,'C':2.0}[kk]
            A.append(f"- `{f(t)}` *[{ {'S':f'silencio {v} s','L':f'logo {v} s','C':f'cartela {v}'}[kk]}]*")
            B.append(f"| {f(t)} | *[{ {'S':f'silencio {v} s (música fuera)','L':'logo HP 1,4 s','C':f'cartela «Expediente · {v}»'}[kk]}]* | {'NEGRO' if kk!='C' else 'ANIM'} | | | | |")
            t+=d;continue
        mm=re.search(re.escape(it[:40])+r'.*?#\s*(.+)',src);fu=f"  ·  _{mm.group(1).strip()}_" if mm else ""
        A.append(f"- `{f(t)}` {it}{fu}")
        tp,img,tx,an,so=p.P[k];k+=1
        B.append(f"| {f(t)} | {it} | **{tp}** | {img} | {tx} | {an} | {so} |")
        t+=len(it.split())/R+0.25
for fn,body in (('GUION.md',A),('GUION_VISUAL.md',B)):
    path=os.path.join(D,'..',fn);old=open(path).read();head=old.split('\n### GANCHO',1)[0]
    open(path,'w').write(head+'\n'.join(body)+'\n')
print('total',f(t))
