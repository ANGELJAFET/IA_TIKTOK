"""El eco que tarda un año: E01 a E16."""
from motor_e import *
def Vc(i,x,y,rz=0,alto=None,z=.03,**k): return vecino(i,x,y,z,rz,alto,**k)
def lado_z(x): return .16 if abs(x)>AN else .03
def cuerpo(g,t,s,cab=(0,0,0),**k): mir(g,t,s,cab=cab,**k)
@toma('E01')
def _(d):
    TARDE(3.2); K=Cam(); g=L_(-.62,-3.2,-8); o=Letras(['¡HOLA!'],.74,60); ga=voz('E01')[1][0]; bs=[tr for _,tr in g.trenzas]
    def an(t):
        y=lerp((0,9.5,0),(0,-6.2,0),ss(-.9,d+.5,t)).y; u=ss(ga-.15,ga+.25,t); mir(g,t,0,cab=(-6*u,6*sn(t*1.3)*(1-u),-6+30*u*(1-ss(ga+1.0,ga+1.5,t))),oj=(.5*u,.35*u),cej=(.9*u,-.3),bo=(.7,hb('E01',t),.06)); g.root.rotation_euler[2]=R(-8+12*u)
        manos(g,(-.30,-.20,.02),lerp((.31,-.10,.03),(.27,-.42,.20),u)); o.pon(t,.92,y,1.72,1.,0,1.); w=math.exp(-((y+3.2)/1.4)**2)
        K.va(t/d,((.20,-7.6,1.25),(.06,-2,1.38),27),((.16,-7.2,1.22),(.06,-2.6,1.32),27),(-.55,-3.4,1.1),4,t=t,mano=.006); an.w=w
        for q,tr in g.trenzas: tr.rotation_euler=(R(-40*w+6*sn(t*17)*w+4*sn(t*2)),R(-q*12+(-22)*w+5*sn(t*19+q)*w),0)
    an.fijas=[g]; return an
@toma('E02')
def _(d):
    TARDE(3.2); K=Cam(); g=L_(-.22,-3.3,-4); m=D_(.50,-3.42,-14)
    r=palabra('E02','mundo')
    def an(t):
        a=ss(.1,.4,t)*(1-ss(r-.15,r+.05,t)); b=ss(r-.12,r+.18,t); mir(g,t,.4,cab=(-3,7*a-6*b,2*sn(t*2)),oj=(0,.05),cej=(.7,-.4),bo=(1.,hb('E02',t),.075)); p=lerp((.32,-.09,.03),(.05,-.30,.24),a); p=lerp(p,(.42,-.26,.36),b); manos(g,(-.31,-.09,.03),p)
        dv(m,t,.2,(-4,0,16-30*b),(.3-.6*b,.2),8+22*b*abs(sn(t*9))*(t<r+.5),0); K.va(t/d,((.12,-6.55,1.02),(.06,-3.3,.88),38),((.12,-6.15,1.02),(.06,-3.3,.90),38),(-.2,-3.5,1.),4,t=t,mano=.006)
    return an
@toma('E03')
def _(d):
    TARDE(3.2); K=Cam(); g=L_(-.62,-1.9,176); m=D_(.02,-1.75,170); o=Letras(['¡HOLA!'],1.0,80)
    def an(t):
        y=1.6+7.5*ss(-.6,d+1.2,t); mir(g,t,.8,cab=(-10,0,-8+4*sn(t*1.2)),bo=(.6,hb('E03',t),.06)); w=ss(.3,.7,t); manos(g,(-.31,-.08,.03),lerp((.31,-.08,.03),(.40+.06*sn(t*8),-.10,.70),w)); dv(m,t,.1,(-14,0,-6),(0,.4)); o.pon(t,.35,y,1.95+.5*ss(0,d,t),1.,0,1.3,1.,.92*ss(.8,d,t),-1)
        K.va(t/d,((.15,-5.6,1.15),(-.02,2.5,1.75),28),((.10,-5.2,1.35),(.0,3.0,1.95),28),(.2,1.,1.6),5,t=t,mano=.006)
    return an
