"""Corta las frases, ajusta tono y ritmo, arma la pista y saca tiempos.json. Las tomas se cortan en palabras."""
import json,subprocess,numpy as np,wave,re,sys
SRC='/root/s/voz/'; SR=48000; FPS=24; oido=json.load(open(SRC+'oido.json')); TONO={'teo':1.055,'bruno':1.02,'ismael':.965}; VEL={'teo':1.12,'bruno':1.08,'ismael':1.08}
def leer(q): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',SRC+q+'_g0.wav','-af',f'aresample={SR},rubberband=pitch={TONO[q]}:tempo={VEL[q]}:formant=shifted:pitchq=quality,highpass=f=70','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
W={q:leer(q) for q in TONO}; t_,b_,i_='teo','bruno','ismael'
# id, quién, texto, desde, hasta, silencio previo
P=[('1a',t_,'Mi papá cazó al mismo monstruo durante quince años.',0,4.45,.25),('1b',t_,'Anoche lo encontró…',4.55,6.6,.10),('1c',t_,'en mi cuarto.',6.9,8.6,.05),('1d',t_,'Y el que tembló…',9.2,11.2,.18),('1e',t_,'fue él.',11.3,12.8,.05),
('2a',t_,'En San Lucero, cuando cumples quince,',13.5,16.2,.45),('2b',t_,'tu sombra despierta.',16.4,18.2,.05),('2c',t_,'Se levanta del suelo,',18.5,20.25,.12),('2d',t_,'se vuelve un animal…',20.4,21.75,.05),('2e',t_,'y te cuida toda la vida.',22.35,24.8,.05),('2f',t_,'La de Vera es un venado.',25.6,27.6,.25),('2g',t_,'La de Bruno, un jaguar.',28.0,31.1,.10),('2h',t_,'La mía…',31.25,32.6,.30),('2i',t_,'nunca despertó.',32.9,34.7,.25),
('3a',t_,'En el colegio me dicen el Apagado.',35.5,37.8,.40),('3b',b_,'¡Cuidado! ¡No le pisen la sombra!',0,3.7,.15),('3c',b_,'Ah, no… ¡si está apagada!',4.1,7.6,.55),
('4a',t_,'Mi papá es el jefe de los cazadores.',38.1,40.35,1.35),('4b',t_,'Atrapa sombras sin dueño.',40.6,42.9,.10),('4c',t_,'Sobre todo una:',43.0,44.2,.15),('4d',t_,'el Cadejo.',44.55,45.9,.05),('4e',t_,'La que destrozó media ciudad.',46.05,47.9,.10),('4f',t_,'En la cena casi no me mira.',48.6,50.5,.55),('4g',t_,'Solo apaga la lámpara que tengo detrás.',50.8,53.4,.15),('4h',t_,'Papá… ¿y si la mía no despierta?',53.75,56.5,.75),('4i',i_,'Mejor.',0,1.75,.85),
('5a',t_,'Esa noche me fui debajo del puente,',56.75,59.0,.90),('5b',t_,'a llorar donde nadie me viera.',59.3,61.3,.05),('5c',t_,'Y algo…',61.5,62.45,.45),('5d',t_,'lloró conmigo.',62.75,64.9,.35),('5e',t_,'Era el Cadejo.',65.05,66.4,.70),('5f',t_,'Debí correr.',66.5,67.6,.20),('5g',t_,'Pero estaba temblando.',67.75,69.6,.15),('5h',t_,'Más que yo.',69.8,71.0,.10),('5i',t_,'Tenía un corte recto. Como de tijera.',71.3,74.85,.35),('5j',t_,'Y a mí me ardió la cicatriz del talón.',75.15,77.42,.15),('5k',t_,'¿Tienes hambre?',77.45,78.85,.90),
('6a',t_,'Lo escondí debajo de mi cama.',78.95,80.9,1.00),('6b',t_,'No cabía.',81.25,82.8,.35),('6c',t_,'Comía pan dulce.',82.95,84.6,.45),('6d',t_,'Dormía a mis pies.',84.9,86.0,.15),('6e',t_,'Y lloraba si veía unas tijeras.',86.6,88.8,.20),
('7a',t_,'Al tercer día, Bruno me esperó en el callejón.',89.0,92.1,.55),('7b',b_,'Sin sombra… nadie te cuida.',7.9,12.2,.35),('7c',t_,'Y entonces…',92.3,93.5,.75),('7d',t_,'se apagaron las luces.',93.8,95.3,.70),('7e',t_,'No lo tocó.',95.5,96.95,2.30),('7f',t_,'Solo se paró detrás de mí.',97.1,98.7,.15),('7g',t_,'Por primera vez, alguien me cuidaba.',98.85,102.0,.55),
('8a',t_,'Pero Bruno habló.',102.3,104.0,.55),('8b',t_,'Y esa noche, mi papá subió con las tijeras de plata.',104.15,108.1,.15),('8c',i_,'Hijo… apártate.',1.85,4.4,.90),('8d',t_,'¡No! ¡Él me cuida a mí!',108.2,111.8,.10),('8e',t_,'Entonces lo vio bien.',112.1,114.7,.35),('8f',t_,'Y se le cayeron las tijeras.',114.95,117.0,.05),
('9a',i_,'Esa sombra… es tuya.',4.5,7.7,1.35),('9b',i_,'El día que naciste… ya venía despierta.',7.8,12.3,1.00),('9c',i_,'Me dio miedo.',12.5,13.75,.30),('9d',i_,'Y te la corté.',14.2,16.0,.25),('9e',t_,'No estaba destruyendo la ciudad.',117.2,119.2,1.30),('9f',t_,'Me estaba buscando.',119.5,121.2,.55),
('10a',t_,'Se acostó a mis pies…',121.4,122.9,.95),('10b',t_,'y encajó.',123.3,124.62,.50),('10c',t_,'Y esa noche, todas las sombras de San Lucero…',124.72,128.75,1.80),('10d',t_,'se arrodillaron.',129.0,130.6,.45),('10e',i_,'Por eso te la quité.',18.2,20.2,1.10)]
def pega(q,t,lo,hi):
    v=VEL[q]; x=W[q]; z=np.arange(max(.03,t+lo),t+hi,.01); e=[np.sqrt((x[max(0,int((s/v-.025)*SR)):int((s/v+.025)*SR)]**2).mean()+1e-12)+.0004*abs(s-t) if int((s/v+.02)*SR)<len(x) else 1 for s in z]; return float(z[int(np.argmin(e))])
