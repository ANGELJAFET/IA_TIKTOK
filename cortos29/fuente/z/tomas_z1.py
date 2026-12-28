"""El que camina en círculos: Z01 a Z14"""
from motor_z import *
def aro(g,t,r,cx,cy,th0,sg,f,ph):
    """camina en círculo; sg=+1 contra el reloj"""
    th=th0+sg*ph*f*t; g.root.location=(cx+r*cs(th),cy+r*sn(th),zaf(cx+r*cs(th),cy+r*sn(th))+.004); g.root.rotation_euler[2]=th+(math.pi if sg>0 else 0); pasos(g,t,ph*r*f,f); return th
def huellas_aro(r,cx,cy,th0,sg,ph,ld,li,w,e,N,L=.42):
    for n in range(N):
        s=1 if n%2==0 else -1; th=th0+sg*ph*(.5+n); hx,hy=(-sn(th)*sg,cs(th)*sg); lx,ly=(-hy,hx); q=s*.115*w*e; x,y=cx+r*cs(th)+lx*q,cy+r*sn(th)+ly*q; huella(li if s>0 else ld,x,y,math.degrees(math.atan2(hx,-hy)),L)
def deck():
    """solo la tarima y la grada"""
    L=Lote(); k=-2.8
    while k<2.8: L.caja((k+.09,FR_-.2,PI_-.05),(.17,3.0,.10)); k+=.18
    L.sale('PisoT',AN_.mad('Piso','#b98a58','#d8ac78',.4),.006); bl('Escal',(0,FR_+1.46,.045),(1.3,.30,.07),AN_.mad('Piso','#b98a58','#d8ac78',.4),None,.01)
@toma('Z01')
def _(d):
    DIAZ(.22); P_=Playa(fina=1.3); K=Cam(); g=el(); N=20; ph=tau/N; r=1.15; cx,cy=-.02,-.9; huellas_aro(r,cx,cy,R(-60),1,ph,DER,DER,g.w,1.5,N); T=voz('Z01')[0][1]
    def an(t):
        P_.pon(t,-.03+vaiven(t,4.,.03),(5.5-.5*t,.10,.6)); mir(g,t,.7,cab=(6,0,6*sn(t*1.1)),oj=(0,-.4),cej=(.7,-.8),bo=(-.3,0,.05)); aro(g,t,r,cx,cy,R(-60),1,2.1,ph); g.cab.rotation_euler=(R(4),0,R(8*sn(t*1.4))); K.va(t/d,((.0,-3.3,6.4),(.0,-.72,.2),30),((.0,-4.6,5.0),(.0,-.62,.35),30),(cx,cy,.3),6,t=t,mano=.006)
    return an
@toma('Z02')
def _(d):
    DIAZ(.22); P_=Playa(); P_.pon(0,-.02); pr=taller(.5); fondo_tierra(); K=Cam(); a=abril(); a.root.location=(0,FR_+.72,PI_); a.root.rotation_euler[2]=R(180); s=palabra('Z02','abril')
    def an(t):
        P_.pon(t,-.02+vaiven(t,4,.02)); u=pul(t,.15,d-.35,.28); mir(a,t,.2,cab=(-3,0,6*sn(t*1.8)),cej=(.5,-.3),bo=(.9,hb('Z02',t),.068)); manos(a,(-.33,-.10,.03),lerp((.33,-.10,.03),(.50+.05*sn(t*11)*u,-.12,.60),u),None,(1.,.2,-.3)); cola_(a,t); K.va(t/d,((.45,3.3,1.75),(.10,-2.3,1.42),32),((.36,2.5,1.72),(.08,-2.3,1.46),33),(0,FR_+.7,1.3),4,t=t,mano=.005)
    return an
