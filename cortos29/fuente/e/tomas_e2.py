"""El eco que tarda un año: E17 a E32."""
from tomas_e1 import *
@toma('E17')
def _(d):
    TARDE(5.); fondo_sur(); relleno_n(.95,1.8); K=Cam(); b,s=berta_sentada(180); g=L_(.20,-1.85,176); lz=punto((1.0,1.2,1.6),0,'#ffc04a',.5); c=palabra('E17','cerró')
    def an(t):
        u=ss(c-.05,c+.40,t); w=ss(0,d,t); lz.data.energy=55*w; mir(b,t,.4,cab=(-6+3*u,0,-2),cej=(.55-.2*u,-.5),bo=(.35*u,0,.065)); b.parp(u); manos(b,(-.24,-.40,.02),(.24,-.40,.02)); mir(g,t,1.,cab=(-4,0,-28*ss(.5,.9,t)),oj=(-.4*ss(.5,.9,t),.3),cej=(.8,-.7),bo=(0,.15,.045)); manos(g,(-.31,-.09,.03),(.31,-.09,.03)); K.va(t/d,((.60,1.55,1.34),(.92,-1.6,1.24),35),((.70,1.38,1.36),(1.04,-1.6,1.28),37),(1.3,-1.5,1.4),3.4,t=t,mano=.004)
    return an
@toma('E18')
def _(d):
    EXA[0]=.5; mundo('#7d7f7a',.45); bl('PaC',(0,.12,1.5),(5,.2,3.4),AN_._mur('MuCo','#d9a35a','#e6b978','#8a4a2c',peso=.6),None,0); f=foto_((0,-.02,1.55),0,1.); lz=area((-1.6,-2.4,2.6),(0,0,1.5),110,1.,'#ffcf94'); area((1.8,-2.,1.6),(0,0,1.5),22,2,'#bcd0ff'); K=Cam(); fl=maceta(.62,-.20,.98,.8,1); bl('RpF',(.62,-.16,.95),(.50,.30,.05),madera('MadE','#c08548'),None,.012); s2=voz('E18')[1][0]
    def an(t): K.va(t/d,((.10,-2.7,1.50),(.10,0,1.50),42),((.0,-1.75,1.56),(.0,0,1.56),46),(0,0,1.55),5,t=t,mano=.004)
    return an
def golpe_olla(id_,T1,cam_a,cam_b,vuelve=True,joven=False):
    """las letras llegan a la olla de doña Berta, chocan y se devuelven"""
    TARDE(5.); K=Cam(); b=berta(); b.root.location=(0,-2.2,.03); b.root.rotation_euler[2]=R(180); o=olla_en(b,.64,(0,-.68,.40)); L=Letras(VINE,.86,100); d=DU[id_]; ye=-1.05; go=Golpe((0,ye-.1,1.45),60,luz=200)
    def an(t):
        h=math.exp(-(t-T1)*5) if t>=T1 else 0; y=ye+(T1-t)*5.2 if t<T1 else ye+(1-math.exp(-(t-T1)*1.9))*4.6*1+(t-T1)*2.2; mir(b,t,.4,cab=(-6+8*h,0,0)); b.tor.rotation_euler=(R(4*ss(T1-.5,T1,t)-12*h),0,0); o.location=V((0,-.68+.12*h,.40)); o.rotation_euler=(R(-90+3*h*sn(t*60)),0,R(3*h*sn(t*51))); manos_olla(b,o,.64)
        a=math.exp(-abs(t-T1)*11); L.pon(t,0,y+.12,1.75 if t<T1 else 1.75+.12*ss(T1,T1+1.5,t),1.+.05*h,0,.8,1.+1.8*h,0,1 if t<T1 else -1,h,1-.5*a); go.pon(t,T1,1); k=.05*h; K.va(t/d,cam_a,cam_b,(0,-1.4,1.4),5,t=t*(5 if h>.15 else 1),mano=.005+k)
    return an
