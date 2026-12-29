"""Pruebas de voz en ingles (Poor Mateo). SOLO clave gratuita. Un pedido por pareja, 3 como maximo.
prueba.py seco | grabar SALIDA | oir SALIDA | cortar SALIDA"""
import base64,difflib,json,os,re,subprocess,sys,urllib.error,urllib.request,wave
from pathlib import Path
URL="https://generativelanguage.googleapis.com/v1beta/"; MOD="gemini-3.8-flash-tts"
CUENTA="young man in his twenties, natural American accent, excited, speaking rapidly, telling a friend a wild story"
HABLA="young man in his twenties, natural American accent, panicked and defensive, quick"
SECA="young woman in her twenties, natural American accent, dry, deadpan, annoyed with her ex"
L=[("Mateo",CUENTA,"This elevator just dropped two feet. And the only other person in here... is my ex."),
("Nati",SECA,"It was one inch."),("Mateo",HABLA,"Two feet!"),("Nati",SECA,"You always do this."),
("Mateo",CUENTA,"I'm Mateo. Poor Mateo. And ten minutes ago, I had a perfect plan."),
("Nati",SECA,"Were you closing the door on me?"),("Mateo",HABLA,"I was... waving."),
("Nati",SECA,"That was three tiers, Mateo."),("Mateo",HABLA,"It still has one."),
("Nati",SECA,"My charger. You swore you'd never seen it."),("Mateo",HABLA,"I'm seeing it right now for the first time."),
("Mateo",CUENTA,"Here's something I wish I'd known. In the U.S., that button almost never does anything. They just left the button there so you'd feel in charge.")]
PAREJAS=[("1","Puck","Kore"),("2","Fenrir","Leda"),("3","Zubenelgenubi","Aoede")]
def cuerpo(m,n):
    return "interactions",{"model":MOD,"input":[{"type":"user_input","content":[{"type":"text","text":t,"annotations":[{"type":"speech_metadata","speaker":q,"style":e}]} for q,e,t in L]}],"response_format":{"type":"audio"},"generation_config":{"speech_config":{"speakers":[{"speaker":"Mateo","voice":m},{"speaker":"Nati","voice":n}]}}}
def respaldo(m,n):
    return f"models/{MOD}:generateContent",{"contents":[{"parts":[{"text":t,"speechMetadata":{"speaker":q,"style":e}} for q,e,t in L]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"multiSpeakerVoiceConfig":{"speakerVoiceConfigs":[{"speaker":q,"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":v}}} for q,v in (("Mateo",m),("Nati",n))]}}}}
def audio(o):
    if isinstance(o,dict):
        mt=str(o.get("mime_type") or o.get("mimeType") or "")
        if isinstance(o.get("data"),str) and (mt.startswith("audio") or o.get("type")=="audio"): return base64.b64decode(o["data"])
        o=list(o.values())
    if isinstance(o,list):
        for v in o:
            r=audio(v)
            if r: return r
def grabar(sal):
    K=os.environ["GEMINI_API_KEY_FREE"].strip(); formas=[cuerpo,respaldo]
    for num,m,n in PAREJAS:
        for f in list(formas):
            ruta,cu=f(m,n)
            try:
                r=urllib.request.Request(URL+ruta,json.dumps(cu).encode(),{"Content-Type":"application/json","x-goog-api-key":K})
                j=json.load(urllib.request.urlopen(r,timeout=170)); b=audio(j)
                if not b: print(num,"sin audio",json.dumps(j)[:400],flush=True); break
                w=sal/f"pareja{num}.wav"
                if b[:4]==b"RIFF": w.write_bytes(b)
                else:
                    with wave.open(str(w),"wb") as x: x.setnchannels(1); x.setsampwidth(2); x.setframerate(24000); x.writeframes(b)
                print(num,m,n,"OK",f.__name__,flush=True); break
            except urllib.error.HTTPError as e:
                t=e.read().decode(errors="replace"); print(num,f.__name__,e.code,t[:400],flush=True)
                if e.code==400 and len(formas)>1: formas.remove(f); continue   # formato rechazado: no gasta cupo
                if e.code==429: return
                break
            except Exception as e: print(num,repr(e)[:300],flush=True); break
