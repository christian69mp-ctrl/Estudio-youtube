import os,json,urllib.request,urllib.parse,time
K=os.environ['PIXABAY_API_KEY']; UA={'User-Agent':'Mozilla/5.0'}
Q={'A':['dark hospital corridor','hospital hallway night','soldier silhouette corridor','armed silhouette dark'],
   'B':['hospital room door','hospital bed dark','patient monitor dark','hospital room night']}
out=[]
for k,qs in Q.items():
    for q in qs:
        u='https://pixabay.com/api/?'+urllib.parse.urlencode(dict(key=K,q=q,image_type='photo',orientation='horizontal',per_page=8,safesearch='true',min_width=1920))
        for h in json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA)))['hits'][:5]:
            f=f"fotos/{k}_{h['id']}.jpg"
            time.sleep(1.5)
            if not os.path.exists(f): open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(h['largeImageURL'],headers=UA)).read())
            out.append(dict(f=f,q=q,tags=h['tags'],user=h['user'],page=h['pageURL']))
json.dump(out,open('fotos/catalogo.json','w'),indent=1); print(len(out))