@toma('E19')
def _(d): return golpe_olla('E19',palabra('E19','pegó')+.02,((2.35,-4.9,1.75),(-.35,-.5,1.45),28),((2.25,-4.6,1.70),(-.35,-.3,1.47),29))
@toma('E20')
def _(d): return golpe_olla('E20',.42,((-1.5,-5.9,1.25),(.1,.6,1.70),30),((-1.2,-6.5,1.75),(.0,3,2.0),30))
@toma('E21')
def _(d):
    TARDE(5.); K=Cam(); L=Letras(VINE,.90,100)
    def an(t): y=6.4-2.4*t/d; L.pon(t,0,y,1.75,1.,0,1.3,1.1-.45*ss(.8,d,t),0.16*ss(1.,d,t)); K.va(t/d,((-.9,-.2,1.0),(0,5,1.80),30),((-1.0,-1.2,1.0),(0,4,1.75),30),(0,y,1.7),5,t=t,mano=.006)
    return an
@toma('E22')
def _(d):
    TARDE(5.); K=Cam(); g=L_(0,-4.6,180); ti=tapita(None,(0,0,0),1.2); L=Letras(VINE,1.05,120); b,s=berta_sentada(176); s2=voz('E22')[1][0]; ll=s2-.25
    def an(t):
        y=lerp((0,-5.6,0),(0,-2.7,0),ss(-.35,ll,t)).y if t<ll else -2.7; g.root.location=(-.25,y,.045); mir(b,t,.4,cab=(-4,0,24),cej=(.6,-.5),bo=(0,.1,.05)); manos(b,(-.24,-.40,.02),(.24,-.40,.02))
        if t<ll: corre_(g,t); g.cab.rotation_euler=(R(-10),0,0)
        else: camina(g,0,3.6,0,0,0,0,False); mir(g,t,1.,cab=(-20-6*ss(s2,s2+.6,t),0,0),cej=(.9,-.8),bo=(-.5,.2,.05)); g.cad.location[2]=.40+.03*ss(ll,ll+.2,t)
        u=ss(.1,.5,t); p=lerp((.33,-.2,.15),(.10,-.30,.70),u); g.mano(1,p,(1.,.3,.2)); g.mano(-1,lerp((-.33,-.12,.05),(-.06,-.30,.70),u),(-1,.3,.2)); bpy.context.view_layer.update(); c=g.tor.matrix_world@V((.02,-.38,.86)); ti.location=c; ti.rotation_euler=(R(78),0,R(180))
        L.pon(t,-.1,4.6-3.0*ss(-.2,d+.3,t),2.85,1.+.0*t,0,1.2,1.1); K.va(t/d,((.0,-7.2,.82),(-.08,0,1.75),28),((-.1,-6.4,.72),(-.10,0,1.95),26),(-.2,-2.9,1.2),6,t=t,mano=.008)
    return an
@toma('E23')
def _(d):
    TARDE(5.); fondo_sur(); relleno_n(1.1,1.8); K=Cam(); g=L_(-.05,-2.1,180); ti=tapita(None,(0,0,0),1.2); Q=[Vc(1,-1.35,-4.4,30),Vc(3,1.15,-4.8,-20),Vc(2,1.45,-6.0,60)]; gr=voz('E23')[1][0]
    def an(t):
        u=ss(gr-.45,gr+.05,t); mir(g,t,1.,cab=(4-12*u,0,8*(1-u)),cej=(.2-.6*u,.4+.5*u),bo=(-.2,hb('E23',t)*(1-u)+.15*u,.055+.02*u)); g.tor.scale=(1+.07*u,1+.09*u,1+.03*u); g.mano(-1,(-.31,-.10,.02)); g.mano(1,(.36,-.20,.04)); bpy.context.view_layer.update(); ti.location=g.tor.matrix_world@V((.38,-.34,.20)); ti.rotation_euler=(R(74),0,R(180+12))
        for i,q in enumerate(Q): mir(q,t,i,cab=(0,0,14*sn(t*1.3+i))); manos(q,(-.33,-.08,.03),(.33,-.08,.03))
        K.va(t/d,((.35,1.0,1.10),(.0,-2.1,.98),36),((.12,-.35,1.02),(-.02,-2.1,.97),40),(-.05,-2.2,1.),4,t=t,mano=.006)
    return an
