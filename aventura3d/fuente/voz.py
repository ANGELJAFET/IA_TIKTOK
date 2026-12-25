"""Corta la narración por tomas y saca tiempos.json y voz.wav"""
import json,subprocess,numpy as np,wave,re
SRC='/mnt/project-files/aventura-3d/voz/'; SR=48000; FPS=24; oido=json.load(open(SRC+'oido.json')); VEL={'lia':1.22,'abuelo':1.20}; TONO={'lia':1.03,'abuelo':.97}
def leer(q): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',SRC+q+'_g0.wav','-af',f'aresample={SR},rubberband=pitch={TONO[q]}:tempo={VEL[q]}:formant=preserved:pitchq=quality,highpass=f=75','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
W={q:leer(q) for q in VEL}; L,A='lia','abuelo'
H=.01; EN={q:np.convolve(np.array([np.sqrt((x[i:i+480]**2).mean()) for i in range(0,len(x)-480,480)]),np.ones(3)/3,'same') for q,x in W.items()}
def pega(q,t,lo,hi):  # al silencio más cercano
    v=VEL[q]; e=EN[q]; i0=max(0,int((t+lo)/v/H)); i1=min(len(e)-1,int((t+hi)/v/H)); i0=min(i0,i1); k=np.arange(i0,i1+1); c=e[i0:i1+1]/e.max()+.02*np.abs(k*H*v-t); return k[c.argmin()]*H*v
P=[('T01',.12,[(L,'En Comayagua,',0,1.0,0),(L,'el cielo queda tan bajito…',1.5,3.58,.20)],.12),
('T02',.08,[(L,'que hay que barrerlo.',3.58,5.02,0)],.30),
('T03',.08,[(L,'Ese es mi trabajo:',5.55,6.62,0),(L,'yo barro el cielo.',7.1,8.25,.18)],.28),
('T04',.05,[(L,'Quito telarañas,',8.93,10.3,0)],.05),('T05',.05,[(L,'sacudo nubes',10.44,11.78,0)],.0),('T06',.03,[(L,'y les saco brillo a las estrellas.',11.9,14.9,0)],.22),
('T07',.05,[(L,'Aquí los globos nunca se pierden,',15.0,17.95,0)],.0),('T08',.03,[(L,'y la ropa se cuelga de una nube.',18.0,20.45,0)],.28),
('T09',.06,[(L,'Lo pintó mi abuelo, antes de desaparecer.',20.7,23.8,0)],.22),('T10',.05,[(L,'Y solo dejó una regla:',24.0,26.6,0),(L,'la luna no se toca.',26.7,28.45,.12)],.45),
('T11',.15,[(L,'Pero les confieso algo.',28.6,30.52,0)],.20),('T12',.05,[(L,'Cada noche, a las doce,',31.0,32.85,0)],.18),('T13',.05,[(L,'alguien toca detrás de la luna.',33.2,36.32,0)],1.75),
('T14',.05,[(L,'Siempre tres golpes.',36.6,38.28,0)],.35),
('T15',.05,[(L,'Y cada noche hay una estrella menos.',38.4,41.12,0)],.25),('T16',.05,[(L,'Ya solo quedan nueve.',41.7,43.05,0)],.32),
('T17',.05,[(L,'Se lo dije a doña Berta, la guardiana del cielo.',43.5,46.37,0)],.10),('T18',.08,[(L,'«¡Detrás de la luna no hay nada!»',46.75,48.7,0)],.20),('T19',.06,[(L,'Y me quitó la escalera.',49.3,50.9,0)],.35),
('T20',.05,[(L,'Así que mi gallo Domingo y yo juntamos todas las sillas del pueblo…',51.42,55.6,0)],.18),('T21',.05,[(L,'y hasta la marimba.',56.2,57.35,0)],.45),
('T22',.05,[(L,'Domingo es un gallo raro:',57.5,59.45,0),(L,'nunca ha cantado.',59.85,61.1,.22)],.75),
('T23',.05,[(L,'Subimos más alto que el campanario.',61.4,63.62,0)],.12),('T24',.05,[(L,'Más alto que las nubes.',63.95,65.4,0)],.25),('T25',.15,[(L,'Y toqué la luna.',66.0,67.4,0)],.45),('T26',.10,[(L,'Se abrió… como una puerta.',67.75,70.05,0)],.55),
('T27',.25,[(L,'Detrás del cielo había otro mundo.',70.55,73.2,0)],.40),('T28',.05,[(L,'Cuerdas, engranajes,',73.95,75.98,0)],.10),('T29',.05,[(L,'un tambor para los truenos',76.75,78.8,0)],.42),('T30',.03,[(L,'y una caja de peces que decía: Yoro.',78.98,81.76,0)],.45),
('T31',.05,[(L,'Y el sol era un farol,',82.45,84.9,0)],.0),('T32',.03,[(L,'dormido debajo de una sábana.',84.95,87.25,0)],.35),
('T33',.05,[(L,'Cada estrella era un candil.',87.42,89.82,0)],.15),('T34',.05,[(L,'Y se estaban quedando sin gas.',90.12,91.85,0)],.50),
('T35',.05,[(L,'Entonces miré hacia abajo.',92.7,94.42,0)],.35),('T36',.10,[(L,'En la espalda del cielo había letras,',95.0,97.98,0),(L,'grandes como casas.',98.36,100.15,.15)],.30),('T37',.05,[(L,'Era la letra de mi abuelo.',100.42,102.25,0)],.50),
('T38',.20,[(A,'Afuera todo es hielo.',0,3.02,0)],.12),('T39',.05,[(A,'Nevó hasta en Choluteca.',3.1,5.12,0)],.30),('T40',.05,[(A,'Aquí les pinté un cielo.',5.7,8.45,0)],.30),('T41',.05,[(A,'No toquen la luna…',9.45,11.12,0)],.95),('T42',.10,[(A,'hasta que yo toque tres veces.',11.1,14.0,0)],.75),
('T43',.05,[(L,'Solo nos había llegado la mitad de la regla.',102.4,104.95,0)],.35),('T44',.05,[(L,'El que tocaba era mi abuelo,',105.6,108.72,0)],.0),('T45',.05,[(L,'avisando que el invierno ya se acabó.',108.92,111.0,0)],.45),
('T46',.08,[(L,'Abajo se apagó la última estrella.',111.6,114.55,0)],.25),('T47',.05,[(L,'Corrí a oscuras hasta la última puerta.',114.78,116.85,0)],.15),('T48',.10,[(L,'Y esta vez… toqué yo.',117.5,119.9,0)],3.35),('T49',.10,[(L,'Y abrí.',120.45,121.3,0)],.85),
('T50',.35,[(L,'Y vi algo que en mi pueblo no existe:',121.9,123.9,0),(L,'lejos.',124.75,125.65,.38)],1.05),
('T51',.05,[(L,'Domingo miró el sol,',126.35,127.5,0),(L,'el de verdad.',128.1,128.95,.20)],.35),('T52',.10,[(L,'Y por fin…',129.75,130.65,0),(L,'cantó.',131.1,131.8,.25)],2.25),
('T53',.05,[(L,'Mi abuelo tenía la barba hasta las rodillas,',132.6,134.95,0),(L,'y un martillo en la mano.',135.0,136.92,.03)],.25),('T54',.15,[(A,'Llevo años tocando.',17.05,18.8,0)],.75),
('T55',.05,[(L,'Pero detrás de él vi algo más.',137.15,139.8,0)],.30),('T56',.15,[(L,'El nuestro no era el único cielo.',140.32,142.25,0)],1.0),
('T57',.05,[(L,'Había uno sobre Gracias.',143.0,144.95,0)],.10),('T58',.05,[(L,'Uno sobre Choluteca.',145.42,147.0,0)],.08),('T59',.05,[(L,'Uno sobre Antigua,',147.22,148.75,0)],.05),('T60',.05,[(L,'sobre Suchitoto,',148.9,150.1,0),(L,'sobre Granada.',150.32,151.4,.08)],.35),
('T61',.05,[(L,'Y debajo de cada uno,',151.9,153.45,0),(L,'un pueblo entero que no sabe que ya amaneció.',154.15,156.8,.15)],.45),('T62',.08,[(L,'Por eso ahora yo también tengo un martillo.',157.35,159.4,0)],.65),
('T63',.35,[(L,'Así que si esta noche oyes tres golpes en el techo…',160.2,162.88,0)],1.75),('T64',.10,[(L,'no tengas miedo.',163.42,164.3,0),(L,'Ábreme.',164.95,165.65,.42)],1.9)]
def recorta(q,a,b):
    v=VEL[q]; x=W[q][int(a/v*SR):int(b/v*SR)]; h=int(.01*SR); e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); u=np.where(e>max(.004,e.max()*.035))[0]; i=max(0,u[0]-4)*h; j=min(len(x),(u[-1]+8)*h); return x[i:j].copy(),a/v+i/SR,e[0]/e.max(),e[-1]/e.max()
