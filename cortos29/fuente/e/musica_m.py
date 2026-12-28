"""Música original de La llamada de mamá (partitura propia, instrumentos de FluidR3)."""
import json,mido,random
from mido import Message,MetaMessage,MidiFile,MidiTrack
TI=json.load(open('tiempos.json')); X={i:(a/24,b/24) for i,a,b in TI['tomas']}; FR=TI['frases']; ini=lambda t:next(f[1] for f in FR if f[3].startswith(t)); fin=lambda t:next(f[2] for f in FR if f[3].startswith(t))
random.seed(2); EV=[]; IN={'uke':(0,24),'mar':(1,12),'cue':(2,48),'piz':(3,45),'arp':(4,46),'acc':(5,21),'ste':(6,114),'tim':(7,47),'baj':(8,32),'bat':(9,0),'met':(10,61),'tro':(11,59),'cel':(12,9),'cor':(13,52),'tub':(14,58),'cla':(15,71)}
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
W=lambda w,d=0: next(p[0] for p in TI['palabras'] if p[2].strip('¿?¡!.,…').lower()==w and p[0]>=d)
# B1 confesión con calma: misterio suave, y un guiño al descubrir a la mamá
vol('cue',0,70); ac('cue',0,'A2 E3 A3 C4',2.9,46); ac('cue',2.95,'F2 C3 A3 C4',1.1,44); mel('cel',.05,[('A5',1),('E6',1),('C6',1),('B5',1),('A5',2)],.40,38)
for q,x in((.05,'A2'),(1.05,'E3'),(2.05,'A2'),(3.05,'F2'),(3.75,'G#2')): n('piz',q,x,.2,58)
mel('cla',W('lado')+.22,[('E4',1),('F4',.5),('E4',.5),('C4',1.2)],.17,58); mel('mar',W('lado')+.25,[('C5',.5),('E5',.5),('G5',1)],.16,54)
# B2 la llamada falsa: susto de novela
t=X['B2'][0]; e=X['B2'][1]; rampa('cue',t,e-.2,60,112,14)
k=0
while t+k*.105<e-.12: ac('cue',t+k*.105,('A2 E3 C4','A2 F3 D4','G#2 E3 B3 D4')[min(2,int(k*.105/1.62))],.10,40+k*.45); k+=1
for q in(0,1.62,3.24): n('tim',t+q,'A2' if q<3 else 'E2',.7,82); n('baj',t+q,'A1' if q<3 else 'E1',1.4,66)
ac('cor',t,'A3 C4 E4',.5,56); ac('met',fin('¡Mándame')+.02,'G#3 B3 E4 F4',.16,66)
# B3 la duda: casi silencio
t=X['B3'][0]; [n('piz',t+q,x,.2,v) for q,x,v in((.05,'E3',66),(.72,'D#3',56),(1.92,'D3',66),(2.05,'C#3',60))]
# B4 el mango
t=ini('Si tengo')-.05; B=.42; [n('piz',t+k*B/2,x,.16,58) for k,x in enumerate('C3 G3 E3 G3 F3 A3 G3 B3 C3 G3'.split())]; mel('mar',ini('¿Yo')+.0,[('G4',.5),('C5',.8)],.24,50); mel('mar',fin('Si tengo')+.02,[('E5',.5),('G5',.5),('C6',1)],.15,60); n('tub',fin('Si tengo')+.33,'C2',.22,70)
# B5 sale Juanchi: ritmo curioso
t=X['B5'][0]; mel('mar',t+.10,[(x,.5) for x in('C5','E5','G5','C6','E6')],.11,60); B=.5; t1=X['B5'][1]-.05; t+=.60; cs=['Am','F','C','E','Am','E']; k=0
while t+k*B/2<t1-.05: a=AC[cs[int(k//4)%6]].split(); n('mar',t+k*B/2,[a[0],a[2],a[1],a[3]][k%4],.2,44 if k%2 else 52); k+=1
bajo(t,t1,cs,B,60); vol('cue',t-.02,80); [ac('cue',t+k*2*B,c,2*B,32) for k,c in enumerate(('A3 C4 E4','A3 C4 F4','G3 C4 E4','G#3 B3 E4','A3 C4 E4'))]
# B6 mamá pregunta
t=X['B6'][0]; [n('piz',t+q,x,.18,v) for q,x,v in((.05,'A2',66),(.42,'E3',58),(.80,'A2',62),(1.18,'G#2',62),(1.40,'E2',72))]
# B7 los videos cantando: acordeón orgulloso
t=X['B7'][0]; B=.40; k=0
while t+k*B<ini('Hay')-.1: c=('C','G','C','F')[(k//3)%4]; n('baj',t+k*B,BA[c][0],.3,70) if k%3==0 else ac('acc',t+k*B,{'C':'C4 E4 G4','G':'B3 D4 G4','F':'C4 F4 A4'}[c],.16,46); k+=1
mel('acc',t+.02,[('G5',1),('E5',1),('C5',.5),('D5',.5),('E5',1)],.40,44)
q=fin('Hay')+.06; [ac('met',q+o,c,d,v) for o,c,d,v in((0,'G4 B4 D5',.10,74),(.16,'G4 B4 D5',.10,74),(.32,'C4 E4 G4 C5',.50,84))]; n('bat',q+.32,49,1,56); n('tim',q+.32,'C3',.5,76); mel('cla',q+.62,[('E5',1),('D#5',1),('D5',1)],.10,46)
# B8 la transformación
t=X['B8'][0]; bu=t+1.42; esc=['C','D','E','G','A']
for k in range(26): n('arp',t+.22+1.16*(k/26)**.85,f"{esc[k%5]}{3+k//5}" if k<20 else ['C7','D7','E7','G7','A7','C7'][k-20],.5,50+k*1.6)
rampa('cue',t+.15,bu,30,124,24); ac('cue',t+.15,'G2 D3 G3 B3 F4',bu-t-.20,82); [n('tim',t+.42+.085*k,'G2',.09,34+6*k) for k in range(12)]; [n('bat',t+.5+.075*k,38,.06,20+5*k) for k in range(12)]
n('bat',bu,49,2,112); n('bat',bu,36,.3,110); n('tim',bu,'C3',1,112); vol('cue',bu,118); ac('cue',bu,'C3 G3 C4 E4 G4 C5',1.1,92); ac('met',bu,'C4 E4 G4',.18,96); ac('met',bu+.25,'C4 F4 A4',.14,88); ac('met',bu+.42,'D4 G4 B4',.14,92); ac('met',bu+.62,'E4 G4 C5',.75,102); n('baj',bu,'C2',.5,100); n('baj',bu+.62,'C2',.8,100); mel('cel',bu,[('C7',1),('G6',1),('E7',1),('C7',1),('G7',2)],.12,60)
# B9 la lora la imita, mamá reclama
t=ini('¡Hijo, ponte')-.05; B=.40; vol('cue',t,96); [n('piz',t+k*B/2,x,.15,60) for k,x in enumerate('C3 G3 E3 G3 F3 A3 G3 B3 C3'.split())]; mel('mar',t+1.86,[('E5',.5),('G5',.5)],.14,50); q=ini('¡Esa')-.03; ac('piz',q,'E2 B2 E3 G#3',.3,82); n('tub',q,'E2',.25,72); [n('piz',q+o,x,.18,64) for o,x in((.42,'E3'),(.84,'G#2'))]; ac('piz',fin('¡Esa')+.03,'A2 E3 A3',.3,80)
# B10 la pregunta
t=X['B10'][0]; [n('piz',t+k*.36,x,.18,60) for k,x in enumerate(('A2','E3','F2','C3','E3'))]; mel('cla',t+.1,[('C5',1),('B4',1),('A4',1.5)],.36,34)
# B11 el consejo: ritmo que avanza
t=X['B11'][0]; e=X['B11'][1]-.05; B=.5; cs=['F','C','G','C','F','G']; rasg(t,e-.35,cs,B,44); bajo(t,e-.35,cs,B,72); bat(t+1,e-.35,B,42); mel('mar',fin('Cuelga')-.05,[('A5',.5),('C6',.5)],.24,46); mel('cel',W('clave',40)-.02,[('E6',.5),('G6',.5),('C7',1)],.16,44); ac('uke',e-.33,'G3 B3 D4 G4',.3,78); n('bat',e-.33,64,.1,78)
# C1 la playa: calma y suspenso chiquito
t=X['C1'][0]; vol('cue',t,84); ac('cue',t,'C3 G3 C4 E4',2.0,40); mel('ste',t+.05,[('G5',1),('E5',.5),('G5',.5),('C6',1.5)],.30,54); rasg(t+.1,ini('¿Palabra')-.45,['C','F'],.5,38); [n('piz',ini('¿Palabra')+q,x,.18,62) for q,x in((-.2,'E3'),(.15,'D#3'),(.5,'E3'))]
k=0
while fin('¿Palabra')+k*.06<ini('¡CHAN')-.05: n('bat',fin('¿Palabra')+k*.06,38,.05,18+5*k); k+=1
# C2 ¡CHANCLETA!: golpe y cumbia
t=ini('¡CHAN'); n('bat',t,49,1.2,104); n('bat',t,36,.3,108); ac('met',t,'C4 E4 G4 C5',.22,100); ac('met',t+.32,'C4 E4 G4 C5',.14,86); ac('met',t+.50,'D4 G4 B4 D5',.22,94); n('tim',t,'C3',.6,104); B=.44; q=ini('¡Ya está')-.06; e=X['C2'][1]-.05
rasg(q,e,['C','G'],B,48); bajo(q,e,['C','G'],B,84); bat(q,e,B,60); k=0
while q+k*B<e-.1: ac('acc',q+(k+.5)*B,('C4 E4 G4','B3 D4 G4')[(k//2)%2],B*.35,46); k+=1
mel('acc',fin('¡Ya está')-.02,[('E5',.5),('G5',.5),('C6',1)],.16,52)
# C3 cierre tierno y alegre
t=X['C3'][0]; vol('cue',t,96); ac('cue',t,'F3 A3 C4 F4',1.0,40); ac('cue',t+1.0,'G3 B3 D4 G4',.95,40); mel('cel',ini('Es ella')+.2,[('A5',1),('C6',1),('E6',2)],.26,42); n('piz',ini('Sí.')-.1,'G2',.2,60); q=W('pero',50)-.02; B=.46; rasg(q,D0:=TI['dur']-.98,['C','F','C','G'],B,44); bajo(q,D0,['C','F','C','G'],B,74); bat(q+.0,D0,B,46)
z=fin('Sí. Pero')+.06; mel('ste',z,[('G5',.5),('A5',.5),('C6',.5),('D6',.5),('E6',1),('D6',.5),('C6',1)],.27,78); mel('mar',z,[('E5',.5),('F5',.5),('A5',.5),('B5',.5),('C6',1),('B5',.5),('G5',1)],.27,54)
z=TI['dur']-.95; ac('uke',z,'C3 G3 C4 E4 G4 C5',.7,78); n('baj',z,'C2',.7,94); n('bat',z,64,.2,86); n('bat',z,49,.7,50); n('ste',z,'C6',.6,78)
EV.sort(key=lambda e:(e[0],e[1])); m=MidiFile(ticks_per_beat=480); tr=MidiTrack(); m.tracks.append(tr); tr.append(MetaMessage('set_tempo',tempo=500000)); pan={'uke':48,'mar':82,'cue':64,'piz':74,'arp':54,'acc':84,'ste':76,'baj':64,'met':70,'tro':60,'cel':44,'cor':64,'tub':50,'cla':80}
for i,(c,p) in IN.items(): tr.append(Message('program_change',channel=c,program=p)); tr.append(Message('control_change',channel=c,control=10,value=pan.get(i,64))); tr.append(Message('control_change',channel=c,control=91,value=62))
q=0
for t,_,e in EV: k=round(t*960); e.time=max(0,k-q); q=max(q,k); tr.append(e)
m.save('/root/m/musica.mid')
