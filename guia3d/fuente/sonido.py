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

def chirp(f0,f1,d,cur=1,arm=(1,)): t=T(d); f=f0+(f1-f0)*(t/d)**cur; ph=2*np.pi*np.cumsum(f)/SR; return sum(np.sin(ph*(k+1))*v for k,v in enumerate(arm))
def soplo(d,lo,hi,pico=.6): t=T(d)/d; e=np.where(t<pico,(t/pico)**2,((1-t)/(1-pico))**1.5); return fil(g.normal(0,1,len(t)),lo,hi)*e
def pajaros(a,b,n,v,f=(2600,4100)):
    for t in g.uniform(a,b,n):
        d=.07+.05*g.random(); q=T(d); f0=g.uniform(*f)
        for k in range(int(g.integers(2,5))): pon(np.sin(2*np.pi*(f0*q+g.uniform(-4000,5000)*q*q))*np.sin(np.pi*q/d)**2,t+k*(d+.04),v,g.uniform(-.6,.6))
def boing(t,v=.2,f=190,d=.42): q=T(d); ph=2*np.pi*np.cumsum(f*(1+.45*np.exp(-q*3)*np.sin(2*np.pi*(9+16*q)*q)))/SR; pon((np.sin(ph)+.35*np.sin(2*ph))*np.exp(-q*6.5),t,v)
def pop(t,v=.2): pon(chirp(420,980,.07,.6)*np.exp(-T(.07)*28),t,v)
def oop(t,v): pon(golpe(.12,[(180,.6),(390,.4)],40,.35,2600),t,v)
def ola(t,d,v,p): pon(soplo(d,180,2600,.42),t,v,p); pon(soplo(d*.7,1500,7000,.35),t+d*.35,v*.35,-p)
def aleteo(t,n,v,dt=.13):
    for k in range(n): pon(soplo(.12,140,900,.4),t+k*dt,v*(1-.06*k),.2)
def grazn(t,v,d=.22): q=T(d); f=np.interp(q/d,[0,.3,1],[950,1500,800]); ph=2*np.pi*np.cumsum(f*(1+.05*np.sin(2*np.pi*70*q)))/SR; pon(fil(np.tanh(3*np.sin(ph))+.4*g.normal(0,1,len(q)),700,4200)*np.sin(np.pi*q/d)**.6,t,v,.25)
P=lambda w,d=0: next(p[0] for p in TI['palabras'] if p[2].strip('¿?¡!.,…').lower()==w and p[0]>=d)
# 1-2 puente
A0,A1=X['S1'][0],X['S2'][1]; amb(A0,A1,110,700,.030); amb(A0,A1,900,4000,.010); pajaros(A0,A1,9,.018)
pop(.06,.16); boing(X['S2'][0]-.02,.15,230); w=soplo(.22,500,3200,.6); pon(w,P('la',4.6)-.12,.05,.3); boing(5.98,.07,300,.3)
# 3-4 bus: motor, traqueteo
A0,A1=X['S3'][0],X['S4'][1]; q=T(A1-A0); mot=sum(np.sin(2*np.pi*f*q+.6*np.sin(2*np.pi*.7*q+k))*a for k,(f,a) in enumerate(((46,1),(69,.7),(92,.6),(138,.35),(184,.2)))); m=int(.12*SR); ev=np.ones(len(q)); ev[:m]=np.linspace(0,1,m); ev[-m:]=np.linspace(1,0,m); pon(mot*ev*(1+.2*np.sin(2*np.pi*11*q)),A0,.030); amb(A0,A1,200,1400,.030)
t=A0+.25
while t<A1-.2: pon(golpe(.10,[(240,.4),(610,.3)],55,.4,3000),t,.035*g.uniform(.5,1.2),g.uniform(-.5,.5)); t+=g.uniform(.22,.55)
for t in(A0+.95,A0+3.1,A0+5.0): pon(chirp(820,1130,.16,1,(1,.4))*np.sin(np.pi*T(.16)/.16),t,.010,.4)
for t,f in((A0+.02,370),(A0+.02,466)): pon(sum(np.sin(2*np.pi*f*k*T(.42))/k for k in(1,2,3,4))*np.minimum(1,np.minimum(T(.42)/.02,(.42-T(.42))/.05)),t,.030)
boing(P('segurísimo')-.12,.035,250)
# 5-12 Copán: monte, viento, grillo en el silencio
A0,A1=X['S5'][0],X['S12'][1]; amb(A0,A1,160,900,.022); amb(A0,A1,4200,7000,.0035); pajaros(A0,X['S6'][0],3,.018); pajaros(X['S8'][0],A1,16,.014)
pon(soplo(.5,200,2600,.5),A0-.12,.10)
for t0 in(X['S6'][0]+1.42,X['S6'][1]-.62+.12):
    for k in range(3): pon(np.sin(2*np.pi*4300*T(.045))*np.sin(np.pi*T(.045)/.045),t0+k*.062,.030,-.4)
