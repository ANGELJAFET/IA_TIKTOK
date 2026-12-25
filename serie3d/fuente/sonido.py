"""Efectos hechos por código + mezcla con la voz y la música (la música baja cuando hablan)."""
import json,numpy as np,subprocess,wave
SR=48000; TI=json.load(open('tiempos.json')); D=TI['dur']; NN=int(D*SR); X={i:(a/24,b/24) for i,a,b in TI['tomas']}; FR=TI['frases']; ini=lambda t:next(f[1] for f in FR if f[3].startswith(t)); fin=lambda t:next(f[2] for f in FR if f[3].startswith(t))
g=np.random.default_rng(4); fx=np.zeros((NN,2))
def rd(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
def pon(x,t,v=1,p=0):
    i=int(t*SR); x=x[:max(0,NN-i)]; fx[i:i+len(x),0]+=x*v*(1-max(0,p)); fx[i:i+len(x),1]+=x*v*(1+min(0,p))
T=lambda d: np.arange(int(d*SR))/SR
def fil(x,lo,hi): F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); F*=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4); return np.fft.irfft(F,len(x))
def golpe(d,fs,dec,ru=.3,hi=1800): t=T(d); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*dec*(1+k*.5)) for k,(f,a) in enumerate(fs))+ru*fil(g.normal(0,1,len(t)),60,hi)*np.exp(-t*dec*2.2)
def metal(fs,dec,d=1): t=T(d); return sum(np.sin(2*np.pi*f*t+k)*np.exp(-t*dec*(1+.35*k))/(1+.4*k) for k,f in enumerate(fs))
def amb(a,b,lo,hi,v):
    n=int((b-a)*SR); x=fil(g.normal(0,1,n),lo,hi); x/=np.abs(x).max(); m=int(.15*SR); e=np.ones(n); e[:m]=np.linspace(0,1,m); e[-m:]=np.linspace(1,0,m); pon(x*e,a,v)
# calle: brisa, pájaros, gallo lejano
amb(0,X['T2'][1],120,900,.035)
for t in np.concatenate([g.uniform(0,X['T2'][1],16),g.uniform(X['T4'][0],X['T5'][1],6)]):
    d=.07+.05*g.random(); q=T(d); f0=2600+1500*g.random()
    for k in range(int(g.integers(2,5))): pon(np.sin(2*np.pi*(f0*q+g.uniform(-4000,5000)*q*q))*np.sin(np.pi*q/d)**2,t+k*(d+.04),.022,g.uniform(-.6,.6))
q=T(1.25); f=np.interp(q,[0,.15,.3,.55,.9,1.25],[520,700,640,860,820,430]); ph=2*np.pi*np.cumsum(f)/SR; ga=sum(np.sin(ph*k)/k for k in(1,2,3,4))*np.interp(q,[0,.04,.2,.24,.3,.95,1.25],[0,1,.8,.3,1,.8,0]); pon(fil(ga,400,2600),X['T2'][0]+2.3,.018,.5)
# tienda: refri y abanico
amb(X['T3'][0],D,55,150,.022); amb(X['T3'][0],D,300,1600,.006)
# pasos y bastón
def pasos(t0,t1,v):
    t=t0
    while t<t1:
        pon(golpe(.16,[(95,.7),(170,.3)],34,.35,1400),t,v,-.1); pon(golpe(.12,[(420,.5),(760,.35)],48,.15,3000),t+.24,v*.75,.1); pon(golpe(.16,[(88,.7),(160,.3)],34,.35,1200),t+.48,v*.9,.1); t+=.96
