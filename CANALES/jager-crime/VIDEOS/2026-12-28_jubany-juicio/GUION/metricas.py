"""Métricas del guion: duración, payoff, tramo judicial, % real y mapa de retención (D-073, D-070, D-072, D-076)."""
import importlib.util,re,os
D=os.path.dirname(os.path.abspath(__file__))
def L(n,f):
    s=importlib.util.spec_from_file_location(n,os.path.join(D,f));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
g=L('g','guion.py');p=L('p','plano.py')
R=2.45;t=0;H=[];m={};dur={};k=0;w=c=0
f=lambda x:f"{int(round(x)//60)}:{int(round(x))%60:02d}"
HK=r'cambió el caso|derecho a no declarar|participó activamente|Ese ADN señala|^Al final sabrás|alguien quiso que pareciera|^Aun así|revisará su coartada|^El jersey aún|^Eso sí|¿|^Pero|^Y aquí|^Y esto|^Para entender|^Porque hay algo|suscríbete|^Y ese ADN prueba|^Al final|^No lo era|Tenía somníferos|^En esa mezcla|^Allí|otra grieta|pudo no ser el único|^Escribir una nota'
for n,d,its in g.G:
    m.setdefault(n,t)
    for it in its:
        if isinstance(it,tuple):
            dd={'S':it[1],'L':it[1],'C':2.0}[it[0]];x='NEGRO' if it[0]!='C' else 'ANIM';dur[x]=dur.get(x,0)+dd;t+=dd;continue
        if it.startswith('En esa mezcla'): m['REV']=t
        if it.startswith('Y esto es lo que no'): m['NO']=t
        if re.search(HK,it): H.append((t,it))
        tp=p.P[k][0];k+=1;dd=len(it.split())/R+0.25;dur[tp]=dur.get(tp,0)+dd;t+=dd;w+=len(it.split());c+=len(it)
tot=t;prev=0;rows=[];mx=0
for x,it in H: rows.append(f"| {f(x)} | {100*x/tot:.0f} % | +{x-prev:.0f} s | {it} |");mx=max(mx,x-prev);prev=x
real=sum(dur.get(x,0) for x in('CC','MAPA','BANCO'))/tot*100
R_={'palabras':w,'caracteres':c,'total':f(tot),'IV':f(m['IV · EL JERSEY']),'IVpct':round(100*m['IV · EL JERSEY']/tot),'REV':f(m['REV']),'REVpct':round(100*m['REV']/tot),'NO':f(m['NO']),'judicial':round(100*(tot-m['III · LA REAPERTURA'])/tot),'real':round(real,1),'hueco_max':round(mx)}
if __name__=='__main__':
    print(R_); open(os.path.join(D,'mapa_retencion.md'),'w').write('| t | % | hueco | re-gancho |\n|---|---|---|---|\n'+'\n'.join(rows)+'\n')
