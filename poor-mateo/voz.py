"""Voces finales. SOLO clave gratuita.
voz.py grabar SALIDA [mateo nati otras] : un pedido por nombre ; voz.py edge SALIDA : operador, sin cupo ; voz.py oir SALIDA
voz.py cortar SALIDA CARPETA : corta por frase y escribe tiempos.json ; voz.py medir SALIDA : compara cada frase con la muestra escogida"""
import base64,difflib,json,os,re,subprocess,sys,time,urllib.error,urllib.request,wave
from pathlib import Path
AQ=Path(__file__).parent; P=json.load(open(AQ/'pedidos.json')); URL="https://generativelanguage.googleapis.com/v1beta/interactions"; MOD="gemini-3.8-flash-tts"
def cuerpo(p,junto=False):
    if 'voces' in p: sc={"speakers":[{"speaker":q,"voice":v} for q,v in p['voces'].items()]}
    else: sc=[{"voice":p['voz']}]
    if junto: IT=[{"type":"text","text":"\n".join(x for t in p['turnos'] for _,x in t['partes']),"annotations":[{"type":"speech_metadata","style":p['turnos'][0]['estilo']}]}]
    else: IT=[{"type":"text","text":" ".join(x for _,x in t['partes']),"annotations":[{"type":"speech_metadata","style":t['estilo'],**({"speaker":t['quien']} if 'quien' in t else {})}]} for t in p['turnos']]
    return {"model":MOD,"input":[{"type":"user_input","content":IT}],"response_format":{"type":"audio"},"generation_config":{"speech_config":sc}}
def audio(o):
    if isinstance(o,dict):
        mt=str(o.get("mime_type") or o.get("mimeType") or "")
        if isinstance(o.get("data"),str) and (mt.startswith("audio") or o.get("type")=="audio"): return base64.b64decode(o["data"])
        o=list(o.values())
    if isinstance(o,list):
        for v in o:
            r=audio(v)
            if r: return r
PRECIO=(.5e-6,9e-6); TOPE=.12   # dolares por ficha de entrada y de audio, hasta el 31 dic 2026; tope que aprobo la persona
def grabar(sal,cu,pago=False,previo=0.):
    K=os.environ["GEMINI_API_KEY" if pago else "GEMINI_API_KEY_FREE"].strip(); G=previo; L=[]
    for n in cu:
        est=sum(len(x.split()) for t in P[n]['turnos'] for _,x in t['partes'])/2.6*25*PRECIO[1]*1.1
        if pago and G+est>TOPE: print(n,f'NO se pide: van {G:.4f} y faltaria {est:.4f}',flush=True); break
        for junto in ((False,True) if 'voz' in P[n] else (False,)):
            try:
                r=urllib.request.Request(URL,json.dumps(cuerpo(P[n],junto)).encode(),{"Content-Type":"application/json","x-goog-api-key":K}); j=json.load(urllib.request.urlopen(r,timeout=600)); b=audio(j); u=j.get('usage') or j.get('usageMetadata') or {}
                e_,o_=u.get('total_input_tokens',0),u.get('total_output_tokens',0); g=e_*PRECIO[0]+o_*PRECIO[1]; G+=g; L.append(dict(pedido=n,entrada=e_,salida=o_,usd=round(g,5))); print(n,L[-1],f'suma {G:.4f}',flush=True); json.dump(L,open(sal/'gasto.json','w'))
                if not b: print(n,'sin audio',json.dumps(j)[:500],flush=True); break
                if b[:4]==b"RIFF": (sal/f'{n}.wav').write_bytes(b)
                else:
                    with wave.open(str(sal/f'{n}.wav'),'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(b)
                print(n,'OK','junto' if junto else 'por turnos',flush=True); break
            except urllib.error.HTTPError as e:
                print(n,junto,e.code,e.read().decode(errors='replace')[:500],flush=True)
                if e.code==429: return
                if e.code!=400: break   # 400 = formato rechazado, no gasta cupo: prueba la otra forma
            except Exception as e: print(n,repr(e)[:300],flush=True); break
def edge(sal):
    import asyncio,edge_tts
    async def todo():
        for v in('en-US-AvaNeural','en-US-AndrewNeural'):
            for k,x in P['edge']: await edge_tts.Communicate(x,v,rate='+6%').save(str(sal/f"{k}.{v.split('-')[2][:4]}.mp3")); print(k,v,flush=True)
    asyncio.run(todo())
def pcm(f,sr):
    import numpy as np
    return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(f),"-ar",str(sr),"-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
def oir(sal):
    from faster_whisper import WhisperModel
    w=WhisperModel("medium",device="cpu",compute_type="int8"); R={}
    for f in sorted(sal.glob("*.wav")):
        s,_=w.transcribe(pcm(f,16000),language="en",word_timestamps=True,beam_size=5,condition_on_previous_text=False)
        R[f.stem]=[[x.word.strip(),round(x.start,2),round(x.end,2)] for g in s for x in g.words]; print(f.stem,' '.join(x[0] for x in R[f.stem]),flush=True)
    json.dump(R,open(sal/'oido.json','w'))
U={w:i for i,w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split())}; D={w:10*i+20 for i,w in enumerate('twenty thirty forty fifty sixty seventy eighty ninety'.split())}
def nor(p):
    """palabra -> lista de fichas, con los números iguales en letra o cifra"""
    o=[]
    for x in re.split(r'[-\s]+',p.lower().replace('%',' percent')):
        x=re.sub(r"[^a-z0-9]","",x)
        if not x: continue
        if x in U: v=U[x]
        elif x in D: v=D[x]
        elif x.isdigit(): v=int(x)
        else: o.append(x); continue
        if o and isinstance(o[-1],int) and o[-1]%10==0 and 20<=o[-1]<100 and 0<v<10: o[-1]+=v
        else: o.append(v)
    return [str(x) for x in o]
