"""El que camina en círculos: Z15 a Z27"""
from tomas_z1 import *
def en_bote(b,g,y=1.10,z=.34):
    """de pie en la popa, entre los zapatos"""
    pass
@toma('Z15')
def _(d):
    DIAZ(.24,30,128); P_=Playa(fina=1.2); isla(-26); K=Cam(); b=bote_lleno((0,0,0)); e=el(); a=abril(); a.root.location=(-.62,-.9,zaf(-.62,-.9)); a.root.rotation_euler[2]=R(186); [setattr(o,'hide_render',True) for o in b.children if o.name.split('.')[0]=='ZapB' and .55<o.location.y<1.15]
    def an(t):
        P_.pon(t,-.03+vaiven(t,4,.03)); u=1-(1-min(1,t/(d*.92)))**2; y=9.2-4.7*u; x=.42; w=P_.alto(x,y,t); b.location=(x,y,w+.30+.025*sn(t*2.1)); b.rotation_euler=(R(2.5*sn(t*1.9)),R(3*sn(t*1.6+1)),R(-6)); bpy.context.view_layer.update(); q=b.matrix_world@V((0,.86,-.02)); mir(e,t,.6,cab=(-2,0,-10),cej=(.8,-.7),bo=(.2,0,.05)); e.root.location=q; e.root.rotation_euler=(b.rotation_euler.x*.4,b.rotation_euler.y*.4,R(-4)); k=pul(t,.8,d-.2,.3); manos(e,(-.33,-.12,.05),lerp((.33,-.12,.05),(.46+.05*sn(t*9)*k,-.10,.70),k),None,(1,.2,-.3)); mir(a,t,.2,cab=(-6,0,-14)); manos(a,(-.33,-.10,.03),(.33,-.10,.03)); cola_(a,t); K.va(t/d,((.35,-4.6,1.75),(.16,3.5,.95),31),((.30,-4.1,1.65),(.20,3.5,.95),33),(.3,3.5,1.),6,t=t,mano=.004)
    return an
@toma('Z16')
def _(d):
    DIAZ(.22,44,70); P_=Playa(fina=1.2); K=Cam(); b=bote_lleno((.1,2.6,.20),-8); P_.pon(0,-.03); v=voz('Z16')[1][0]
    def an(t):
        P_.pon(t,-.03+vaiven(t,4,.02)); b.location[2]=.22+.012*sn(t*2); b.rotation_euler[1]=R(1.5*sn(t*1.6)); K.va(t/d,((.35,-1.2,3.1),(.05,1.3,.45),34),((-.25,1.2,3.4),(.12,2.9,.45),34),(.1,2.2,.7),6,t=t,mano=.004)
    return an
def playa_dos(ang=(30,128)):
    DIAZ(.24,*ang); P_=Playa(fina=1.1); isla(-30); b=bote_lleno((1.05,2.9,.20),-24); return P_,b
@toma('Z17')
def _(d):
    P_,b=playa_dos((34,60)); K=Cam(); e=el(); e.root.location=(-.05,.0,zaf(-.05,0)); e.root.rotation_euler[2]=R(8); z=zap(ROJO,DER,(0,0,0),0,.25,e.tor); r=rollo(z,(0,.24,.50),(R(16),0,0),1.35); s2=voz('Z17')[1][0]
    def an(t):
        P_.pon(t,-.04+vaiven(t,4,.03)); h=hb('Z17',t); u=ss(s2-.1,s2+.3,t); mir(e,t,.6,cab=(-2+6*u,0,8-8*u+3*sn(t*2)),oj=(.2-.2*u,-.5*u),cej=(.7,-.8),bo=(.3,h,.062)); en_manos(e,z,(0,-.40,.20+.05*u),0,22,0,.095,.045); K.va(t/d,((.0,-3.6,1.42),(.02,.2,1.16),39),((.0,-3.0,1.42),(.0,.2,1.18),40),(0,-.3,1.2),3.4,t=t,mano=.004)
    return an
