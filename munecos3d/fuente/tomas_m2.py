"""M22 a M40"""
from tomas_m1 import *
# ------------------------------------------------ lo que es
def mano_tela(p,s,esc=1.):
    """manopla de tela con su costura, para el plano de cerca: dedos hacia -Y local, palma abajo"""
    g=vac('ManT',(0,0,0),p); g.scale=(esc,)*3; te=tela_m('#e9c79c',esc=95.); superel('MtP',(0,-.02,0),(.115,.135,.062),te,g,2.5,nu=40,nv=24); esfera('MtD',(-s*.115,-.02,.0),(.042,.080,.044),te,g,(0,0,-s*R(28)),nu=24,nv=16); tubo('MtM',[(0,.09,0),(0,.20,.005),(0,.32,.01)],[.072,.070,.072],te,g,nr=12,nu=22)
    Q=[(s*.095*cs(a)*1.0,-.02-.128*sn(a),.036) for a in np.linspace(R(-12),R(192),11)]; Q=[V(q) for q in Q]; tubo('MtC',Q,.0032,HIL('#7a5a3a'),g,nr=30,nu=6); puntadas(Q,11,.0048,g,'#8c2f26',.015,(0,0,1)); W=[(.073*cs(a),.115,.004+.073*sn(a)) for a in np.linspace(R(8),R(172),9)]; puntadas([V(q) for q in W],8,.0050,g,'#8c2f26',.017,lambda q:(q.x,0,q.z)); return g
@toma('M22')
def _(d):
    cuadro(hojas=200,cedros=60); sh=pinta('Short','#3f5276',.9,.12,4,.4); han=pinta('Han#e8a92e','#e8a92e',.9,.10,5,.45); c=carretilla(None,(0,0,0)); c.o.scale=(1.55,)*3; [tubo('Pier_',[(s*.17,.42,.76),(s*.18,.05,.80),(s*.18,-.40,.62)],[.155,.150,.135],sh,None,nr=16,nu=24) for s in(-1,1)]; bu=pinta('Buf#c8322a','#c8322a',.95,.12,9,.6); T=Tubo('BufP',bu,None,14,14,aplasta=.42); K=Cam(); llave((0,-.1,.9),75,'#ffe2bc',(-1.,-1.,1.6),.9); M=[mano_tela(None,s,1.05) for s in(-1,1)]; S_=[Tubo('ManG',han,None,8,24) for _ in(0,1)]; f=voz('M22')[-1]; hv=poly('HojV',[(0,.045),(.016,.016),(.044,.014),(.02,-.006),(.026,-.036),(0,-.02),(-.026,-.036),(-.02,-.006),(-.044,.014),(-.016,.016)],.0025,mat('HojV0','#d9482b',.6),b=0); hv.scale=(1.6,)*3
    def an(t):
        u=ss(.12,.75,t)   # el viento corre la manga y se ven las manos
        for g,s,m in zip(M,(-1,1),S_):
            x=s*.185; g.location=(x,-.10,1.015); g.rotation_euler=(R(-6),0,R(s*10)); m.pon([(x+s*.10,.62,1.13),(x+s*.045,.36,1.05),(x+s*.02,.18+.05*u-.20*(1-u),1.025),(x+s*.01,.06+.08*u-.32*(1-u),1.02)],[.135,.128,.125,.120])
        T.pon([(.0,.60,1.24),(.01+.02*sn(t*3),.42,1.21+.02*sn(t*4)),(.03+.04*sn(t*3+1),.26,1.185),(.05+.05*sn(t*3+2),.13,1.20+.02*sn(t*5))],[.055,.06,.062,.06]); q=ss(.4,1.7,t); hv.location=V((.55,-.75,1.75)).lerp(V((.02,-.42,1.005)),q)+V((.10*sn(t*4)*(1-q),0,0)); hv.rotation_euler=(R(10)+2*(1-q),1.6*(1-q),t*(1-q)*2); K.va(t/d,((.0,.34,1.95),(0,-.10,1.0),30),((.0,.20,1.66),(0,-.11,1.0),32),(0,-.12,1.05),3.6,t=t,mano=.003); return .1
    return an
@toma('M23')
def _(d):
    cuadro(hojas=200,cedros=110); E=Empuje(None,tela=True); h=E.h; h.boc(-.15); h.cejas(.6,-.8); K=Cam(); llave((0,-.1,1.2),110,'#ffe2bc',(-1.2,-2.0,.8),1.)
    def an(t): UP(); P=h.cab.matrix_world@V((0,-.30,.30)); K.va(t/d,(P+V((.10,-1.55,.02)),P+V((0,0,-.02)),42),(P+V((.02,-1.02,.0)),P,44),P,3.2,t=t,mano=.002); return .1
    return an
