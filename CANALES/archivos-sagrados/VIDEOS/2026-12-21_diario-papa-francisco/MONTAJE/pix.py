import json,os,sys,urllib.request,urllib.parse
K=os.environ["PIXABAY_API_KEY"]
Q={"N1":"notebook handwriting","N2":"old diary pages","BA":"buenos aires","V1":"vatican","SP":"st peters square","CA":"candles chapel","RO":"rosary","CR":"car night road","FI":"fire flames dark","CH":"santiago chile","DO":"dark church","VM":"virgin mary statue","PR":"praying hands","BK":"books bookstore","CO":"cardinal red","PE":"pen writing ink","WI":"window night rain","ST":"church stairs"}
cred={}
for k,q in Q.items():
    u=f"https://pixabay.com/api/videos/?key={K}&q={urllib.parse.quote(q)}&per_page=10&safesearch=true"
    d=json.loads(__import__("subprocess").check_output(["curl","-s",u]))
    hits=[h for h in d["hits"] if h["videos"]["large"]["width"]>=1920 and h["duration"]>=7] or d["hits"]
    if not hits: print(k,"none"); continue
    h=hits[0]; v=h["videos"]["large"] if h["videos"]["large"]["url"] else h["videos"]["medium"]
    __import__("subprocess").run(["curl","-s","-L","-o",f"broll/{k}.mp4",v["url"]],check=True); cred[k]=(h["user"],h["pageURL"],q)
    print(k,h["id"],h["duration"],h["user"])
json.dump(cred,open("broll/credits.json","w"),ensure_ascii=False)