pasos(X['T2'][0]+.1,X['T2'][0]+3.6,.075); pasos(X['T4'][0]+.25,X['T4'][0]+4.4,.14)
pon(metal([2093,2637,4186,5274],5,1.4),X['T4'][0]+.12,.035,.2); pon(metal([1760,2217,3520],5,1.4),X['T4'][0]+.32,.028,.2)
# vaso, golpe en el mostrador, llave, celular
pon(golpe(.18,[(310,.5),(820,.4),(1500,.2)],38,.2,4000),fin('Tenga')+.05,.20)
g0=ini('¡Te lo')-.10; pon(golpe(.6,[(62,1),(118,.8),(205,.4)],13,.6,1500),g0,.62); pon(golpe(.15,[(520,.5),(1300,.4)],40,.3,4000),g0+.27,.12)
af=fin('Y usted')-.62; w=T(.28); pon(fil(g.normal(0,1,len(w)),500,3500)*np.sin(np.pi*w/.28)**2,af-.16,.05)
k_=fin('Solo saqué')-.32; pon(metal([2380,3710,5230,6890,8120],16,.6),k_,.10); pon(golpe(.14,[(260,.5),(640,.4)],36,.2,3000),k_,.22); pon(metal([2510,3900,5600],26,.3),k_+.07,.05)
for t in(ini('No le dije')+.15,ini('Solo saqué')-.25): pon(metal([3100,4650,6400,7700],22,.35),t,.022)
ca=ini('que sale')+.15+.31; pon(golpe(.2,[(230,.6),(540,.5),(980,.3)],34,.4,4500),ca,.34); pon(golpe(.12,[(300,.5),(760,.4)],44,.3,4500),ca+.12,.14)
for t in np.arange(X['T14'][0]+.1,X['T16'][0],.78): pon(golpe(.3,[(52,1),(70,.5)],18,.03,200),t,.17); pon(golpe(.3,[(48,1),(66,.5)],20,.03,200),t+.2,.11)
w=T(.5); pon(fil(g.normal(0,1,len(w)),250,2600)*(w/.5)**2.4,X['T17'][0]+.05,.10)
voz=rd('voz.wav'); voz=voz[:NN]; voz=np.pad(voz,((0,NN-len(voz)),(0,0))); mus=rd('../musica.wav')[:NN]; mus=np.pad(mus,((0,NN-len(mus)),(0,0)))
# voz pareja y con cuerpo
r=lambda x,m: np.sqrt(np.convolve((x**2).mean(1),np.ones(m)/m,'same')+1e-12)
for a,b,q in[(f[1],f[2],f[0]) for f in FR]: i,j=int((a-.02)*SR),int((b+.03)*SR); s=voz[i:j]; e=np.sqrt((s[np.abs(s).max(1)>.01]**2).mean()); m=int(.01*SR); ve=np.ones(len(s))*np.clip(.125/e,.5,2.5); voz[i:j]=s*ve[:,None]
eco=np.zeros_like(voz)
for d,v in((.021,.10),(.034,.07),(.053,.045)): k=int(d*SR); eco[k:]+=voz[:-k]*v
i3=int(X['T3'][0]*SR); voz[i3:]+=eco[i3:]
e=r(voz,int(.06*SR)); hay=(e>.012).astype(float); k=int(.30*SR); hay=np.convolve(hay,np.ones(k)/k,'same'); duck=1-.50*np.clip(hay*1.6,0,1)
em=np.sqrt(np.convolve((mus**2).mean(1),np.hanning(int(.8*SR))/np.hanning(int(.8*SR)).sum(),'same')+1e-9); mus*=(np.clip((.055/np.maximum(em,.008))**.60,.45,2.6))[:,None]
fade=np.ones(NN); fade[-int(.35*SR):]=np.linspace(1,0,int(.35*SR))
mz=voz*1.0+mus*duck[:,None]*1.05+fx*np.maximum(duck,.6)[:,None]*1.0; mz*=fade[:,None]; print('pico',np.abs(mz).max(),'mus rms',np.sqrt((mus**2).mean()))
mz=np.tanh(mz*1.1)*.95
with wave.open('../mezcla0.wav','wb') as wv: wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((np.clip(mz,-1,1)*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i','../mezcla0.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000','../mezcla.wav'],check=True)
