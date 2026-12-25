"""short2.py VIDEO_DIR MP4 salida ancla_ini ancla_fin "L1" "L2" → Short 9:16 a pantalla completa, subtítulos de UNA palabra (D-SUBS-2212), cierre «LO QUE PASÓ DESPUÉS…»."""
import sys,os,subprocess
vid,mp4,sal,a0,a1,l1,l2=sys.argv[1:8]
sys.path.insert(0,'/home/user/Estudio-youtube/ESTUDIO/herramientas/video/montaje'); sys.path.insert(0,vid+'/MONTAJE'); os.chdir(vid+'/MONTAJE')
import montar
L=montar.linea()
import re as _re
_IPA = _re.compile(r"[/ˈˌɒəʃʒθðŋɪʊæɑɔɛʌɜɐ]")
_malas = [w for w, *_ in L.words if _IPA.search(str(w))] + [x for x in (l1, l2) if _IPA.search(x)]
if _malas:
    sys.exit(f'PARADO: subtítulos con alfabeto fonético o «/»: {_malas[:5]}')
t0=max(0,L.t(a0)-0.25); t1=L.t(a1)-0.15
assert t1-t0<=59.5,(t0,t1)
out=f'{vid}/VERTICAL/SALIDA'; os.makedirs(out,exist_ok=True)
F='/usr/share/fonts/opentype/inter/Inter-Black.otf'
esc=lambda s:s.replace('\\','').replace(':','\\:').replace("'","\u2019").replace(',','\\,').replace('%','\\%')
d=t1-t0
fl=[f"[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.25[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2-60"]
fl.append(f"drawtext=fontfile={F}:text='{esc(l1)}':fontsize=76:fontcolor=white:borderw=6:bordercolor=black:x=(w-tw)/2:y=330")
fl.append(f"drawtext=fontfile={F}:text='{esc(l2)}':fontsize=80:fontcolor=0xFFD400:borderw=6:bordercolor=black:x=(w-tw)/2:y=430")
for w,s,e,_ in L.words:
    if e<=t0 or s>=t1: continue
    a=max(0,s-t0); b=min(d,e-t0)+0.05
    txt=esc(w.strip('.,;:¿?¡!«»"').upper())
    if not txt: continue
    fl.append(f"drawtext=fontfile={F}:text='{txt}':fontsize=130:fontcolor=white:borderw=10:bordercolor=black:x=(w-tw)/2:y=1270:enable='between(t,{a:.2f},{b:.2f})'")
s=d-6
fl.append(f"drawbox=x=0:y=1440:w=1080:h=260:color=0x0B0B0B@1:t=fill:enable='gte(t,{s:.2f})'")
fl.append(f"drawtext=fontfile={F}:text='LO QUE PASÓ DESPUÉS…':fontsize=58:fontcolor=0xFFD400:x=(w-tw)/2:y=1470:enable='gte(t,{s:.2f})'")
fl.append(f"drawtext=fontfile={F}:text='VÍDEO COMPLETO EN EL CANAL':fontsize=46:fontcolor=white:box=1:boxcolor=0xD7262E@0.95:boxborderw=20:x=(w-tw)/2:y=1580:enable='gte(t,{s:.2f})'[v]")
fc=','.join(fl)
open(f'{out}/{sal}.filtro.txt','w').write(fc)
subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t0:.2f}','-to',f'{t1:.2f}','-i',f'{vid}/MONTAJE/SALIDA/{mp4}','-filter_complex_script',f'{out}/{sal}.filtro.txt','-map','[v]','-map','0:a',
                '-c:v','libx264','-crf','28','-preset','medium','-maxrate','1500k','-bufsize','3000k','-c:a','aac','-b:a','112k','-movflags','+faststart',f'{out}/{sal}_VIGENTE_drive.mp4'],check=True)
print(sal, round(d,1),'s')