def zapatitos(x,y,z,rz=0):
    g=vac('Zapi',(x,y,z)); g.rotation_euler[2]=R(rz); B=pinta('BotZ','#c8322a',.45,.12)
    for s in(-1,1): superel('Zp',(s*.09,0,.055),(.072,.115,.060),B,g,2.6,nu=26,nv=16); toro('ZpA',(s*.09,.035,.105),.045,.012,pinta('BotO','#5a1a16',.6),g,nu=22,nv=8)
    return g
@toma('M24')
def _(d):
    corredor(noche=True,luz=.55); a=abuela(); [o.data.materials.__setitem__(0,pinta('PeloJ','#6d6462',.6,.2,5,.5)) for o in a.cab.children if o.type=='MESH' and o.data.materials and o.data.materials[0]==a.Pe]; h=haru(True); zapatitos(-1.02,-.38,.45,14); costurero(-1.50,-.05); la=farolito_m(1.10,-.20,.45); K=Cam(); ag=aguja(); hi=Tubo('HilA',HIL('#c8322a'),None,18,6); llave((.3,-.4,1.4),95,'#ffc98a',(1.9,-2.2,.7),1.2); llave((0,-.6,1.5),26,'#8fa8e8',(-2.6,-2.4,1.6),1.8)
    def an(t):
        a.root.location=(-.30,-.34,0); sienta(a,.45,0.,.13,.38); a.root.location[:2]=(-.38,-.36); a.root.rotation_euler=(0,0,R(26)); vida(a,t,.7); a.cab.rotation_euler=(R(14),0,R(16)); a.mira(.4,-.5); a.boc(.1); a.cejas(.6,-1.1); a.parp(.35); h.root.location=(.50,-.36,0); sienta(h,.45,0.,.12,.38); h.root.location[1]=-.34; h.root.rotation_euler[2]=R(-8); manos_h(h); UP(); C=h.tor.matrix_world@V((-.262,-.10,.20)); u=.5-.5*cs(t*3.6); P=C+V((-.17-.10*u,-.17-.10*u,.05+.12*u)); a_mano(a,1,P+V((-.04,-.01,-.03)),(.2,-.3,-1.)); a.mano(-1,(-.22,-.40,.10),(-1,.1,-.5)); ag.location=P+V((.03,.0,.02)); ag.rotation_euler=(C-P).to_track_quat('Z','Y').to_euler(); hi.pon([P+V((.02,0,0)),P.lerp(C,.5)+V((0,-.03,-.04*(1-u))),C],[.0045]*3); la.data.energy=26*(1+.06*sn(t*11)+.04*sn(t*23))
        K.va(t/d,((-.42,-3.9,1.45),(-.32,-.2,1.12),33),((.02,-3.1,1.45),(-.02,-.2,1.22),35),(0,-.5,1.3),3.6,t=t,mano=.004); return .75
    return an
def farolito_m(x,y,z):
    g=vac('Faro_',(x,y,z)); L=Lote(); [L.caja((a*.13,b*.13,.21),(.022,.022,.42)) for a in(-1,1) for b in(-1,1)]; [L.caja((0,0,q),(.29,.29,.025)) for q in(.02,.41)]; L.sale('FaM',mad_m('#3a2a20'),.004).parent=g; caja('FaP',(0,0,.215),(.245,.245,.36),mat('PapF','#ffca7e',.8,em=2.6),g,.004); return punto((x,y-.05,z+.30),26,'#ffb35e',.16)
# ------------------------------------------------ sobra uno
@toma('M25')
def _(d):
    cuadro(); E=Empuje(None,tela=True,x=.55,y=-.35,rz=-6); g=goro(); li,la=libreta(),lapiz(); bus(-.05,8.2); K=Cam(); luz_calle((0,-.2,1.2),200); f=voz('M25')[-1]
    def an(t):
        v=hb('M25',t,'goro'); pon(g,-.42,-.20,0,14,(2+4*sn(t*7)*v,0,14+6*sn(t*2)),(.45,-.3),(-.2,.9),(-.4,.95*v,.080)); vida(g,t,.4); con_libreta(g,li,la,t,1. if t>f[1] else .3); tieso(E.h,t); K.va(t/d,((.12,-4.0,1.45),(.08,.0,1.16),33),((.08,-3.6,1.42),(.10,.0,1.16),34),(0,-.3,1.2),2.8,t=t,mano=.004); return .1
    return an
