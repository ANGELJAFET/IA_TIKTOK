"""Corta las líneas, cambia el tono de cada personaje, arma la pista y saca tiempos.json"""
import json,subprocess,numpy as np,wave,re
SRC='/mnt/project-files/video-ia-3d/voz/'; SR=48000; FPS=24; oido=json.load(open(SRC+'oido.json')); TONO={'angel':.915,'juanchi':1.17}; VEL={'angel':1.0,'juanchi':1.04}
def leer(n,q): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',SRC+n+'.wav','-af',f'aresample={SR},rubberband=pitch={TONO[q]}:tempo={VEL[q]}:formant=shifted:pitchq=quality,highpass=f=80','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
W={q:leer(q+'_g0',q) for q in TONO}
# toma, silencio antes, [(quién, texto, desde, hasta, silencio previo)], silencio después
P=[('S1',.30,[('angel','Juanchi,',0,.84,0),('angel','llévame a la playa más bonita de Honduras.',.84,3.60,.17)],.20),
('S2',.12,[('juanchi','¡Claro!',0,1.13,0),('juanchi','¡La playa de Copán!',1.135,2.95,.03)],.37),
('S3',.42,[('angel','¿Seguro que ahí hay playa?',3.82,5.95,0)],.12),
('S4',.10,[('juanchi','¡Segurísimo!',3.08,4.61,0),('juanchi','Olas, palmeras y coco helado.',4.61,7.25,.10)],.40),
('S5',1.9,[],0),
('S6',.45,[('angel','Juanchi…',6.1,7.05,0),('angel','aquí no hay mar.',7.55,8.78,.45)],.45),
('S7',3.0,[],0),
('S8',.30,[('juanchi','Pero mira qué bonitas piedras.',7.42,10.95,0)],.35),
('S9',.15,[('angel','¿Por qué me dijiste que había playa?',9.02,11.40,0)],.20),
('S10',.30,[('juanchi','Porque sonaba bien.',11.02,12.80,0),('juanchi','Yo respondo prediciendo palabras,',13.05,14.84,.30),('juanchi','y a veces invento sin darme cuenta.',14.84,17.2,.0)],.25),
('S11',.10,[('angel','¡Pero sonabas tan seguro!',11.55,13.75,0)],.15),
('S12',.20,[('juanchi','Sueno seguro hasta cuando me equivoco.',17.55,19.70,0),('juanchi','Por eso, comprueba antes de hacer maletas.',19.80,22.80,.25)],.40),
('S13',.92,[('angel','¿Cruzamos medio país…',13.95,15.85,0),('angel','y la playa estaba cerca de mi casa?',16.05,18.0,.10)],.26),
('S14',.25,[('juanchi','Esta sí la comprobé.',23.3,24.5,0)],2.1)]
def recorta(q,a,b):
    v=VEL[q]; x=W[q][int(a/v*SR):int(b/v*SR)]; h=int(.01*SR); e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); u=np.where(e>max(.012,e.max()*.045))[0]; i=max(0,u[0]-3)*h; j=min(len(x),(u[-1]+7)*h); return x[i:j].copy(),a/v+i/SR
t=0; pista=np.zeros(SR*90,np.float32); pal=[]; tomas=[]; frases=[]
for id_,antes,fr,desp in P:
    a0=t; t+=antes
    for q,tx,a,b,g in fr:
        t+=g; x,o0=recorta(q,a,b); n=int(.008*SR); x[:n]*=np.linspace(0,1,n); m=int(.04*SR); x[-m:]*=np.linspace(1,0,m); s=np.sqrt((x[np.abs(x)>.02]**2).mean()); x*=.13/s; i=int(t*SR); pista[i:i+len(x)]+=x; d=len(x)/SR; v=VEL[q]
        to=tx.split(); c=[w for w in oido[q+'_g0'] if a-.05<(w[1]+w[2])/2<b+.05]
        if len(c)==len(to): ti=[(min(d,max(0,w[1]/v-o0)),min(d,max(.02,w[2]/v-o0))) for w in c]; ti=[(ti[k][0] if k else 0,max(ti[k][1],ti[k][0]+.05)) for k in range(len(ti))]
        else: L=np.cumsum([0]+[len(re.sub(r'\W','',w))+1 for w in to]); ti=[(d*L[k]/L[-1],d*L[k+1]/L[-1]) for k in range(len(to))]; print('repartido',tx,len(c),len(to))
        frases.append((q,round(t,3),round(t+d,3),tx,id_)); [pal.append((round(t+u,3),round(t+w_,3),w,q)) for w,(u,w_) in zip(to,ti)]; t+=d
    t+=desp; t=np.ceil(t*FPS-1e-6)/FPS; tomas.append((id_,round(a0*FPS),round(t*FPS)))
DUR=t; pista=pista[:int(t*SR)]; NF=round(t*FPS)+1; env=np.array([np.sqrt((pista[max(0,int((f/FPS-.02)*SR)):int((f/FPS+.03)*SR)]**2).mean()+1e-9) for f in range(NF)])
VI={'a':(1,0),'á':(1,0),'e':(.62,0),'é':(.66,0),'i':(.34,0),'í':(.36,0),'o':(.74,.75),'ó':(.78,.75),'u':(.40,1),'ú':(.42,1),'m':(0,0),'b':(0,0),'p':(0,0),'v':(.06,0),'f':(.08,0),'y':(.25,0),'s':(.20,0),'l':(.3,0),'r':(.3,0),'d':(.24,0),'t':(.2,0),'n':(.2,0),'g':(.3,.2),'j':(.35,0),'c':(.25,0),'q':(.25,.4),'z':(.2,0),'ñ':(.2,0)}
bo={q:np.zeros((NF,2)) for q in W}
for a,b,w,q in pal:
    l=[c for c in w.lower() if c in VI]; l=[c for i,c in enumerate(l) if not(c=='u' and i and l[i-1]=='q')]; n=len(l)
    for f in range(int(a*FPS),min(NF,int(b*FPS)+2)):
        u=(f/FPS-a)/(b-a)*n-.5; v=np.zeros(2); s=0
        for i,c in enumerate(l): k=max(0,1-abs(u-i)/.9); v+=k*np.array(VI[c]); s+=k
        if s>0: bo[q][f]=np.maximum(bo[q][f],v/s)
for q in bo:
    m=np.percentile([env[f] for a,b,_,qq in pal if qq==q for f in range(int(a*FPS),int(b*FPS))],80); g=np.clip(env/m,0,1.15)**.55; bo[q][:,0]*=np.where(g>.32,g,0); k=np.array([.18,.64,.18]); bo[q]=np.stack([np.convolve(bo[q][:,j],k,'same') for j in(0,1)],1)
json.dump({'dur':DUR,'tomas':tomas,'palabras':pal,'frases':frases,'boca':{q:np.round(v,3).tolist() for q,v in bo.items()}},open('tiempos.json','w'),ensure_ascii=False)
with wave.open('voz.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(pista,-1,1)*32767).astype('<i2').tobytes())
for x in tomas: print(x,round((x[2]-x[1])/24,2))
print(DUR); [print(f[1],f[2],f[0],f[3]) for f in frases]
