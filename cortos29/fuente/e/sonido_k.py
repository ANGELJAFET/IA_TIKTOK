"""Efectos por código y mezcla de Alguien se robó mi casa"""
import os
H=os.path.expanduser('~/c/m/'); src=open('sonido_m.py').read(); i=src.index('# bus: motor'); j=src.index("voz=rd('voz.wav')"); exec(src[:i])
S0=lambda i:X[i][0]; S1=lambda i:X[i][1]; IDS=[t[0] for t in TI['tomas']]
def bloques(ids):
    B=[]
    for k in [t for t in IDS if t in ids]:
        a,b=X[k]
        if B and abs(B[-1][1]-a)<.01: B[-1][1]=b
        else: B.append([a,b])
    return B
def rango(a,b): return IDS[IDS.index(a):IDS.index(b)+1]
def grillos(a,b,v=.010):
    n=int((b-a)*SR); q=np.arange(n)/SR; e=np.minimum(1,np.minimum(q/.3,(b-a-q)/.3)); r=np.zeros(n)
    for f,p,w in((4150,2.7,0),(4480,3.1,1.3),(3890,2.3,.6)): r+=np.sin(2*np.pi*f*q)*(np.sin(2*np.pi*31*q)>0)*np.clip(np.sin(2*np.pi*q/p*1.0+w)*3-1.6,0,1)
    pon(fil(r,2500,7000)*e,a,v)
def marea(a,b,v=1.,per=3.1):
    amb(a,b,70,480,.026*v); amb(a,b,500,2400,.009*v); t=a-.3; k=0
    while t<b-.6: ola(max(0,t),2.9,.045*v,(-1)**k*.45); t+=per; k+=1