@toma('Z18')
def _(d):
    P_,b=playa_dos((34,60)); b.location=(1.9,4.2,.2); K=Cam(); a=abril(); a.root.location=(-.46,-.05,zaf(-.46,-.05)); a.root.rotation_euler[2]=R(42); e=el(); e.root.location=(.62,-.35,zaf(.62,-.35)); e.root.rotation_euler[2]=R(-58); z=zap(ROJO,DER,(0,0,0),0,.25,e.tor); r=rollo(z,(0,.24,.50),(R(16),0,0),1.35)
    def an(t):
        P_.pon(t,-.04+vaiven(t,4,.03)); mir(a,t,.4,cab=(-6-3*ss(.0,.2,t),0,18),oj=(.5,.2),cej=(1.0,-.2),bo=(-.1,hb('Z18',t),.055)); manos(a,(-.31,-.12,.04),(.31,-.16,.08)); cola_(a,t); mir(e,t,.7,cab=(2,0,-14),oj=(-.5,0),cej=(.5,-.5),bo=(.1,0,.05)); en_manos(e,z,(0,-.40,.20),0,22,0,.095,.045); K.va(t/d,((-.0,-3.7,1.42),(.06,.1,1.14),38),((-.0,-3.3,1.42),(.04,.1,1.16),40),(-.2,-.3,1.2),4,t=t,mano=.004)
    return an
@toma('Z19')
def _(d):
    P_,b=playa_dos((34,60)); K=Cam(); e=el(); e.root.location=(.0,.0,zaf(0,0)); e.root.rotation_euler[2]=R(4); z=zap(ROJO,DER,(0,0,0),0,.25,e.tor); r=rollo(z,(0,.24,.50),(R(16),0,0),1.35); s=voz('Z19')[0][0]
    def an(t):
        P_.pon(t,-.04+vaiven(t,4,.03)); u=ss(.02,.28,t)*(1-ss(s-.22,s,t)); w=ss(s+.5,s+.9,t); mir(e,t,.6,cab=(-4+12*w,0,46*u),oj=(.8*u,-.4*w),cej=(1.2*u+.9,-.9),bo=(-.7,hb('Z19',t)*.8,.05)); e.parp(-.06); en_manos(e,z,(0,-.40,.24),0,22,0,.095,.045); K.va(t/d,((.0,-2.7,1.44),(.02,.1,1.24),40),((.0,-2.05,1.44),(.0,.1,1.28),43),(0,-.3,1.3),3,t=t,mano=.003)
    return an
@toma('Z20')
def _(d):
    DIAZ(.18,58,60); P_=Playa(fina=.7,col=('#35b6b0','#1f93b0')); K=Cam(); v=voz('Z20'); TI_=palabra('Z20','izquierdos')-.1; TD=palabra('Z20','derechos')-.1; Q=[]
    for i,(k,y,l) in enumerate(((1,14.6,1.15),(0,16.6,1.0),(3,12.7,1.15),(8,18.6,1.05),(ROJO,10.9,1.0))): Q.append((zap(k,IZQ,(0,0,0),0,l),zap(k,DER,(0,0,0),0,l),y,i))
    def an(t):
        P_.pon(t,-.02)
        for zi,zd,y,i in Q:
            q=ss(.15*i,.15*i+.5,t); a=max(0,t-TI_-.10*i); b_=max(0,t-TD-.10*i); xi=-(.36+.10*(i==2))-.62*a**1.2+.05*sn(t+i); xd=.36+.10*(i==2)+.62*b_**1.2+.05*sn(t*1.1+i)
            for o,x,s,g_ in((zi,xi,-1,a),(zd,xd,1,b_)): yy=y+.12*sn(t*.9+i+s); o.location=(x,yy,P_.alto(x,yy,t)-.10); o.rotation_euler=(R(4*sn(t*2+i)),R(5*sn(t*1.7+s+i)),R(180+s*-min(78,46*g_)+4*sn(t*1.2+i)))
        K.va(t/d,((.0,13.2,8.8),(.0,14.6,0),34),((.0,12.2,10.2),(.0,14.6,0),34),(0,14.2,0),11,t=t,mano=.004)
    return an
