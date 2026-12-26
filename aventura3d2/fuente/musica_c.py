"""Música original de La hora que nos falta (partitura propia, instrumentos de FluidR3)."""
s=open('musica.py').read(); exec(s[:s.index('# --- 1.')])
tail=s[s.index("m=MidiFile("):]
V=lambda i:[f for f in TI['frases'] if f[4]==i]; tr_=lambda i,a,b,no,v0,v1,p=.09:[n(i,a+p*k,x,p*1.3,v0+(v1-v0)*k*p/max(.1,b-a)) for k in range(int((b-a)/p)) for x in no.split()]
# motivo de las tres: La-Do-Mi que baja, siempre tres notas
def tres(i,t,p,o=0,v=58): mel(i,t,[(x[:-1]+str(int(x[-1])+o),1) for x in('E5','C5','A4')],p,v)
# 1. la nota: el motivo en la celesta y se corta
t0=S('A01'); vol('cue',t0,72); ac('cue',t0,'A2 E3 C4',F('A02')-.35,46); tres('cel',t0+.04,.30,1,62); mel('caj',t0+1.0,[('B5',1),('C6',1),('E5',2)],.24,50); n('tim',S('A02')+.02,'A1',.8,60); ac('piz',V('A02')[0][2]+.10,'A2 E3 A3',.2,66)
# 2. el pueblo: marimba y pizzicato que caminan
t0,t1=S('A03'),V('A04')[0][2]-.45; cs=['C','G','Am','F']; arpe('mar',t0,t1,cs,.150,62,0,(0,2,3,2,1,2)); col(t0,t1,cs,36); d=(t1-t0)/4; [n('piz',t0+k*d/2,BA[cs[k//2]] if k%2==0 else oct_(AC[cs[k//2]],-1).split()[2],.2,60) for k in range(8)]; mel('fla',t0,[('E5',1),('G5',1),('C6',2),('B5',1),('A5',1),('G5',2),('A5',1),('C6',1),('E6',2),('D6',2)],(t1-t0)/14,52)
t0=t1; ac('cue',t0,'F2 C3 A3 E4',S('A05')-t0+.1,40); ac('cue',S('A05'),'E2 B2 G#3 D4',F('A05')-S('A05')-.2,38); tres('caj',S('A05')+.25,.36,1,40)
# 3. el salto de una hora
t0=S('A06'); t=V('A06')[1][1]-.08; rampa('cue',t0,t,50,112); tr_('cue',t0+.1,t,'E4 G#4',30,66); ac('piz',t,'A2 E3 A3 C4',.2,78); n('tim',t,'A1',.7,74); tres('cel',t+.12,.15,1,56)
t0,t1=S('A07'),F('A08'); vol('cue',t0,82); col(t0,t1,['F','Dm','E'],42); mel('fag',t0+.05,[('A2',1),('C3',1),('F3',2),('D3',1),('F3',1),('A3',2),('G#3',4)],(t1-t0)/12.5,52)
# 4. pistas: de puntillas
t0,t1=S('A09'),F('A13'); p=.235; k=0; G_=['A2','E3','A2','E3','G2','D3','G2','D3','F2','C3','F2','C3','E2','B2','G#2','B2']
while t0+k*p<t1-.15: n('piz',t0+k*p,G_[k%16],p*.6,62); (n('mar',t0+k*p+p/2,('C5','A4','B4','G4','A4','F4','G#4','E4')[(k//2)%8],.12,46) if k%2 else 0); k+=1
mel('fag',t0+.1,[('A3',1),('C4',1),('E4',2),('D4',1),('B3',1),('G3',2)],p*1.05,50)
for i in('A10','A11'): ac('caj',S(i)+.03,'E5 A5 C6' if i=='A10' else 'F5 A5 D6',.5,54,.05)
mel('cor',V('A12')[0][2]-.35,[('E4',1),('Bb3',2)],.15,58); t=V('A13')[1][1]-.12; ac('cor',t,'A2 E3 C4',.18,70); ac('cor',t+.22,'G#2 D3 B3',.35,72)
t0=S('A14'); ac('cor',t0+.02,'D3 A3 F4',.22,74); n('tim',t0+.02,'D2',.6,84); mel('fag',t0+.35,[('D3',1),('A2',1)]*4,.24,58); ac('cor',V('A14')[0][2]+.06,'E3 G#3 D4',.3,66)
# 5. la noche y las notas
t0,t1=S('A15'),F('A18'); vol('cue',t0,66); cs=['Am','Dm','F','E','Am','F','E']; col(t0,t1,cs,38); arpe('arp',t0,t1,cs,.215,46,0,(0,1,2,3,2,1)); mel('cel',t0+.1,[('E6',2),('C6',1),('A5',3),('F6',2),('D6',1),('A5',3),('C6',2),('A5',1),('F5',3),('B5',3)],(t1-t0)/22,46); n('tim',S('A17'),'A1',.8,48); n('tim',S('A18'),'F1',.8,54)
t0,t1=S('A19'),F('A19'); t=V('A19')[0][2]-.05; vol('cue',t0,90); ac('cue',t0,'E2 B2 F3',t1-t0-.15,48); n('tim',t,'E1',1.2,78); tr_('vio',t+.1,t1-.2,'B3 C4',24,58)
# 6. las tres de la tarde
t0,t1=S('A20'),F('A20'); vol('cue',t0,70); ac('cue',t0,'A2 E3 A3',t1-t0,40); k=0
t0=S('A21'); t=V('A21')[0][2]; tr_('cue',t0,t+.25,'E4 F4',26,60); ac('piz',t+.30,'A2 E3',.2,66)
# 7. todo quieto: una sola nota alta y casi nada
t0,t1=S('A22'),F('A23'); vol('vio',t0,60); ac('vio',t0+.1,'E6',t1-t0+.6,22); n('cel',t0+.5,'E6',1.2,30); n('cel',S('A23')+.3,'F6',1.2,30)
t0,t1=S('A24'),F('A24'); rampa('cue',t0,t1,50,124); ac('cue',t0,'A1 E2 A2 F3',t1-t0,56); tr_('tim',t0+.3,t1,'A1',24,86)
# 8. la mano: ostinato grave
t0,t1=S('A25'),F('A29'); n('bat',t0+.05,49,2,64); n('tim',t0+.05,'A1',1.2,100); vol('cue',t0,112); vol('coro',t0,84); p=.170; k=0; cs=['Am','Am','F','F','Dm','Dm','E','E']; d=(t1-t0)/8
while t0+k*p<t1-.05:
    c=cs[min(7,int(k*p/d))]; b_=BA[c]; n('cue',t0+k*p,b_ if k%4 in(0,3) else oct_(b_,1),p*.8,70 if k%4==0 else 54); (n('tim',t0+k*p,b_,.3,74) if k%8==0 else 0); k+=1
[ac('coro',t0+q*d,AC[c],d,50) for q,c in enumerate(cs) if q%1==0]; mel('cor',t0+.4,[('A3',2),('C4',1),('E4',3),('F4',2),('E4',1),('C4',3),('D4',2),('F4',1),('A4',3),('G#4',4)],(t1-t0-.4)/22,70)
t=V('A30')[0][1]; ac('cor',t,'E3 B3 E4 G#4',.5,86); n('tim',t,'E2',1.2,100); n('bat',t,49,2,58)
t0=S('A31'); vol('cue',t0,56); ac('cue',t0,'A2 E3',F('A31')-t0,36); t=V('A32')[1][1]; ac('cue',S('A32'),'F2 C3 A3',t-S('A32'),40); rampa('cue',t,F('A32'),60,124); tr_('cue',t,F('A32'),'B3 E4 G#4',34,78); tr_('tim',t+.4,F('A32'),'E2',30,88)
# 9. la niña: se abre el cielo del cuarto (Do mayor)
t0,t1=S('A33'),F('A34'); n('bat',t0,49,3,52); vol('cue',t0,112); vol('coro',t0,108); ac('coro',t0,'C4 G4 C5 E5',1.3,62); col(t0,t1,['C','Em','F'],54); ac('arp',t0+.02,'C4 E4 G4 C5 E5 G5',1.4,58,.06); mel('cel',S('A34'),[('G5',1),('E6',2),('D6',1),('C6',1),('A5',3)],.24,54)
# 10. su historia: piano y cuerda tierna
t0,t1=S('A35'),F('A37'); cs=['Am','F','C','G']; vol('cue',t0,72); vol('coro',t0,50); col(t0,t1,cs,42); arpe('pia',t0,t1,cs,.235,46,0,(0,1,2,3,2,1)); mel('caj',t0+.2,[('E5',2),('A5',1),('C6',3),('A5',2),('F5',1),('A5',3),('G5',2),('E5',1),('G5',3),('B5',2),('A5',1),('G5',3)],(t1-t0)/25,48)
t0,t1=S('A38'),F('A40'); cs=['Am','F','C','G']; vol('cue',t0,92); col(t0,t1,cs,48); arpe('pia',t0,t1,cs,.20,50,0,(0,1,2,3)); mel('fla',t0+.05,[('C6',2),('B5',1),('A5',3),('A5',1),('G5',1),('F5',1),('A5',3),('G5',2),('C6',1),('E6',3),('D6',4)],(t1-t0)/22.5,56)
# 11. el dedo y la promesa: melodía completa
t0,t1=S('A41'),F('A42'); cs=['F','Dm','G']; vol('cue',t0,84); col(t0,t1,cs,46); arpe('mar',t0,t1,cs,.155,50,0,(0,2,1,3)); mel('cel',t0+.1,[('A5',1),('C6',1),('F6',2),('D6',1),('A5',1),('B5',2)],(t1-t0)/8.4,48)
t=V('A43')[1][1]; ac('cue',S('A43'),'C3 G3 C4',t-S('A43')+.1,38); [n('caj',t+.05+.09*k,x,1.2,60) for k,x in enumerate(('C5','E5','G5','C6'))]
t0,t1=t+.05,F('A44'); vol('cue',t0,112); vol('coro',t0,74); col(t0,t1,['C','F','G','C'],52); arpe('mar',t0+.3,t1-.3,['C','F','G','C'],.145,54,0,(0,2,1,3)); mel('fla',t0+.35,[('G5',1),('C6',2),('E6',1),('D6',1),('C6',1),('D6',2),('C6',3)],(t1-t0-.4)/11.2,60)
# 12. otra campana
t0=S('A45'); t=V('A45')[1][1]; vol('cue',t0,78); ac('cue',t0,'A2 E3 C4',V('A45')[0][2]-t0+.1,42); ac('cue',V('A45')[0][2]+.1,'F2 C3 B3',V('A45')[1][2]-V('A45')[0][2]-.05,40)
t0,t1=S('A46'),F('A47'); vol('cue',t0,50); ac('cue',t0,'E2 B2 F3',t1-t0+.3,42); rampa('cue',S('A47'),t1,50,90)
t0,t1=S('A48'),F('A48')-.12; rampa('cue',t0,t1,70,127); rampa('coro',t0,t1,50,127); ac('cue',t0,'A1 E2 A2 E3 F3',t1-t0,64); ac('coro',t0+.3,'A3 E4 F4 B4',t1-t0-.3,72); ac('cor',t0+.9,'A2 E3 F3',t1-t0-.9,78); tr_('tim',t0+.4,t1,'A1',34,112); n('bat',t0+.35,49,2,60)
# 13. la pregunta: solo la cajita, y queda sin resolver para volver al inicio
t0=S('A49'); vol('cue',t0,58); mel('caj',t0+.02,[('E6',1),('C6',1),('A5',2)],.22,46); v=V('A50'); ac('cue',S('A50'),'F2 C3 A3',v[1][1]-S('A50')+.05,38); mel('caj',S('A50')+.1,[('A5',1),('C6',1),('E6',2),('D6',1),('C6',1)],.27,46); ac('cue',v[1][1]+.05,'E2 B2 G#3',D-v[1][1]-.15,40); tres('cel',v[1][2]+.10,.30,1,60)
exec(tail)