@toma('E24')
def _(d):
    TARDE(5.); fondo_sur(); relleno_n(1.1,1.8); K=Cam(); g=L_(-.05,-2.1,180); Q=[Vc(1,-1.35,-4.4,150),Vc(3,1.15,-4.8,190),Vc(2,1.45,-6.0,200)]; L=Letras(['¡LAS','OLLAS!'],.50,50,'Bla')
    def an(t):
        u=ss(0,.12,t); mir(g,t*3,1.,cab=(-14+2*sn(t*40),0,3*sn(t*37)),cej=(-.7,1.1),bo=(-.2,1.1,.105)); g.parp(.55); g.tor.rotation_euler=(R(10),0,0); manos(g,(-.36,-.34,.20),(.36,-.34,.20)); [setattr(tr,'rotation_euler',(R(-34+8*sn(t*30+q)),R(-q*24),0)) for q,tr in g.trenzas]
        for i,q in enumerate(Q): mir(q,t,i,cab=(-4,0,0),cej=(1.2,-.9),bo=(0,.5,.05)); q.root.location[2]=.03+.12*max(0,sn((t-.15)*9)) if .15<t<.5 else .03; manos(q,(-.40,-.12,.50),(.40,-.12,.50))
        k=ss(.02,.35,t); L.pon(t,.02,-1.35+1.0*k,1.98,.35+.65*k,180,.5,1.2,0,-1,1-k); K.va(t/d,((.05,1.9,1.02),(.0,-1.8,1.36),30),((.05,2.4,1.0),(.0,-1.8,1.38),29),(-.05,-2.2,1.2),5,t=t*4,mano=.010)
    an.fijas=[g]; return an
def banera(p=None,loc=(0,0,0),e=.8):
    g=vac('Tina',loc,p); g.scale=(e,)*3; m=mat('Enlo','#f6f3ea',.18,coat=1); loft('TinB',[(0,.02,.02,0),(0,.30,.62,0),(.06,.38,.74,0),(.30,.46,.86,0),(.50,.50,.92,0),(.54,.55,.97,0),(.57,.55,.97,0),(.57,.49,.90,0),(.30,.42,.80,0),(.10,.32,.66,0),(.08,.02,.02,0)],m,g,56,tapa=False,exp=.92); la=mat('Laton','#d9a441',.3,metal=.9)
    for a in(-1,1):
        for b in(-1,1): tubo('TinP',[(a*.27,b*.50,.03),(a*.36,b*.58,-.06),(a*.34,b*.60,-.13)],[.05,.04,.045],la,g,nu=10)
    return g
def equipo(cosa,i,x,y,rz=180):
    """vecino con su metal en alto; el fondo del metal mira hacia adelante"""
    q=panadero() if i=='p' else chente() if i=='c' else Vc(i,x,y,rz); q.root.location=(x,y,.03); q.root.rotation_euler[2]=R(rz); z=.30
    if cosa=='sar': o=sarten(q.tor,(.0,-.60,.52),.92); o.rotation_euler=(R(-90),R(180),0) ; q.met=(o,lambda s:(s*.05,-.56,.52-.36-.10*(s+1)/2)) 
    elif cosa=='bal': o=balde(q.tor,(0,-.90,.28),1.); o.rotation_euler=(R(-90),0,0); q.met=(o,lambda s:(s*.345,-.56,.27))
    elif cosa=='oll': o=olla(q.tor,(0,-.68,.30),.60); o.rotation_euler=(R(-90),0,0); q.met=(o,lambda s:(s*.31,-.46,.29))
    elif cosa=='tin': o=banera(q.tor,(0,-.84,.24),.62); o.rotation_mode='ZYX'; o.rotation_euler=(R(-90),0,R(90)); q.met=(o,lambda s:(s*.42,-.44,.42))
    q.m0=tuple(o.location); return q
def pose_eq(q,t,s,h=0.,sube=1.):
    o,f=q.met; dz=(1-sube)*-.12; o.location=V(q.m0)+V((0,.10*h,dz)); [q.mano(k,V(f(k))+V((0,.08*h,dz)),(k*.9,.3,-.5)) for k in(-1,1)]; mir_=mir(q,t,s,cab=(-6+9*h,0,0),cej=(.1,.5),bo=(-.2+.6*h,0,.06)); q.parp(.9*h)
