"""Voces del capítulo 3D. SOLO clave gratuita de Gemini, y de respaldo edge-tts (gratis). Uso: grabar.py salida/ tomas"""
import asyncio, base64, json, os, subprocess, sys, urllib.error, urllib.request, wave
from pathlib import Path
G=json.load(open(Path(__file__).parent/"guion.json")); sal=Path(sys.argv[1]); sal.mkdir(parents=True,exist_ok=True); N=int(sys.argv[2])
CLAVE=os.environ.get("GEMINI_API_KEY_FREE","").strip(); URL="https://generativelanguage.googleapis.com/v1beta/"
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
    b=audio(json.load(urllib.request.urlopen(r,timeout=120)))
    if not b: raise RuntimeError("sin audio")
    return b
modelos=list(G["modelos"]); log={}
for k in range(N):
    for n,p in G["personajes"].items():
        for modelo in list(modelos):
            try:
                b=pedir(modelo,"\n\n".join(t for _,t in p["lineas"]),p); f=sal/f"{n}_g{k}.wav"
                if b[:4]==b"RIFF": f.write_bytes(b)
                else:
                    with wave.open(str(f),"wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(b)
                log[f.stem]=modelo; print(f.stem,"OK",modelo,flush=True); break
            except urllib.error.HTTPError as e:
                m=e.read().decode(errors="replace"); print(n,modelo,e.code,m[:300],flush=True)
                if e.code==429 and "per day" in m.lower(): modelos.remove(modelo)
            except Exception as e: print(n,modelo,str(e)[:200],flush=True)
import edge_tts
async def edge(t,v,f): await edge_tts.Communicate(t,v[0],pitch=v[1],rate=v[2]).save(str(f))
for n,p in G["personajes"].items():
    for i,t in p["lineas"]:
        try: asyncio.run(edge(t,p["edge"],sal/f"edge_{i}.mp3")); log[f"edge_{i}"]=p["edge"][0]
        except Exception as e: print("edge",i,e)
from faster_whisper import WhisperModel
w=WhisperModel("medium",device="cpu",compute_type="int8"); res={}
for f in sorted(sal.glob("*_g*.wav")):
    seg,_=w.transcribe(str(f),language="es",word_timestamps=True,beam_size=5,condition_on_previous_text=False)
    res[f.stem]=[[x.word.strip(),round(x.start,2),round(x.end,2),round(x.probability,2)] for s in seg for x in s.words]; print(f.stem," ".join(x[0] for x in res[f.stem]),flush=True)
json.dump({"modelos":log,"palabras":res},open(sal/"oido.json","w"),ensure_ascii=False)
