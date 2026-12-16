import json, urllib.request, re, pathlib
names=["Alamo Bowl","Citrus Bowl","ReliaQuest Bowl","Holiday Bowl","Gator Bowl","Pop-Tarts Bowl","Texas Bowl","Liberty Bowl","Music City Bowl","Duke's Mayo Bowl","Las Vegas Bowl","Sun Bowl","Pinstripe Bowl","Fenway Bowl","Military Bowl","Independence Bowl","Birmingham Bowl","Armed Forces Bowl","First Responder Bowl","Boca Raton Bowl","Gasparilla Bowl","New Orleans Bowl","Cure Bowl","Camellia Bowl","Frisco Bowl","New Mexico Bowl","Arizona Bowl","Hawaii Bowl","Famous Idaho Potato Bowl","Myrtle Beach Bowl","LA Bowl","68 Ventures Bowl","Salute to Veterans Bowl","Rate Bowl","GameAbove Sports Bowl","Bahamas Bowl"]
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read()
def norm(s): return re.sub('[^a-z0-9]','',s.lower())
out=pathlib.Path('logos/bowls');out.mkdir(parents=True,exist_ok=True)
for year in [2025,2024,2023,2026]:
    try:
        data=json.loads(get(f'https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard?dates={year}1201-{year+1}0119&groups=80&limit=100'))
    except Exception as e:
        print(e);continue
    for event in data.get('events',[]):
        for comp in event.get('competitions',[]):
            for note in comp.get('notes',[]):
                title=note.get('headline','')
                matches=[n for n in names if norm(n) in norm(title)]
                if not matches: continue
                name=max(matches,key=len)
                path=out/(re.sub('[^a-z0-9]+','-',name.lower())+'.png')
                if path.exists(): continue
                logos=note.get('logos',[]) or comp.get('logos',[])
                for logo in logos:
                    try:
                        raw=get(logo['href'])
                        if raw.startswith(b'\x89PNG\r\n\x1a\n'):
                            path.write_bytes(raw);print(name);break
                    except Exception as e: print(name,e)
# Fallback: use exact bowl-name matches from Wikimedia page lead images.
for name in names:
    path=out/(re.sub('[^a-z0-9]+','-',name.lower())+'.png')
    if path.exists(): continue
    try:
        import urllib.parse
        query=urllib.parse.urlencode({'action':'query','titles':name,'redirects':1,'prop':'pageimages','piprop':'original','pilicense':'any','format':'json'})
        data=json.loads(get('https://en.wikipedia.org/w/api.php?'+query))
        for page in data['query']['pages'].values():
            url=page.get('original',{}).get('source','')
            if 'logo' not in urllib.parse.unquote(url).lower(): continue
            raw=get(url)
            if raw.startswith(b'\x89PNG\r\n\x1a\n'):
                path.write_bytes(raw);print(name,'Wikipedia logo')
    except Exception as e: print(name,e)
print('Downloaded',len(list(out.glob('*.png'))),'of',len(names))
