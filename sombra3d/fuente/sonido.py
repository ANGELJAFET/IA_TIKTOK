"""Efectos hechos por código + mezcla con la voz y la música (la música baja cuando hablan)."""
import json,numpy as np,subprocess,wave
SR=48000; TI=json.load(open('tiempos.json')); D=TI['dur']; NN=int(D*SR); X={i:(a/24,b/24) for i,a,b in TI['tomas']}; FR=TI['frases']; fi=lambda q:next(f[1] for f in FR if f[4]==q); ff=lambda q:next(f[2] for f in FR if f[4]==q); S=lambda a:X[a][0]; F=lambda a:X[a][1]
P=lambda w,d=0: next(p[0] for p in TI['palabras'] if p[2].strip('¿?¡!.,…:').lower()==w and p[0]>=d)
g=np.random.default_rng(4); fx=np.zeros((NN,2))
def conv(x,k):
    n=len(x)+len(k)-1; L=2**int(np.ceil(np.log2(n))); y=np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(k,L),L)[:n]; o=(len(k)-1)//2; return np.maximum(y[o:o+len(x)],0)
def rd(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
def pon(x,t,v=1,p=0):
    i=max(0,int(t*SR)); x=x[:max(0,NN-i)]; fx[i:i+len(x),0]+=x*v*(1-max(0,p)); fx[i:i+len(x),1]+=x*v*(1+min(0,p))
T=lambda d: np.arange(int(d*SR))/SR
def fil(x,lo,hi): F_=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); F_*=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4); return np.fft.irfft(F_,len(x))
ru=lambda d: g.normal(0,1,int(d*SR))
def norm(x): return x/max(1e-6,np.abs(x).max())
def golpe(d,fs,dec,r=.3,hi=1800): t=T(d); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*dec*(1+k*.5)) for k,(f,a) in enumerate(fs))+r*fil(g.normal(0,1,len(t)),60,hi)*np.exp(-t*dec*2.2)
def metal(fs,dec,d=1): t=T(d); return sum(np.sin(2*np.pi*f*t+k)*np.exp(-t*dec*(1+.35*k))/(1+.4*k) for k,f in enumerate(fs))
def orilla(x,m=.12): m=int(m*SR); e=np.ones(len(x)); e[:m]=np.linspace(0,1,m); e[-m:]=np.linspace(1,0,m); return x*e
def amb(a,b,lo,hi,v,p=0): pon(orilla(norm(fil(ru(b-a),lo,hi))),a,v,p)
def chirp(f0,f1,d,cur=1,arm=(1,)): t=T(d); f=f0+(f1-f0)*(t/d)**cur; ph=2*np.pi*np.cumsum(f)/SR; return sum(np.sin(ph*(k+1))*v for k,v in enumerate(arm))
def soplo(d,lo,hi,pico=.6): t=T(d)/d; e=np.where(t<pico,(t/pico)**2,((1-t)/(1-pico))**1.5); return fil(g.normal(0,1,len(t)),lo,hi)*e
# --- piezas
def grillos(a,b,v):
    q=T(b-a); x=np.zeros(len(q))
    for f,r,h in((4200,14,0),(4650,17,1.7),(3900,12,3.1)): x+=np.sin(2*np.pi*f*q)*np.maximum(0,np.sin(2*np.pi*r*q))**2*(np.sin(2*np.pi*.55*q+h)>.1)
    pon(orilla(x),a,v,.3)
def rio(a,b,v): amb(a,b,250,1500,v,-.2); amb(a,b,1500,5200,v*.35,.3)
def gota(t,v=.03,f=None): f=f or g.uniform(700,1500); pon(chirp(f,f*1.7,.07,.7)*np.exp(-T(.07)*45),t,v,g.uniform(-.6,.6)); pon(chirp(f,f*1.7,.07,.7)*np.exp(-T(.07)*45),t+.13,v*.35)
def grune(t,d,v,f0=52,tr=23,p=0):
    q=T(d); f=f0*(1+.10*np.sin(2*np.pi*.9*q)+.05*np.sin(2*np.pi*3.1*q)); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(ph*k+k)/k**.7 for k in range(1,14))*(.55+.45*np.sin(2*np.pi*tr*q)); pon(orilla(fil(np.tanh(1.6*x)+.25*ru(d),70,1100),min(.12,d/4))*np.sin(np.pi*q/d)**.5,t,v,p)
