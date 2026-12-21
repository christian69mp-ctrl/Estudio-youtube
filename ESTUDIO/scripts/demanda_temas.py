import json,sys,urllib.parse,urllib.request
B="https://www.googleapis.com/youtube/v3/"
def get(u):
    return json.load(urllib.request.urlopen(u))
Q={
 "CM":["narcotráfico España detenidos","mafia España operación","narcolancha Guardia Civil","cártel España","blanqueo detenidos España"],
 "AVI":["accidente avión","incidente avión aterrizaje","aeropuerto emergencia","piloto avión","Air India 171"],
 "HP":["crimen España caso real","asesinato caso sin resolver España","true crime España"],
 "EXP":["qué pasaría si","ciencia curiosidades","espacio descubrimiento"],
 "ARCH":["Biblia descubrimiento arqueología","misterio religioso","Vaticano secreto"],
}
pa="2026-11-21T00:00:00Z"
for ch,qs in Q.items():
    rows={}
    for q in qs:
        u=B+"search?"+urllib.parse.urlencode(dict(part="id",type="video",q=q,order="viewCount",publishedAfter=pa,relevanceLanguage="es",regionCode="ES",maxResults=8,videoDuration="medium"))
        ids=[i["id"]["videoId"] for i in get(u).get("items",[])]
        if not ids: continue
        v=get(B+"videos?"+urllib.parse.urlencode(dict(part="statistics,snippet",id=",".join(ids))))
        for i in v["items"]:
            rows[i["id"]]=(int(i["statistics"].get("viewCount",0)),i["snippet"]["channelTitle"][:22],i["snippet"]["title"][:85],i["snippet"]["publishedAt"][:10])
    print("=====",ch)
    for r in sorted(rows.values(),reverse=True)[:12]:
        print(f"{r[0]:>9,} | {r[3]} | {r[1]} | {r[2]}")
