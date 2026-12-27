"""La piedra que camina: 35 tomas."""
from motor_p import *
W1=.62
C_=[(26,150),(10,95),(-9,62),(-11,40),(1.5,25),(5.2,15.5),(1.2,9.2),(-2.5,5.2),(-1.9,1.7),(.2,-.2),(.42,-1.5),(.12,-2.3),(0,-2.6)]
def solo(rt,p,cen=None,w=W1,n=800,**k):
    """suelo con el rastro que va creciendo detrás de la piedra"""
    return Suelo([(rt,w)],cen=cen or p,n=n,**k)
def w_(id_,s): return palabra(id_,s)
@toma('P01')
def p01(D):
    ex=luz('oro'); S_=solo(C_+[(-.05,-3.3)],(0,-3.0)); t_=tito(); gr=Grava(); ar=Arena((0,-3.2,0),n=40); L=S_.largo(0); piedritas(S_,14,3,0,2,4.5,5,(.04,.16),[(0,-2.8,1.)]); c=Cam()
    def f(t):
        q=L-.78+tiron(t,.42); x,y,r=desliza(S_,0,t_,q); S_.avanza([q-.02]); gr(t,(x,y,0),r); ar(t,1,[((x,y,.35),.5)]); cara(t_,t,a=.30,b=.3,mx=.05,mz=.2,al=.1,en=.45,son=-.15,an=.30,zb=.22,pp=(1.1,)); mata(t_,t,1.5)
        c.va(t/D,((-.30,-5.15,1.16),(.05,-2,.56),32),((-.22,-5.05,.92),(.03,-2,.55),36),(x,y-.3,.35),4.5,mano=.006,t=t)
    f.suelo=S_; return sale(f,ex)
@toma('P02')
def p02(D):
    ex=luz('oro'); S_=solo(C_+[(-.05,-3.3)],(0,-2.8)); t_=tito(); ar=Arena((0,-3.4,0),n=50); L=S_.largo(0); c=Cam()
    def f(t):
        q=L-.62+tiron(t,.10); x,y,r=desliza(S_,0,t_,q,gz=-24); S_.avanza([q-.02]); ar(t,1,[((x,y,.35),.55)]); k=ss(.5,1.1,t); cara(t_,t,a=.30-.22*k,b=.2,mx=-.55*k,mz=.45*k,al=.1+.7*k,en=.35-.8*k,son=-.1+.7*k,an=.30,zb=.24,pp=(.35,)); mata(t_,t,1.4)
        c.va(t/D,((.16,-4.62,.66),(.02,-2.6,.39),38),((.06,-4.48,.62),(.0,-2.6,.34),42),(x,y-.3,.4),2.8,mano=.005,t=t)
    f.suelo=S_; return sale(f,ex)
@toma('P03')
def p03(D):
    ex=luz('oro'); S_=solo(C_,(0,-2.9)); t_=tito(); ar=Arena((0,-3.4,0),n=30); piedritas(S_,8,9,0,-1,3,2.4,(.04,.14),[(0,-2.6,1.)]); c=Cam()
    def f(t):
        S_.avanza([99]); x,y=0,-2.6; ar(t,1,[((x,y,.35),.6)]); t_.pon(x,y,-.034,0,0,.8*sn(t*2)); k=ss(w_('P03','piedra')+.35,w_('P03','piedra')+.5,t); dice('P03',t,t_,a=.34,b=.32,mx=0,mz=.05,al=-.3+.9*k,en=0,di=.9*k,son=0,an=.28,zb=.23,pp=(.15,w_('P03','piedra')+.62)); mata(t_,t)
        c.va(t/D,((.0,-4.75,.50),(0,-2,.52),35),((.0,-4.62,.48),(0,-2,.52),35),(x,y-.3,.4),3.2)
    f.suelo=S_; return sale(f,ex)
@toma('P04')
def p04(D):
    ex=luz('dia',rot=228); y0=-1.2; H=[(-.95,-.75,0),(.05,.45,1),(-2.05,1.3,2)]; rt=[[(x+a+.10*sn(1.3*x+k),y) for x in np.linspace(34,-7,22)] for a,y,k in H]
    S_=Suelo([(q,w) for q,w in zip(rt,(.62,.68,.52))],cen=(-.6,-.4),n=800); T=[tito(),nana(),beto()]; G_=[Grava(16,i+2) for i in range(3)]; Ls=[S_.largo(k) for k in range(3)]; q0=[np.argmin(abs(S_.T[k][2][:,0]-H[k][0]-.6))*.02 for k in range(3)]; c=Cam()
    def f(t):
        Q=[]
        for k,(p,g) in enumerate(zip(T,G_)): q=q0[k]+tiron(t+.17*k,(.42,.36,.50)[k],(1.5,1.25,1.8)[k]); x,y,r=desliza(S_,k,p,q,t,gz=(46,40,52)[k]); g(t,(x,y,0),r); Q.append(q-.02)
        S_.avanza(Q); cara(T[0],t,a=.2,b=.2,mx=.2*sn(t*1.1),mz=.1,al=.3,en=.3,son=.35,an=.30,pp=(.9,2.8)); cara(T[1],t,a=.42,b=.3,mx=-.2,al=-.2,son=.5,an=.26,pp=(1.7,)); cara(T[2],t,a=.0,b=.0,mx=-.3,mz=.1,al=.7,en=-.4,son=.8,ab=.3,an=.24,zb=.2,pp=(.5,2.3)); mata(T[0],t,1.3); x=T[0].root.location[0]
        u=t/D; c.va(u,((.15,-4.9,.92),(-.55,-.1,.62),42),((-1.20,-4.9,.84),(-1.70,-.1,.60),42),(x,-.7,.4),5,lin_=True,mano=.005,t=t)
    f.suelo=S_; return sale(f,ex)
