"""Efectos hechos por código + mezcla con voz y música de La niña que barre el cielo."""
import json,sys,numpy as np,subprocess,wave
SR=48000; TI=json.load(open('tiempos.json')); D=TI['dur']; NN=int(D*SR); X={i:(a/24,b/24) for i,a,b in TI['tomas']}; FR=TI['frases']; S=lambda i:X[i][0]; F=lambda i:X[i][1]; V=lambda i:[f for f in FR if f[4]==i]
def conv(x,k):
    n=len(x)+len(k)-1; L=2**int(np.ceil(np.log2(n))); y=np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(k,L),L)[:n]; o=(len(k)-1)//2; return np.maximum(y[o:o+len(x)],0)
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

def W(i,w): return next(p[0] for p in TI['palabras'] if S(i)-.01<=p[0]<F(i) and w in p[2].lower())
def toc(t,v,cueva=1,p=0,k=1):
    """Golpe de nudillo o martillo en un cielo de tablas: madera grave con eco."""
    for e,(d,a) in enumerate(((0,1),(.11,.30),(.23,.14))):
        if e and not cueva: break
        pon(golpe(.55,[(92*k,1),(171*k,.6),(318*k,.35),(702*k,.15)],13+3*e,.55,2600/(1+e)),t+d,v*a,p*(-1)**e)
def barre(t,d,v,p=0): pon(soplo(d,900,6500,.4),t,v,p); pon(soplo(d*.8,300,1500,.4),t+.03,v*.5,p)
def camp(t,v,f=392,d=3.2,p=.2): pon(metal([f*.5,f,f*1.19,f*1.5,f*2.0,f*2.67,f*3.01],1.4,d),t,v,p)
def tic(t,v,k): pon(golpe(.05,[(2300 if k%2==0 else 1750,1),(4100,.3)],95,.5,8000),t,v,.2)
def bril(t,n,d,v): 
    for k in range(n): f=g.choice([2093,2637,3136,3520,4186,5274]); pon(np.sin(2*np.pi*f*T(.45))*np.exp(-T(.45)*11),t+g.uniform(0,d),v,g.uniform(-.8,.8))
def viento(a,b,v,lo=150,hi=900):
    n=int((b-a)*SR); x=fil(g.normal(0,1,n),lo,hi); x/=np.abs(x).max(); q=np.arange(n)/SR; m=int(.25*SR); e=.65+.35*np.sin(2*np.pi*.33*q+g.uniform(0,6)); e[:m]*=np.linspace(0,1,m); e[-m:]*=np.linspace(1,0,m); pon(x*e,a,v)
def paso(t,v,p=0,hi=2200): pon(golpe(.12,[(130,.8),(260,.4)],42,.6,hi),t,v,p)
def nieve(t,v,p=0): pon(fil(g.normal(0,1,int(.16*SR)),900,6000)*np.exp(-T(.16)*20),t,v,p); pon(fil(g.normal(0,1,int(.12*SR)),300,1500)*np.exp(-T(.12)*25),t+.05,v*.7,p)
def cruj(t,d,v,f0=90,f1=150):
    """Madera o bisagra que cruje."""
    q=T(d); f=f0+(f1-f0)*np.sin(np.pi*q/d)**2; ph=np.cumsum(f)/SR; pul=(ph%1<.12).astype(float); x=fil(pul-pul.mean(),350,3200); x/=np.abs(x).max()+1e-9; pon(x*np.sin(np.pi*q/d)**.5,t,v,.15)
def quiq(t,v,D_=1.75):
    """Quiquiriquí: cuatro notas con garganta de gallo."""
    for a,d,f0,f1,f2 in((0,.17,620,860,800),(.20,.14,820,960,900),(.37,.20,900,1180,1100),(.60,D_-.60,1000,1330,700)):
        q=T(d); u=q/d; f=np.interp(u,[0,.22,.65,1],[f0,f1,f1*.97,f2])*(1+.018*np.sin(2*np.pi*27*q)); ph=2*np.pi*np.cumsum(f)/SR
        x=sum(np.sin(ph*k+.3*k)*a_ for k,a_ in((1,.6),(2,1),(3,.8),(4,.45),(5,.3),(6,.15))); x=np.tanh(1.3*x)+.12*fil(g.normal(0,1,len(q)),900,5000); e=np.minimum(1,np.minimum(q/.018,(d-q)/(.05 if d<.3 else .35))); x=fil(x*e,500,5200)
        for o,w,p in((0,1,0),(.19,.22,-.5),(.41,.13,.5),(.70,.07,-.4)): pon(x,t+a+o,v*w,p)
