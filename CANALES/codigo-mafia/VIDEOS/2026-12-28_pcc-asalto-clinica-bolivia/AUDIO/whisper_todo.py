import subprocess,numpy as np,json,glob,os
os.environ.setdefault('OMP_NUM_THREADS','4')
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8')
out={}
for f in sorted(glob.glob('b*.mp3')):
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
    a=np.frombuffer(b,np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(a,language='es',word_timestamps=True,beam_size=5)
    w=[]
    for s in segs:
        for x in s.words: w.append([x.word.strip(),round(x.start,2),round(x.end,2)])
    out[f]=w; print(f,len(w),flush=True)
json.dump(out,open('whisper_palabras.json','w'),ensure_ascii=False)
