"""Tomas E (la playa) y F (lo que cuesta)."""
from motor_k import *
from gente import camina,gcamina
from base3 import bocanada,farolito
LIP=(6.35,-1.1,152); BEP=(8.05,0.,130); DOP=(5.25,-.75,160)
def en(g,x,y,rz=0,dz=0.): g.root.location=(x,y,zp(x,y)+dz); g.root.rotation_euler[2]=R(rz); return g
def Lp(x,y,rz=0,dz=0.): return en(lia(),x,y,rz,dz)
def Dp(x,y,rz=0,e=.62,dz=0.): d=gallo_(x,y,rz,e); return en(d,x,y,rz,dz)
def Bp(x,y,rz=0): return en(berta(),x,y,rz)
def rell(k=1.,c='#a9bcf6'): area((1,-9,8),(-1,4,1),1700*k,8,c)
def pos_ab(k): k.pinza(-1,(-.44,-.62,-.20),(.45,-.75,.1),14); k.pinza(1,(.42,-.62,-.20),(-.45,-.75,.1),14)
CR=((.17,.20,.66),.50)
def grande(e=3.3,x=0,y=3,rz=0,concha=True):
    k=Cangrejo(e); k.root.location=(x,y,zp(x,y)-.02*e); k.root.rotation_euler[2]=R(rz); k.cr=concha_rota(k.cu,*CR) if concha else None; pos_ab(k); return k
def kfila(K,t,mi=(.25,-.25)):
    for i,k in enumerate(K):
        if k: kv(k,t,i*.7,.35 if i==0 else 0); k.mira(*mi)
@toma('E01')
def _(d):
    PLAYA(ex=1.0); K=Cam(); huellas([((.55+.50*sn(i*.30),-3.4+i*.95),(0,1)) for i in range(16)]); g=Lp(-.75,-1.3,0); b=Bp(1.95,1.4,0); D=Dp(-1.75,-.2,0); fa=farolito(g,1,(.36,-.27,.02),60); rell(.7); spot((-3,-9,3),(-.5,-1,1),420,'#ffd2a0',36,.6)
    def an(t):
        y=-1.0-1.05*t; en(g,-.75,y,8); vida(g,t); camina(g,t,2.6,.16,.08); g.mano(1,(.36,-.24,.22),(1,-.2,-.3)); g.mano(-1,(-.34,-.02,.05)); g.cab.rotation_euler=(R(4),0,R(10*sn(t*1.4))); g.mira(.3,-.5); g.cejas(.9,-.9); g.boc(-.4,0,.05); yb=1.8-1.0*t; en(b,1.95,yb,-4); vida(b,t,1); b.cab.rotation_euler=(R(6),0,R(-8)); b.mira(-.2,-.3); b.boc(-.5,0,.06); b.root.location[2]+=.03*abs(sn(t*7)); b.root.rotation_euler[1]=R(1.6*sn(t*7)); manos(b,(-.56,-.12,.05),(.56,-.12,.05)); en(D,-1.75,.1-1.02*t,2); D.root.location[2]+=.0; gcamina(D,t,5)
        K.va(t/d,((.45,-7.3,1.15),(.22,0,.95),50),((.35,-8.6,1.10),(.20,0,1.0),50),(g.root.location[0],y,1),5,t=t,mano=.006)
    return an
def playa_todo(casas=CAS,gente=True,fila=True):
    r={}; PLAYA(); casas_playa(casas); rell(); K=r['K']=fila_playa() if fila else []
    if gente:
        g=r['g']=Lp(*LIP); b=r['b']=Bp(*BEP); D=r['D']=Dp(*DOP); farolito(g,1,(.36,-.27,.02),48)
        def base(t): mir(g,t,1,cab=(-6,0,10+4*sn(t)),oj=(.1,.2),cej=(1,-.4)); manos(g,(-.34,-.10,.02),(.36,-.24,.30)); mir(b,t,2,cab=(-4,0,10),cej=(1.,-.3)); manos(b,(-.56,-.10,.05),(.56,-.10,.05)); dv(D,t,1,(-6,0,8*sn(t*1.3)))
        r['base']=base
    return r
@toma('E02')
def _(d):
    r=playa_todo(fila=False); K=Cam(); LZ=[punto((x+1.2,9.2,.7),30,'#ffb46a',.3) for x in(-10.5,-3.2,2.6,7.8)]; b2=[bl('Barr',(x,10.9,zp(x,10.9)+.012),(4.2,.05,.012),mat('ArSu2','#c9ad7c',1.),None,.004,(0,0,R(2*i))) for i,x in enumerate((-12.5,-6,-.3,5,9.6))]
    def an(t): r['base'](t); K.va(ss(-.4,d+.3,t),((7.9,-6.6,1.75),(1.5,8,2.6),40),((.9,-11.4,2.6),(-1.35,8.5,2.55),44),(6.3*(1-t/d),-1+6*t/d,1.5),9,t=t,mano=.004)
    return an
