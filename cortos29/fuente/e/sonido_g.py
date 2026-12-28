"""Efectos por código + mezcla de Mi gallo se tragó el sol."""
s=open('sonido.py').read(); exec(s[:s.index('# 1. barrer')]); tail=s[s.index("voz=rd('voz.wav')"):]
def campg(t,v,f=294,d=2.6): camp(t,v,f,d,.05); pon(golpe(.09,[(f*4.1,.6),(f*6.3,.4)],60,.5,7000),t,v*.8)
def grave(t,v,f=46,d=1.4): pon(golpe(d,[(f,1),(f*1.55,.7),(f*2.3,.35)],3.4,.5,500),t,v)
def grillos(a,b,v=.009):
    q=a+.1
    while q<b-.1: pon(np.sin(2*np.pi*4100*T(.05))*np.sin(np.pi*T(.05)/.05)*np.sin(2*np.pi*60*T(.05)),q,v,.6 if int(q*2)%2 else -.6); q+=.47
def calor(a,b,v=.02): amb(a,b,90,340,v)   # el zumbido tibio del sol
def pio(t,v,f=2300,d=.10): pon(chirp(f,f*1.45,d,.7,(1,.25))*np.sin(np.pi*T(d)/d)**1.2,t,v,.1)
def olla_(t,v): pon(metal([523,1187,1840,2630,3410],5.5,1.1),t,v,.1); pon(golpe(.10,[(320,.7),(900,.5)],40,.5,6000),t,v*1.4,.1)
def clo(t,v,f=430,d=.11): q=T(d); fr=f*(1+.35*np.sin(np.pi*q/d)); ph=2*np.pi*np.cumsum(fr)/SR; pon(fil(np.tanh(2.2*np.sin(ph)+.8*np.sin(2*ph)),350,2600)*np.sin(np.pi*q/d)**.7,t,v,.1)
def cloc(t,v,n=3): [clo(t+.15*k,v*(1-.1*k),430+40*k,.09 if k<n-1 else .16) for k in range(n)]
def aah(t,v): [pon(golpe(.13,[(300+60*k,.5),(720,.2)],24,.25,1700),t+.05*k,v,(-.5,.5,.1,-.2)[k]) for k in range(4)]
# noche
for a,b in(('B01','B02'),('B08','B14'),('B18','B22'),('B24','B27'),('B29','B30')): grillos(S(a),F(b)); amb(S(a),F(b),70,300,.006)
calor(S('B01'),F('B02')); calor(S('B11'),F('B13')); calor(S('B24'),F('B27'),.026)
grave(.0,.16,52,1.0); cloc(.30,.05); cloc(S('B02')+.75,.035,2)
# baja el sol
pon(chirp(330,150,1.1,1.)*np.sin(np.pi*T(1.1)/1.1),S('B03'),.035); viento(S('B03'),F('B06'),.016)
d=F('B04')-S('B04'); pon(soplo(d,60,420,.75),S('B04'),.22); [pon(golpe(.10,[(150,.8),(280,.4)],40,.5,1500),S('B04')+d*(1-(1-k/9)**1.5),.05) for k in range(3,10)]
[pon(golpe(.09,[(230+20*k,.7),(520,.4)],45,.3,2600),S('B05')+.1+1.2*(1-(1-k/8)**1.7),.045,-.3) for k in range(9)]; pop(S('B05')+1.35,.04); bril(S('B05')+1.4,5,.6,.010); [pon(golpe(.07,[(260,.6)],50,.3,2400),S('B05')+1.42+.14*k,.025) for k in range(3)]
clo(S('B06')+.2,.06,470,.12); clo(S('B06')+.6,.06,560,.16)
t=S('B07'); aleteo(t+.10,6,.10,.075); pon(soplo(.35,600,4200,.4),t+.60,.08); grave(t+.72,.30,40,1.4); bril(t+.95,4,.4,.009); calor(t+.9,F('B07'),.03)
# la olla, el reloj
olla_(S('B08')+.05,.05); olla_(V('B08')[0][2]-.25,.03); aah(S('B08')+.12,.03)
for k in range(5): tic(S('B09')+.08+.25*k,.07,k)
campg(S('B09')+.35,.09,262,2.4); viento(S('B10'),F('B10'),.02)
# provecho
for k in range(3): pon(soplo(.45,300,1800,.5),S('B11')+.2+.55*k,.035,(-1)**k*.4)
amb(S('B12'),F('B12'),3500,9000,.010); [pon(soplo(.22,900,5200,.6),S('B12')+.2+.28*k,.035) for k in range(3)]
T0=V('B13')[0][2]-.25; [(cruj(T0+.09*k,.22,.018,130+9*k,210),pop(T0+.09*k+.35,.022)) for k in range(8)]
# que lo escupa
[pon(soplo(.10,2200,7000,.5),S('B14')+.05+.185*k,.030,(-1)**k*.3) for k in range(8)]
t=S('B15')+.42; pon(soplo(.22,300,3000,.5),t-.06,.12); boing(t+.02,.06,230,.35); clo(S('B15')+1.0,.05,380,.14)
[pon(golpe(.06,[(1500,.3)],70,.9,8000),S('B16')+.10+.13*k,.045) for k in range(5)]
t=S('B16'); q=T(.34); pon(fil(g.normal(0,1,len(q)),500,2600)*(q/.34)**2,t+.66,.05); clo(t+.72,.05,600,.26); q=T(.22); pon((np.tanh(3*np.sin(2*np.pi*np.cumsum(np.interp(q,[0,.05,.22],[900,1250,420]))/SR))*.7+fil(g.normal(0,1,len(q)),1200,8000)*1.2)*np.exp(-q*13),t+1.02,.13); aleteo(t+1.05,3,.04)
clo(V('B17')[0][2]+.12,.05,360,.16)
# raro
[clo(S('B18')+x,.045,480,.10) for x in(.2,.7)]; pon(golpe(.08,[(700,.4),(1500,.3)],40,.3,6000),S('B19')+.05,.04); q=T(.40); pon(fil(g.normal(0,1,len(q)),500,1900)*np.sin(np.pi*q/.40),V('B19')[1][1]+.10,.03)
for k in range(5): t=S('B20')+.36*k+.22; pon(golpe(.09,[(190,.7),(380,.4)],44,.5,2600),t,.06,.3-.15*k); pon(soplo(.12,1500,6000,.4),t-.02,.02)
for t in(S('B21')+.56,S('B21')+1.70): pon(chirp(500,1300,.05,.6),t,.05); pon(soplo(.10,2500,9000,.3),t,.05)
u=(F('B22')-S('B22'))*.27
for k in range(1,4): pon(chirp(420-70*k,230-40*k,.35,.7)*np.exp(-T(.35)*6),S('B22')+u*k,.08); grave(S('B22')+u*k,.07,56,.5)
viento(S('B22'),F('B23'),.03); olla_(S('B23')+.05,.06); aah(V('B23')[0][2],.03)
# el oído
pon(soplo(.4,300,1900,.5),S('B24')+.05,.05); TO=[V('B25')[-1][2]+x for x in(.12,.52,.92)]
for t in TO: toc(t,.20,0,.1,1.5); bril(t+.02,1,.05,.010)
t=V('B26')[1][1]+.60; toc(t,.13,0,0,1.5); toc(t+.35,.13,0,0,1.5)
t=S('B28'); aleteo(t+.18,8,.11,.085); [clo(t+.15+.12*k,.05,520+30*k,.10) for k in range(3)]; bril(t+.45,10,.7,.014); pon(golpe(.10,[(170,.7)],40,.5,2200),t+.98,.07)
bril(S('B29')+.1,6,1.2,.010); calor(S('B29'),F('B30'),.03); clo(S('B30')+.3,.05,420,.22)
# frío y calor
t=S('B31'); u=V('B31')[1][1]+.05; viento(t,u,.045,300,1600); [pon(golpe(.04,[(1900,.5)],80,.4,7000),t+.12+.8*k+.05*j,.018) for k in range(3) for j in range(5) if t+.12+.8*k<u]; aleteo(u+.05,6,.09,.075); pon(soplo(.3,600,3800,.4),u+.60,.06); calor(u+.9,F('B31'),.04); bril(u+1.0,5,.5,.010)
viento(S('B32'),F('B33'),.06,250,1900); [grazn(S('B32')+x,.018,.18) for x in(.5,1.25,2.6)]; [nieve(S('B32')+.2+.5*k,.012,.4) for k in range(5)]; grazn(S('B33')+.55,.04,.22)
# nace
[tic(S('B34')+.08+.25*k,.07,k) for k in range(5)]; [campg(S('B34')+.40+.36*k,.075,262,2.2) for k in range(3)]
T0=V('B35')[0][1]+.06; t=S('B35'); [pon(golpe(.05,[(1400+200*k,.6),(3000,.4)],85,.8,9000),t+.02+.06*k,.05) for k in range(4)]
pon(golpe(.12,[(900,.6),(2100,.5)],40,.9,9000),T0,.12); pon(soplo(.9,120,5000,.12),T0-.03,.20); grave(T0,.26,48,1.5); bril(T0+.03,18,.9,.016); pio(T0+.32,.07); pio(T0+.50,.08,2600,.14); aah(T0+.25,.03)
t=S('B36'); q=(2*.52/(9.8/2.25))**.5; olla_(t+.30+q,.22); olla_(t+.30+q+.42,.08); pajaros(t,F('B42'),12,.008); viento(t,F('B39'),.010)
# volar
t=S('B37'); pio(t+.10,.06); aleteo(t+.25,5,.05,.06); pop(t+.62,.05); pon(golpe(.12,[(240,.7),(480,.4)],34,.5,2600),t+.62,.10); pio(t+.86,.05,1900,.16)
t=S('B38'); aleteo(t+.12,8,.12,.075); clo(t+.14,.06,560,.5); pon(golpe(.22,[(95,1),(190,.6)],20,.8,1500),t+.80,.26); pon(soplo(.4,300,2600,.2),t+.80,.09); clo(t+1.10,.04,330,.18)
t=S('B39'); aleteo(t+.15,4,.05,.14); pio(t+.25,.04); pio(t+.60,.05,2500); pon(soplo(.4,300,2600,.6),F('B39')-.40,.08); pio(F('B39')-.36,.07,2700,.18)
t=S('B40'); d=F('B40')-t; pon(chirp(900,260,.42*d,.9)*np.sin(np.pi*T(.42*d)/(.42*d))**.5,t,.030); pon(soplo(1.1,200,5000,.7),t+.42*d-.35,.17); bril(t+.45*d,16,1.0,.014); pon(chirp(300,1250,.9,1.1)*np.sin(np.pi*T(.9)/.9),t+.44*d,.028)
quiq(S('B41')+.08,.20,1.55); campg(S('B41')+.20,.07,294,2.4)
aah(S('B42')+.15,.05); aah(S('B42')+.7,.04)
# con su papá
grillos(S('B43'),F('B44'),.004); viento(S('B43'),D,.010)
for x,f in((.40,300),(1.0,380)): q=T(.55); ph=2*np.pi*np.cumsum(np.interp(q/.55,[0,.3,1],[f*.8,f*1.25,f*.7]))/SR; pon(fil(np.sin(ph)+.4*np.sin(2*ph)+.5*g.normal(0,1,len(q)),250,1600)*np.sin(np.pi*q/.55),S('B43')+x,.028,(-.4,.4)[f>350])
t=V('B44')[1][2]+.05; pon(fil(g.normal(0,1,int(.30*SR)),2200,8000)*np.sin(np.pi*T(.30)/.30)**.8,t,.030)
q=S('B45')+.2
while q<D-.9: pon(fil(g.normal(0,1,int(.7*SR)),250,1300)*np.sin(np.pi*T(.7)/.7)**1.5,q,.030); pio(q+1.0,.010,1500,.30) if q+1.4<D else 0; q+=1.55
a=tail.index("voz0=voz.copy()"); b=tail.index('\n',a); tail=tail[:a]+"voz0=voz.copy(); eco(S('B10'),F('B10'),.12,1.0); eco(S('B29'),F('B30'),.08,.9); eco(S('B32'),F('B33'),.08,.8)\n[mus.__setitem__(slice(int((a_-.03)*SR),int(b_*SR)),mus[int((a_-.03)*SR):int(b_*SR)]*z) for a_,b_,z in((V('B25')[-1][2]+.05,F('B25'),.25),(S('B17'),F('B17'),.6))]"+tail[b:]
tail=tail.replace('i,j=int((a-.02)*SR)','i,j=max(0,int((a-.02)*SR))').replace('*1.65','*2.2'); exec(tail)
