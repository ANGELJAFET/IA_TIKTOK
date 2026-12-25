"""Música original del capítulo (partitura propia, instrumentos de FluidR3). Va pegada a los tiempos de las tomas."""
import json,mido,random
from mido import Message,MetaMessage,MidiFile,MidiTrack
TI=json.load(open('tiempos.json')); X={i:(a/24,b/24) for i,a,b in TI['tomas']}; FR=TI['frases']; ini=lambda t:next(f[1] for f in FR if f[3].startswith(t)); fin=lambda t:next(f[2] for f in FR if f[3].startswith(t))
random.seed(2); EV=[]; IN={'gui':(0,24),'mar':(1,12),'cue':(2,48),'piz':(3,45),'tre':(4,44),'pia':(5,0),'che':(6,42),'tim':(7,47),'tai':(8,116),'con':(10,43),'fla':(11,73)}
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def nt(s): b=N[s[0]]; k=1; 
def nt(s):
    b=N[s[0]]; q=s[1:]
    if q[0]=='#': b+=1; q=q[1:]
    elif q[0]=='b': b-=1; q=q[1:]
    return b+12*(int(q)+1)
def n(i,t,no,d,v=70):
    c=IN[i][0]; t=t+random.uniform(-.008,.008); v=max(1,min(127,int(v+random.uniform(-4,4)))); no=nt(no) if isinstance(no,str) else no; EV.append((max(0,t),1,Message('note_on',channel=c,note=no,velocity=v))); EV.append((t+d,0,Message('note_off',channel=c,note=no,velocity=0)))
def ac(i,t,ns,d,v): [n(i,t+.012*k,x,d,v) for k,x in enumerate(ns.split())]
def vol(i,t,v): EV.append((t,0,Message('control_change',channel=IN[i][0],control=11,value=int(v))))
def rampa(i,a,b,v0,v1,k=16): [vol(i,a+(b-a)*q/k,v0+(v1-v0)*q/k) for q in range(k+1)]
AC={'Am':'A2 E3 A3 C4 E4','F':'F2 C3 F3 A3 C4','C':'C3 G3 C4 E4 G4','G':'G2 D3 G3 B3 D4','Dm':'D3 A3 D4 F4 A4','E':'E2 B2 E3 G#3 B3','Em':'E2 B2 E3 G3 B3'}
def arp(t0,t1,cs,bar,v=62):
    t=t0;k=0
    while t<t1-.05:
        a=AC[cs[k%len(cs)]].split(); pat=[0,2,3,4,3,2,1,2]; 
        for j,p in enumerate(pat):
            u=t+bar*j/8
            if u<t1: n('gui',u,a[p],bar*.55 if j else bar*.98,v+(10 if j==0 else 0))
        t+=bar;k+=1
def mel(i,t0,L,b,v=70):
    t=t0
    for x,d in L:
        if x: n(i,t,x,d*b*.95,v)
        t+=d*b