@toma('E03')
def _(d):
    PLAYA(ex=1.0); K=Cam(); h=casa_suelta(4.2,3.1,'verde',5,'pv',1.); h.location=(0,3.0,zp(0,3)-.10); b=Bp(-.62,1.55,150); rell(.55); spot((-3.5,-3.5,2.6),(-.5,1.8,1.4),420,'#ffd2a0',36,.5); po=bocanada((-.18,2.02,1.08),(9.,),4); f=voz('E03')[0]
    def an(t):
        k=hb('E03',t); u=ss(.0,.7,t); v=ss(.55,.85,t); mir(b,t,1,cab=(6-2*v,0,16-46*v),oj=(.2-.3*v,-.4),cej=(.4,.9),bo=(-.8,k*.8,.06)); en(b,-.80,1.50,112); b.mano(1,lerp((.30+.24*u,-.50,.26),(.10,-.60,.52),v),(.6,-.5,-.2)); b.mano(-1,(-.56,-.10,.05)); K.va(t/d,((1.7,-2.6,1.45),(-.45,1.7,1.16),56),((1.6,-2.2,1.42),(-.50,1.7,1.20),60),(-.6,1.2,1.3),4,t=t,mano=.003)
    return an
@toma('E04')
def _(d):
    r=playa_todo(CAS); K=Cam(); KK=r['K']; [spot((x,-7,3.2),(x-1,3,1.2),520,'#ffc79a',44,.7) for x in(-6,3)]
    def an(t):
        r['base'](t); kfila(KK,t); pos_ab(KK[0]); u=ss(.05,1.55,t); 
        for i,k in enumerate(KK): k.cu.location[2]=k.alto-.20*(1-ss(.5+.13*i,.75+.13*i,t))+.012*sn(t*2.2+i)
        K.va(u,((.6,-10.6,3.1),(-.6,10.5,3.2),46),((-.7,-10.4,1.7),(-1.5,4.0,1.75),42),(-1,3.5,1.5),9,t=t,mano=.004)
    return an
@toma('E05')
def _(d):
    PLAYA(ex=1.0); K=Cam(); k=Cangrejo(.55); con_lata(k); baja(k); en(k,.45,0,10); D=Dp(-.62,-.32,66); rell(.35); spot((-1.6,-4.5,1.8),(.1,0,.35),190,'#ffd2a0',34,.4); spot((3,-3,2.5),(.3,0,.4),160,'#ffc79a',40,.5); fila=[Cangrejo(.95),]; con_olla(fila[0]); baja(fila[0]); en(fila[0],1.85,1.3,8)
    def an(t):
        u=ss(.12,.42,t); kv(k,t,0,0,1.0*(1-u)-.02); k.cu.location[2]=k.alto-.17*(1-u); [setattr(o,'location',V((s*.165,-.30+.06*(1-u),.17-.05*(1-u)))) for s,o,*_ in k.ojos]; k.mira(-.7*u,-.1); k.boc(.7,.10); kv(fila[0],t,2); fila[0].mira(-.6,-.3); w=ss(.5,.9,t); dv(D,t,1,(10+4*w,0,-4),(.1,-.2),pi=0); en(D,-.70+.10*w,-.36,66); K.va(t/d,((-.10,-3.6,.62),(.02,0,.40),58),((-.06,-3.25,.58),(.05,0,.38),60),(.2,-.3,.4),3.4,t=t,mano=.003)
    return an
@toma('E06')
def _(d):
    PLAYA(ex=1.0); K=Cam(); k=Cangrejo(3.3,desnudo=True); k.root.location=(-.2,3,zp(-.2,3)-.06); con=concha_rota(None,(0,0,0),.40*3.3); rell(.7); spot((-3,-7,3.2),(-.3,2,1.9),620,'#ffc79a',44,.6); r2=[Cangrejo(2.15),Cangrejo(1.62)]; con_tubo(r2[0]); con_tinaco(r2[1]); en(r2[0],6.6,7.0,-30,-.04); en(r2[1],10.8,6.4,-34,-.03); [baja(q) for q in r2]
    def an(t):
        j=pul(t,.35,.55,.18)+pul(t,1.15,1.40,.18)+pul(t,1.95,2.2,.18); j=min(1,j); a=205; k.root.rotation_euler[2]=R(-66); kv(k,t,0,.7,.35*j-.02); k.mira(.7,-.5); k.boc(-.5-.5*j,.10); k.pinza(-1,(-.62,-.50,-.12),(-.5,-.6,.2),16); k.pinza(1,(.52,-.54,-.22),(.25,-.8,.0),14,(.42,-.62,-.02)); k.cu.location[1]=.0+.02*j; k.cu.rotation_euler=(R(-2*j),R(2*sn(t*9)*j),0)
        M=k.root.matrix_world; bpy.context.view_layer.update(); con.location=k.root.matrix_world@V((.30,1.21-.015*j,.17)); con.rotation_euler=(R(4+5*j),R(3*sn(t*17)*j),R(-66-16)); K.va(t/d,((.6,-6.4,1.9),(.75,3,1.55),42),((.6,-5.9,1.85),(.80,3,1.50),43),(-.3,1.8,1.8),6,t=t,mano=.004)
        for i,q in enumerate(r2): kv(q,t,i+1); q.mira(-.8,0)
    return an
