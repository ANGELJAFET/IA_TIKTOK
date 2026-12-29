"""voces sin cupo (edge-tts, gratis): python edge.py salida/   -> edge_ID.mp3 ; las de Todos salen edge_ID_1..4.mp3"""
import asyncio,json,sys,edge_tts; from pathlib import Path
S=json.load(open(Path(__file__).parent/'sin-cupo.json')); O=Path(sys.argv[1]); O.mkdir(exist_ok=True,parents=True)
VO={'Máquina':('es-MX-JorgeNeural','+4%','-14Hz'),'Señora':('es-HN-KarlaNeural','+8%','+0Hz'),'Señor':('es-HN-CarlosNeural','+8%','+0Hz')}
async def di(tx,v,r,p,f):
    for k in range(4):
        try: await edge_tts.Communicate(tx,v,rate=r,pitch=p).save(str(f)); print(f.name,flush=True); return
        except Exception as e: print(f.name,repr(e)[:200],flush=True); await asyncio.sleep(3)
async def todo():
    for q,L in S.items():
        for i,t in L:
            if q=='Todos': [await di(t,v,'+6%','+0Hz',O/f'edge_{i}_{k}.mp3') for k,v in enumerate(('es-HN-CarlosNeural','es-HN-KarlaNeural','es-MX-JorgeNeural','es-MX-DaliaNeural'))]
            else: await di(t,*VO[q],O/f'edge_{i}.mp3')
asyncio.run(todo())