@toma('P05')
def p05(D):
    ex=luz('dia',rot=228); H=[(-.42,-2.8),(.80,-1.7),(-.42,-.2)]; rt=[[(x0+(.9-.3*k)*sn(.35*max(0,y-y0-.5)),y) for y in np.linspace(y0+30,y0-1.4,20)] for k,(x0,y0) in enumerate(H)]
    S_=Suelo([(q,w) for q,w in zip(rt,(.62,.68,.52))],cen=(0,-2.4),n=800); T=[tito(),nana(),beto()]; g=turista(1.62); g.root.location=(.95,3.6,0); q0=[S_.largo(k)-1.4 for k in range(3)]; tv=w_('P05','nadie'); cu=bl('CamF',(0,-.36,.12),(.20,.11,.14),mat('CamN','#22242a',.4),g.tor,.02); cil('CamL',(0,-.44,.12),.05,.07,mat('CamN','#22242a',.4),g.tor,rot=(R(90),0,0)); g.mano(-1,(-.165,-.36,.12)); g.mano(1,(.165,-.36,.12)); c=Cam()
    def f(t):
        s=min(t,tv+.10); Q=[]; fr=t>tv+.10; k=ss(tv-.12,tv+.10,t)
        for i,p in enumerate(T): q=q0[i]+tiron(s+.15*i,(.55,.48,.62)[i],(1.5,1.3,1.8)[i]); desliza(S_,i,p,q,t,gz=(0,-6,8)[i]); Q.append(q-.02)
        S_.avanza(Q); z=t-tv-.1; mx=(.95 if (z%1.1)<.55 else -.75) if z>.35 else .0
        cara(T[0],t,a=.2-.2*k,b=.1,mx=mx if fr else 0,mz=.1,al=.3+.7*k,en=.3-.3*k,son=.5*(1-k),ab=.0,an=.30-.12*k); cara(T[1],t,a=.4-.35*k,b=.2,mx=mx*.9,al=.8*k,son=.3-.3*k,an=.26-.1*k); cara(T[2],t,a=0,mx=-mx*.9,al=.6,en=-.4,son=.6-.6*k,ab=.3*(1-k),an=.24-.1*k,zb=.2); mata(T[0],t,1-.8*k)
        w=180-150*ss(tv-.35,tv+.12,t); g.root.rotation_euler[2]=R(w); g.cab.rotation_euler=(R(3),0,R(-26*ss(tv-.45,tv,t)*(1-ss(tv+.3,tv+.9,t))+10*sn(t*2)*ss(tv+.9,tv+1.2,t))); g.mira(-.5,-.4); g.cejas(.6,0); g.boc(-.2,.0,.045)
        c.va(t/D,((-.05,-6.1,.95),(.10,-1,.86),31),((-.05,-5.95,.92),(.10,-1,.88),31.5),(0,-2.9,.4),6,mano=.004,t=t)
    f.suelo=S_; return sale(f,ex)
def rosa_set(cen=(0,-3.0),**k): ex=luz('rosa',isl=(-190,620,54)); S_=Suelo([],cen=cen,n=700,**k); piedritas(S_,14,21,0,0,4,4,(.04,.18),[(0,-2.7,1.)]); return ex,S_
@toma('P06')
def p06(D):
    ex,S_=rosa_set(); r=rosa(); c=Cam(); ar=Arena((0,-3.6,0),n=24,vel=2.2)
    def f(t):
        r.pon(.02,-2.7,-.004,-10+6*sn(t*.7),0,-3+1.5*sn(t*1.2),1.05); cara(r,t,a=.14,b=.14,mx=-.35+.6*ss(1.2,1.9,t),mz=.35-.3*ss(1.2,1.9,t),al=.4,en=-.3,son=.7+.2*ss(1.3,2,t),an=.29,pp=(1.15,2.7)); flor(r,t,1.); ar(t,1,[((0,-2.7,.35),.6)])
        c.va(t/D,((.75,-6.4,.42),(.0,-2,.98),33),((.16,-5.2,.52),(.0,-2,.60),34),(0,-2.95,.35),4,mano=.004,t=t)
    f.suelo=S_; return sale(f,ex)
@toma('P07')
def p07(D):
    ex,S_=rosa_set(); r=rosa(); c=Cam(); tw=w_('P07','guiñ')+.10
    def f(t):
        k=ss(tw,tw+.12,t)*(1-ss(tw+.62,tw+.80,t)); r.pon(.02,-2.7,-.004,-8,0,-3-5*k,1.05); r.par and cara(r,t,a=.10,b=.12,mx=-.1,mz=.05,al=.3+.2*k,en=-.25,di=-.5*k,son=.7+.35*k,an=.30,a2=.10+.90*k); flor(r,t,.7)
        c.va(t/D,((.10,-4.72,.52),(.0,-2,.47),39),((.08,-4.55,.52),(.0,-2,.46),41),(0,-2.95,.4),3.2)
    f.suelo=S_; return sale(f,ex)
@toma('P08')
def p08(D):
    ex,S_=rosa_set(); r=rosa(); c=Cam(); ar=Arena((0,-3.3,0),(2.6,1.2,1.2),150,vel=7,c='#c99a6c')
    def f(t):
        g=pul(t,.0,D-.8,.15,.6); r.pon(.02,-2.7,-.004,-8,0,-3-3*g,1.05); z=.5+.5*sn(t*26); k=g*(.55+.45*z); cara(r,t,a=.10+.25*g,b=.12+.3*g,mx=-.1,mz=-.1,al=-.6*g,en=.7*g,di=-.4*g,son=.7-1.5*g,an=.30-.06*g,a2=min(1,.10+.9*k)); flor(r,t,1+5*g); r.flor.rotation_euler[1]+=R(-22*g); ar(t+1,g,[((0,-2.7,.38),.62)])
        c.va(t/D,((.04,-4.95,.56),(.0,-2,.58),37),((.04,-4.90,.56),(.0,-2,.58),37),(0,-2.95,.4),3.6,mano=.010*g,t=t*2)
    f.suelo=S_; return sale(f,ex)
@toma('P09')
def p09(D):
    ex=luz('oro',rot=232); rt=[(x,-2.4+.18*sn(1.1*x)) for x in np.linspace(-26,7,24)]; S_=solo(rt,(0,-2.5)); t_=tito(1.); gr=Grava(46,4,r=(.008,.024)); q0=float(np.argmin(abs(S_.T[0][2][:,0]+1.5)))*.02; piedritas(S_,20,12,1,0,6,4,(.05,.2),[]); c=Cam()
    def f(t):
        v=1.35; q=q0+tiron(t,v,2.6,.5); x,y,r=desliza(S_,0,t_,q,gz=-64,wob=2.6,rx=5); S_.avanza([q-.02]); gr(t,(x,y,0),r); cara(t_,t,a=.12,b=.25,mx=.35,mz=.1,al=.1,en=.75,son=.9,ab=.42,an=.34,zb=.26); t_.mata.rotation_euler=(R(6*sn(t*19)),R(-46+7*sn(t*23)),0)
        c.va(t/D,((-1.35,-6.1,.62),(-1.40,-1.6,.58),43),((-1.35+v*D*.98,-6.1,.62),(-1.40+v*D*.98,-1.6,.58),43),(x,y-.3,.4),4.5,lin_=True,mano=.010,t=t*2)
    f.suelo=S_; return sale(f,ex)