t=0; pista=np.zeros(SR*200,np.float32); pal=[]; tomas=[]; frases=[]
for id_,antes,fr,desp in P:
    a0=t; t+=antes
    for q,tx,a,b,g in fr:
        t+=g; a=pega(q,a,-.32,.10) if a else 0; b=pega(q,b,-.06,.34); x,o0,e0,e1=recorta(q,a,b); 
        if e0>.06 or e1>.06: print('CORTE',id_,tx,round(e0,3),round(e1,3))
        n=int(.012*SR); x[:n]*=np.linspace(0,1,n); m=int(.05*SR); x[-m:]*=np.linspace(1,0,m); s=np.sqrt((x[np.abs(x)>.015]**2).mean()); x*=.13/s; i=int(t*SR); pista[i:i+len(x)]+=x; d=len(x)/SR; v=VEL[q]; to=tx.split(); c=[w for w in oido[q+'_g0'] if a-.05<(w[1]+w[2])/2<b+.05]
        if len(c)==len(to): ti=[(min(d,max(0,w[1]/v-o0)),min(d,max(.02,w[2]/v-o0))) for w in c]; ti=[(ti[k][0] if k else 0,max(ti[k][1],ti[k][0]+.05)) for k in range(len(ti))]
        else: LL=np.cumsum([0]+[len(re.sub(r'\W','',w))+1 for w in to]); ti=[(d*LL[k]/LL[-1],d*LL[k+1]/LL[-1]) for k in range(len(to))]; print('repartido',tx,len(c),len(to))
        frases.append((q,round(t,3),round(t+d,3),tx,id_)); [pal.append((round(t+u,3),round(t+w_,3),w,q)) for w,(u,w_) in zip(to,ti)]; t+=d
    t+=desp*(.72 if desp<.7 else 1); t=np.ceil(t*FPS-1e-6)/FPS; tomas.append((id_,round(a0*FPS),round(t*FPS)))
pista=pista[:int(t*SR)]; json.dump({'dur':t,'tomas':tomas,'palabras':pal,'frases':frases},open('tiempos.json','w'),ensure_ascii=False)
with wave.open('voz.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(pista,-1,1)*32767).astype('<i2').tobytes())
print(' '.join(f'{x[0][1:]}:{(x[2]-x[1])/24:.1f}' for x in tomas)); print(t,round(t*24))
