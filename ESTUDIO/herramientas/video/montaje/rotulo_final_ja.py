#!/usr/bin/env python3
"""Añade rótulo final ~1,5 s «VÍDEO COMPLETO EN EL CANAL» + título corto. uso: rotulo.py entrada salida "TITULO"""
import subprocess as sp, sys, os, json, tempfile, textwrap
F='/home/user/Estudio-youtube/ESTUDIO/herramientas/video/fuentes/'
i,o,tit=sys.argv[1],sys.argv[2],sys.argv[3]
pr=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration,bit_rate','-show_streams','-of','json',i]))
dur=float(pr['format']['duration']); vs=[s for s in pr['streams'] if s['codec_type']=='video'][0]
fps=eval(vs['r_frame_rate']); vbr=int(vs.get('bit_rate') or 900000)
CARD=1.5; X=0.3; nd=dur+CARD-X
td=tempfile.mkdtemp(dir=os.path.dirname(o))
last=os.path.join(td,'last.png')
sp.check_call(['ffmpeg','-v','error','-y','-ss',f'{dur*0.5:.2f}','-i',i,'-frames:v','1','-update','1',last])
l1=os.path.join(td,'l1.txt'); l2=os.path.join(td,'l2.txt')
open(l1,'w').write('VÍDEO COMPLETO EN EL CANAL')
L=tit.upper().split('|'); open(l2,'w').write('\n'.join(L))
nlin=len(L)
fa=f"alpha='min(1,max(0,(t-{X})/0.25))'"
card=(f"[1:v]scale=1080:1920,boxblur=40:3,eq=brightness=-0.32:saturation=0.6,"
      f"zoompan=z='1+0.0015*on':d=1:s=1080x1920:fps={fps},trim=duration={CARD},setpts=PTS-STARTPTS,"
      f"drawbox=x=0:y=0:w=iw:h=ih:color=0x0B1B2B@0.55:t=fill,"
      f"drawbox=x=140:y=880:w='min(800,800*max(0,(t-{X})/0.35))':h=6:color=0x3FD0FF:t=fill,"
      f"drawtext=fontfile={F}BarlowCondensed-ExtraBold.ttf:textfile={l1}:fontsize=92:fontcolor=0xFFB000:x=(w-tw)/2:y=760:{fa},"
      f"drawtext=fontfile={F}BarlowCondensed-Bold.ttf:textfile={l2}:fontsize=84:line_spacing=12:fontcolor=white:x=(w-tw)/2:y=930:text_align=C:{fa},"
      f"drawtext=fontfile={F}B612-Bold.ttf:text='JAGER AVIACIÓN':fontsize=44:fontcolor=0x3FD0FF:x=(w-tw)/2:y={960+nlin*98+40}:{fa},"
      f"format=yuv420p,fps={fps},settb=AVTB[c];"
      f"[0:v]fps={fps},format=yuv420p,settb=AVTB[v];[v][c]xfade=transition=fade:duration={X}:offset={dur-X:.3f}[vo];"
      f"[0:a]apad,atrim=0:{nd:.3f},afade=t=out:st={dur-0.6:.3f}:d=1.2[ao]")
br=min(int(vbr*1.05), int((6.2e6*8/nd)-200e3))
sp.check_call(['ffmpeg','-v','error','-y','-i',i,'-loop','1','-t',str(CARD+0.2),'-i',last,'-filter_complex',card,
  '-map','[vo]','-map','[ao]','-c:v','libx264','-preset','medium','-b:v',str(br),'-maxrate',str(int(br*1.4)),'-bufsize',str(br*2),
  '-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',o])
sp.call(['rm','-rf',td])
print(o, round(nd,2), os.path.getsize(o))
