"""Música original de Alguien se robó mi casa (partitura propia, instrumentos de FluidR3). Una canción de cuna en la menor que al final suena en do mayor."""
import os,re
src=open('musica_m.py').read(); i=src.index('# B1 confesi'); j=src.index("EV.sort(key"); H=os.path.expanduser('~/c/m/')
exec(re.sub(r"IN=\{.*?\}","IN={'uke':(0,24),'mar':(1,12),'cue':(2,48),'piz':(3,45),'arp':(4,46),'acc':(5,21),'box':(6,10),'tim':(7,47),'baj':(8,32),'bat':(9,0),'cor':(10,52),'tro':(11,60),'cel':(12,8),'vc':(13,42),'fag':(14,70),'cla':(15,71)}",src[:i],count=1))
S0=lambda i:X[i][0]; S1=lambda i:X[i][1]; L=lambda i:X[i][1]-X[i][0]; W=lambda w,d=0: next(p[0] for p in TI['palabras'] if p[2].strip('¿?¡!.,…').lower()==w and p[0]>=d)
A1=[('A',4,1),('C',5,1),('E',5,1.5),('D',5,.5),('C',5,1),('B',4,1),('A',4,2)]; A2=[('F',5,1),('E',5,1),('C',5,1.5),('D',5,.5),('B',4,1),('G#',4,1),('A',4,2)]        # la nana (8 y 8)
M1=[('C',5,1),('E',5,1),('G',5,1.5),('F',5,.5),('E',5,1),('D',5,1),('C',5,2)]; M2=[('A',5,1),('G',5,1),('E',5,1.5),('F',5,.5),('D',5,1),('B',4,1),('C',5,2)]
def can(ins,t,C,b,v,o=0):
    q=t
    for x,oc,d in C: n(ins,q,f'{x}{oc+o}',d*b*.95,v); q+=d*b
    return q
def arp(t,e,notas,p,v,ins='arp',lar=1.):
    k=0
    while t+k*p<e-.05: n(ins,t+k*p,notas[k%len(notas)],lar,v+(4 if k%len(notas)==0 else 0)); k+=1
def lento(ins,t,e,acs,v):
    d=(e-t)/len(acs); [ac(ins,t+k*d,a,d+.15,v) for k,a in enumerate(acs)]