def alinear(partes,pal):
    """partes=[(clave,texto)], pal=[(palabra,a,b)] -> {clave:(a,b,fraccion hallada)}"""
    E=[(f,c) for c,x in partes for f in nor(x)]; O=[(f,a,b) for w,a,b in pal for f in nor(w)]; T={}; N={}
    for _,c in E: N[c]=N.get(c,0)+1
    for a,b,n in difflib.SequenceMatcher(None,[e[0] for e in E],[o[0] for o in O],autojunk=False).get_matching_blocks():
        for j in range(n): T.setdefault(E[a+j][1],[]).append(O[b+j][1:])
    return {c:(min(q[0] for q in v),max(q[1] for q in v),len(v)/N[c]) for c,v in T.items()}
def cortar(sal,car,grupos=None):
    import numpy as np
    car=Path(car); car.mkdir(parents=True,exist_ok=True); R=json.load(open(sal/'oido.json')); f=car/'tiempos.json'; TI=json.load(open(f)) if f.exists() else {}
    grupos=grupos or {n:[tuple(x) for t in P[n]['turnos'] for x in t['partes']] for n in('mateo','nati','otras') if n in R}; SR=24000
    def guarda(c,y):
        e=np.sqrt(np.array([(y[i:i+SR//24]**2).mean() if len(y[i:i+SR//24]) else 0 for i in range(0,len(y),SR//24)])); m=np.percentile(e,92)+1e-6; TI[c]=dict(d=round(len(y)/SR,3),env=[round(float(min(1,x/m)),2) for x in e])
        with wave.open(str(car/f'{c}.wav'),'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
    for n,pa in grupos.items():
        x=pcm(sal/f'{n}.wav',SR); A=alinear(pa,R[n]); K=[c for c,_ in pa]; print(n,'FALTAN',[c for c in K if c not in A],'dudosas',[c for c in A if A[c][2]<.6]); K=[c for c in K if c in A]
        h=int(.02*SR); en=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); nivel=np.sqrt((x[np.abs(x)>.01]**2).mean())
        def corte(a,b):  # punto más callado entre dos frases
            i,j=int(max(0,min(a,b)-.08)/.02),int((max(a,b)+.08)/.02)+1; return (i+int(np.argmin(np.convolve(en,np.ones(3)/3,'same')[i:j])))*.02
        B=[max(0,A[K[0]][0]-.12)]+[corte(A[p][1],A[q][0]) for p,q in zip(K,K[1:])]+[min(len(x)/SR,A[K[-1]][1]+.3)]
        for c,a,b in zip(K,B,B[1:]):
            y=x[int(a*SR):int(b*SR)].copy(); q=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y),h)]); on=np.where(q>max(.004,q.max()*.035))[0]
            if not len(on): print('vacía',c); continue
            y=y[max(0,on[0]*h-int(.03*SR)):min(len(y),(on[-1]+1)*h+int(.06*SR))]; r=int(.008*SR); y[:r]*=np.linspace(0,1,r); y[-r*3:]*=np.linspace(1,0,r*3); guarda(c,y*(.11/nivel))
    for m in sorted(sal.glob('*_v.AvaN.mp3')):
        y=pcm(m,SR); on=np.where(np.abs(y)>.01)[0]; y=y[max(0,on[0]-600):on[-1]+1200]; guarda(m.name.split('.')[0],y*(.11/np.sqrt((y[np.abs(y)>.01]**2).mean())))
    json.dump(TI,open(f,'w')); print(len(TI),'frases')
if __name__=='__main__':
    c=sys.argv[1]
    if c=='seco':
        for n in('mateo','nati','otras'): b=cuerpo(P[n]); print(n,len(b['input'][0]['content']),len(json.dumps(b)),b['generation_config'])
    else:
        s=Path(sys.argv[2]); s.mkdir(parents=True,exist_ok=True)
        if c=='grabar': grabar(s,sys.argv[3:] or ['mateo','nati','otras'])
        elif c=='pago': grabar(s,sys.argv[4:],True,float(sys.argv[3]))   # pago SALIDA GASTADO_ANTES nombres
        elif c=='cortar': cortar(s,sys.argv[3])
        else: {'edge':edge,'oir':oir}[c](s)
