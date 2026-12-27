"""Lista (gratis) el catálogo de voces ya hechas."""
import json,os,sys,urllib.request,urllib.error
K=os.environ["GEMINI_API_KEY_FREE"].strip(); U="https://generativelanguage.googleapis.com/v1beta/"; o={}
for ruta in ("voices?page_size=1000","voices"):
    tk="";L=[]
    try:
        while True:
            j=json.load(urllib.request.urlopen(urllib.request.Request(U+ruta+(("&" if "?" in ruta else "?")+"page_token="+tk if tk else ""),headers={"x-goog-api-key":K}),timeout=60)); L+=j.get("voices",[]); tk=j.get("nextPageToken") or j.get("next_page_token") or ""; print({k:(v if not isinstance(v,list) else len(v)) for k,v in j.items()})
            if not tk or len(L)>9000: break
        o=L; break
    except urllib.error.HTTPError as e: print(ruta,e.code,e.read().decode(errors="replace")[:300])
print("voces",len(o)); os.makedirs(sys.argv[1],exist_ok=True); o=[v for v in o if v.get("language_code","").startswith("es")] or o; json.dump(o,open(sys.argv[1]+"/catalogo.json","w"),ensure_ascii=False)
