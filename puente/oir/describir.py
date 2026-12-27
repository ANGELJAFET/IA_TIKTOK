"""Pide a Gemini (SOLO clave gratuita) que describa cómo narran: un video público de YouTube por su enlace y nuestra propia voz de prueba. No descarga ni guarda audio ajeno."""
import base64,json,os,sys,time,urllib.error,urllib.request
from pathlib import Path
P=Path(__file__).parent; J=json.load(open(P/"pedido.json")); K=os.environ["GEMINI_API_KEY_FREE"].strip(); U="https://generativelanguage.googleapis.com/v1beta/"
def pide(ruta,cu=None):
    r=urllib.request.Request(U+ruta,json.dumps(cu).encode() if cu else None,{"Content-Type":"application/json","x-goog-api-key":K}); return json.load(urllib.request.urlopen(r,timeout=90))
nom=[m["name"].split("/")[-1] for m in pide("models?pageSize=200")["models"] if "generateContent" in m.get("supportedGenerationMethods",[])]; print(nom)
MOD=[m for m in J["modelos"] if m in nom] or [m for m in nom if "flash" in m and not any(q in m for q in("tts","image","live","audio"))][:4]; print("uso",MOD)
o={}
for n,q in J["partes"].items():
    if "video" in q: a={"file_data":{"file_uri":q["video"]},"video_metadata":{"start_offset":q["de"],"end_offset":q["a"]}}
    elif "audios" in q: a=[{"inline_data":{"mime_type":"audio/mp3","data":base64.b64encode((P/x).read_bytes()).decode()}} for x in q["audios"]]
    else: a={"inline_data":{"mime_type":"audio/mp3","data":base64.b64encode((P/q["audio"]).read_bytes()).decode()}}
    for m in MOD*2:
        try:
            r=pide(f"models/{m}:generateContent",{"contents":[{"parts":[*(a if isinstance(a,list) else [a]),{"text":q["pregunta"]}]}],"generationConfig":{"temperature":.2}}); t="".join(x.get("text","") for x in r["candidates"][0]["content"]["parts"]); o[n]={"modelo":m,"texto":t}; print(n,m,t,flush=True); break
        except urllib.error.HTTPError as e: print(n,m,e.code,e.read().decode(errors="replace")[:400],flush=True); time.sleep(8)
        except Exception as e: print(n,m,str(e)[:400],flush=True)
S=Path(sys.argv[1]); S.mkdir(parents=True,exist_ok=True); json.dump(o,open(S/"descripcion.json","w"),ensure_ascii=False,indent=1)
