"""Graba UNA vez cada voz con la clave que llega en CLAVE. Suma el gasto con un precio alto a propósito y se detiene antes del tope. Nunca imprime la clave."""
import base64,json,os,sys,urllib.request,urllib.error,wave,io
from pathlib import Path
G=json.load(open(Path(__file__).parent/"guion.json")); S=Path(sys.argv[1]); S.mkdir(parents=True,exist_ok=True); K=os.environ["CLAVE"].strip(); assert K,"sin clave"
def audio(o):
    if isinstance(o,dict):
        mt=str(o.get("mime_type") or o.get("mimeType") or "")
        if isinstance(o.get("data"),str) and (mt.startswith("audio") or o.get("type")=="audio"): return base64.b64decode(o["data"])
        o=list(o.values())
    if isinstance(o,list):
        for v in o:
            r=audio(v)
            if r: return r
def limpio(o):
    if isinstance(o,dict): return {k:limpio(v) for k,v in o.items() if k!="data"}
    return [limpio(v) for v in o] if isinstance(o,list) else o
gasto=0; reg={}; OK=0
for n in G["orden"]:
    p=G["personajes"][n]; texto="\n\n".join(t for _,t in p["lineas"]); espera=(len(texto)/9+len(p["lineas"])*1.2)*25*G["precio_salida_por_millon_usd"]/1e6
    if gasto+espera*1.3>G["tope_usd"]: print("me detengo antes del tope",n,gasto,espera); break
    cu={"model":G["modelo"],"input":[{"type":"user_input","content":[{"type":"text","text":texto,"annotations":[{"type":"speech_metadata","style":p["estilo"]}]}]}],"response_format":{"type":"audio"},"generation_config":{"speech_config":[{"voice":p["voz"]}]}}
    try: j=json.load(urllib.request.urlopen(urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/interactions",json.dumps(cu).encode(),{"Content-Type":"application/json","x-goog-api-key":K}),timeout=170))
    except urllib.error.HTTPError as e: print(n,e.code,e.read().decode(errors="replace")[:400].replace(K,"***"),flush=True); continue
    b=audio(j); us=limpio(j).get("usage") or limpio(j).get("usageMetadata") or {}
    if not b: print(n,"sin audio",str(limpio(j))[:400]); gasto+=(us.get("total_output_tokens") or 0)*G["precio_salida_por_millon_usd"]/1e6; continue
    f=S/f"{n}_g0.wav"
    if b[:4]==b"RIFF": f.write_bytes(b)
    else:
        with wave.open(str(f),"wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(b)
    seg=(len(b)-44)/48000; tk=max(seg*25,us.get("total_output_tokens") or 0); g=tk*G["precio_salida_por_millon_usd"]/1e6+(us.get("total_input_tokens") or 500)*G["precio_entrada_por_millon_usd"]/1e6; gasto+=g
    reg[n]={"segundos":round(seg,2),"tokens":us.get("total_tokens"),"gasto_usd":round(g,4)}; print(n,reg[n],flush=True)
reg["total_usd"]=round(gasto,4); json.dump(reg,open(S/"registro.json","w"),ensure_ascii=False,indent=1); print("gasto",round(gasto,4))
