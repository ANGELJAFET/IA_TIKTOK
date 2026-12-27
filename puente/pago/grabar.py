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
gasto=0; reg={}
for n,v in G["voces"].items():
    if gasto+.03>G["tope_usd"]: print("me detengo antes del tope",gasto); break
    cu={"model":G["modelo"],"input":[{"type":"user_input","content":[{"type":"text","text":G["texto"],"annotations":[{"type":"speech_metadata","style":G["estilo"]}]}]}],"response_format":{"type":"audio"},"generation_config":{"speech_config":[{"voice":v}]}}
    try: j=json.load(urllib.request.urlopen(urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/interactions",json.dumps(cu).encode(),{"Content-Type":"application/json","x-goog-api-key":K}),timeout=170))
    except urllib.error.HTTPError as e: print(n,v,e.code,e.read().decode(errors="replace")[:400].replace(K,"***"),flush=True); continue
    b=audio(j); f=S/f"{n}_g0.wav"
    if b[:4]==b"RIFF": f.write_bytes(b)
    else:
        with wave.open(str(f),"wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(b)
    seg=(len(b)-44)/48000; us=limpio(j).get("usage") or limpio(j).get("usageMetadata"); tk=max(seg*32,(us or {}).get("total_output_tokens") or 0); g=tk*G["precio_salida_por_millon_supuesto_usd"]/1e6+400*G["precio_entrada_por_millon_supuesto_usd"]/1e6; gasto+=g
    reg[n]={"voz":v,"modelo":G["modelo"],"estilo":G["estilo"],"segundos":round(seg,2),"uso":us,"gasto_maximo_usd":round(g,4)}; print(n,v,reg[n],flush=True)
reg["total_maximo_usd"]=round(gasto,4); json.dump(reg,open(S/"registro.json","w"),ensure_ascii=False,indent=1); print("gasto maximo",gasto)