@toma('P10')
def p10(D):
    ex=luz('oro'); S_=solo(C_,(0,-2.9)); t_=tito(); ar=Arena((0,-3.0,0),(4,2.4,2.4),150,vel=6.5); ta=w_('P10','antes')-.05; tb=voz('P10')[0][1]+.12; c=Cam()
    def f(t):
        g=ss(ta,ta+.35,t)*(1-ss(tb,tb+.28,t)); e=1+2.35*g+.22*g*sn((t-ta)*20)*math.exp(-max(0,t-ta-.2)*7); t_.pon(0,-2.6+.55*(e-1),-.034*(1-g)-.012*g,-4+4*g,0,1.2*sn(t*3)*(1-g),e); S_.avanza([99]); po=ss(tb+.2,tb+.35,t)
        cara(t_,t,a=.16+.10*g+.2*po,b=.2,mx=.35*(1-g)*(1-po),mz=-.2*g+.15*po,al=-.2+.6*g-.2*po,en=-.4*(1-g)+.25*g-.5*po,son=-.3+1.2*g-.6*po,an=.30+.04*g,pp=(.5,)); mata(t_,t,2.2*(1-g)+.5); ar(t,1,[((0,-2.6+.55*(e-1),.35*e),.60*e)])
        k=g; c.pon(V((-.2,-5.0,.95)).lerp(V((-.3,-6.2,.55)),k),V((0,-2,.62)).lerp(V((0,-1,1.35)),k),31-3*k,(0,-2.95,.4),5)
    f.suelo=S_; return sale(f,ex)
@toma('P11')
def p11(D):
    ex=luz('oro'); S_=solo(C_,(0,-2.9)); t_=tito(); ar=Arena((0,-3.0,0),(3,1.6,1.5),60,vel=6); m=mat('GraGris','#a2a6a4',1); g=random.Random(8); O=[]
    for i in range(70): a,z=g.uniform(-1.2,1.2),g.uniform(.25,.62); o=esfera('Grano',(0,0,-99),g.uniform(.007,.018),m,nu=7,nv=5); O.append((o,g.random(),a,z,g.uniform(.8,1.3)))
    c=Cam()
    def f(t):
        t_.pon(0,-2.6,-.034,8,0,-2+1.0*sn(t*9)*.5); S_.avanza([99]); k=ss(.5,1.,t); cara(t_,t,a=.02,b=.02,mx=.75*k,mz=.55*k,al=.9,en=-.8,son=-.6,ab=.0,an=.24,zb=.22,pp=(.35,1.7)); mata(t_,t,3.); ar(t,1,[((0,-2.6,.35),.6)])
        for o,f0,a,z,v in O:
            u=((t*.95+f0)%1); o.location=(.40+.05*a+1.9*u*v,-2.72+.25*a*u-.1*a,z+.28*u*v-.25*u*u) if u>.02 else (0,0,-99)
        c.va(t/D,((-.30,-4.55,.70),(.08,-2.4,.45),38),((-.22,-4.38,.68),(.10,-2.4,.40),40),(0,-2.95,.4),3)
    f.suelo=S_; return sale(f,ex)
@toma('P12')
def p12(D):
    ex=luz('dia',rot=215); S_=solo(C_,(0,-2.9)); t_=tito(1.25); a=bata('Cien1','#c98a5e','#3a2a22',fleco,1.30); b=bata('Cien2','#8a5a3c','#1f1614',mono,1.22); a.root.location=(-1.04,-2.80,0); a.root.rotation_euler[2]=R(24); b.root.location=(1.02,-1.95,0); b.root.rotation_euler[2]=R(-24); l=lupa(None,.21); ta_=bl('TabC',(0,0,0),(.30,.03,.40),mat('Tabl','#8a5a34',.6),b.tor,.01); bl('Hoja',(0,-.0205,-.01),(.26,.008,.34),mat('HojB','#fbf8ef',.9),ta_,.002); bl('Pinz',(0,-.024,.185),(.10,.02,.03),mat('PinzT','#8e9298',.3,metal=.9),ta_,.004)
    ta_.location=(-.05,-.40,.16); ta_.rotation_euler=(R(-28),0,0); b.mano(-1,(-.255,-.37,.15)); c=Cam()
    def f(t):
        u=t/D; t_.pon(0,-2.9,-.030,0,0,.6*sn(t*2)); S_.avanza([99]); k=ss(.7,1.25,t)*(1-.0); lx=-.44+.28*k; lz=.66-.13*k; l.location=(lx,-3.50,lz+.012*sn(t*3)); l.rotation_euler=(0,R(62),0)
        t_.parp(.42+.58*pest(t,(.45,1.6)),.3); t_.mira(-.5*(1-k)+.65*k*sn(t*1.7),.25*(1-k)); t_.cejas(-.6,.1,.5*k); t_.hab(-.4,0,.26,.24)
        ojo=t_.ojos[0][1]; ojo.scale=(1+.0*k,)*3
        mang=l.matrix_basis@V((0,0,-.375)); bpy.context.view_layer.update(); iv=a.tor.matrix_world.inverted(); a.cad.rotation_euler=(R(22),0,0); bpy.context.view_layer.update(); iv=a.tor.matrix_world.inverted(); 
        gm=iv@(l.matrix_basis@V((0,0,-.350))); fm=(gm-V((.185*a.w,0,.355))).normalized(); a.mano(1,gm-fm*.062,(.3,.4,-.8)); a.mano(-1,(-.34,-.08,.03)); a.cab.rotation_euler=(R(10+3*sn(t*2)),0,R(-6)); a.mira(.5,-.6); a.cejas(.5,.4); a.boc(-.2,.35*(sn(t*2.2)>.6),.04)
        b.cad.rotation_euler=(R(8),0,0); b.mano(1,(.17+.018*sn(t*17),-.52,.19+.012*sn(t*23)),(.6,.2,-.7)); b.cab.rotation_euler=(R(14+5*sn(t*1.4)),0,R(8)); b.mira(-.3,-.7); b.cejas(-.2,.5); b.boc(-.3,0,.05)
        c.va(u,((-.03,-7.2,.95),(-.13,-2,1.00),30.5),((-.02,-6.95,.84),(-.15,-2,.92),30.5),(0,-3.2,.4),6)
    f.suelo=S_; return sale(f,ex)
def helada(cen=(0,-2.6),dx=.35,n=700):
    from shapely.geometry import LineString,Point; from shapely.affinity import scale as esh
    rt=[(cen[0]+dx*.12*u*u,cen[1]-1.0+u) for u in np.linspace(1.75,0,8)]; S_=Suelo([(rt,.60)],cen=(cen[0],cen[1]-.4),n=n,mojado=.55); charco(); L=S_.largo(0); q0=L-1.0; x,y,r=S_.en(0,q0); Q=S_.T[0][2]; Q=Q[:int(q0/.02)]
    h=hielo(S_,(0,14.),(20,22),LineString([tuple(q) for q in Q[::6]]).buffer(.36).union(esh(Point(x,y).buffer(.47),1,.92)),cel=.62); return S_,h,q0,(x,y)
