import json, time, urllib.request, urllib.parse, re, os
UA = {'User-Agent': 'EstudioDocBot/1.0 (https://www.youtube.com/@codigomafia69)'}
def get(u):
    time.sleep(1.1); return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60)
def api(base, **k):
    k['format'] = 'json'; return json.load(get(base + '/w/api.php?' + urllib.parse.urlencode(k)))
ES = 'https://es.wikipedia.org'
ART = {'AUDIENCIA': 'Audiencia Nacional (España)', 'INTERIOR': 'Ministerio del Interior (España)', 'BANCO_ESP': 'Banco de España',
       'PUERTO_BCN': 'Puerto de Barcelona', 'ESTREMERA': 'Centro Penitenciario Madrid VII', 'TIERRA': 'The Blue Marble', 'CGPJ': 'Consejo General del Poder Judicial'}
out = []
for code, t in ART.items():
    try:
        d = api(ES, action='query', titles=t, prop='images', imlimit=20, redirects=1)
        pg = list(d['query']['pages'].values())[0]; ims = [i['title'] for i in pg.get('images', []) if re.search(r'\.(jpe?g|png)$', i['title'], re.I) and not re.search(r'logo|escudo|flag|bandera|icon|commons|wiki', i['title'], re.I)][:4]
        if not ims: print('sin imágenes', code); continue
        info = api(ES, action='query', titles='|'.join(ims), prop='imageinfo', iiprop='url|extmetadata', iiurlwidth=2400)
        for p in info['query']['pages'].values():
            ii = (p.get('imageinfo') or [{}])[0]; m = ii.get('extmetadata', {})
            lic = m.get('LicenseShortName', {}).get('value', ''); art = re.sub('<[^>]+>', '', m.get('Artist', {}).get('value', ''))[:80]
            url = ii.get('thumburl') or ii.get('url')
            if not url or not re.search(r'CC|Public domain|Dominio público|PD', lic, re.I): print('salto', p['title'], lic); continue
            f = os.path.join('wiki', f"{code}_{len([o for o in out if o['code'] == code])}.jpg")
            open(f, 'wb').write(get(url).read())
            out.append(dict(code=code, titulo=p['title'], licencia=lic, autor=art, url=ii.get('descriptionurl'), file=f)); print('ok', code, p['title'], lic)
    except Exception as e:
        print('error', code, e)
json.dump(out, open('catalogo_wiki.json', 'w'), ensure_ascii=False, indent=1); print(len(out))