@toma('Z03')
def _(d):
    DIAZ(.22,34,128); P_=Playa(fina=1.2); isla(24); deck(); K=Cam(); a=abril(); a.root.location=(-.40,-1.98,PI_); a.root.rotation_euler[2]=R(180); z=zap(4,IZQ,(0,0,0),0,.40); T0=voz('Z03')[1][0]+.95
    def an(t):
        su=olita(t,T0,.040,-.06,1.1,1.5); P_.pon(t,su,cresta(t,T0-.35,12,2.2,1.5)); y1=-.75; y,u=trae(t,T0,.28,y1,1.5,5.5); x=.28+.10*sn(t*2)*(1-u); w=P_.alto(x,y,t); g_=zaf(x,y); z.location=(x,y,max(g_,w-.07) if t<T0 else g_); z.rotation_euler=(R(10*sn(t*4))*(1-u),R(8*sn(t*3.3))*(1-u),R(-150+118*u)); mir(a,t,.2,cab=(6+10*ss(T0-.6,T0,t),0,-14*ss(T0-1,T0,t))); manos(a,(-.33,-.10,.03),(.33,-.10,.03)); cola_(a,t); K.va(t/d,((.42,-3.9,2.05),(.02,1.6,.45),29),((.40,-3.7,1.92),(.02,1.0,.32),30),(.1,-1.,.4),5,t=t,mano=.004)
    return an
def en_manos(g,o,p=(0,-.44,.20),rz=0,rx=0,ry=0,ab=.105,alto=.05,k=1.):
    """el zapato entre las dos manos"""
    o.location=p; o.rotation_euler=(R(rx),R(ry),R(rz)); [g.mano(s,(p[0]+s*ab,p[1]+.02,p[2]+alto),(s*.9,.25,-.5)) for s in(-1,1)]
@toma('Z04')
def _(d):
    DIAZ(.22); P_=Playa(); P_.pon(0,-.03); taller(.4,letrero=False); fondo_tierra(); K=Cam(); a=abril(); a.root.location=(0,-1.2,zaf(0,-1.2)); a.root.rotation_euler[2]=R(176); z=zap(4,IZQ,(0,0,0),0,.27,a.tor)
    def an(t):
        P_.pon(t,-.04); u=ss(.5,.9,t); mir(a,t,.4,cab=(12-10*u,0,-6*u),oj=(0,-.6*(1-u)),cej=(.1+.3*u,.35-.2*u),bo=(-.3+.1*u,0,.055)); en_manos(a,z,(0,-.42,.16+.10*ss(0,.4,t)),0,28,0,.090,.045); cola_(a,t); K.va(t/d,((.35,1.55,1.45),(.03,-1.4,1.20),38),((.28,1.25,1.42),(.02,-1.4,1.22),40),(0,-1.1,1.2),3.5,t=t,mano=.004)
    return an
@toma('Z05')
def _(d):
    DIAZ(.22,34,128); P_=Playa(fina=1.2); isla(24); K=Cam(); v=voz('Z05'); L=[(1,-.52,12,.42),(2,.02,-8,.38),(3,.60,10,.50)]; Z=[zap(i,IZQ,(0,0,0),0,l) for i,x,g_,l in L]; T=[q[0]+.18 for q in v]
    def an(t):
        su=max(olita(t,q,.012,-.10,.55,.8) for q in T); cr=[cresta(t,q-.12,7.5,2.0,.9,.12) for q in T]; P_.pon(t,su,cr)
        for z,(i,x,rz,l),q in zip(Z,L,T):
            y,u=trae(t,q,x,-.05-.12*(i==2),.8,5.2); w=P_.alto(x,y,t); g_=zaf(x,y); z.location=(x,y,max(g_,w-.06) if t<q else g_); z.rotation_euler=(R(12*sn(t*6+i))*(1-u),R(10*sn(t*5+i))*(1-u),R(rz+(1-u)*120)); 
        K.va(t/d,((.05,-3.0,1.75),(.04,.75,.12),32),((.04,-2.6,1.45),(.04,.65,.12),33),(0,0,.1),5,t=t,mano=.004)
    return an