@toma('Z21')
def _(d):
    TARDEZ(.42,7,-24,.9); P_=Playa(fina=1.1); K=Cam(); e=el(DER,IZQ); e.root.location=(.05,-.35,0); m=madera('MadTr','#7d5a3c'); cil('Tronco',(.05,-.10,.19),.20,1.7,m,None,rot=(0,R(90),0),nu=30,bev=.03); e.root.location=(.05,-.36,.0); e.cad.location[2]=.36; z=zap(0,IZQ,(0,0,0),0,.27,e.tor); L=[(1,.36,-1.02,-.72),(6,.26,-.98,-1.28),(9,.20,.86,-1.18),(3,.44,1.12,-.62),(14,.34,.56,-1.62),(12,.34,-.50,-1.72)]; 
    for k,l,x,y in L: [zap(k,s,(x+s*.215*l*1.06,y,zaf(x,y)),0,l) for s in(-1,1)]
    s_=esfera('LuzT',(-3.0,60,1.1),(.16,)*3,mat('LuzIs','#ffd98a',.5,em=30),None,nu=10,nv=8); area((-2.2,-3.2,2.2),(0,-.4,.8),120,1.3,'#ffcf9a'); T2=voz('Z21')[1][0]
    fa=vac('FarolZ',(.98,-.12,0))
    def an(t):
        P_.pon(t,-.05+vaiven(t,4,.03)); w=abs(sn(t*3.2)); mir(e,t,.6,cab=(12-14*ss(T2-.5,T2,t),0,-10*ss(T2-.5,T2,t)),oj=(-.3*ss(T2-.5,T2,t),-.6*(1-ss(T2-.5,T2,t))),cej=(.5,-.5),bo=(.6,0,.055)); e.cad.location[2]=.378; [e.pie(s,(s*.15,-.40,0)) for s in(-1,1)]; z.location=(0,-.44,.12); z.rotation_euler=(R(18),0,0); [e.mano(s,(s*(.065+.045*w),-.46,.25+.03*w),(s*.9,.25,-.5)) for s in(-1,1)]; K.va(t/d,((.35,-4.6,1.45),(.03,-.2,.82),35),((.25,-3.9,1.35),(.03,-.2,.84),36),(0,-.8,.8),4.5,t=t,mano=.004)
    return an