def reloj(g):
    """reloj en la muñeca izquierda de él (s=1)"""
    q=vac('Reloj',(0,0,0)); toro('ReC',(0,0,0),.074,.013,pinta('RelC','#4a2f20',.5),q,nu=26,nv=8); cil('ReE',(0,-.080,0),.042,.018,mat('Laton','#d9a441',.3,metal=.9),q,rot=(R(90),0,0),nu=26); cil('ReF',(0,-.091,0),.035,.004,mat('LbW','#f6f1e4',.5),q,rot=(R(90),0,0),nu=26); [caja('ReM',(a*.4,-.095,b*.4+.0),(.005 if b else .022,.002,.026 if b else .005),mat('LbN','#222',.6),q,0) for a,b in((0,.03),(.026,0))]; return q
@toma('M26')
def _(d):
    cuadro(1.,hojas=420); B=bus(0,4.6); m=hombre(); ma=maleta(None,(-.98,.62,.225)); re=reloj(m); K=Cam(); luz_calle((-.2,.4,1.3),190,'#ffcf96'); T0=voz('M26')[0][1]+.55 if False else .7
    def an(t):
        u=ss(.25,.60,t); w=ss(d-.75,d-.35,t); pon(m,-.28,.45,0,6,(12*u-10*w,0,-8+18*u-34*w),(.35*u-.6*w,-.7*u*(1-w)),(.1+.6*u,-.9*u),(.2-.8*u,0)); vida(m,t); m.mano(-1,(-.38,-.04,.03)); m.mano(1,V((.38,-.04,.03)).lerp(V((.13,-.40,.36)),u),(1,-.1,-.5)); UP(); _,tb,h,pu=[q for q in m.br if q[0]==1][0]; co=np.array([q.co for q in tb.o.data.vertices])[:16*15].reshape(16,15,3)[:,:-1].mean(1); p,q=V(co[-3]),V(co[-1]); D_=(q-p).normalized(); X=(V((0,-1,.35))-D_*V((0,-1,.35)).dot(D_)).normalized(); M=Matrix((D_.cross(-X) if False else (-X).cross(D_),-X,D_)).transposed().to_4x4(); M.translation=q-D_*.012; re.matrix_world=m.tor.matrix_world@M
        K.va(t/d,((.40,-3.7,1.55),(.02,1.,1.30),32),((.30,-3.25,1.55),(.0,1.,1.34),33),(-.2,.3,1.5),4.,t=t,mano=.004); return .1
    return an
@toma('M27')
def _(d):
    cuadro(1.,hojas=200); a=abuela(); K=Cam(); llave((0,-.1,1.3),120,'#ffcf96',(-1.4,-2.2,.9),1.1)
    def an(t):
        u=ss(.5*d,.5*d+.35,t); pon(a,0,0,0,4,(2+6*u,0,-6+4*u),(-.3+.3*u,.2-.7*u),(.7,-1.1),(.9-.35*u,0,.075)); vida(a,t); a.parp(.18+.35*u); [a.mano(s,(s*(.075+.008*sn(t*9)),-.43,.10+.01*sn(t*7+s)),(s,.0,-.6)) for s in(-1,1)]; K.va(t/d,((.08,-2.7,1.52),(0,0,1.22),36),((.04,-2.2,1.52),(0,0,1.28),37),(0,-.3,1.4),3.2,t=t,mano=.003); return .1
    return an
@toma('M28')
def _(d):
    cuadro(1.,hojas=300); E=Empuje(None,tela=True,x=.22,y=0.,rz=16); h=E.h; a=abuela(); K=Cam(); luz_calle((0,-.1,1.2),190,'#ffcf96'); T0=palabra('M28','crujió'); 
    def an(t):
        b=pul(t,T0,T0+.45,.10); w=ss(.05,.45,t); a.root.location=(-.69-.10*(1-w),-.10,0); a.root.rotation_euler=(0,0,R(50)); a.tor.rotation_euler=(R(6*w),0,0); a.cab.rotation_euler=(R(6),R(6),R(-20)); vida(a,t); a.parp(1); a.boc(.3,0,.075); a.cejas(.6,-1.1); tieso(h,t,0,-1.5*b); UP(); M=h.tor.matrix_world; a_mano(a,1,(M@V((-.05,-.58,.34))).lerp(M@V((-.06,-.545+.014*b,.38)),w),(-.4,-1.,.5)); a_mano(a,-1,(M@V((-.40,.34,.22))).lerp(M@V((-.10,.325,.22)),w),(.0,1.,-.3)); K.va(t/d,((.12,-3.4,1.45),(-.20,0,1.14),34),((.16,-2.85,1.42),(-.17,0,1.12),35),(.1,-.3,1.1),3.4,t=t,mano=.003); return .1
    return an
