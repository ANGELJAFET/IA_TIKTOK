"""tiempos de mentira mientras se graba la voz: python prov_e.py guion_e"""
import json,re,sys,wave,importlib,numpy as np
G=importlib.import_module(sys.argv[1]).G; t=0; T=[];F=[];P=[]
for id_,a,L,b in G:
    a0=t; t+=a
    for k,(q,x) in enumerate(L):
        if k: t+=.24
        s=t
        for w in x.split(): n=len(re.sub(r'\W','',w)); d=.105+.052*n; P.append((round(t,3),round(t+d,3),w,q)); t+=d+(.24 if w[-1] in '….,:' else 0)
        t=P[-1][1]; F.append((q,round(s,3),round(t,3),x,id_))
    t+=b; t=np.ceil(t*24)/24; T.append((id_,round(a0*24),round(t*24)))
json.dump({'dur':t,'tomas':T,'palabras':P,'frases':F},open('tiempos.json','w'),ensure_ascii=False)
w=wave.open('voz.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes(np.zeros(int(t*48000),'<i2').tobytes()); w.close(); print(round(t,1),' '.join('%s:%.1f'%(i,(b-a)/24) for i,a,b in T))
