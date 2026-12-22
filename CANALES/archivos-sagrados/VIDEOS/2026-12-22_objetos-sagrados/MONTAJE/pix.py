import json,os,subprocess,urllib.parse
K=os.environ["PIXABAY_API_KEY"]
Q={"BK":"old manuscript book","MO":"monk candle","FI":"fire dark","VI":"vienna hofburg","TR":"old steam train","SA":"santiago de compostela cathedral","IN":"incense smoke church","TO":"tuscany hills","SW":"medieval sword","PR":"prague astronomical clock","PQ":"prague old town square","BU":"burgos cathedral","CL":"old clock mechanism","BE":"church bell"}
cred={}
for k,q in Q.items():
    d=json.loads(subprocess.check_output(["curl","-s",f"https://pixabay.com/api/videos/?key={K}&q={urllib.parse.quote(q)}&per_page=10&safesearch=true"]))
    hits=[h for h in d["hits"] if h["videos"]["large"]["width"]>=1920 and h["duration"]>=7] or d["hits"]
    if not hits: print(k,"none"); continue
    h=hits[0]; v=h["videos"]["large"] if h["videos"]["large"]["url"] else h["videos"]["medium"]
    subprocess.run(["curl","-s","-L","-o",f"broll/{k}.mp4",v["url"]],check=True); cred[k]=(h["user"],h["pageURL"],q); print(k,h["id"],h["user"])
json.dump(cred,open("broll/credits.json","w"),ensure_ascii=False)