@toma('Z06')
def _(d):
    DIAZ(.18,36,60); P_=Playa(fina=1.4); K=Cam(); z=zap(18,IZQ,(0,-.2,zaf(0,-.2)),12,.46); g=[zap(k,IZQ,(x,y,zaf(x,y)),rz,l) for k,x,y,rz,l in((9,-.62,.10,24,.24),(0,.60,.05,-16,.52),(6,-1.05,-.30,10,.38),(13,1.08,-.22,8,.36))]; m=mat('Gota','#dff2f5',.03,coat=1); G_=[esfera('Gota',(0,0,-9),(.007,.007,.010),m,None,nu=10,nv=7) for _ in range(3)]; T2=voz('Z06')[1][0]
    def an(t):
        P_.pon(t,-.07+vaiven(t,3.6,.05,2.)); 
        for i,o in enumerate(G_): q=((t*.8+i*.37)%1); o.location=(-.03+.055*i,-.36-.01*i,zaf(0,-.2)+.13*(1-q*q)+.02)
        K.va(t/d,((.16,-2.3,1.05),(.0,-.05,.18),36),((.06,-1.10,.62),(.0,-.27,.155),46),(0,-.27,.17),2.6 if t>T2 else 4,t=t,mano=.002)
    return an
@toma('Z07')
def _(d):
    EXA[0]=.55; interior(); K=Cam(); a=abril(); a.root.location=(.95,.35,0); a.root.rotation_euler[2]=R(-38); T2=voz('Z07')[1][0]
    piz=bl('Piz',(-1.05,1.20,1.62),(.92,.05,.60),pinta('PizV','#27423a',.9,.10,3,.2),None,.008); bl('PizM',(-1.05,1.225,1.62),(1.02,.05,.70),madera('MadE','#c08548'),None,.01); texto('PizT','312',(-1.05,1.168,1.50),.36,pinta('Tiza','#f7f4ea',.95,.1,30,.4),None,.001,(R(90),0,0),'PatrickHand-Regular.ttf')
    def an(t):
        u=ss(T2,T2+.4,t); mir(a,t,.3,cab=(-6+12*u,0,-38*(1-u)-6*u),oj=(-.4*(1-u),0),cej=(.4,-.4-.3*u),bo=(-.1-.4*u,hb('Z07',t)*0,.05)); w=ss(.05,.45,t)*(1-ss(T2-.1,T2+.3,t)); manos(a,lerp((-.33,-.10,.03),(-.42,-.36,.42),w),lerp((.33,-.10,.03),(.36,-.16,.16),u),(-.9,.2,-.5)); cola_(a,t); K.va(t/d,((-1.0,-1.6,1.68),(-.95,1.5,1.62),36),((.35,-3.2,1.55),(.25,1.4,1.42),33),(0,.8,1.4),6,t=t,mano=.004)
    return an
@toma('Z08')
def _(d):
    EXA[0]=.55; interior(); K=Cam(); a=abril(); a.root.location=(-.72,-.10,0); a.root.rotation_euler[2]=R(20); p=tino(); p.root.rotation_euler[2]=R(-16); z=zap(15,IZQ,(0,0,0),0,.27,a.tor); v=voz('Z08'); T1,T2=v[1][0],v[2][0]; la=mat('Laton','#d9a441',.3,metal=.9); M=[cil('Mon',(0,0,-9),.045,.010,la,None,nu=22,bev=.003) for _ in range(3)]
    def an(t):
        u=ss(T1-.35,T1+.55,t); w=ss(T2-.15,T2+.25,t); x=2.6-1.92*u; p.root.location=(x,-.35,0); mir(a,t,.4,cab=(2,0,26*u),oj=(.5*u,0),cej=(.2+.4*w,.2-.6*u),bo=(-.5+.7*u*(1-w)-.2*w,0,.055)); en_manos(a,z,(0,-.43,.16),0,24,0,.090,.045); cola_(a,t)
        pasos(p,t,1.92/.9,3.2) if u<1 else p.pie(-1,(-.13*p.w,0,0)); mir(p,t,1.3,cab=(-6+3*w,0,-24),oj=(-.5,0),cej=(.3,.3),bo=(.1,0,.05)); u<1 or p.pie(1,(.13*p.w,0,0)); p.cad.location[2]=.40 if u>=1 else p.cad.location[2]
        if u>=.98: p.tor.rotation_euler=(R(-3),0,0); p.mano(1,(.34,-.10,.06)); q=lerp((-.34,-.12,.06),(-.20,-.42,.30),w); p.mano(-1,q,(-1,.2,-.4)); bpy.context.view_layer.update()
        for i,o in enumerate(M):
            if w>.02: c=p.tor.matrix_world@V((-.20,-.47,.36+.013*i)); o.location=c+V((0,0,.16*pul(t,T2+.45+.10*i,T2+.60+.10*i,.10))); o.rotation_euler=(R(720*ss(T2+.45+.1*i,T2+.75+.1*i,t)),0,0)
            else: o.location=(0,0,-9)
        K.va(t/d,((.05,-4.9,1.30),(-.42+.40*u,.2,1.10),36),((.05,-4.5,1.32),(-.05+.10*u,.2,1.08),35),(0,-.4,1.2),5,t=t,mano=.004)
    return an
