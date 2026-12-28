"""Música original de La niña que barre el cielo (partitura propia, instrumentos de FluidR3)."""
import json,mido,random,subprocess
from mido import Message,MetaMessage,MidiFile,MidiTrack
TI=json.load(open('tiempos.json')); X={i:(a/24,b/24) for i,a,b in TI['tomas']}; D=TI['dur']; random.seed(2); EV=[]
IN={'cel':(0,8),'mar':(1,12),'cue':(2,48),'piz':(3,45),'arp':(4,46),'fla':(5,73),'coro':(6,52),'tim':(7,47),'baj':(8,43),'bat':(9,0),'cor':(10,60),'vio':(11,40),'caj':(12,10),'fag':(13,70),'pia':(14,0),'pad':(15,89)}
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
AC={'C':'C4 E4 G4','F':'C4 F4 A4','G':'B3 D4 G4','Am':'C4 E4 A4','Dm':'D4 F4 A4','Em':'B3 E4 G4','E':'B3 E4 G#4','Bb':'D4 F4 Bb4','D':'D4 F#4 A4','A':'C#4 E4 A4','Bm':'D4 F#4 B4','F#m':'C#4 F#4 A4'}
BA={'C':'C2','F':'F2','G':'G2','Am':'A2','Dm':'D2','Em':'E2','E':'E2','Bb':'Bb2','D':'D2','A':'A2','Bm':'B2','F#m':'F#2'}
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
# --- 1. el cielo se barre: vals ligero de marimba y cajita (Do)
t0,t1=0,F('T08'); cs=['C','G','Am','F','C','F','G','C']; arpe('mar',t0,t1,cs,.215,56,0,(0,2,3,2,1,2)); col(t0,t1,cs,34); d=(t1-t0)/8
for k,c in enumerate(cs): [n('piz',t0+k*d+q*d/2,x,.2,60) for q,x in((0,BA[c]),(1,oct_(AC[c],-1).split()[2]))]
b=d/6; T_=[('E5',2),('G5',1),('C6',2),('B5',1), ('B5',2),('A5',1),('G5',3), ('A5',2),('C6',1),('E6',2),('D6',1), ('C6',3),('A5',3), ('G5',2),('E5',1),('G5',2),('C6',1), ('A5',2),('C6',1),('F6',3), ('E6',2),('D6',1),('B5',2),('D6',1), ('C6',5)]
mel('caj',t0+.02,T_,b,62); mel('fla',t0+4*d,T_[13:],b,44)
# --- 2. el abuelo y la regla: se pone nostálgico y cierra en misterio
t0,t1=S('T09'),F('T10'); vol('cue',t0,86); col(t0,t1,['Am','F','Dm','E'],42); arpe('arp',t0,t1,['Am','F','Dm','E'],.30,46,0,(0,1,2,3)); mel('cel',t0+.1,[('E6',2),('C6',1),('A5',3),('F6',2),('E6',1),('C6',3),('D6',2),('C6',1),('A5',2)],(t1-t0)/19,50); n('tim',W('T10','luna'),'E2',1.6,60)
# --- 3. el secreto: casi nada, reloj y cuerdas quietas
t0=S('T11'); k=0
while t0+k*.5<S('T13')+.4: n('bat',t0+k*.5,76 if k%2==0 else 77,.1,30); k+=1
rampa('cue',t0,F('T13'),50,82); ac('cue',t0,'A2 E3 A3',S('T12')-t0+.2,42); ac('cue',S('T12'),'F2 C3 A3',S('T13')-S('T12')+.1,42); ac('cue',S('T13'),'E2 B2 G#3',F('T13')-S('T13')-1.5,46); mel('cel',t0+.2,[('A5',1),('E6',1),('D#6',1.5)],.42,44)
for k in range(4): n('bat',S('T12')+.02+.25*k,75,.1,24)
[n('cel',S('T12')+1.0+.02,x,1.2,56) for x in('E5','E6')]
t=S('T14'); ac('piz',t+.05,'A2 E3',.2,66); ac('piz',t+.55,'G#2 E3',.2,60); mel('fag',t+.08,[('A2',1),('G#2',1),('A2',1.4)],.38,54)
# --- 4. las estrellas se apagan
t0,t1=S('T15'),F('T16'); vol('cue',t0,80); col(t0,t1,['Am','Dm','F','E'],40); mel('cel',t0+.1,[('E6',1),('C6',1),('A5',1),('E5',1),('D6',1),('A5',1),('F5',1),(None,1),('C6',1),('A5',1),('F5',1),(None,1),('B5',2)],(t1-t0)/15,52)
# --- 5. doña Berta: fagot gruñón
t0,t1=S('T17'),F('T19'); p=.31; k=0; G_=['D2','A2','D3','A2','C3','A2','F2','A2','Bb2','A2','G2','F2','E2','A2','C#3','A2']
while t0+k*p<t1-.1: n('fag',t0+k*p,G_[k%16],p*.6,66); (n('piz',t0+k*p+p/2,oct_(G_[k%16],1),.12,44)); k+=1
ac('cor',S('T18')+.02,'D3 A3 F4',.25,62); ac('cor',F('T18')-.28,'C#3 G3 E4',.25,62)
# --- 6. juntar sillas: marimba con ganas y crece hasta la luna (Re)
t0,t1=S('T20'),F('T21'); cs=['D','G','A','D','Bm','G']; arpe('mar',t0,t1,cs,.150,66,0,(0,2,1,3,2,1)); p=(t1-t0)/12
for k in range(12): n('piz',t0+k*p,BA[cs[k//2]] if k%2==0 else oct_(AC[cs[k//2]],-1).split()[2],.2,72); n('bat',t0+k*p,70,.1,46); n('bat',t0+k*p+p/2,70,.1,34); (n('bat',t0+k*p,64,.1,60) if k%2==0 else n('bat',t0+k*p,63,.1,48))
mel('fla',t0+.02,[('F#5',1),('A5',1),('D6',2),('B5',1),('G5',1),('E5',2),('A5',1),('F#5',1),('D5',2)],(t1-t0)/12.4,52)
# el gallo que no canta
t=S('T22'); ac('piz',t+.05,'D3 A3 F#4',.2,60); mel('fag',t+.1,[('D3',1),('F#3',1),('A3',1)],.27,48); a=next(f for f in TI['frases'] if f[3].startswith('nunca ha')); rampa('cue',a[1]-.3,a[2],40,104); ac('cue',a[1]-.3,'A3 C#4 E4 G4',a[2]-a[1]+.25,54); mel('fag',a[2]+.28,[('G2',1),('C#2',2.2)],.20,60)
# subida
t0,t1=S('T23'),S('T25')+.3; cs=['Bm','G','D','A','Bm','G']; rampa('cue',t0,t1,66,118); arpe('mar',t0,t1,cs,.125,64,0,(0,1,2,3)); arpe('cue',t0,t1,cs,.125,44,0,(0,2,1,2)); col(t0,t1,cs,50,'cor',True); p=(t1-t0)/12
for k in range(12): n('tim',t0+k*p,BA[cs[k//2]],.3,50+3*k); n('bat',t0+k*p,64,.1,56)
mel('vio',t0,[('F#5',2),('G5',2),('A5',2),('C#6',2),('D6',2),('E6',2)],(t1-t0)/12,60)
t=S('T25')+.35; t1=S('T26'); ac('cue',t,'D3 A3 E4',t1-t+.3,40); [n('cel',W('T25','toqu')+.30+.07*k,x,.9,58) for k,x in enumerate(('A5','D6','F#6','A6'))]
# se abre
t0,t1=S('T26'),S('T27'); rampa('cue',t0,t1+.3,40,122); rampa('coro',t0,t1+.3,20,112); col(t0,t1+.15,['G','A'],62); ac('coro',t0,'G3 D4 B4',(t1-t0)/2,56); ac('coro',t0+(t1-t0)/2,'A3 E4 C#5',(t1-t0)/2+.2,66); [n('arp',t0+.5+.075*k,x,.8,50+2*k) for k,x in enumerate('G3 B3 D4 G4 B4 D5 G5 B5 D6 E4 A4 C#5 E5 A5 C#6 E6 A6'.split())]; n('bat',t1-.9,49,1,36)
# --- 7. detrás del cielo: asombro (Re), ancho, con cajita
t0,t1=S('T27'),F('T30'); cs=['D','Bm','G','A','D','G']; vol('cue',t0+.05,104); vol('coro',t0+.05,84); n('bat',t0,49,2,66); n('tim',t0,'D2',2,86); col(t0,t1,cs,54); d=(t1-t0)/6; [ac('coro',t0+k*d,AC[c],d,46) for k,c in enumerate(cs)]; arpe('cel',t0,t1,cs,.17,46,1,(0,1,2,3,2,1)); mel('cor',t0,[('D4',2),('A4',4),('F#4',2),('B4',4),('A4',2),('G4',2),('E4',4),('F#4',4)],(t1-t0)/24,66)
[n('bat',S('T28')+.15*k,76,.1,30) for k in range(10)]
# el sol dormido: canción de cuna
t0,t1=S('T31'),F('T32'); vol('cue',t0,72); vol('coro',t0,60); col(t0,t1,['G','D','Em','D'],38); arpe('arp',t0,t1,['G','D','Em','D'],.21,42,0,(0,1,2,3,2,1)); mel('caj',t0+.05,[('D6',2),('B5',1),('G5',3),('A5',2),('F#5',1),('D5',3),('G5',2),('B5',1),('E5',3),('F#5',4)],(t1-t0)/22.5,58)
# se acaba el gas
t0,t1=S('T33'),F('T35'); vol('cue',t0,80); col(t0,t1,['Em','C','Am','Bm'],42); mel('cel',t0+.1,[('B5',1),('G5',1),('E5',1),('B5',1),('G5',1),('E5',1),(None,1),('C6',1),('A5',1),('E5',1),(None,1),('F#5',2)],(t1-t0)/14,46); mel('vio',S('T34'),[('G4',2),('F#4',2),('E4',3)],.30,42)
# --- 8. la carta del abuelo: piano y cuerdas (Sol)
t0,t1=S('T36'),F('T37'); rampa('cue',t0,t0+2.5,50,104); col(t0,t1,['Em','C','G','D'],50); arpe('pia',t0,t1,['Em','C','G','D'],.22,46,0,(0,1,2,3)); ac('coro',t0+(t1-t0)*.4,'G3 D4 B4',1.8,40)
t0,t1=S('T38'),F('T40'); cs=['Em','Bm','C','G','D']; vol('cue',t0,88); col(t0,t1,cs,44); arpe('pia',t0,t1,cs,.25,46,0,(0,2,1,2)); mel('vio',t0,[('B4',2),('G4',1),('B4',1),('D5',2),('F#4',2),('E5',2),('D5',1),('C5',1),('B4',2),('D5',2),('A4',3)],(t1-t0)/19,52); arpe('caj',S('T40'),F('T40'),['G','D'],.2,40,1)
t0=S('T41'); t1=F('T41'); rampa('cue',t0,t1,70,50); ac('cue',t0,'C3 G3 E4',t1-t0+.1,44); mel('pia',t0+.1,[('E5',1),('D5',1),('B4',1),('G4',2)],.40,48)
t0,t1=S('T42'),F('T43'); rampa('cue',t0,S('T43'),54,122); col(t0,S('T43')+.1,['Em','C','D'],58); arpe('mar',t0,S('T43')-.5,['Em','C','D'],.115,56,0,(0,1,2,3)); mel('cor',t0,[('G4',2),('B4',2),('D5',3)],(S('T43')-t0)/7,64); n('bat',S('T43')-.55,49,1.5,52); t=S('T43'); vol('cue',t+.1,96); vol('coro',t,90); ac('coro',t-.5,'G3 D4 G4 B4',F('T43')-t+.5,54); col(t,F('T43'),['G','Em'],52); mel('cel',t+.1,[('B5',1),('D6',1),('G6',2)],.32,50)
# el que tocaba era él: tema cálido
t0,t1=S('T44'),F('T45'); vol('cue',t0,100); col(t0,t1,['C','G','D','G'],50); mel('vio',t0,[('E5',1.5),('D5',.5),('C5',2),('B4',1.5),('C5',.5),('D5',2),('F#5',2),('G5',2.5)],(t1-t0)/12.6,60); arpe('arp',t0,t1,['C','G','D','G'],.18,42,0,(0,1,2,3)); [n('caj',S('T45')+.35+.16*k,x,.5,50) for k,x in enumerate(('D6','G6','B6','D7'))]
# --- 9. a oscuras: carrera (Mi menor) y silencio para los golpes
t0=S('T46'); t1=S('T47'); rampa('cue',t0,t1,90,60); ac('cue',t0,'E2 B2 G3',t1-t0,50); mel('cel',t0+.1,[('B5',1),('G5',1),('E5',1),('B4',1.5)],.36,46); n('tim',t1-.75,'E2',1.2,64)
t0,t1=S('T47'),W('T48','toqu'); k=0; rampa('cue',t0,t1,70,116); L_=['E3','G3','B3','G3','E3','F#3','A3','F#3']
while t0+k*.105<t1-.05: n('cue',t0+k*.105,L_[k%8],.10,62+k*.7); (n('tim',t0+k*.105,'E2',.2,56+k*.8) if k%4==0 else None); (n('mar',t0+k*.105,oct_(L_[k%8],1),.1,50) if k%2==0 else None); k+=1
t=[f for f in TI['frases'] if f[4]=='T48'][0][2]; A=[t+.20,t+.58,t+.96]; Bk=[A[2]+.95,A[2]+1.33,A[2]+1.71]; vol('cue',A[0]-.1,40); ac('cue',A[2]+.1,'E3 B3',.8,26); rampa('cue',Bk[2],S('T49')+.1,30,120); ac('cue',Bk[2]+.1,'A3 D4 E4 A4',F('T48')-Bk[2]+.1,54); rampa('coro',Bk[2],F('T49'),20,122)
# --- 10. afuera: todo se abre (Re mayor, orquesta)
t0,t1=S('T49'),S('T50'); ac('coro',t0,'A3 D4 E4 A4',t1-t0,66); ac('cue',t0,'A2 E3 A3 D4',t1-t0,62); [n('arp',t0+.35+.05*k,x,.6,56+k) for k,x in enumerate('A3 C#4 E4 A4 C#5 E5 A5 C#6 E6 A6 C#7'.split())]; [n('tim',t0+.09*k,'A2',.1,34+4*k) for k in range(int((t1-t0)/.09))]; n('bat',t1-.75,49,.8,40)
t0,t1=S('T50'),F('T51'); cs=['D','A','Bm','G','D']; vol('cue',t0,120); vol('coro',t0,104); n('bat',t0,49,3,84); n('bat',t0,57,3,60); n('tim',t0,'D2',2,98); col(t0,t1,cs,66); [ac('coro',t0+k*(t1-t0)/5,AC[c],(t1-t0)/5,54) for k,c in enumerate(cs)]; TEMA=[('D5',2),('A5',4),('G5',1),('F#5',1),('E5',2),('F#5',2),('D5',4),('B4',2),('G5',3),('F#5',1),('F#5',4)]; b=(t1-t0)/26; mel('vio',t0,TEMA,b,78); mel('cor',t0,[(x[:-1]+str(int(x[-1])-1),d) for x,d in TEMA],b,72); arpe('arp',t0,t1,cs,.13,48,0,(0,1,2,3,2,1))
t=S('T52'); tc=W('T52','cant')+.25; rampa('cue',t,tc,70,112); ac('cue',t,'A2 E3 G3 C#4',tc-t-.02,56); [n('tim',t+.11*k,'A2',.1,26+4*k) for k in range(int((tc-t)/.11))]; e=F('T52'); vol('cue',tc+.02,118); n('bat',tc,49,2,70); ac('cue',tc,'D3 A3 D4 F#4',e-tc,58); ac('coro',tc,'A3 D4 F#4 A4',e-tc,56); ac('cor',tc,'D4 A4 D5',e-tc,62); arpe('cel',tc,e,['D','G','D'],.12,46,1,(0,1,2,3,2,1))
# --- 11. el abuelo
t0,t1=S('T53'),F('T55'); cs=['G','D','Em','C','D']; vol('cue',t0,90); vol('coro',t0,60); col(t0,t1,cs,46); arpe('pia',t0,t1,cs,.24,46,0,(0,1,2,3)); mel('fla',t0,[('B5',1.5),('A5',.5),('G5',2),('F#5',1),('G5',1),('A5',2),('G5',2),('E5',2),('E5',1.5),('F#5',.5),('G5',2),('A5',4)],(t1-t0)/20.5,56); rampa('cue',S('T55')+.6,t1,84,116); [n('tim',S('T55')+.8+.1*k,'D2',.1,24+4*k) for k in range(int((t1-S('T55')-.8)/.1))]
# --- 12. cientos de cielos
t0,t1=S('T56'),F('T60'); cs=['Bb','F','C','G','Bb','C']; cs=['G','D','Em','C','G','D']; vol('cue',t0,120); vol('coro',t0,112); n('bat',t0,49,3,80); n('tim',t0,'G2',2,96); col(t0,t1,cs,64); d=(t1-t0)/6; [ac('coro',t0+k*d,AC[c],d,60) for k,c in enumerate(cs)]; mel('cor',t0,[('G4',2),('D5',4),('A4',2),('F#4',2),('D5',2),('B4',4),('G4',2),('E5',4),('D5',4),('A4',4)],d/5,70); arpe('mar',t0,t1,cs,.14,50,0,(0,2,1,3))
for k,i in enumerate(('T57','T58','T59','T60')): n('tim',S(i),['E2','C2','G2','D2'][k],.8,70); ac('arp',S(i)+.02,'G4 B4 D5 G5',.8,50,.05)
t0,t1=S('T61'),F('T61'); vol('cue',t0,72); vol('coro',t0,64); col(t0,t1,['Em','C','D'],42); mel('cel',t0+.1,[('B5',1),('G5',1),('E5',2),('C6',1),('G5',1),('E5',2),('D6',1),('A5',1),('F#5',2)],(t1-t0)/12.4,50)
t0,t1=S('T62'),F('T62'); vol('cue',t0,104); col(t0,t1,['G','D'],56); mel('cor',t0,[('D4',1),('G4',1),('B4',1),('D5',3)],.30,72); arpe('mar',t0,t1-.3,['G','D'],.13,60,0,(0,2,1,3)); n('bat',t0,64,.1,60); ac('piz',t1-.42,'G2 G3 D4',.2,74); ac('piz',t1-.42,'B4 G5',.2,60)
# --- 13. el techo de su cuarto
t0=S('T63'); t=[f for f in TI['frases'] if f[4]=='T63'][0]; vol('cue',t0,46); ac('cue',t0+.1,'G2 D3',t[2]-t0,40); mel('caj',t0+.25,[('D6',1),('B5',1),('G5',2),('A5',1),('F#5',1),('D5',2)],.27,46)
t0,t1=S('T64'),D; f2=[f for f in TI['frases'] if f[4]=='T64'][1]; rampa('cue',t0,t0+.7,40,84); ac('cue',t0+.05,'C3 G3 E4',f2[1]-t0-.05,44); ac('cue',f2[1],'D3 A3 F#4',.8,44); g=f2[2]+.32; ac('cue',g,'G2 D3 B3 G4',t1-g,48); arpe('caj',t0+.1,f2[1]-.1,['C','D'],.17,48,1); [n('caj',g+.10*k,x,1.2,60) for k,x in enumerate(('G5','B5','D6','G6'))]; [n('mar',g+.10*k,x,.4,56) for k,x in enumerate(('G4','B4','D5','G5'))]; ac('piz',t1-.55,'G2 D3 G3',.3,70)
m=MidiFile(ticks_per_beat=480); tr=MidiTrack(); m.tracks.append(tr); tr.append(MetaMessage('set_tempo',tempo=500000))
for i,(c,p) in IN.items():
    if c!=9: tr.append(Message('program_change',channel=c,program=p))
    pa={'cel':78,'mar':46,'piz':74,'arp':88,'fla':52,'cor':40,'vio':50,'caj':80,'fag':70,'pia':58}.get(i,64); tr.append(Message('control_change',channel=c,control=10,value=pa)); tr.append(Message('control_change',channel=c,control=91,value={'baj':30,'bat':40,'piz':60}.get(i,86))); tr.append(Message('control_change',channel=c,control=7,value={'cue':84,'coro':78,'baj':84,'cor':80,'mar':104,'cel':100,'caj':106}.get(i,92)))
last=0
for t,_,ms in sorted(EV,key=lambda e:(e[0],e[1])): k=round(t*960); ms=ms.copy(time=max(0,k-last)); last=max(last,k); tr.append(ms)
m.save('musica.mid'); subprocess.run(['fluidsynth','-ni','-g','.55','-R','1','-C','0','-r','48000','-F','musica.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2','musica.mid'],check=True,capture_output=True); print('ok',len(EV))