@toma('M29')
def _(d):
    cuadro(1.,hojas=200,cedros=110); E=Empuje(None,tela=True); h=E.h; h.boc(-.05); h.cejas(.8,-.5); K=Cam(); llave((0,-.1,1.2),70,'#ffcf96',(-1.,-1.8,.6),.8); u0=voz('M29')[-1][1]
    def an(t): UP(); P=h.cab.matrix_world@V((0,-.31,.35)); h.cejas(.3+.7*ss(u0-.4,u0,t),-.5); K.va(t/d,(P+V((.03,-.80,.0)),P+V((0,0,-.02)),40),(P+V((.0,-.58,.0)),P,41),P,3.2); return .1
    return an
@toma('M30')
def _(d):
    cuadro(1.,hojas=420); E=Empuje(None,tela=True,x=-.42,y=-.7,rz=6); h=E.h; B=bus(.1,5.6); muestra(B.puerta,False); m=hombre(); ma=maleta(); a=abuela(); K=Cam(); luz_calle((-.4,-.6,1.),130,'#ffcf96'); luz_calle((.9,3.4,1.3),170,'#ffcf96')
    def an(t):
        u=min(1,t/(d+.3)); x,y=1.02+.80*u,2.7+2.0*u; m.root.location=(x,y,0); m.root.rotation_euler[2]=math.atan2(.80,-2.0); camina(m,t,2.4,.18,.09,manos=False,inc=4); m.mano(-1,(-.38,.06*sn(t*7.5),.02)); m.mano(1,(.40,.0,-.10)); m.cab.rotation_euler=(R(12),0,0); UP(); H=m.tor.matrix_world@V((.40,.0,-.16)); ma.location=H-V((0,0,.33)); ma.rotation_euler[2]=m.root.rotation_euler[2]; pon(a,-1.25,3.1,0,-150,(6,0,0)); vida(a,t); a.mano(1,(.42,-.16,.62+.02*sn(t*9)),(1,.2,-.4)); a.mano(-1,(-.36,-.12,.05)); tieso(h,t)
        K.va(t/d,((.22,-3.95,1.22),(.04,1.6,1.12),32),((.06,-3.5,1.14),(-.02,1.6,1.08),33),(-.42,-.8,1.05),2.4,t=t,mano=.004); return .1
    return an
class Caida:
    """la carretilla se ladea hacia +X sobre su rueda y pata, y él cae con ella, tieso"""
    def __init__(s,x=-.35,y=-.4,rz=6,abierto=False):
        s.E=Empuje(None,tela=True,x=x,y=y,rz=rz); s.p=vac('Piv',(.30,0,0),s.E.o); s.E.c.o.parent=s.p; s.E.c.o.location=(-.30,0,0); s.h=s.E.h
    def an(s,q,g=9.8):
        """q: segundos desde que empieza a irse de lado"""
        a=0. if q<=0 else min(88.,3.2*(math.exp(q*4.1)-1)); s.a=a; s.p.rotation_euler=(0,R(a),0); return a
def tcaida(): return math.log(88/3.2+1)/4.1
@toma('M31')
def _(d):
    cuadro(1.,hojas=420); C=Caida(-.62,-.2,8); h=C.h; K=Cam(); luz_calle((-.2,-.2,1.),190,'#ffcf96'); bus(.6,6.6); f=voz('M31')[-1][1]; T0=f+.12; T1=T0+tcaida(); P=bocanada((.55,-.35,.10),[T1],12,'#e2d2ae',.14,3,.8,.3); hv=hojas_vuelan(8); hs=[poly('HojV',[(0,.045),(.016,.016),(.044,.014),(.02,-.006),(.026,-.036),(0,-.02),(-.026,-.036),(-.02,-.006),(-.044,.014),(-.016,.016)],.0025,mat('HojV%d'%(i%3),['#d9482b','#f0a23a','#e2702e'][i%3],.6),b=0) for i in range(12)]; r=random.Random(3); vh=[(r.uniform(-1,1),r.uniform(-1,.6),r.uniform(1.2,2.4),r.uniform(0,6)) for _ in hs]
    def an(t):
        q=t-T0; C.an(q); tr=.7*sn(t*46)*ss(.15,f,t)*(q<0); C.p.rotation_euler[1]+=R(tr); hv(t); P(t); w=t-T1
        for o,(a,b,c,e) in zip(hs,vh): o.location=(.55+a*.9*w,-.35+b*.7*w,max(.01,c*w-2.4*w*w)) if w>0 else (0,0,-9); o.rotation_euler=(e+w*5,e+w*4,w*3)
        k=.03*math.exp(-max(0,w)*7)*sn(w*48)*(w>0); u=ss(T0+.1,T1,t); K.va(t/d,((.12,-3.75,1.05),(-.42,-.2,.98),32),((.16,-3.65,1.0),(-.22,-.2,.86),32),(-.3,-.5,.9),4.,t=t,mano=.003); K.o.location[2]+=k; K.o.rotation_euler[0]-=R(9)*u; K.o.rotation_euler[2]-=R(9)*u; return .1
    return an