@toma('E25')
def _(d):
    TARDE(5.); K=Cam(); a,b_,c_=voz('E25')[1][0],voz('E25')[2][0],voz('E25')[3][0]; Q=[(equipo('sar',1,0,0,0),(-2.1,3.4),(-.85,-2.6),a-.35,'sar'),(equipo('oll',3,0,0,0),(2.1,3.2),(.80,-1.9),.0,'oll'),(equipo('bal',2,0,0,0),(-2.15,5.6),(-.95,-.6),b_-.35,'bal'),(equipo('bal',4,0,0,0),(2.15,5.8),(1.14,.75),b_-.1,'bal'),(equipo('tin','c',0,0,0),(-.2,4.4),(0.02,-.25),c_-.9,'tin')]
    def an(t):
        for i,(q,A,B,t0,_n) in enumerate(Q):
            D=1.55 if i<4 else 1.9; u=max(0,min(1,(t-t0)/D)); p=lerp((A[0],A[1],0),(B[0],B[1],0),u); dirr=V((B[0]-A[0],B[1]-A[1],0)); rz=math.degrees(math.atan2(dirr.x,-dirr.y)); z=.16-.13*ss(3.1,2.4,abs(p.x)) if 0 else .03; pose_eq(q,t,i)
            if 0<u<1: camina(q,t,3.4,.22,.12,0,8,False); q.root.rotation_euler[2]=R(rz)
            else: camina(q,0,3,0,0,0,0,False); q.root.rotation_euler[2]=R(rz*(1-ss(t0+D,t0+D+.25,t)))
            q.root.location=(p.x,p.y,z); o,f=q.met; [q.mano(k,V(f(k)),(k*.9,.3,-.5)) for k in(-1,1)]
        K.va(t/d,((.15,-6.9,1.25),(0,-1,1.15),30),((-.1,-7.3,1.35),(0,-.6,1.20),30),(0,-1.9,1.1),6,t=t,mano=.010)
    return an
FILA=[('bal',1,-2.36,-2.15),('sar','p',-1.28,-2.30),('oll',3,1.28,-2.30),('bal',4,2.36,-2.15)]
def muro():
    """la pared de latas: dos filas"""
    Q=[equipo(c,i,x,y) for c,i,x,y in FILA]; t=equipo('tin','c',0,-2.25); t.root.location[2]=.03; return Q+[t]
def _rebote(d,T1,cama,camb,gallo=True):
    """primero de frente: la muralla de ollas recibe las letras; luego de espaldas: se van para el arco"""
    TARDE(5.); fondo_sur(); relleno_n(1.25,3.2); K=Cam(); Q=muro(); L=Letras(VINE,1.0,120); go=Golpe((0,-1.45,1.6),110,luz=420); T2=T1+.62
    def an(t):
        h=math.exp(-(t-T1)*4.5) if t>=T1 else 0; y=-1.15+(T1-t)*4.6 if t<T1 else -1.15+(t-T1)*2.4+4.2*(1-math.exp(-(t-T1)*1.8)); fr=t<T2
        for i,q in enumerate(Q): pose_eq(q,t,i,h); q.root.location[1]=(FILA[i][3] if i<4 else -2.25)-.16*h; q.tor.rotation_euler=(R(-9*h),0,0); q.root.rotation_euler[2]=R(180); q.cejas(-.2+.9*h,1.1-1.4*h); q.parp(.85*ss(T1-.25,T1-.05,t)*(1-ss(T1+.35,T1+.55,t)))
        a=math.exp(-abs(t-T1)*11); L.pon(t,0,y,(1.62+max(0,y+1.15)*.46) if fr else 1.85+.25*ss(T1,T1+2,t),(.92 if fr else 1.)+.08*h,180 if fr else 0,.8,1.2+2.*h+.3*(t>T1),0,(-1 if t<T1 else 1) if fr else -1,h,1-.5*a); go.pon(t,T1,1)
        if fr: K.va(t/T2,((.0,3.0,1.35),(0,-2.2,1.25),26),((.0,2.4,1.30),(0,-2.2,1.22),26),(0,-2.,1.2),6,t=t*(5 if h>.15 else 1),mano=.006+.08*h)
        else: K.va((t-T2)/(d-T2),cama,camb,(0,-1.6,1.4),7,t=t,mano=.006)
    return an