@toma('E04')
def _(d):
    TARDE(3.2); K=Cam(); Q=[Vc(1,-2.05,-1.2,130),Vc(3,2.02,-.2,-120),Vc(2,-2.02,1.3,110),Vc(4,2.0,2.2,-130),Vc(0,-1.95,3.6,120)]; g=L_(1.75,-2.3,-150); o=Letras(['¡GOOOOL!'],1.02,120)
    def an(t):
        y=lerp((0,12.6,0),(0,-3.4,0),t/d).y
        for i,q in enumerate(Q+[g]):
            f=3.1+.25*i; j=abs(sn(t*f*math.pi/1.35+i)); x,yy=q.root.location[0],q.root.location[1]; z=.16*j; mir(q,t,i,cab=(-12,6*sn(t*5+i),0),cej=(1,-.4),bo=(1,.75,.085)); q.root.location[2]=(.045 if q is g else .03)+z; q.cad.location[2]=.40-.05*(1-j)
            manos(q,(-.36-.04*sn(t*9+i),-.12,.74),(.36+.04*sn(t*9+i),-.12,.74)); [q.pie(s,(s*.125*q.w,.02,-.02*j),0,R(16*j)) for s in(-1,1)]
        o.pon(t,0,y,1.75,1.,2*sn(t*3),1.7,1.25); K.va(t/d,((-.2,-9.0,1.15),(0,1,1.75),27),((.1,-9.3,1.25),(0,0,1.75),27),(0,-1.5,1.4),6,t=t,mano=.012)
    return an
@toma('E05')
def _(d):
    TARDE(3.2); K=Cam(); p=panadero(); p.root.location=(-.92,-2.5,.03); p.root.rotation_euler[2]=R(38); c=chente(); c.root.location=(.98,-2.3,.03); c.root.rotation_euler[2]=R(-62); o=Letras(['¡QUÉ RICO','EL QUEQUE','DE CHENTE!'],.60,90); s=palabra('E05','quién'); r=palabra('E05','queque')
    def an(t):
        y=lerp((0,8.8,0),(0,2.2,0),t/d).y; u=ss(s,s+.3,t); v=ss(r-.1,r+.15,t); mir(c,t,.3,cab=(-6*(1-u),0,-30+42*u*0-40*u),oj=(-.6*u,.2),cej=(.9*(1-u)-.7*u,1.25*u),bo=(.4-1.3*u,.35*(1-u),.055)); mir(p,t,1.2,cab=(4*v,0,34-26*v),oj=(-.7*v,.1),cej=(1.*v+.2,-1.*v),bo=(.2-.9*v,0,.05))
        manos(p,(-.42,-.10,.0),lerp((.42,-.10,.0),(.09,-.40,.62),v),None,(.9,.0,-.6)); w=ss(s+.1,s+.35,t); manos(c,lerp((-.33,-.08,.02),(-.27,.07,.12),w),lerp((.33,-.08,.02),(.27,.07,.12),w),(-1.2,.3,0),(1.2,.3,0)); o.pon(t,.05,y,3.12,1.,0,1.); K.va(t/d,((0,-7.2,1.30),(0,1,1.75),29),((0,-6.8,1.28),(0,.6,1.68),29),(0,-2.4,1.4),6,t=t,mano=.006)
    return an
def almohada(p,loc):
    m=pinta('Almo','#f6e9d2',.95,.08,3,.5); g=vac('Almohada',loc,p); superel('AlmM',(0,0,0),(.33,.13,.155),m,g,3.2,nu=40,nv=24); bl('AlmR',(0,0,0),(.60,.235,.035),pinta('AlmR','#c8503a',.9),g,.015); return g
@toma('E06')
def _(d):
    TARDE(3.2); K=Cam(); v=Vc(1,.35,-2.7,-14); al=almohada(v.tor,(0,-.46,.605)); m=martillo(None,1.); m.location=(.98,-2.95,.10); m.rotation_euler=(R(90),0,R(30)); me=mesa('#d98a3a',None,(-1.55,-2.3,.03),(0,0,R(12)),(.95,.7,.62)); g=L_(-.72,-.9,-24)
    def an(t):
        j=abs(sn(t*13)); mir(v,t,.2,cab=(6+3*sn(t*31),4*sn(t*7),3*sn(t*29)),cej=(-.4,1.1),bo=(-.5,.8,.08)); v.parp(1); v.root.location[2]=.03+.05*j; manos(v,(-.34,-.42,.60),(.34,-.42,.60),(-1,0,-.5),(1,0,-.5)); al.scale=(1+.05*sn(t*33),1,1-.05*sn(t*33)); v.cad.location[2]=.40-.03*(1-j)
        [v.pie(s,(s*.13*v.w,.0,.10*max(0,sn(t*13*.5+(0 if s>0 else math.pi)))-.0),0,0) for s in(-1,1)]
        mir(g,t,.7,cab=(0,0,-14),oj=(.7,0),cej=(.8,-.7),bo=(-.3,0,.05)); manos(g,(-.31,-.08,.03),(.05,-.31,.50),None,(.9,.1,-.5)); K.va(t/d,((-.02,-7.0,1.25),(-.02,-2.3,1.10),36),((.02,-6.6,1.22),(.02,-2.4,1.12),36),(.35,-3.0,1.2),4,t=t,mano=.006)
    return an