# ------------------------------------------------ las cartas
def acostado(x,y,rz=0,abre=1.):
    """Haru de espaldas en la calle, con la panza descosida: cabeza hacia +Y"""
    h=haru(True); E_=vac('Aco',(x,y,.255)); E_.rotation_euler=(R(-90),0,R(rz)); h.root.parent=E_; h.root.location=(0,0,-.62); manos_h(h,(-.40,-.02,.10),(.40,-.02,.10)); h.pie(-1,(-.14,-.02,.02)); h.pie(1,(.15,-.02,.02)); bo=vac('Boca_',(0,-.232,.10),h.tor)
    esfera('BoF',(0,0,0),(.085,.020,.150),mat('BoN','#3a1712',1.),bo,nu=24,nv=14); te=pinta('Forro','#c8973a',.9,.1,5,.5); [tubo('BoL',[(s*.006,-.012,.17),(s*.085,-.030,.08),(s*.098,-.034,.0),(s*.085,-.030,-.08),(s*.006,-.012,-.17)],[.012,.024,.027,.024,.012],te,bo,nr=20,nu=10) for s in(-1,1)]; [tubo('BoH',[(s*.09,-.045,z),(s*.12,-.10,z+.03),(s*.10,-.13,z-.02)],.0045,HIL('#c8322a'),bo,nr=8,nu=5) for s in(-1,1) for z in(-.09,.0,.09)]; [sobre(bo,(.012*i-.02,-.05-.012*i,.03-.03*i),(R(70+6*i),R(8*i-12),R(20*i-26)),.62,sem=i) for i in range(3)]; return h,bo,E_
def carta_vuelo(C0,n=34,sem=4,rx=(-1.5,1.5),ry=(-2.3,.5),t0=0.,dt=.75,cara=.5):
    """cartas que salen de C0 y caen al suelo; an(t)"""
    r=random.Random(sem); L=[]
    for i in range(n):
        o=(sobre_f if r.random()<cara else sobre)(None,(0,0,-9),e=r.uniform(.92,1.1),sem=i); o.rotation_mode='QUATERNION'
        for _ in range(60):
            x,y=r.uniform(*rx),r.uniform(*ry)
            if all(math.hypot(x-q[1],y-q[2])>.27 for q in L) and math.hypot((x-C0[0])*1.25,(y-C0[1]-.12)*.72)>.66 and not(y>C0[1]+.05 and abs(x-C0[0])<.62): break
        L.append((o,x,y,t0+dt*(i/n)**1.2,r.uniform(.75,1.15),r.uniform(1.,1.7),r.uniform(0,360),[r.uniform(-1,1) for _ in range(3)],.008+.0009*i))
    def an(t):
        for o,x,y,a,T,h,rz,ej,z in L:
            u=(t-a)/T
            if u<=0: o.location=(0,0,-9); continue
            u=min(1,u); k=1-(1-u)**1.6; p=V(C0).lerp(V((x,y,z)),k); p.z=C0[2]*(1-u)+z*u+h*4*u*(1-u)*(1-.25*u); p.x+=.10*sn(u*9+rz)*(1-u); o.location=p; q=Quaternion(V((0,0,1)),R(rz)); w=(1-u); o.rotation_quaternion=q@Quaternion(V(ej).normalized(),w*7.5*(.6+.4*u)) if u<1 else q
    return an