def fuu(t,v=.06,d=.3,p=0,lo=300,hi=2600): pon(soplo(d,lo,hi,.55),t,v,p)
def tela(t,d,v=.05,p=0): pon(soplo(d,1100,6000,.5),t,v,p); pon(soplo(d*.8,300,1200,.5),t+.05,v*.6,p)
def paso(t,v,p=0,hi=2200): pon(golpe(.10,[(120,.6),(280,.3)],55,.5,hi),t,v,p)
def arena(t,v,p=0): pon(soplo(.11,900,5200,.3),t,v,p)
def ding(t,v,L=(1568,2093),d=.9): [pon(np.sin(2*np.pi*f*T(d))*np.exp(-T(d)*4.5),t+.08*k,v,(-1)**k*.4) for k,f in enumerate(L)]
def dong(t,v,p=0,d=3.6): pon(metal((147,295,352,441,590,884,1180),1.05,d),t,v,p); pon(golpe(.12,[(420,.5),(900,.3)],40,.3,3500),t,v*.8,p)
def ollaz(t,v,p=0,k=1.): pon(metal(tuple(k*f for f in(523,1187,1840,2630,3410)),6.5,.9),t,v,p); pon(golpe(.10,[(320*k,.7),(900*k,.5)],40,.5,6000),t,v*1.3,p)
def llaves(t,v,p=0): [pon(metal((2900+300*g.random(),4300,5600),24,.16),t+.05*k+.02*g.random(),v*(1-.12*k),p) for k in range(5)]
def madera(t,v,p=0,f=1.): pon(golpe(.10,[(310*f,.8),(720*f,.5),(1240*f,.2)],42,.25,3800),t,v,p)
def crac(t,v,p=0): [pon(golpe(.16,[(180,.8),(430,.6),(1100,.3)],30,1.1,7000),t+o,v*w,p) for o,w in((0,1),(.035,.7),(.08,.5),(.14,.25))]
def rechina(t,d,v,f0=420,f1=700,p=0): q=T(d); f=f0+(f1-f0)*(q/d)+18*np.sin(2*np.pi*7*q); pon(fil(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(.5+.5*np.sin(2*np.pi*23*q)),500,3600)*np.sin(np.pi*q/d)**.6,t,v,p)
def raya(t,d,v,p=0): q=T(d); pon(fil(g.normal(0,1,len(q)),1500,6500)*(.35+.65*np.abs(np.sin(2*np.pi*4.5*q)))*np.sin(np.pi*q/d)**.3,t,v,p)
def ronca(t,v,p=0): pon(fil(chirp(95,70,.7,1,(1,.8,.6,.4))*(.5+.5*np.sign(np.sin(2*np.pi*27*T(.7)))),70,900)*np.sin(np.pi*T(.7)/.7),t,v,p); pon(soplo(.6,700,2600,.4),t+.75,v*.5,p)
def coc(t,v,p=0): [grazn_(t+.13*k,v*w,.09,p) for k,w in enumerate((.7,.6,1.))]
def grazn_(t,v,d,p): q=T(d); f=np.interp(q/d,[0,.4,1],[620,900,560]); pon(fil(np.tanh(2.4*np.sin(2*np.pi*np.cumsum(f)/SR))+.25*g.normal(0,1,len(q)),450,3600)*np.sin(np.pi*q/d)**.7,t,v,p)
def barre_(t,v,p=0): pon(soplo(.40,1200,5400,.5),t,v,p)
def temblor(a,b,v): n=int((b-a)*SR); q=np.arange(n)/SR; e=np.minimum(1,np.minimum(q/.25,(b-a-q)/.35)); pon(fil(g.normal(0,1,n),26,95)*6*e*(.8+.2*np.sin(2*np.pi*7*q)),a,v)
def tac(t,v,p=0): madera(t,v,p,1.5); pon(golpe(.06,[(1500,.5),(2600,.3)],80,.3,7000),t+.008,v*.7,p)
def plop(t,v): pon(chirp(180,760,.16,.5)*np.sin(np.pi*T(.16)/.16),t,v); pon(golpe(.35,[(70,1),(120,.6)],12,.4,900),t+.03,v)
# ---------- ambientes
NOC=rango('H01','H05')+['B04','B06']+rango('C07','D12')+rango('I08','I11'); PLA=rango('E01','G10')+['I06']; REC=['A07','A08','I04']
for a,b in bloques(NOC): grillos(a,b); marea(a,b,.35,3.4)
for a,b in bloques(PLA): marea(a,b,1.)
for a,b in bloques([k for k in IDS if k not in NOC+PLA+REC]): pajaros(a,b,max(1,int((b-a)*.8)),.011); marea(a,b,.28,3.6)
for a,b in bloques(REC): amb(a,b,200,1200,.010); pajaros(a,b,2,.006)
# ---------- 1 avance
t=S0('H01'); tela(t+.35,1.0,.07); t=S0('H02'); pop(t+.47,.05); pop(S1('H02')-.42,.04); t=S0('H03'); tela(t+.02,.35,.05); [pon(golpe(.16,[(95,1),(190,.4)],26,.25,1100),t+q,.16) for q in(.58,1.0)]
t=S0('H04'); rechina(t+.4,1.1,.012,160,120,.3); temblor(t,S1('H05')-.9,.035); t=S0('H05'); fuu(t,.13,1.1,0,120,1600); tac(t+1.12,.30); pon(golpe(.6,[(52,1),(78,.6)],7,.4,700),t+1.13,.30)
# ---------- 2 lunes
t=S0('A01'); tela(t+.15,.6,.03); pop(S0('A02')+.95,.06); fuu(S0('A03')+.1,.05,1.4,-.4,200,1100); t=S0('A05'); [pon(metal((1900,2750,3900),20,.18),t+q,.035,.3) for q in(2.75,3.0)]; pop(t+.45,.05)
t=S0('A07'); raya(t+1.5,.8,.030); t=S0('A09'); [rechina(t+.75+.60*k,.16,.010,700,900) for k in range(3)]; paso(t+1.9,.03); fuu(S0('A10')+.2,.045,2.,.3,180,900)
# ---------- 3 cada noche
t=S0('B01'); fuu(t+.2,.04,.6); t=S0('B02'); [pon(soplo(.22,900,4200,.5),t+.10+.571*k/1.0,.045,.2) for k in range(7)]; [pop(t+q,.030) for q in(.4,1.1,1.9,2.6,3.3)]; t=S0('B03'); [pon(soplo(.17,900,4200,.5),t+.08+.242*k,.05,.2) for k in range(4)]
t=S0('B03b'); [pon(metal((2100+400*g.random(),3300,4800),22,.16),t+q,.018,g.uniform(-.5,.5)) for q in(.3,.9,1.3,2.0,2.6)]; pop(S0('B04')+.66,.05); [ronca(S0('B05')+q,.05) for q in(.10,)]
t=S0('B06'); [pon(soplo(.45,1600,7000,.35),t+.12+.952*k,.05,.1) for k in range(3)]; t=S0('B07'); arena(t+.2,.03); fuu(t+1.2,.05,1.2)
t=S0('B08'); coc(t+.10,.035,-.3); pon(golpe(.05,[(1400,.6),(2300,.3)],80,.4,6000),t+1.22,.10,-.1); coc(t+2.0,.035,-.3); t=S0('B09'); [(pon(chirp(900,600,.10,1)*np.exp(-T(.10)*20),t+q,.05),pon(metal((2300,3400,4700),22,.15),t+q+.20,.035,.3)) for q in(1.05,1.75,2.25)]; coc(t+2.45,.05,-.3)
t=S0('B10'); [raya(t+max(0,-1.2+.95*k),.55,.035,-.3+.15*k) for k in range(1,5) if -1.2+.95*k+.55>0]; raya(S0('B11'),1.2,.040,.2); [barre_(S0('B12')+q,.030,.4) for q in(.05,.5,.95)]
# ---------- 4 la última
[barre_(S0('C01')+.45*k,.045,.4) for k in range(5)]; barre_(S0('C02')+.02,.05,.2); madera(S0('C02')+.42,.06,.2); t=S0('C04'); rechina(t+.08,.6,.030,300,520,.3); madera(t+.76,.20,.3,.6); t=S0('C05'); [llaves(t+q,.022,.2) for q in(.05,1.3,2.6,3.9)]; dong(S0('C06')+.12,.13)
t=S0('C07'); [ronca(t+q,.035,p) for q,p in((.1,-.5),(.6,0),(1.6,-.5),(1.2,.4))]; t=S0('C08'); [ollaz(t+q,.030,p,k) for q,p,k in((.25,-.2,1),(.95,0,1.15),(1.7,.2,.9),(2.5,.3,1.2))]; rechina(S0('C09')+.3,.5,.010,260,340); tela(S0('C09')+1.2,.3,.03)
# ---------- 5 la mitad
t=S0('D01'); [pon(soplo(1.1,140,900,.5),t+.1+1.0*k,.10,.4-.2*k) for k in range(4)]; rechina(t+.6,.9,.012,180,240,.3); ronca(t+1.5,.030,.2); ronca(t+3.0,.030,.1); t=S0('D02'); pon(soplo(.5,140,900,.5),t,.09); madera(t+.42,.12,.1,.5); pon(soplo(.8,140,900,.6),t+.4,.09,.2); madera(t+1.22,.12,.3,.5)
tela(S0('D03')+.1,.95,.07); t=S0('D04'); rechina(t+.10,.25,.03,500,900); [ollaz(t+.30+.11*k,.05+.01*k,(-1)**k*.4,.9+.1*k) for k in range(6)]; tela(t,.2,.05)
t=S0('D05'); [(ollaz(t+.02+.13*s,.045,p,k),ollaz(t+.44+.13*s,.085,p,k*.95),ollaz(t+.68+.13*s,.035,p,k)) for s,p,k in((0,-.6,1.),(1,-.3,1.15),(0,0,.86),(2,.3,1.08),(1,.6,.95),(2,-.4,1.2))]; [pop(t+q,.06) for q in(.55,.65,.75,.9,1.05)]
t=S0('D06'); temblor(t,S1('D06'),.05); [pon(golpe(.7,[(46,1),(70,.6)],6,.4,600),t+q,.20) for q in(.05,1.5)]; fuu(t+.5,.10,2.2,0,90,900); rechina(t+1.9,.9,.014,120,90)
t=S0('D07'); pop(t+1.06,.16); [tac(t+1.15+.075*k,.045,(-1)**k*.3) for k in range(12)]; fuu(S0('D08')+.1,.06,1.3); rechina(S0('D09')+.2,1.3,.016,190,150,-.3); temblor(S0('D09'),S1('D09'),.02)
t=S0('D10'); ollaz(t+.38,.18,.2); ollaz(t+.62,.08,.2,1.1); boing(t+.42,.10,150); fuu(t+.56,.14,.32,-.3,120,1400); pon(golpe(1.1,[(44,1),(66,.7),(98,.4)],4.5,.6,900),t+.84,.40); crac(t+.86,.34,-.1); [madera(t+1.05+.09*k,.09-.015*k,-.1,.7) for k in range(5)]
t=S0('D11'); [madera(t+q,.05,-.2,.8) for q in(.12,.45)]; t=S0('D12'); [madera(t+q,v,0,.9) for q,v in((1.08,.09),(1.75,.05),(2.38,.09))]
# ---------- 6 playa
t=S0('E01'); [arena(t+.19*k,.05,-.1) for k in range(int((S1('E01')-t)/.19))]; [arena(t+.1+.31*k,.03,.3) for k in range(8)]; rechina(S0('E03')+.15,.5,.012,1300,1700); t=S0('E04'); [pop(t+.55+.13*k,.05+.01*k) for k in range(6)]
t=S0('E05'); pop(t+.2,.09); pop(t+.32,.07); coc(t+.95,.04,-.3); t=S0('E06'); [(oop(t+q,.09),rechina(t+q,.22,.012,260,330)) for q in(.32,1.12,1.92)]
t=S0('E07'); d=S1('E07')-t; madera(t+.05,.10,0,.5); [(plop(t+d*q,.10),fuu(t+d*q,.08,.4)) for q in(.37,.68)]; [madera(t+d*.70+.24*k,.05,.2,.6) for k in range(4)]; t=S0('E10'); [tac(t+3.0+.13*k,.05,-.5+.2*k) for k in range(6)]; fuu(S0('E12')+.75,.03,.5)
t=S0('E13'); [crac(t+q,v) for q,v in((.55,.06),(1.15,.08),(1.7,.11))]
# ---------- 7 lo que cuesta
llaves(S0('F02')+.05,.05,.2); llaves(S0('F03')+.1,.018,.2); llaves(S0('F03')+1.3,.025,.2); t=S0('F04'); [barre_(t+.30*k,.05,-.2+.1*(-1)**k) for k in range(int((S1('F04')-t)/.30))]; t=S0('F05'); llaves(t+.1,.018,.1); llaves(t+1.62,.035,0); pon(golpe(.16,[(100,.8),(210,.3)],24,.6,1800),t+1.95,.12); pon(metal((1500,2300,3400),12,.4),t+1.95,.020)
t=S0('F07'); rechina(t+.4,.5,.012,380,520); pop(t+.95,.12); fuu(t+1.0,.03,.7); t=S0('F08'); [pop(t+.5+.196*k,.018) for k in range(6)]; t=S0('F09'); pon(golpe(.5,[(62,1),(110,.6)],9,.7,1400),t+1.80,.26,.2); arena(t+1.80,.08,.2)
# ---------- 8 campanario
t=S0('G01'); [arena(t+.3+.12*k,.05,(-1)**k*.4) for k in range(5)]; [tela(t+.8+.1*k,.2,.03,(-1)**k*.4) for k in range(5)]; t=S0('G02'); temblor(t,S1('G02'),.07); [rechina(t+.05+.9*k,.7,.022,140,190) for k in range(2)]; dong(t+.5,.035)
t=S0('G03'); [arena(t+.119*k,.022,-.5+.03*k) for k in range(14)]; temblor(t+1.8,S1('G03'),.06); rechina(t+1.9,1.4,.022,150,260); q=S0('G04'); plop(q+.10,.42); dong(q+.22,.16); fuu(q+.12,.12,.9,0,200,2400); pop(q+1.22,.10); pop(q+1.34,.08); dong(q+1.35,.06)
for k,i_ in enumerate(('G05','G06','G07','G08','G09')): q=S0(i_)+(.27 if k==0 else .19); fuu(q-.12,.07,.25); tac(q,.20,(-1)**k*.2); pop(q+.05,.10)
t=S0('G09'); [tac(t+.45+.18*k,.05,(-1)**k*.4) for k in range(5)]; t=S0('G10'); q=T(1.25); pon(fil(g.normal(0,1,len(q))*(.5+.5*np.sign(np.sin(2*np.pi*9*(q-.35*q**2)))),300,2600)*(1-q/1.3),t,.05,.3); ollaz(t+1.26,.05,.0,1.3); coc(t+1.4,.05,-.2)
# ---------- 9 final
t=S0('I01'); [pon(golpe(.35,[(62,1),(98,.6)],13,.4,900),t+.05+.25*k,.13,(-1)**k*.25) for k in range(int((S1('I01')-t)/.25))]; dong(t+.4,.05); [pon(golpe(.13,[(300+60*k,.5),(720,.2)],24,.25,1700),t+2.4+.05*k,.03,(-.5,.5,.1,-.2)[k]) for k in range(4)]
t=S0('I02'); fuu(t+.65,.05,.35); [paso(t+1.12+.03*k,.05,-.4+.2*k) for k in range(4)]; t=S0('I03'); [(fuu(t+q,.04,.25),paso(t+q+dd,.10)) for q,dd in((.45,.48),(1.05,.42),(1.6,.36))]
q=next(f[1] for f in FR if f[4]=='I04' and f[0]=='berta'); raya(q+1.0,.6,.030,-.2); t=S0('I05'); raya(t+1.0,.8,.035,.3); dong(t+1.9,.07); t=S0('I06'); dong(t+1.3,.15); [arena(t+.38*k,.05,-.3) for k in range(8)]
t=S0('I07'); [(rechina(t+q,.28,.014,320,420),oop(t+q+.05,.05)) for q in(.42,.92,1.42)]; coc(t+1.75,.05,.2); t=S0('I08'); [ronca(t+q,.022,p) for q,p in((.2,-.4),(.9,.3),(1.6,0))]; t=S0('I09'); dong(t+.10,.07); dong(t+1.5,.06); tela(S0('I10')+.1,1.4,.06)
t=S0('I11'); dong(t+.9,.05); [pop(t+o,.10) for o in(.55,.91,1.27)]; [ding(t+1.45+.16*k,.040,(2093,2637),.5) for k in range(4)]
mez=src[j:].replace('/root/m/',H).replace("fade[-int(.35*SR):]=np.linspace(1,0,int(.35*SR))","fade[-int(1.0*SR):]=np.linspace(1,0,int(1.0*SR))")
mez=mez.replace("fade=np.ones(NN)","sube=np.ones(NN); [sube.__setitem__(slice(int(a*SR),int(b*SR)),v) for a,b,v in((S0('H05'),S0('H05')+1.4,1.6),(S0('H05')+1.45,S1('H05'),.15),(S0('D05'),S1('D05'),1.2),(S0('D06'),S0('D06')+4.6,1.5),(S0('D10')+.86,S1('D10'),.0),(S0('E02'),S1('E02'),1.5),(S0('E12'),S1('E12'),1.4),(S0('F07'),S1('F09'),1.45),(S0('G04'),S1('G04'),1.5),(S0('I01'),S1('I01'),1.3),(S0('I11'),D,1.4))]; kk=np.hanning(int(.12*SR)); sube=conv(sube,kk/kk.sum()); mus*=sube[:,None]; fade=np.ones(NN)"); exec(mez)
