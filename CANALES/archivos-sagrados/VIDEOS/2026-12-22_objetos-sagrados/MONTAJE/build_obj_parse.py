import sys
def parse(words):
    toks=words.split(); out=[]; i=0
    while i<len(toks):
        t=toks[i]; w=toks[i+1]; i+=2
        if '-' in t[1:]:
            a,b=t.split('-'); out.append([float(a),float(b),w])
        else: out.append([float(t),None,w])
    for k in range(len(out)):
        if out[k][1] is None: out[k][1]=out[k+1][0] if k+1<len(out) else out[k][0]+0.5
    return out
def ts(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