@toma('Z22')
def _(d):
    NOCHEZ(1.05,(.5,1,.4)); K=Cam(); v=voz('Z22'); q=vac('Carta',(0,0,30)); pa=pinta('PapelC','#f8edcf',.9,.06,6,.3); g=[]; W,H=.92,1.18; n=26; ve=[]
    for j in range(n):
        for i in range(n): x=(-.5+i/(n-1))*W; y=(-.5+j/(n-1))*H; ve.append((x,.030*sn(y*7+1)*1+.018*cs(x*6),y))
    malla('PapC',ve,rejilla(n,n,False),pa,q); ti=pinta('TintaC','#2a3a66',.8); LI=[('Desde mi isla',.30),('se ve su luz.',.12),('¿Qué talla es?',-.14)]; 
    for s_,z in LI: o=texto('TxC',s_,(0,-.056,z),.158,ti,q,.0006,(R(90),0,0),'PatrickHand-Regular.ttf')
    zz_=vac('Dib',(0,-.050,-.38),q); [zap(5,s,(s*.10,0,0),0,.20,zz_,rot=(R(90),0,R(0))) for s in(-1,1)] if 0 else None
    for s in(-1,1): C=contorno(1.,.185,0,30,s); tubo('Dibu',[(s*.13+a*.30,-.052,-.36-b*.30) for a,b in C+C[:1]],.006,ti,q,nr=90,nu=6)
    a=abril(); a.root.location=(0,1.05,30-1.36); a.root.rotation_euler[2]=0; l1=area((-1.3,-2.6,31.4),(0,0,30),60,1.2,'#ffd9a0'); T2=palabra('Z22','luz')+.42
    P_=Playa(True); pr=taller(0.,True); fondo_tierra(); a2=abril(); a2.root.location=(-.62,1.0,zaf(-.62,1.0)); e=el(); e.root.location=(.62,1.0,zaf(.62,1.0)); a2.root.rotation_euler[2]=R(8); e.root.rotation_euler[2]=R(-8); lf=area((-1.6,5.0,2.6),(0,0,1),90,1.6,'#a9c0ff')
    def an(t):
        P_.pon(t,-.05+vaiven(t,4,.03))
        if t<T2: pr(0.); mir(a,t,.4,cab=(6,0,0),cej=(.8,-.8),bo=(.5,0,.05)); q.rotation_euler=(R(-4+1.5*sn(t*1.4)),R(1.5*sn(t*1.1)),0); K.va(t/T2,((.12,-3.3,30.05),(.0,0,30.02),46),((.0,-2.55,30.02),(.0,0,30.03),46),(0,0,30.02),3,t=t,mano=.004)
        else:
            u=t-T2; f=0. if u<.40 else (.4+.6*(sn(u*80)>0)) if u<.62 else 1.; pr(f); 
            for g_,s in((a2,1),(e,-1)): w=ss(.50,.9,u); g_.root.rotation_euler[2]=R(s*8); mir(g_,t,.4+s,cab=(-4,0,s*34*(1-w)*0+s*20*(1-w)),cej=(.5+.5*w,-.6),bo=(.7+.3*w,0,.06))
            manos(a2,(-.33,-.10,.03),(.33,-.10,.03)); manos(e,(-.33,-.10,.03),(.33,-.10,.03)); [setattr(g_.root,'rotation_euler',(0,0,R(180+s*6))) for g_,s in((a2,1),(e,-1))]; cola_(a2,t); K.va(u/(d-T2),((.30,6.8,1.75),(.05,-2.0,1.45),32),((.24,5.6,1.70),(.05,-2.0,1.45),32),(0,-1.,1.3),6,t=t,mano=.004)
    return an