@toma('M32')
def _(d):
    cuadro(1.,hojas=300,parada_=True); h,bo,_e=acostado(0,-.15,8); c=carretilla(None,(-1.22,.22,.30)); c.o.rotation_euler=(0,R(-92),R(30)); K=Cam(); luz_calle((0,-.4,.6),210,'#ffcf96'); UP(); C0=tuple(bo.matrix_world.translation+V((0,0,.03))); cv=carta_vuelo(C0,36,4,(-1.5,1.5),(-2.0,1.3),.0,1.1)
    def an(t): cv(t+.10); k=.02*sn(t*40)*math.exp(-t*4); h.cab.rotation_euler=(R(8),0,0); K.va(t/d,((.30,-2.15,2.75),(.0,-.12,.40),31),((.24,-2.75,3.45),(.0,-.45,.25),31),C0,4.,t=t,mano=.004); K.o.location[2]+=k; return .1
    return an
def regadas(n=40,sem=6,rx=(-1.6,1.6),ry=(-1.8,1.6),libre=(),cara=.62,sep=.255):
    """cartas ya en el suelo, sin encimarse; libre: (x,y,radio) sin cartas"""
    r=random.Random(sem); P=[]; k=0
    while len(P)<n and k<9000:
        k+=1; x,y=r.uniform(*rx),r.uniform(*ry)
        if all(math.hypot(x-a,y-b)>sep for a,b in P) and all(math.hypot(x-a,y-b)>q for a,b,q in libre): (sobre_f if r.random()<cara else sobre)(None,(x,y,.008),(0,0,R(r.uniform(-60,60))),r.uniform(.95,1.08),sem=len(P)); P.append((x,y))
@toma('M33')
def _(d):
    cuadro(1.,hojas=160); regadas(56,3,(-1.2,1.2),(-1.7,1.5),((.05,1.02,.36),),.8); m=hombre(); m.root.location=(.05,1.15,0); K=Cam(); llave((0,.2,.2),130,'#ffcf96',(-1.6,-1.6,1.8),1.3)
    def an(t): u=t/d; vida(m,t); K.va(u,((-.25,-2.0,.50),(-.12,-1.0,.0),34),((.06,-.95,.42),(.05,.60,.10),34),(0,-1.1+1.5*u,.02),3.2,t=t,mano=.003); return .1
    return an
def hoja_carta(p=None):
    g=vac('Hojc',(0,0,0),p); caja('HcP',(0,0,0),(.26,.006,.34),pinta('PapC','#fbf4e2',.95,.04,6,.2),g,.001); return g
def arrodilla(g,x,y,rz,t=0):
    """una rodilla al suelo"""
    e=g.alto; g.root.location=(x,y,-.17*e); g.root.rotation_euler=(0,0,R(rz)); g.pie(1,(.15,-.20,.17)); g.pie(-1,(-.13,.30,.17),0,R(38)); g.tor.rotation_euler=(R(12),0,0)
@toma('M34')
def _(d):
    cuadro(1.,hojas=200); regadas(44,8,(-1.7,1.7),(-1.9,1.6),((.0,.42,.62),(0,-.05,.40)),.7); m=hombre(); arrodilla(m,0,.35,8); hc=hoja_carta(); K=Cam(); luz_calle((0,.1,1.),250,'#ffdcb4'); f2=voz('M34')[0]
    def an(t):
        vida(m,t,.3); u=ss(.25*d,.75*d,t); m.cab.rotation_euler=(R(20-5*u),0,R(4*sn(t*1.4))); m.mira(.3*sn(t*5),-.75); m.cejas(.5+.4*u,-1.1); m.boc(-.2-.4*u,.12*u,.06); UP(); T=m.tor.matrix_world; P=V((0,-.50,.30+.01*sn(t*2))); [m.mano(s,P+V((s*.165,.03,-.03)),(s,-.1,-.6)) for s in(-1,1)]; hc.matrix_world=T@Matrix.Translation(P)@Euler((R(-34),0,0)).to_matrix().to_4x4(); K.va(t/d,((.22,-3.3,1.30),(0,.2,.86),34),((.10,-2.5,1.24),(0,.2,.98),36),(0,0,1.05),3.4,t=t,mano=.003); return .1
    return an
