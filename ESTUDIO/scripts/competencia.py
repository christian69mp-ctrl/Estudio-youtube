import json,urllib.parse,urllib.request,sys
B="https://www.googleapis.com/youtube/v3/"
def get(p,**k): return json.load(urllib.request.urlopen(B+p+"?"+urllib.parse.urlencode(k)))
for q in sys.argv[1:]:
    r=get("search",part="snippet",q=q,type="video",order="viewCount",maxResults=8,relevanceLanguage="es")
    ids=[i["id"]["videoId"] for i in r["items"]]
    vs=get("videos",part="snippet,statistics,contentDetails",id=",".join(ids))["items"]
    print(f"\n### {q}")
    for v in sorted(vs,key=lambda v:-int(v["statistics"].get("viewCount",0))):
        print(f'{int(v["statistics"].get("viewCount",0)):>9} | {v["contentDetails"]["duration"]:>9} | {v["snippet"]["channelTitle"][:22]:22} | {v["snippet"]["title"][:70]} | https://youtu.be/{v["id"]}')