@toma('Z23')
def _(d):
    DIAZ(.22,36,30); P_=Playa(); P_.pon(0,-.09); taller(.4); fondo_tierra(); K=Cam(); r=random.Random(6); k=0; X=[]
    for j in range(5):
        for i in range(9):
            x=-2.0+.50*i; y=-1.12+.50*j
            if abs(x)<.30 or(j>=3 and abs(x)<1.25): continue
            l=(.30,.33,.36,.27)[r.randrange(4)]; q=TODOS[k%len(TODOS)]; k+=1; [zap(TODOS.index(q),s,(x-s*.215*l*1.10,y,zaf(x,y)),180,l) for s in(-1,1)]
    a=abril(); a.root.location=(-.62,-2.10,PI_); e=el(); e.root.location=(.66,-2.10,PI_); p=tino(); p.root.location=(.0,.95,zaf(0,.95)); Q=[vecino(1,-2.02,-2.10,PI_,180,1.30),vecino(3,1.98,-2.10,PI_,180,1.32)]; T2=voz('Z23')[1][0]-.15; zt=zap(15,IZQ,(0,0,0),0,.26,p.tor); [setattr(g.root,'rotation_euler',(0,0,R(180+s*10))) for g,s in((a,-1),(e,1))]
    HZ=[zap(j,s,(0,0,0),0,.22,q.tor) for q,j in zip(Q,(7,17)) for s in(-1,1)]
    def an(t):
        u=ss(T2,T2+.35,t); p.root.rotation_euler[2]=R(180); vida(a,t,.3); vida(e,t,1.1); mir(a,t,.3,cab=(-2,0,-18),cej=(.6,-.5),bo=(1.,0,.075)); mir(e,t,1.1,cab=(-2,0,18),cej=(.6,-.5),bo=(1.,0,.075)); manos(a,(-.33,-.10,.03),(.33,-.10,.03)); manos(e,(-.33,-.10,.03),(.33,-.10,.03)); cola_(a,t)
        for i,q in enumerate(Q): mir(q,t,i,cab=(10,0,6*sn(t*2+i)),oj=(0,-.5),cej=(.6,-.4),bo=(1.,0,.07)); [setattr(HZ[i*2+(s>0)],'location',(s*.085,-.40,.20)) for s in(-1,1)]; [setattr(HZ[i*2+(s>0)],'rotation_euler',(R(24),0,0)) for s in(-1,1)]; [q.mano(s,(s*.175,-.38,.24),(s*.9,.2,-.5)) for s in(-1,1)]
        mir(p,t,2.,cab=(2+3*sn(t*17)*u,0,8*sn(t*9)*u),oj=(0,0),cej=(-.4,1.5),bo=(-1.,.0,.055)); [p.pie(s,(s*.13*p.w,0,.0)) for s in(-1,1)]; w=lerp((.34,-.12,.06),(.33,-.36,.40+.05*sn(t*15)*u),1); p.mano(1,w,(1,.2,-.4)); p.mano(-1,(-.36,-.10,.04)); zt.location=V(w)+V((.0,-.10,.02)); zt.rotation_euler=(R(20),0,0)
        if t<T2: K.va(t/T2,((.55,4.6,2.6),(.0,-1.8,.95),32),((.35,4.0,2.4),(.0,-1.8,.95),33),(0,-1.4,.6),7,t=t,mano=.004); p.root.location=(0,40,0)
        else: p.root.location=(0,.95,zaf(0,.95)); K.va((t-T2)/(d-T2),((.10,4.3,1.35),(.0,.2,1.05),36),((.05,3.7,1.35),(.0,.2,1.10),38),(0,1.2,1.2),3.4,t=t,mano=.004)
    return an
@toma('Z24')
def _(d):
    DIAZ(.20,34,128); P_=Playa(fina=1.3); K=Cam(); e=el(); T2=voz('Z24')[1][0]; T3=palabra('Z24','derechos')-.25; x0,y0=0.,-.2; e.root.location=(x0,y0,zaf(x0,y0)+.004); e.root.rotation_euler[2]=R(0)
    def an(t):
        P_.pon(t,-.06+vaiven(t,4,.03)); w=ss(T2+.1,T2+.5,t); mir(e,t,.6,cab=(26*w-2,0,0),oj=(0,-.8*w),cej=(1.*w+.2,-1.),bo=(-.5,0,.05)); manos(e,(-.32,-.14,.05),(.32,-.14,.05),(-1,.2,-.4),(1,.2,-.4)); k=pul(t,T3,T3+.55,.14); e.pie(-1,(-.13,0,.0),0,0); e.pie(1,(.13,-.03*k,.035*k),0,R(-16*k)); u=ss(T2-.15,T2+1.0,t)
        a=((.15,-3.7,1.45),(.0,-.1,.95),36); b=((.05,-1.75,.80),(.0,-.27,.09),44); K.va(u,a,b,(0,-.4,.2+.9*(1-u)),4,lin_=True,t=t,mano=.003)
    return an
def dos_aros(P_=None):
    N=20; ph=tau/N; r=1.10; g=el(); a=abril(li=IZQ,ld=IZQ); c1=(1.18,-.95); c2=(-1.18,-.95); huellas_aro(r,*c1,R(0),1,ph,DER,DER,g.w,1.5,N); huellas_aro(r,*c2,R(180),-1,ph,IZQ,IZQ,a.w,1.42,N,.40); return g,a,ph,r,c1,c2