def paso(t,e,cs,b,v,me='piz',agu='uke'):
    """bajo saltadito y contratiempo"""
    k=0; BB={'Am':('A2','E2'),'Dm':('D2','A2'),'E':('E2','B2'),'F':('F2','C2'),'C':('C2','G2'),'G':('G2','D2')}; AA={'Am':'C4 E4 A4','Dm':'D4 F4 A4','E':'B3 E4 G#4','F':'C4 F4 A4','C':'C4 E4 G4','G':'B3 D4 G4'}
    while t+k*b<e-.08:
        c=cs[(k//4)%len(cs)]
        if k%2==0: n(me,t+k*b,BB[c][(k//2)%2],b*.8,v+12)
        else: ac(agu,t+k*b,AA[c],b*.5,v-6)
        k+=1
Am,Dm,E7,F_,C_,G_='A2 E3 A3 C4','D3 A3 D4 F4','E2 B2 E3 G#3 D4','F2 C3 F3 A3','C3 G3 C4 E4','G2 D3 G3 B3'
golpe=lambda q,b='A1',v=96: (n('tim',q,b,1.4,v),n('bat',q,49,1.4,v-28))
# 1. avance
t,e=S0('H01'),S1('H04'); lento('cue',t,e,['A2 E3 C4','F2 C3 A3','D3 A3 F4','E2 B2 G#3'],46); can('box',t+.10,A1,(S1('H02')-t)/8.2,62,1); can('box',S0('H03')+.05,[('F',5,1),('E',5,1),('C',5,1.5),('D',5,.5),('B',4,1)],.42,58,1); [n('tim',t+1.1*k,'A1',.8,40+4*k) for k in range(int((e-t)/1.1))]
t,e=S0('H05'),S1('H05'); vol('cue',t,50); rampa('cue',t,t+1.1,50,125); ac('cue',t,'A2 E3 A3 C4 D#4',1.15,80); ac('cor',t,'A3 C4 D#4',1.15,64); golpe(t+1.12,'A1',112); ac('tro',t+1.12,'A2 D#3 A3',.9,96)
# 2. lunes
vol('cue',S0('A01'),96); t,e=S0('A01'),S1('A03'); paso(t+.05,S0('A03'),['C','Am','F','G'],.27,58); can('cla',t+.3,M1[:5],.36,60); q=S0('A03'); lento('cue',q,e,['A2 E3 C4','E2 B2 G#3'],44); can('cla',q+.15,[('E',5,1),('D#',5,1),('D',5,1.6)],.42,50)
t,e=S0('A04'),S1('A05'); paso(t,e-.1,['Am','Dm','E','Am'],.29,56); can('mar',t+.05,A1,.44,60); can('mar',S0('A05')+.4,A2,.40,56)
t,e=S0('A06'),S1('A06'); arp(t,e-.1,['A2','E3','C3','E3'],.26,52,'piz',.2); can('fag',t+.1,[('A',2,1),('C',3,1),('B',2,1),('A',2,2)],.4,64)
t,e=S0('A07'),S1('A08'); lento('cue',t,e,[C_,F_,'D3 A3 F4',G_],46); arp(t,e-.2,['C4','E4','G4','C5','G4','E4'],.25,48,'arp',1.); can('cel',t+.25,M1,.46,58); can('cel',S0('A08')+.1,M2,.46,54); vol('cue',e-.6,96)
t,e=S0('A09'),S1('A09b'); paso(t,e-.1,['C','F','G','C'],.28,52,'piz','mar'); can('cla',t+.2,[('G',4,1),('E',4,1),('G',4,1),('C',5,2),('B',4,1),('A',4,1),('G',4,2)],.40,54)
t,e=S0('A10'),S1('A10'); lento('cue',t,e,[Am,F_,'D3 A3 F4',E7],46); can('vc',t+.15,A1,e and (e-t)/8.4,62,-1)
# 3. cada noche, otra
def dia(a,b,cs,m,b_=.24,v=62,ins='mar',o=0): t,e=S0(a),S1(b); n('bat',t+.02,55,.7,52); paso(t,e-.05,cs,b_,v); bat(t,e-.05,b_*2,52,False); can(ins,t+.05,m,b_*1.5,v+2,o)
dia('B01','B01',['Am'],A1[:4]); dia('B02','B03',['Dm','Am','E'],[('D',5,1),('F',5,1),('A',5,1.5),('G',5,.5),('F',5,1),('E',5,1),('D',5,2),('E',5,1),('G#',5,1),('B',5,1)],.24,62,'cla',-1)
t,e=S0('B03b'),S1('B03b'); paso(t,e-.05,['F','C','G','Am'],.20,64); bat(t,e-.05,.40,56); arp(t,e-.1,['A4','C5','E5','A5','G5','E5','C5','B4'],.10,46,'mar',.2)
t,e=S0('B04'),S1('B05'); arp(t,S1('B04'),['A3','E4'],.48,44,'cel',.5); lento('vc',t,S1('B04'),['A2 E3'],44); q=S0('B05'); can('box',q+.05,A1[:4],.36,58,1); ac('fag',q+1.0,'A2',.6,56)
t,e=S0('B06'),S1('B07'); arp(t,e-.1,['A2','C3','E3','C3','D3','F3','E3','G#3'],.20,56,'piz',.2); can('cla',t+.1,A1,.30,52,-1); q=S0('B07')+1.0; lento('cue',q,e,['D3 A3 F4','E3 B3 G#4'],52)
t,e=S0('B08'),S1('B09'); paso(t,e-.4,['C','Am','Dm','G'],.27,50,'fag','piz'); can('mar',t+.1,[('E',5,.5),('E',5,.5),('G',5,1),('E',5,1),('C',5,1),('D',5,.5),('D',5,.5),('F',5,1),('D',5,2)],.30,60); [n('mar',S0('B09')+q,x,.2,64) for q,x in((1.05,'C6'),(1.75,'B5'),(2.25,'A#5'))]
t,e=S0('B10'),S1('B11'); [ac('piz',t+(e-t)/5*k,a,.3,64+5*k) for k,a in enumerate(('A3 C4','B3 D4','C4 E4','D4 F4','E4 G#4 B4'))]; vol('cue',t,40); rampa('cue',t,e,40,116); lento('cue',t,e,['A2 E3','B2 F3','C3 G3 E4','D3 A3 F4','E3 B3 G#4 D5'],56); arp(t,e,['A2','A2','E3','A2'],.155,54,'piz',.15)
t=S0('B12'); vol('cue',t,96); ac('piz',t+.03,'A2 A3 C4 E4',.4,84); n('vc',t+.05,'A2',L('B12'),50)
# 4. la última
t,e=S0('C01'),S1('C03'); arp(t,e-.2,['A2','A2','C3','A2','D3','C3','B2','G#2'],.25,60,'piz',.2); can('fag',t+.1,A1,.40,64,-2); lento('cue',S0('C03'),e,['D3 A3 F4','E3 B3 G#4'],44)
t,e=S0('C04'),S1('C04'); q=t+.06; ac('acc',q,'C4 E4 G4',.4,62); paso(q+.3,e-.1,['C','F','G','C'],.25,60); can('acc',q+.4,M1,.33,58)
t,e=S0('C05'),S1('C06'); lento('cue',t,S1('C05'),['F2 C3 A3','D3 A3 F4','A2 E3 C4'],42); arp(t+.2,S1('C05'),['A4','C5','E5','C5'],.42,46,'cel',.9); q=S0('C06'); ac('cor',q+.1,'C4 F4 A4',1.6,52); ac('cue',q+.1,'F2 C3 F3',1.6,50)
t,e=S0('C07'),S1('C07'); lento('cue',t,e,[C_,F_],46); can('box',t+.1,M1,e and (e-t)/8.2,56)
t,e=S0('C08'),S1('C09'); arp(t,S1('C08')-.1,['A2','R','C3','D3','D#3','R','E3','R'] if False else ['A2','C3','D3','D#3','E3','D3','C3','G#2'],.23,60,'piz',.18); can('cla',t+.2,[('A',3,1),('C',4,.5),('D',4,.5),('D#',4,1),('E',4,2),('A',3,1),('G#',3,2)],.36,52); q=S0('C09'); lento('vc',q,e,['A2 E3'],50); can('box',q+.3,A1[:3],.42,52,1)
# 5. la mitad
t,e=S0('D01'),S1('D01'); ac('vc',t,'A1 E2',e-t,62); lento('cue',t,e,['A2 E3 C4','G#2 E3 B3','A2 E3 D4'],44); arp(t+.1,e,['A5','E5','C6','B5'],.52,40,'cel',1.1); t,e=S0('D02'),S1('D02'); lento('cue',t,e,['F2 C3 A3','E2 B2 G#3'],52); [n('piz',t+.10+.18*k,x,.2,56) for k,x in enumerate(('A4','G4','F4','E4','D4','C4'))]
t,e=S0('D03'),S1('D03'); can('box',t+.02,A1[:4],.36,64,1); vol('cue',t,60); rampa('cue',t,e,60,124); ac('cue',t,'A2 E3 C4 D#4',e-t,60); n('tim',t+.4,'A1',.8,54); n('tim',t+1.0,'A1',.6,66)
q=S0('D04')+.05; vol('cue',q-.02,110); golpe(q,'A1',110); ac('cue',q,'A3 C4 D#4 A4',.5,96); ac('tro',q,'A2 D#3 A3',.5,96)
t,e=S0('D05'),S1('D05'); arp(t,e-.1,['A2','A2','C3','D3','D#3','E3','D#3','C3'],.10,74,'piz',.12); [n('tim',t+.2*k,'A1',.3,62+4*k) for k in range(int((e-t)/.2))]; vol('cue',t,50); rampa('cue',t,e,50,122); ac('cue',t,'A2 E3 A3 C4',e-t,70)
t,e=S0('D06'),S1('D06'); golpe(t+.03,'A1',104); q=(e-t)/3; vol('cue',t,118); [ac('cue',t+k*q,a,q+.2,88) for k,a in enumerate(('A1 E2 A2 E3 A3 C4 E4','F1 C2 F2 C3 F3 A3 C4','D2 A2 D3 F3 A3 D4 F4'))]; [ac('cor',t+k*q,a,q+.2,84) for k,a in enumerate(('A4 C5 E5','F4 A4 C5','F4 A4 D5'))]; can('tro',t+.1,[('A',3,1),('C',4,1),('E',4,1.5),('D',4,.5),('C',4,1),('B',3,1),('A',3,2)],(e-t)/8.2,92); n('tim',t+q,'F1',1.4,86); n('tim',t+2*q,'D2',1.4,90); arp(t+.2,e,['A4','C5','E5','A5','E5','C5'],.14,50,'arp',.6)
t,e=S0('D07'),S1('D07'); q=t+1.05; ac('cue',t,'A2 E3 C4',1.05,60); [n('fag',q+.13*k,x,.12,80) for k,x in enumerate(('E3','D3','C3','B2','A2'))]; ac('piz',q+.72,'A2 C3',.3,66); can('cla',q+.8,[('C',5,.5),('A',4,1)],.3,56)
t,e=S0('D08'),S1('D09'); vol('cue',t,90); lento('cue',t,e,[F_,C_,'D3 A3 F4',G_],50); can('cel',t+.15,M1,(e-t)/8.6,60); arp(t,e-.1,['F3','A3','C4','F4','C4','A3'],.26,42,'arp',.9)
t=S0('D10'); q=t+.42; arp(t,q,['A3','B3','C4','D4','D#4','E4'],.07,70,'piz',.1); ac('cue',q,'A3 C4 D#4 G4',.40,96)
t,e=S0('D11'),S1('D12'); vol('cue',t,70); lento('cue',S0('D11')+.5,e,['A2 E3 C4','F2 C3 A3','D3 A3 F4','E2 B2 G#3','A2 E3 C4'],44); can('vc',t+.6,A1,.50,66,-1); can('vc',S0('D12')+.6,A2,.44,64,-1); can('box',S0('D12')+1.6,A1[:3],.6,40,1)
# 6. la playa
t,e=S0('E01'),S1('E01'); arp(t,e-.05,['A3','C4','E4','A4','E4','C4'],.25,48,'arp',1.); ac('vc',t,'A2 E3',e-t,50); can('cla',t+.3,A1[:4],.5,54,-1)
t,e=S0('E02'),S1('E03'); q=S1('E02'); vol('cue',t,56); rampa('cue',t,t+1.6,56,122); d=(q-t)/3; [ac('cue',t+k*d,a,d+.2,80) for k,a in enumerate(('F2 C3 F3 A3 C4','G2 D3 G3 B3 D4','C3 G3 C4 E4 G4'))]; [ac('cor',t+k*d,a,d+.2,72) for k,a in enumerate(('A4 C5 F5','B4 D5 G5','C5 E5 G5'))]; can('box',t+.15,M1,(q-t)/8.2,66); can('arp',t+.15,M1,(q-t)/8.2,58,-1); n('tim',t+2*d,'C2',1.6,70); ac('piz',S0('E03')+.04,'C3 G3',.3,64); can('fag',S0('E03')+1.05,[('G',3,1),('C',3,1)],.2,70)
t,e=S0('E04'),S1('E05'); lento('cue',t,S1('E04'),['A2 E3 C4','E2 B2 G#3'],44); [n('mar',t+.55+.26*k,x,.4,60+2*k) for k,x in enumerate(('A3','C4','E4','A4','C5'))]; [n('piz',t+.55+.26*k,x,.2,60) for k,x in enumerate(('A2','C3','E3','A3','C4'))]; q=S0('E05'); [n('cel',q+.15+.12*k,x,.7,70) for k,x in enumerate(('E5','A5','C6','E6'))]; ac('piz',q+.95,'A3 C4 E4',.3,60)
t,e=S0('E06'),S1('E06'); lento('cue',t,e,['F2 C3 A3','D3 A3 F4'],44); [can('fag',t+q,[('C',3,.5),('D',3,.5),('D#',3,1)],.17,74) for q in(.15,.95,1.75)]
t,e=S0('E07'),S1('E07'); d=e-t; [(golpe(t+q,'A1',62) if q else n('bat',t+.02,55,.6,60)) for q in(0,d*.37,d*.68)]; paso(t+.02,e-.1,['C','F','G','C'],.19,66,'fag','piz'); bat(t+.02,e-.1,.38,60); can('acc',t+.05,M1+M2[:3],.29,60)
t,e=S0('E08'),S1('E08'); lento('cue',t,e,['D3 A3 F4','A2 E3 C4'],48); can('cla',t+.3,[('A',4,1),('G',4,1),('F',4,1),('E',4,2)],.44,58)
t,e=S0('E09'),S1('E10'); arp(t,e-.1,['A3','E4','C4','E4','F3','C4','A3','C4','G3','D4','B3','D4','C4','G4','E4','G4'],.19,50,'piz',.25); lento('cue',t,e,[Am,F_,G_,C_,'D3 A3 F4',E7],42); can('mar',t+.15,A1,.38,54); q=W('cambia…'.strip('…'),S0('E10')); [n('mar',S0('E10')+3.0+.13*k,x,.4,68+2*k) for k,x in enumerate(('C5','D5','E5','G5','A5','C6'))]
t,e=S0('E11'),S1('E11'); lento('cue',t,e,[Am,'D3 A3 F4',E7],48); can('vc',t+.2,A1,(e-t)/8.6,62,-1)
t,e=S0('E12'),S1('E12'); q=t+.75; can('cel',q,[('C',5,.5),('E',5,.5),('G',5,1.4)],.36,64); ac('cue',t,'F2 C3 A3',e-t,40)
t,e=S0('E13'),S1('E13'); vol('cue',t,50); rampa('cue',t,e,50,112); lento('cue',t,e,['A2 E3 C4 D#4','E2 B2 G#3 D4'],58); [n('tim',t+q,'A1',.8,56+8*k) for k,q in enumerate((.55,1.15,1.7))]; [n('piz',t+q,'D#5',.1,66) for q in(.55,1.15,1.7)]
# 7. lo que cuesta
t,e=S0('F01'),S1('F01'); vol('cue',t,80); lento('cue',t,e,[F_,G_],52); can('cor',t+.6,[('C',5,1),('D',5,1),('G',5,2)],.45,60); q=S0('F02')+.05; ac('piz',q,'E2 G#3 D4',.4,86); ac('fag',q,'E2',.5,76)
t,e=S0('F03'),S1('F03'); ac('vc',t,'A2 E3',1.1,46); ac('piz',t+1.13,'E2 B2',.3,64); can('fag',t+1.15,[('E',3,1),('D#',3,1),('E',3,1)],.3,56)
t,e=S0('F04'),S1('F04'); [n('mar',t+.30*k,x,.3,56) for k,x in enumerate(('G5','E5','G5','E5','A5','E5','G5','C6')) if t+.3*k<e]; paso(t,e-.1,['C','F'],.30,44,'piz','cel')
t,e=S0('F05'),S1('F06'); lento('cue',t,S1('F05'),['F2 C3 A3','G2 D3 B3','C3 G3 E4'],50); can('cor',t+.2,M1,L('F05')/8.6,60,-1); t=S0('F06'); lento('cue',t,e,[Am,'D3 A3 F4',E7],44); can('cla',t+.3,A1[:5],.5,52,-1)
t,e=S0('F07'),S1('F09'); vol('cue',t,70); rampa('cue',t,S1('F07'),70,96); lento('cue',t,S1('F07'),[F_,C_,G_],50); can('vc',t+.15,M1,L('F07')/8.2,72,-1); arp(t,S1('F08'),['C4','E4','G4','C5','G4','E4'],.26,40,'arp',1.); q=S0('F08'); lento('cue',q,S1('F08'),['A2 E3 C4 G4','F2 C3 A3'],52); can('cel',q+.35,[('E',5,.5),('G',5,.5),('C',6,.5),('G',5,.5),('E',5,1)],.24,64)
t=S0('F09'); q=t+1.45; vol('cue',t,60); rampa('cue',t,q,60,122); ac('cue',t,'D3 A3 D4 F4',1.45,64); ac('cue',q,'C3 G3 C4 E4 G4',S1('F09')-q+.2,84); ac('cor',q,'C5 E5 G5',S1('F09')-q+.2,72); arp(q,S1('F09'),['C5','E5','G5','C6'],.10,56,'arp',.7); n('tim',q,'C2',1.2,70)
# 8. el campanario
t,e=S0('G01'),S1('G02'); vol('cue',t,96); paso(t+.03,e-.1,['C','G','C','F'],.22,68,'fag','piz'); bat(t+.03,e-.1,.44,58); can('acc',t+.05,[('G',5,.5),('E',5,.5),('G',5,1),('A',5,.5),('G',5,.5),('F',5,1),('D',5,1),('B',4,1),('C',5,2)],.27,62); q=S0('G02'); can('fag',q+.9,[('C',3,.5),('B',2,.5),('A#',2,1)],.2,80)
t,e=S0('G03'),S1('G03'); [n('piz',t+.24*k,x,.2,56) for k,x in enumerate(('C4','E4','G4','E4','C4','E4','G4','C5'))]; q=t+1.75; vol('cue',q,46); rampa('cue',q,e,46,126); ac('cue',q,'G2 D3 G3 B3 F4',e-q,84); k=0
while q+.11*k<e: n('tim',q+.11*k,'G1',.2,46+3*k); k+=1
t,e=S0('G04'),S1('G04'); q=t+.12; golpe(q,'C2',112); vol('cue',q,118); ac('cue',q,'C2 G2 C3 G3 C4 E4 G4',1.0,96); ac('tro',q,'C3 G3 C4 E4',.9,92); ac('cor',q,'C5 E5 G5',1.2,76); [n('cel',t+1.15+.10*k,x,.6,66) for k,x in enumerate(('G5','C6','E6','G6'))]
for k,(i_,c,x) in enumerate((('G05','C3 E3 G3 C4','C5'),('G06','D3 F#3 A3 D4','D5'),('G07','E3 G#3 B3 E4','E5'),('G08','F3 A3 C4 F4','F5'),('G09','G3 B3 D4 G4','G5'))):
    q=S0(i_)+(.27 if k==0 else .19); vol('cue',q,104); ac('cue',q,c,min(.8,S1(i_)-q),76+4*k); ac('mar',q,x+' '+x[:-1]+'6',.4,78); n('bat',q,49 if k==4 else 55,.6,58+5*k); n('tim',q,c.split()[0][:-1]+'2',.5,72); arp(q+.2,S1(i_)-.05,c.split(),.10,58,'piz',.12)
q=S0('G09')+.19; ac('tro',q,'G3 B3 D4 G4',1.2,86); arp(q,S1('G09'),['G4','B4','D5','G5'],.09,54,'arp',.6)
t,e=S0('G10'),S1('G10'); k=0; q=t; dl=.09
while q<t+1.2: n('mar',q,('C5','B4','A4','G4')[k%4],.12,58); q+=dl; dl*=1.13; k+=1
ac('piz',t+1.30,'C3 G3 C4',.3,74); can('cla',t+1.35,[('E',5,.5),('C',5,1)],.2,62)
# 9. final
t,e=S0('I01'),S1('I01'); vol('cue',t,100); paso(t,e-.05,['C','F','G','C'],.23,72); bat(t,e-.05,.46,66); can('tro',t+.02,M1,(e-t)/8.1,80,-1); can('acc',t+.02,M1,(e-t)/8.1,66); lento('cue',t,e,[C_,F_,G_,C_],56); n('bat',t+.02,49,1.5,76)
t,e=S0('I02'),S1('I03'); paso(t,e-.05,['F','C','G','C'],.24,60); bat(t,e-.05,.48,50,False); can('mar',t+.05,M2,L('I02')/8.2,64); [n('piz',t+.4+.16*k,x,.2,64) for k,x in enumerate(('C5','A4','G4','E4','C4'))]; can('cla',S0('I03')+.05,M1,L('I03')/8.2,62); [n('bat',S0('I03')+q,55,.4,54) for q in(.47,1.07,1.62)]
t,e=S0('I04'),S1('I04'); lento('cue',t,e,[C_,F_,'D3 A3 F4',G_,C_],46); arp(t,e-.2,['C4','E4','G4','C5','G4','E4'],.26,46,'arp',1.); can('cel',t+.2,M1,.34,58); can('cel',t+3.0,M2[:5],.34,52)
t,e=S0('I05'),S1('I05'); paso(t,e-.1,['F','C'],.33,54); can('fag',t+.1,[('C',3,1),('E',3,1),('G',3,1.5),('F',3,.5),('E',3,1),('D',3,1),('C',3,1)],.33,66)
def vals(t,e,cs,b,v):
    k=0
    while t+k*b<e-.1:
        c=cs[(k//3)%len(cs)]
        if k%3==0: n('baj',t+k*b,{'F':'F2','C':'C2','G':'G1','Am':'A1'}[c],b*1.2,v+16)
        else: ac('uke',t+k*b,{'F':'A3 C4 F4','C':'G3 C4 E4','G':'G3 B3 D4','Am':'A3 C4 E4'}[c],b*.7,v)
        k+=1
t,e=S0('I06'),S1('I06'); vals(t,e,['F','C','G','C'],.25,54); can('acc',t+.03,[('A',5,2),('G',5,1),('E',5,2),('C',5,1),('D',5,2),('F',5,1),('E',5,3)],.25,60); lento('cue',t,e,[F_,C_,G_,C_],48)
t,e=S0('I07'),S1('I07'); paso(t,e-.4,['C','G'],.24,62,'fag','piz'); [can('mar',t+q,[('G',4,.5),('G#',4,.5),('A',4,.5)],.15,66) for q in(.45,1.0,1.5)]; ac('piz',e-.32,'C3 E3 G3',.25,76)
t,e=S0('I08'),S1('I09'); lento('cue',t,e,[F_,C_,'D3 A3 F4',G_],50); can('box',t+.15,M1,(e-t)*.5/8.,56); can('box',S0('I09')+.15,M2,L('I09')/8.4,50); lento('cor',t,e,['A4 C5','G4 C5','F4 A4','G4 B4'],42)
t,e=S0('I10'),S1('I10'); lento('cue',t,e,[C_,F_],48); can('box',t+.10,M1,(e-t)/8.6,62)
t,e=S0('I11'),S1('I11'); lento('cue',t,e-.3,[F_,G_,C_],54); can('box',t+.1,M2,.42,60); can('arp',t+.1,M2,.42,52,-1); ac('cue',t+3.5,'C3 G3 C4 E4',e-t-3.5,48); ac('box',t+3.6,'C6 E6 G6',1.1,56)
exec(src[j:].replace('/root/m/',H))
