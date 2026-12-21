import sys,subprocess
from faster_whisper import WhisperModel
src,a,b,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-to",str(b),"-i",src,"-ac","1","-ar","16000","/tmp/claude-0/s/239389360154/scratchpad/shorts/_w.wav"],check=True)
m=WhisperModel('Systran/faster-whisper-small',device='cpu',compute_type='int8',download_root='/tmp/claude-0/s/239389360154/scratchpad/whisper')
import wave,numpy as np
wf=wave.open("/tmp/claude-0/s/239389360154/scratchpad/shorts/_w.wav");x=np.frombuffer(wf.readframes(wf.getnframes()),dtype=np.int16).astype(np.float32)/32768
segs,_=m.transcribe(x,language="es",word_timestamps=True,vad_filter=False)
W=[]
for s in segs:
    for w in s.words: W.append(f"{w.start+a:.2f}-{w.end+a:.2f} {w.word.strip()}")
open(out,"w").write(" ".join(W)); print(" ".join(W))