# 1. barrer el cielo
pajaros(0,F('T03'),7,.012); viento(0,F('T08'),.018)
for t in(.35,.98,1.62,2.25): barre(t,.42,.055,.2*(-1)**int(t*2))
for t in(.12,.62): barre(S('T02')+t,.40,.05)
for t in(.25,.85,1.45): barre(S('T03')+t,.40,.045)
barre(S('T04')+.35,.55,.05,-.3); pon(fil(g.normal(0,1,int(.4*SR)),2500,9000)*np.exp(-T(.4)*9),S('T04')+.75,.02)
for t in(.28,.72): t+=S('T05'); pon(golpe(.30,[(75,.8),(120,.5)],16,.8,900),t,.20); pon(soplo(.4,300,2500,.15),t,.09)
for k in range(4): barre(S('T06')+.15+.36*k,.22,.025,.3)
bril(S('T06')+.2,14,1.6,.020)
for t in(.35,.8,1.3): pon(golpe(.10,[(420,.6),(880,.3)],40,.2,3000),S('T07')+t,.05)
for t in(.2,.9): pon(soplo(.35,200,1400,.4),S('T08')+t,.05,.3)
# 2. secreto
viento(S('T09'),F('T10'),.016); viento(S('T11'),F('T16'),.024,120,600); cruj(S('T12')-.25,.3,.010)
for k in range(9): tic(S('T11')+.12+.25*k+(S('T12')-S('T11'))%.25,.022,k)
for k in range(6): tic(S('T12')+.02+.25*k,.05,k)
camp(S('T12')+1.0,.050,392,2.6); camp(S('T13')+.10,.022,392,2.0)
for i in('T13',): 
    v=V(i)[0][2]
    for k in range(3): toc(v+.22+.42*k,.40)
for k in range(3): pon(golpe(.10,[(300,.5),(620,.3)],45,.3,2600),S('T14')+.10+.33*k,.05,.2)
pon(chirp(1900,420,.5,.7)*np.exp(-T(.5)*5),S('T15')+1.55,.05,.3); pon(soplo(.3,600,3500,.15),S('T15')+1.55,.04,.3); bril(S('T15')+.2,5,1.1,.012)
# 3. Berta y las sillas
paso(S('T17')+.06,.06); pon(golpe(.35,[(82,1),(150,.7)],15,.8,1600),S('T18')+.06,.22)
cruj(S('T19')+.35,.55,.030,110,190); pon(golpe(.22,[(210,.7),(480,.5)],22,.6,2600),S('T19')+.95,.10,.3)
t=S('T20')+.18; k=0
while t<F('T20')-.1: pon(golpe(.16,[(190+30*(k%4),.8),(430,.5),(910,.25)],30,.6,3400),t,.10,g.uniform(-.5,.5)); t+=.28; k+=1
for t in g.uniform(S('T20'),F('T20')-.2,7): paso(t,.03,g.uniform(-.6,.6))
pajaros(S('T22'),F('T22'),3,.008); aleteo(V('T22')[1][2]+.18,3,.045); pon(chirp(520,330,.16,1,(1,.6,.4))*np.sin(np.pi*T(.16)/.16),V('T22')[1][2]+.34,.045,.2)
viento(S('T23'),F('T25'),.045,180,1300); viento(S('T24'),F('T25'),.03,600,2600)
for k in range(5): pon(golpe(.12,[(210,.6),(520,.4)],38,.5,3000),S('T23')+.15+.34*k,.055,.2*(-1)**k)
cruj(S('T23')+.9,.5,.018); cruj(S('T24')+.5,.5,.018,80,130); camp(S('T23')+.05,.020,330,2,-.4)
pon(golpe(.4,[(150,.8),(320,.4),(880,.2)],13,.25,2000),W('T25','toqu')+.32,.13); bril(W('T25','toqu')+.34,8,.7,.016)
ta=V('T26')[0][1]+.10; cruj(ta,1.35,.050,60,130); pon(soplo(1.6,120,1600,.55),ta,.09)
# 4. detrás del cielo
mz=[(S('T27')+.05,F('T30'))]
t=S('T27')+.1; k=0
while t<F('T30')-.05: pon(golpe(.07,[(640,.6),(1500,.4)],70,.5,5200),t,.030 if t>S('T28') and t<F('T28') else .013,.4*(-1)**k); t+=.25; k+=1
amb(S('T27'),F('T35'),60,260,.022); cruj(S('T28')+.2,.6,.018,70,100); cruj(S('T28')+1.0,.6,.018,90,70)
tg=V('T29')[0][1]-.02; pon(golpe(1.5,[(48,1),(74,.8),(110,.4)],3.6,.5,500),tg,.42); pon(soplo(1.5,40,420,.12),tg+.02,.30); pon(soplo(1.1,40,300,.2),tg+.5,.16,.4)
for t in(.35,.75,1.05,1.5,1.9): pon(fil(g.normal(0,1,int(.18*SR)),700,5200)*np.exp(-T(.18)*20),S('T30')+t,.06,g.uniform(-.5,.5)); pon(chirp(700,1500,.07,.6)*np.exp(-T(.07)*30),S('T30')+t+.05,.05,g.uniform(-.5,.5))
pon(golpe(.2,[(170,.7),(360,.4)],24,.6,1800),S('T30')+.06,.10)
for t in(S('T31')+.2,S('T32')+.35): q=T(1.2); pon(fil(g.normal(0,1,len(q)),90,420)*np.sin(np.pi*q/1.2)**2,t,.16)
amb(S('T33'),F('T34'),1800,5200,.007); vf=V('T34')[0][2]; pon(soplo(.35,500,3200,.2),vf+.06,.06,.2)
for k in range(5): pon(golpe(.03,[(1800,.4)],120,.8,7000),S('T34')+.2+.17*k,.03)
viento(S('T35'),F('T37'),.030,120,700); viento(S('T38'),F('T42'),.045,250,1500); viento(S('T38'),F('T42'),.02,900,3200)
for i in('T38','T39'):
    t=S(i)+.2
    while t<F(i)-.15: nieve(t,.030,g.uniform(-.3,.3)); t+=.55