@toma('E07')
def _(d):
    TARDE(4.6); area((-1.2,-4.0,3.2),(2.9,-1.3,1.2),300,2.4,'#ffd9b0'); K=Cam(); b=berta(); b.root.location=(2.26,-1.30,.03); b.root.rotation_euler[2]=R(-90); o=olla_en(b)
    def an(t):
        u=ss(0,.45,t); mir(b,t,.4,cab=(-2,0,-8),cej=(-.4,1.0),bo=(-.7,0,.075)); b.root.location=(2.26,-1.30,.03); manos_olla(b,o); K.va(t/d,((-1.2,-4.4,1.0),(2.15,-1.35,1.20),36),((-.9,-4.0,.95),(2.10,-1.35,1.22),38),(2.0,-1.6,1.2),4,t=t,mano=.006)
    return an
@toma('E08')
def _(d):
    TARDE(5.); fondo_sur(); relleno_n(1.1,1.5); K=Cam(); b=berta(); b.root.location=(.0,-2.1,.03); b.root.rotation_euler[2]=R(180); o=olla_en(b); Q=[Vc(1,-1.70,-3.1,150),Vc(3,1.75,-3.3,205),Vc(2,-1.45,-4.9,165),Vc(4,1.35,-5.3,190)]; T0=[palabra('E08','escándalo')+q for q in(-.25,.35,.95,1.55)]; T0=[q for q in T0 if q<d-.1]; go=Golpe((0,-1.36,1.28),40,luz=120)
    def an(t):
        q=[x for x in T0 if x<=t]; h=math.exp(-(t-q[-1])*6) if q else 0; k=ss(T0[0]-.25,T0[0]+.05,t); mir(b,t,.4,cab=(-3+7*h,0,0),cej=(-.3,1.0),bo=(-.6,0,.075)); b.parp(.9*h); o.location=V((0,-.66+.10*h,.24)); o.rotation_euler=(R(-90+4*h*sn(t*60)),0,R(3*h*sn(t*53))); manos_olla(b,o); b.tor.rotation_euler=(R(-9*h),0,0)
        for i,v in enumerate(Q): mir(v,t,i,cab=(8*k+6*h*sn(t*40+i),4*sn(t*3+i),0)); oidos(v,k); v.parp(k)
        go.pon(t,q[-1] if q else 9e9,1); mk=.03*h; K.va(t/d,((-.35,2.2,1.05),(0,-2.4,1.32),31),((-.1,1.5,1.0),(0,-2.4,1.34),31),(0,-1.4,1.3),5,t=t*6 if h>.2 else t,mano=.004+mk)
    return an
@toma('E09')
def _(d):
    TARDE(5.); fondo_sur(); relleno_n(1.,1.5); K=Cam(); b=berta(); b.root.location=(0,-2.1,.03); b.root.rotation_euler[2]=R(180); o=olla_en(b)
    def an(t):
        mir(b,t,.4,cab=(0,0,0),cej=(-.3,1.),bo=(-.6,0,.075)); manos_olla(b,o); u=t/d; K.va(u,((-.62,.05,1.14),(-.30,-1.5,1.10),36),((.62,.05,1.14),(.30,-1.5,1.10),36),(0,-1.45,1.1),6,t=t,mano=.003)
    return an
