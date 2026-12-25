"""Corta las tomas, arma la pista de voz y saca tiempos: palabras (subtítulos), bocas por cuadro y tomas."""
import json,subprocess,numpy as np,wave,re
SRC='/mnt/project-files/serie-3d/voz/'; SR=48000; FPS=24
oido=json.load(open(SRC+'oido.json'))
def leer(n): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',SRC+n+'.wav','-af','highpass=f=70','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
W={q:leer(q+'_g0') for q in('chepe','maynor','karla')}
# (quién, texto, desde, hasta, silencio antes)
P=[('T1',.30,[('chepe','Esta pulpería es mía.',0,2.42,0),('chepe','Pero hoy…',3.46,4.2,.42),('chepe','me van a echar de aquí.',5.1,6.9,.34)],.50),
('T2',.12,[('chepe','La levanté con mi esposa,',8.7,10.66,0),('chepe','hace cuarenta años.',10.98,13.14,.06)],.32),
('T3',.18,[('chepe','El muchacho que la atiende',14.2,15.68,0),('chepe','nunca me ha visto la cara.',16.08,17.76,.24)],.42),
('T4',.12,[('chepe','Por eso vine con mi ropa más vieja,',18.68,20.9,0),('chepe','para ver',21.56,22.24,.30),('chepe','cómo trata a la gente.',22.78,24.36,.18)],.55),
('T5',.40,[('chepe','Buenas, muchacho.',25.88,26.96,0),('chepe','¿Me regala un vasito de agua?',27.55,29.34,.35)],.35),
('T6',.55,[('maynor','Aquí no se regala nada, viejo.',0,1.68,0),('maynor','Si no trae pisto, váyase.',1.82,3.36,.22)],.45),
('T7',.75,[('karla','Tenga, don.',.10,.90,0),('karla','Yo se lo pago.',1.12,2.10,.35)],.55),
('T8',.30,[('maynor','¡Te lo descuento del sueldo!',3.9,5.04,0),('maynor','Y usted, ¡afuera!',5.64,6.62,.45),('maynor','Que me espanta a los clientes.',6.74,7.8,.18)],.55),
('T9',.60,[('chepe','Ya me voy.',30.68,31.34,0),('chepe','Solo dígame…',32.06,33.46,.55)],.12),
('T10',.10,[('chepe','¿Quién es la señora de esa foto?',33.62,36.02,0)],.40),
('T11',.45,[('maynor','¿Esa vieja?',8.62,9.4,0),('maynor','Ni sé.',9.58,10.64,.05),('maynor','Mañana la boto a la basura.',10.8,11.9,.20)],.50),
('T12',.90,[('chepe','Esa vieja…',37.25,38.16,0),('chepe','era mi Mercedes.',39.15,40.38,.75)],1.0),
('T13',.35,[('chepe','No le dije nada.',41.36,42.4,0),('chepe','Solo saqué mi llave.',43.22,44.49,.45)],.75),
('T14',1.75,[],0),
('T15',.25,[('karla','Don…',3.1,3.72,0),('karla','¿por qué usted sale en esa foto?',4.38,6.28,.45)],.30),
('T16',.30,[('maynor','¿Cómo…',12.58,13.1,0),('maynor','que sale en la foto?',13.48,14.51,.30)],.55),
('T17',3.6,[],0)]
GAN={'chepe':1.25,'maynor':.82,'karla':1.0}
t=0; pista=np.zeros(SR*90,np.float32); pal=[]; tomas=[]; frases=[]
for id_,antes,fr,desp in P:
    a0=t; t+=antes
    for q,tx,a,b,g in fr:
        t+=g; x=W[q][int(a*SR):int(b*SR)].copy(); n=int(.012*SR); x[:n]*=np.linspace(0,1,n); m=int(.03*SR); x[-m:]*=np.linspace(1,0,m); i=int(t*SR); pista[i:i+len(x)]+=x*GAN[q]; d=len(x)/SR
        to=tx.split(); c=[w for w in oido[q+'_g0'] if a-.12<(w[1]+w[2])/2<b+.12]
        if len(c)==len(to): ti=[(max(0,w[1]-a),min(d,w[2]-a)) for w in c]
        else:
            L=np.cumsum([0]+[len(re.sub(r'\W','',w))+1 for w in to]); ti=[(d*L[k]/L[-1],d*L[k+1]/L[-1]) for k in range(len(to))]; print('repartido',tx,len(c),len(to))
        frases.append((q,round(t,3),round(t+d,3),tx,id_))
        for w,(u,v) in zip(to,ti): pal.append((round(t+u,3),round(t+v,3),w,q))
        t+=d
    t+=desp; t=np.ceil(t*FPS-1e-6)/FPS; tomas.append((id_,round(a0*FPS),round(t*FPS)))
DUR=t; pista=pista[:int(t*SR)]
# bocas
NF=round(t*FPS)+1; env=np.array([np.sqrt((pista[max(0,int((f/FPS-.02)*SR)):int((f/FPS+.03)*SR)]**2).mean()+1e-9) for f in range(NF)])
VI={'a':(1,0),'á':(1,0),'e':(.62,0),'é':(.66,0),'i':(.34,0),'í':(.36,0),'o':(.74,.75),'ó':(.78,.75),'u':(.40,1),'ú':(.42,1),'m':(0,0),'b':(0,0),'p':(0,0),'v':(.06,0),'f':(.08,0),'y':(.25,0),'s':(.20,0),'l':(.3,0),'r':(.3,0),'d':(.24,0),'t':(.2,0),'n':(.2,0),'g':(.3,.2),'j':(.35,0),'c':(.25,0),'q':(.25,.4),'z':(.2,0),'ñ':(.2,0)}
bo={q:np.zeros((NF,2)) for q in W}
for a,b,w,q in pal:
    l=[c for c in w.lower() if c in VI]
    if w.lower().strip('¿?,.')in('que','quién','¿quién') and len(l)>1: l=[c for i,c in enumerate(l) if not(c=='u')]
    n=len(l)
    for f in range(int(a*FPS),int(b*FPS)+2):
        if f>=NF: continue
        u=(f/FPS-a)/(b-a)*n-.5; v=np.zeros(2); s=0
        for i,c in enumerate(l): k=max(0,1-abs(u-i)/.9); v+=k*np.array(VI[c]); s+=k
        if s>0: bo[q][f]=np.maximum(bo[q][f],v/s)
for q in bo:
    m=np.percentile([env[int(f*1)] for a,b,_,qq in pal if qq==q for f in range(int(a*FPS),int(b*FPS))],80); g=np.clip(env/m,0,1.15)**.55; bo[q][:,0]*=np.where(g>.32,g,0); 
    k=np.array([.18,.64,.18]); bo[q]=np.stack([np.convolve(bo[q][:,j],k,'same') for j in(0,1)],1)
json.dump({'dur':DUR,'tomas':tomas,'palabras':pal,'frases':frases,'boca':{q:np.round(v,3).tolist() for q,v in bo.items()}},open('tiempos.json','w'),ensure_ascii=False)
with wave.open('voz.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(pista,-1,1)*32767).astype('<i2').tobytes())
for x in tomas: print(x,round((x[2]-x[1])/24,2)); 
print(DUR); [print(f[1],f[2],f[0],f[3]) for f in frases]