@toma('E07')
def _(d):
    PLAYA(ex=1.02); K=Cam(); rell(.8); spot((-3,-9,4),(0,2,2.6),900,'#ffc79a',50,.7); T=[0,d*.37,d*.68,99]; E=[]; po=bocanada((0,1.2,1.6),(T[1]-.02,T[2]-.02),12,'#e6d3a8',.42,3,1.6,.6)
    # 1: de sombrero
    k=Cangrejo(3.3); h=casa_suelta(3.4,2.4,'azul',3,'pv',.80); carga_casa(k,h,.0,-3); h.location=(0,-.02,.62); E.append(k)
    k=Cangrejo(3.3); h=casa_suelta(2.6,2.4,'mel',6,'pv',.60); E.append(k); k.hh=h
    k=Cangrejo(3.3); h=casa_suelta(3.0,2.5,'ocre',1,'pv',.95); E.append(k); k.hh=h
    for k in E: k.root.location=(0,3,zp(0,3)-.06); k.cr=None
    AL=[[(o,o.hide_render) for o in k.root.children_recursive] for k in E]
    for k,A in zip(E[1:],(1,2)): AL[A]+=[(o,o.hide_render) for o in [k.hh]+list(k.hh.children_recursive)]
    def an(t):
        i=0 if t<T[1] else 1 if t<T[2] else 2; q=t-T[i]
        for j,L in enumerate(AL): [setattr(o,'hide_render',v or j!=i) for o,v in L]
        k=E[i]; po(t)
        if i==0: kv(k,q,0,0); k.root.rotation_euler[2]=R(-12+16*sn(q*3)); k.mira(0,.8); k.boc(.6,.12); k.pinza(-1,(-.72,-.38,.30),(-.05,-.1,1),20); k.pinza(1,(.66,-.40,.28),(.05,-.1,1),20)
        if i==1:
            kv(k,q,0,0); k.root.rotation_euler[2]=R(10); k.mira(-.9,.5); k.boc(.2,.10); w=.05*sn(q*5); k.pinza(-1,(-.92,-.40,.42+w),(-.10,-.05,1),44); k.pinza(1,(.54,-.56,-.10),(.1,-.8,.5),20); bpy.context.view_layer.update(); k.hh.location=k.cu.matrix_world@V((-1.01,-.12,1.20+w)); k.hh.rotation_euler=(0,R(5*sn(q*5)),R(10))
        if i==2:
            w=sn(q*13); k.root.rotation_euler[2]=R(-64+7*w); kv(k,q,0,.4); k.mira(-.9,.1); k.boc(-.8,.11); k.pinza(-1,(-.66,-.52,.10),(-.4,-.6,.7),30); k.pinza(1,(.62,-.52,.06),(.4,-.6,.7),30); bpy.context.view_layer.update(); k.hh.location=k.cu.matrix_world@V((0,.62,-.34)); k.hh.location[2]=zp(0,3)+.32+.05*w; k.hh.rotation_euler=(R(8),0,R(-64+7*w))
        z_=(((.4,-9.2,2.4),(.0,3,2.75),43),((-.6,-9.6,2.0),(-1.0,3,3.35),38),((.4,-9.2,2.2),(.6,3,1.9),42))[i]; K.va(0,z_,z_,(0,1.8,2.4),8,t=t,mano=.005)
    return an
@toma('E08')
def _(d):
    PLAYA(ex=1.0); K=Cam(); rell(.8); spot((-3,-9,4),(0,2,2.6),800,'#ffc79a',50,.7); k=Cangrejo(3.3); k.root.location=(0,3,zp(0,3)-.06); k.root.rotation_euler[2]=R(-10); h=casa_suelta(4.6,3.4,'crema',4,'vpv',.72); carga_casa(k,h,0,0); h.location=(.02,.02,.64); g=Lp(3.1,-1.4,150)
    def an(t):
        u=ss(.5,1.2,t); kv(k,t,0,.9*u,-.02+.14*u); k.mira(-.1,-.9*u); k.boc(.2-1.1*u,.11); k.cu.location[2]-=.09*u; h.rotation_euler=(0,R(4*sn(t*1.6)),0); k.pinza(-1,lerp((-.72,-.38,.30),(-.50,-.60,-.16),u),lerp((-.05,-.1,1),(.2,-.8,-.1),u),18); k.pinza(1,lerp((.66,-.40,.28),(.46,-.60,-.18),u),lerp((.05,-.1,1),(-.2,-.8,-.1),u),18); mir(g,t,1,cab=(-14,0,14),oj=(-.2,.5),cej=(.9,-1)); manos(g,(-.33,-.1,.04),(.33,-.1,.04)); K.va(t/d,((.8,-9.6,2.0),(.45,3,2.65),45),((.6,-8.6,1.9),(.35,3,2.55),45),(0,1.8,2.4),7,t=t,mano=.004)
    return an
