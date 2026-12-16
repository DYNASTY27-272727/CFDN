import json, urllib.request, re, pathlib, time, urllib.error, io
from PIL import Image
names=["Alamo Bowl","Citrus Bowl","ReliaQuest Bowl","Holiday Bowl","Gator Bowl","Pop-Tarts Bowl","Texas Bowl","Liberty Bowl","Music City Bowl","Duke's Mayo Bowl","Las Vegas Bowl","Sun Bowl","Pinstripe Bowl","Fenway Bowl","Military Bowl","Independence Bowl","Birmingham Bowl","Armed Forces Bowl","First Responder Bowl","Boca Raton Bowl","Gasparilla Bowl","New Orleans Bowl","Cure Bowl","Camellia Bowl","Frisco Bowl","New Mexico Bowl","Arizona Bowl","Hawaii Bowl","Famous Idaho Potato Bowl","Myrtle Beach Bowl","LA Bowl","68 Ventures Bowl","Salute to Veterans Bowl","Rate Bowl","GameAbove Sports Bowl","Bahamas Bowl"]
def get(url):
    for attempt in range(3):
        try:
            return urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'CFDN fan dynasty asset cache/1.0 (GitHub DYNASTY27-272727/CFDN)'}),timeout=25).read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == 2: raise
            time.sleep(30*(attempt+1))
def norm(s): return re.sub('[^a-z0-9]','',s.lower())
out=pathlib.Path('logos/bowls');out.mkdir(parents=True,exist_ok=True)
for year in []:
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
# Batch metadata to avoid per-page API rate limits.
import urllib.parse
aliases={'Camellia Bowl':'Salute to Veterans Bowl','LA Bowl':'LA Bowl','Frisco Bowl':'Frisco Bowl'}
missing=[n for n in names if not (out/(re.sub('[^a-z0-9]+','-',n.lower())+'.png')).exists()]
for offset in range(0,len(missing),8):
    batch=missing[offset:offset+8]
    try:
        q=urllib.parse.urlencode({'action':'query','titles':'|'.join(batch),'redirects':1,'prop':'pageimages','piprop':'thumbnail|name','pithumbsize':400,'pilicense':'any','format':'json'})
        data=json.loads(get('https://en.wikipedia.org/w/api.php?'+q))['query']
        redirects={v['from']:v['to'] for v in data.get('normalized',[])+data.get('redirects',[])}
        pages={p['title']:p for p in data['pages'].values()}
        for name in batch:
            title=name
            for _ in range(5): title=redirects.get(title,title)
            page=pages.get(title,{})
            url=page.get('thumbnail',{}).get('source','')
            if not url or 'logo' not in page.get('pageimage','').lower(): continue
            try:
                raw=get(url)
                im=Image.open(io.BytesIO(raw)).convert('RGBA')
                im.thumbnail((500,500))
                im.save(out/(re.sub('[^a-z0-9]+','-',name.lower())+'.png'))
                print(name,flush=True)
            except Exception as e: print(name,e,flush=True)
            time.sleep(3)
    except Exception as e: print(batch,e,flush=True)
    time.sleep(10)
print('Downloaded',len(list(out.glob('*.png'))),'of',len(names),flush=True)
