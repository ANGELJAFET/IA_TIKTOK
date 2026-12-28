"""Efectos hechos por código + mezcla de La hora que nos falta."""
s=open('sonido.py').read(); exec(s[:s.index('# 1. barrer')])
tail=s[s.index("voz=rd('voz.wav')"):]
def campg(t,v,f=294,d=2.6): camp(t,v,f,d,.05); pon(golpe(.09,[(f*4.1,.6),(f*6.3,.4)],60,.5,7000),t,v*.8)
def grave(t,v,f=46,d=1.4): pon(golpe(d,[(f,1),(f*1.55,.7),(f*2.3,.35)],3.4,.5,500),t,v)
def papel(t,v,d=.22): pon(fil(g.normal(0,1,int(d*SR)),1800,8000)*np.sin(np.pi*T(d)/d)**1.4*(.6+.4*np.sin(2*np.pi*31*T(d))),t,v,g.uniform(-.3,.3))
def roce(a,n,p,v,lo=1200,hi=6500):
    for k in range(n): pon(soplo(p*.95,lo,hi,.45),a+k*p,v,.3*(-1)**k)
calle_=lambda a,b,v=.010:(pajaros(a,b,max(2,int((b-a)*1.5)),v),viento(a,b,.012))
# 1. la nota y el pueblo
papel(.02,.05,.3); papel(.9,.03); amb(0,F('A02'),80,400,.006); calle_(S('A03'),F('A05')); 
for t in np.arange(S('A03')+.1,F('A03'),.29): paso(t,.045,.2*(-1)**int(t*7))
t=V('A04')[0][2]-.45; [campg(t+k*.56,.11 if k==0 else .075) for k in range(3)]; aleteo(t+.15,4,.03)
[pop(S('A05')+.45+.09*k,.03) for k in range(4)]
t=V('A06')[1][1]-.30; pon(soplo(.55,250,4200,.75),t-.1,.14); tk=t
[tic(t-.25+.05*k,.045,k) for k in range(9)]; campg(t+.22,.05,392,1.8); calle_(S('A07'),F('A14'),.007)
pop(S('A08')+.2,.03)
for i in('A10','A11'): pon(soplo(.22,900,5200,.5),S(i)-.10,.05)
roce(S('A11')+.1,2,.22,.03); pon(golpe(.12,[(420,.6),(980,.3)],36,.3,3500),S('A12')+.25,.06,.2); cruj(S('A12')+.5,.4,.02,120,170)
t=V('A13')[1][1]-.12; boing(t,.09,150,.45); pon(golpe(.16,[(210,.8),(460,.5)],28,.7,2600),S('A14')+.03,.12)
# 2. la noche
amb(S('A15'),F('A19'),70,320,.008)
q=S('A15')+.1
while q<F('A19')-.4: pon(np.sin(2*np.pi*4100*T(.05))*np.sin(np.pi*T(.05)/.05)*np.sin(2*np.pi*60*T(.05)),q,.010,.6); q+=.58
cruj(S('A15')+.25,.5,.016,90,130)
for t in(S('A15')+.9,S('A15')+1.5,S('A16')+.15,S('A16')+.55,S('A16')+.9,S('A17')+.02,S('A18')+.02,S('A19')+.02): papel(t,.05)
t=V('A19')[0][2]-.05; grave(t,.20,55,1.2)
# 3. las tres
viento(S('A20'),F('A21'),.014); T_=V('A20')[0][2]; [campg(T_+k,.13) for k in(-.62,-.12,.34)]
t=S('A21'); [tic(t+.15+.25*k,.03,k) for k in range(5)]
t=S('A22'); pon(chirp(520,90,.5,.6)*np.exp(-T(.5)*4),t-.05,.10); amb(t+.3,F('A23'),1500,4000,.003)
grave(S('A24')+.15,.24,40,1.6); viento(S('A24'),F('A24'),.05,60,420); pon(soplo(1.3,40,300,.7),S('A24')+.1,.20)
# 4. la mano
pon(soplo(1.1,60,900,.55),S('A25')-.05,.24); grave(S('A25')+.8,.18,44,1.0); pon(soplo(.8,60,700,.4),S('A26'),.16)
d=F('A27')-S('A27'); t=S('A27')+d*.10; pop(t,.07); pon(soplo(d*.7,120,1600,.5),t,.10); pon(golpe(.22,[(190,.7),(420,.5)],24,.6,2600),S('A27')+d*.88,.13)
roce(S('A28')+.02,4,.26,.09,700,5200); [pon(golpe(.05,[(900,.4)],80,.8,4000),S('A28')+.05+.26*k,.03) for k in range(4)]
t=V('A29')[0][1]+.62; pon(soplo(.5,80,1200,.7),t-.45,.12); pop(t,.08)
for k in range(5): grazn(t+.08+.21*k,.055*(1-.08*k),.17)
aleteo(t+.1,8,.045,.11); aleteo(S('A30'),6,.02,.12); grave(S('A31')+.05,.10,52,.8); grazn(S('A31')+.35,.03,.2); viento(S('A31'),F('A32'),.02,100,700)
# 5. el cuarto grande
pon(soplo(.9,200,3200,.25),S('A33')-.05,.08); amb(S('A33'),F('A47'),60,260,.012)
bril(S('A33')+.1,7,.9,.012); pon(golpe(.35,[(120,.7),(240,.4)],16,.5,1200),S('A36')+.1,.07); cruj(S('A36')+.35,.4,.018,70,110)
def risas(a,b,n,v):
    for t in g.uniform(a,b,n):
        f0=g.uniform(620,980)
        for k in range(int(g.integers(3,6))): q=T(.09); pon(fil(np.tanh(2*np.sin(2*np.pi*np.cumsum(f0*(1.15-1.8*q))/SR)),500,1700)*np.sin(np.pi*q/.09),t+k*.13,v,g.uniform(-.5,.5)); f0*=.96
