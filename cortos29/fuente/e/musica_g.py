"""Música original de Mi gallo se tragó el sol (partitura propia, instrumentos de FluidR3)."""
s=open('musica.py').read(); exec(s[:s.index('# --- 1.')]); tail=s[s.index("m=MidiFile("):]
V=lambda i:[f for f in TI['frases'] if f[4]==i]; tr_=lambda i,a,b,no,v0,v1,p=.09:[n(i,a+p*k,x,p*1.3,v0+(v1-v0)*k*p/max(.1,b-a)) for k in range(int((b-a)/p)) for x in no.split()]
def tema(i,t0,b,v,o=0,k=99): mel(i,t0,[((x[:-1]+str(int(x[-1])+o)) if x else x,d) for x,d in [('E5',1),('G5',1),('C6',2),('B5',1),('A5',1),('G5',2),('A5',1),('F5',1),('D5',2),('G5',4)][:k]],b,v)   # el tema del solecito
# 1. gancho
t0,t1=S('B01'),F('B02'); vol('cue',0,74); ac('cue',t0,'A2 E3 C4 E4',F('B01')-.05,44); tema('cel',t0+.05,.21,60,0,6); ac('piz',S('B02'),'A2 E3',.2,68); ac('piz',V('B02')[1][1]-.05,'D3 F3 A3',.2,66); ac('piz',V('B02')[1][2],'E3 G#3 B3',.2,72)
# 2. el sol baja
t0,t1=S('B03'),F('B04'); vol('cue',t0,72); col(t0,t1,['F','Dm','Bb'],44); mel('fla',t0,[('C6',1),('A5',1),('F5',1),('D5',1),('C5',1),('A4',1),('F4',2)],(t1-t0)/8.4,56); [n('arp',S('B04')+.09*k,x,.8,50-k) for k,x in enumerate('C6 A5 F5 D5 Bb4 A4 F4 D4 C4 A3'.split())]
t0,t1=S('B05'),F('B06'); cs=['F','C','Dm']; arpe('mar',t0,t1,cs,.16,54,0,(0,2,1,3)); col(t0,t1,cs,34); mel('fag',V('B05')[1][1],[('C3',1),('F3',1),('A3',2),('G3',1),('E3',1),('D3',2)],.25,56)
t0=S('B07'); tr_('vio',t0,t0+.62,'E4 F4',30,64); ac('piz',t0+.72,'A1 E2 A2',.4,92); n('tim',t0+.72,'A1',1.2,100); ac('pad',t0+.8,'A2 E3 C4',F('B07')-t0-.7,40)
# 3. la olla
t0,t1=S('B08'),F('B08'); ac('cor',t0+.06,'D3 A3 F4',.16,84); ac('cor',t0+.30,'D3 A3 F4',.16,80); n('tim',t0+.06,'D2',.5,96); mel('fag',t0+.6,[('D3',1),('A2',1),('F2',1),('A2',1),('D2',2)],.25,60); ac('cor',V('B08')[0][2],'E3 G#3 D4',.22,74)
[n('piz',S('B09')+.1+.30*k,('A2','E3')[k%2],.2,58) for k in range(4)]; ac('cue',S('B10'),'A2 E3',F('B10')-S('B10'),34); n('caj',V('B10')[0][2]+.08,'E6',1,48); n('caj',V('B10')[0][2]+.26,'D#6',1,44)
# 4. le sacan provecho: marimba que camina
t0,t1=S('B11'),F('B13')-.1; cs=['C','Am','F','G','C','Am','F','G']; vol('cue',t0,70); arpe('mar',t0,t1,cs,.145,62,0,(0,2,3,1)); d=(t1-t0)/8; [(n('piz',t0+k*d,BA[c],.25,70),n('piz',t0+k*d+d/2,oct_(AC[c],-1).split()[2],.2,58)) for k,c in enumerate(cs)]; col(t0,t1,cs,32,baj=False); tema('fla',t0+.02,(t1-t0)/16.2,58)
# 5. pruebas: tres intentos, cada uno más arriba, y nada
for k,(i,ac_) in enumerate((('B14','F3 A3 C4'),('B15','F#3 A3 D4'),('B16','G3 B3 D4'))): t=S(i); ac('piz',t+.02,ac_,.2,74); [n('piz',t+.24+.14*j,('C4','D4','E4','G4','A4','C5')[(j+k)%6],.12,52+3*j) for j in range(5)]
ac('cor',S('B15')+.42,'D3 G#3 D4',.25,86); tr_('vio',S('B16')+.5,S('B16')+1.0,'B4 C5',34,70); ac('cor',S('B16')+1.03,'G2 D3 B3',.22,84); n('fag',V('B17')[0][2]+.10,'C2',.5,70)
# 6. algo raro
t0,t1=S('B18'),F('B21'); cs=['Am','Em','F','E','Am','E']; vol('cue',t0,64); col(t0,t1,cs,34); mel('fag',t0+.1,[('A3',1),('C4',1),('E4',2),('D4',1),('B3',1),('G3',2),('A3',1),('F3',1),('E3',2),('G#3',2),('A3',1),('C4',1),('B3',2)],(t1-t0)/18.2,54); [n('piz',S('B20')+.36*k,('A2','E3')[k%2],.15,62) for k in range(5)]
t0,t1=S('B22'),F('B22'); vol('cue',t0,84); ac('cue',t0,'D3 A3 F4',t1-t0,42); [n('cel',t0+(t1-t0)*.27*k,x,1.2,56-7*k) for k,x in enumerate(('A5','F5','D5','A4'))]
t=S('B23'); ac('cor',t+.05,'A2 E3 C4',.2,88); n('tim',t+.05,'A1',1.,104); tr_('tim',t+.4,F('B23')-.1,'E2',40,90); ac('cor',V('B23')[0][2],'E3 G#3 D4',.25,84)
# 7. el abrazo: casi nada, para que se oigan los toques
t0=S('B24'); vol('cue',t0,66); ac('cue',t0,'F2 C3 A3 C4',V('B25')[0][2]-t0-.05,40); mel('pia',t0+.1,[('A4',1),('C5',1),('F5',2),('E5',1),('C5',2)],.27,46)
t0,t1=S('B26'),F('B27'); vol('cue',t0,72); col(t0,t1,['Dm','Am','F','G'],40); arpe('pia',t0,t1,['Dm','Am','F','G'],.31,42,0,(0,1,2,3)); rampa('cue',S('B27')+.6,t1,72,104)
# 8. lo estaba empollando: se abre
t0=S('B28')+.18; [n('arp',t0+.05*k,x,1.4,54+k) for k,x in enumerate('G3 C4 E4 G4 C5 E5 G5 C6 E6 G6'.split())]
t0,t1=S('B29')-.08,F('B30'); vol('cue',t0,108); vol('coro',t0,88); cs=['C','G','Am','F']; col(t0,t1,cs,50); ac('coro',t0,'C4 E4 G4 C5',(t1-t0)*.5,52); ac('coro',t0+(t1-t0)/2,'A3 C4 F4 A4',(t1-t0)*.5,52); tema('cel',t0+.1,(t1-t0)/17,58); n('tim',t0,'C2',1.4,70)
t0,t1=S('B31'),F('B31'); u=V('B31')[1][1]; vol('cue',t0,60); ac('cue',t0,'A2 E3 A3 C4',u-t0,34); [n('cel',t0+.2+.4*k,x,1.,42) for k,x in enumerate(('E6','C6','A5','E5'))]; vol('cue',u,88); col(u,t1,['F','G'],46); mel('vio',u,[('A4',1),('C5',1),('F5',2),('G5',2)],(t1-u)/6.3,54)
t0,t1=S('B32'),F('B33'); cs=['C','Em','F','C','Dm','G']; vol('cue',t0,84); col(t0,t1,cs,42); arpe('caj',t0,t1,cs,.205,48,1,(0,2,1,3)); tema('cor',t0+.1,(t1-t0)/16.5,50,-1); ac('piz',V('B33')[0][2]+.05,'C3 G3 E4',.25,64)
# 9. amanece
t0=S('B34'); t=V('B35')[0][1]+.06; vol('cue',t0,60); [n('bat',t0+.12+.25*k,37,.1,40) for k in range(4)]; ac('cue',t0,'G2 D3 F3',t-t0,40); rampa('cue',t0+.6,t,56,118); tr_('cue',t0+.7,t-.06,'B3 D4',30,82); tr_('tim',t0+1.0,t-.06,'G1',30,96)
t1=F('B35')+.22; n('bat',t,49,3,86); n('tim',t,'C2',1.6,108); vol('cue',t,116); vol('coro',t,112); ac('cue',t,'C3 G3 E4 C5',t1-t,72); ac('coro',t,'C4 G4 C5 E5',t1-t,72); ac('cor',t,'C3 G3 C4 E4',t1-t,72); [n('arp',t+.045*k,x,1.,62) for k,x in enumerate('C5 E5 G5 C6 E6 G6 C7'.split())]
# 10. aprender a volar
t0,t1=S('B37'),F('B38'); vol('cue',t0,80); mel('piz',t0+.05,[('C4',1),('E4',1),('G4',1),('C5',1)],.10,66); n('piz',t0+.60,'C3',.2,80); mel('fag',t0+.80,[('G3',1),('E3',1),('C3',1)],.11,62); t=S('B38'); mel('piz',t+.12,[('G3',1),('B3',1),('D4',1),('G4',1),('B4',1),('D5',1)],.10,68); n('tim',t+.80,'G1',.5,96); ac('cor',t+.80,'G2 D3',.18,76)
t0=S('B39'); t=F('B39')-.42; vol('cue',t0,86); col(t0,t,['F','G'],46); arpe('mar',t0,t,['F','G'],.13,50,0,(0,1,2,3)); tr_('vio',t0+.4,t,'D5 G5',30,66)
t0=S('B40'); [n('arp',F('B39')-.3+.06*k,x,.5,56) for k,x in enumerate('G6 E6 C6 A5 G5 E5 C5 A4 G4'.split())]; u=t0+.42*(F('B40')-t0)
tr_('cue',t0+.1,u,'G3 D4',40,84); rampa('cue',t0,u,70,120); t1=F('B41'); n('bat',u,49,3,90); n('tim',u,'C2',1.6,108); vol('coro',u,116); vol('cue',u,120); vol('cor',u,112); cs=['C','F','G','C']; col(u,t1,cs,66); col(u,t1,cs,64,'coro',False); p=(t1-u)/15.8; tema('cor',u,p,82,-1); tema('fla',u,p,66); tema('vio',u,p,62); arpe('arp',u,t1,cs,.12,56,0,(0,1,2,3))
# 11. todos los días y la canción de cuna
t0,t1=S('B42'),F('B42'); vol('cue',t0,84); arpe('mar',t0,t1,['C','F'],.145,58,0,(0,2,3,1)); col(t0,t1,['C','F'],42); mel('fla',t0,[('G5',1),('C6',1),('E6',2),('C6',1),('A5',2)],(t1-t0)/7.2,54)
t0,t1=S('B43'),D-.5; cs=['C','Am','F','G','C','F','G','C','C']; vol('cue',t0,62); col(t0,t1,cs,34,baj=False); d=(t1-t0)/9; [n('piz',t0+k*d,BA[c],.4,48) for k,c in enumerate(cs[:-1])]; arpe('arp',t0,t1-d,cs[:-1],.30,36,0,(0,1,2)); tema('caj',t0+.1,.30,50); tema('caj',S('B45')+.1,.24,46,0); [n('cel',D-.95+.16*k,x,1.4,42) for k,x in enumerate(('G5','C6','E6'))]
exec(tail)
