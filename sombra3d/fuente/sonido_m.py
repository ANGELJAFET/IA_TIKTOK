"""Efectos hechos por código + mezcla con la voz y la música (la música baja cuando hablan)."""
import json,numpy as np,subprocess,wave
SR=48000; TI=json.load(open('tiempos.json')); D=TI['dur']; NN=int(D*SR); X={i:(a/24,b/24) for i,a,b in TI['tomas']}; FR=TI['frases']; ini=lambda t:next(f[1] for f in FR if f[3].startswith(t)); fin=lambda t:next(f[2] for f in FR if f[3].startswith(t))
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
P=lambda w,d=0: next(p[0] for p in TI['palabras'] if p[2].strip('¿?¡!.,…').lower()==w and p[0]>=d)
# bus: motor, traqueteo, viento por la ventana
A0,A1=0,X['B11'][1]; q=T(A1-A0); mot=sum(np.sin(2*np.pi*f*q+.6*np.sin(2*np.pi*.7*q+k))*a for k,(f,a) in enumerate(((46,1),(69,.7),(92,.6),(138,.35),(184,.2)))); m=int(.12*SR); ev=np.ones(len(q)); ev[:m]=np.linspace(0,1,m); ev[-m:]=np.linspace(1,0,m); g8=np.interp(q,[X['B8'][0],X['B8'][0]+.4,X['B8'][1],X['B8'][1]+.4],[1,.4,.4,1]); pon(mot*ev*g8*(1+.2*np.sin(2*np.pi*11*q)),A0,.022); amb(A0,A1,200,1400,.022); amb(A0,A1,1200,4000,.007)
t=A0+.25
while t<A1-.2: pon(golpe(.10,[(240,.4),(610,.3)],55,.4,3000),t,.026*g.uniform(.5,1.2),g.uniform(-.5,.5)); t+=g.uniform(.25,.65)
for t in(1.0,4.9,12.9,22.4,35.0,40.2): pon(chirp(820,1130,.16,1,(1,.4))*np.sin(np.pi*T(.16)/.16),t,.008,.4)
def vibra(t,d,v): q=T(d); pon(np.tanh(2.2*np.sin(2*np.pi*158*q))*(.55+.45*np.sign(np.sin(2*np.pi*24*q)))*np.minimum(1,np.minimum(q/.02,(d-q)/.03)),t,v,-.1)
def timbre(t,v,nn=((1319,0),(1568,.12),(2093,.24),(1568,.36))):
    for f,o in nn: pon(sum(np.sin(2*np.pi*f*k*T(.30))/k**1.7 for k in(1,2,3))*np.exp(-T(.30)*11),t+o,v,-.15)
def morde(t,v):
    for k in range(3): pon(fil(g.normal(0,1,int(.05*SR)),500,4200)*np.exp(-T(.05)*50),t+.045*k,v*(1-.2*k),-.4)