P=[(i,q,tx,0 if a==0 else pega(q,a,-.34,.06),pega(q,b,-.08,.34),g) for i,q,tx,a,b,g in P]
def recorta(q,a,b):
    v=VEL[q]; x=W[q][int(a/v*SR):int(b/v*SR)]; h=int(.01*SR); e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); u=np.where(e>max(.008,e.max()*.045))[0]; i=max(0,u[0]-4)*h; j=min(len(x),(u[-1]+8)*h); return x[i:j].copy(),a/v+i/SR
t=0; pista=np.zeros(SR*200,np.float32); pal=[]; FR=[]; FI={}
for id_,q,tx,a,b,g in P:
    t+=g; x,o0=recorta(q,a,b); n=int(.008*SR); x[:n]*=np.linspace(0,1,n); m=int(.04*SR); x[-m:]*=np.linspace(1,0,m); s=np.sqrt((x[np.abs(x)>.02]**2).mean()); x*=(.13 if id_!='10e' else .115)/s; i=int(t*SR); pista[i:i+len(x)]+=x; d=len(x)/SR; v=VEL[q]; to=tx.split(); c=[w for w in oido[q+'_g0'] if a-.05<(w[1]+w[2])/2<b+.05]
    if len(c)==len(to): ti=[(min(d,max(0,w[1]/v-o0)),min(d,max(.02,w[2]/v-o0))) for w in c]; ti=[(ti[k][0] if k else 0,max(ti[k][1],ti[k][0]+.05)) for k in range(len(ti))]
    else: L=np.cumsum([0]+[len(re.sub(r'\W','',w))+1 for w in to]); ti=[(d*L[k]/L[-1],d*L[k+1]/L[-1]) for k in range(len(to))]; print('repartido',tx,len(c),len(to))
    FR.append((q,round(t,3),round(t+d,3),tx,id_)); FI[id_]=(t,t+d,[t+u for u,_ in ti]); [pal.append((round(t+u,3),round(t+w_,3),w,q)) for w,(u,w_) in zip(to,ti)]; t+=d