@toma('Z09')
def _(d):
    NOCHEZ(1.0); P_=Playa(True); P_.pon(0,-.03); pr=taller(1.,True); fondo_tierra(); K=Cam(); a=abril(); a.root.location=(.02,-1.95,PI_); a.root.rotation_euler[2]=R(176); v=voz('Z09'); T1=palabra('Z09','cortaron')+.15; T2=v[1][0]-.14; ll=llavero(a.tor,(0,0,0),.55); lz=area((-1.5,2.2,2.6),(0,-2,1.2),0,1.6,'#9db8ff')
    def an(t):
        P_.pon(t,-.03+vaiven(t,4,.03)); f=1. if t<T1-.35 else (.35+.65*(sn(t*70)>0)) if t<T1 else 0.; pr(f); u=ss(T2,T2+.5,t); mir(a,t,.4,cab=(4+14*u,0,0),oj=(0,-.7*u),cej=(.5,-.9),bo=(-.6,0,.05)); manos(a,(-.33,-.10,.03),lerp((.33,-.10,.03),(.12,-.40,.30),u),None,(1,.2,-.4)); bpy.context.view_layer.update(); ll.location=(V(a.ult[1][0])+V((-.01,-.075,-.02))); cola_(a,t); lz.data.energy=70 if t>T2 else 26
        if t<T2: K.va(t/T2,((1.0,7.4,1.9),(.1,-2.6,1.50),30),((.9,6.8,1.85),(.1,-2.6,1.50),30),(0,-2.4,1.4),6,t=t,mano=.004)
        else: q=(t-T2)/(d-T2); K.va(q,((.42,.75,1.50),(.05,-2.0,1.28),38),((.36,.55,1.46),(.05,-2.0,1.24),39),(0,-1.9,1.2),3,t=t,mano=.004)
    return an
@toma('Z10')
def _(d):
    EXA[0]=.9; interior(True); K=Cam(); h=mostrador(0,-.55,1.5); a=abril(); a.root.location=(0,.18,0); c,tp=caja_z(None,(0,-.60,h),0,1.05); zi=zap(ROJO,IZQ,(.085,-.02,.032),0,.34,c); zd=zap(ROJO,DER,(-.085,-.02,.032),0,.34,c); v=voz('Z10'); T2,T3=v[1][0],v[2][0]; ve=farolV((.62,-.55,h)); lz=punto((.62,-.62,h+.30),26,'#ffb45a',.05); lc=punto((0,-.62,h+.45),0,'#ff9a6a',.12); area((-1.6,-3.4,2.2),(0,-.3,1.),34,1.4,'#ffcf9a')
    def an(t):
        u=ss(T2-.75,T2-.05,t); mir(a,t,.4,cab=(16-4*ss(T3,T3+.5,t),0,0),oj=(0,-.7),cej=(.5+.2*u,-.5-.3*u),bo=(-.1+.5*u,0,.05)); tp.location=(0,.0+.02*u,.20+.27*u); tp.rotation_euler=(R(-52*u),0,0) ; bpy.context.view_layer.update(); 
        for s in(-1,1): q=a.tor.matrix_world.inverted()@(tp.matrix_world@V((s*.262,.17,.0))); a.mano(s,q+V((s*.045,.035,.0)),(s*1.2,.25,-.35))
        lz.data.energy=26*(1+.10*sn(t*11)+.06*sn(t*23)); lc.data.energy=7*u; cola_(a,t); K.va(t/d,((.0,-3.5,1.75),(.0,.0,1.12),36),((.0,-2.35,1.72),(.0,-.35,1.02),40),(0,-.55,.95),3.,t=t,mano=.003)
    return an