# B1 guiño al descubrir a la mamá con el mango
pon(soplo(.45,300,2400,.6),P('iba')-.05,.05,-.3); morde(P('lado')+.55,.09); morde(P('lado')+.86,.06)
# B2 el teléfono: clic de llamada, vibración con la voz
for k,f in enumerate((880,660)): pon(np.sin(2*np.pi*f*T(.07))*np.sin(np.pi*T(.07)/.07),X['B2'][0]+.03+.08*k,.05)
a,b=ini('¡Hijo, tuve'),fin('¡Mándame'); amb(a-.12,b+.12,700,3000,.012); vibra(a,.35,.016); vibra(ini('¡Mándame'),.45,.018)
# B3-B4
oop(X['B3'][0]+.03,.10); morde(X['B4'][0]+.05,.08); pon(soplo(.25,400,2200,.5),ini('Si tengo')-.1,.04); morde(fin('Si tengo')+.30,.09)
# B5 sale Juanchi
t=X['B5'][0]; pop(t+.12,.22); boing(t+.16,.18,210); boing(P('segundos')-.05,.05,320,.3); oop(X['B6'][0]+.05,.06)
# B7 treinta y dos: campanita
pon(soplo(.3,500,3000,.5),ini('Hay')-.15,.05); t=fin('Hay')
for k,f in enumerate((1568,2093,2637)): pon(np.sin(2*np.pi*f*T(.6))*np.exp(-T(.6)*7),t+.40+.07*k,.045,.3)
pon(soplo(.2,500,2600,.5),t+.55,.03)
# B8 transformación
t=X['B8'][0]; bu=t+1.42; boing(t+.10,.20,170,.45); pon(soplo(1.30,300,5200,.93),t+.20,.13)
for k in range(5): pon(soplo(.26,500+150*k,2600+500*k,.5),t+.40+.20*k,.045+.008*k,(-1)**k*.5)
pon(chirp(180,1250,1.10,1.6,(1,.3))*(T(1.10)/1.10)**1.3,t+.32,.055)
for k in range(34): u=g.uniform(t+.35,bu+1.1); f=g.choice([2093,2637,3136,3520,4186,5274]); pon(np.sin(2*np.pi*f*T(.35))*np.exp(-T(.35)*14),u,.018,g.uniform(-.8,.8))
pon(golpe(.7,[(58,1),(92,.6)],9,.5,2400),bu,.42); pon(soplo(.55,900,8000,.08),bu,.16); pop(bu+.03,.22); aleteo(bu+.12,6,.11); grazn(bu+.72,.045); grazn(bu+.98,.055,.26); oop(bu+.78,.12)
# B9-B11
aleteo(ini('¡Hijo, ponte')-.1,2,.06); aleteo(fin('¡Hijo, ponte')+.02,2,.05); pon(soplo(.22,400,2400,.5),ini('¡Esa')-.16,.06); oop(ini('¡Esa')-.02,.09); boing(X['B10'][0]+.03,.06,240,.3)
aleteo(P('número')+.5,2,.05); aleteo(P('clave',40)-.45,2,.05)
for k,f in enumerate((1568,2093)): pon(np.sin(2*np.pi*f*T(.6))*np.exp(-T(.6)*7),P('clave',40)-.02+.09*k,.050,.3)
# playa
A0,A1=X['C1'][0],D; amb(A0,A1,120,520,.028); amb(A0,A1,700,3200,.014)
for t,d,v,p in((A0-.15,2.9,.055,-.4),(A0+2.4,3.0,.045,.3),(A0+4.9,2.9,.05,-.3),(A0+7.2,2.9,.05,.3),(A0+9.7,2.8,.05,-.2)): ola(t,d,v,p)
for t in(A0+1.9,A0+2.2,X['C3'][0]+.35,D-1.9,D-1.6): pon(fil(chirp(1500,950,.26,1,(1,.6,.3)),700,5000)*np.sin(np.pi*T(.26)/.26),t,.012,.6)
e=ini('¿Palabra')-.72; t=A0+.08
while t<e-.2: vibra(t,.42,.026); timbre(t,.050); t+=.62
for k,f in enumerate((660,990)): pon(np.sin(2*np.pi*f*T(.07))*np.sin(np.pi*T(.07)/.07),ini('¿Palabra')-.50+.08*k,.05)
# C2 chancleta
t=ini('¡CHAN'); pon(soplo(.30,500,4200,.7),t-.26,.12,.3); pon(golpe(.5,[(70,1),(110,.5)],11,.4,2600),t,.26)
for k in range(5): pon(soplo(.16,600,4200,.5),t+.12+.19*k,.05,(-1)**k*.4)
for k in(0,1): pon(golpe(.12,[(320,.7),(760,.5)],45,.9,4200),fin('¡Ya está')+.08+.2*k,.05,.3)
# C3
oop(ini('Es ella')+.0,.03); aleteo(P('pero',50)-.12,2,.05); aleteo(fin('Sí. Pero')+.35,4,.06,.12); pop(D-1.35,.13)
voz=rd('voz.wav'); voz=voz[:NN]; voz=np.pad(voz,((0,NN-len(voz)),(0,0))); mus=rd('/root/m/musica.wav')[:NN]; mus=np.pad(mus,((0,NN-len(mus)),(0,0)))
# voz pareja y con cuerpo
r=lambda x,m: np.sqrt(conv((x**2).mean(1),np.ones(m)/m)+1e-12)
for a,b,q in[(f[1],f[2],f[0]) for f in FR]: i,j=int((a-.02)*SR),int((b+.03)*SR); s=voz[i:j]; e=np.sqrt((s[np.abs(s).max(1)>.01]**2).mean()); m=int(.01*SR); ve=np.ones(len(s))*np.clip(.125/e,.5,2.5); voz[i:j]=s*ve[:,None]


e=r(voz,int(.06*SR)); hay=(e>.012).astype(float); k=int(.30*SR); hay=conv(hay,np.ones(k)/k); duck=1-.50*np.clip(hay*1.6,0,1)
em=np.sqrt(conv((mus**2).mean(1),np.hanning(int(.8*SR))/np.hanning(int(.8*SR)).sum())+1e-9); mus*=(np.clip((.055/np.maximum(em,.008))**.60,.45,2.6))[:,None]
fade=np.ones(NN); fade[-int(.35*SR):]=np.linspace(1,0,int(.35*SR))
mz=voz*1.0+mus*duck[:,None]*1.05+fx*np.maximum(duck,.6)[:,None]*1.0; mz*=fade[:,None]; print('pico',np.abs(mz).max(),'mus rms',np.sqrt((mus**2).mean()))
mz=np.tanh(mz*1.1)*.95
with wave.open('/root/m/mezcla0.wav','wb') as wv: wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((np.clip(mz,-1,1)*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i','/root/m/mezcla0.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000','/root/m/mezcla.wav'],check=True)