@toma('M35')
def _(d):
    cuadro(1.,hojas=200); a=abuela(); K=Cam(); llave((0,-.1,1.3),130,'#ffcf96',(-1.4,-2.2,.9),1.1); f=voz('M35')[-1]
    def an(t):
        v=hb('M35',t,'abuela'); u=ss(f[1]+.05,f[1]+.35,t); pon(a,0,0,0,-6,(16-14*u,0,-10+8*u),(-.3,-.9+1.1*u),(.8,-1.3),(-.25+.6*u,.75*v,.058)); vida(a,t); a.parp(.30-.2*u); [a.mano(s,(s*(.075+.006*sn(t*8)),-.43,.10),(s,.0,-.6)) for s in(-1,1)]; K.va(t/d,((-.04,-2.5,1.40),(0,0,1.22),37),((-.02,-2.1,1.42),(0,0,1.26),38),(0,-.3,1.4),3.2,t=t,mano=.003); return .1
    return an
@toma('M36')
def _(d):
    cielo_m(1.); fondo_m(cedros=150); calle_m_(); parada(); letrero(1.72,-.75,-20); regadas(30,5,(-1.35,.9),(-.9,2.2),((-1.15,.85,.55),(-1.15,1.6,.45)),.6); B=bus(.35,2.); m=hombre(); a=abuela(); K=Cam(); llave((-1.4,.9,1.2),200,'#ffcf96',(-3.2,-1.2,1.6),1.6); T0=palabra('M36','fue')-.35
    abrazados(m,a,-1.62,.95,1.,-90)
    def an(t):
        q=max(0,t-T0); B.o.location[1]=.8-1.2*q*q*1.9; B.o.rotation_euler=(0,R(.5*sn(t*9)),0); vida(m,t); vida(a,t); m.parp(1); a.parp(1); K.va(t/d,((-6.4,.55,1.35),(0,1.05,1.18),33),((-5.9,.75,1.32),(0,1.05,1.18),33.5),(-1.6,.9,1.2),5,t=t,mano=.004); return .1
    return an
# ------------------------------------------------ y ahora
def parche(h):
    """parche rojo donde se descosió"""
    q=vac('Parc',(.115,-.262,.02),h.tor); q.rotation_euler=(R(4),0,R(24)); m=tela('ParT','puntos.png',(1.2,1.2)); caja('PaC',(0,0,0),(.13,.014,.13),m,q,.006,(0,R(8),0)); z=.062; Q=[V((-z,-.008,-z)),V((z,-.008,-z)),V((z,-.008,z)),V((-z,-.008,z)),V((-z,-.008,-z))]; puntadas(Q,14,.0038,q,'#f1e6cc',.011); return q
@toma('M37')
def _(d):
    calle(); m=hombre(); E=Empuje(m,tela=True,x=-.25,y=1.3); parche(E.h); a=abuela(); K=Cam(); hv=hojas_vuelan(16); k=luz_calle((0,0,1),200)
    def an(t):
        E.anda(t,1.0,2.6,10,7.); y=E.o.location[1]; vida(m,t,.5); m.boc(1.,.35+.2*sn(t*5),.08); m.cejas(.4,-.4); m.cab.rotation_euler=(R(-4),0,R(16)); a.root.location=(.92,y+.95,0); a.root.rotation_euler[2]=R(0); camina(a,t,3.0,.16,.08,manos=False,inc=2); a.cab.rotation_euler=(R(-4),0,R(-16)); vida(a,t,1.2); a.boc(1.2,.3,.08); a.cejas(.4,-.6); a.mano(1,(.42,-.10,.60+.05*sn(t*8)),(1,.2,-.4)); a.mano(-1,(-.38,-.10+.05*cs(t*9.4),.06)); tieso(E.h,t,.6*sn(t*16),.8*sn(t*8)); k.location=(-1.8,y-3.,3.1); hv(t); K.va(t/d,((1.35,-3.7,2.05),(.26,1.9,1.12),30),((1.15,-4.6,1.95),(.22,.7,1.08),30),(0,y,1.),4.5,t=t,mano=.008); return .1
    return an
@toma('M38')
def _(d):
    calle(jiz=False); g=goro(); li,la=libreta(),lapiz(); m=goro('GorMun'); disfraza(m); li2,la2=libreta(),lapiz(); pon(m,.60,.30,0,-6,(0,0,0)); con_libreta(m,li2,la2,0,0); K=Cam(); luz_calle((0,.1,1.2),210); f=voz('M38')
    def an(t):
        T=palabra('M38','suyo')+.1; u=ss(T,T+.22,t); w=ss(T+1.0,T+1.2,t); q=u*(1-w); pon(g,-.58,.30,0,6,(0,0,34*q),(.9*q,-.0),(-.2+.9*q,.9-.6*q),(-.6,0)); vida(g,t,.4,1); con_libreta(g,li,la,0,0); b=.6*pul(t,T+.35,T+.55,.08); g.cab.rotation_euler[0]=R(-4*b); K.va(t/d,((.02,-3.9,1.42),(0,.2,1.18),33),((.02,-3.45,1.42),(0,.2,1.20),34),(0,0,1.3),4.5,t=t,mano=.004); return .1
    return an
