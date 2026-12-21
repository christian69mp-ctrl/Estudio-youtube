import json,os,sys,urllib.request,urllib.parse
K=os.environ["PIXABAY_API_KEY"]
Q={"N2":"black notebook","VM":"madonna statue church","CR":"driving at night car interior","ST":"airplane window clouds","EY":"eye close up dark","PG":"old book pages turning"}
cred={}
for k,q in Q.items():
    u=f"https://pixabay.com/api/videos/?key={K}&q={urllib.parse.quote(q)}&per_page=10&safesearch=true"
    d=json.loads(__import__("subprocess").check_output(["curl","-s",u]))
    hits=[h for h in d["hits"] if h["videos"]["large"]["width"]>=1920 and h["duration"]>=7] or d["hits"]
    if not hits: print(k,"none"); continue
    h=hits[0]; v=h["videos"]["large"] if h["videos"]["large"]["url"] else h["videos"]["medium"]
    __import__("subprocess").run(["curl","-s","-L","-o",f"broll/{k}.mp4",v["url"]],check=True); cred[k]=(h["user"],h["pageURL"],q)
    print(k,h["id"],h["duration"],h["user"])
old=json.load(open("broll/credits.json")); old.pop("CO",None); old.update(cred); json.dump(old,open("broll/credits.json","w"),ensure_ascii=False)
