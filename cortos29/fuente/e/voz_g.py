"""voz_t.py [--estimada]: corta las líneas grabadas, cambia el tono de cada uno, arma la pista y saca tiempos.json y voz.wav"""
import json,sys,re
from guion import P
G=[(i,0,a,[(q,0,t,(.55 if t=='levántese.' else .22) if k else 0) for k,(q,t) in enumerate(Q)],d) for i,a,Q,d in P]
EST='--estimada' in sys.argv; T0=open('/mnt/project-files/mundo-raro/los-tres-corazones/fuente/voz_j.py').read(); SR=48000; FPS=24
import numpy as np
if not EST:
    src=T0[T0.index('SRC='):T0.index('W={q:leer')].replace('/mnt/project-files/video-ia-3d/mensaje-a-la-novia/voz/','/mnt/project-files/mundo-raro/lia-3/voz/'); import subprocess,wave; exec(src)
    FIJO={'Con un susto.':(30.27,31.25),'Con pimienta.':(31.31,32.32),'Domingo…':(54.90,55.60),'levántese.':(56.22,57.06)}; TONO={'lia':1.03,'berta':.97}; VEL={'lia':1.20,'berta':1.12}; W={q:leer(q+'_g0',q) for q in TONO}; rc=T0[T0.index('def recorta'):T0.index('t=0; pista')]; exec(rc)
    def silencio(q,t,d,mx):
        """corre el corte hasta el primer silencio, para no morder la primera ni la última letra"""
        v=VEL[q]; x=W[q]; e=lambda u:np.sqrt((x[int(max(0,u)/v*SR):int(max(0,u)/v*SR)+int(.02*SR)]**2).mean()); L=[t+d*.01*k for k in range(int(mx/.01))]; E=[e(u) for u in L]; k=next((k for k,z in enumerate(E) if z<.006),int(np.argmin(E))); return max(0,L[k])
    lim=lambda s:re.sub(r'[^a-záéíóúñü0-9]','',s.lower()); CU={q:0 for q in TONO}; import difflib
    def ubica(q,tx):
        """busca las palabras de la frase en lo que se oyó, en orden"""
        o=oido[q+'_g0']; w=[lim(x) for x in tx.split() if lim(x)]; best=None
        for i in range(CU[q],min(len(o),CU[q]+14)):
            for n in range(max(1,len(w)-2),len(w)+3):
                r=difflib.SequenceMatcher(None,''.join(w),''.join(lim(x[0]) for x in o[i:i+n])).ratio()-.004*(i-CU[q])
                if best is None or r>best[0]: best=(r,i,min(len(o),i+n))
        r,i,j=best; CU[q]=j; a=o[i][1]; b=o[j-1][2]; ant=o[i-1][2] if i else 0; sig=o[j][1] if j<len(o) else b+1
        if r<.85: print('OJO',q,tx,round(r,2),[x[0] for x in o[i:j]])
        return max(0,a-min(.12,(a-ant)/2)),b+min(.30,(sig-b)/2),o[i:j]
t=0; pista=np.zeros(SR*110,np.float32); pal=[]; tomas=[]; frases=[]
for id_,lu,antes,fr,desp in G:
    a0=t; t+=antes
    for q,ln,tx,g in fr:
        t+=g; to=tx.split(); L=np.cumsum([0]+[len(re.sub(r'\W','',w))+1+(4 if w[-1] in'….,:' else 0) for w in to])
        if EST: d=L[-1]/15.5; ti=[(d*L[k]/L[-1],d*L[k+1]/L[-1]) for k in range(len(to))]
        else:
            a,b,c=ubica(q,tx); a_,b_=a,b; a=silencio(q,a,-1,.30); b=silencio(q,b,1,.30); (a,b)=FIJO.get(tx,(a,b)); E_=lambda u:20*np.log10(np.sqrt((W[q][max(0,int((u/VEL[q]-.02)*SR)):int((u/VEL[q]+.02)*SR)]**2).mean())+1e-6); (max(E_(a),E_(b))>-42) and print('BORDE',tx,round(a,2),round(b,2),round(E_(a)),round(E_(b))); (abs(a-a_)>.04 or abs(b-b_)>.04) and print('corrido',tx[:24],round(a-a_,2),round(b-b_,2)); x,o0=recorta(q,a,b); n=int(.008*SR); x[:n]*=np.linspace(0,1,n); m=int(.04*SR); x[-m:]*=np.linspace(1,0,m); s=np.sqrt((x[np.abs(x)>.02]**2).mean()); x*=.13/s; i=int(t*SR); pista[i:i+len(x)]+=x; d=len(x)/SR; v=VEL[q]
            if False:   # quita la respiración y acorta el silencio entre "Uno…" y "dos…"
                k=int(.02*SR); e=np.array([np.sqrt((x[z:z+k]**2).mean()) for z in range(0,len(x)-k,k)]); so=e>.016; q0=next(z for z in range(10,len(so)) if not so[z:z+15].any()); q1=max(z for z in range(15,len(so)) if so[z] and not so[z-15:z].any()); print('uno/dos',q0*.02,q1*.02)
                u=x[:(q0+3)*k]; r_=x[(q1-2)*k:]; h=int(.70*SR); x=np.concatenate([u,np.zeros(h,np.float32),r_]); d=len(x)/SR; z=(len(u)+h)/SR; ti=[(0,len(u)/SR),(z,d)]; pista[i:i+int(6*SR)]=0; pista[i:i+len(x)]=x
            elif len(c)==len(to): ti=[(min(d,max(0,w[1]/v-o0)),min(d,max(.02,w[2]/v-o0))) for w in c]; ti=[(ti[k][0] if k else 0,max(ti[k][1],ti[k][0]+.05)) for k in range(len(ti))]
            else: ti=[(d*L[k]/L[-1],d*L[k+1]/L[-1]) for k in range(len(to))]; print('repartido',tx,len(c),len(to))
        frases.append((q,round(t,3),round(t+d,3),tx,id_)); [pal.append((round(t+u,3),round(t+w_,3),w,q)) for w,(u,w_) in zip(to,ti)]; t+=d
    t+=desp; t=np.ceil(t*FPS-1e-6)/FPS; tomas.append((id_,round(a0*FPS),round(t*FPS)))
W={q:0 for q in('lia','berta')}
if EST:
    for a,b,_,_q in pal: i,j=int(a*SR),int(b*SR); pista[i:j]=.13*np.sin(np.arange(j-i)/40)
import wave; exec(T0[T0.index('DUR=t; pista'):])