@toma('Z25')
def _(d):
    DIAZ(.20,40,128); P_=Playa(fina=1.2); K=Cam(); T2=voz('Z25')[1][0]-.15; g,a,ph,r,c1,c2=dos_aros(); isla(-24); HU=[o for o in lib.S.collection.objects if o.name.split('.')[0]=='HueZ']
    def an(t):
        P_.pon(t,-.05+vaiven(t,4,.03)); cola_(a,t,1.,.6 if t<T2 else .1); [setattr(o,'hide_render',t<T2) for o in HU]
        if t<T2:
            q=t/T2; y=2.4-(T2-t)*2.4*0; v=2.3; y=1.4-v*(t)+.0; g.root.location=(0,60,0); a.root.location=(0,y,zaf(0,y)+.004); a.root.rotation_euler[2]=0; mir(a,t,.4,cab=(-4,0,0),cej=(.9,-.6),bo=(.9,.55,.08)); pasos(a,t,v,3.6,1.1,9,.14); [a.mano(s,(s*.36,a.ult[s][0][1],.18+.04*sn(t*22+s)),(s*1.,.3,-.2)) for s in(-1,1)]; K.va(q,((.35,y-3.0,.42),(.0,y,.72),32),((.25,y-2.4,.38),(.0,y,.74),32),(0,y,.6),4,lin_=True,t=t,mano=.006)
        else:
            u=t-T2; mir(g,t,.6,cab=(0,0,8*sn(t*2)),cej=(.7,-.8),bo=(-.3,0,.05)); aro(g,u,r,*c1,R(60),1,2.2,ph); mir(a,t,.2,cab=(0,0,-8*sn(t*2)),cej=(.7,-.8),bo=(-.3,0,.05)); aro(a,u,r,*c2,R(120),-1,2.2,ph); K.va(u/(d-T2),((.0,-4.6,8.6),(.0,-.72,.2),30),((.0,-4.9,9.2),(.0,-.72,.2),30),(0,-.9,.3),8,t=t,mano=.005)
    return an
def final_(d,t0=0.,D_=7.6):
    TARDEZ(.34,11,8); P_=Playa(fina=1.2); isla(-34); K=Cam(); g,a,ph,r,c1,c2=dos_aros(); f=1.7; v=.44; y0=-1.0
    paso=v/f; X=((g,.47,DER,DER,1.5,.42),(a,-.47,IZQ,IZQ,1.42,.40)); 
    H_=[]
    for q,x,ld,li,e,L in X:
        for n in range(30):
            s=1 if n%2==0 else -1; y=y0+paso*(.5+n)
            if y<1.0: H_.append((huella(li if s>0 else ld,x-s*.115*q.w*e,y,180,L),(.5+n)/f))
    def an(t_):
        t=t_+t0; P_.pon(t,-.055+-.02+vaiven(t,4,.03),(8.4-.35*t,.07,.6)); y=y0+v*t; k=ss(0,1,1)
        for q,x,ld,li,e,L in X: q.root.location=(x,y,zaf(x,y)+.004); q.root.rotation_euler[2]=R(180); vida(q,t,e); pasos(q,t,v,f,.7)
        for o,tq in H_: o.hide_render=t<tq
        h=.03*sn(t*1.6); mir(g,t,1.1,cab=(-2,0,10+8*sn(t*.7)),cej=(.5,-.5),bo=(.9,0,.06)); mir(a,t,.4,cab=(-2,-3,-12+6*sn(t*.7)),cej=(.5,-.5),bo=(.9,0,.06)); pie_=None
        for q,s_ in((g,1),(a,-1)): q.tor.rotation_euler=(R(2),0,R(2*cs(t*f*math.pi)))
        g.mano(1,(.14,-.37,.16),(1.1,.1,-.6)); a.mano(-1,(-.345,-.17,.335),(-.7,.5,-.7)); cola_(a,t); u=(t)/(D_); K.va(min(1,u),((.0,-5.2,4.4),(.0,.6,.35),30),((.0,-6.6,5.2),(.0,2.6,.75),30),(0,.6,.8),8,t=t,mano=.004)
    return an
@toma('Z26')
def _(d): return final_(d,0.)
@toma('Z27')
def _(d): return final_(d,DU['Z26'])