risas(S('A37')+.1,F('A37')-.6,3,.016); [pon(golpe(.14,[(210,.8),(330,.4)],30,.2,1500),S('A37')+.35+.7*k,.035,-.4) for k in range(3)]; pajaros(S('A37'),F('A37'),4,.007)
roce(S('A41')+.05,8,.20,.05,600,4200); papel(S('A41')+.1,.03)
t=V('A43')[1][1]+.05; pop(t,.06); bril(t+.03,8,.7,.014); bril(S('A44')+.2,6,1.2,.010)
# 6. la otra campana, mucho más grande
T_=V('A45')[1][2]+.12
for k in range(3): campg(T_+.45*k,.13,147,2.4); grave(T_+.45*k,.10,49,1.0)
[tic(S('A46')+.05+.25*k,.05,k) for k in range(4)]; [tic(S('A47')+.1+.25*k,.022,k) for k in range(7)]
t=V('A47')[1][1]+.1; pop(t+.05,.02); pon(chirp(420,70,.6,.6)*np.exp(-T(.6)*4),F('A47')-.45,.08)
t=S('A48'); pon(golpe(.09,[(1200,.5),(2600,.4)],70,.6,7000),t+.30,.08); pon(soplo(2.4,35,500,.85),t+.15,.34); grave(t+.5,.26,34,2.0); grave(t+1.5,.24,38,1.1)
# 7. la pregunta
i,j=int((F('A48')-.10)*SR),int(F('A48')*SR); fx[i:j]*=np.linspace(1,0,j-i)[:,None]; fx[j:int((S('A49')+.05)*SR)]=0
calle_(S('A49')+.1,D,.006); papel(V('A50')[1][2]-.55,.05,.3); campg(V('A50')[1][2]+.75,.05,294,1.2)
a=tail.index("voz0=voz.copy()"); b=tail.index('\n',a); tail=tail[:a]+"voz0=voz.copy(); eco(S('A35'),F('A35'),.16,1.0); eco(S('A38'),F('A40'),.14,.9); eco(S('A15'),F('A19'),.08,.6); eco(S('A30'),F('A30'),.14,.9); eco(S('A33'),F('A34'),.10,.9); eco(S('A46'),F('A47'),.10,1.0)\nm0=mus.copy(); i,j=int((F('A48')-.10)*SR),int(F('A48')*SR); mus[i:j]*=np.linspace(1,0,j-i)[:,None]; mus[j:int((S('A49')+.02)*SR)]=0"+tail[b:]
tail=tail.replace('i,j=int((a-.02)*SR)','i,j=max(0,int((a-.02)*SR))').replace('*1.65','*2.05'); exec(tail)