DUR=np.ceil((t+2.6)*FPS)/FPS
# tomas: (id, frase, palabra o 'f' (fin), corrimiento)
T=[('A1','1a',0,-9),('A2','1a',6,-.05),('A3','1b',0,-.06),('A4','1c',0,-.04),('A5','1d',0,-.08),
('B1','2a',0,-.30),('B2','2a',3,-.05),('B3','2b',0,-.05),('B4','2c',0,-.06),('B5','2d',0,-.05),('B6','2e',0,-.05),('B7','2f',0,-.12),('B8','2g',0,-.06),('B9','2h',0,-.15),('B10','2i',0,-.12),
('C1','3a',0,-.25),('C2','3b',0,-.08),('C3','3b','f',.05),('C4','3c',0,-.05),('C5','3c','f',.10),('C6','3c','f',.62),
('D1','4a',0,-.18),('D2','4b',0,-.05),('D3','4c',0,-.05),('D4','4e',0,-.06),('D5','4f',0,-.30),('D6','4g',0,-.08),('D7','4h',0,-.35),('D8','4h','f',.12),
('E1','5a',0,-.45),('E2','5b',0,-.05),('E3','5c',0,-.25),('E4','5d',0,-.12),('E5','5e',0,-.40),('E6','5f',0,-.08),('E7','5g',0,-.06),('E8','5i',0,-.18),('E9','5j',0,-.06),('E10','5j','f',.12),('E11','5k','f',.10),
('F1','6a',0,-.15),('F2','6b',0,-.22),('F3','6c',0,-.18),('F4','6d',0,-.07),('F5','6e',0,-.10),
('G1','7a',0,-.25),('G2','7b',0,-.18),('G3','7b','f',.05),('G4','7c',0,-.08),('G5','7d',0,-.35),('G6','7d','f',.18),('G7','7e',0,-1.0),('G8','7f',0,-.08),('G9','7g',0,-.25),
('H1','8a',0,-.25),('H2','8b',0,-.08),('H3','8b',6,-.05),('H4','8c',0,-.45),('H5','8d',0,-.06),('H6','8e',0,-.18),('H7','8f',0,-.05),
('I1','9a',0,-.75),('I2','9a','f',.10),('I3','9b',0,-.35),('I4','9c',0,-.12),('I5','9d',0,-.10),('I6','9e',0,-.55),('I7','9f',0,-.30),
('J1','10a',0,-.45),('J2','10b',0,-.25),('J3','10b','f',.15),('J4','10c',0,-.20),('J5','10d',0,-.25),('J6','10e',0,-.70),('J7','10e','f',.12)]
F0=[]
for id_,f,w,o in T: a,b,p=FI[f]; F0.append(max(0,round(((b if w=='f' else p[w])+o)*FPS)))
F0.append(round(DUR*FPS)); tomas=[(T[i][0],F0[i],F0[i+1]) for i in range(len(T))]
pista=pista[:int(DUR*SR)]; NF=F0[-1]+1; env=np.array([np.sqrt((pista[max(0,int((f/FPS-.02)*SR)):int((f/FPS+.03)*SR)]**2).mean()+1e-9) for f in range(NF)])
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
json.dump({'dur':DUR,'tomas':tomas,'palabras':pal,'frases':FR,'boca':{q:np.round(v,3).tolist() for q,v in bo.items()}},open('tiempos.json','w'),ensure_ascii=False)
with wave.open('voz.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(pista,-1,1)*32767).astype('<i2').tobytes())
print(' '.join(f'{i}:{(b-a)/24:.2f}' for i,a,b in tomas)); print('DUR',DUR,'tomas',len(tomas))
if 'c' in sys.argv:   # revisa que los cortes caigan en silencio
    for id_,q,tx,a,b,g in P:
        v=VEL[q]; x=W[q]; e=lambda s:20*np.log10(np.sqrt((x[max(0,int((s/v-.02)*SR)):int((s/v+.02)*SR)]**2).mean()+1e-9)+1e-9); 
        if max(e(a),e(b))>-42: print('OJO',id_,tx,round(e(a)),round(e(b)))