@toma('E26')
def _(d): return _rebote(d,1.0,((.35,-6.9,2.9),(0,1.0,1.75),27),((.15,-7.3,3.1),(0,3.0,2.0),27))
@toma('E27')
def _(d):
    TARDE(5.02); K=Cam(); L=Letras(VINE,1.0,140)
    def an(t): y=3.6+15*ss(-.3,d+.8,t); L.pon(t,0,y,1.95,1.,0,1.3,1.5,0,-1); K.va(t/d,((-.5,-1.2,1.15),(0,8,2.2),30),((-.3,-.4,1.35),(0,9,2.5),32),(0,8,2.),8,t=t,mano=.006)
    return an
@toma('E28')
def _(d):
    TARDE(5.02); fondo_sur(); relleno_n(1.,1.8); K=Cam(); b,s=berta_sentada(180); g=L_(.20,-1.48,150); s2=voz('E28')[1][0]
    def an(t):
        h=hb('E28',t); u=ss(.3,.75,t); mir(b,t,.4,cab=(-5+4*u,0,-3),cej=(.7,-.6),bo=(.8,h*.8,.07)); b.parp(.15+.85*ss(s2-.2,s2+.2,t)); manos(b,(.20,-.42,.04),(.30,-.36,.06)); mir(g,t,1.,cab=(-10,0,-20),oj=(-.4,.35),cej=(.7,-.8),bo=(.7,0,.06)); b.mano(1,(.30,-.46,.08)); b.mano(-1,(-.22,-.42,.04)); bpy.context.view_layer.update(); M=b.tor.matrix_world@V((.38,-.56,.13)); g.mano(-1,lerp((-.31,-.09,.03),g.tor.matrix_world.inverted()@M,u)); g.mano(1,(.31,-.09,.03))
        K.va(t/d,((.55,2.1,1.22),(.90,-1.6,1.10),36),((.66,1.8,1.26),(.93,-1.6,1.13),36),(1.2,-1.5,1.3),3.6,t=t,mano=.004)
    return an
@toma('E29')
def _(d):
    TARDE(4.9); fondo_sur(); relleno_n(1.2,3.); K=Cam(); Q=[]
    for i,(x,y,k) in enumerate(((1.10,-.6,'b'),(-1.0,-.9,1),(1.05,-2.5,'p'),(-1.05,-2.8,'c'),(1.0,-4.3,3),(-1.0,-4.6,2))):
        q=berta() if k=='b' else panadero() if k=='p' else chente() if k=='c' else Vc(k,x,y); silla_(x,y,180,('#3c6ea5','#c8553f','#d99a2f','#2f7f7a','#8a5a9a','#5f8a4f')[i]); sienta(q,x,y,180); e=.52; o=olla(q.tor,(0,-.52-.06*(q.w>1.3),.02),e) if i%3!=1 else balde(q.tor,(0,-.52,.02),.85); q.ol=o; Q.append(q)
    g=L_(.05,.35,180); m=D_(-.42,.55,190)
    def an(t):
        for i,q in enumerate(Q): mir(q,t,i,cab=(-4,0,8*sn(t*.7+i)),cej=(.4,-.4),bo=(.8,0,.07)); y=q.ol.location.y; [q.mano(s,(s*.27,y+.02,.20),(s*.9,.2,-.5)) for s in(-1,1)]
        mir(g,t,1.,cab=(-2,0,6*sn(t*1.4)),bo=(1.,hb('E29',t),.07),cej=(.6,-.6)); manos(g,(-.31,-.09,.03),(.31,-.09,.03)); dv(m,t,.2,(-4,0,-10)); K.va(t/d,((.0,4.6,1.55),(0,-1.6,1.0),30),((.0,4.1,1.65),(0,-1.6,1.02),30),(0,-.2,1.),6,t=t,mano=.006)
    return an
