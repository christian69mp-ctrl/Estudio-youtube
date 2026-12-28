import json, subprocess, numpy as np, glob, os
from faster_whisper import WhisperModel
A='/home/user/Estudio-youtube/CANALES/jager-aviacion/VIDEOS/2026-12-28_haneda-jal516/AUDIO/'
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
out={}
for f in sorted(glob.glob(A+'H*.mp3')):
    b=os.path.basename(f)[:-4]
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout
    au=np.frombuffer(raw,np.float32)
    segs,_=m.transcribe(au,language='es',word_timestamps=True,vad_filter=False,beam_size=5)
    out[b]=[[w.word.strip(),round(w.start,3),round(w.end,3)] for s in segs for w in s.words]
    print(b,len(out[b]),flush=True)
json.dump(out,open(A+'palabras_whisper.json','w'),ensure_ascii=False)
print('ok')
