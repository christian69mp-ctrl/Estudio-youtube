import json,os,subprocess,urllib.parse
K=os.environ["PIXABAY_API_KEY"]
Q={"VA":"valencia cathedral","LE":"leon spain cathedral","CH":"chalice","CU":"golden cup","CA":"candles church","BR":"bread wine table","PI":"pyrenees monastery","GO":"gold jewels","PA":"old parchment","CA2":"cairo","SE":"ship sea old","EG":"egypt desert","PR":"church interior gothic","KN":"medieval knight","SU":"sunset jerusalem","PG":"praying church"}
cred={}
for k,q in Q.items():
    d=json.loads(subprocess.check_output(["curl","-s",f"https://pixabay.com/api/videos/?key={K}&q={urllib.parse.quote(q)}&per_page=10&safesearch=true"]))
    hits=[h for h in d["hits"] if h["videos"]["large"]["width"]>=1920 and h["duration"]>=7] or d["hits"]
    if not hits: print(k,"none"); continue
    h=hits[0]; v=h["videos"]["large"] if h["videos"]["large"]["url"] else h["videos"]["medium"]
    subprocess.run(["curl","-s","-L","-o",f"broll/{k}.mp4",v["url"]],check=True); cred[k]=(h["user"],h["pageURL"],q); print(k,h["id"],h["user"])
json.dump(cred,open("broll/credits.json","w"),ensure_ascii=False)
