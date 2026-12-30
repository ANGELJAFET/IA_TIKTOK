"""La serenata. SOLO clave gratuita, 2 pedidos: Mateo (Fenrir, la letra alegre y llorando) y la ventana (risas y bravo).
voz_s.py grabar SALIDA [mateo relevo] ; voz_s.py oir SALIDA"""
import base64,json,os,subprocess,sys,urllib.error,urllib.request,wave
from pathlib import Path
URL="https://generativelanguage.googleapis.com/v1beta/interactions"; MOD="gemini-3.8-flash-tts"; AQ=Path(__file__).parent; G=json.load(open(AQ/'pedidos.json'))
def cuerpo(p):
    v=list(p['voces'].items()); una=len(v)==1
    c=[{"type":"text","text":t,"annotations":[{"type":"speech_metadata","style":e,**({} if una else {"speaker":q})}]} for q,e,t in p['lineas']]
    return {"model":MOD,"input":[{"type":"user_input","content":c}],"response_format":{"type":"audio"},"generation_config":{"speech_config":[{"voice":v[0][1]}] if una else {"speakers":[{"speaker":q,"voice":w} for q,w in v]}}}
def audio(o):
    if isinstance(o,dict):
        mt=str(o.get("mime_type") or o.get("mimeType") or "")
        if isinstance(o.get("data"),str) and (mt.startswith("audio") or o.get("type")=="audio"): return base64.b64decode(o["data"])
        o=list(o.values())
    if isinstance(o,list):
        for v in o:
            r=audio(v)
            if r: return r
def grabar(sal,L):
    K=os.environ["GEMINI_API_KEY_FREE"].strip()
    for n in L:
        try:
            r=urllib.request.Request(URL,json.dumps(cuerpo(G[n])).encode(),{"Content-Type":"application/json","x-goog-api-key":K}); j=json.load(urllib.request.urlopen(r,timeout=300)); b=audio(j)
            if not b: print(n,"sin audio",json.dumps(j)[:500],flush=True); continue
            if b[:4]==b"RIFF": (sal/f"{n}.wav").write_bytes(b)
            else:
                with wave.open(str(sal/f"{n}.wav"),"wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(b)
            print(n,"OK",j.get("usage"),flush=True)
        except urllib.error.HTTPError as e:
            print(n,e.code,e.read().decode(errors="replace")[:900],flush=True)
            if e.code==429: return
        except Exception as e: print(n,repr(e)[:300],flush=True)
def oir(sal):
    import numpy as np; from faster_whisper import WhisperModel
    w=WhisperModel("medium",device="cpu",compute_type="int8"); R={}
    for f in sorted(sal.glob("*.wav")):
        x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(f),"-ar","16000","-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32); s,_=w.transcribe(x,language="en" if f.stem=="mateo" else "es",word_timestamps=True,beam_size=5,condition_on_previous_text=False)
        R[f.stem]=[[q.word.strip(),round(q.start,2),round(q.end,2)] for g in s for q in g.words]; print(f.stem,' '.join(q[0] for q in R[f.stem]),flush=True)
    json.dump(R,open(sal/"oido.json","w"))
if __name__=='__main__':
    s=Path(sys.argv[2]); s.mkdir(parents=True,exist_ok=True); grabar(s,sys.argv[3:] or list(G)) if sys.argv[1]=='grabar' else oir(s)