def candado(p,loc,e=1.): g=vac('Candado',loc,p); g.scale=(e,)*3; la=mat('Laton','#d9a441',.3,metal=.9); bl('CaB',(0,0,0),(.17,.06,.15),la,g,.02); tubo('CaA',[(-.055,0,.06),(-.055,0,.13),(0,0,.175),(.055,0,.13),(.055,0,.06)],.013,mat('Acero','#aab4bd',.3,metal=.9),g,nu=10); cil('CaH',(0,-.032,-.01),.018,.01,mat('Neg','#26302f',.5),g,rot=(R(90),0,0)); return g
@toma('E10')
def _(d):
    TARDE(4.); K=Cam(); r=ropero(-1.55,-1.0,14); ca=candado(r,(0,-.36,1.02),1.1); p=panadero(); p.root.location=(-.10,-1.62,.03); p.root.rotation_euler[2]=R(-20); lv=llavero(p.tor,(.40,-.36,.46),.9); s=palabra('E10','todas.') if 0 else voz('E10')[1][0]
    aso=[]; [aso.append(sarten(None,(-1.95+.28*i,-1.10,2.27+.02*i),.62)) for i in range(0)]
    def an(t):
        h=sum(math.exp(-(t-q)*7)*(t>=q) for q in(.5,1.4,s+.05)); r.rotation_euler=(0,R(1.6*h*sn(t*47)),R(14+1.2*h*sn(t*39))); u=ss(.9,1.3,t); w=ss(s-.1,s+.15,t); mir(p,t,.4,cab=(0,0,38*(1-u)-6*u),oj=(-.6*(1-u)+.5*sn(t*3)*u,0),cej=(.4+.4*w,.2),bo=(.3+.7*w,0,.07)); manos(p,(-.45,-.30,.34),(.40,-.36,.52)); lv.rotation_euler=(R(6*sn(t*6)),R(14*sn(t*7)*(1+w)),0)
        K.va(t/d,((.35,-5.9,1.35),(-.75,-1.2,1.18),34),((.20,-5.3,1.30),(-.62,-1.3,1.22),36),(-.3,-1.7,1.3),4,t=t,mano=.006)
    return an
SX,SY=1.35,-1.6
def berta_sentada(rz=180): b=berta(); s=silla_(SX,SY,rz); sienta(b,SX,SY-(0),rz); return b,s
@toma('E11')
def _(d):
    C=TARDE(4.83); K=Cam(); b,s=berta_sentada(172); u0=voz('E11')[1][0]
    def an(t):
        manecillas(C['re'],4.83+.02*t/d); mir(b,t,.4,cab=(-10,0,4*sn(t*.9)),cej=(-.1,.5),bo=(-.4,0,.07)); manos(b,(-.24,-.40,.02),(.24,-.40,.02)); K.va(t/d,((.85,-5.5,1.55),(1.05,3.,2.25),27),((.75,-5.2,1.42),(.95,4,2.6),29),(1.2,-1.6,1.5),6,t=t,mano=.005)
    return an
@toma('E12')
def _(d):
    TARDE(4.83); fondo_sur(); relleno_n(1.15,1.8); K=Cam(); b,s=berta_sentada(180); g=L_(.38,-1.75,150)
    def an(t):
        u=ss(0,.35,t); g.root.location=(.38-.8*(1-u),-1.75,.045); h=hb('E12',t); mir(b,t,.4,cab=(-3,0,-10*ss(.6,1.,t)),oj=(-.3,0),cej=(0,.3),bo=(-.3,0,.07)); manos(b,(-.24,-.40,.02),(.24,-.40,.02)); mir(g,t,1.,cab=(-10,0,-26),oj=(-.3,.3),cej=(.9,-.7),bo=(.4,h,.06)); manos(g,(-.31,-.09,.03),lerp((.30,-.2,.02),(.36,-.32,.24),ss(.8,1.1,t)))
        K.va(t/d,((.55,2.2,1.25),(.92,-1.6,1.05),34),((.60,1.9,1.22),(.92,-1.6,1.08),34),(1.,-1.4,1.2),4,t=t,mano=.005)
    return an
@toma('E13')
def _(d):
    TARDE(4.83); fondo_sur(); relleno_n(1.15,1.8); K=Cam(); b,s=berta_sentada(180); g=L_(.20,-1.75,148); s2=voz('E13')[1][0]
    def an(t):
        h=hb('E13',t); u=ss(s2-.1,s2+.35,t); mir(b,t,.4,cab=(-2+7*u,0,-16+10*u),oj=(-.4*(1-u),-.3*u),cej=(.35,-.35),bo=(.35,h,.07)); w=.05*sn(t*2)*u; manos(b,lerp((-.24,-.40,.02),(-.20,-.42,.06),u),lerp((.24,-.40,.02),(.20,-.42,.06+.10*pul(t,s2+.2,d,.4)),u)); mir(g,t,1.,cab=(-8,0,-28),oj=(-.3,.3),cej=(.8,-.9),bo=(-.2,0,.05)); manos(g,(-.31,-.09,.03),(.31,-.09,.03)); K.va(t/d,((.85,1.35,1.30),(1.10,-1.6,1.24),38),((.95,1.05,1.32),(1.14,-1.6,1.27),39),(1.3,-1.5,1.4),3.4,t=t,mano=.004)
    return an
