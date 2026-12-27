"""Lista (gratis) el catálogo de voces ya hechas."""
import json,os,sys,urllib.request,urllib.error
K=os.environ["GEMINI_API_KEY_FREE"].strip(); U="https://generativelanguage.googleapis.com/v1beta/"; o={}
for ruta in ("voices?pageSize=1000","voices"):
    tk="";L=[]
    try:
        while True:
            j=json.load(urllib.request.urlopen(urllib.request.Request(U+ruta+(("&" if "?" in ruta else "?")+"pageToken="+tk if tk else ""),headers={"x-goog-api-key":K}),timeout=60)); L+=j.get("voices",[]); tk=j.get("nextPageToken","")
            if not tk or len(L)>3000: break
        o=L; break
    except urllib.error.HTTPError as e: print(ruta,e.code,e.read().decode(errors="replace")[:300])
print("voces",len(o)); os.makedirs(sys.argv[1],exist_ok=True); json.dump(o,open(sys.argv[1]+"/catalogo.json","w"),ensure_ascii=False)
