"""Música original de La sombra sin dueño (partitura propia, instrumentos de FluidR3)."""
import json,mido,random,subprocess
from mido import Message,MetaMessage,MidiFile,MidiTrack
TI=json.load(open('tiempos.json')); X={i:(a/24,b/24) for i,a,b in TI['tomas']}; D=TI['dur']; random.seed(2); EV=[]
IN={'cel':(0,8),'mar':(1,12),'cue':(2,48),'piz':(3,45),'arp':(4,46),'fla':(5,73),'coro':(6,52),'tim':(7,47),'baj':(8,43),'bat':(9,0),'cor':(10,60),'vio':(11,40),'caj':(12,10),'gui':(13,24),'pia':(14,0),'pad':(15,89)}
NN={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def nt(s):
    b=NN[s[0]]; q=s[1:]
    if q[0]=='#': b+=1; q=q[1:]
    elif q[0]=='b': b-=1; q=q[1:]
    return b+12*(int(q)+1)
def n(i,t,no,d,v=70):
    if t>=D: return
    c=IN[i][0]; t=t+random.uniform(-.007,.007); v=max(1,min(127,int(v+random.uniform(-4,4)))); no=nt(no) if isinstance(no,str) else no; EV.append((max(0,t),1,Message('note_on',channel=c,note=no,velocity=v))); EV.append((max(0,t)+d,0,Message('note_off',channel=c,note=no,velocity=0)))
def ac(i,t,ns,d,v,ar=.012): [n(i,t+ar*k,x,d,v) for k,x in enumerate(ns.split())]
def vol(i,t,v): EV.append((max(0,t),0,Message('control_change',channel=IN[i][0],control=11,value=int(v))))
def rampa(i,a,b,v0,v1,k=20): [vol(i,a+(b-a)*q/k,v0+(v1-v0)*q/k) for q in range(k+1)]
def mel(i,t0,L,b,v=70):
    t=t0
    for x,d in L:
        if x: n(i,t,x,d*b*.95,v)
        t+=d*b
AC={'Fm':'C4 F4 Ab4','Gm':'Bb3 D4 G4','Cm':'C4 Eb4 G4','B':'B3 D#4 F#4','C':'C4 E4 G4','F':'C4 F4 A4','G':'B3 D4 G4','Am':'C4 E4 A4','Dm':'D4 F4 A4','Em':'B3 E4 G4','E':'B3 E4 G#4','Bb':'D4 F4 Bb4','D':'D4 F#4 A4','A':'C#4 E4 A4','Bm':'D4 F#4 B4','F#m':'C#4 F#4 A4'}
BA={'Fm':'F2','Gm':'G2','Cm':'C2','B':'B2','C':'C2','F':'F2','G':'G2','Am':'A2','Dm':'D2','Em':'E2','E':'E2','Bb':'Bb2','D':'D2','A':'A2','Bm':'B2','F#m':'F#2'}
def oct_(s,k): return ' '.join(x[:-1]+str(int(x[-1])+k) for x in s.split())
def col(t0,t1,cs,v=44,i='cue',baj=True,o=0):
    d=(t1-t0)/len(cs)
    for k,c in enumerate(cs):
        ac(i,t0+k*d,oct_(AC[c],o),d*1.04,v,.02)
        if baj: n('baj',t0+k*d,BA[c],d*1.0,v+8); 
def arpe(i,t0,t1,cs,p=.25,v=50,o=0,pat=(0,1,2,3,2,1)):
    d=(t1-t0)/len(cs); m=max(1,round(d/p)); q=d/m
    for k,c in enumerate(cs):
        a=oct_(AC[c],o).split(); a=a+[a[0][:-1]+str(int(a[0][-1])+1)]
        for j in range(m): n(i,t0+k*d+j*q,a[pat[j%len(pat)]],q*1.6,v+(6 if j%len(pat)==0 else 0))
for i in IN: vol(i,0,104)
S=lambda a:X[a][0]; F=lambda a:X[a][1]
def W(id_,w): return next(p[0] for p in TI['palabras'] if S(id_)-.01<=p[0]<F(id_) and w in p[2].lower())
fi=lambda q:next(f[1] for f in TI['frases'] if f[4]==q); ff=lambda q:next(f[2] for f in TI['frases'] if f[4]==q)
NANA=[('E5',2),('A5',1),('G5',2),('E5',1),('F5',2),('D5',1),('E5',3),('C5',2),('D5',1),('E5',2),('C5',1),('B4',3)]   # la canción de la sombra
def lat(t,v=60,i='tim'): n(i,t,'A1' if i=='baj' else 'E2',.22,v); n(i,t+.20,'A1' if i=='baj' else 'E2',.3,v*.8)
def trem(i,t0,t1,ns,v0,v1,p=.085):
    k=0
    while t0+k*p<t1-.04: u=k*p/(t1-t0); ac(i,t0+k*p,ns,p*.95,v0+(v1-v0)*u,.002); k+=1
def toms(t0,t1,p,v0,v1,pat=(1,0,.6,.4)):
    k=0
    while t0+k*p<t1-.03:
        w=pat[k%len(pat)]; u=(t0+k*p-t0)/(t1-t0)
        if w: n('bat',t0+k*p,(41,43,45,41)[k%4],.15,(v0+(v1-v0)*u)*w+8); 
        k+=1
# --- A. la confesión: latidos, cuerda baja y campanita
rampa('cue',0,3.6,52,96); ac('cue',0,'A1 E2 A2',3.7,56); [lat(t,54) for t in(.05,1.15,2.25,3.2)]; [n('cel',.35+.62*k,x,1.2,46) for k,x in enumerate(('E6','C6','B5','E6','F6'))]; mel('gui',.05,[('A2',1),('E3',1),('A3',1),('C4',1),('B3',1),('E3',1),('A2',1),('E3',1),('F3',1),('C4',1)],.36,50)
trem('cue',fi('1b')-.05,fi('1c')-.02,'F2 C3 F3',40,76); t=fi('1c'); n('tim',t,'F2',1.2,92); ac('cor',t,'F2 C3 Ab3',.7,72); n('bat',t,49,1.2,46); vol('cue',t+.7,52); ac('cue',t+.75,'E2 B2',1.,40); n('cel',fi('1e')-.25,'E6',1.2,54); ac('piz',ff('1e')+.02,'E2 E3',.2,74); n('tim',ff('1e')+.02,'E2',.6,72)
# --- B. la ciudad y la regla: guitarra y marimba con ganas (La menor -> Do)
t0=S('B1'); t1=S('B9'); cs=['Am','F','C','G','Am','F','C','G']; vol('cue',t0,84); arpe('gui',t0,t1,cs,.165,62,0,(0,1,2,3,2,1)); arpe('mar',S('B2'),t1,cs[2:],.165,48,0,(0,2,1,2)); col(t0,t1,cs,40); d=(t1-t0)/8
k=0
while S('B2')+k*d/4<t1-.1: n('bat',S('B2')+k*d/4,(64,70,63,70)[k%4],.1,54); n('bat',S('B2')+k*d/4+d/8,70,.1,34); k+=1
mel('fla',t0+.05,[('E5',1),('A5',1),('C6',2),('A5',1),('G5',1),('F5',2),('E5',1),('G5',1),('C6',2),('B5',1),('A5',1),('G5',2)],(S('B7')-t0)/16,48)
t=S('B3'); rampa('cue',t,S('B4'),70,110); [n('arp',t+.10+.085*k,x,.5,44+2*k) for k,x in enumerate('A3 C4 E4 A4 C5 E5 A5 C6 E6 A6'.split())]; t=S('B4')+.05; n('bat',t,49,1.5,58); n('tim',t,'C2',.8,76); ac('cor',t,'C4 E4 G4',.6,64); mel('cel',S('B5')+.05,[('C6',1),('E6',1),('G6',2)],.2,52)
ac('cor',S('B8')+.32,'A2 E3 A3',.6,76); n('tim',S('B8')+.32,'A2',.6,80)
t0,t1=S('B9'),F('B10'); vol('cue',t0,60); ac('cue',t0+.05,'A2 E3',t1-t0-.1,38); mel('caj',fi('2i')-.1,[('E5',2),('C5',1),('B4',2.5)],.26,52)
# --- C. el colegio: pizzicato burlón que termina seco
t0=S('C1'); t1=S('C2'); p=.27; k=0; L_=['A2','E3','C3','E3','G#2','E3','B2','E3']
while t0+k*p<fi('3c')-.45: n('piz',t0+k*p,L_[k%8],.16,56); (n('piz',t0+k*p+p/2,oct_(L_[(k+1)%8],1),.1,34) if k%2 else None); k+=1
mel('mar',S('C1')+.2,[('A4',1),('C5',1),('B4',1),('G#4',1),('A4',2)],.27,44); t=ff('3b')+.05; ac('piz',t,'E2 B2 G#3',.25,76)
t=S('C5'); trem('cue',fi('3c')+1.2,t+.15,'E2 B2 E3',26,70); n('tim',t+.17,'E2',.9,100); n('bat',t+.17,49,1.,60); ac('cor',t+.17,'E2 B2 F3',.35,80); t0=S('C6')+.15; vol('cue',t0,64); ac('cue',t0,'A2 E3 C4',F('C6')-t0+.2,40)
# --- D. el papá, el cartel y la cena
t0,t1=S('D1'),S('D3'); p=.36; k=0; vol('cue',t0,78); ac('cue',t0,'D2 A2 D3',t1-t0,46)
while t0+k*p<t1-.1: n('tim',t0+k*p,'D2',.2,60 if k%2==0 else 40); n('piz',t0+k*p,('D2','A2','F2','A2')[k%4],.2,62); k+=1
mel('cor',t0+.05,[('D3',2),('F3',1),('E3',1),('D3',2),('A2',2)],p,54); t=S('D3'); ac('cue',t,'Bb1 F2 Bb2 D3',F('D3')-t,54); mel('cel',t+.25,[('D6',1),('C#6',1),('D6',2)],.24,52); t=S('D4'); rampa('cue',t,F('D4'),90,122); trem('cue',t,F('D4')-.05,'A1 E2 Bb2 E3',56,86); ac('cor',t,'A2 E3 Bb3',.9,78); n('tim',t,'A1',1.2,100); n('bat',t,49,1.6,56)
t0=S('D5'); vol('cue',t0+.02,46); ac('cue',t0+.05,'A2 E3',3.4,34); k=0
while t0+k*.5<S('D7'): n('bat',t0+k*.5,76 if k%2==0 else 77,.1,26); k+=1
mel('gui',t0+.1,[('A3',1),('C4',1),('E4',2),('D4',1),('C4',1),('B3',2)],.44,44); t=pa=fi('4g')+.95; n('tim',t,'E2',1.2,46)
t0=S('D7'); ac('cue',t0,'F2 C3 A3',F('D7')-t0,40); mel('caj',ff('4h')+.0,[('E5',1),('C5',1),('B4',2)],.21,40); t=fi('4i'); ac('piz',t-.02,'E2',.2,52); ac('cue',ff('4i')+.06,'E2 B2 F3',.9,52)
# --- E. debajo del puente: la nana, sola; después los dos
t0,t1=S('E1'),S('E3'); vol('cue',t0,70); vol('pad',t0,70); col(t0,t1,['Am','F'],34); ac('pad',t0,'A3 E4',t1-t0,36); arpe('gui',t0,t1,['Am','F'],.30,46,0,(0,1,2,3)); mel('caj',t0+.10,NANA[:5],.40,52)
t=S('E3'); n('tim',t+.25,'E2',1.2,48); trem('cue',t+.2,F('E3')+.1,'E2 B2 F3',22,46); t0,t1=S('E4'),S('E5'); vol('cue',t0,86); ac('cue',t0,'D3 A3 F4',t1-t0,44); mel('vio',t0+.02,[('F5',2),('D5',1),('E5',1.6)],.26,52)
t=S('E5'); rampa('cue',t,t+.8,70,124); ac('cue',t,'A1 E2 A2 C3 E3',1.15,74); ac('cor',t+.05,'A2 E3 C4',1.0,80); n('tim',t+.02,'A1',1.4,96); n('bat',t+.02,49,1.8,54); trem('cue',S('E6'),F('E6')-.08,'E3 F3 B3',60,44)
t0=S('E7'); vol('cue',t0,62); ac('cue',t0+.05,'F2 C3 A3',1.6,38); [lat(t0+.15+.62*k,40) for k in range(3)]; mel('cel',fi('5h')-.02,[('E6',1),('C6',1.5)],.26,46)
t0=S('E8'); ac('cue',t0,'D2 A2 F3',1.4,40); ac('cue',t0+1.4,'E2 B2 G#3',1.5,46); mel('gui',t0+.1,[('D3',1),('A3',1),('F3',1),('A3',1)],.33,44); [n('cel',t0+1.70+.07*k,x,1.4,54) for k,x in enumerate(('E6','B6'))]; t=S('E9'); ac('cue',t,'A2 E3 B3',1.4,44); n('tim',t+.5,'A1',.8,52); [n('cel',t+.45+.08*k,x,1.2,54) for k,x in enumerate(('B5','E6','B6'))]
t0,t1=S('E10'),F('E11'); vol('cue',t0,88); col(t0,t1,['F','G'],38); mel('caj',t0+.05,NANA[:6],.25,56); arpe('arp',t0,t1,['F','G'],.17,38,0,(0,1,2,3))
# --- F. los tres días: valsecito tierno y gracioso (Do)
t0,t1=S('F1'),S('F5'); cs=['C','F','G','C']; vol('cue',t0,72); d=(t1-t0)/4
for k,c in enumerate(cs): n('piz',t0+k*d,BA[c],.2,64); [n('piz',t0+k*d+d/3*q,x,.15,46) for q in(1,2) for x in AC[c].split()[1:]]
arpe('mar',t0,t1,cs,d/6,50,0,(0,1,2,3,2,1)); mel('fla',t0+.02,[('E5',2),('G5',1),('A5',2),('F5',1),('G5',2),('B5',1),('C6',3)],d/3,54); n('bat',S('F2')+.05,64,.1,60)
t=S('F5'); vol('cue',t,84); ac('cue',t+.05,'A2 E3 C4',1.0,40); ac('cue',fi('6e')+.7,'E2 B2 G#3',.85,46); mel('vio',t+.10,[('E5',1),('D5',1),('C5',1),('B4',2)],.27,50)
# --- G. el callejón: bajo que camina; apagón; aparece
t0,t1=S('G1'),S('G4'); p=.33; k=0; L_=['E2','E2','G2','E2','Bb2','A2','G2','F2']; vol('cue',t0,70); ac('cue',t0,'E2 B2',t1-t0,34)
while t0+k*p<t1-.1: n('piz',t0+k*p,L_[k%8],.2,66); n('baj',t0+k*p,L_[k%8],.2,54); n('bat',t0+k*p+p/2,70,.08,26); k+=1
t=S('G3'); trem('cue',t-.7,F('G3')+.05,'E2 F2 B2',30,78); t0=S('G4'); vol('cue',t0,58); trem('cue',t0+.05,F('G4')+.4,'E3 F3',24,34); [n('cel',t0+.12+.19*k,x,.3,40) for k,x in enumerate(('E6','F6','E6','F6'))]
t=fi('7d'); [(n('tim',t+o,x,.9,86),n('baj',t+o,x,.5,80),n('bat',t+o,41,.2,80)) for o,x in((.05,'E2'),(.40,'D2'),(.75,'C2'))]
t=S('G6'); vol('cue',t,50); [lat(t+.02+.55*k,62) for k in range(2)]; rampa('coro',t+.2,F('G6'),20,118); rampa('cue',t+.2,F('G6'),40,120); ac('coro',t+.22,'A2 E3 A3 C4',F('G6')-t-.2,64); trem('cue',t+.22,F('G6')-.03,'A1 E2 A2 C3',40,84)
t0,t1=S('G7'),S('G8'); vol('cue',t0+.02,112); ac('cor',t0,'A2 E3 A3 C4',.9,92); n('tim',t0,'A1',1.4,110); n('bat',t0,49,2.,72); n('bat',t0,57,2.,50); p=.20; k=0; O_=['A2','C3','E3','C3','F3','E3','C3','B2']
while t0+k*p<t1-.05: n('cue',t0+k*p,O_[k%8],p*.9,70); n('cue',t0+k*p,oct_(O_[k%8],-1),p*.9,64); k+=1
t0,t1=S('G8'),S('G9'); vol('coro',t0,104); vol('cue',t0,116); col(t0,t1,['F','G'],66); ac('coro',t0,'F3 C4 A4',(t1-t0)/2,62); ac('coro',t0+(t1-t0)/2,'G3 D4 B4',(t1-t0)/2,64); mel('cor',t0,[('A3',2),('C4',1),('D4',2)],(t1-t0)/5,78); n('tim',t0,'F2',1.,90)
t0,t1=S('G9'),F('G9'); vol('cue',t0,92); vol('coro',t0,70); col(t0,t1,['Am','F','C','G'],44); ac('coro',t0,'C4 E4 A4',t1-t0,34); mel('vio',t0+.05,NANA[:8],(t1-t0)/15.2,62); arpe('arp',t0,t1,['Am','F','C','G'],.18,40,0,(0,1,2,3))
# --- H. sube el papá
t0=S('H1'); ac('piz',t0+.05,'A2 E3',.2,64); trem('cue',t0+.1,F('H1'),'E3 F3',28,40); t0,t1=S('H2'),S('H4'); p=.34; k=0; vol('cue',t0,76)
while t0+k*p<t1-.1: n('tim',t0+k*p,'D2',.25,58+k*2); ac('cue',t0+k*p,'D2 A2',p*.6,42+k*1.5); n('bat',t0+k*p,41,.1,30+k*2); k+=1
mel('cor',t0+.1,[('D3',2),('F3',2),('E3',2),('Bb2',3)],p,60); t=S('H3')+.72; n('cel',t,'A6',1.2,56); ac('cor',t,'D3 Ab3',.3,70)
t0=S('H4'); vol('cue',t0,62); ac('cue',t0,'D2 A2 F3',F('H4')-t0,40); lat(t0+.3,40); t0,t1=S('H5'),F('H5'); rampa('cue',t0,t1,92,120); toms(t0,t1,.13,46,84); trem('cue',t0,t1-.05,'D2 A2 D3 F3',56,82); ac('cor',t0,'D3 A3 F4',.6,78)
t=S('H6'); vol('cue',t,84); ac('cue',t,'Bb2 F3 D4',F('H6')-t,44); mel('cel',t+.2,[('D6',1),('F6',1),('E6',2)],.34,48); t=S('H7')+.52; n('tim',t,'D2',1.,70); ac('cue',t+.02,'D2 A2',1.1,30)
# --- I. la verdad: la nana en piano; el corte
t0,t1=S('I1'),S('I3'); vol('cue',t0,60); ac('cue',t0+.2,'D3 A3 F4',t1-t0-.2,34); mel('pia',fi('9a')+1.3,[('F5',1),('E5',1),('D5',1),('E5',2.5)],.34,46)
t0,t1=S('I3'),S('I4'); vol('cue',t0,72); col(t0,t1,['F','C','Dm','Am'],34); mel('caj',t0+.1,NANA,(t1-t0-.2)/21.5,58); arpe('pia',t0,t1,['F','C','Dm','Am'],.26,40,0,(0,1,2,3))
t0=S('I4'); trem('cue',t0,S('I5')+.2,'E2 F2 B2',24,58); [lat(t0+.1+.5*k,50) for k in range(3)]; t=next(p[0] for p in TI['palabras'] if 'corté' in p[2].lower())+.12; rampa('cue',S('I5')+.3,t,60,118); trem('cue',S('I5')+.3,t-.12,'E2 B2 F3 C4',46,90); n('tim',t,'E1',1.6,112); n('bat',t,49,2,64); n('baj',t,'E1',.8,96); vol('cue',t+.25,44); ac('cue',t+.35,'E3 B3',.7,28)
t0,t1=S('I6'),F('I7'); rampa('cue',t0,t1,76,112); vol('coro',t0,72); cs=['F','G','Em','Am']; col(t0,t1,cs,48); [ac('coro',t0+k*(t1-t0)/4,AC[c],(t1-t0)/4,36) for k,c in enumerate(cs)]; mel('vio',t0+.05,[('A5',2),('G5',1),('B5',2),('A5',1),('G5',2),('E5',1),('A5',3.6)],(t1-t0)/13,68); arpe('pia',t0,t1,cs,.21,42,0,(0,1,2,3))
# --- J. encaja; todas las sombras; el remate
t0=S('J1'); vol('cue',t0,72); col(t0,S('J2'),['F','G'],36); mel('caj',t0+.1,NANA[5:9],.24,50); rampa('cue',S('J2'),S('J2')+.42,50,110); trem('cue',S('J2'),S('J2')+.40,'G2 D3 G3 B3',30,64); t=S('J2')+.42; [n('cel',t+.05*k,x,1.6,62) for k,x in enumerate(('A5','C6','E6','A6'))]; n('tim',t,'A1',1.,74); ac('cue',t,'A2 E3 A3 C4',.55,56)
t0=S('J3'); rampa('coro',t0,F('J3'),20,116); rampa('cue',t0,F('J3'),60,122); trem('cue',t0,F('J3')-.03,'F2 C3 F3 A3',44,86); ac('coro',t0,'F3 C4 F4 A4',F('J3')-t0,64); [n('tim',t0+.1*k,'F2',.1,30+5*k) for k in range(14)]
t0,t1=S('J4'),F('J5'); vol('cue',t0,120); vol('coro',t0,110); cs=['Am','F','C','G']; n('bat',t0,49,3,82); n('bat',t0,57,3,54); n('tim',t0,'A1',2.,108); d=(t1-t0)/4; col(t0,t1,cs,68); [(ac('coro',t0+k*d,AC[c],d,60),n('tim',t0+k*d,BA[c],.6,84)) for k,c in enumerate(cs)]; mel('cor',t0,[(x[:-1]+str(int(x[-1])-1),q) for x,q in NANA[:9]],(t1-t0)/17,82); mel('vio',t0,NANA[:9],(t1-t0)/17,72); toms(t0,t1,.196,54,78,(1,0,.5,.5,.8,0,.6,0)); arpe('arp',t0,t1,cs,.12,44,0,(0,1,2,3,2,1))
t0,t1=S('J6'),D; vol('cue',t0+.02,56); vol('coro',t0+.02,44); ac('cue',t0+.05,'A2 E3',F('J6')-t0,36); [lat(t0+.25+.75*k,54) for k in range(3)]; t=S('J7'); mel('caj',t+.05,[('E5',1),('A5',1),('G5',1)],.21,56); q=t+.75; rampa('cue',t+.2,q,40,122); trem('cue',t+.25,q-.02,'E2 B2 E3 G#3',34,84); vol('coro',q,112); n('tim',q,'A1',2.,112); n('bat',q,49,2.,80); ac('cor',q,'A2 E3 A3 C4',.55,92); ac('cue',q,'A1 A2 E3 A3',.55,88); ac('coro',q,'A3 C4 E4',.6,70); n('cel',q+.95,'E6',.8,52); n('tim',q+1.35,'A1',.3,60)
m=MidiFile(ticks_per_beat=480); tr=MidiTrack(); m.tracks.append(tr); tr.append(MetaMessage('set_tempo',tempo=500000))
for i,(c,p) in IN.items():
    if c!=9: tr.append(Message('program_change',channel=c,program=p))
    pa={'cel':78,'mar':46,'piz':74,'arp':88,'fla':52,'cor':40,'vio':50,'caj':80,'gui':54,'pia':58}.get(i,64); tr.append(Message('control_change',channel=c,control=10,value=pa)); tr.append(Message('control_change',channel=c,control=91,value={'baj':30,'bat':40,'piz':60}.get(i,86))); tr.append(Message('control_change',channel=c,control=7,value={'cue':84,'coro':78,'baj':84,'cor':80,'mar':104,'cel':100,'caj':106}.get(i,92)))
last=0
for t,_,ms in sorted(EV,key=lambda e:(e[0],e[1])): k=round(t*960); ms=ms.copy(time=max(0,k-last)); last=max(last,k); tr.append(ms)
m.save('musica.mid'); subprocess.run(['fluidsynth','-ni','-g','.55','-R','1','-C','0','-r','48000','-F','musica.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2','musica.mid'],check=True,capture_output=True); print('ok',len(EV))