@toma('E30')
def _(d):
    TARDE(5.); fondo_sur(); relleno_n(1.2,2.6); K=Cam(); o=olla(None,(0,-1.6,.03+.50),.78); o.rotation_euler=(R(180),0,0); o.location=(0,-1.6,.03+.343); m=D_(0,-1.6,180,.03+.345,.80); go=Golpe((0,-2.4,1.0),40,luz=140); s2=voz('E30')[1][0]; T1=s2-.10; Q=[Vc(1,-1.0,-3.4,150),Vc(3,1.0,-3.6,205)]
    def an(t):
        u=ss(T1-.35,T1,t); k=ss(T1+1.25,T1+1.6,t); c=u*(1-k); dv(m,t,.2,(-34*c-4+4*c*sn(t*34),0,8*sn(t*1.4)*(1-c)),(0,.3),30*c*abs(sn(t*11))+10*c,38*c*(.7+.3*sn(t*31))); m.cu.scale=(1+.08*c,1+.10*c,1+.06*c); go.pon(t,T1+.02,-1)
        for i,q in enumerate(Q): mir(q,t,i,cab=(0,0,0),cej=(.9*u,-.6*u),bo=(-.2*u,.2*u,.05)); manos(q,(-.42,-.08,.05),(.42,-.08,.05))
        K.va(t/d,((.35,1.3,.80),(0,-1.6,.88),40),((.15,.75,.78),(0,-1.6,.92),42),(0,-1.7,.9),4,t=t,mano=.005)
    return an
@toma('E31')
def _(d):
    TARDE(4.9); fondo_sur(); relleno_n(1.15,1.8); K=Cam(); b,s=berta_sentada(180); g=L_(.20,-1.85,172); m=D_(-.52,-1.45,176); v=voz('E31')[1][0]; w=palabra('E31','viquiriquí')
    def an(t):
        h=hb('E31',t); r=ss(w+.1,w+.4,t); f=abs(sn(t*15)); mir(g,t,1.,cab=(-3,0,6*sn(t*1.6)-14*r),cej=(.6,-.4),bo=(1.,h,.075)); manos(g,(-.31,-.10,.03),lerp((.31,-.10,.03),(.34,-.34,.30+.03*sn(t*8)),pul(t,v-.2,w+.4,.25))); mir(b,t,.4,cab=(-3-14*r+3*r*f,4*r*sn(t*7),0),cej=(.5+.5*r,-.6),bo=(1.,.9*r*(.6+.4*f),.085+.02*r)); b.parp(.9*r); b.tor.rotation_euler=(R(-5*r+2.5*r*f),0,0); manos(b,lerp((-.24,-.40,.02),(-.16,-.36,.16),r),lerp((.24,-.40,.02),(.16,-.36,.16),r)); dv(m,t,.2,(-10*r-4,0,8*sn(t*1.2)),(0,.2),14*r*abs(sn(t*9)))
        K.va(t/d,((.45,2.7,1.20),(.62,-1.6,.98),36),((.50,2.2,1.20),(.66,-1.6,1.02),36),(.8,-1.5,1.2),4.5,t=t,mano=.005)
    return an
@toma('E32')
def _(d):
    EXA[0]=.55; mundo('#8d8f86',.5); w=AN_._mur('MuLi','#8fb0a8','#a8c4ba','#5f7f78',peso=.5); bl('PaC',(0,.55,1.6),(6,.2,3.4),w,None,0); malla('PisC',[(-4,-5,0),(4,-5,0),(4,3,0),(-4,3,0)],[(0,1,2,3)],RL.simple('BaldosaN','#8a4c34','#a9674a',1.6,.7,None,.4,.01).m,None,None,False); g=repisa(0,.22,0,caracolito=True,z=.35); area((-2.4,-2.4,2.6),(0,.2,1.3),190,1.1,'#ffcf94'); area((2.4,-2.8,2.),(0,.2,1.2),50,2.4,'#bcd0ff'); ti=tapita(None,(0,0,0),.80); K=Cam(); l=L_(.98,-.10,-28,.03) if 0 else None
    def an(t):
        u=ss(.0,.35,t); ti.location=(.27,.17-.50*(1-u),.35+.4825+.174+.04*(1-u)); ti.rotation_euler=(R(80),0,R(5*(1-u)+3*math.exp(-max(0,t-.35)*6)*sn(t*30)*(t>.35))); K.va(t/d,((.05,-2.35,1.36),(.0,.2,1.12),34),((.0,-1.95,1.34),(.0,.2,1.10),34),(0,.1,1.2),5,t=t,mano=.003)
    return an
