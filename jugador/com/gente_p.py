from plano import *
VERDE,VERDEs='#4f6b3a','#33492a'
def salto(k,**kw):
    """k 0..1: despega, se estira, manotea"""
    d=Dib(); inc=22-34*k; a=math.radians(inc); u=np.array((math.sin(a),math.cos(a))); v=np.array((u[1],-u[0])); H=np.array((0,.92)); C=H+u*.5; w=math.sin(k*22)
    def arm(ang,ade,e=1.): c=C-u*.03+.27*np.array((math.cos(math.radians(ang)),math.sin(math.radians(ang)))); m=c+.26*np.array((math.cos(math.radians(ang+14)),math.sin(math.radians(ang+14)))); brazo(d,tuple(C-u*.03),tuple(c),tuple(m),ade)
    arm(30+22*k+7*w,False)
    kn=H+.44*np.array((-.55-.2*k,-.80)); f=kn+.42*np.array((-.86,-.30+.25*w*k)); pierna(d,tuple(H),tuple(kn),(f[0],f[1]-.1),False,punta=-70)
    q=C-u*.21-v*.20; d.f(A.translate(A.rotate(blob([(-.13,-.20),(.13,-.20),(.14,.18),(.0,.24),(-.15,.16)]),-inc),*q),MOCH,som=MOCHs,d=-.05)
    kn=H+.44*np.array((.93-.35*k,-.30-.3*k)); f=kn+.42*np.array((.35-.3*w*k,-.93)); pierna(d,tuple(H),tuple(kn),(f[0],f[1]-.1),True,punta=10)
    d.f(A.rotate(A.translate(blob([(-.15,-.04),(-.17,.25),(-.13,.50),(.0,.54),(.13,.49),(.16,.25),(.15,-.04),(.0,-.08)]),*H),-inc,origin=tuple(H)),ROJO,som=ROJOs,d=-.06)
    d.l([tuple(H+u*.44+v*.10),tuple(H+u*.25+v*.02),tuple(H+u*.10-v*.12)],.018,'#7d5f22')
    hc=C+u*.25+v*.03; d.mete(cabeza(yaw=.85,**kw).mueve(lambda g:A.translate(A.rotate(g,-inc*.4,origin=(0,0)),*hc))); arm(-6+20*k-7*w,True); return d
def colgado(m,g=0,t=0,**kw):
    """Mateo colgado de la mano derecha en m; g = balanceo en grados"""
    d=Dib(); C=np.array((.02,-.62)); H=C+np.array((-.03,-.50)); w=math.sin(t*9)
    c=C+np.array((-.36,.02+.05*w)); brazo(d,(C[0]-.12,C[1]+.02),tuple(c),(c[0]-.10,c[1]-.24+.05*w),False)
    kn=H+np.array((.17+.05*w,-.38)); pierna(d,tuple(H+np.array((.05,0))),tuple(kn),(kn[0]-.22-.1*w,kn[1]-.45),False,punta=-35)
    d.f(A.translate(A.rotate(blob([(-.13,-.20),(.13,-.20),(.14,.18),(.0,.24),(-.15,.16)]),4),C[0]-.17,C[1]-.24),MOCH,som=MOCHs,d=-.05)
    kn=H+np.array((-.12-.06*w,-.41)); pierna(d,tuple(H-np.array((.05,0))),tuple(kn),(kn[0]-.08+.12*w,kn[1]-.50),True,punta=-25)
    d.f(A.translate(blob([(-.15,-.04),(-.18,.25),(-.15,.47),(.0,.52),(.15,.50),(.16,.25),(.15,-.04),(.0,-.08)]),*H),ROJO,som=ROJOs,d=-.06); d.l([(C[0]+.05,C[1]-.02),(H[0]+.03,H[1]+.25),(H[0]-.06,H[1]+.02)],.018,'#7d5f22')
    d.f(tubo([(C[0]+.10,C[1]-.02),(.09,-.33),(.012,-.07)],.070,.050),ROJO,som=ROJOs); d.f(elip(0,-.01,.052,.06),PIEL,som=PIELs,d=.02)
    d.mete(cabeza(yaw=.45,**kw).mueve(lambda q:A.translate(A.rotate(q,14,origin=(0,0)),C[0]-.13,C[1]+.21)))
    return d.mueve(lambda q:A.translate(A.rotate(q,g,origin=(0,0)),*m))
def viejo_orilla(m,t=0,alza=0,mira=-1,brillo=1.,yaw=-.75,resp=0):
    """de rodillas en la orilla (x=0), agarra hacia abajo a la izquierda en m; alza 0..1 sube el machete"""
    d=Dib(); r=.012*math.sin(t*5); Hh=np.array((.62,.42)); S1=np.array((.24,.80+r)); 
    # brazo del machete, detrás
    a=math.radians(-35+80*alza); sh=S1+np.array((.12,-.02)); c=sh+.30*np.array((math.cos(a),math.sin(a))); an=math.radians(20+75*alza); mm=c+.27*np.array((math.cos(an),math.sin(an))); dd=machete(tuple(mm),62+58*alza,.80); d.mete(dd); d.f(elip(mm[0],mm[1],.058,.058),'#a8704a',som='#7d4f31',d=.02); d.f(tubo([tuple(sh),tuple(c),tuple(mm-(mm-c)*.18)],.085,.062),VERDEs,som='#22331c')
    # piernas de rodillas
    d.f(tubo([(.66,.40),(.46,.10),(.92,.075)],.105,.075),'#3a3230',som='#28211f'); d.f(blob([(.86,.0),(1.10,-.0),(1.13,.12),(.98,.16),(.86,.14)]),'#2a1c16')
    # poncho
    d.f(blob([(.08,.62),(.10,.86+r),(.26,.97+r),(.46,.90+r),(.70,.66),(.88,.30),(.80,.17),(.62,.24),(.50,.14),(.36,.26),(.24,.20),(.14,.36)]),VERDE,som=VERDEs,d=.10)
    d.l([(.17,.38),(.34,.42),(.50,.33),(.66,.41),(.83,.33)],.020,'#c9a14a'); d.l([(.13,.46),(.32,.50),(.50,.41),(.68,.49),(.80,.42)],.012,'#a33a2c')
    d.mete(cabeza_viejo(yaw=yaw,brillo=brillo,mira=mira).mueve(lambda q:A.translate(A.rotate(q,9,origin=(0,0)),.10,1.10+r)))
    s=np.array((.17,.74+r)); co=(s+np.array(m))/2+np.array((.07,.03)); d.f(tubo([tuple(s),tuple(co),(m[0]+.02,m[1]+.07)],.095,.062),VERDE,som=VERDEs)
    d.f(elip(m[0]+.005,m[1]-.02,.066,.052,-25),'#a8704a',som='#7d4f31',d=.02); [d.f(elip(m[0]-.042+.026*k,m[1]-.045-.004*k,.016,.034,-15),'#a8704a',.010) for k in range(4)]
    return d