@toma('E09')
def _(d):
    PLAYA(ex=1.05); K=Cam(); KK=fila_playa(); rell(.9); [spot((x,-6,6),(x-1,3,.6),700,'#ffc79a',46,.7) for x in(-7,-1,4)]
    def an(t): kfila(KK,t,(.2,-.3)); pos_ab(KK[0]); K.va(t/d,((-1.8,-7.6,9.6),(-1.6,3.2,.9),36),((-1.2,-7.9,9.2),(-1.2,3.2,.9),37),(-1.5,3,.8),11,t=t,mano=.004)
    return an
@toma('E10')
def _(d):
    PLAYA(ex=1.0); K=Cam(); KK=fila_playa(); rell(.9); [spot((x,-6,3.2),(x-1,3,1.2),520,'#ffc79a',44,.7) for x in(-7,-1.5,4)]; f=voz('E10')
    def an(t):
        kfila(KK,t,(.3,-.2)); pos_ab(KK[0])
        for i,k in enumerate(KK): j=pul(t,3.0+.13*i,3.08+.13*i,.10,.16); k.cu.location[2]+=.10*j; k.mira(.3-1.0*ss(2.7,2.9,t)*(i>0),-.2+.3*j)
        u=ss(.1,d-.7,t); x=-7.6+13.15*u; ds=8.6-5.6*u**.9; K.va(0,((x+.3,3.0-ds,2.3-1.72*u),(x-.10*u,3.2-1.7*u,1.75-1.42*u),39+9*u),((x+.3,3.0-ds,2.3-1.72*u),(x-.10*u,3.2-1.7*u,1.75-1.42*u),39+9*u),(x,2.4-1.2*u,1.2),6,t=t,mano=.004)
    return an
def cerca_grande(d,ex=1.0,rot=-6):
    PLAYA(ex=ex); K=Cam(); k=grande(3.3,0,3,rot); rell(.6); spot((-3,-7,3.2),(-.2,2,1.9),720,'#ffc79a',40,.6); return K,k
@toma('E11')
def _(d):
    K,k=cerca_grande(d); q=Cangrejo(2.15); con_tubo(q); en(q,5.0,3.6,10,-.04)
    def an(t):
        a=.5+.5*sn(t*1.5); kv(k,t,0,.7,.06); k.mira(.45,-.75); k.boc(-.7,.10); pos_ab(k); k.pinza(1,(.42,-.62,-.20+.012*a),(-.45,-.75,.1+.05*a),12-4*a); k.cu.rotation_euler=(R(2*a),0,R(1.4*sn(t*1.1))); kv(q,t,1); q.mira(-.9,.1); K.va(t/d,((1.1,-6.2,2.0),(.65,3,1.75),40),((.6,-4.9,1.85),(.22,3,1.75),44),(0,1.5,1.7),6,t=t,mano=.004)
    return an
@toma('E12')
def _(d):
    PLAYA(ex=1.0); K=Cam(); rell(.4); g=Lp(0,0,-10); fa=farolito(g,1,(.36,-.27,.02),26); spot((-1.8,-5,2.2),(0,0,.9),260,'#ffd2a0',34,.4)
    def an(t):
        u=ss(.15,.55,t); w=ss(.75,1.3,t); mir(g,t,2.5,cab=(-4+20*u,0,4),oj=(0,.2-1.1*u),cej=(.6,-.9),bo=(-.3,.05,.045)); manos(g,(-.31,-.10,.03),(.36,-.24,.26)); g.pie(1,(.13,-.02,0),R(9)); g.pie(-1,(-.12,0,0),R(-9)); K.va(w,((.35,-3.9,1.05),(-.02,0,1.02),56),((.45,-3.0,.62),(-.02,-.05,.16),92),lerp((0,-.3,1.),(0,-.15,.1),w),3.6,t=t,mano=.003)
    return an