@toma('P13')
def p13(D):
    ex=luz('hielo',isl=(-150,540,48)); S_,h,q0,(x,y)=helada(); t_=tito(); c=Cam()
    def f(t):
        desliza(S_,0,t_,q0,dz=0); S_.avanza([q0-.02]); cara(t_,t,a=.1,b=.05,mx=.3,mz=.5,al=.6,en=-.3,son=.2,an=.24); mata(t_,t)
        c.va(t/D,((1.2,-7.4,1.9),(.1,2,.80),30),((.8,-6.4,1.35),(.05,1,.75),31),(x,y,.3),8)
    f.suelo=S_; return sale(f,ex)
@toma('P14')
def p14(D):
    ex=luz('noche'); luna_((-165,900,345),34); S_,h,q0,(x,y)=helada(); t_=tito(); c=Cam()
    def f(t):
        z=sn(t*62)*.006; desliza(S_,0,t_,q0,dz=0); t_.root.location[0]+=z; S_.avanza([q0-.02]); cara(t_,t,a=.02,b=.1,mx=-.1,mz=-.35,al=.7,en=-.8,son=-.1+.1*sn(t*60),ab=.16+.07*(sn(t*60)>0),an=.27,zb=.24,pp=(.8,)); mata(t_,t,.3)
        c.va(t/D,((.24,y-2.35,.72),(.02,y+.6,.50),31),((.16,y-2.15,.68),(.02,y+.6,.50),32),(x,y-.3,.35),4)
    f.suelo=S_; return sale(f,ex)
@toma('P15')
def p15(D):
    ex=luz('hielo',isl=(-150,540,48)); S_,h,q0,(x0,y0)=helada(); t_=tito(); c=Cam(); g=random.Random(3); mh=mat('Astilla','#f2f8ff',.1,coat=.6,alfa=.75); As=[(malla('Astilla',[(-.05,0,0),(.045,-.012,0),(.0,.05,0),(0,.01,.012)],[(0,1,2),(0,1,3),(1,2,3),(2,0,3)],mh,None,None,False,esc=g.uniform(.6,1.5)),(-1 if _%2 else 1)*(.72+.10*_),((_*5)%9)/9) for _ in range(8)]
    def f(t):
        q=q0+tiron(max(0,t-.15),.24,1.2,.6); x,y,r=desliza(S_,0,t_,q,dz=0); S_.avanza([q-.02]); h.location=(x-x0,y-y0,0); k=ss(.2,.6,t); cara(t_,t,a=.02,b=.0,mx=.2+.4*sn(t*2.2),mz=-.35+.5*k,al=.8,en=-.4,son=.7,ab=.15+.4*k,an=.28,zb=.27,pp=(1.7,)); mata(t_,t,1.6)
        for o,a,f0 in As: u=((t*1.1+f0)%1); d=V((sn(a),-cs(a),0)); o.location=(x+d.x*(.50+.35*u),y+d.y*(.46+.35*u),.12+.55*u-.50*u*u) if t>.3 and u<.93 else (0,0,-99); o.rotation_euler=(u*6,a*3,u*4)
        c.va(t/D,((.55,y0-2.75,.98),(.05,y0+.5,.50),29),((.30,y0-2.85,.74),(.02,y0+.1,.46),30),(x,y-.3,.35),5,mano=.004,t=t)
    f.suelo=S_; return sale(f,ex)
@toma('P16')
def p16(D):
    ex=luz('rosa',isl=(-190,620,54)); S_=solo(C_,(0,-2.9)); t_=tito(); c=Cam(); ar=Arena((0,-3.4,0),n=24,vel=2.)
    def f(t):
        S_.avanza([99]); k=ss(.75,1.15,t); t_.pon(0,-2.6,-.034,-6+8*k,0,3*sn(t*1.6)); cara(t_,t,a=.30-.05*k,b=.12+.35*k,mx=.1-.6*k,mz=.1+.5*k,al=.1+.6*k,en=-.35*k,son=.3+.85*k,an=.28+.07*k,zb=.25,pp=(.35,2.0)); mata(t_,t,.8); ar(t,1,[((0,-2.6,.35),.6)])
        c.va(t/D,((-.10,-4.75,.52),(0,-2,.54),36),((-.06,-4.50,.52),(0,-2,.54),39),(0,-2.95,.4),3)
    f.suelo=S_; return sale(f,ex)
@toma('P17')
def p17(D):
    ex=luz('dia',isl=(150,560,50)); S_=solo(ruta(0,-2.6,-2.2,140,1.1,4),(0,-3.0),w=.98); S_.avanza([99]); t_=tito(1.6); t_.mata.scale=(.8,)*3; m0=V(t_.mata.location); m1=V((.255,.03,t_.arriba(.255,.03)-.004)); g=turista(); g.root.location=(0,-2.42,0); g.root.rotation_euler[2]=R(180); g.cab.rotation_euler=(R(6),0,R(10)); t_.pon(0,-2.6,-.034,0,0,0,1.6); bpy.context.view_layer.update()
    f_=lambda o: BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons]); b=f_(t_.o); zf=.9
    while zf>.3:
        g.cad.location=(0,0,zf); bpy.context.view_layer.update()
        if any(b.overlap(f_(o)) for o in g.tor.children if o.name.startswith(('Pompi','Cuer'))): break
        zf-=.006
    zf+=.010; ts=w_('P17','sent')+.12; c=Cam()
    def f(t):
        u=ss(ts-.62,ts,t); u=u**1.4; h=math.exp(-max(0,t-ts)*9)*(t>ts); sienta(g,u,zf+.0); g.cad.location[2]+=.02*h*abs(sn((t-ts)*22)); a=ss(ts-.10,ts+.02,t)
        e=1.6; t_.pon(0,-2.6,-.034,0,0,0,e); t_.mata.location=m0.lerp(m1,ss(ts-.45,ts-.2,t))+V((0,.10,.05))*math.sin(math.pi*ss(ts-.45,ts-.2,t)); t_.mata.rotation_euler=(R(8*ss(ts-.45,ts-.2,t)),R(62*ss(ts-.45,ts-.2,t)+3*sn(t*5)),0)
        s1=ss(ts-.5,ts-.25,t); d=ss(ts+.45,ts+.75,t); cara(t_,t,a=.25*(1-s1)+0*s1+.52*d,b=.1+.25*d,mx=.0+.55*d*0,mz=.85*s1*(1-a)+.1*(1-a),al=.2+.45*s1-1.35*d,en=-.5*s1*(1-d)+.1*d,son=.2-1.0*a,ab=.22*a*(1-d),an=.24)
        for s,_a in((-1,0),(1,0)): g.mano(s,(s*(.30+.05*(1-u)),-.30*u-.06*(1-u),.16*u+.06*(1-u)))
        c.va(t/D,((-.10,-7.3,.74),(.10,-2,1.16),32),((-.06,-6.9,.70),(.06,-2,1.10),32.5),(0,-3.1,.5),6,mano=.03*h,t=t*4)
    f.suelo=S_; return sale(f,ex)
