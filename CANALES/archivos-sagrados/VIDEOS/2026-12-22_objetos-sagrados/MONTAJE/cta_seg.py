import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import frames as F
B=os.path.dirname(os.path.abspath(__file__)); d=9.0; n=int(d*30)
base=F.tarjeta({'kind':'card','lines':['SUSCRÍBETE'],'size':160,'sub':['si te gustan los misterios contados sin trampas']})
base.save(f"{B}/ov/base_cta.png")
vf=f"[0:v]scale=2880:1620,zoompan=z='min(1+0.00015*on,1.04)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1920x1080:fps=30,format=yuv420p"
subprocess.run(["ffmpeg","-y","-v","error","-loop","1","-i",f"{B}/ov/base_cta.png","-filter_complex",vf,"-frames:v",str(n),"-c:v","libx264","-preset","veryfast","-crf","20",f"{B}/segs/s_cta.mp4"],check=True)