def gemido(t,d,v,f0=330,f1=250,p=0): q=T(d); f=np.interp(q/d,[0,.25,1],[f0*.9,f0,f1])*(1+.02*np.sin(2*np.pi*7*q)); ph=2*np.pi*np.cumsum(f)/SR; pon(fil(np.sin(ph)+.35*np.sin(2*ph)+.14*np.sin(3*ph)+.05*ru(d),180,2600)*np.sin(np.pi*q/d)**1.2,t,v,p)
def rugido(t,d,v,p=0): grune(t,d,v,78,31,p); pon(soplo(d,300,2600,.25),t,v*1.1,p)
def shing(t,v,d=1.1,p=0): pon(metal((2380,3540,5210,7030),6,d)+.5*soplo(d,3000,11000,.05),t,v,p)
def tijera(t,v,p=0): pon(soplo(.10,2500,9000,.8),t-.08,v*1.2,p); pon(metal((3100,4700,6900),26,.3),t,v,p); pon(golpe(.06,[(900,.6)],70,.6,6000),t,v*.7,p)
def paso(t,v,fs=((95,.9),(170,.5)),p=0): pon(golpe(.16,fs,32,.4,1600),t,v,p); pon(golpe(.08,[(320,.4)],60,.5,3800),t+.05,v*.35,p)
def rechina(t,d,v,f=170,p=0):
    q=T(d); r=f*(1+.5*np.sin(np.pi*q/d))*(1+.04*np.cumsum(g.normal(0,1,len(q)))/np.sqrt(len(q))); ph=np.cumsum(r)/SR; x=np.where(ph%1<.12,1.,-.1); pon(orilla(fil(x+.0,500,3600),.03)*(.6+.4*np.sin(2*np.pi*3.3*q)),t,v,p)