for i in IN: vol(i,0,100)
# 1-2: guitarra y marimba, recuerdo
b=2.0; arp(.0,X['T3'][0]-.1,['Am','F','C','G','Am','F'],b,58); mel('mar',X['T2'][0],[('E5',1),('D5',.5),('C5',.5),('D5',1),('G4',1),('A4',2)],.72,58); ac('cue',X['T2'][0],'C4 F4 A4',2.2,36); ac('cue',X['T2'][0]+2.2,'B3 D4 G4',2.2,36)
# 3: el encargado, pizzicato burlón
t=X['T3'][0]+.05
for k,x in enumerate(['A2','E3','C3','E3','G#2','E3','B2','E3','A2','E3','C3','E3']):
    if t+k*.32<X['T3'][1]: n('piz',t+k*.32,x,.2,72); 
    if k%2 and t+k*.32<X['T3'][1]: n('piz',t+k*.32,['A4','C5','B4','G#4','A4','E5'][k//2],.15,56)
# 4: entra
arp(X['T4'][0],X['T4'][1],['Am','Em','F'],b,56); ac('cue',X['T4'][0],'A3 C4 E4',2,34); ac('cue',X['T4'][0]+2,'G3 B3 E4',2,36); ac('cue',X['T4'][0]+4,'F3 A3 C4',1.8,38); mel('fla',X['T4'][0]+.4,[('E5',1.5),('A5',1.5),('G5',1),('E5',2)],.75,40)
# 5: pide agua
arp(X['T5'][0],X['T5'][1],['C','G'],b,50)
# 6: desprecio
t=X['T6'][0]; n('che',t,'A2',2.2,52); n('con',t,'A1',4.2,50); n('che',t+2.2,'G#2',2,54)
for k in range(12): n('piz',t+.35*k,['A2','A2','C3','A2','B2','A2'][k%6],.15,46)
# 7: Karla, calidez
t=X['T7'][0]; mel('mar',t+.2,[('G4',.5),('C5',.5),('E5',1),('D5',.5),('C5',1.5)],.62,56); ac('cue',t,'C4 E4 G4',1.7,38); ac('cue',t+1.7,'F3 A3 C4',1.5,36); arp(t,X['T7'][1]-.3,['C','F'],1.7,48)
# 8: estalla
t=ini('¡Te lo')-.10; n('tai',t,'C3',.8,112); n('tim',t,'A2',.8,100)
for k in range(13):
    u=t+.05+.27*k
    if u<X['T8'][1]-.3: ac('cue',u,['A2 E3 A3','A2 E3 A3','A2 F3 A3','G#2 E3 B3'][k//4],.12,74 if k%4==0 else 54); n('con',u,['A1','A1','F1','E1'][k//4],.12,66)
af=fin('Y usted')-.62; n('tim',af,'E2',1,104); n('tai',af,'A2',1,96)
# 9-10: mira la foto
arp(X['T9'][0]+.2,X['T10'][1],['Am','F','Dm'],2.1,50); n('che',X['T9'][0],'A2',3,42); mel('pia',X['T10'][0],[('E5',1),('A5',1),('C6',2)],.6,46)
# 11: burla
t=X['T11'][0]
for k,x in enumerate(['A2','C3','E3','C3','F2','A2','E2','G#2','B2','E2']): n('piz',t+.36*k,x,.2,62)
n('con',t+1.9,'E1',2,58)
# 12: era mi Mercedes
t=X['T12'][0]+.2; rampa('cue',t,t+3,45,118); rampa('cue',t+3.2,X['T12'][1]+.6,118,30)
for k,(c,u,d) in enumerate((('F3 A3 C4 F4',0,1.55),('C3 G3 C4 E4',1.55,1.35),('A2 E3 A3 C4 E4',2.9,2.2))): ac('cue',t+u,c,d,66)
mel('pia',t,[('A4',1),('C5',1),('F5',1),('E5',1.5),('C5',.5),('E5',1),('A5',3)],.50,60); n('che',t,'F2',1.5,62); n('che',t+1.55,'C3',1.3,62); n('che',t+2.9,'A2',2.4,60)
# 13: la llave (casi silencio) y golpe
t=X['T13'][0]; n('con',t+.3,'A1',3.0,46); k_=fin('Solo saqué')-.32; ac('pia',k_,'A1 E2 A2',2.4,74); n('mar',k_+.02,'E6',1,60); n('mar',k_+.14,'A6',1,50)
# 14-16: suspenso que sube
a,b_=X['T14'][0],X['T17'][0]; rampa('tre',a,b_-.1,38,122,30); rampa('tre',b_-.1,b_,122,1,2)
for c,u,v in(('A3 C4 E4',a,X['T15'][0]),('A3 D4 F4',X['T15'][0],ini('¿por qué')),('B3 D4 G#4',ini('¿por qué'),X['T16'][0]),('C4 E4 A4 C5',X['T16'][0],ini('que sale')),('D4 F4 B4 D5',ini('que sale'),b_-.12)): ac('tre',u,c,v-u,70)
n('tim',a+.02,'A2',1,70); u=X['T15'][0]
while u<b_-.3: n('tai',u,'A2',.2,40+42*(u-a)/(b_-a)); n('con',u,'A1',.3,50+30*(u-a)/(b_-a)); u+=.62 if u<X['T16'][0] else .42
n('tai',ini('¿Cómo')-.28,'C3',.8,96)
# 17: se quita la sombra
t=b_+.55; n('tai',t,'C3',1,118); n('tim',t,'A2',1.2,112); ac('cue',t,'A2 E3 A3 C4 E4 A4',3.4,96); vol('cue',t-.1,112); ac('pia',t,'A1 A2 E3 A3',3,92); n('con',t,'A1',3.2,96)
mel('mar',t,[('E5',.5),('A5',.5),('C6',.5),('B5',.5),('A5',.5),('E5',.5),('A5',2)],.42,82); arp(t,t+2.6,['Am','F'],1.68,74); rampa('cue',t+2.0,TI['dur'],112,40); n('tai',t+1.68,'A2',1,90)
EV.sort(key=lambda e:(e[0],e[1])); m=MidiFile(ticks_per_beat=480); tr=MidiTrack(); m.tracks.append(tr); tr.append(MetaMessage('set_tempo',tempo=500000)); pan={'gui':50,'mar':80,'cue':64,'piz':74,'tre':60,'pia':56,'che':78,'con':70,'fla':44}
for i,(c,p) in IN.items(): tr.append(Message('program_change',channel=c,program=p)); tr.append(Message('control_change',channel=c,control=10,value=pan.get(i,64))); tr.append(Message('control_change',channel=c,control=91,value=62))
q=0
for t,_,e in EV: k=round(t*960); e.time=max(0,k-q); q=max(q,k); tr.append(e)
m.save('musica.mid')