# 7 transformación
t=X['S7'][0]; bu=t+1.52; boing(t+.10,.20,170,.45); pon(soplo(1.35,300,5200,.93),t+.25,.13)
for k in range(5): pon(soplo(.26,500+150*k,2600+500*k,.5),t+.45+.21*k,.045+.008*k,(-1)**k*.5)
pon(chirp(180,1250,1.15,1.6,(1,.3))*(T(1.15)/1.15)**1.3,t+.36,.055)
for k in range(34): u=g.uniform(t+.4,bu+1.1); f=g.choice([2093,2637,3136,3520,4186,5274]); pon(np.sin(2*np.pi*f*T(.35))*np.exp(-T(.35)*14),u,.018,g.uniform(-.8,.8))
pon(golpe(.7,[(58,1),(92,.6)],9,.5,2400),bu,.42); pon(soplo(.55,900,8000,.08),bu,.16); pop(bu+.03,.22); aleteo(bu+.12,6,.11); grazn(bu+.72,.045); grazn(bu+.98,.055,.28); oop(bu+.78,.12)
# 8 ala que señala; 9-12
aleteo(P('mira',20)-.05,2,.07); oop(X['S11'][0]+.05,.06); pon(soplo(.2,400,2400,.5),X['S11'][0]-.04,.05); aleteo(P('yo',27)-.1,2,.05); aleteo(P('comprueba')-.12,2,.06)
for k,f in enumerate((1568,2093)): pon(np.sin(2*np.pi*f*T(.6))*np.exp(-T(.6)*7),P('comprueba')-.05+.09*k,.050,.3)
# 13-14 playa
A0,A1=X['S13'][0],D; amb(A0,A1,120,520,.030); amb(A0,A1,700,3200,.016)
for t,d,v,p in((A0-.15,2.9,.060,-.4),(A0+2.2,3.0,.050,.3),(A0+4.5,2.9,.060,-.3),(A0+6.6,2.4,.050,.3)): ola(t,d,v,p)
for t in(A0+.20,A0+.55,A0+5.55,A0+5.85): pon(fil(chirp(1500,950,.26,1,(1,.6,.3)),700,5000)*np.sin(np.pi*T(.26)/.26),t,.012,.6)
aleteo(P('esta',43.9)-.12,2,.06); aleteo(fin('Esta')+.02,4,.07,.12); pop(fin('Esta')+.55,.13)
q=T(.55); pon(fil(g.normal(0,1,len(q)),500,2600)*(.5+.5*np.sign(np.sin(2*np.pi*(22+16*q)*q)))*np.sin(np.pi*q/.55),fin('Esta')+1.15,.045,-.3)
voz=rd('voz.wav'); voz=voz[:NN]; voz=np.pad(voz,((0,NN-len(voz)),(0,0))); mus=rd('../musica.wav')[:NN]; mus=np.pad(mus,((0,NN-len(mus)),(0,0)))
# voz pareja y con cuerpo
r=lambda x,m: np.sqrt(np.convolve((x**2).mean(1),np.ones(m)/m,'same')+1e-12)
for a,b,q in[(f[1],f[2],f[0]) for f in FR]: i,j=int((a-.02)*SR),int((b+.03)*SR); s=voz[i:j]; e=np.sqrt((s[np.abs(s).max(1)>.01]**2).mean()); m=int(.01*SR); ve=np.ones(len(s))*np.clip(.125/e,.5,2.5); voz[i:j]=s*ve[:,None]


e=r(voz,int(.06*SR)); hay=(e>.012).astype(float); k=int(.30*SR); hay=np.convolve(hay,np.ones(k)/k,'same'); duck=1-.50*np.clip(hay*1.6,0,1)
em=np.sqrt(np.convolve((mus**2).mean(1),np.hanning(int(.8*SR))/np.hanning(int(.8*SR)).sum(),'same')+1e-9); mus*=(np.clip((.055/np.maximum(em,.008))**.60,.45,2.6))[:,None]
fade=np.ones(NN); fade[-int(.35*SR):]=np.linspace(1,0,int(.35*SR))
for t0,t1,k_ in((P('segurísimo'),fin('¡Segur'),1.35),(P('¿cruzamos'.strip('¿')),P('medio'),1.30)): voz[int((t0-.02)*SR):int(t1*SR)]*=k_
mz=voz*1.08+mus*duck[:,None]*1.05+fx*np.maximum(duck,.6)[:,None]*1.0; mz*=fade[:,None]; print('pico',np.abs(mz).max(),'mus rms',np.sqrt((mus**2).mean()))
mz=np.tanh(mz*1.1)*.95
with wave.open('../mezcla0.wav','wb') as wv: wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((np.clip(mz,-1,1)*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i','../mezcla0.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000','../mezcla.wav'],check=True)