for k in range(4): barre(S('T40')+.25+.52*k,.38,.028,.3*(-1)**k)
v=V('T42')[0][1]
for k in range(3): toc(W('T42','tres')+.02+.20*k,.10,0)
viento(S('T43'),F('T43'),.03)
for a in(.55,1.0,1.45): toc(S('T44')+a,.24)
viento(S('T44'),F('T45'),.03,200,1300)
for t in(.25,.62,.95,1.3,1.62): pon(chirp(1300,760,.08,.7)*np.exp(-T(.08)*26),S('T45')+t,.06,g.uniform(-.5,.5))
vf=V('T46')[0][2]; pon(chirp(1500,260,.55,.7)*np.exp(-T(.55)*4.5),vf-.35,.06); pon(soplo(.4,300,2600,.15),vf-.35,.05)
t=S('T47')+.05
while t<F('T47'): paso(t,.11,.2*(-1)**int(t*5)); t+=.205
for k in range(4): pon(soplo(.22,900,4200,.4),S('T47')+.15+.45*k,.022)
# 5. los golpes y la puerta
v=V('T48')[0][2]; A=[v+.20,v+.58,v+.96]; B=[A[2]+.95,A[2]+1.33,A[2]+1.71]
for t in A: toc(t,.52,1,.1)
for t in B: toc(t,.40,1,-.35,.85)
ta=V('T49')[0][1]; pon(golpe(.25,[(220,.6),(540,.5),(1300,.3)],24,.5,4000),ta-.05,.16); cruj(ta+.05,.9,.055,55,140); pon(soplo(1.35,140,4200,.85),S('T49')+.05,.13)
# 6. afuera
viento(S('T50'),F('T55'),.040,160,1100); viento(S('T50'),F('T52'),.016,900,3000)
pajaros(S('T50')+1.0,F('T51'),5,.010); aleteo(S('T51')+.25,2,.035)
quiq(W('T52','cant')+.25,.125)
for t in(1.0,1.6,2.4): pon(golpe(.4,[(110,.7)],12,.5,900),S('T52')+t,.0)
for t in(.3,1.0): nieve(S('T53')+t,.045,-.2)
pon(metal([523,1046*1.02,2217],9,.3),S('T53')+2.45,.03,.3); toc(S('T54')+1.85,.12,0)
for t in(.4,1.0,1.5): nieve(S('T55')+t,.03)
viento(S('T56'),F('T61'),.05,120,900); pon(soplo(1.6,100,2200,.5),S('T56')-.35,.10)
for i,p in(('T57',-.3),('T58',.3),('T59',-.3),('T60',.3)): pon(soplo(.42,300,3200,.55),S(i)-.2,.07,p)
for i,t,f in(('T57',.4,440),('T59',.35,349),('T60',.3,392),('T60',1.15,330)): camp(S(i)+t,.013,f,2,.4)
for t in g.uniform(S('T61')+.2,F('T61')-.3,3): toc(t,.03,0,g.uniform(-.6,.6))
pon(soplo(.25,500,3500,.6),S('T62')+1.45,.06); pon(golpe(.28,[(130,.8),(300,.5),(900,.2)],18,.4,2600),S('T62')+1.70,.20)
# 7. tu techo
amb(S('T63'),D,80,300,.010)
q=S('T63')+.1
while q<F('T63'): pon(np.sin(2*np.pi*4300*T(.05))*np.sin(np.pi*T(.05)/.05)*np.sin(2*np.pi*60*T(.05)),q,.012,.6); q+=.62
v=V('T63')[0][2]
for k in range(3): toc(v+.22+.42*k,.50,1,0,1.05)
g2=V('T64')[1][2]; cruj(V('T64')[0][2]+.10,.55,.022,70,120); pop(g2+.02,.0); bril(g2+.05,9,.9,.018); pon(soplo(.8,300,3200,.4),g2-.05,.04)
voz=rd('voz.wav'); voz=voz[:NN]; voz=np.pad(voz,((0,NN-len(voz)),(0,0))); mus=rd('musica.wav')[:NN]; mus=np.pad(mus,((0,NN-len(mus)),(0,0)))
# voz pareja y con cuerpo
r=lambda x,m: np.sqrt(conv((x**2).mean(1),np.ones(m)/m)+1e-12)
for a,b,q in[(f[1],f[2],f[0]) for f in FR]: i,j=int((a-.02)*SR),int((b+.03)*SR); s=voz[i:j]; e=np.sqrt((s[np.abs(s).max(1)>.01]**2).mean()); m=int(.01*SR); ve=np.ones(len(s))*np.clip(.125/e,.5,2.5); voz[i:j]=s*ve[:,None]


