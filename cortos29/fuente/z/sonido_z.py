import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../com']
from son3 import *
fue=[x for x in NOM if x not in('Z07','Z08','Z10','Z11')]; noc=['Z09','Z12','Z22']
for a,b in tr(fue): marea(a,b,.85)
for a,b in tr([x for x in NOM if x not in fue]): marea(a,b,.22)
for a,b in tr(noc+['Z10','Z11']): grillos(a,b,.008)
[gaviota(A[x]+o,.012,p) for x,o,p in(('Z01',2.6,.5),('Z05',.2,-.5),('Z15',.4,.5),('Z20',3.,-.4),('Z26',1.2,.4))]
for k,t in enumerate(np.arange(A['Z01']+.1,Z['Z01'],1/2.1)): arena(t,.045,(-1)**k*.3)
mundo_raro(1); t=F('Z03',1)+.95; ola(t-1.2,2.4,.17,.1); arena(t,.13); 
for q in ini[[f[4] for f in TI['frases']].index('Z05'):][:3]: ola(q-.5,1.2,.13); arena(q+.18,.13); pop(q+.18,.05,420)
[pop(A['Z06']+x,.025,g.uniform(900,1400)) for x in np.arange(.2,Z['Z06']-A['Z06'],.55)]; din(F('Z06',1)+.9,.022,(1760,2217),.8)
mad(A['Z07']+.35,.04,-.3,1.6); T1,T2=F('Z08',1),F('Z08',2); [(mad(T1-.30+.3125*k,.10,.5-.18*k,.75) if k%2 else paso(T1-.30+.3125*k,.07,.5-.18*k)) for k in range(4)]; [moneda(T2+x,.05,.1) for x in(.05,.52,.62,.72)]
t=P('Z09','cortaron')+.15; [pon(golpe(.03,[(1900,.6)],90,.8,8000),t-.35+x,.06) for x in(0,.07,.16,.24)]; pon(golpe(.06,[(1500,.8),(600,.6)],60,.8,7000),t,.16); q=T(.6); pon(np.sin(2*np.pi*np.cumsum(260*np.exp(-q*5)+50)/SR)*np.exp(-q*5),t,.07); llaves(F('Z09',1)+.1,.040,.1); llaves(F('Z09',1)+1.0,.022,.1)
t=F('Z10',1)-.75; pon(soplo(.5,500,3500,.6),t,.05); pon(golpe(.09,[(210,.6)],40,.9,2400),t+.05,.07); tela(F('Z10',1)-.1,.4,.03); din(F('Z10',1)+.1,.03,(1319,1661,1976),1.2)
t=F('Z11',1)+.35; bum(t,.16,.8); din(P('Z12','mandaba')+.05,.03,(1976,2637),1.2); tela(A['Z13']+.5,.4,.03); t=F('Z13',1)-.05; plaf(t+.05,.10,-.1); plaf(t+.17,.08,.1); ola(t,2.4,.10)
t=A['Z14']; ola(max(0,t-.4),1.6,.14); arena(t+.35,.12); bum(F('Z14',1)+.5,.10,.6); t=A['Z15']; [(mad(t+.3+.8*k,.035,.3,.6),pon(soplo(.5,300,1800,.5),t+.35+.8*k,.05,.3)) for k in range(int((Z['Z15']-t)/.8))]
t=A['Z16']; mad(t+.1,.08,0,.5); [mad(q,.025,g.uniform(-.6,.6),g.uniform(.8,1.5)) for q in np.sort(g.uniform(t,Z['Z16'],9))]; tela(A['Z17']+.1,.3,.03); pop(F('Z19')-.35,.04,300)
t=A['Z20']; [plaf(t+.10+.15*i,.07,(-1)**i*.4) for i in range(5)]; pon(soplo(1.6,250,2200,.5),P('Z20','izquierdos')-.1,.07,.6); pon(soplo(1.6,250,2200,.5),P('Z20','derechos')-.1,.07,-.6)
t=A['Z21']; [tela(t+.2+.98*k,.25,.035) for k in range(4)]; t=A['Z22']; pon(soplo(.45,1800,7500,.4),t+.05,.06); t=P('Z22','luz')+.42; [pon(golpe(.03,[(1900,.6)],90,.8,8000),t+.40+x,.05) for x in(0,.08,.16)]; pon(golpe(.05,[(1700,.8)],60,.7,8000),t+.62,.13); din(t+.66,.04,(1319,1568,1976,2637),1.4)
t=A['Z23']; [mad(q,.03,g.uniform(-.7,.7),g.uniform(.8,1.4)) for q in np.sort(g.uniform(t,F('Z23',1)-.2,10))]; [moneda(t+x,.02,.4) for x in(.5,1.1)]; mad(F('Z23',1)+.15,.11,0,.7)
t=P('Z24','derechos')-.25; arena(t+.3,.10,.2); arena(t+.62,.12,.2); pop(t+.30,.05,300); T2=F('Z25',1)-.15; [arena(q,.13,(-1)**k*.25) for k,q in enumerate(np.arange(A['Z25']+.05,T2,1/3.6))]; pon(soplo(.4,300,3000,.8),T2-.2,.06); [arena(q,.05,(-1)**k*.5) for k,q in enumerate(np.arange(T2+.1,Z['Z25'],1/4.4))]
[arena(q,.055,(-1)**k*.15) for k,q in enumerate(np.arange(A['Z26']+.05,D-.4,1/3.4))]; din(A['Z27']+.25,.035,(1568,1976,2349),1.2)
# ---- música: guitarra y marimba en sol mayor, seis por ocho; el tema se completa hasta el final
G_,C_,D_,Em,Am,Bm='G2 D3 G3 B3','C3 G3 C4 E4','D3 A3 D4 F#4','E2 B2 E3 G3','A2 E3 A3 C4','B2 F#3 B3 D4'
T1_=[('D5',1),('G5',1),('B5',2),('A5',1),('G5',1),('E5',3)]; T2_=[('D5',1),('G5',1),('A5',2),('B5',1),('A5',1),('G5',3)]; b_=.30
def gui(a,b,cs,v=54,p=.20): arpe('gui',a,b,cs,p,v,.9)
def baj(a,b,L,p=.60,v=70): osti('baj',a,b,L,p,v,v,.7)
t=.05; [n('mar',t+.2*k,x,.4,62) for k,x in enumerate(('G4','B4','D5','B4','G4','B4','D5','B4'))]; gui(.05,Z['Z02'],[G_,C_,G_,D_]); baj(1.7,Z['Z02'],['G2','D2','C2','D2']); mel('mar',A['Z02'],T1_,b_*.9,64,Z['Z02'])
gui(A['Z03'],Z['Z05'],[G_,Em,C_,D_,G_,D_],56); baj(A['Z03'],Z['Z05'],['G2','D2','E2','B2','C2','G2','D2','A2']); mel('fla',A['Z03']+.1,T1_,b_,58,Z['Z03']); [ac('mar',q[1]+.18,c,.4,74) for q,c in zip([f for f in TI['frases'] if f[4]=='Z05'],('G4 B4 D5','A4 C5 E5','B4 D5 G5'))]
gui(A['Z06'],Z['Z06'],[C_,Bm,Am],50); n('cel',F('Z06',1)+.9,'F#6',1.,58); n('cel',F('Z06',1)+1.05,'A5',1.,52); gui(A['Z07'],Z['Z08'],[G_,Em,C_,D_],54); baj(A['Z07'],Z['Z08'],['G2','D2','E2','B2']); mel('cla',A['Z07']+.2,[(x[:-1]+'4',d) for x,d in T1_],b_,60,Z['Z07']); mel('acc',F('Z08',1)-.2,[('G3',1),('B3',1),('D4',1),('G4',2),('F#4',1),('E4',1),('D4',2)],.24,70,Z['Z08']-.2)
t=P('Z09','cortaron')+.15; gui(A['Z09'],t,[Em,Bm],48); colch('cue',t+.3,Z['Z09'],['E3 G3 B3','A2 E3 C4'],40); n('vc',t+.1,'E2',1.6,60); gui(A['Z10'],Z['Z11'],[Em,C_,G_,D_,Am],44,.26); mel('box',F('Z10',1)-.1,T1_,.42,60,Z['Z10']); colch('cue',F('Z10',1),Z['Z10'],[C_,G_],44)
colch('cue',A['Z11'],Z['Z12'],[Am,Em,C_,D_],44); mel('vc',A['Z11']+.2,[('A3',2),('B3',1),('C4',3),('B3',2),('E3',3)],.36,58,Z['Z11']); [n('cel',P('Z12','mandaba')+.2*k,x,1.,58) for k,x in enumerate(('D6','G6','B6'))]
gui(A['Z13'],Z['Z14'],[G_,D_,Em,C_,Am],50); colch('cue',A['Z13'],Z['Z14']-.8,[G_,D_,Em,C_],46); mel('fla',A['Z13']+.2,T1_,.42,58,Z['Z13']); mel('fla',F('Z13',1),T2_[:4],.42,56,Z['Z13']); n('mar',F('Z14',1)+.5,'D#4',.8,64)
a,b=A['Z15'],Z['Z16']; gui(a,b,[C_,D_,G_,Em],60); baj(a,b,['C2','G2','D2','A2','G2','D2','E2','B2'],.42,78); rampa('cue',a,F('Z15',1),60,112); colch('cue',a,b,[C_,D_,G_+' D4',Em],58); mel('mar',a+.1,T1_,b_*.85,68,b); mel('acc',A['Z16']+.1,T2_,b_*.85,58,b)
vol('cue',A['Z17'],84); gui(A['Z17'],Z['Z18'],[C_,G_,Am],46,.26); t=A['Z19']; ac('cue',t,'A2 C3 E3 G3',F('Z19')-t,48); n('piz',F('Z19')+.05,'D3',.4,64); [n('cel',FF('Z19')+.05+.13*k,x,.5,58) for k,x in enumerate(('D6','A5','F#5','D5'))]
a,b=A['Z20'],Z['Z21']; gui(a,b,[G_,Bm,C_,D_,Em,C_,G_],52,.22); colch('cue',a,Z['Z20'],[G_+' D4',Bm,C_,D_],52); mel('fla',a+.2,T1_,.40,62,Z['Z20']); mel('fla',a+.2+10*.40,T2_,.40,60,Z['Z20']); mel('box',A['Z21']+.2,T1_,.38,56,Z['Z21'])
a=A['Z22']; t=P('Z22','luz')+1.04; colch('cue',a,t,[Em,C_,Am],42); gui(a,t,[Em,C_,Am],44,.28); vol('cue',t,112); ac('cue',t,'G2 D3 G3 B3 D4 G4',Z['Z22']-t+.2,70); ac('cor',t,'B3 D4 G4',Z['Z22']-t+.2,58)
a,b=A['Z23'],Z['Z25']; gui(a,b,[G_,Em,C_,D_],58,.18); baj(a,b,['G2','D2','E2','B2','C2','G2','D2','A2'],.36,80); osti('bat',a,b,[70,82,70,70,82,70],.18,48,48,.2); mel('mar',a+.1,T1_,b_*.8,68,F('Z23',1)-.2); mel('acc',F('Z23',1)-.05,[('E3',1),('D#3',1),('D3',1),('C#3',2)],.22,76,Z['Z23']); mel('cla',A['Z24']+.2,[(x[:-1]+'4',d) for x,d in T2_],b_*.9,62,Z['Z24']); mel('mar',A['Z25']+.05,T1_,b_*.7,70,b)
a=A['Z26']; vol('cue',a,108); colch('cue',a,D-.1,[C_+' G4',G_+' D4',Am+' E4',D_+' A4',G_+' D4 G4'],58); gui(a,D-1.,[C_,G_,Am,D_,G_],58,.20); q=mel('fla',a+.1,T1_,.40,68); mel('box',a+.1,T1_,.40,52); mel('fla',q,T2_,.40,68,D-.5); ac('gui',D-1.0,'G2 D3 G3 B3 D4 G4',1.,64)
mezcla(VD+'/mezcla.wav',kfx=1.25,kpar=1.0)
