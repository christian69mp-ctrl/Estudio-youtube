"""Pista guía MUDA cronometrada por caracteres (Operaciones, 28/12; D-080: sin voz hasta el OK de Christian).
Calibrado con la voz real del piloto (Carmen, eleven_v4): 16,64 caracteres/s hablando y 0,48 s de mediana entre frases.
Genera AUDIO/guia/tiempos_guia.json con la MISMA estructura que AUDIO/voz/tiempos.json del piloto (por bloque: capitulo, dur, sr, frases[i, txt, ini, fin, pausa_previa]),
para montar ya y, el día de la voz, sustituirlo por tiempos.json real sin tocar el montaje. También escribe un WAV mudo por bloque."""
import importlib.util,os,json,subprocess
D=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(D,'..','AUDIO','guia')
s=importlib.util.spec_from_file_location('g',os.path.join(D,'guion.py'));g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
CPS=16.64;GAP=0.48;SR=44100
CLAVES=['0_gancho','1_notas','2_muro','3_reapertura','4_jersey','5_grietas','6_juicio','7_cierre']
res={};i=0
for clave,(nombre,desc,its) in zip(CLAVES,g.G):
    t=0.0;fr=[];pausa=0.0;marcas=[]
    for it in its:
        if isinstance(it,tuple):
            if it[0]=='S': pausa=max(pausa,it[1])
            else: marcas.append({'tipo':it[0],'valor':it[1],'antes_de':i})
            continue
        pp=pausa if fr else 0.0
        ini=t+(pp if pp else (GAP if fr else 0.0));fin=ini+len(it)/CPS
        fr.append({'i':i,'txt':it,'ini':round(ini,2),'fin':round(fin,2),'pausa_previa':pp});t=fin;pausa=0.0;i+=1
    dur=round(t+0.6,2)
    res[clave]={'capitulo':nombre,'dur':dur,'sr':SR,'frases':fr,'marcas':marcas,'guia':True}
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i',f'anullsrc=r={SR}:cl=mono','-t',str(dur),os.path.join(OUT,f'{clave}.wav')],check=True)
json.dump(res,open(os.path.join(OUT,'tiempos_guia.json'),'w'),ensure_ascii=False,indent=1)
tot=sum(v['dur'] for v in res.values())
print('bloques',len(res),'frases',i,'voz total',f"{int(tot//60)}:{tot%60:04.1f}",'(+ cartelas y logo en montaje)')