def oir(sal):
    import numpy as np; from faster_whisper import WhisperModel
    w=WhisperModel("medium",device="cpu",compute_type="int8"); R={}
    for f in sorted(sal.glob("pareja?.wav")):
        raw=subprocess.run(["ffmpeg","-v","error","-i",str(f),"-ar","16000","-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout
        s,_=w.transcribe(np.frombuffer(raw,np.float32),language="en",word_timestamps=True,beam_size=5,condition_on_previous_text=False)
        R[f.stem]=[[x.word.strip(),round(x.start,2),round(x.end,2)] for g in s for x in g.words]; print(f.stem," ".join(x[0] for x in R[f.stem]),flush=True)
    json.dump(R,open(sal/"oido.json","w"))
nor=lambda s:re.sub(r"[^a-z0-9]","",s.lower())
def tono(x,sr):
    import numpy as np
    r=[];n=int(.04*sr)
    for i in range(0,len(x)-n,n):
        y=x[i:i+n]-x[i:i+n].mean()
        if (y**2).mean()**.5<.02: continue
        a=np.correlate(y,y,"full")[n-1:]; lo,hi=int(sr/400),int(sr/70); k=lo+int(a[lo:hi].argmax())
        if a[k]>.45*a[0]: r.append(sr/k)
    return float(np.median(r)) if r else 0
def cortar(sal):
    import numpy as np
    R=json.load(open(sal/"oido.json"))
    esp=[(nor(p),i) for i,(_,_,t) in enumerate(L) for p in t.split() if nor(p)]
    for k,P in R.items():
        with wave.open(str(sal/f"{k}.wav")) as w: sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
        T={}
        for a,b,n in difflib.SequenceMatcher(None,[e[0] for e in esp],[nor(p[0]) for p in P],autojunk=False).get_matching_blocks():
            for j in range(n): T.setdefault(esp[a+j][1],[]).append(P[b+j][1:])
        V={i:(min(q[0] for q in v),max(q[1] for q in v)) for i,v in T.items()}; print(k,"faltan frases:",[i for i in range(len(L)) if i not in V])
        O=sorted(V); S={"Mateo":[],"Nati":[]}
        for z,i in enumerate(O):
            a=(V[O[z-1]][1]+V[i][0])/2 if z else 0; b=(V[i][1]+V[O[z+1]][0])/2 if z+1<len(O) else len(x)/sr
            a=max(a,V[i][0]-.25); b=min(b,V[i][1]+.35); c=x[int(a*sr):int(b*sr)]; q=L[i][0]; f=tono(c,sr)
            if i==2: continue   # "Two feet!" es muy corto para comprobar de quien es la voz: fuera de las muestras sueltas
            print(f"  {i:2} {q:5} {f:4.0f} Hz",("<- REVISAR, tono raro" if (q=="Nati" and 0<f<150) or (q=="Mateo" and f>230) else "")); S[q]+=[c,np.zeros(int(.25*sr))]
        for q,c in S.items():
            if c:
                with wave.open(str(sal/f"{q.lower()}-{k[-1]}.wav"),"wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.concatenate(c)*32767).astype(np.int16).tobytes())
if __name__=="__main__":
    c=sys.argv[1]
    if c=="seco":
        for n,m,v in PAREJAS: print(n,m,v,len(json.dumps(cuerpo(m,v))),len(json.dumps(respaldo(m,v))))
        print(sum(len(t.split()) for _,_,t in L),"palabras")
    else: s=Path(sys.argv[2]); s.mkdir(parents=True,exist_ok=True); {"grabar":grabar,"oir":oir,"cortar":cortar}[c](s)