def mezcla(a,b,k): a,b=lin(a),lin(b); return [x+(y-x)*k for x,y in zip(a,b)]
def bestia(t,ab,f=0,lej=0.,boca=0.):
    """la cosa de atrás. ab(i): qué tan abierto está el ojo i; f relámpago; lej = niebla"""
    neg=mezcla('#05060b','#2f4a72',lej); bor=mezcla('#16223c' if lej else '#2c4270','#d6e6ff',f); bor=[x*(1-lej*.5)+y*lej*.5 for x,y in zip(bor,lin('#4a6794'))]; g=np.random.default_rng(12); d=Dib(.0); R=1+.018*math.sin(t*3.1)
    def pelos(P,amp,n=9):
        Q=curva(P,n); o=[]; m=len(Q); ce=np.mean(Q,0); 
        for i,q in enumerate(Q): v=q-ce; v=v/np.hypot(*v); o.append(tuple(q+v*(amp*(i%2)*(.6+.8*g.random())+.05*math.sin(t*4+i*1.7))))
        return Polygon(o).buffer(0)
    def par(G,w=.085): d.f(G.buffer(w),bor,0); d.f(G,neg,0)
    def brz(P,r0,r1,dedos=5):
        G=tubo(P,r0,r1); x,y=P[-1]
        for k in range(dedos): a=math.radians(-160+140*k/(dedos-1)); L=1.25+.2*math.sin(k*2); G=G.union(tubo([(x,y),(x+.62*math.cos(a)*L,y+.42),(x+1.05*math.cos(a)*L,y-.30-.35*abs(math.sin(a)))],.17,.035))
        par(G)
    w=.10*math.sin(t*2.3)
    brz([(-2.2,6.2),(-6.2,7.6+w),(-6.6,.75)],.62,.36); brz([(2.2,6.2),(6.0,8.0-w),(6.9,.75)],.62,.36)
    par(pelos([(-3.1*R,.05),(-3.5*R,3.2),(-2.9*R,6.6),(-1.9,9.2*R),(-.3,10.6*R),(1.5,9.8*R),(2.8*R,7.2),(3.5*R,3.6),(3.0*R,.05)],.42))
    brz([(-1.6,5.2),(-4.6,4.6-w),(-3.7,.7)],.50,.30); brz([(1.7,5.0),(4.7,4.9+w),(3.6,.7)],.50,.30)
    OJ=[(0,7.9,.62),(-1.15,7.1,.46),(1.2,7.25,.50),(-.35,9.25,.33),(.75,9.0,.28),(-1.9,5.7,.40),(1.95,5.8,.36),(.15,6.2,.52),(-.75,4.9,.36),(1.05,4.6,.42),(-2.1,4.0,.30),(2.2,3.9,.30),(-.1,3.4,.38),(-1.2,2.5,.28),(1.35,2.4,.31),(.2,1.6,.25),(-1.25,8.35,.24),(1.7,8.3,.22)]
    for i,(x,y,r) in enumerate(OJ):
        k=ab(i)
        if k>.02: e=elip(x,y,r*1.12,r*.72*k,(-14 if x<0 else 14)*min(1,abs(x))); d.f(e.buffer(.05),'#7a2a08',0); d.f(e,'#ffd24a',0); d.f(elip(x,y,r*.72,r*.5*k).intersection(e),'#fff3b8',0); d.f(elip(x,y,r*.15,r*.60).intersection(e),'#0a0508',0)
    if boca>.02:
        wb,hb=2.15+.25*boca,1.75*boca; B=blob([(-wb,3.3),(-wb*.55,3.3+hb*.75),(0,3.3+hb*.9),(wb*.55,3.3+hb*.75),(wb,3.3),(wb*.6,3.3-hb*.95),(0,3.3-hb*1.25),(-wb*.6,3.3-hb*.95)]); d.f(B.buffer(.10),bor,0); d.f(B,'#3d0710',0); d.f(A.scale(B,.6,.55),'#120206',0)
        for k in range(11):
            x=-wb*.86+wb*1.72*k/10; e=1-(x/wb)**2*.75; h=(.75+.25*(k%2))*e*min(1,boca*1.6)*.95
            for sg,yy in((1,3.3+hb*.86*(1-(x/wb)**2)),(-1,3.3-hb*1.12*(1-(x/wb)**2))): d.f(Polygon([(x-.17,yy+.05*sg),(x+.17,yy+.05*sg),(x+.03,yy-sg*h)]).intersection(B.buffer(.05)),'#efe7cf',0)
    return d