e=r(voz,int(.06*SR)); hay=(e>.012).astype(float); k=int(.30*SR); hay=conv(hay,np.ones(k)/k); duck=1-.50*np.clip(hay*1.6,0,1)
em=np.sqrt(conv((mus**2).mean(1),np.hanning(int(.8*SR))/np.hanning(int(.8*SR)).sum())+1e-9); mus*=(np.clip((.060/np.maximum(em,.006))**.48,.5,3.4))[:,None]
fade=np.ones(NN); fade[-int(.35*SR):]=np.linspace(1,0,int(.35*SR))
fx=np.tanh(fx*1.7/.55)*.55
# la voz del abuelo suena a recuerdo, y la de Lía con aire detrás del cielo
def eco(a,b,q,d):
    i,j=int(a*SR),int(min(D,b+d)*SR); n=int(d*SR); k=fil(g.normal(0,1,n),200,4200)*np.exp(-np.arange(n)/SR*5.5/d); k/=np.sqrt((k**2).sum()); m=int(b*SR)
    x=voz0[i:m].mean(1); L2=2**int(np.ceil(np.log2(len(x)+n))); y=np.fft.irfft(np.fft.rfft(x,L2)*np.fft.rfft(k,L2),L2)[:j-i]; voz[i:j]+=(y*q)[:,None]
voz0=voz.copy(); eco(S('T38'),F('T42'),.22,1.1); eco(S('T27'),F('T34'),.10,.9); eco(S('T36'),F('T37'),.08,.9); eco(S('T56'),F('T60'),.07,.8)
mz=voz*1.0+mus*duck[:,None]*1.65+fx*np.maximum(duck,.7)[:,None]*1.0; mz*=fade[:,None]; print('pico',np.abs(mz).max(),'mus rms',np.sqrt((mus**2).mean()))
mz=np.tanh(mz*1.1)*.95
with wave.open('mezcla0.wav','wb') as wv: wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((np.clip(mz,-1,1)*32767).astype('<i2').tobytes())
r_=subprocess.run(['ffmpeg','-hide_banner','-i','mezcla0.wav','-af','ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr
L_=float([l for l in r_.splitlines() if l.strip().startswith('I:')][-1].split()[1]); G=-14.3-L_; print('ganancia',G)
subprocess.run(['ffmpeg','-v','error','-y','-i','mezcla0.wav','-af',f'volume={G}dB,alimiter=limit=.82:attack=3:release=60:level=0','-ar','48000','mezcla.wav'],check=True)
B_=lambda x,a,b:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9)
if 'nivel' in sys.argv:
    for i in X: a,b=X[i]; print(i,'voz %.0f mus %.0f fx %.0f'%(B_(voz,a,b),B_(mus*duck[:,None],a,b),B_(fx,a,b)),end=' | ')