def latido(t,v): pon(golpe(.22,[(52,1),(78,.5)],20,.05,400),t,v); pon(golpe(.22,[(48,1),(70,.5)],22,.05,400),t+.19,v*.75)
def hum(t,d,v,f=60): q=T(d); pon(orilla(sum(np.sin(2*np.pi*f*k*q)/k for k in(1,2,3,5)),min(.05,d/4)),t,v)
def foco(t,v,p=0): pon(golpe(.05,[(1900,.5),(3300,.4)],80,.7,8000),t,v,p); pon(golpe(.5,[(62,1),(93,.5)],9,.2,900),t,v*1.6,p)
def brota(t,d,v): pon(soplo(d,180,2400,.8),t,v); pon(chirp(90,420,d,1.5,(1,.4))*(T(d)/d)**1.3*np.minimum(1,(d-T(d))/.05),t,v*.35); [pon(np.sin(2*np.pi*f*T(.4))*np.exp(-T(.4)*12),t+d*.6+.05*k,v*.10,g.uniform(-.7,.7)) for k,f in enumerate((1568,2093,2637,3136))]
# --- A. el cuarto
A1=F('A5'); grillos(0,A1,.0045); amb(0,A1,60,240,.030); rechina(.02,.55,.05,150,.4); [paso(t,.16,p=.3) for t in(.42,.95,1.35)]; hum(S('A3')-.0,F('A4')-S('A3'),.010,58); grune(S('A3')+.15,1.0,.10,46); shing(S('A2')+.10,.018,.8,.3); q=S('A5'); [pon(metal((2200+300*k,3900+170*k),30,.18),q+.05+.085*k,.012,.3) for k in range(8)]
# --- B. la calle de día
a,b=S('B1'),F('B10'); amb(a,b,150,900,.022); amb(a,b,1800,5200,.006)
for t in g.uniform(a,b-.5,16): d=.06+.05*g.random(); q=T(d); pon(np.sin(2*np.pi*(g.uniform(2600,4100)*q+g.uniform(-3000,5000)*q*q))*np.sin(np.pi*q/d)**2,t,.012,g.uniform(-.7,.7))
pon(chirp(430,410,.22,1,(1,.7,.5))*np.sin(np.pi*T(.22)/.22),S('B1')+.55,.010,-.5); pon(chirp(520,520,.10,1,(1,.6))*np.sin(np.pi*T(.10)/.10),S('B2')+.9,.008,.5)
[pon(np.sin(2*np.pi*f*T(.3))*np.exp(-T(.3)*14),S('B2')+.1+.09*k,.03) for k,f in enumerate((1318,1568,2093))]
brota(S('B3')+.05,.85,.10); brota(S('B4')-.02,.55,.14); pon(golpe(.4,[(70,1),(110,.5)],12,.4,2400),S('B4')+.55,.20); gemido(S('B5')+.25,.40,.018,520,470); 
for t in np.arange(S('B6')+.05,F('B6')-.1,.27): paso(t,.035)
gemido(S('B7')+.6,.30,.016,560,620); rugido(S('B8')+.32,.75,.15,.3); pon(soplo(.5,300,1200,.5),S('B9')+.05,.035); amb(S('B9'),F('B10'),200,500,.020)
# --- C. el colegio
a,b=S('C1'),F('C6'); amb(a,b,200,1000,.018)
def murm(a,b,v):
    n=int((b-a)*SR); x=np.zeros(n)
    for k in range(16):
        f=g.uniform(130,330); q=np.arange(n)/SR; e=np.maximum(0,np.sin(2*np.pi*g.uniform(1.5,3.6)*q+g.uniform(0,6)))**1.5; ph=2*np.pi*np.cumsum(f*(1+.12*np.sin(2*np.pi*g.uniform(.5,1.5)*q+k)))/SR; x+=(np.sin(ph)+.6*np.sin(2*ph)+.5*np.sin(3*ph)+.3*np.sin(5*ph))*e
    pon(orilla(norm(fil(x,250,1900))),a,v)
def risas(t,d,v):
    for k in range(7):
        f=g.uniform(230,520); u=t+g.uniform(0,.25); p=g.uniform(-.7,.7); m=0
        while u<t+d: q=T(.10); ph=2*np.pi*np.cumsum(f*(1.15-.25*q/.1)*(1-.03*m))/SR; pon(fil(sum(np.sin(ph*h)/h**.8 for h in range(1,7))+.5*ru(.10),300,3000)*np.sin(np.pi*q/.1)**.8,u,v*g.uniform(.6,1),p); u+=g.uniform(.15,.19); m+=1