@toma('P18')
def p18(D):
    ex=luz('dia',isl=(150,560,50)); S_=solo(C_,(0,-2.9)); S_.avanza([99]); t_=tito(1.25); t_.mata.location=(.255,.03,t_.arriba(.255,.03)-.004); t_.mata.scale=(.8,)*3; t_.pon(0,-2.6,-.034,0,0,0,1.25); k=cuervo(); k.root.scale=(.92,)*3; cx,cy=-.02,.03; zz=max(t_.arriba(cx+a*.052*.74+b*.03,cy+q) for a in(-1,1) for b in(-1,0,1) for q in(-.07,-.03,0,.03,.06)); k.root.parent=t_.root; k.root.location=(cx,cy,zz+.004); k.root.scale=(.74,)*3; k.root.rotation_euler[2]=R(180)
    piso_=lambda x,y: [t_.arriba(x+a*.052*.74+b*.022,y+q) for a in(-1,1) for b in(-1,0,1) for q in(-.05,-.015,.02)]
    cx,cy=min(((x,y) for x in np.arange(-.10,.081,.02) for y in np.arange(-.08,.101,.02)),key=lambda q:max(piso_(*q))-min(piso_(*q))+.02*abs(q[0]+.02))
    f_=lambda q: BVHTree.FromPolygons([q.matrix_world@v.co for v in q.data.vertices],[tuple(w.vertices) for w in q.data.polygons]); patas=[q for q in k.root.children if q.name.startswith('DeC')]; zz=max(piso_(cx,cy))+.03
    izq=np.mean(piso_(cx,cy)[:9]); der=np.mean(piso_(cx,cy)[9:]); k.root.rotation_euler[1]=-math.atan2(der-izq,.077)
    k.root.location=(cx,cy,zz); bpy.context.view_layer.update(); b_=f_(t_.o)
    while zz>-1 and len({q.name for q in patas if b_.overlap(f_(q))})<4: zz-=.001; k.root.location=(cx,cy,zz); bpy.context.view_layer.update()
    zz-=.003; k.root.location=(cx,cy,zz); print('CUERVO',cx,cy,round(zz,3),round(max(piso_(cx,cy)),3),round(max(piso_(cx,cy))-min(piso_(cx,cy)),3),R(1) and math.degrees(k.root.rotation_euler[1]),flush=True)
    tp=w_('P18','peores')-.05; N=26; mb=mat('Blanco','#fbfaf2',.35,coat=.5); M=malla('Plop',np.zeros((N*8,3)),rejilla(N,8),mb,t_.g); W,Hh=t_.W,t_.Hh; x0=.02; zt=Hh*.90; c=Cam()
    def plop(u):
        if u<=0: M.hide_render=True; return
        M.hide_render=False; v=[]
        for j in range(8):
            for i in range(N): a=tau*i/N; q=(.050+.012*sn(3*a+1)+.008*sn(5*a))*min(1,u*3)*j/7; L_=.085*ss(.1,1,u)*max(0,-sn(a))**2.2*(1 if abs(cs(a))<.75 else 0); X=x0+q*cs(a); Z=zt+q*sn(a)-L_*j/7; v.append((X,t_.sup(X,Z)-.0045*(1-(j/7)**4)-.001,Z))
        M.data.vertices.foreach_set('co',np.array(v).ravel()); M.data.update()
    def f(t):
        a=ss(tp-.45,tp-.15,t)*(1-ss(tp+.12,tp+.35,t)); k.cu.rotation_euler=(R(-24+26*a),0,0); k.root.location[2]=zz; k.cab.rotation_euler=(R(6*a),0,R(150*0+20*sn(t*1.8)*(t<tp-.5)+18*ss(tp+.3,tp+.5,t))); plop(ss(tp,tp+.8,t)); d=ss(tp+.05,tp+.12,t); e=ss(tp+.55,tp+.8,t)
        cara(t_,t,a=.30-.3*d+.55*e,b=.25,mx=0,mz=.8*(1-d)*ss(.2,.5,t)+.6*d*(1-e)+.0*e,al=-.2+.9*d-1.2*e,en=-.3*d+.2*e,son=-.4-.3*d,an=.26); t_.mata.rotation_euler=(R(8),R(62+3*sn(t*4)),0)
        c.va(t/D,((.0,-5.75,.78),(0,-2,.86),33),((.0,-5.35,.72),(0,-2,.80),34),(0,-3.0,.5),5)
    f.suelo=S_; return sale(f,ex)
@toma('P19')
def p19(D):
    ex=luz('oro'); S_=solo(C_,(0,-2.9)); S_.avanza([99]); t_=tito(); tp=w_('P19','parpad')+.12; c=Cam()
    def f(t):
        k=ss(tp,tp+.22,t); t_.pon(0,-2.6,-.034,0,0,0); cara(t_,t,a=.14+.86*k,b=.05+.3*k,mx=0,mz=0,al=.1-.2*k,son=.3,an=.28); mata(t_,t,.6)
        c.va(t/D,((.0,-4.35,.50),(0,-2,.32),43),((.0,-4.05,.50),(0,-2,.20),47),(0,-2.95,.5),2.8)
    f.suelo=S_; return sale(f,ex+0)
