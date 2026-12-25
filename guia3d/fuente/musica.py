"""Música original de El guía perdido (partitura propia, instrumentos de FluidR3)."""
import json,mido,random
from mido import Message,MetaMessage,MidiFile,MidiTrack
TI=json.load(open('tiempos.json')); X={i:(a/24,b/24) for i,a,b in TI['tomas']}; FR=TI['frases']; ini=lambda t:next(f[1] for f in FR if f[3].startswith(t)); fin=lambda t:next(f[2] for f in FR if f[3].startswith(t))
random.seed(2); EV=[]; IN={'uke':(0,24),'mar':(1,12),'cue':(2,48),'piz':(3,45),'arp':(4,46),'acc':(5,21),'ste':(6,114),'tim':(7,47),'baj':(8,32),'bat':(9,0),'met':(10,61),'tro':(11,59),'cel':(12,9),'cor':(13,52)}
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

AC={'C':'G3 C4 E4 G4','F':'A3 C4 F4 A4','G':'G3 B3 D4 G4','Am':'A3 C4 E4 A4','Dm':'A3 D4 F4 A4','E':'G#3 B3 E4 G#4'}; BA={'C':('C2','G2'),'F':('F2','C2'),'G':('G2','D2'),'Am':('A2','E2'),'Dm':('D2','A2'),'E':('E2','B2')}
def rasg(t0,t1,cs,B=.5,v=58,i='uke'):
    t=t0;k=0
    while t<t1-.06:
        a=AC[cs[(k//2)%len(cs)]].split()
        for u,w,d in((0,1,.34),(.5,.62,.2),(.75,.8,.2)):
            q=t+u*B*2*.5*2/2
            if q<t1-.05: [n(i,q+(.011*j if u!=.5 else .011*(3-j)),x,d*B*2,v*w) for j,x in enumerate(a)]
        t+=B;k+=1
def bajo(t0,t1,cs,B=.5,v=78):
    t=t0;k=0
    while t<t1-.06: n('baj',t,BA[cs[(k//2)%len(cs)]][k%2],B*.8,v); t+=B; k+=1
def bat(t0,t1,B=.5,v=60,caja=True):
    t=t0;k=0
    while t<t1-.06:
        n('bat',t,82 if k%2 else 70,.1,v*.75); n('bat',t+B/2,70,.1,v*.55); n('bat',t+B*.75,70,.1,v*.35)
        if k%2==0: n('bat',t,64,.1,v)
        elif caja: n('bat',t,63,.1,v*.8); n('bat',t+B*.5,62,.1,v*.6)
        t+=B;k+=1
def mel(i,t0,L,b,v=70):
    t=t0
    for x,d in L:
        if x: n(i,t,x,d*b*.92,v)
        t+=d*b
for i in IN: vol(i,0,104)
B=.5
# 1-2 puente: paseo alegre
rasg(0,6.4,['C','F','G','C'],B,52); bajo(0,6.4,['C','F','G','C'],B,74); bat(1.0,6.4,B,44)
mel('mar',0,[('E5',.5),('G5',.5),('C6',.5),('G5',.5)],.5,64); mel('mar',3.3,[('G5',.5),('A5',.5),('B5',.5),('C6',1)],.36,62); mel('mar',6.02,[('C6',.5),('E6',1)],.3,56)
# 3-4 bus: acordeón que brinca
t=X['S3'][0]; B=.46; rasg(t,X['S4'][1]-.1,['Am','Dm','E','Am'],B,40); bajo(t,X['S4'][1]-.1,['Am','Dm','E','Am'],B,84); bat(t,X['S4'][1]-.1,B,54)
for k,(c) in enumerate(['A3 C4 E4','A3 D4 F4','G#3 B3 E4','A3 C4 E4','A3 C4 E4','A3 D4 F4']): [ac('acc',t+k*2*B+B*(j+.5),c,B*.35,46) for j in(0,1)]
mel('acc',X['S4'][0]+.1,[('E5',.5),('A5',.5),('G#5',.5),('A5',.5),('B5',.5),('C6',1.5)],B*.75,44)
# 5 las ruinas: misterio grande
t=X['S5'][0]; ac('cor',t-.02,'A3 E4 A4 C5',1.7,74); ac('cue',t,'A2 E3 A3 E4',1.75,70); n('tim',t,'A2',1.2,96); n('baj',t,'A1',1.6,86); mel('mar',t+.55,[('A5',1),('C6',1),('B5',1),('E5',2)],.22,40)
# 6 silencio incómodo
for q,x in((.08,'E3'),(1.02,'D#3'),(1.42,'D3')): n('piz',X['S6'][0]+q,x,.2,70)
mel('tro',fin('aquí')-.02,[('F4',1),('E4',1),('Eb4',1)],.13,46)
# 7 la transformación
t=X['S7'][0]; bu=t+1.52; esc=['C','D','E','G','A']
for k in range(26): n('arp',t+.30+1.18*(k/26)**.85,f"{esc[k%5]}{3+k//5 if k<20 else 3+k//5}" if k<20 else ['C7','D7','E7','G7','A7','C7'][k-20],.5,50+k*1.6)
rampa('cue',t+.2,bu,30,124,24); ac('cue',t+.2,'G2 D3 G3 B3 F4',bu-t-.25,82); [n('tim',t+.5+.085*k,'G2',.09,34+6*k) for k in range(12)]; [n('bat',t+.6+.075*k,38,.06,20+5*k) for k in range(12)]
n('bat',bu,49,2,112); n('bat',bu,36,.3,110); n('tim',bu,'C3',1,112); vol('cue',bu,118); ac('cue',bu,'C3 G3 C4 E4 G4 C5',1.1,92); ac('met',bu,'C4 E4 G4',.18,96); ac('met',bu+.25,'C4 F4 A4',.14,88); ac('met',bu+.42,'D4 G4 B4',.14,92); ac('met',bu+.62,'E4 G4 C5',.75,102); n('baj',bu,'C2',.5,100); n('baj',bu+.62,'C2',.8,100)
mel('cel',bu,[('C7',1),('G6',1),('E7',1),('C7',1),('G7',2)],.12,60)
# 8-9 la guacamaya presume, Ángel reclama
t=X['S8'][0]; B=.44
for k,x in enumerate(['C3','G3','E3','G3','F3','A3','G3','B3','C3','G3','E3','G3']):
    if t+k*B/2*1.0+.1<X['S8'][1]+.05: n('piz',t+.05+k*B*.5,x,.16,68)
mel('mar',fin('Pero mira')-.02,[('E5',1),('C5',1)],.14,48)
for k,x in enumerate(['A2','E3','A2','E3','G#2','E3']): n('piz',X['S9'][0]+.05+k*.36,x,.18,66)
n('piz',fin('¿Por')+.04,'E2',.3,74)
# 10 por qué inventa: curioso
t=X['S10'][0]; B=.49; cs=['Am','F','C','G','Am','F']
k=0
while t+k*B/2<X['S10'][1]-.1:
    a=AC[cs[int(k//4)%6]].split(); n('mar',t+k*B/2,[a[0],a[2],a[1],a[3]][k%4],.2,50 if k%2 else 58); k+=1
bajo(t,X['S10'][1]-.1,['Am','F','C','G','Am','F'],B*1.0,60); [ac('cue',t+k*2*B,c,2*B,36) for k,c in enumerate(('A3 C4 E4','A3 C4 F4','G3 C4 E4','G3 B3 D4','A3 C4 E4','A3 C4 F4'))]; vol('cue',t-.02,84); mel('cel',ini('Yo resp')+.1,[('E6',1),('A6',1),('C7',1),('B6',1)],.2,34)
# 11 reclamo
n('piz',X['S11'][0]+.02,'E3',.2,78); n('piz',X['S11'][0]+.4,'G#2',.2,70); n('piz',X['S11'][0]+1.0,'E3',.2,66); ac('piz',fin('¡Pero')+.0,'E2 B2 E3',.3,82)
# 12 el consejo: vuelve el ritmo
t=X['S12'][0]; B=.5; rasg(t,38.6,['F','C','G','C','F'],B,46); bajo(t,38.6,['F','C','G','C','F'],B,74); bat(t+1,38.6,B,44); mel('mar',fin('Sueno')-.05,[('A5',.5),('G5',.5)],.3,46); ac('piz',38.52,'G3 B3 D4 G4',.25,84); n('bat',38.52,64,.1,80)
# 13-14 la playa de verdad
t=X['S13'][0]; B=.5; n('bat',t,81,.5,60); rasg(t,46.55,['C','F','C','G','Am','F','G','C'],B,52); bajo(t,46.55,['C','F','C','G','Am','F','G','C'],B,80); bat(t+.0,46.5,B,54); ac('cue',t,'C3 G3 C4 E4',4,34)
mel('ste',t+.05,[('G5',1),('E5',.5),('G5',.5),('C6',.8)],.25,60); mel('ste',fin('Esta')+.12,[('G5',.5),('A5',.5),('C6',.5),('D6',.5),('E6',1),('D6',.5),('C6',2)],.30,80); mel('mar',fin('Esta')+.12,[('E5',.5),('F5',.5),('A5',.5),('B5',.5),('C6',1),('B5',.5),('G5',2)],.30,56)
ac('uke',46.62,'C3 G3 C4 E4 G4 C5',.6,78); n('baj',46.62,'C2',.6,96); n('bat',46.62,64,.2,86); n('bat',46.62,49,.6,50); n('ste',46.62,'C6',.5,80)
EV.sort(key=lambda e:(e[0],e[1])); m=MidiFile(ticks_per_beat=480); tr=MidiTrack(); m.tracks.append(tr); tr.append(MetaMessage('set_tempo',tempo=500000)); pan={'uke':48,'mar':82,'cue':64,'piz':74,'arp':54,'acc':84,'ste':76,'baj':64,'met':70,'tro':60,'cel':44,'cor':64}
for i,(c,p) in IN.items(): tr.append(Message('program_change',channel=c,program=p)); tr.append(Message('control_change',channel=c,control=10,value=pan.get(i,64))); tr.append(Message('control_change',channel=c,control=91,value=62))
q=0
for t,_,e in EV: k=round(t*960); e.time=max(0,k-q); q=max(q,k); tr.append(e)
m.save('/tmp/musica.mid')