def cielo_alba(a): return a
@toma('E13')
def _(d):
    PLAYA(ex=.92,luna=(-1.6,1,.16),k=1.0,r=60,ama=.55); K=Cam(); k=grande(3.3,0,3,-14); area((-4,-7,5),(0,-1,.6),420,4,'#ffc79a'); area((5,-3,6),(1,2,1),260,5,'#9fb4ff'); spot((-3,-7,3.2),(-.2,2,1.9),420,'#ffc79a',40,.6); C=k.cr; G_=[o for o in C.children if o.name.startswith('Gri')]; mg=mat('Grieta','#2a180c',1); L=[]
    r=random.Random(4)
    # rajadura que avanza: pedacitos de grieta que van apareciendo sobre la concha
    bpy.context.view_layer.update(); con=next(o for o in C.children if o.name.startswith('Conch')); CC=V((-2.2,-1.7,4.5)); Mi=con.matrix_world.inverted(); o0=Mi@CC; pts=[]
    AM=(0,.05,-.06,.03,-.02,.08,.0,-.07,.02,-.03,.06,.01,-.04)
    for i in range(13):
        u=i/12; a=-.42-1.35*u; T_=V((-.56+.60*cs(a),.16-.20*u+AM[i],.60*sn(a))); ok,p,n,_=con.ray_cast(o0,(T_-o0).normalized())
        if ok: pts.append(p+(o0-p).normalized()*.004)
    pts=[p for p,q in zip(pts,[pts[0]]+pts) if (p-q).length<.45]
    for a,b in zip(pts,pts[1:]): L.append(tubo('Gri',[a,(a+b)/2,b],[.010,.014,.009],mg,C,nr=6,nu=6))
    pol=bocanada((0,0,-9),(9.,),3)
    def an(t):
        kv(k,t,0,.8,.05); k.mira(.3,-.9); k.boc(-.9,.10); pos_ab(k); j=tiembla(t,(.55,1.15,1.7),.010,44,9); C.rotation_euler=(R(62)+j*2,j,0)
        for i,o in enumerate(L): o.hide_render=t<(.55,1.15,1.7)[min(2,i*3//max(1,len(L)))]
        K.va(t/d,((-1.9,-2.6,3.6),(.10,2.9,3.35),44),((-2.2,-1.7,4.5),(.20,3.4,3.85),52),(.3,2.9,3.9),5,t=t,mano=.003)
    return an
# ---------------- 7. lo que cuesta (antes de amanecer)
def PRE(ex=.92,l=(-1.6,1,.16)): PLAYA(ex=ex,luna=l,k=1.0,r=60,ama=.72); area((-4,-7,5),(0,-1,.6),330,4,'#ffc79a'); area((5,-3,6),(1,2,1),200,5,'#9fb4ff')
@toma('F01')
def _(d):
    PRE(1.0); K=Cam(); t_,ca=campanario(None,(7.6,15.5,-.4)); g=Lp(-.35,-1.6,150); b=Bp(-1.75,-.9,150); f=voz('F01')[0]; [palmera(None,(x,y,-.1),e,q) for x,y,e,q in((1.0,17,1.3,2),(14.5,17,1.5,3))]; spot((-2,-9,3),(7.6,13,5),900,'#ffd9b8',30,.6)
    def an(t):
        k=hb('F01',t); u=ss(.15,.6,t); rz=40+112*u; mir(g,t,2.6,cab=(-10*u,0,8*(1-u)),oj=(.2,.5*u),cej=(1,.2),bo=(.1,k*.8,.055)); en(g,-.35,-1.6,rz); manos(g,(-.33,-.06,.05),lerp((.33,-.06,.05),(.46,-.40,.52),ss(.7,1.1,t))); mir(b,t,1,cab=(-4,0,-8),oj=(.3,.3),cej=(-.1,.8),bo=(-.7,0,.06)); manos(b,(-.56,-.10,.05),(.56,-.10,.05)); K.va(ss(.2,d,t),((-2.6,-7.2,1.25),(.8,3,1.65),44),((-2.4,-6.8,1.1),(2.0,4,2.65),42),lerp((-.4,-1.8,1.2),(5,8,3),ss(.9,1.6,t)),7,t=t,mano=.004)
    return an
def duo(ex=1.0):
    PRE(ex); g=Lp(-.62,-.6,48); b=sin_llaves(Bp(.72,0,-38)); l=llavero(None,(0,0,0),1.15); spot((-1.8,-6.5,2.4),(.1,-.2,1.2),420,'#ffd2a0',34,.5); return g,b,l
def pon_llave(b,l,h,t,c=(-1,-.3,-.3)):
    b.mano(-1,h,c); bpy.context.view_layer.update(); w=sn(t*2.6)*3; l.location=b.tor.matrix_world@(V(h)+V((-.02,-.13,-.05))); l.rotation_euler=(R(w),R(2*sn(t*2.1)),R(-20)); MA['gr'].rotation_euler=(0,R(w*1.2),0)
@toma('F02')
def _(d):
    g,b,l=duo(); K=Cam(); g.root.location[0]=-1.6
    def an(t): k=hb('F02',t); u=ss(0,.12,t); mir(b,t,1.4,cab=(2,0,-10+8*sn(t*16)*pul(t,.12,.45,.1)),oj=(-.3,0),cej=(-.4,1.5),bo=(-.9,k*.6,.055)); b.mano(1,(.56,-.12,.05)); pon_llave(b,l,(-.12,-.62,.34+.03*u),t); mir(g,t,1); K.va(t/d,((-.15,-3.9,1.45),(.62,-.1,1.22),58),((-.10,-3.6,1.45),(.62,-.1,1.25),60),(.6,-.5,1.3),3.6,t=t,mano=.003)
    return an
@toma('F03')
def _(d):
    g,b,l=duo(); K=Cam()
    def an(t):
        k=hq('F03','lia',t); k2=hq('F03','berta',t); v=ss(1.05,1.2,t); mir(g,t,2.6,cab=(-10,0,6),oj=(.5,.5),cej=(1.1,-1.2+.2*v),bo=(-.2,k*.8,.05)); manos(g,lerp((-.30,-.08,.05),(-.12,-.38,.26),ss(0,.3,t)),lerp((.30,-.08,.05),(.10,-.38,.26),ss(0,.3,t))); mir(b,t,1,cab=(12-4*v,0,-6-24*v),oj=(-.3+.9*v,-.4*(1-v)),cej=(.1,1.1),bo=(-.8,k2*.8,.06)); b.mano(1,(.56,-.12,.05)); pon_llave(b,l,(-.16,-.62,.30),t); K.va(t/d,((-.35,-5.0,1.35),(.05,-.3,1.10),50),((-.25,-4.7,1.35),(.10,-.3,1.14),52),(0,-.6,1.2),4,t=t,mano=.003)
    return an
def hoja_palma(): 
    g=vac('HojaP'); m=pinta('HojP','#8a9a4a',.8,.15,6,.3); tubo('HoP',[(0,0,0),(0,-.02,-.45),(0,-.10,-.78)],[.016,.013,.009],madera('MadE','#c08548'),g,nu=7)
    for i in range(11): a=(i-5)*11; tubo('HoP',[(0,-.09,-.70),(.14*sn(R(a)),-.13,-.86),(.27*sn(R(a)),-.17,-.99+.05*abs(i-5)/5)],[.008,.014,.003],m,g,nu=5)
    return g
@toma('F04')
def _(d):
    PRE(1.0); K=Cam(); k=Cangrejo(.55); con_lata(k); en(k,-.35,-.4,30); b=Bp(1.55,.55,-58); H_=hoja_palma(); H_.scale=(.72,)*3; spot((-1.6,-5.5,1.8),(.2,0,.4),240,'#ffd2a0',36,.4); po=bocanada((.05,-.95,.06),(.35,.95,1.55,2.1),6,'#e6d3a8',.05,3,.5,.12); g=Lp(2.6,.9,-70)
    def an(t):
        w=sn(t*1.67*tau); kv(k,t,0,0); k.root.rotation_euler[2]=R(26+9*w); k.mira(.8*pul(t,1.1,1.7,.1),.5*pul(t,1.1,1.7,.1)-.4); k.boc(.7,.11); k.pinza(1,(.42,-.72,.12),(.05,-.75,.7),10); k.pinza(-1,(-.46,-.62,-.12),(.2,-.8,.4),18); bpy.context.view_layer.update(); p=k.cu.matrix_world@V((.445,-.98,.40)); H_.location=(p.x,p.y,zp(p.x,p.y)+.66); H_.rotation_euler=(R(-14),R(13*w),R(26)); mir(b,t,2,cab=(26,0,6),oj=(-.2,-.8),cej=(.7,.2),bo=(-.4,0,.055)); manos(b,(-.56,-.10,.05),(.56,-.10,.05)); mir(g,t,1); K.va(t/d,((-.75,-4.4,.80),(.42,0,.62),58),((-.60,-4.1,.82),(.45,0,.66),60),(-.2,-.7,.5),4,t=t,mano=.003)
        po(t)
    return an
@toma('F05')
def _(d):
    PRE(1.0); K=Cam(); b=sin_llaves(Bp(.35,0,-14)); l=llavero(None,(0,0,0),1.15); g=Lp(-.98,-.35,40); spot((-1.8,-6.5,2.4),(.1,-.2,1.2),420,'#ffd2a0',34,.5); f=voz('F05'); T=f[1][0]; gr=vac('GrS'); MA['gr'].parent=None; MA['gr'].scale=(1.15,)*3
    def an(t):
        k=hb('F05',t); u=ss(.2,1.2,t); v=ss(T-.1,T+.3,t); mir(b,t,2.1,cab=(14-10*v,0,-8-10*v),oj=(-.2,-.7+.6*v),cej=(.9*u,.9-2.0*u),bo=(-.5+.9*v,k*.75,.06)); h=lerp((-.16,-.62,.32),(-.34,-.64,.30),v); b.mano(-1,h,(-1,-.3,-.3)); b.mano(1,lerp((.56,-.12,.05),(.34,-.40,.20),v),(1,-.1,-.4)); bpy.context.view_layer.update(); w=sn(t*2.6)*3; l.location=b.tor.matrix_world@(h+V((-.02,-.13,-.05))); l.rotation_euler=(R(w),R(2*sn(t*2.1)),R(-20))
        o=ss(1.62,1.95,t); p=V(l.location)+V((0,0,-.095*1.15)); MA['gr'].location=p.lerp(V((p.x-.05,p.y-.10,zp(p.x,p.y)+.05)),o**2); MA['gr'].rotation_euler=(R(84*o),R(w*1.2*(1-o)),R(-20-30*o)); mir(g,t,1,cab=(-8+16*o*(1-v),0,8),oj=(.4,.4-.9*o*(1-v)),cej=(1,-.6),bo=(-.2+.8*v,0,.05)); manos(g,(-.35,-.08,.05),(.35,-.08,.05)); K.va(t/d,((-.45,-4.5,1.35),(.12,-.1,1.12),52),((-.35,-4.0,1.35),(.18,-.1,1.20),55),(.3,-.5,1.3),4,t=t,mano=.003)
    return an
@toma('F06')
def _(d):
    PRE(.95); K=Cam(); t_,ca=campanario(None,(3.4,9.5,-.15)); k=grande(3.3,-2.0,5.3,-24); g=Lp(2.0,-1.6,158); b=Bp(3.35,-1.1,160); D=Dp(1.05,-1.2,160); spot((-1,-9,3),(-1.8,4,2),800,'#ffc79a',40,.6); spot((8,-6,5),(3.4,7.5,3.4),900,'#ffd9b8',40,.6)
    def an(t):
        u=ss(.5,1.1,t)*(1-ss(1.5,1.9,t)); kv(k,t,0,.7,.04); k.root.rotation_euler[2]=R(-24+0*u); k.mira(.9*u-.2*(1-u),.2*u-.7*(1-u)); k.boc(-.7,.10); pos_ab(k); k.cu.rotation_euler=(0,0,R(4*u)); mir(g,t,1,cab=(-6+12*ss(2.2,2.7,t),0,-4),cej=(.8,-.8)); manos(g,(-.35,-.06,.05),(.35,-.06,.05)); mir(b,t,2,cab=(-6,0,0)); manos(b,(-.56,-.10,.05),(.56,-.10,.05)); dv(D,t,1,(-6,0,0)); K.va(t/d,((1.6,-9.4,2.0),(.6,5,3.15),39),((1.5,-8.6,1.8),(.5,5,3.05),38),(-1,4,2),8,t=t,mano=.004)
    return an
SEN=dict(x=-1.10,y=-2.35,rz=36)
def sentada(desc=2,rz=36):
    """Lía sentada en la arena; desc: zapatos quitados"""
    g=P(lia(),-1.10,-2.35,rz,z=-.255); g.root.location[2]+=zp(-1.1,-2.35); g.pie(-1,(-.17,-.50,.25),R(-10),R(-62)); g.pie(1,(.17,-.52,.25),R(10),R(-62)); return g
OJ=('Ob','On','Oi','Br','Pes','Cerr','Boca','Bo','Ow','Pest')
def pies_des(g,cuales=(-1,1)):
    for s,t,b in g.pi:
        if s in cuales:
            b.data=b.data.copy(); b.data.materials[0]=g.P; b.scale=(.070,.110,.055); g.__dict__.setdefault('ded',{})[s]=[esfera('Dedo_',(-.72+.46*i,-.92+.10*abs(i-1.2),-.10),(.30-.03*abs(i-1.0),.24,.42),g.P,b,nu=12,nv=8) for i in range(4)]
@toma('F07')
def _(d):
    PRE(1.0); K=Cam(); T=1.75; A=[];x0=[]
    g=sentada(); L1=[(o,o.hide_render) for o in g.root.children_recursive]; h=sentada(); pies_des(h,(1,)); L2=[(o,o.hide_render) for o in h.root.children_recursive]; z1=zapato(0,0,0,1); z2=zapato(0,0,0,-1); D=Dp(-2.35,-1.55,30); spot((-2.8,-6.8,2.0),(-1,-2.4,.7),260,'#ffd2a0',34,.4); T1=.95
    Z2=[z2]+list(z2.children_recursive); Z1=[z1]+list(z1.children_recursive)
    def an(t):
        a=t>=T1
        for q in(g,h):
            mir(q,t,2,cab=(20-6*ss(2.2,2.7,t),0,4),oj=(.1,-.8),cej=(.5,-.8),bo=(-.1+.3*a,.05,.045))
        for L,o_ in((L1,a),(L2,not a)):
            for o,v in L: o.hide_render=v or o_ if (v or o_ or o.name.split('.')[0] not in OJ) else o.hide_render
        [setattr(o,'hide_render',True) for o in Z2]; [setattr(o,'hide_render',not a) for o in Z1]
        # tira del zapato derecho con las dos manos
        w=.012*sn(t*22)*(t<T1); g.pie(1,(.15,-.50+w,.30),R(6),R(-52)); g.mano(1,(.27,-.46+w,-.10),(1,-.1,.2)); g.mano(-1,(.02,-.47+w,-.09),(-.6,-.2,.4)); u=ss(T1,T1+.8,t); h.pie(1,(.17,-.52,.25),R(10),R(-62)); q_=lerp((.24,-.62,.12),(.32,-.52,.20),u); h.mano(1,q_,(1,-.1,-.2)); h.mano(-1,(-.34,-.10,-.02),(-1,.1,.2)); bpy.context.view_layer.update(); z1.location=h.tor.matrix_world@(q_+V((.0,-.18,-.10))); z1.rotation_euler=(R(-20*(1-u)),0,R(36-10*u)); dv(D,t,1,(6,0,0),(0,-.4)); K.va(t/d,((-.05,-5.9,.95),(-.95,-2.4,.62),52),((-.15,-5.5,.90),(-.95,-2.45,.62),54),(-1,-2.8,.6),4,t=t,mano=.003)
    an.fijas=[]; return an
@toma('F08')
def _(d):
    PRE(1.0); K=Cam(); g=sentada(); pies_des(g); zapato(-.05,-3.75,30,-1,zp(-.05,-3.75)+.012); zapato(.20,-3.66,24,1,zp(.20,-3.66)+.012); spot((-1.8,-7,1.6),(-.6,-3.1,.25),190,'#ffd2a0',30,.4)
    def an(t):
        mir(g,t,1,cab=(14,0,4),oj=(.1,-.6)); manos(g,(-.36,.06,-.06),(.36,.02,-.06)); B0=[(o,V((-.72+.46*i,-.92+.10*abs(i-1.2),-.10)),i+s) for s in(-1,1) for i,o in enumerate(g.ded[s])]
        for o,p,i in B0: m=ss(.35,.6,t)*max(0,sn(t*8-i*.9)); o.location=p+V((0,.05*m,.55*m))
        K.va(t/d,((.35,-6.2,.62),(-.35,-3.2,.22),62),((.22,-5.8,.58),(-.45,-3.1,.24),64),(-.6,-3.0,.2),3.4,t=t,mano=.003)
    return an
@toma('F09')
def _(d):
    PRE(.95); K=Cam(); k=Cangrejo(3.2); k.root.location=(.95,2.05,zp(.95,2.05)-.05); k.root.rotation_euler[2]=R(-14); C=concha_rota(k.cu,(.17,.17,.68),.52,(R(20),0,R(14))); g=sentada(); pies_des(g); zapato(.10,-3.55,30,-1,zp(.10,-3.55)+.012); zapato(.35,-3.46,24,1,zp(.35,-3.46)+.012); D=Dp(-1.95,-1.75,48); M0=C.matrix_basis.copy(); sue=concha_rota(None,(0,0,0),.52*3.2); SU=[sue]+list(sue.children_recursive); CC=[C]+list(C.children_recursive)
    def an(t):
        a=ss(.15,.45,t); b=ss(.75,1.0,t); T=1.45; v=ss(T,T+.35,t); kv(k,t,0,.5-.3*v,.04-.1*b); k.mira(-.30-.25*b,-.85+.25*b); k.boc(-.4+.8*ss(1.2,1.6,t),.10); p1=lerp((-.56,-.50,-.18),(-.66,-.52,.06),v); p2=lerp((.50,-.52,-.20),(.58,-.54,-.02),v); k.pinza(-1,p1,(-.25,-.8,.45),16+20*v); k.pinza(1,p2,(-.1+.3*v,-.8,.4),18+20*v); mir(g,t,1,cab=(4-6*b,0,18),oj=(.55,.25),cej=(.6+.4*v,-.7),bo=(.4+.4*v,0,.05)); manos(g,(-.36,.06,-.06),(.34,-.18,-.02)); dv(D,t,1,(-10,0,12)); C.location=(.17,.17+.55*v,.68-.62*v**2) if 0 else (.17,.17,.68); s_=t>=T
        [setattr(o,'hide_render',s_) for o in CC]; [setattr(o,'hide_render',not s_) for o in SU]
        if s_: bpy.context.view_layer.update(); p=k.cu.matrix_world@V((.17,.17,.68)); q=V((1.7,6.6,zp(1.7,6.6)+.62)); u=v; sue.location=p.lerp(q,u)+V((0,0,.55*4*u*(1-u))) if u<1 else q; sue.rotation_euler=(R(20-50*u),R(-8*u),R(24*u))
        K.va(t/d,((-.10,-6.9,1.0),(.10,.2,1.30),44),((-.05,-6.9,1.05),(.35,.4,1.38),42),(-.2,-1.4*(1-b)-0,1.0),5.6,t=t,mano=.003)
    return an
