import json,urllib.parse,urllib.request,datetime
B="https://www.googleapis.com/youtube/v3/"
def get(p,**k): return json.load(urllib.request.urlopen(B+p+"?"+urllib.parse.urlencode(k)))
seed="Yr1eUTyzGmg,0b94IN5ooK8,yT3kSUmDXvA,70rBC21ZM8c,yvmPei7E2Es"
chs={i["snippet"]["channelId"] for i in get("videos",part="snippet",id=seed)["items"]}
chs.add("UCzi_bThGpezNDd7tJ5yebww")  # Archivos Sagrados (@Archivosagrados69)
# archivos: search channel
for q in []:  # Archivos Sagrados: añadir su channelId cuando se conozca
    r=get("search",part="snippet",type="channel",q=q,maxResults=3)
    for i in r["items"]: 
        if "rchivo" in i["snippet"]["title"]: chs.add(i["snippet"]["channelId"])
tot=0
for c in get("channels",part="snippet,statistics,contentDetails",id=",".join(chs))["items"]:
    s=c["statistics"]; up=c["contentDetails"]["relatedPlaylists"]["uploads"]
    print(f'\n### {c["snippet"]["title"]} · subs {s.get("subscriberCount")} · vistas totales {s.get("viewCount")}')
    ids=[i["contentDetails"]["videoId"] for i in get("playlistItems",part="contentDetails",playlistId=up,maxResults=10)["items"]]
    for v in get("videos",part="snippet,statistics,contentDetails",id=",".join(ids))["items"]:
        d=v["contentDetails"]["duration"]; short="S" if ("M" not in d and "H" not in d) or d in("PT1M","PT1M1S") else "L"
        print(f'{int(v["statistics"].get("viewCount",0)):>6} | {short} | {v["snippet"]["publishedAt"][:10]} | {v["snippet"]["title"][:70]}')
