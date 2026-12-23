import sys,subprocess,numpy as np
def rd(f,ss,d,sr=8000):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',f,'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.int16).astype(np.float32)
src,dst,a,b=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
x=rd(src,a,min(8,b-a)); y=rd(dst,max(0,a-2),30)
x=np.abs(x); y=np.abs(y)
import numpy.fft as F
n=len(x)+len(y); c=np.fft.irfft(F.rfft(y,n)*np.conj(F.rfft(x,n)),n)[:len(y)-len(x)]
k=int(np.argmax(c)); print(round(max(0,a-2)+k/8000-a,3))