def farolV(loc):
    g=vac('Vela',loc); cil('Pla',(0,0,.008),.075,.016,mat('Laton','#d9a441',.3,metal=.9),g,nu=24); cil('Cera',(0,0,.09),.032,.15,pinta('Cera','#fff3dc',.6),g,nu=16); tubo('Mecha',[(0,0,.165),(.002,0,.185)],.003,mat('Neg','#1d1b1a',.6),g,nu=5); esfera('Lla_',(0,0,.212),(.014,.014,.034),mat('Llama','#ffb040',.5,em=22),g,nu=12,nv=10); return g
@toma('Z11')
def _(d):
    EXA[0]=.9; interior(True); K=Cam(); h=mostrador(0,-.55,1.5); a=abril(); a.root.location=(0,.18,0); zi=zap(ROJO,IZQ,(.095,-.62,h),4,.36); zd=zap(ROJO,DER,(-.095,-.62,h),-4,.36); T2=voz('Z11')[1][0]-.12; farolV((.62,-.55,h)); lz=punto((.62,-.66,h+.30),24,'#ffb45a',.05); area((-1.4,-3.0,2.0),(0,-.2,1.1),30,1.2,'#ffcf9a'); lm=palabra('Z11','lazos.') if 0 else None; za_=[zap(k,IZQ,(x,-.48,h),rz,.30) for k,x,rz in((0,-.52,10),(4,.36,-12))]
    def an(t):
        lz.data.energy=24*(1+.10*sn(t*11)+.06*sn(t*23)); w=ss(T2+.25,T2+.7,t); mir(a,t,.4,cab=(12-9*w,0,0),oj=(0,-.7+.9*w),cej=(.2+1.0*w,-.3),bo=(-.2,.25*w,.045)); a.parp(-.05*w); manos(a,(-.32,-.32,.285),(.32,-.32,.285)); cola_(a,t)
        if t<T2: K.va(t/T2,((-.42,-1.55,h+.42),(-.05,-.75,h+.10),44),((.22,-1.42,h+.34),(.03,-.75,h+.105),50),(0,-.76,h+.11),2.4,t=t,mano=.002)
        else: q=(t-T2)/(d-T2); K.va(q,((.0,-1.75,1.46),(0,.1,1.24),46),((.0,-1.45,1.42),(0,.1,1.28),52),(0,-.1,1.28),2.6,t=t,mano=.002)
    return an
@toma('Z12')
def _(d):
    NOCHEZ(1.05,(-.45,1,.30)); P_=Playa(True,fina=1.1); s=isla(17,560,1.,1.); K=Cam(); a=abril(); a.root.location=(-.42,.1,zaf(-.42,.1)); a.root.rotation_euler[2]=R(186); area((2.6,-3.,2.6),(-.4,0,1.),46,1.4,'#ffc98a'); zi=zap(ROJO,IZQ,(0,0,0),0,.25,a.tor); T=palabra('Z12','mandaba')
    def an(t):
        P_.pon(t,-.045+vaiven(t,4.2,.04),(6.4-.5*t,.09,.6)); mir(a,t,.4,cab=(-4,0,8)); en_manos(a,zi,(0,-.40,.22),0,20,0,.09,.045); cola_(a,t); k=ss(T-.2,T+.2,t); s.scale=(.8+1.3*k+.25*sn(t*9)*k,)*3; K.va(t/d,((.55,-3.4,1.65),(.22,8,1.30),30),((.42,-2.7,1.62),(.22,8,1.42),34),(0,30,1.),6,t=t,mano=.004)
    return an
