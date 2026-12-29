"""Voces de la aventura 3D. Clave de PAGO autorizada por el dueño el 28 dic 9:24 PM solo para esta voz, y de respaldo edge-tts (gratis). Uso: grabar.py salida/ tomas"""
import time, base64, json, os, subprocess, sys, urllib.error, urllib.request, wave
from pathlib import Path
G=json.load(open(Path(__file__).parent/"guion.json")); sal=Path(sys.argv[1]); sal.mkdir(parents=True,exist_ok=True); N=int(sys.argv[2])
CLAVE=os.environ.get("CLAVE_VOZ","").strip(); URL="https://generativelanguage.googleapis.com/v1beta/"
def audio(o):
    if isinstance(o,dict):
        mt=str(o.get("mime_type") or o.get("mimeType") or "")
        if isinstance(o.get("data"),str) and (mt.startswith("audio") or o.get("type")=="audio"): return base64.b64decode(o["data"])
        o=list(o.values())
    if isinstance(o,list):
        for v in o:
            r=audio(v)
            if r: return r
def pedir(modelo,texto,p):
    if modelo.startswith("gemini-3.8"):
        ruta,cu="interactions",{"model":modelo,"input":[{"type":"user_input","content":[{"type":"text","text":texto,"annotations":[{"type":"speech_metadata","style":p["estilo"]}]}]}],"response_format":{"type":"audio"},"generation_config":{"speech_config":[{"voice":p["voz"]}]}}
    else:
        ruta,cu=f"models/{modelo}:generateContent",{"contents":[{"parts":[{"text":f"Lee en voz alta con este estilo: {p['estilo']}.\n\n{texto}"}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":p["voz"]}}}}}
    r=urllib.request.Request(URL+ruta,json.dumps(cu).encode(),{"Content-Type":"application/json","x-goog-api-key":CLAVE})
    j=json.load(urllib.request.urlopen(r,timeout=170)); b=audio(j); USO.append(j.get('usage') or j.get('usageMetadata')); print('USO',USO[-1],flush=True)
    if not b: raise RuntimeError("sin audio "+json.dumps(j)[:500])
    return b
def tono(f):
    import numpy as np
    w=wave.open(str(f)); r=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float); n=int(r*.05); R=[]; m=np.sqrt((x**2).mean())
    for i in range(0,len(x)-n,n//2):
        v=x[i:i+n]
        if np.sqrt((v**2).mean())<m*.5: continue
        v=(v-v.mean())*np.hanning(n); c=np.correlate(v,v,"full")[n-1:]; lo,hi=int(r/400),int(r/80); k=lo+c[lo:hi].argmax()
        if c[k]>.45*c[0]: R.append(r/k)
    return float(np.median(R))
OK_=False
modelos=list(G["modelos"]); log={}; GASTADO=set(); USO=[]
for k in range(N):
    for n,p in G["personajes"].items():
        if OK_ or (G.get("solo") and n not in G["solo"]): continue
        for modelo in [m for m in (p.get("modelos") or modelos) if m not in GASTADO]:
            try:
                b=pedir(modelo,p.get("junta","\n\n").join(t for _,t in p["lineas"]),p); f=sal/f"{n}_g{k}.wav"
                if b[:4]==b"RIFF": f.write_bytes(b)
                else:
                    with wave.open(str(f),"wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(b)
                log[f.stem]=modelo; h=tono(f); OK_=138<=h<=162; print(f.stem,"OK",modelo,"tono",round(h),flush=True); break
            except urllib.error.HTTPError as e:
                time.sleep(21)
                m=e.read().decode(errors="replace"); print(n,modelo,e.code,m[:300],flush=True)
                if e.code==429 and "per" in m.lower() and "day" in m.lower(): GASTADO.add(modelo)
            except Exception as e: print(n,modelo,str(e)[:600],flush=True)
json.dump(log,open(sal/"modelos.json","w")); json.dump(USO,open(sal/"uso.json","w"))
print("FALTAN",[n for n in G["personajes"] if f"{n}_g0" not in log])
