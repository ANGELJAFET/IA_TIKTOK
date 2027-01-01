"""Feria en inglés. SOLO clave gratuita. grabar SALIDA nombres | edge SALIDA | oir SALIDA"""
import asyncio,base64,json,os,subprocess,sys,urllib.error,urllib.request,wave
from pathlib import Path
AQ=Path(__file__).parent; P=json.load(open(AQ/'pedidos.json')); URL="https://generativelanguage.googleapis.com/v1beta/interactions"
def audio(o):
    if isinstance(o,dict):
        mt=str(o.get("mime_type") or o.get("mimeType") or "")
        if isinstance(o.get("data"),str) and (mt.startswith("audio") or o.get("type")=="audio"): return base64.b64decode(o["data"])
        o=list(o.values())
    if isinstance(o,list):
        for v in o:
            r=audio(v)
            if r: return r
def grabar(sal,cu):
    K=os.environ["GEMINI_API_KEY_FREE"].strip()
    for n in cu:
        p=P[n]; c={"model":"gemini-3.8-flash-tts","input":[{"type":"user_input","content":[{"type":"text","text":p['junta'].join(x for _,x in p['lineas']),"annotations":[{"type":"speech_metadata","style":p['estilo']}]}]}],"response_format":{"type":"audio"},"generation_config":{"speech_config":[{"voice":p['voz']}]}}
        try:
            j=json.load(urllib.request.urlopen(urllib.request.Request(URL,json.dumps(c).encode(),{"Content-Type":"application/json","x-goog-api-key":K}),timeout=600)); b=audio(j)
            if not b: print(n,'sin audio',json.dumps(j)[:400],flush=True); continue
            f=sal/f'{n}.wav'
            if b[:4]==b"RIFF": f.write_bytes(b)
            else:
                with wave.open(str(f),'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(b)
            print(n,'OK',j.get('usage'),flush=True)
        except urllib.error.HTTPError as e:
            print(n,e.code,e.read().decode(errors='replace')[:400],flush=True)
            if e.code==429: return
        except Exception as e: print(n,repr(e)[:300],flush=True)
VO={'E1':('en-US-RogerNeural','-4%','+18Hz'),'E2':('en-GB-ThomasNeural','-6%','+12Hz'),'E3':('en-US-EricNeural','-12%','+40Hz'),'E4':('en-IE-ConnorNeural','-8%','+30Hz'),'E5':('en-US-SteffanNeural','-14%','+45Hz'),'Máquina':('en-US-ChristopherNeural','+6%','-14Hz'),'Señora':('en-US-JennyNeural','+10%','+0Hz'),'Señor':('en-US-EricNeural','+8%','+0Hz')}
def edge(sal):
    import edge_tts
    async def di(t,v,r,p,f):
        for k in range(4):
            try: await edge_tts.Communicate(t,v,rate=r,pitch=p).save(str(f)); print(f.name,flush=True); return
            except Exception as e: print(f.name,repr(e)[:200],flush=True); await asyncio.sleep(3)
    async def todo():
        for q,L in json.load(open(AQ/'sin-cupo.json')).items():
            for i,t in L:
                if q=='Todos': [await di(t,v,'+6%','+0Hz',sal/f'edge_{i}_{k}.mp3') for k,v in enumerate(('en-US-GuyNeural','en-US-AriaNeural','en-US-EricNeural','en-US-JennyNeural'))]
                else: await di(t,*VO[q],sal/f'edge_{i}.mp3')
    asyncio.run(todo())
def oir(sal):
    import numpy as np; from faster_whisper import WhisperModel
    w=WhisperModel("medium",device="cpu",compute_type="int8"); R=json.load(open(sal/'oido.json')) if (sal/'oido.json').exists() else {}
    for f in sorted(sal.glob("*.wav"))+sorted(sal.glob("edge_*.mp3")):
        if f.stem in R: continue
        x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(f),"-ar","16000","-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
        s,_=w.transcribe(x,language="en",word_timestamps=True,beam_size=5,condition_on_previous_text=False); R[f.stem]=[[q.word.strip(),round(q.start,2),round(q.end,2),round(q.probability,2)] for g in s for q in g.words]; print(f.stem,' '.join(q[0] for q in R[f.stem]),flush=True)
        json.dump(R,open(sal/'oido.json','w'),ensure_ascii=False)
if __name__=='__main__': s=Path(sys.argv[2]); s.mkdir(parents=True,exist_ok=True); grabar(s,sys.argv[3:]) if sys.argv[1]=='grabar' else {'edge':edge,'oir':oir}[sys.argv[1]](s)