@toma('Z13')
def _(d):
    EXA[0]=.30; TARDEZ(.30,15,120); P_=Playa(fina=1.2); isla(20); K=Cam(); a=abril(); a.root.location=(0,-.6,zaf(0,-.6)); zi=zap(ROJO,IZQ,(0,0,0),0,.25,a.tor); zd=zap(ROJO,DER,(0,0,0),0,.25,a.tor); ri=rollo(zi,(0,.26,.50),(R(16),0,0),1.35); rd=rollo(zd,(0,.26,.50),(R(16),0,0),1.35); T2=voz('Z13')[1][0]-.12; area((-1.8,-4.2,2.4),(0,-.6,1.),150,1.4,'#ffe0bc'); 
    def an(t):
        if t<T2:
            P_.pon(t,-.05+vaiven(t,4,.03)); u=ss(T2-1.15,T2-.55,t); zi.parent=zd.parent=a.tor; zi.scale=zd.scale=(.25,)*3; mir(a,t,.4,cab=(10,0,5*u),oj=(0,-.5),cej=(.6,-.8),bo=(.3*u,0,.05)); a.parp(u); p=lerp((0,-.40,.17),(0,-.335,.20),u); zi.location=p+V((.062,0,0)); zd.location=p+V((-.062,0,0)); zi.rotation_euler=zd.rotation_euler=(R(26-8*u),0,0); [a.mano(k,lerp((k*.155,-.39,.22),(k*.10,-.445,.20),u),(k*.9,.2,-.5)) for k in(-1,1)]; cola_(a,t); K.va(t/T2,((.0,-3.4,1.50),(.0,-.4,1.12),38),((.0,-2.6,1.46),(.0,-.4,1.12),40),(0,-.8,1.1),3.2,t=t,mano=.004)
        else:
            q=t-T2; P_.pon(t,-.02,(6.8-.3*q,.07,.6)); a.root.location=(-.95,-.1,zaf(-.95,-.1)); a.root.rotation_euler[2]=R(172); mir(a,t,.4,cab=(8,0,-14)); manos(a,(-.33,-.12,.05),(.28,-.34,.12)); cola_(a,t); y=1.15+.62*q; zi.parent=zd.parent=None; zi.scale=zd.scale=(.40,)*3
            for o,s in((zi,-1),(zd,1)): x=.18+s*.13; o.location=(x,y+.03*s*sn(t*2),P_.alto(x,y,t)-.055+.012*sn(t*3+s)); o.rotation_euler=(R(4*sn(t*2.6+s)),R(5*sn(t*2.1+s)),R(180+5*sn(t*1.3+s)))
            K.va(q/(d-T2),((.30,-2.6,1.75),(.05,2.4,.40),32),((.28,-2.2,1.62),(.10,3.0,.42),33),(.2,1.6,.2),5,t=t,mano=.004)
    return an
@toma('Z14')
def _(d):
    DIAZ(.22,30,52); P_=Playa(fina=1.2); taller(.0); fondo_tierra(); K=Cam(); a=abril(); a.root.location=(-.10,-1.75,PI_*0+zaf(0,-1.2)); a.root.location=(-.10,-1.98,PI_); a.root.rotation_euler[2]=R(180); z=zap(ROJO,IZQ,(-.14,-.62,zaf(-.14,-.62)),166,.40); T2=voz('Z14')[1][0]; T0=.35; huella(DER,.20,-.62,14,.40) if 0 else None
    def an(t):
        P_.pon(t,olita(t,T0,.030,-.075,.6,1.5)); u=ss(T2,T2+.35,t); mir(a,t,.4,cab=(18-4*u,0,-10*u+14*ss(T2+.75,T2+1.2,t)),oj=(.4*sn(t*2.2)*u,-.7),cej=(.5,-.5-.5*u),bo=(-.3-.4*u,.12*u,.05)); manos(a,(-.33,-.10,.03),(.33,-.10,.03)); cola_(a,t); K.va(t/d,((.12,1.10,.62),(-.06,-1.0,.30),36),((.20,2.45,1.35),(-.02,-1.6,.86),33),(-.1,-.7,.3) if t<T2 else (-.1,-1.6,1.),4,t=t,mano=.004)
    return an