def duerme(ini,vel,D,cam0,cam1,foco,cara_r=None,giro=9.):
    """la noche en que Rosa pasó por detrás de Tito dormido"""
    ex=luz('noche',isl=None); RB=[(x,-.98-.08*sn(.8*x)) for x in np.linspace(9,-6,20)]; S_=Suelo([([(x-.32,y-.15) for x,y in C_],.60),(RB,.55)],cen=(0,-2.4),n=800); t_=tito(); r=rosa(); q0=float(np.argmin(abs(S_.T[1][2][:,0]-ini)))*.02; c=Cam(); w=lib.S.world; g=G.__new__(G); g.t=w.node_tree
    tc=next(n for n in g.t.nodes if n.type=='TEX_COORD'); mp=g.nd('ShaderNodeMapping'); mp.vector_type='POINT'; L=[l.to_socket for l in g.t.links if l.from_node==tc and l.to_node.type!='SEPXYZ']; g.t.links.new(tc.outputs['Generated'],mp.inputs[0]); [g.t.links.new(mp.outputs[0],s) for s in L]; ar=Arena((0,-2.6,0),n=30,vel=3.,c='#6a6a8c')
    def f(t):
        mp.inputs['Rotation'].default_value=(R(giro*t),0,R(giro*.6*t)); br=sn(tau*t/2.2); t_.pon(-.32,-2.75,-.034,10,0,3); t_.root.scale=(1+.008*br,1+.008*br,1+.014*br); cara(t_,t,a=1,b=.3,al=.05,en=-.2,son=.15,ab=.20+.14*br,an=.13,zb=.24); mata(t_,t,.5)
        q=q0+tiron(t,vel,1.4,.7); x,y,rr=desliza(S_,1,r,q,gz=38); S_.avanza([999,q-.02]); (cara_r or (lambda r,t:cara(r,t,a=.08,b=.1,mx=-.55,mz=.15,al=.4,en=-.4,son=.4,an=.24,pp=(1.0,2.6))))(r,t); flor(r,t,1.2); ar(t,1,[((-.32,-2.75,.35),.6),((x,y,.35),.6)])
        c.va(t/D,cam0,cam1,foco,6)
    f.suelo=S_; return sale(f,ex)
@toma('P20')
def p20(D): return duerme(1.95,3.75/D,D,((.10,-5.55,1.62),(.06,-2,.50),33),((.06,-5.40,1.56),(.04,-2,.50),33.5),(-.3,-3.0,.4),giro=11)
@toma('P28')
def p28(D): return duerme(.95,.42,D,((.20,-5.2,1.20),(.0,-2,.42),33),((.14,-5.0,1.12),(.0,-2,.42),34),(.2,-1.8,.4),giro=3)
@toma('P21')
def p21(D):
    ex=luz('alba',isl=(-120,520,46)); S_=solo(C_+[(-.05,-3.4)],(0,-3.0)); t_=tito(); gr=Grava(); L=S_.largo(0); tl=w_('P21','lleg')+.25; v=.62; q1=L-.78; piedritas(S_,12,31,0,1,4,4,(.04,.16),[(0,-2.8,1.1)]); c=Cam()
    def f(t):
        q=q1-v*max(0,tl-t)+(.10*sn(max(0,tl-t)*9)*0); q=q1-(v*(tl-t) if t<tl-.25 else v*.5*(max(0,tl+.25-t))**2/.5); x,y,r=desliza(S_,0,t_,q,rx=6*math.exp(-abs(t-tl)*9)*(t>tl-.3)); S_.avanza([q-.02]); gr(t,(x,y,0),r,1 if t<tl else 0); k=ss(tl,tl+.35,t); cara(t_,t,a=.38-.32*k,b=.35-.3*k,mx=-.05,mz=.1+.3*k,al=-.1+.9*k,en=.5-.9*k,son=-.2+1.1*k,ab=.12+.35*k,an=.28,zb=.26,pp=(.5,)); mata(t_,t,1.)
        c.va(t/D,((-.36,-5.3,1.00),(.10,-2,.56),37),((-.18,-5.1,.78),(.04,-2,.56),36),(x,y-.3,.35),4.5,mano=.004,t=t)
    f.suelo=S_; return sale(f,ex)
@toma('P22')
def p22(D):
    ex=luz('alba'); S_=solo(C_,(0,-2.9)); S_.avanza([99]); t_=tito(); a=w_('P22','pein'); b=w_('P22','respir'); d=w_('P22','dije'); c=Cam()
    def f(t):
        s=pul(t,a-.05,a+.55,.08); p=ss(a+.25,a+.55,t); i=ss(b,b+.45,t)*(1-ss(b+.6,b+.95,t)); t_.pon(0,-2.6,-.034,0,0,9*s*sn((t-a)*24)); e=1+.05*i; t_.root.scale=(e*1.01,e,1+.07*i); cara(t_,t,a=.12+.88*max(s*.9,ss(b,b+.15,t)*(1-ss(b+.7,b+.9,t))),b=.2,mx=0,mz=.1+.8*(p*(1-ss(b-.15,b,t))),al=.2+.6*i,en=-.3,son=.4+.2*p-.5*i,ab=0,an=.28-.10*i,zb=.25)
        t_.mata.rotation_euler=(R(16*s*sn((t-a)*24)+6*(1-p)*sn(t*5)-4*p),R((-9+8*sn(t*4))*(1-p)+34*p),0)
        c.va(t/D,((.0,-4.75,.56),(0,-2,.52),36),((.0,-4.55,.54),(0,-2,.49),38),(0,-2.95,.4),3)
    f.suelo=S_; return sale(f,ex)
@toma('P23')
def p23(D):
    ex=luz('alba'); S_=solo(C_,(0,-2.9)); S_.avanza([99]); t_=tito(); c=Cam()
    def f(t):
        k=ss(.0,.15,t); t_.pon(0,-2.6,-.034,0,-5*k,2*sn(t*2.2)); dice('P23',t,t_,a=.02,b=.02,mx=0,mz=.12,al=.8,en=-.6,son=.95,an=.34,zb=.25); t_.mata.rotation_euler=(R(-4),R(34+4*sn(t*5)),0)
        c.va(t/D,((.0,-4.30,.52),(0,-2,.38),42),((.0,-4.12,.52),(0,-2,.36),44),(0,-2.95,.4),2.8)
    f.suelo=S_; return sale(f,ex)
