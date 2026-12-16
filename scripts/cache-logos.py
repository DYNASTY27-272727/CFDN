import urllib.request, pathlib, concurrent.futures
pairs = [["ncaa",2483],["ncaa",204],["ncaa",264],["ncaa",265],["ncaa",30],["ncaa",26],["ncaa",24],["ncaa",25],["ncaa",278],["ncaa",21],["ncaa",23],["ncaa",62],["ncaa",16],["ncaa",12],["ncaa",9],["ncaa",68],["ncaa",252],["ncaa",254],["ncaa",328],["ncaa",38],["ncaa",36],["ncaa",2005],["ncaa",2751],["ncaa",2440],["ncaa",2439],["ncaa",167],["ncaa",251],["ncaa",245],["ncaa",2641],["ncaa",239],["ncaa",2628],["ncaa",2567],["ncaa",201],["ncaa",197],["ncaa",2305],["ncaa",2306],["ncaa",158],["ncaa",2449],["ncaa",2294],["ncaa",66],["ncaa",135],["ncaa",275],["ncaa",356],["ncaa",77],["ncaa",130],["ncaa",127],["ncaa",194],["ncaa",87],["ncaa",84],["ncaa",2509],["ncaa",333],["ncaa",2],["ncaa",61],["ncaa",59],["ncaa",57],["ncaa",52],["ncaa",2390],["ncaa",99],["ncaa",145],["ncaa",344],["ncaa",2633],["ncaa",238],["ncaa",96],["ncaa",97],["ncaa",228],["ncaa",2579],["ncaa",153],["ncaa",152],["ncaa",150],["ncaa",154],["ncaa",258],["ncaa",259],["ncaa",277],["ncaa",2026],["ncaa",151],["ncaa",2429],["ncaa",324],["ncaa",256],["ncaa",213],["ncaa",221],["ncaa",183],["ncaa",103],["ncaa",164],["ncaa",120],["ncaa",349],["ncaa",2426],["ncaa",218],["ncaa",41],["ncaa",113],["ncaa",2084],["ncaa",48],["ncaa",295],["ncaa",2006],["ncaa",2050],["ncaa",189],["ncaa",2117],["ncaa",2199],["ncaa",2309],["ncaa",193],["ncaa",195],["ncaa",2649],["ncaa",2711],["ncaa",2459],["ncaa",2132],["ncaa",8],["ncaa",2032],["ncaa",142],["ncaa",2623],["ncaa",235],["ncaa",2393],["ncaa",98],["ncaa",276],["ncaa",2335],["ncaa",2247],["ncaa",290],["ncaa",338],["ncaa",55],["ncaa",2653],["ncaa",5],["ncaa",6],["ncaa",2572],["ncaa",2655],["ncaa",248],["ncaa",242],["ncaa",249],["ncaa",2636],["ncaa",326],["ncaa",2534],["ncaa",2638],["ncaa",166],["ncaa",202],["ncaa",309],["ncaa",2433],["ncaa",2348],["ncaa",2116],["ncaa",58],["ncaa",2226],["ncaa",2229],["ncaa_conf",9],["ncaa_conf",17],["ncaa_conf",4],["ncaa_conf",5],["ncaa_conf",8],["ncaa_conf",1],["ncaa_conf",151],["ncaa_conf",15],["ncaa_conf",37],["ncaa_conf",12]]
def download(pair):
    folder, n = pair
    path = pathlib.Path(f'logos/{folder}/{n}.png')
    if path.exists(): return
    path.parent.mkdir(parents=True, exist_ok=True)
    for variant in ('500','500-dark'):
        try:
            req=urllib.request.Request(f'https://a.espncdn.com/i/teamlogos/{folder}/{variant}/{n}.png',headers={'User-Agent':'Mozilla/5.0'})
            with urllib.request.urlopen(req,timeout=25) as response: data=response.read()
            if not data.startswith(b'\x89PNG\r\n\x1a\n'): continue
            path.write_bytes(data)
            return
        except Exception: pass
    print('Missing',folder,n)
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool: list(pool.map(download,pairs))
missing=[p for p in pairs if not pathlib.Path(f'logos/{p[0]}/{p[1]}.png').exists()]
print('Downloaded or present:',len(pairs)-len(missing),'of',len(pairs))