murm(a,F('C2'),.014); [paso(t,.035) for t in np.arange(S('C1')+.1,F('C1'),.37)]; risas(ff('3b')-.05,.62,.022); risas(ff('3c')-.35,.7,.024)
t=S('C5')+.16; rugido(t-.10,.55,.16,-.2); pon(golpe(.35,[(110,.9),(190,.5)],14,.6,3200),t,.26); [pon(soplo(.12,900,6000,.4),t+.10+.07*k,.05,(-1)**k*.5) for k in range(5)]; [pon(golpe(.2,[(150,.7),(260,.4)],26,.7,3000),t+o,.14,p) for o,p in((.42,-.3),(.55,.3),(.70,0))]; pon(soplo(.4,300,1500,.5),S('C6')+.2,.03)
# --- D. papá, cartel, cena
a=S('D1'); hum(a,F('D8')-a,.004,60); amb(a,F('D2'),80,300,.020); shing(S('D2')+.15,.022,1.0); amb(S('D3'),F('D3'),200,700,.035,-.3); [pon(soplo(.14,900,5000,.5),S('D3')+.15+.33*k,.030,.3) for k in range(4)]; hum(S('D3'),F('D3')-S('D3'),.006,120)
t=S('D4'); pon(golpe(1.2,[(44,1),(66,.6)],4,.3,900),t+.02,.34); rugido(t+.15,1.2,.17); [pon(golpe(.15,[(g.uniform(300,700),.6)],35,.8,4500),t+g.uniform(.1,1.4),.05,g.uniform(-.7,.7)) for _ in range(12)]; amb(t,F('D4'),80,400,.05)
[pon(metal((2700+g.uniform(-300,300),4300),35,.12),S('D5')+u,.008,p) for u,p in((.2,-.5),(.55,.5),(1.0,.5),(1.3,-.5))]
t=next(p[0] for p in TI['palabras'] if p[2].startswith('lámpara'))+.10; pon(golpe(.05,[(1400,.7),(2500,.4)],90,.6,6000),t,.10,-.3); [pon(golpe(.05,[(2100 if k%2 else 1700,.5)],110,.3,6000),S('D7')+.12+.5*k,.012,.4) for k in range(9)]; pon(golpe(.25,[(120,.7)],16,.4,1500),S('D8')+.1,.05)
# --- E. el puente
a,b=S('E1'),F('E11'); rio(a,b,.030); grillos(a,b,.0035); [gota(t,.022) for t in(a+.5,a+1.9,a+4.4,a+8.0,a+11.2,a+14.3)]
soll=lambda t,v,f=360: (pon(soplo(.16,700,3800,.7),t,v*1.6),gemido(t+.14,.28,v*.55,f,f*.85))
soll(S('E1')+1.55,.020); soll(S('E2')+.95,.022); gemido(S('E3')+.70,.6,.030,210,150,-.4); gemido(S('E4')+.15,.55,.045,220,150,-.2); gemido(S('E4')+.85,.4,.035,235,170,-.2)
t=S('E5'); brota(t-.05,.6,.12); grune(t+.1,1.1,.12,44,17); pon(soplo(.20,900,4500,.4),S('E6')+.02,.05)
for k in range(9): gemido(S('E7')+.12+.17*k,.13,.020,250+12*(k%3),235,-.3)
t=S('E8')+1.72; shing(t,.030,1.4); hum(t,1.0,.006,880); t=S('E9')+.45; pon(soplo(.7,1500,7000,.2),t,.03); [pon(np.sin(2*np.pi*f*T(.9))*np.exp(-T(.9)*5),t,.012) for f in(1318,1975)]; latido(S('E9')+.1,.12); latido(S('E9')+.85,.14)
pon(soplo(.3,400,2200,.5),S('E10')+.15,.03); [pon(soplo(.09,900,4500,.5),S('E11')+.12+.15*k,.040,-.3) for k in range(4)]
# --- F. tres días
a,b=S('F1'),F('F5'); amb(a,b,70,260,.018); grillos(a,b,.003); [paso(S('F1')+u,.05) for u in(.2,.45)]; rechina(S('F2')+.02,.5,.045,210,-.3); pon(golpe(.25,[(110,.8),(200,.4)],18,.5,1800),S('F2')+.18,.14,-.3)
t=S('F3')+.42; pon(golpe(.10,[(260,.6)],40,.8,3500),t,.12,-.2); [pon(golpe(.07,[(420,.4)],60,1,5000),t+.14+.16*k,.05,-.2) for k in range(4)]
for k in range(1): grune(S('F4')+.05,1.0,.045,38,8,.2)
t=P('tijeras',62)-.02; tijera(t,.040,.3); tijera(t+.30,.035,.3); gemido(t+.1,.5,.035,240,165,-.3)
# --- G. el callejón
a,b=S('G1'),F('G9'); grillos(a,S('G5')+.1,.004); amb(a,b,90,420,.022); hum(a,S('G5')+.7-a,.007,120); [paso(S('G1')+.12+.37*k,.075) for k in range(4)]; [gota(t,.018) for t in(a+.9,a+3.2,a+5.1)]
grune(S('G2')+1.6,1.6,.085,60,27,-.4); rugido(S('G3')-.02,.62,.17); t=S('G4'); [pon(golpe(.04,[(2400,.5)],100,.8,8000)+0,t+u,.035,-.3) for u in(.12,.22,.41,.55,.60,.83)]; [hum(t+u,.07,.020,120) for u in(.15,.42,.58,.85)]
m=fi('7d'); [foco(m+o,.15,p) for o,p in((.05,.3),(.40,-.3),(.75,.2))]; t=S('G6'); pon(golpe(1.4,[(36,1),(54,.6)],3,.2,500),t+.2,.32); grune(t+.18,1.1,.17,38,13); pon(soplo(.9,120,900,.7),t,.07)
t=S('G7'); rugido(t-.02,1.0,.21); pon(golpe(1.,[(40,1),(62,.6)],5,.3,900),t,.36); gemido(t+.35,.45,.035,420,300,-.4); gemido(t+.85,.35,.028,400,310,-.4); [paso(t+.2+.16*k,.07) for k in range(3)]
grune(S('G8')+.05,1.25,.075,40,15); amb(S('G8'),F('G9'),150,700,.020); t=S('G9'); pon(soplo(.9,200,900,.5),t+1.1,.050); grune(t+1.3,1.5,.055,34,9); [hum(t+1.7+.28*k,.25,.010,120) for k in range(3)]
# --- H. sube el papá
a,b=S('H1'),F('H7'); amb(a,b,70,300,.022); [paso(S('H2')+.08+.33*k,.13+.02*k,((80,1),(140,.6)),.4) for k in range(6)]; rechina(S('H2')+1.5,.5,.045,140,.4); pon(golpe(.4,[(75,1),(130,.6)],12,.5,1500),S('H3')+.02,.24,.3); shing(S('H3')+.12,.028,.8); tijera(S('H3')+.72,.075); grune(S('H4')+.3,1.8,.055,46,20,-.4); [pon(metal((1750,2900),14,.4),t,.010,.3) for t in(S('H4')+.4,S('H4')+1.3)]
rugido(S('H5')+.25,.7,.07,-.5); pon(soplo(.3,400,2500,.5),S('H5')+.0,.05); hum(S('H6'),1.8,.005,58)
t=S('H7')+.50; pon(metal((1650,2840,4410,6120),7,1.2)+.6*golpe(1.2,[(160,.8)],22,.6,3000),t,.085); pon(metal((1720,2960,4600),12,.6),t+.24,.040); pon(metal((1800,3100),18,.4),t+.38,.022)
# --- I. la verdad
a,b=S('I1'),F('I5'); amb(a,b,60,260,.018); pon(soplo(.5,300,1500,.5),S('I1')+.75,.022); a=S('I3'); [pon(golpe(.05,[(1900 if k%2 else 1500,.5)],110,.3,6000),a+.1+.5*k,.012,.4) for k in range(8)]; grune(a+.4,2.4,.040,34,8,.3); gemido(a+2.9,.35,.018,560,640,-.2); gemido(a+3.4,.4,.018,600,700,-.2); [latido(S('I4')+.05+.52*k,.17) for k in range(3)]
t=next(p[0] for p in TI['palabras'] if 'corté' in p[2].lower())+.12; tijera(t,.16); shing(t+.02,.060,1.5); pon(golpe(1.4,[(38,1),(57,.6)],3.5,.3,700),t+.01,.40); gemido(t+.25,.75,.075,300,140,.2)
a,b=S('I6'),F('I7'); amb(a,b,120,700,.040); [pon(golpe(.12,[(g.uniform(350,650),.5)],40,.8,4200),a+u,.030,.4) for u in(.3,.55,1.2)]; grune(S('I6')+.4,1.4,.045,34,8); gemido(S('I7')+.35,.7,.040,230,180)
# --- J. encaja
a=S('J1'); amb(a,F('J3'),60,260,.018); pon(soplo(1.2,200,1500,.6),a+.25,.060); grune(a+.1,1.0,.045,34,8,-.3); t=S('J2')+.42; pon(golpe(.5,[(180,.7),(120,.8)],13,.3,2600),t,.26); shing(t,.032,1.6); pon(golpe(1.2,[(42,1),(63,.5)],4,.1,500),t,.30); [pon(np.sin(2*np.pi*f*T(1.2))*np.exp(-T(1.2)*4),t,.016) for f in(880,1318,1760)]
brota(S('J3')+.0,1.0,.13); grune(S('J3')+.4,1.1,.12,38,12); a,b=S('J4'),F('J5'); amb(a,b,90,500,.045); grillos(a,b,.004); [brota(a+.2+.32*k,.4,.05) for k in range(4)]; [pon(golpe(.35,[(62,1),(95,.6)],12,.5,1200),S('J5')+.18+.05*k,.17,p) for k,p in enumerate((-.5,.4,-.2,.6))]; pon(soplo(.9,150,900,.3),S('J5')+.1,.07)
a=S('J6'); amb(a,D,60,240,.020); [latido(a+.2+.75*k,.15) for k in range(3)]; q=S('J7')+.75; pon(golpe(1.6,[(35,1),(52,.6)],2.8,.2,500),q,.42); grune(q+.05,1.1,.13,36,11); pon(soplo(.4,300,3000,.95),q-.38,.07); latido(q+1.2,.22)
# --- mezcla
voz=rd('voz.wav')[:NN]; voz=np.pad(voz,((0,NN-len(voz)),(0,0))); mus=rd('musica.wav')[:NN]; mus=np.pad(mus,((0,NN-len(mus)),(0,0)))
r=lambda x,m: np.sqrt(conv((x**2).mean(1),np.ones(m)/m)+1e-12)
for f in FR:
    i,j=int((f[1]-.02)*SR),int((f[2]+.03)*SR); s=voz[i:j]; e=np.sqrt((s[np.abs(s).max(1)>.01]**2).mean()); voz[i:j]=s*np.clip(.125/e,.5,2.6)