@toma('P24')
def p24(D):
    ex=luz('alba',rot=205); R2=[(x,y) for x,y in [(.55,-.4),(.75,1.0),(.2,3.2),(-1.1,6.5),(-.6,11),(2.4,19),(1.,34),(-7,70)]]; S_=Suelo([(C_[-1:]+[(-.1,-4.2),(-.3,-6.5)],.62),(R2,.55)],cen=(0,-2.0),n=800); S_.avanza([0,999]); t_=tito(); c=Cam(); mr=mat('Rama','#9a7b46',.9); bo=vac('BolaR'); g=random.Random(2)
    for i in range(34):
        a=V((g.gauss(0,1),g.gauss(0,1),g.gauss(0,1))).normalized(); b=a.orthogonal().normalized(); q=[(a*cs(w)+b*sn(w))*(.24*g.uniform(.86,1.)) for w in np.linspace(0,g.uniform(2.,4.2),9)]; tubo('RamaT',q,.0055,mr,bo,nr=18,nu=5)
    piedritas(S_,16,41,0,4,5,6,(.05,.18),[(0,-2.6,1.)]); ar=Arena((0,-1.5,0),n=40,vel=3.2)
    def f(t):
        t_.pon(0,-2.6,-.004,180+4,0,0); t_.root.location[2]=-.004; cara(t_,t,a=.1,b=.05); mata(t_,t,1.6); x=-3.4+2.35*t; bo.location=(x,1.9+.12*sn(x),.255+.16*abs(sn(x*2.1))); bo.rotation_euler=(0,x/.25,0); ar(t,1,[((0,-2.6,.35),.6)])
        k=ss(.55,1.7,t); t_.root.rotation_euler[2]=R(184+20*sn(t*1.6)*ss(.5,1.,t))
        c.va(t/D,((-.55,-5.6,1.05),(.10,0,.70),31),((-.70,-6.6,1.35),(.10,0,.78),30),(0,-2.6,.4),7)
    f.suelo=S_; return sale(f,ex)
@toma('P25')
def p25(D):
    ex=luz('alba',rot=205); R2=[(.95,-3.35),(.80,-2.2),(.55,-.4),(.75,1.0),(.2,3.2),(-1.1,6.5),(-.6,11),(2.4,19),(1.,34),(-7,70)]; S_=Suelo([(C_[-1:]+[(-.1,-4.2)],.62),(R2,.58)],cen=(.4,-2.6),n=800); S_.avanza([0,999]); t_=tito(); c=Cam(); ar=Arena((0,-2.6,0),n=30,vel=2.6)
    def f(t):
        k=ss(.3,.9,t); t_.pon(-.25,-2.55,-.004,6+22*k,0,2.5*k); cara(t_,t,a=.15,b=.1,mx=.75*k,mz=-.55*k,al=.3+.3*k,en=-.6*k,son=.6-1.0*k,an=.26,pp=(.25,1.9)); t_.mata.rotation_euler=(R(3*sn(t*5)),R(34-20*k+4*sn(t*4)),0); ar(t,1,[((-.25,-2.55,.35),.6)])
        c.va(t/D,((-.30,-5.35,1.35),(.18,-2.2,.42),30),((-.10,-5.35,1.62),(.30,-2.0,.36),31),(0,-2.8,.3),5.5)
    f.suelo=S_; return sale(f,ex)
def dos(w=.60,L0=-10,L1=30,n=620,**k):
    A=[(-.60+.55*sn(.21*y)+.25*sn(.5*y),y) for y in np.linspace(L0,L1,44)]; B=[(.52+.55*sn(.21*y)+.25*sn(.5*y+.35),y) for y in np.linspace(L0,L1,44)]; return A,B
@toma('P26')
def p26(D):
    ex=luz('alba',rot=150); B=[(1.9*sn(.16*y)+1.0*sn(.31*y+1),y) for y in np.linspace(-14,95,70)]; S_=Suelo([(B,.62)],cen=(0,16),n=560,unif=(9,27),monton=False,cel=.2); L=Suelo([],cen=(0,16),n=300,fino=6.); L.o.location[2]=-.045; piedritas(S_,46,77,0,14,8,24,(.05,.24)); c=Cam(); F_=lambda y: 1.9*sn(.16*y)+1.0*sn(.31*y+1)
    def f(t):
        u=t/D; y=-8.5+19*(u*.55+.45*sv(u)); S_.o.update_tag(); c.pon((F_(y)*.85,y,1.0+.55*u),(F_(y+6)*.9,y+7,.30+.55*u),25,(F_(y+4),y+4,0),7,roll=5*cs(.16*y))
    f.suelo=S_; return sale(f,ex)
@toma('P27')
def p27(D):
    ex=luz('alba',rot=230); A,B=dos(); S_=Suelo([(A,.60),(B,.58)],cen=(0,1),n=900,unif=(7,13),monton=False); L=Suelo([],cen=(0,0),n=300,fino=6.); L.o.location[2]=-.045; piedritas(S_,24,78,0,1,6,10,(.05,.16)); c=Cam()
    def f(t):
        u=t/D; k=sv(u); c.pon((.0,-5.6+2.2*k,5.4-1.3*k),(.0,.2+1.4*k,0),33+5*k,(0,-.5,0),12,roll=-4+4*k)
    f.suelo=S_; return sale(f,ex)
@toma('P29')
def p29(D):
    ex=luz('rosa',isl=(-190,620,54)); RA=[(-.05,-3.05),(-.35,-1.8),(-1.0,.2),(-1.2,3.),(.3,8),(2.5,17),(-2,40),(3,80)]; RB=[(16,60),(9,30),(5.2,15),(3.4,6.5),(2.2,2.2),(1.35,-.4),(.92,-1.7),(.80,-2.35)]; S_=Suelo([(RA,.62),(RB,.55)],cen=(.3,-2.6),n=800); r=rosa(); q0=S_.largo(1)-.72; c=Cam(); ar=Arena((0,-3.4,0),n=24,vel=2.2)
    def f(t):
        tl=1.05; q=q0+.62*min(1,sv(min(1,t/tl))) if t<tl else q0+.62; x,y,rr=desliza(S_,1,r,q,gz=-6*ss(tl,tl+.4,t)); S_.avanza([999,q-.02]); k=ss(tl+.1,tl+.5,t); cara(r,t,a=.1,b=.1,mx=-.7*k,mz=-.35*k+.1,al=.5,en=-.3-.5*k,son=.7-1.0*k,an=.27,pp=(tl+.15,)); flor(r,t); ar(t,1,[((x,y,.35),.6)])
        c.va(t/D,((-.10,-6.0,1.55),(.30,-2.0,.50),30),((.05,-5.7,1.35),(.34,-2.0,.48),31),(x,y-.2,.35),5.5)
    f.suelo=S_; return sale(f,ex)
@toma('P30')
def p30(D):
    ex=luz('rosa',isl=(-190,620,54)); S_=solo(C_,(0,-2.9),w=.55); S_.avanza([99]); r=rosa(); c=Cam(); ar=Arena((0,-3.4,0),n=24,vel=2.2); tb=w_('P30','buscánd')
    def f(t):
        k=ss(tb,tb+.5,t); e=ss(tb+1.0,tb+1.4,t); r.pon(0,-2.6,-.034,-4+18*sn(t*1.3)*(1-k),0,-2*k); cara(r,t,a=.10+.12*k,b=.12+.1*k,mx=.7*sn(t*1.9)*(1-k),mz=.05+.35*k,al=.5+.2*k,en=-.7-.2*k,son=-.25+.95*e,an=.25,pp=(.9,tb+.2,tb+1.2)); flor(r,t,.8); r.flor.rotation_euler[0]+=R(16*k*(1-e)); ar(t,1,[((0,-2.6,.35),.6)])
        c.va(t/D,((.10,-4.95,.56),(0,-2,.60),35),((.04,-4.30,.54),(0,-2,.56),41),(0,-2.95,.4),3)
    f.suelo=S_; return sale(f,ex)
