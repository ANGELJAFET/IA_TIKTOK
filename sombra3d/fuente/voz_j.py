"""Corta las líneas, cambia el tono de cada personaje, arma la pista y saca tiempos.json"""
import json,subprocess,numpy as np,wave,re
SRC='/mnt/project-files/video-ia-3d/mensaje-a-la-novia/voz/'; SR=48000; FPS=24; oido=json.load(open(SRC+'oido.json')); TONO={'angel':.915,'juanchi':1.17,'juanchi2':1.17,'chepe':.97,'novia2':1.0}; VEL={'angel':1.06,'juanchi':1.08,'juanchi2':1.16,'chepe':1.16,'novia2':1.06}; FU={}; ff=lambda q:FU.get(q,q)
def leer(n,q): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',SRC+n+'.wav','-af',f'aresample={SR},rubberband=pitch={TONO[q]}:tempo={VEL[q]}:formant=shifted:pitchq=quality,highpass=f=80','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
W={q:leer(q+'_g0',q) for q in TONO}
# toma, silencio antes, [(quién, texto, desde, hasta, silencio previo)], silencio después
P=[('L',.15,[('angel','Mi novia no me habla desde ayer.',0,2.3,0),('angel','Y la culpa es de un pulpo.',2.35,5.6,.22),
('angel','Juanchi escribe los mensajes que a mí me dan pena.',6.4,8.95,.38),('angel','Ayer le pedí dos.',9.0,10.5,.12),('angel','Uno bonito para ella…',10.6,12.55,.12),('angel','y otro para don Chepe, el de la pulpería.',12.6,15.4,.12),
('juanchi','¡Listo! ¡Los dos mandados!',0,3.0,.30),('angel','Ella contestó esto.',16.2,18.6,.35),
('angel','Y desde entonces, don Chepe me sigue.',18.8,22.6,1.15),('angel','Crucé la calle.',22.8,24.1,.75),('angel','Cruzó la calle.',24.15,25.8,.45),
('angel','Me subí a una mototaxi.',26.0,27.62,.55),('chepe','¿Para dónde, mijo?',0,2.5,.60),
('angel','Corrí hasta el puente.',27.63,29.9,.75),('angel','¡Le juro que le pago!',29.95,31.75,1.45),
('angel','Juanchi… ¿cuál mensaje le mandaste a cada quién?',31.8,35.2,.75),('juanchi','Uy… eso no me lo dijiste.',3.4,6.9,.25),
('angel','¿Y por qué no preguntaste?',35.3,37.4,.12),('juanchi2','Cuando me falta un dato, a veces no pregunto…',0,4.95,.15),('juanchi2','¡lo invento!',5.0,7.6,.0),
('juanchi','¡Pero ahorita lo arreglo!',12.8,15.2,.45),('juanchi','¡Arreglado! Te esperan en Cedeño, a las seis.',15.4,19.9,5.3),('angel','¿Quién?',37.5,38.7,.15),('juanchi','Uy… no pregunté.',20.5,23.3,.35),
('angel','Y el que me esperaba…',38.8,40.45,1.0),('angel','era don Chepe.',40.5,42.1,.45),('angel','Con flores.',42.1,43.6,.35),
('chepe','Mijo… me llegó una carta preciosa.',3.4,7.6,.45),('chepe','Dice que mis ojos son de miel.',7.65,11.0,.15),
('chepe','Yo sé que no era para mí.',11.6,14.1,1.0),('chepe','Por eso lo busqué todo el día.',14.1,17.1,.05),('angel','Y se hizo a un lado.',43.75,45.7,.45),
('novia2','A mí me escribiste que me pagabas el viernes.',0,3.4,1.15),('novia2','Hoy es viernes.',5.3,8.7,.75),('chepe','A mí también me debe.',17.4,19.9,.75),('juanchi','La próxima, ponme los nombres.',23.7,27.2,.75)],2.0)]
def recorta(q,a,b):
    v=VEL[q]; x=W[q][int(a/v*SR):int(b/v*SR)]; h=int(.01*SR); e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); u=np.where(e>max(.012,e.max()*.045))[0]; i=max(0,u[0]-3)*h; j=min(len(x),(u[-1]+7)*h); return x[i:j].copy(),a/v+i/SR
t=0; pista=np.zeros(SR*100,np.float32); pal=[]; tomas=[]; frases=[]
for id_,antes,fr,desp in P:
    a0=t; t+=antes
    for q,tx,a,b,g in fr:
        t+=g; x,o0=recorta(q,a,b); n=int(.008*SR); x[:n]*=np.linspace(0,1,n); m=int(.04*SR); x[-m:]*=np.linspace(1,0,m); s=np.sqrt((x[np.abs(x)>.02]**2).mean()); x*=(.13 if q!='tel' else .10)/s; i=int(t*SR); pista[i:i+len(x)]+=x; d=len(x)/SR; v=VEL[q]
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