# un poco de cuarto en las voces de escena
e=r(voz,int(.06*SR)); hay=(e>.012).astype(float); k=int(.30*SR); hay=conv(hay,np.ones(k)/k); duck=1-.52*np.clip(hay*1.6,0,1)
h=np.hanning(int(.8*SR)); em=np.sqrt(conv((mus**2).mean(1),h/h.sum())+1e-9); mus*=(np.clip((.055/np.maximum(em,.007))**.62,.4,3.2))[:,None]
fade=np.ones(NN); fade[-int(.25*SR):]=np.linspace(1,0,int(.25*SR))
mz=voz+mus*duck[:,None]*1.05+fx*np.maximum(duck,.62)[:,None]; mz*=fade[:,None]; print('pico',np.abs(mz).max(),'mus',np.sqrt((mus**2).mean()),'fx',np.sqrt((fx**2).mean()),'fx pico',np.abs(fx).max(),'voz',np.sqrt((voz**2).mean()))
mz=np.tanh(mz*1.1)*.95
with wave.open('mezcla0.wav','wb') as wv: wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((np.clip(mz,-1,1)*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i','mezcla0.wav','-af','loudnorm=I=-14.5:TP=-1.5:LRA=11','-ar','48000','mezcla.wav'],check=True)
# balance por frase (dB de la voz sobre lo demás) y por escena
R=(mus*duck[:,None]*1.05+fx*np.maximum(duck,.62)[:,None]); rm=lambda x:np.sqrt((x**2).mean()+1e-12); L=[]
for f in FR: i,j=int(f[1]*SR),int(f[2]*SR); L.append((f[4],round(20*np.log10(rm(voz[i:j])/rm(R[i:j])),1)))
print('voz/resto',L)
for a in 'ABCDEFGHIJ':
    q=[x for x in X if x[0]==a]; i,j=int(X[q[0]][0]*SR),int(max(X[z][1] for z in q)*SR); print(a,'mus %.1f fx %.1f'%(20*np.log10(rm(mus[i:j])),20*np.log10(rm(fx[i:j]))),end=' | ')