def gira(p,S_,x,y,t,D,a0,a1,gr,**k):
    u=ss(.25,D-.55,t); j=u+.018*sn(t*20)*pul(t,.25,D-.6,.1); p.pon(x,y,-.034,a0+(a1-a0)*j,-1.5*abs(sn(t*10)),1.5*sn(t*13)); gr(t,(x,y,0),a0+(a1-a0)*u+90,1 if .25<t<D-.5 else 0,rad=.34); return u
@toma('P31')
def p31(D):
    ex=luz('alba'); S_=solo(C_,(0,-2.9),w=.66); S_.avanza([99]); t_=tito(); gr=Grava(24,6); c=Cam()
    def f(t):
        u=gira(t_,S_,0,-2.6,t,D,-150,0,gr); cara(t_,t,a=.22,b=.3,mx=.0,mz=.1,al=.0,en=.75,son=.45+.4*ss(D-.6,D-.3,t),an=.30,pp=(D-.5,)); t_.mata.rotation_euler=(R(6*sn(t*9)),R(20*sn(t*4)),0)
        c.va(t/D,((-.25,-5.25,.80),(0,-2,.58),31),((-.06,-4.9,.58),(0,-2,.56),34),(0,-2.95,.4),4,mano=.006,t=t*2)
    f.suelo=S_; return sale(f,ex)
@toma('P32')
def p32(D):
    ex=luz('rosa',isl=(-190,620,54)); S_=solo(C_,(0,-2.9),w=.62); S_.avanza([99]); r=rosa(); gr=Grava(24,6); c=Cam()
    def f(t):
        u=gira(r,S_,0,-2.6,t,D+.35,75,0,gr); cara(r,t,a=.16,b=.25,mx=0,mz=.1,al=.1,en=.5,son=.8,an=.29); flor(r,t,2.)
        c.va(t/D,((.25,-5.0,.66),(0,-2,.57),34),((.08,-4.75,.56),(0,-2,.56),36),(0,-2.95,.4),4,mano=.006,t=t*2)
    f.suelo=S_; return sale(f,ex)
@toma('P33')
def p33(D):
    ex=luz('aire'); A,B,w=EP.corazon(); S_=Suelo([(A,w),(B,w)],cen=(0,1),n=1000,unif=(14,22),monton=False); t_=tito(); r=rosa(); LA,LB=S_.largo(0),S_.largo(1); piedritas(S_,16,63,0,1,6.5,12,(.05,.14)); c=Cam(); e=1.8
    def f(t):
        u=t/D; k=1-(1-u)**1.6; Q=[]
        for p,L,q in((t_,LA,0),(r,LB,1)): z=L-3.4*(1-k); x,y,_=S_.en(q,z); p.pon(x,y,S_.z(x,y)*0+.07,(34,-24)[q],-20,2*sn(t*9+q),e); cara(p,t,a=0,b=0,mx=0,mz=.7,al=.7,en=-.5,son=.9,ab=.35,an=.28,zb=.27,pp=(1.1+q*.4,)); Q.append(z-.05)
        S_.avanza(Q); mata(t_,t,1); flor(r,t,1); c.va(u,((0,-7.5,13.5),(0,.9,0),40),((0,-10.5,22.),(0,.75,0),43.5),None,99); c.c.dof.use_dof=False
    f.suelo=S_; return sale(f,ex)
@toma('P34')
def p34(D):
    ex=luz('oro'); S_=solo(C_,(0,-2.9)); S_.avanza([99]); t_=tito(); c=Cam(); ar=Arena((0,-3.4,0),n=24,vel=2.6)
    def f(t):
        k=w_('P34','piedra'); t_.pon(0,-2.6,-.034,0,0,2*sn(t*1.7)); dice('P34',t,t_,a=.16,b=.14,mx=.25*sn(t*1.2)*(t<k),mz=.08,al=.35,en=-.15,di=.3*ss(k,k+.2,t),son=.45,an=.30,zb=.24,pp=(.7,2.4)); mata(t_,t,1.); ar(t,1,[((0,-2.6,.35),.6)])
        c.va(t/D,((.10,-5.0,.62),(0,-2,.47),33),((.04,-4.65,.58),(0,-2,.45),35.5),(0,-2.95,.4),3.4)
    f.suelo=S_; return sale(f,ex)
@toma('P35')
def p35(D):
    ex=luz('oro'); RB=[(x,-.35+.10*sn(.8*x)) for x in np.linspace(-11,6,24)]; CC=[(-26,150),(-10,95),(9,62),(8,40),(-1.5,25),(-3.2,15.5),(-1.2,9.2),(-1.1,5.2),(-.9,1.9),(-.55,.75),(-.30,-.95),(-.12,-1.9),(0,-2.6)]; S_=Suelo([(C_[-3:],W1),(RB,.55)],cen=(0,-2.0),n=800); t_=tito(); r=rosa(); fin=voz('P35')[-1][1]; q0=float(np.argmin(abs(S_.T[1][2][:,0]+2.0)))*.02; c=Cam(); T0=fin+.25; v=3.7/(D-T0-.1)
    def f(t):
        q=q0+tiron(max(0,t-T0),v,1.4,.7); x,y,rr=desliza(S_,1,r,q,gz=-52); S_.avanza([99,q-.02]); cara(r,t,a=.10,b=.1,mx=.35,mz=.15,al=.4,en=-.4,son=.6,an=.27,pp=(T0+1.0,)); flor(r,t,1.3)
        k=ss(fin+.05,fin+.25,t); z=ss(T0+1.7,T0+1.9,t); t_.pon(0,-2.6,-.034,0,0,1.5*sn(t*1.5)); dice('P35',t,t_,a=.22+.12*k,b=.2,mx=(.6*z*(1-ss(D-.45,D-.3,t))),mz=.05,al=.1+.3*k,en=.1,di=.7*k,son=.35+.3*k,an=.29,zb=.24,pp=(fin+.35,D-.6)); mata(t_,t,1.)
        c.va(min(1,t/(fin+.3)),((-.02,-5.0,.78),(0,-2,.40),33),((-.02,-5.15,.88),(0,-2,.38),32),(0,-2.6,.4),7)
    f.suelo=S_; return sale(f,ex)
if __name__=='__main__': main()