def disfraza(g):
    """el mismo don Goro, pero de tela y botones"""
    te=tela_m('#e6c49a')
    for o in [*g.cab.children,*g.tor.children]:
        if o.type=='MESH' and o.data.materials and o.data.materials[0]==g.P or o.name.startswith('Nar'): o.data.materials[0]=te
        elif o.type=='MESH' and o.name.startswith('Big'): o.data.materials[0]=mat('LanaB','#77706c',.98,bump=1.,bumpe=42,ruido=.35)
    for s,o,pu in g.ojos: [setattr(c,'hide_render',True) for c in o.children_recursive]; boton(g.cab,en_cara(g,s*.125,.345,.010),.052,'#2b2422',s*R(14),'#d9c9a6')
    g.boca.o.hide_render=True; g.bint.hide_render=True; P=[en_cara(g,x,.165-.03*((x/.085)**2-.5)*1.2,.002) for x in np.linspace(-.085,.085,7)]; tubo('BocM',P,.0055,HIL('#8c2f26'),g.cab,nr=18,nu=6); puntadas(P,5,.0042,g.cab,'#8c2f26',.013)
def clase2():
    aula(); caja('AuX',(0,0,-.12),(9,14,.05),mat('Negro','#1a120c',1.),None,0); P=[(x,y) for y in(-1.7,.25,2.2) for x in(-1.55,0,1.55)]; h=haru(True); m=hombre(); T=[None,4,None,7,3,0,5,2,6]
    for i,(x,y) in enumerate(P):
        if i==0: x+=.30
        if i==1: x+=.36
        if i==2: continue
        if i==0:
            pupitre(x,y-.10,0,False); cil('Banq',(x,y+.72,.18),.20,.36,mad_m('#b98a58',k=.5),None); sienta(m,.365,.012,.12,.30); m.root.location[:2]=(x,y+.66); continue
        pupi_(x,y)
        if i==1: en_pupitre(h,x,y); parche(h); hx=x; continue
        alumno(munequito(T[i],'ClaMun'),x,y)
    return h,m,hx
@toma('M39')
def _(d):
    h,m,hx=clase2(); K=Cam(); llave((-.3,-1.2,1.2),130,'#fff0d8',(-1.4,-2.8,1.4),1.6)
    def an(t):
        u=ss(.15,.45,t); m.root.rotation_euler[2]=R(4); m.cab.rotation_euler=(R(-6),0,R(6)); m.boc(1.1,.45,.08); m.cejas(.8,-.2); vida(m,t); m.mano(1,(.40,-.10,.86+.03*sn(t*15)) if False else V((.33,-.34,.16)).lerp(V((.46,-.06,.74+.025*sn(t*15))),u),(1,.3,-.2)); m.mano(-1,(-.22,-.40,.17),(-1,.1,-.3)); tieso(h,t); K.va(t/d,((-.22,-5.3,1.68),(-.46,-1.0,1.24),32),((-.20,-4.8,1.60),(-.44,-1.0,1.24),32),(-.3,-1.3,1.2),4.5,t=t,mano=.004); return .1
    return an
@toma('M40')
def _(d):
    h,m,hx=clase2(); K=Cam(); llave((hx,-1.2,1.2),95,'#fff0d8',(-1.2,-2.2,.9),1.1); T0=voz('M40')[-1][0]+.10
    def an(t):
        vida(m,t); m.root.rotation_euler[2]=R(4); m.boc(1.); m.cab.rotation_euler=(R(10),0,R(-10)); w=pul(t,T0,T0+.20,.07); s,o,pu=h.ojos[1]; h.parp(0); o.scale=(1+.15*w,1,1-.92*w); h.boc(.35+.75*ss(T0-.05,T0+.15,t),0,.075+.010*ss(T0,T0+.2,t)); h.cejas(.1+.5*w,-.2); P=V((hx,-1.5,1.12)); u=ss(0,.6,t); K.va(min(1,t/1.4),(P+V((.10,-2.05,.16)),P+V((0,0,-.02)),40),(P+V((.05,-1.75,.13)),P+V((0,0,-.10)),40),P,3.4,t=t,mano=.002); return .1
    return an