def cocina():
    mundo('#8d8f86',.5); w=AN_._mur('MuCo','#d9a35a','#e6b978','#8a4a2c',peso=.6); bl('PaC',(0,1.4,1.6),(6,.2,3.4),w,None,0); bl('PaC',(-2.0,0,1.6),(.2,6,3.4),w,None,0); malla('PisC',[(-4,-5,0),(4,-5,0),(4,3,0),(-4,3,0)],[(0,1,2,3)],RL.simple('BaldosaN','#8a4c34','#a9674a',1.6,.7,None,.4,.01).m,None,None,False)
    m=madera('MadE','#c08548'); bl('Bar_',(.25,1.24,1.98),(2.5,.06,.10),m,None,.012); fe=mat('Acero','#aab4bd',.3,metal=.9)
    for i in range(7): x=-.80+.35*i; tubo('Gan',[(x,1.21,1.97),(x,1.13,1.93),(x,1.10,1.86),(x,1.14,1.83)],.009,fe,None,nu=8); bl('Hue_',(x,1.297,1.62),(.02,.004,.02),m,None,0) if 0 else None
    for i in range(6): toro('Hollin',(-.80+.35*i,1.296,1.60),.135+.012*(i%3),.010,mat('Hol','#a2713a',.95),None,(R(90),0,0),nu=40,nv=6)
    bl('Mes_',(.35,.85,.72),(2.3,.72,.08),m,None,.015); [bl('Mes_',(.35+a*1.0,.85+b*.26,.34),(.09,.09,.70),m,None,.01) for a in(-1,1) for b in(-1,1)]; maceta(1.10,1.0,.76,.8,1); area((-2.6,-2.8,3.0),(.2,.6,1.),230,1.2,'#ffcf94'); area((2.8,-3.5,2.4),(0,.5,1.),70,2.5,'#bcd0ff')
@toma('E14')
def _(d):
    EXA[0]=.55; cocina(); area((.2,-3.4,2.2),(-.15,.1,.95),105,1.6,'#ffe2bd'); K=Cam(); g=L_(-.20,.12,-8,.03); t2=tapita(None,(0,0,0),1.2); a=palabra('E14','tapita'); s2=voz('E14')[1][0]; bpy.context.view_layer.update()
    def an(t):
        u=ss(.25,.8,t); v=ss(s2-.25,s2+.2,t); mir(g,t,.5,cab=(-4,0,10-14*u),oj=(.35*u,.05),cej=(.2+.7*v,-.5),bo=(.1-.3*v,hb('E14',t),.05)); p=lerp((.33,-.22,.05),(.42,-.32,.44),u); g.mano(1,p,(1,.1,-.5)); g.mano(-1,(-.31,-.09,.03))
        bpy.context.view_layer.update(); c=g.tor.matrix_world@(V(p)+V((.05,-.08,.22))); t2.location=c; t2.rotation_euler=(R(78-10*v),R(0),R(8+4*sn(t*1.6)))
        K.va(ss(s2-.5,s2+.5,t),((.10,-3.1,1.18),(.05,.3,1.12),40),((.42,-1.75,1.30),(.12,-.15,1.16),40),(.12,-.22,1.25),4,t=t,mano=.004)
    return an
@toma('E15')
def _(d):
    C=TARDE(4.985); K=Cam(); s=voz('E15')[-1][1]
    def an(t):
        manecillas(C['re'],4.985+.0166*ss(.3,s,t)); campanea(C['ca'],t,[s+.02]); K.va(t/d,((.75,6.4,1.4),(0,12.7,6.35),46),((.55,7.0,1.4),(0,12.7,6.45),52),(0,12.6,6.4),6,t=t,mano=.004)
    return an
VINE=['¡BERTA!','¡YA VINE!']
@toma('E16')
def _(d):
    TARDE(5.); K=Cam(); b,s=berta_sentada(176); g=L_(-.55,-1.95,178); o=Letras(VINE,1.05,100)
    def an(t):
        y=13.2-5.4*ss(-.2,d+.4,t)*1.; mir(b,t,.4,cab=(-6,0,0),cej=(.6,-.4),bo=(0,0,.06)); manos(b,(-.24,-.40,.02),(.24,-.40,.02)); mir(g,t,1.,cab=(-6,0,-4),bo=(0,.2,.04)); manos(g,(-.31,-.09,.03),(.31,-.09,.03)); o.pon(t,.02,y,3.15,1.,0,1.2,1.25); K.va(t/d,((.35,-6.8,1.35),(.25,4,2.05),29),((.30,-6.4,1.35),(.22,4,2.1),32),(0,6,1.7),6,t=t,mano=.005)
    return an
