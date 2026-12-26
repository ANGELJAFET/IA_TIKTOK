"""La hora que nos falta: 50 tomas."""
from base3 import *
from antigua import *
from gigante import *
import tomas_a as TA
SV=V((-.324,-.694,.643))   # hacia el sol
H0=2.93
import base3 as _B3
MUDA=float(np.abs(_B3._x).max())<.001
def hb(id_,t):
    v=habla(id_,t); f=[q for q in TI['frases'] if q[4]==id_]; 
    if v>.02: return v
    return max([(.55+.45*sn(t*23))*(a-INI[id_]<t<b-INI[id_]) for _,a,b,_,_ in f]+[0]) if MUDA else v
def pon(g,x,y,rz=0,z=.045,cab=None,oj=None,cej=None,bo=None):
    g.root.location=(x,y,z); g.root.rotation_euler[2]=R(rz)
    if cab: g.cab.rotation_euler=tuple(R(q) for q in cab)
    if oj: g.mira(*oj)
    if cej: g.cejas(*cej)
    if bo: g.boc(*bo)
    return g
def domi(x,y,rz=0,z=.06,e=1.1): d=Domingo(); d.root.location=(x,y,z); d.root.rotation_euler[2]=R(rz); d.root.scale=(e,)*3; return d
def dia_(noche=False,**k): luz_dia(k.pop('luz',1),rot=k.pop('rot',205)); return calle(**k)
def cierra(g,k): g.parp(k)
def marcador(b):
    ne=mat('Marcador','#17151c',.55)
    for s in(-1,1): tubo('BigM',[(s*.012,-.318,.232),(s*.07,-.322,.246),(s*.14,-.300,.232),(s*.20,-.262,.262),(s*.215,-.250,.300)],[.006,.017,.014,.010,.004],ne,b.cab,nu=8,nr=24)
def paloma(loc,rz=0,al=50,e=1,p=None):
    g=vac('Paloma',loc,p); g.rotation_euler[2]=R(rz); g.scale=(e,)*3; m=pinta('Palo','#8f97a6',.8,.1,8,.2); m2=pinta('Palo2','#5f6a7c',.8,.1,8,.2); loft('PaC',suaviza([(-.20,.02,.02,0),(-.12,.06,.05,0),(0,.095,.09,0),(.12,.08,.08,.0),(.20,.045,.045,.02)],20),m,g,20,rot=(R(90),0,0)); esfera('PaCa',(0,-.235,.055),(.052,.06,.055),pinta('PaV','#4f7a78',.5,.2,9),g,nu=18,nv=12); loft('PaP',[(0,.014,.014,0),(.045,.004,.004,0)],mat('PicoPa','#d9c9b0',.5),g,10,loc=(0,-.285,.05),rot=(R(95),0,0)); 
    for s in(-1,1): esfera('PaO',(s*.045,-.255,.068),.011,mat('OjoN','#1c1214',.12,coat=1),g,nu=8,nv=6)
    poly('PaT',[(-.03,0),(.03,0),(.07,.17),(-.07,.17)],.012,m2,g,(0,.15,.0),(R(-85),0,0),.003); A=[]
    for s in(-1,1): q=vac('PaA',(s*.06,-.02,.04),g); q.rotation_euler=(0,R(-s*al),0); poly('PaW',[(0,-.09),(s*.20,-.12),(s*.40,-.02),(s*.36,.07),(s*.16,.11),(0,.10)][::s],.014,m,q,rot=(R(-90),0,0),b=.004); A.append((s,q))
    return g,A
def gentio(d=False):
    """vecinos en la calle: [panadero, doña Berta, tres vecinos]"""
    G_=[panadero(),berta(),vecino(1,0,0),vecino(3,0,0),vecino(4,0,0)]; return G_
def campanea(ca,t,ts):
    a=sum(26*sn((t-q)*8.5)*math.exp(-(t-q)*1.3) for q in ts if t>=q); ca.rotation_euler=(0,R(a),0)
def manecillas(re,h):
    M=[o for o in re.children if o.name.startswith('Man')]; M.sort(key=lambda o:o.name); M[0].rotation_euler[1]=R(h/12*360); M[1].rotation_euler[1]=R(h%1*360)
def cama_noche(sal=1.,dz=.45):
    """cuartito de Lía de noche: piso de barro, pared, cama de madera"""
    mundo('#28345e',.35); pi=RL.simple('BaldosaN','#8a4c34','#a9674a',1.6,.7,None,.4,.01).m; malla('PisoN',[(-4,-4,0),(4,-4,0),(4,4,0),(-4,4,0)],[(0,1,2,3)],pi,None,None,False); w=_m_noche(); bl('ParN',(0,2.2,1.6),(8,.2,3.4),w,None,0); bl('ParN',(-3.1,0,1.6),(.2,8,3.4),w,None,0); area((3,-2,3),(0,0,.3),60*sal,1.5,'#8fa8f0'); m=mad('CamaN','#5f3a22','#8a5a36',.2); g=vac('Cama',(0,0,dz)); 
    for x in(-1.05,1.05):
        for y in(.35,1.85): bl('CaP',(x,y,(.35 if y<1 else .55)-dz/2),(.12,.12,(.7 if y<1 else 1.1)+dz),m,g,.02)
    bl('CaL',(0,.35,.56),(2.1,.07,.16),m,g,.02); bl('CaL',(0,1.85,.56),(2.1,.07,.16),m,g,.02); [bl('CaT',(-.95+.24*i,1.1,.52),(.17,1.5,.04),m,g,.01) for i in range(9)]
    bl('Colch',(0,1.1,.68),(2.06,1.5,.24),pinta('ColchN','#e9e0cc',.95),g,.09); co=tela('ColN','cuadros.png',(3,2)); bl('Cobija',(.25,1.08,.74),(1.62,1.56,.20),co,g,.08); return g
def _m_noche(): return antigua_mur('MuNo','#7fa0a8','#93b2b6')
import antigua as _A
antigua_mur=lambda n,a,b: _A._mur(n,a,b,None,peso=.5)
def notita(img,loc,rz,w=.30,rx=0): n=papelito(img,None,w,.10); n.location=loc; n.rotation_euler=(R(-88+rx),0,R(rz)); return n
def lia_nota(g,img='nota',w=.60,al=.13): n=papelito(img,g.tor,w); n.location=(0,-.47,al); n.rotation_euler=(R(-10),R(3),0); g.mano(-1,(-w*.558,-.45,al-.15),(-1,.1,-.5)); g.mano(1,(w*.558,-.45,al-.15),(1,.1,-.5)); return n
def _parp(g,c):
    if not hasattr(g,'cerr'):
        g.cerr=[]
        for s in(-1,1):
            q=vac('Cerr',(s*.125,-.300,.345),g.cab); q.rotation_euler[2]=s*R(14); g.cerr.append(tubo('CerrT',[(-.058,.006,.012),(-.03,-.006,-.010),(0,-.010,-.018),(.03,-.006,-.010),(.058,.006,.012)],[.005,.009,.011,.009,.005],mat('Pestana','#1c1214',.5),q,nu=8,nr=20))
    for (s,o,pu),ce in zip(g.ojos,g.cerr):
        k=c[0 if s<0 else 1] if hasattr(c,'__len__') else c; o.scale=(1+.15*k,1,max(.08,1-k)); f=k>.88
        for q in [o]+list(o.children_recursive): q.hide_render=f
        ce.hide_render=not f
Muneco.parp=_parp
# ---------------- 1. la nota
@toma('A01')
def _(d):
    dia_(hora=H0); K=Cam(); g=pon(lia(),-.12,-4.6,0,.03,(6,-5,-5),(.1,.1),(.9,-.8),(-.5,.2,.04)); lia_nota(g); dm=domi(.80,-4.2,-35); dm.mira(-.7,.1)
    def an(t):
        vida(g,t); g.cab.rotation_euler=(R(6),R(-5+1.5*sn(t*1.5)),R(-5)); gvida(dm,t); dm.cab.rotation_euler=(R(-6),0,R(-30+4*sn(t*2))); K.va(t/d,((.02,-6.35,.98),(-.09,0,.55),30),((.08,-7.0,1.04),(.05,0,1.35),30),(-.12,-5.05,.8),3.6,t=t,mano=.008)
    return an
@toma('A02')
def _(d):
    dia_(hora=H0); K=Cam(); g=pon(lia(),-.12,-4.6,0,.03); lia_nota(g,al=.02)
    def an(t):
        vida(g,t,2); u=ss(.05,.35,t); pon(g,-.12,-4.6,0,.03,(14-16*u,6*sn(t*1.1),3),(0,-.8+.8*u),(1.0,-1),(-.8,.25+.1*u,.035)); K.va(t/d,((.25,-6.6,1.42),(-.05,-4.6,1.28),45),((.18,-6.35,1.40),(-.07,-4.6,1.30),45),(-.12,-4.95,1.3),3,t=t,mano=.006)
    return an
# ---------------- 2. la regla
def puestos(G_,L=((-1.35,-1.3,25),(1.55,-.2,-40),(-.55,2.6,10),(1.75,3.6,-60),(-1.8,5.2,60))):
    for g,(x,y,r) in zip(G_,L): pon(g,x,y,r)
@toma('A03')
def _(d):
    C=dia_(hora=2.96); K=Cam(); G_=gentio(); g=lia(); dm=domi(.55,-2.6,10); W_0=((-1.75,-1.6,180,.0),(1.78,.4,0,0),(-.65,3.4,180,.0),(1.6,5.6,0,0),(-1.75,7.4,0,0)); P_=[paloma((-.05+.32*i,1.3+.5*(i%2),.17),40*i,8,.8)[0] for i in range(4)]
    def an(t):
        for i,(q,(x,y,r,_)) in enumerate(zip(G_,W_0)): v=.75 if i!=1 else .6; s=-cs(R(r)); pon(q,x+sn(R(r))*v*t,y+s*v*t,r); camina(q,t+i*.3,2.4,.17,.08)
        pon(g,-.15,-3.2+.62*t,178); camina(g,t,2.8); pon(dm,.68,-3.75+.62*t,178); gcamina(dm,t,6)
        for i,p in enumerate(P_): p.rotation_euler[0]=R(14*max(0,sn(t*9+i*2)))
        K.va(t/d,((.9,-8.6,4.6),(0,6,1.6),23),((.5,-7.9,3.5),(0,8,2.6),23),(0,-1.5,1),6,t=t)
    return an
@toma('A04')
def _(d):
    C=dia_(hora=2.93); K=Cam(); T_=voz('A04')[0][1]-.45; XP=(-2.35,-1.75,1.5,2.1,2.7); P_=[paloma((1.2,12.6,5.7),0,60,.85) for _ in range(5)]
    def an(t):
        h=2.93+.07*ss(0,T_-.05,t); manecillas(C['re'],h if t<T_-.05 else 3.0); campanea(C['ca'],t,(T_,)); u=max(0,t-T_)
        for i,(p,A) in enumerate(P_): p.location=(XP[i]+(1 if XP[i]>0 else -1)*(.5+.25*(i%3))*u,12.52-.7*u-1.2*u*u*(i%2),5.735+(2.6+.4*(i%3))*u); p.rotation_euler=(R(20*min(1,u*3)),0,R((i-2)*25)); [setattr(o,'rotation_euler',(0,R(-s*(8 if u==0 else 45*sn(t*30+i))),0)) for s,o in A]
        K.va(t/d,((1.5,6.4,5.1),(0,13,6.7),27),((1.1,7.4,5.5),(0,13,7.0),30),(0,12.6,6.5),8,t=t,mano=.01+.03*(0<u<.3))
    return an
@toma('A05')
def _(d):
    dia_(hora=3.0); K=Cam(); G_=gentio(); g=lia(); dm=domi(.95,-4.75,-18,e=1.15); Q=[(G_[2],-1.45,-2.9,14),(G_[0],-.45,-2.3,4),(G_[1],1.05,-2.6,-10),(g,.18,-4.35,-2),(G_[3],-.92,-4.0,10)]
    for q,x,y,r in Q: pon(q,x,y,r)
    def an(t):
        for i,(q,x,y,r) in enumerate(Q): k=ss(.18+.13*i,.26+.13*i,t); vida(q,t,i,0); q.parp(k); q.cab.rotation_euler=(R(7*k),0,R(3*sn(i))); q.boc(.3+.4*k,0,.055); q.cejas(.2-.5*k,0); q.mano(-1,(-.30*q.w,-.06,.05)); q.mano(1,(.30*q.w,-.06,.05))
        k=ss(.85,1.0,t); gvida(dm,t); [setattr(o,'scale',(1,1,max(.08,1-k))) for _,o,_2 in dm.ojos]; dm.cab.rotation_euler=(R(10*k),0,0); K.va(t/d,((.1,-9.4,1.25),(.0,-3.5,1.18),33),((.05,-8.9,1.25),(.0,-3.5,1.16),33),(0,-3.9,1.2),7,t=t)
    return an
@toma('A06')
def _(d):
    C=dia_(hora=3.0); K=Cam(); f=voz('A06'); T_=f[1][0]-.08; s=[o for o in lib.S.collection.objects if o.name.startswith('Sol')][0]; q0=s.rotation_euler.to_quaternion(); v1=V((.62,-.42,.66)).normalized(); q1=(-v1).to_track_quat('-Z','Y'); fl=lib.S.world.node_tree.nodes['Background']; e0=fl.inputs[1].default_value
    def an(t):
        u=ss(T_-.16,T_,t); manecillas(C['re'],3.0+u); s.rotation_mode='QUATERNION'; s.rotation_quaternion=q0.slerp(q1,u); s.data.energy=5.2*(1-.75*pul(t,T_-.2,T_-.02,.08)); fl.inputs[1].default_value=e0*(1-.6*pul(t,T_-.2,T_-.02,.08)); z=.06*pul(t,T_-.02,T_+.1,.06); K.va(t/d,((.35,9.3,6.3),(0,13,6.45),34),((.25,9.6-0*z,6.35),(0,13,6.45),35),None,8,t=t,mano=.005+z)
    return an
@toma('A07')
def _(d):
    dia_(hora=4.0); K=Cam(); G_=gentio(); g=pon(lia(),-.1,-3.4,0); dm=domi(.60,-3.6,-14); W_0=((-1.5,1.6,0),(2.16,-3.5,180),(-1.6,-4.6,180),(.7,3.4,0),(2.05,3.8,0))
    def an(t):
        for i,(q,(x,y,r)) in enumerate(zip(G_,W_0)): v=.8; pon(q,x,y-cs(R(r))*v*t,r); camina(q,t+i*.4,2.5,.18,.08)
        vida(g,t); a=ss(.2,.6,t); g.mano(1,V((.33,-.06,.05)).lerp(V((.13,-.30,.52)),a)); pon(g,-.1,-3.4,0,.045,(-6*a,-9*a,10*a),(.5*a,.7*a),(.7*a,-.4),(-.3,.0,.04)); gvida(dm,t); dm.cab.rotation_euler=(R(-14*a),R(12*a),R(-10)); K.va(t/d,((.35,-7.3,1.35),(.06,-3.4,1.18),32),((.30,-6.9,1.32),(.06,-3.4,1.2),32),(0,-3.7,1.2),5,t=t)
    return an
@toma('A08')
def _(d):
    dia_(hora=4.0); K=Cam(); G_=gentio(); g=pon(lia(),0,-2.4,150)
    def an(t):
        for i,(q,(x,y)) in enumerate(zip(G_,((-1.0,-.4),(1.85,-.9),(-1.95,.9),(1.7,1.3),(.15,1.6)))): pon(q,x,y+.95*t,180); camina(q,t+i*.4,2.7,.19,.08)
        a=ss(.0,.3,t); vida(g,t); g.root.rotation_euler[2]=R(176); g.mano(1,V((.33,-.06,.05)).lerp(V((.26,-.30,.70)),a)); g.tor.rotation_euler[0]=R(5*a); g.cab.rotation_euler=(R(-8*a),0,R(8*sn(t*5))); K.va(t/d,((-.75,-5.6,1.65),(.1,0,1.05),29),((-.65,-5.9,1.7),(.1,0,1.1),29),(0,-2.2,1.2),5,t=t)
    return an
# ---------------- 3. las pistas
@toma('A09')
def _(d):
    dia_(hora=4.0); K=Cam(); g=pon(lia(),-.25,-3.5,6); dm=domi(.55,-3.75,-14,e=1.35)
    def an(t):
        vida(g,t,0,0); k=ss(.25,.45,t); g.parp(.48*k); pon(g,-.25,-3.5,6,.045,(4,5*k,-12*k),(.75*sn(t*4)*(t<.8) if t<.8 else .5,.0),(-.7*k,1.0*k),(.2,0,.035)); g.mano(-1,(-.10,-.30,.42*k+.05)); gvida(dm,t); [setattr(o,'scale',(1,1,1-.5*k)) for _,o,_2 in dm.ojos]; dm.cab.rotation_euler=(0,R(-10*k),R(20*sn(t*4))); K.va(t/d,((.35,-6.7,1.35),(.16,-3.5,1.16),38),((.32,-6.4,1.33),(.17,-3.5,1.18),39),(0,-3.8,1.2),4,t=t)
    return an
def casa_lia(id_,c):
    dia_(hora=3.3,col={2:c},rot=140); K=Cam(); g=pon(lia(),-1.05,3.45,-92); dm=domi(-1.15,2.55,-85); return K,g,dm
@toma('A10')
def _(d):
    K,g,dm=casa_lia('A10','azul')
    def an(t): vida(g,t); g.cab.rotation_euler=(R(-10),0,R(3*sn(t*2))); gvida(dm,t); K.va(t/d,((2.35,3.0,1.45),(-3.3,3.0,1.45),25),((2.25,3.0,1.45),(-3.3,3.0,1.45),25),(-1.2,3,1),5,t=t)
    return an
@toma('A11')
def _(d):
    K,g,dm=casa_lia('A11','rosa')
    def an(t):
        vida(g,t); k=ss(.30,.52,t); g.root.rotation_euler[2]=R(-92+118*k*.9); g.cab.rotation_euler=(R(-10+10*k),0,R(38*k)); g.cejas(.9*k,-.6*k); g.boc(-.6,.35*k,.04); g.mano(1,V((.33,-.05,.05)).lerp(V((.40,-.12,.42)),k)); gvida(dm,t); dm.root.rotation_euler[2]=R(-85); dm.cab.rotation_euler=(R(-12),0,R(100*k)); K.va(t/d,((2.25,3.0,1.45),(-3.3,3.0,1.45),25),((1.9,3.05,1.4),(-3.3,3.1,1.4),26),(-1.2,3,1),5,t=t)
    return an
def zt_(x): return 3.25+.35*sn(6*2.3)+.09+(x-2.91)*.364+.150
TE=(3.45,-1.3,zt_(3.45)+.035)
def en_techo(p,t=0,rz=-68,dz=0):
    pon(p,TE[0],TE[1],rz,TE[2]+dz)
    for s in(-1,1): q=Matrix.Rotation(R(rz),3,'Z')@V((s*.15,-.02,0)); p.pie(s,(s*.15,-.02,q.x*1.2*.364/1.2),0,R(-14))
def taburete(): pass
@toma('A12')
def _(d):
    dia_(hora=4.0); K=Cam(); p=panadero(); en_techo(p); taburete(); g=pon(lia(),.15,-2.9,140); dm=domi(-.65,-2.7,140); ban=vac('Bandeja',(0,-.63,.12),p.tor); bl('Ban',(0,0,0),(.62,.40,.04),mat('AlB','#b9bcbd',.35,metal=.9),ban,.01); [esfera('Pan_',(-.18+.18*(i%3),-.09+.18*(i//3),.06),(.085,.07,.055),pinta('PanC','#d39a4e',.7,.25,9),ban,nu=16,nv=10) for i in range(6)]
    def an(t):
        vida(p,t); en_techo(p); p.mano(-1,(-.27,-.55,.035)); p.mano(1,(.27,-.55,.035)); p.cab.rotation_euler=(R(14),0,R(26*sn(t*3.4))); p.mira(.4*sn(t*3.4),-.8); p.cejas(1,-1); p.boc(-.8,.3,.05); p.tor.rotation_euler=(0,R(3*sn(t*6)),0); vida(g,t); g.cab.rotation_euler=(R(-22),0,R(-8)); gvida(dm,t); dm.cab.rotation_euler=(R(-28),0,0); K.va(t/d,((-2.1,-6.6,1.9),(1.9,-1.4,3.05),26),((-2.1,-6.4,2.2),(2.1,-1.4,3.45),28),(3.0,-1.5,4),6,t=t)
    return an
@toma('A13')
def _(d):
    dia_(hora=4.0); K=Cam(); b=berta(); marcador(b); f=voz('A13'); T_=f[1][0]-.12
    def an(t):
        vida(b,t); k=ss(T_-.35,T_,t); pon(b,.35,-3.0,178-176*k,.045,(0,0,12*(1-k)),(0,0),(-.2+.7*pul(t,T_+.25,T_+.6,.1),1.2),(-1.2,.05)); K.va(ss(T_-.1,T_+.18,t),((.15,-7.2,1.55),(.3,-3,1.35),32),((.25,-6.0,1.62),(.32,-3,1.55),46),(.35,-3.4,1.6),4,lin_=True)
    return an
@toma('A14')
def _(d):
    dia_(hora=4.0); K=Cam(); b=berta(); marcador(b); g=lia(); dm=domi(-1.30,-3.25,68)
    def an(t):
        a=hb('A14',t); vida(b,t,0,.6); pon(b,.85,-3.2,-52,.045,(12+5*a,4*sn(t*7),0),(-.4,-.5),(-.2,1.4),(-.9+.5*a,.15+.95*a,.085)); b.tor.rotation_euler[0]=R(9+3*sn(t*9)); q=sn(t*15); b.mano(1,(.24,-.50,.52+.07*q)); b.mano(-1,(-.42,-.06,.16)); vida(g,t,1); pon(g,-.55,-3.95,128,.045,(-20,0,0),(0,.6),(1,-1),(-.6,.2,.035)); g.tor.rotation_euler[0]=R(-9); g.mano(-1,(-.14,-.30,.30)); g.mano(1,(.14,-.30,.30)); gvida(dm,t); dm.cu.location[2]=.22; dm.cab.rotation_euler=(R(-16),0,0); K.va(t/d,((-.75,-7.4,1.35),(.25,-3.2,1.42),30),((-.62,-7.0,1.35),(.25,-3.2,1.45),31),(.5,-3.5,1.5),5,t=t,mano=.012)
    return an
# ---------------- 4. las notas
def farol_mano(g,s=1,p=(.34,-.30,.06),e=20): return farolito(g,s,p,e)
@toma('A15')
def _(d):
    cama_noche(); K=Cam(); g=lia(); fa=vac('FaP',(-.60,.18,.17)); punto((.55,.95,.30),14,'#ffb870',.15); TA.mat; la=mat('Laton','#d9a441',.3,metal=.9); cil('b',(0,0,-.13),.075,.04,la,fa); cil('t',(0,0,.05),.075,.04,la,fa,r2=.03); esfera('lz',(0,0,-.04),(.055,.055,.075),mat('Llama','#ffb445',.5,em=14),fa); punto((0,-.0,-.04),26,'#ffa040',.06,fa); [cil('v',(.066*cs(tau*i/6),.066*sn(tau*i/6),-.04),.006,.16,la,fa,nu=6) for i in range(6)]
    r=random.Random(3); [notita(['nota','nota12','nota90'][i%3],(r.uniform(-.85,.85),r.uniform(.45,1.6),.02+.004*i),r.uniform(-60,60)+180,.24) for i in range(13)]
    def an(t):
        u=ss(.0,.55,t); vida(g,t); g.root.location=(.10,-.98+.12*u,.17-.02*u); g.root.rotation_euler=(R(80),0,R(180)); g.cab.rotation_euler=(R(-72+6*(1-u)),R(5*sn(t*2)),R(-6)); g.mira(.4*sn(t*2.2),-.2); g.cejas(1,-.7); g.boc(-.2,.5*u,.045); g.mano(-1,(-.42,-.26,.52)); g.mano(1,(.42,-.26,.52)); K.va(t/d,((.06,1.75,.24),(.05,-.4,.42),23),((.05,1.5,.24),(.06,-.4,.42),24),(.1,.0,.4),5)
    an.ex=.5; return an
@toma('A16')
def _(d):
    cama_noche(); K=Cam(); g=lia(); dm=domi(.98,-1.6,-50,.0); r=random.Random(8); N_=[]
    for i in range(34): a=r.uniform(0,tau); q=r.uniform(.62,1.9); any(math.hypot(q*cs(a)*.95-hx,-1.25+q*sn(a)-hy)<hr for hx,hy,hr in((.46,-1.28,.40),(.98,-1.62,.44),(0,-1.2,.42))) or (abs(abs(q*cs(a)*.95)-1.05)<.32 and abs(-1.25+q*sn(a)-.35)<.32) or N_.append(notita(['nota','nota12','nota90'][i%3],(q*cs(a)*.95,-1.25+q*sn(a),.012+.0035*i),r.uniform(-70,70),r.uniform(.24,.32)))
    fa=farolito(g,1,(.46,-.26,-.02),60); area((1.2,-3.2,2.4),(0,-1.2,.2),46,.8,'#ffbf80')
    def an(t):
        vida(g,t); pon(g,0,-1.0,0,0,(10,0,20*sn(t*2)),(.5*sn(t*2),-.6),(.9,-.8),(-.4,.3,.04)); g.cad.location[2]=.22; g.pie(-1,(-.20,-.34,0),R(-14)); g.pie(1,(.20,-.34,0),R(14)); g.mano(-1,(-.20,-.36,.14)); g.mano(1,(.40,-.18,.0)); gvida(dm,t); dm.cab.rotation_euler=(R(18),0,R(12*sn(t*3))); K.va(t/d,((.3,-2.9,2.7),(.02,-1.05,.28),27),((.15,-3.1,3.3),(.02,-1.05,.20),27,),(0,-1.1,.6),6)
    an.ex=.9; return an
def nota_mano(id_,img,rx,w=.62):
    cama_noche(); K=Cam(); g=pon(lia(),0,-.6,180,.0); punto((-.5,-1.55,1.25),30,'#ffb060',.12); n=papelito(img,None,w,.04); n.location=(.02,-1.05,.92); n.rotation_euler=(R(-14),R(rx),0); P=mat('Piel#c8875a','#c8875a'); D_=[esfera('Dedo_',(s*w*.47,-1.085,.70),(.055,.035,.085),P,None,(0,R(s*12),0)) for s in(-1,1)]; [g.br[k][q].hide_render or None for k in(0,1) for q in()] ; g.root.location=(0,3,-9); return K,n,D_
def _nota(id_,img,rx):
    def f(d):
        K,n,D_=nota_mano(id_,img,rx); z0=n.location.z
        def an(t): b=.006*sn(t*3); n.location.z=z0+b+.25*(1-ss(0,.14,t))*-1; [setattr(o.location,'z',.70+b-.25*(1-ss(0,.14,t))) for o in D_]; K.va(t/d,((.0,-2.75,.98),(.02,-1.05,.91),46),((.0,-2.5,.98),(.02,-1.05,.91),46),(0,-1.07,.9),5,t=t,mano=.004)
        an.ex=.45; return an
    return f
REG['A17']=_nota('A17','nota12',-4); REG['A18']=_nota('A18','nota90',5)
@toma('A19')
def _(d):
    K,n,D_=nota_mano('A19','notaA',-2); z0=n.location.z; g=pon(lia(),0,-.55,0,0); dm=domi(.86,-.66,-24,.60,.95); bl('Banq',(.86,-.66,.27),(.5,.5,.54),mad('CamaN','#5f3a22','#8a5a36',.2),None,.02); T_=voz('A19')[0][1]-.05
    def an(t):
        k=ss(T_-.10,T_+.10,t); n.location.z=z0-.02-.55*k; [setattr(o.location,'z',.69-.55*k) for o in D_]; vida(g,t); pon(g,0,-.55,0,0,(3,0,0),(0,-.5+1.4*ss(T_+.22,T_+.4,t)),(1,-1),(-.7,.3*k,.035)); [g.mano(s,(s*.30,-.32,.12-.12*k)) for s in(-1,1)]; gvida(dm,t); dm.cab.rotation_euler=(R(-34*ss(T_+.05,T_+.2,t)),0,0); K.va(t/d,((.0,-2.9,1.02),(.02,-1.0,.93),44),((.02,-2.75,1.10),(.06,-1.0,1.06),42),(0,-1.0,1),5,t=t,mano=.004)
    an.ex=.45; return an
# ---------------- 5. las tres
@toma('A20')
def _(d):
    C=dia_(hora=3.0); K=Cam(); G_=gentio(); g=pon(lia(),-.45,-4.4,0); T_=voz('A20')[0][1]
    for q,(x,y,r) in zip(G_,((1.05,-2.6,-12),(-1.45,-2.2,14),(-.05,-.5,0),(1.75,.6,-20),(-1.7,.9,20))): pon(q,x,y,r)
    TT=(T_-.62,T_-.12,T_+.34)
    def an(t):
        campanea(C['ca'],t,TT); 
        for i,q in enumerate(G_): vida(q,t,i,0); k=ss(T_-.3+.06*i,T_-.2+.06*i,t); q.parp(k); q.cab.rotation_euler=(R(6*k),0,0)
        vida(g,t,0,0); g.parp(ss(T_-.15,T_-.05,t)); pon(g,-.45,-4.4,0,.045,(-3,0,4),(.6,.2),(.5,-.4),(-.2,0,.04)); K.va(t/d,((-.05,-7.1,1.05),(.15,0,2.35),25),((-.10,-6.9,1.05),(.12,0,2.25),25),(-.45,-4.7,1.2),6,t=t,mano=.006)
    return an
@toma('A21')
def _(d):
    dia_(hora=3.0); K=Cam(); G_=gentio(); [pon(q,x,y) for q,x,y in((G_[3],1.8,.8),(G_[4],-1.8,1.2))]; g=pon(lia(),0,-4.4,0); T_=voz('A21')[0][0]+.45
    for q,(x,y,r) in zip(G_,((1.15,-2.4,-8),(-1.25,-2.6,10),(.1,-.5,0))): pon(q,x,y,r); q.parp(1); q.cab.rotation_euler=(R(6),0,0)
    def an(t):
        k=ss(T_,T_+.18,t); g.parp((1,1-k*1.06)); a=sn((t-T_-.3)*5.5) if t>T_+.3 else 0; pon(g,0,-4.4,0,.045,(2,-5*k,0),(a,.1),(.2,0),(.4*k,0,.035)); g.cej[1][1].location[2]=.462+.018*k; g.cej[0][1].location[2]=.452; K.va(t/d,((.05,-6.15,1.28),(-.01,-4.4,1.22),45),((.02,-5.95,1.27),(-.06,-4.4,1.23),47),(0,-4.7,1.25),3,t=t,mano=.003)
    return an
def quietos(P=((-1.25,-1.9,160),(1.8,-.9,-30),(-.7,1.3,185),(1.6,2.8,10),(-1.9,3.6,40))):
    G_=gentio()
    for i,(q,(x,y,r)) in enumerate(zip(G_,P)): pon(q,x,y,r); camina(q,.31+.17*i,2.4,.17,.08); q.parp(1)
    return G_
@toma('A22')
def _(d):
    dia_(hora=3.0,luz=.9); K=Cam(); quietos(); g=pon(lia(),.1,-3.9,175); dm=domi(.95,-3.3,-165)
    def an(t):
        vida(g,t); g.cab.rotation_euler=(0,0,R(30*sn(t*2.1))); [setattr(o,'scale',(1,1,.08)) for _,o,_2 in dm.ojos]; K.va(t/d,((.9,-7.3,2.3),(0,0,1.0),24),((.35,-6.6,1.7),(0,0,1.25),24),(0,-2.5,1),6,t=t,mano=.004)
    return an
@toma('A23')
def _(d):
    dia_(hora=3.0,luz=.9); K=Cam(); r=random.Random(5); g=pon(lia(),-.35,-3.6,0); 
    for i in range(9): x,y,z=[(.55,-4.0,1.75),(-1.0,-3.0,2.5),(.1,-3.3,2.65),(1.1,-2.7,2.2),(-.45,-2.2,3.2),(.75,-2.0,3.3),(-1.4,-1.8,3.5),(1.5,-1.5,3.0),(.15,-4.3,2.45)][i]; q,A=paloma((x,y,z),r.uniform(-60,60),0,1.15); q.rotation_euler[0]=R(r.uniform(-10,25)); [setattr(o,'rotation_euler',(0,R(-s*r.uniform(-15,55)),0)) for s,o in A]
    def an(t):
        vida(g,t); a=ss(.35,.75,t); pon(g,-.35,-3.6,0,.045,(-24,0,18),(.7,.6),(1,-.6),(-.1,.5,.04)); g.mano(1,V((.33,-.06,.05)).lerp(V((.44,-.30,.74)),a)); K.va(t/d,((.35,-6.9,.95),(.05,-3.2,1.75),29),((.15,-6.7,1.0),(.05,-3.2,1.8),30),(-.1,-3.8,1.6),5,t=t,mano=.004)
    return an
@toma('A24')
def _(d):
    dia_(hora=3.0,luz=.9); K=Cam(); g=pon(lia(),.3,-3.3,8); m=ManoG(4.6); m.pon((14,10,12,16),.5,('p',.0)); orienta(m,0,0,0); D0=V((.2,-2.8,0)); 
    def an(t):
        u=ss(.1,d*.75,t); vida(g,t); a=ss(d*.35,d*.6,t); pon(g,.3,-3.3,8,.045,(14-10*a,0,-10+10*a),(0,-.7+.5*a),(1,-1),(-.6,.35*a,.04)); g.mano(-1,(-.14,-.30,.26*a+.05)); g.mano(1,(.14,-.30,.26*a+.05)); 
        q=SV.to_track_quat('Y','Z').to_matrix()@Matrix.Rotation(R(0),3,'Y'); m.r.rotation_mode='QUATERNION'; m.r.rotation_quaternion=q.to_quaternion(); m.r.location=D0+SV*13+q@V((0,0,17-12.6*u)); K.va(t/d,((-.7,-7.6,3.1),(.1,-2.6,.55),25),((-.5,-7.3,2.8),(.1,-2.6,.75),25),(.3,-3.4,1),6,t=t)
    return an
# ---------------- 6. la mano
@toma('A25')
def _(d):
    dia_(hora=3.0,luz=.8); K=Cam(); quietos(((1.4,-.6,-30),(-1.5,1.6,150),(.9,2.6,185),(-1.9,4.4,30),(2.0,4.8,0))); g=pon(lia(),-.75,-4.0,172); m=ManoG(3.4)
    def an(t):
        u=1-(1-min(1,t/(d*.8)))**2.2; orienta(m,-16,196-8*u,0); m.pon((8+8*u,6+8*u,8+8*u,12+8*u),.62,('p',.05+.15*u)); m.r.location=(.55,2.6,16.5-7.4*u); vida(g,t); g.cab.rotation_euler=(R(-16*u),0,R(-6)); g.tor.rotation_euler[0]=R(-8*u); g.root.location[1]=-4.0-.25*ss(.4,.9,t); K.va(t/d,((.45,-7.7,.95),(.05,0,2.5),21),((.55,-7.9,.95),(.05,0,3.1),21),(0,-1,3),6,t=t,mano=.012)
    return an
@toma('A26')
def _(d):
    dia_(hora=3.0,luz=.8); K=Cam(); g=lia(); dm=domi(-2.15,-1.75,20); m=ManoG(4.7)
    def an(t):
        orienta(m,-4,-90,8); m.pon((22+4*sn(t*3),18+4*sn(t*3+.5),20+4*sn(t*3+1),24),.35,('p',.3)); m.r.location=(2.2-2.4*t/d*1.4,4.6,14.2-.3*sn(t*2)); vida(g,t); u=ss(.0,.4,t); pon(g,-1.45,-.65,40,.045,(-20,0,28),(.7,.6),(1,-1),(-.8,.5,.04)); g.cad.location[2]=.40-.10*u; g.mano(-1,(-.13,-.30,.40)); g.mano(1,(.13,-.30,.40)); gvida(dm,t); dm.cab.rotation_euler=(R(-22),0,R(30)); K.va(t/d,((1.6,-6.2,.9),(-.8,2.0,4.3),19),((1.4,-6.6,.9),(-.9,2.0,4.6),19),(-1.8,-.8,1.2),7,t=t,mano=.01)
    return an
def gorro_punto(p): bpy.context.view_layer.update(); return p.cab.matrix_world@V((0,.05,1.16))
@toma('A27')
def _(d):
    dia_(hora=3.0,luz=.8); taburete(); K=Cam(); p=panadero(); p.parp(1); m=ManoG(2.7); pp=pellizca(m); orienta(m,-6,-108,-6); bpy.context.view_layer.update(); off=m.r.matrix_world.to_3x3()@V(pp); A_,B_=V((-.75,-1.5,.05)),V(TE)
    def an(t):
        u=ss(d*.10,d*.80,t); q=A_.lerp(B_,u)+V((0,0,2.1*sn(math.pi*u)*(1-.35*u))); vida(p,t,0,0); p.parp(1); w=(1-ss(d*.78,d*.92,t))*ss(d*.05,d*.2,t); pon(p,q.x,q.y,-68*u,q.z); p.root.rotation_euler[1]=R(9*sn(t*9)*w); [p.pie(s,(s*.13,.08*sn(t*11+s)*w,-.03*w)) for s in(-1,1)]; [p.mano(s,(s*(.36+.10*w),-.05,.05+.18*w)) for s in(-1,1)]; h=gorro_punto(p)+V((0,0,.17)); re=ss(d*.86,d,t); m.r.location=h-off+V((0,0,2.3*re)); (pellizca(m,1-.35*re) if re>0 else 0); K.va(t/d,((-1.6,-6.7,1.5),(.3,-1.2,1.9),24),((-1.5,-6.4,1.7),(2.1,-1.2,3.2),24),(1.8,-1.4,2.5),7,t=t)
    return an
@toma('A28')
def _(d):
    dia_(hora=3.0,luz=.9,col={2:'azul'},rot=140); K=Cam(); m=ManoG(2.9); pellizca(m); b,z,c=MUR['rosa']; ro=_A._mur('Mupint',b,z,None,peso=.6); v=[];n=60; X=-(AN+AC)+.012
    g=vac('Broch'); cil('BrM',(0,0,1.35),.085,2.7,mad('Rojo','#8e2a22','#b5463a',.0),g); cil('BrF',(0,0,-.08),.20,.34,mat('AlB','#b9bcbd',.35,metal=.9),g); loft('BrC',[(-.75,.10,.19,0),(-.55,.17,.21,0),(-.22,.18,.18,0)],pinta('PelB','#d98a90',.9,.2,14,.6),g,26); F=[]
    PZ=[]; n=64; ya,yb=.62,5.38
    for j in range(n): y0=ya+(yb-ya)*j/n; y1=ya+(yb-ya)*(j+1)/n+.002; PZ.append((y0,malla('Pin_',[(X,y0,.02),(X,y1,.02),(X,y1,3.18),(X,y0,3.18)],[(0,1,2,3)],ro,None,None,False)))
    q=Matrix.Rotation(R(52),3,'Y')
    lib.S.view_layers[0].update()
    def an(t):
        u=ss(-.1,d*.95,t); y=.75+4.3*u; g.location=(X+.80,y,3.25+.03*sn(t*13)); g.rotation_euler=(q@Matrix.Rotation(R(6*cs(t*13)),3,'X')).to_euler()
        for y0,o in PZ: o.hide_render=y0>y+.12
        orienta(m,-6,-108,-4); bpy.context.view_layer.update(); of=m.r.matrix_world.to_3x3()@V((m.tip[0]+m.punta)/2); m.r.location=g.matrix_world@V((0,0,2.35))-of; K.va(t/d,((3.0,1.8,1.3),(-3.3,3.0,2.55),19),((3.0,2.3,1.3),(-3.3,3.0,2.55),19),(-2.8,3,2),6,t=t)
    return an
@toma('A29')
def _(d):
    dia_(hora=3.0,luz=.8); [o.location.__setitem__(slice(0,2),(1.15,.1)) for o in lib.S.collection.objects if o.name.split('.')[0]=='Boton']; K=Cam(); m=ManoG(2.3); dm=domi(-.24,-3.40,-20,e=1.15); g=pon(lia(),-1.49,-3.75,112); pellizca(m,0); T_=voz('A29')[0][0]+.62; orienta(m,-6,-108,-13)
    def an(t):
        k=ss(T_-.14,T_,t); p=pellizca(m,.42+.58*k); bpy.context.view_layer.update(); of=m.r.matrix_world.to_3x3()@V(p); s=max(0,t-T_); base=V((-.24,-3.40,.06))+Matrix.Rotation(R(-20),3,'Z')@V((0,.60*1.15,.68*1.15)); q=base+V((.10*(1-ss(0,T_-.05,t)),1.15*(1-ss(0,T_-.05,t)),2.6*(1-ss(0,T_-.15,t))))+V((-.1*s,0,2.1*ss(T_+.05,T_+1.0,t))); m.r.location=q-of
        gvida(dm,t)
        if s>0: bpy.context.view_layer.update(); a=ss(T_,T_+.35,t); cuelga(dm,m,p,-30,10*sn(s*8)*a,0); dm.root.rotation_euler=(R(62*a),0,0); Q=Euler((R(62*a),0,0)).to_matrix(); dm.root.location=-(Q@(V((0,.60,.68))*dm.esc)); palas(dm,60+30*sn(t*38)); pico(dm,30); [setattr(o,'scale',(1.15,1,1.2)) for _,o,_2 in dm.ojos]
        vida(g,t); g.cab.rotation_euler=(R(-6-18*ss(T_,T_+.5,t)),0,0); g.cejas(1,-1); g.boc(-.6,.8*ss(T_-.1,T_+.1,t),.05); a=ss(T_,T_+.25,t); [g.mano(j,V((j*.33,-.06,.05)).lerp(V((j*.24,-.42,.50)),a)) for j in(-1,1)]; K.va(t/d,((-.64,-7.85,1.2),(-.44,-3.45,1.3),29),((-.74,-8.15,1.2),(-.44,-3.35,2.0),27),(-.24,-3.55,1.5),5,t=t,mano=.012)
    return an
@toma('A30')
def _(d):
    dia_(hora=3.0,luz=.8); K=Cam(); g=lia()
    def an(t):
        a=hb('A30',t); vida(g,t,0,0); u=ss(0,.3,t); g.root.location=(-.1,-3.4-.35*u,.045); camina(g,t*(t<.3)+.3*(t>=.3),3,.16,.08,0,14,False); g.tor.rotation_euler=(R(14),0,0); pon(g,-.1,-3.4-.35*u,0,.045,(-26,0,0),(0,.8),(-.1,1.1),(-.5,.7+1.0*max(a,.2),.10)); g.mano(-1,(-.42,-.28,.66)); g.mano(1,(.42,-.28,.66)); K.va(t/d,((.2,-6.4,2.55),(-.06,-3.6,1.15),36),((.1,-5.9,2.5),(-.08,-3.7,1.18),42),(-.1,-4.0,1.3),3.5,t=t,mano=.014)
    return an
@toma('A31')
def _(d):
    dia_(hora=3.0,luz=.8); K=Cam(); m=ManoG(2.6); orienta(m,-6,-108,-6); p=pellizca(m); m.r.location=(.5,-1.0,6.7); dm=domi(0,0,e=1.15); g=pon(lia(),.62,-4.0,-160)
    def an(t):
        s=math.exp(-t*1.6); m.r.location=(.5+.12*sn(t*14)*s,-1.0,6.7); bpy.context.view_layer.update(); cuelga(dm,m,p,-30+25*sn(t*1.4),22*sn(t*6)*s,0); gvida(dm,t); palas(dm,30+25*sn(t*30)*s); vida(g,t); g.cab.rotation_euler=(R(-22),0,R(6)); [g.mano(j,(j*.40,-.20,.62)) for j in(-1,1)]; K.va(t/d,((-.15,-7.2,1.15),(-.35,0,3.6),24),((-.15,-6.9,1.2),(-.35,0,3.75),25),(-.2,-1.3,3.5),6,t=t,mano=.004)
    return an
@toma('A32')
def _(d):
    dia_(hora=3.0,luz=.7); K=Cam(); g=lia(); T_=voz('A32')[1][0]; so=[o for o in lib.S.collection.objects if o.name.startswith('Sol')][0]
    def an(t):
        u=ss(T_-.05,T_+.75,t); vida(g,t,3,.6); pon(g,0,-3.6,0,.045,(6-44*u,0,0),(0,-.4+1.3*u),(1,-1),(-.5,.15+.55*u,.05)); so.data.energy=3.6*(1-.75*u); K.va(t/d,((.05,-5.9,1.30),(0,-3.6,1.24),44),((.03,-5.4,1.75),(0,-3.6,1.34),50),(0,-3.95,1.3),2.6,t=t,mano=.004)
    return an
# ---------------- 7. la niña
APO=[None]
def _apoya(g):
    """las manos de la niña grande descansan encima de la mesa, nunca adentro"""
    m0=dict(g._m); u0=dict(g.ult)
    for s in(-1,1):
        for _ in range(3):
            bpy.context.view_layer.update(); H=[o for q in g.br if q[0]==s for o in (q[2],q[3])]; w=[o.matrix_world@v.co for o in H for v in o.data.vertices]; z=min(p.z for p in w); y=max(p.y for p in w); dz=-.13-z
            if dz<=.004 or min(p.y for p in w)>38: break
            a=g._m[s]; g.mano(s,V(a[0])+g.tor.matrix_world.to_3x3().inverted()@V((0,0,dz+.02)),V((s*.75,.25,-.12)),*a[2:])
    g._m.clear(); g._m.update(m0); g.ult.clear(); g.ult.update(u0)   # cada cuadro parte de lo mismo
def _mundo(o):
    m=o.data; n=len(m.vertices); c=np.empty(n*3,np.float32); m.vertices.foreach_get('co',c); M=np.array(o.matrix_world); return c.reshape(-1,3)@M[:3,:3].T+M[:3,3]
CAND=sorted([(dx,dy) for dx in range(-90,91,10) for dy in range(-10,111,10)],key=lambda q:q[0]**2*1.2+q[1]**2)
class Trenzas:
    """busca para cada trenza el giro más chico, igual en toda la toma, con el que no toca brazos, manos ni ropa"""
    def __init__(s,an,d): s.an=an; s.d=d; s.L=list(lib.LIAS); s.of=None; s.ult={}
    def base(s,tr):
        e=tuple(tr.rotation_euler); u=s.ult.get(tr.name); return u[0] if u and max(abs(a-b) for a,b in zip(e,u[1]))<1e-6 else e
    def pon(s):
        for g in s.L:
            for q,tr in g.trenzas:
                b=s.base(tr); dx,dy=s.of.get(tr.name,(0,0)); tr.rotation_euler=(b[0]+R(dx),b[1]-q*R(dy),b[2]); s.ult[tr.name]=(b,tuple(tr.rotation_euler))
    def calcula(s):
        NF=max(2,round(s.d*24)); paso=max(1,NF//24); s.of={}; peor={tr.name:np.zeros(len(CAND)) for g in s.L for _,tr in g.trenzas}
        for f in sorted(set(list(range(0,NF,paso))+[NF-1])):
            s.an(f/24); bpy.context.view_layer.update()
            for g in s.L:
                if g.root.location[2]<-50: continue
                Mi=np.array(g.cab.matrix_world.inverted()); piel=[_mundo(o) for q in g.br for o in (q[1].o,q[2],q[3]) if not o.hide_render]+[_mundo(o) for o in g.tor.children if o.type=='MESH' and o.name.split('.')[0] in('Cami','Tir','Peto','Buf','Cuer')]
                P=np.concatenate(piel); P=P@Mi[:3,:3].T+Mi[:3,3]; piso=g.root.location[2]
                for q,tr in g.trenzas:
                    b=s.base(tr); C=[(np.array(o.location),max(o.scale) if max(o.scale)<.5 else 0,o) for o in tr.children if o.type=='MESH']
                    X=[]; Rr=[]
                    for o in tr.children:
                        n=o.name.split('.')[0]
                        if n in('Tz','Tp','Mo','Laz'): v=_loc(o); c=v.mean(0); X.append(c); Rr.append(np.linalg.norm(v-c,axis=1).mean()*1.04)
                    X=np.array(X); Rr=np.array(Rr); t0=np.array(tr.location); Q=P[(np.abs(P-t0)<.85).all(1)]
                    if not len(Q): continue
                    for k,(dx,dy) in enumerate(CAND):
                        E=np.array(Euler((b[0]+R(dx),b[1]-q*R(dy),b[2])).to_matrix()); Y=X@E.T+t0
                        D_=np.sqrt(((Y[:,None]-Q[None])**2).sum(2)).min(1); m=(Rr+.012-D_).max()
                        W=Y@np.array(g.cab.matrix_world)[:3,:3].T+np.array(g.cab.matrix_world)[:3,3]; e_=g.root.scale[0]; m=max(m,((piso-W[:,2])/e_+Rr).max()) if s.piso else m
                        # que tampoco se meta en la cara: abajo la cabeza es casi una bola
                        h=Rr[2:]*.75-(np.sqrt(((Y[2:]-np.array((0,0,.25)))/np.array((.42,.38,.36)))**2).sum(1)**.5-1)*.38; h=h.max()
                        if k==0: h0=h
                        m=max(m,h-max(h0,-.01)-.012)
                        peor[tr.name][k]=max(peor[tr.name][k],m)
        for n,v in peor.items():
            ok=np.where(v<=0)[0]; k=int(ok[0]) if len(ok) else int(v.argmin()); s.of[n]=CAND[k]
            if '--ver' in sys.argv or VER[0]: print('TRENZA',n,CAND[k],round(float(v[k]),3),flush=True)
VER=[0]
def _loc(o):
    m=o.data; n=len(m.vertices); c=np.empty(n*3,np.float32); m.vertices.foreach_get('co',c); M=np.array(o.matrix_basis); return c.reshape(-1,3)@M[:3,:3].T+M[:3,3]
ROPA=('Falda','Pier','DelP','Peto','Bols','Cab','Cuer','Cami')
def _obst(g):
    """ropa y cabeza del personaje, en coordenadas del tronco"""
    from mathutils.bvhtree import BVHTree
    Ti=np.array(g.tor.matrix_world.inverted()); B=[]
    for o in list(g.tor.children)+list(g.cab.children)+list(g.root.children):
        n=o.name.split('.')[0]
        if o.type!='MESH' or n not in ROPA or o.hide_render: continue
        c=_mundo(o)@Ti[:3,:3].T+Ti[:3,3]; b=BVHTree.FromPolygons(c.tolist(),[tuple(q.vertices) for q in o.data.polygons]); ce=c.mean(0)
        k=sum(1 if b.find_nearest(V(c[i]))[1].dot(V(c[i]-ce))>0 else -1 for i in range(0,len(c),max(1,len(c)//24))); B.append((n,b,1 if k>=0 else -1))
    return B
def _hunde(B,w,s,p,c,basta=9):
    """cuánto se mete el brazo (hombro fijo, mano en p, codo hacia c) en la ropa o la cabeza"""
    a=V((s*.185*w,0,.355)); p=V(p); d=p-a; h=.44**2-d.length_squared; h=(.5*(h+(h*h+.0004)**.5))**.5*.5; n=c-d*(c.dot(d)/max(1e-6,d.length_squared)); n=n.normalized() if n.length>1e-5 else V((0,0,-1)); m=(a+p)/2+n*h; f=(p-m).normalized(); peor=0
    for x,r,mano in ((p+f*.035,.066,1),(p-(p-m)*.4+n*h*.1,.075,1),(p+f*.05+V((-s*.045,-.035,0)),.036,1),(m,.076,0),(p-(p-m)*.7+n*h*.1,.076,0),(a+(m-a)*.45+n*h*.12,.086,0),(a+(m-a)*.75+n*h*.1,.083,0)):
        for nm,b,si in B:
            if not mano and nm in('Cuer','Cami'): continue
            z=b.find_nearest(x)
            if z[0] is None: continue
            q=(x-z[0]).length; e=r+q if (x-z[0]).dot(z[1])*si<0 else r-q
            if e>peor:
                peor=e
                if peor>basta: return peor
    return peor
POLO=(None,(1.1,.10,-.30),(1.0,-.45,-.45),(.9,.55,-.35))
CB=sorted([(dx/100,dy/100,dz/100,k) for dx in range(-4,33,4) for dy in range(-20,17,4) for dz in range(-12,21,4) for k in range(4)],key=lambda q:q[0]**2+q[1]**2+q[2]**2+.0022*(q[3]>0))
def calcula_brazos(an,d,GN):
    """para cada brazo, la corrección más chica, igual en toda la toma (así no tiembla), con la que no se mete en nada"""
    NF=max(2,round(d*24)); paso=max(1,NF//16); D_={}
    for f in sorted(set(list(range(0,NF,paso))+[NF-1])):
        an(f/24); bpy.context.view_layer.update()
        for g in GN:
            if g.root.location[2]<-50: continue
            B=_obst(g)
            for q in g.br:
                if q[2].hide_render or q[0] not in g.ult: continue
                p,c,_r=g.ult[q[0]]; D_.setdefault((g.root.name,q[0],g.w),[]).append((B,V(p),V(c) if c else V((q[0]*.6,.35,-.7))))
    R_={}
    for (nm,s,w),L in D_.items():
        m0=max(_hunde(B,w,s,p,c) for B,p,c in L)
        if m0<=.012: continue
        mej=(m0,CB[0])
        for cb in CB:
            pe=0
            for B,p,c in L:
                pe=max(pe,_hunde(B,w,s,p+V((s*cb[0],cb[1],cb[2])),c if cb[3]==0 else V((s*POLO[cb[3]][0],)+POLO[cb[3]][1:]),mej[0]))
                if pe>=mej[0]: break
            if pe<mej[0]: mej=(pe,cb)
            if mej[0]<=.006: break
        R_.setdefault(nm,{})[str(s)]=list(mej[1])+[round(m0,3),round(mej[0],3)]
    return R_
def _brazos(g,dat):
    for q in g.br:
        cb=dat.get(g.root.name,{}).get(str(q[0]))
        if not cb or q[0] not in g.ult: continue
        s=q[0]; p,c,rot=g.ult[s]; u=dict(g.ult); type(g).mano(g,s,V(p)+V((s*cb[0],cb[1],cb[2])),V(c) if cb[3]==0 and c else None if cb[3]==0 else V((s*POLO[cb[3]][0],)+POLO[cb[3]][1:]),rot); g.ult.clear(); g.ult.update(u)
BRAZ=json.load(open('brazos.json')) if os.path.exists('brazos.json') else {}
TREN=json.load(open('trenzas.json')) if os.path.exists('trenzas.json') else {}
def envuelve(n,f):
    """a cada toma: las manos grandes sobre la mesa y las trenzas fuera de los brazos"""
    def ff(d):
        APO[0]=None; lib.LIAS.clear(); lib.GENTE.clear(); an=f(d); g=APO[0]; GN=list(lib.GENTE)
        def cn(t):
            an(t)
            for q in GN: _brazos(q,BRAZ.get(n,{}))
            if g is not None: _apoya(g)
        T_=Trenzas(cn,d); T_.piso=n=='A15'; T_.dos=g is not None
        def bn(t):
            if T_.of is None: T_.of={k:tuple(v) for k,v in TREN.get(n,{}).items()}
            cn(t); T_.pon()
        bn.__dict__.update(getattr(an,'__dict__',{})); bn.T_=T_; bn.crudo=an; bn.GN=GN; return bn
    return ff
def grande(cara=1.,volc=True,**k):
    cuarto(k.pop('lluvia',False),volc=volc,ninos=k.pop('ninos',False)); C=calle(vol=False,y1=30,hora=k.pop('hora',3.0)); mundo('#aebfd0',.30); g=lia_g(); g._m={}; _om=g.mano; g.mano=lambda s,p,codo=None,rot=(0,0,0):(g._m.__setitem__(s,(p,codo,rot)),_om(s,p,codo,rot))[1]; APO[0]=g; silla_g(g); [g.mano(s,(s*.33,-.36,.155)) for s in(-1,1)]; g.tor.rotation_euler[0]=R(12); area((-14,-6,30),(0,40,30),34000*cara,16,'#ffe0c0'); area((2.5,-12,4.5),(0,-3,1.2),330,3,'#ffe6cc'); return C,g
@toma('A33')
def _(d):
    C,g=grande(); K=Cam(); l=pon(lia(),-.6,-4.6,178)
    def an(t):
        u=1-(1-min(1,t/1.0))**2.5; vida(g,t); g.tor.rotation_euler[0]=R(4+12*u); g.cab.rotation_euler=(R(4+18*u),0,R(5+2*sn(t*1.3))); g.mira(.1,-1.3); g.boc(.25,.10,.045); g.cejas(.8,-.6); vida(l,t); l.cab.rotation_euler=(R(-28),0,0); K.va(t/d,((.35,-8.2,.70),(.1,8,7.2),21),((.35,-8.9,.78),(.1,8,8.9),21),(-.2,-3,1.2),9,t=t,mano=.006)
    return an
@toma('A34')
def _(d):
    C,g=grande(1.2); K=Cam(); f=voz('A34'); T_=f[1][0]; l=pon(lia(),0,-3.6,0)
    def an(t):
        vida(g,t); g.tor.rotation_euler[0]=R(12); g.cab.rotation_euler=(R(18),0,R(-14+16*ss(T_-.2,T_+.2,t))); g.mira(.2,-1.2); g.cejas(.7,-.6); g.boc(.35,.03,.045)
        if t<T_-.02: u=t/T_; K.pon((-13+2*u,0,34),(-7,46,27-1.5*u),29,(-12,40,25),12)
        else: u=(t-T_)/(d-T_); K.pon((1.0,-5+5*u,25),(.6,46,31.5),30,(0,34,31),14)
    return an
@toma('A35')
def _(d):
    C,g=grande(1.2); K=Cam()
    def an(t):
        a=hb('A35',t); vida(g,t); g.tor.rotation_euler[0]=R(12); g.cab.rotation_euler=(R(20),R(5),R(4+2*sn(t))); g.mira(.0,-1.2); g.cejas(.8,-.9); g.boc(.3-.2*a,.9*a,.045); K.va(t/d,((3,-6,16),(.5,46,29.5),30),((2.4,-3,17),(.5,46,29.8),31),(0,34,31),12,t=t)
    return an
@toma('A36')
def _(d):
    C,g=grande(1.); yeso(g); area((66,-30,40),(26,48,-6),70000,30,'#fff0dc'); K=Cam()
    def an(t):
        u=t/d; vida(g,t); g.cab.rotation_euler=(R(14),0,R(26)); g.mira(.4,-.9); g.cejas(.2,-1); g.boc(-.5,0,.05); K.va(u,((44,-16,14),(25,48,-3),32),((48,-30,26),(14,46,9),30),(26,46,0),14)
    return an
@toma('A37')
def _(d):
    cuarto(False,ninos=True); mundo('#aebfd0',.5); K=Cam(); g=lia_g(E_,58,-18,-38); g.root.rotation_euler[2]=R(148); silla_g(g); area((-30,-20,60),(-66,62,20),160000,40,'#ffe6c8')
    import gigante as GG
    def an(t):
        vida(g,t); g.cab.rotation_euler=(R(-6),R(-8),R(10)); g.tor.rotation_euler[0]=R(4); g.mano(-1,(-.20,-.42,.30)); g.mano(1,(.20,-.42,.30)); GG.juega(t); K.va(t/d,((-34,-46,46),(-66,100,42),30),((-38,-36,46),(-68,100,43),31),(-70,105,45),9)
    an.ex=.1; return an
@toma('A38')
def _(d):
    C,g=grande(1.2); yeso(g); K=Cam()
    def an(t):
        a=hb('A38',t); vida(g,t); g.tor.rotation_euler[0]=R(10); u=ss(.2,.7,t); g.cab.rotation_euler=(R(12+4*u),R(-4),R(-34+30*u)); g.mira(-.7+.7*u,-.4-.7*u); g.cejas(.7,-1.1); g.boc(-.5+.2*a,.8*a,.05); K.va(t/d,((10,-14,27),(-1.5,46,29),30),((9,-10,27),(-.8,46,29.5),31),(0,34,31),10,t=t)
    return an
def sinbrazo(g,k=1):
    for q in g.br:
        if q[0]==k: [setattr(o,'hide_render',True) for o in (q[1].o,q[2],q[3])]
def en_palma(d,id_):
    """la niña los tiene parados en la palma, su brazo izquierdo sale del hombro"""
    C,g=grande(1.1,volc=False); sinbrazo(g); e=4.3; m=ManoG(e,largo=7.9); q=(Matrix.Rotation(R(-16),3,'Z')@Matrix.Rotation(R(-99),3,'X')); m.r.rotation_mode='QUATERNION'; m.r.rotation_quaternion=q.to_quaternion(); m.pon((14,11,13,18),.45,('p',-.15)); m.r.location=(1.4,9.3,16.4); area((3,-9,22),(0,8,17),700,4,'#ffe6cc'); l=lia(); l.root.scale=(1.45,)*3; dm=domi(0,0,e=1.5); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); ob=m.o.evaluated_get(dg); M=ob.matrix_world; iv=M.inverted()
    def alto(x,y): h=ob.ray_cast(iv@V((x,y,30)),(iv.to_3x3()@V((0,0,-1))).normalized()); return (M@h[1]).z if h[0] else 16.4
    g.alto=alto; g.z0=16.4; return C,g,m,l,dm,Cam()
@toma('A39')
def _(d):
    C,g,m,l,dm,K=en_palma(d,'A39'); zl,zd=g.alto(.2,6.9),g.alto(1.75,7.1); w=.10+max(g.alto(.2+a,6.9+b) for a in(-.17,0,.17) for b in(-.12,.05)); 
    def an(t):
        a=hb('A39',t); s=.10*sn(t*1.6); m.r.location[2]=16.4+s; pon(l,.2,6.9,158,w+s,(-22,0,0),(0,.7),(.8,-.3),(.6,.2,.05)); vida(l,t); pon(dm,1.75,7.1,190,zd+.09+s); gvida(dm,t); dm.cab.rotation_euler=(R(-24),0,0); vida(g,t); g.tor.rotation_euler[0]=R(10); g.cab.rotation_euler=(R(17),0,R(3)); g.mira(0,-1.0); g.cejas(.7,-.7); g.boc(.35-.2*a,.8*a,.045); K.va(t/d,((3.6,-3.4,21.0),(.6,20,21.3),25),((2.9,-2.2,20.6),(.6,20,21.6),26),(.5,7,17.6),6,t=t)
    return an
@toma('A40')
def _(d):
    C,g,m,l,dm,K=en_palma(d,'A40'); f=voz('A40'); w=.10+max(g.alto(.2+a,6.9+b) for a in(-.17,0,.17) for b in(-.12,.05)); zd=g.alto(1.75,7.1)
    def an(t):
        a=hb('A40',t); s=.10*sn(t*1.6+1); m.r.location[2]=16.4+s; vida(l,t,1); u=ss(f[0][1]-.1,f[0][1]+.3,t); pon(l,.2,6.9,172,w+s,(-26,0,0),(0,.7),(.8,-.3),(.6,.2,.05)); pon(dm,1.75,7.1,176,zd+.09+s); gvida(dm,t); g.tor.rotation_euler[0]=R(12); vida(g,t); g.cab.rotation_euler=(R(18),R(6*u),R(-3)); g.mira(0,-1.0); g.cejas(.9,-.7); g.boc(.4-.2*a,.8*a,.045); K.va(t/d,((1.95,.4,20.7),(1.15,40,26.8),27),((1.85,-.4,20.5),(1.15,40,27.0),27),(.5,30,26),5,t=t)
    return an
@toma('A41')
def _(d):
    C,g=grande(1.); K=Cam(); m=ManoG(2.0); n=papelito('nota12',None,2.0,.0); n.location=(.05,-2.3,.17); n.rotation_euler=(R(-90),0,R(8)); bo=vac('Goma'); bl('GoA',(0,0,.22),(.62,.34,.44),pinta('GomaR','#e2808a',.85,.06,3),bo,.07); bl('GoB',(0,0,.66),(.64,.36,.50),mat('GomaF','#3f6f9c',.6),bo,.02); pellizca(m); orienta(m,-6,-108,-13); bpy.context.view_layer.update(); l=pon(lia(),-1.6,-2.0,72); P_=[esfera('Mig',(.05+random.uniform(-.8,.8),-2.3+random.uniform(-.7,.7),.20),(random.uniform(.02,.05),.02,.02),pinta('GomaR','#e2808a',.85,.06,3),None,(0,0,random.uniform(0,3)),nu=8,nv=6) for _ in range(26)]
    def an(t):
        x=.02+.50*sn(t*11); y=-2.55+.22*t; bo.location=(x,y,.245); bo.rotation_euler=(R(8),R(6*cs(t*11)),R(8)); bpy.context.view_layer.update(); of=m.r.matrix_world.to_3x3()@V((m.tip[0]+m.punta)/2); m.r.location=V((x,y,1.18))-of; vida(l,t); l.cab.rotation_euler=(R(12),0,R(4*sn(t*5))); l.cejas(.9,-1); l.boc(-.8,.3,.04)
        for i,q in enumerate(P_): q.hide_render=i/26>t/d
        K.va(t/d,((-.9,-6.3,2.7),(-.1,-2.2,.75),29),((-.8,-6.0,2.5),(-.1,-2.2,.8),30),(0,-2.4,.6),5,t=t)
    return an
def dedo(e=2.3): m=ManoG(e); m.pon((5,84,90,92),.0,(10,62)); return m
@toma('A42')
def _(d):
    C,g=grande(1.); sinbrazo(g); K=Cam(); m=dedo(); l=lia(); area((-3.5,-9,4.2),(0,-3.2,1.8),260,2.5,'#ffe6cc'); dm=domi(.95,-3.1,-50)
    def an(t):
        u=ss(.0,d*.9,t); a=ss(.15,.55,t); orienta(m,-16,192,-10); bpy.context.view_layer.update(); of=m.r.matrix_world.to_3x3()@V(m.tip[0]); m.r.location=V((.42,-2.95,3.3-.95*u))-of; vida(l,t); pon(l,-.35,-3.2,40,.045,(-24,0,0),(.2,.7),(.8,-.6),(.5,.3,.05)); l.mano(1,V((.33,-.06,.05)).lerp(V((.26,-.34,.78)),a),(1,.2,-.3)); gvida(dm,t); dm.cab.rotation_euler=(R(-24),0,0); K.va(t/d,((-.5,-7.4,1.1),(.1,0,2.35),26),((-.4,-7.0,1.1),(.1,0,2.2),27),(0,-3.2,1.6),6,t=t)
    return an
@toma('A43')
def _(d):
    C,g=grande(1.); sinbrazo(g); K=Cam(); m=dedo(); l=lia(); area((-3.5,-9,4.2),(0,-3.2,1.8),260,2.5,'#ffe6cc'); T_=voz('A43')[1][0]+.05
    pon(l,-.35,-3.2,40,.045); l.mano(1,(.26,-.36,.80),(1,.2,-.3)); bpy.context.view_layer.update(); h=[q for q in l.br if q[0]==1][0][2]; H_=(h.matrix_world@V((0,0,0)))+V((.02,-.0,.085))
    def an(t):
        u=ss(T_-.35,T_,t); re=.018*sn((t-T_)*16)*math.exp(-(t-T_)*4) if t>T_ else 0; orienta(m,-16,192,-10); bpy.context.view_layer.update(); of=m.r.matrix_world.to_3x3()@V(m.tip[0]); m.r.location=H_+V((0,0,.128*2.3*.95+.30*(1-u)+re))-of; vida(l,t); l.cab.rotation_euler=(R(-26),0,R(6*u)); l.mira(.3,.8); l.cejas(.8,-.5); l.boc(.5+.7*u,.1+.4*u,.055); l.mano(1,(.26,-.36,.80+re),(1,.2,-.3)); K.va(t/d,((-.75,-6.3,1.30),(.0,-3.2,1.62),35),((-.7,-6.0,1.30),(.0,-3.2,1.65),36),(0,-3.4,1.5),4,t=t)
    return an
@toma('A44')
def _(d):
    C,g=grande(1.3); K=Cam(); l=lia(); dm=domi(.75,-3.7,175)
    def an(t):
        vida(g,t); g.tor.rotation_euler[0]=R(14); g.cab.rotation_euler=(R(20+4*sn(t*5)*ss(.3,.6,t)),0,R(-3)); g.mira(0,-1.2); g.cejas(.8,-.4); g.boc(.5,.12,.05); vida(l,t); pon(l,-.35,-4.2,176); a=ss(.1,.4,t); l.cab.rotation_euler=(R(-28),R(5*sn(t*6)),0); l.mano(1,V((.33,-.06,.05)).lerp(V((.42+.08*sn(t*12),-.06,.86)),a)+V((.2,-.08,0))*sn(tau*a/2),(1,.1,.1)); gvida(dm,t); dm.cab.rotation_euler=(R(-28),0,0); palas(dm,20*abs(sn(t*9))); K.va(t/d,((.3,-8.5,.80),(.1,8,8.4),23),((.25,-8.2,.80),(.1,8,8.5),23.5),(0,-3,1.2),9,t=t)
    return an
# ---------------- 8. la otra campana
@toma('A45')
def _(d):
    C,g=grande(1.2); K=Cam(); T_=voz('A45')[1][1]+.12; TT=(T_,T_+.45,T_+.9)
    def an(t):
        vida(g,t,0,.5); k=ss(T_,T_+.12,t); k2=ss(T_+.2,T_+.55,t); g.tor.rotation_euler[0]=R(12-8*k); g.cab.rotation_euler=(R(18-16*k),0,R(2-38*k2)); g.mira(-.9*k2,-1.1*(1-k)+.4*k2); g.cejas(.5+.2*k,-.4-.4*k); g.boc(.4-1.2*k,.05+.5*k*(1-k2),.045); K.va(t/d,((2,-8,17),(.2,46,29.2),29),((1.5,-5,18),(0,46,30.5),31),(0,34,31),12,t=t,mano=.02)
    return an
@toma('A46')
def _(d):
    cuarto(False,1.); mundo('#aebfd0',.45); K=Cam(); re=reloj(None,(70,109,58),15,3.0); area((40,30,80),(70,109,58),200000,30,'#ffe6c8')
    def an(t): z=.8*pul(t,.0,.1,.1); K.va(t/d,((58,10,48),(70,109,57),36),((60,24,50),(70,109,57.5),38),None,20,t=t,mano=.15)
    an.ex=.1; return an
@toma('A47')
def _(d):
    C,g=grande(1.1); K=Cam(); T_=voz('A47')[1][0]; l=pon(lia(),0,-3.6,0)
    def an(t):
        u=ss(T_+.1,T_+.65,t); vida(g,t,0,0); g.parp(u); g.tor.rotation_euler[0]=R(8); g.cab.rotation_euler=(R(10+4*u),0,R(-4*(1-u))); g.mira(0,-.3); g.cejas(.5-.7*u,-.5*(1-u)); g.boc(-.3+.4*u,0,.05); K.va(t/d,((0,-4,22),(0,46,30),32),((0,3,24),(0,46,31),36),(0,34,31),12,t=t)
    return an
@toma('A48')
def _(d):
    C,g=grande(.8); yeso(g); g.parp(1); g.cab.rotation_euler=(R(12),0,0); g.tor.rotation_euler[0]=R(6); g.boc(.1,0,.05); K=Cam(); [setattr(o,'hide_render',True) for o in lib.S.collection.objects if o.name.startswith('TechoG')]; m=ManoG(58,vox=.05); fondo_camara('#0a0c18'); so=[o for o in lib.S.collection.objects if o.type=='LIGHT']; e0=[o.data.energy for o in so]; bg=lib.S.world.node_tree.nodes['Background']; b0=bg.inputs[1].default_value; area((40,-110,150),(0,40,90),900000,60,'#c9d4ff')
    def an(t):
        u=ss(.35,2.5,t); u=u**.8; k=1-.74*ss(.1,1.1,t); [setattr(o.data,'energy',e*k) for o,e in zip(so,e0)]; bg.inputs[1].default_value=b0*k; orienta(m,-14,190-6*u,0); m.pon((8+12*u,6+12*u,8+12*u,12+12*u),.62,('p',.05+.2*u)); m.r.location=(8,66,430-195*u); K.va(t/d,((30,-92,30),(-4,40,32),24),((22,-108,10),(0,40,74),19),(0,40,40),16,t=t,mano=.1*u)
    an.ex=.1; return an
# ---------------- 9. la pregunta
@toma('A49')
def _(d):
    dia_(hora=4.0); K=Cam(); g=lia(); dm=domi(.70,-3.2,-20)
    def an(t):
        a=hb('A49',t); vida(g,t,2,.7); pon(g,-.05,-3.5,0,.045,(4,-6,0),(0,.05),(.5,-.3),(.1+.2*a,.75*a,.045)); g.tor.rotation_euler[0]=R(7); g.mano(1,(.22,-.34,.50)); g.mano(-1,(-.30,-.08,.05)); gvida(dm,t); dm.cab.rotation_euler=(0,0,R(16*sn(t*3))); K.va(t/d,((.12,-5.9,1.36),(.03,-3.5,1.24),43),((.10,-5.7,1.35),(.03,-3.5,1.25),44),(-.05,-3.85,1.25),3,t=t,mano=.005)
    return an
@toma('A50')
def _(d):
    dia_(hora=4.0); K=Cam(); g=lia(); f=voz('A50'); T_=f[1][1]+.05; n=papelito('nota',g.tor,.60); n.location=(0,-.47,-.9)
    def an(t):
        a=hb('A50',t); vida(g,t,1,.7); u=ss(T_,T_+.55,t); pon(g,-.05,-3.5,0,.045,(4+4*u,-6+3*sn(t*1.2),0),(0,.05),(.6,-.4-.3*u),(.1-.4*u,.75*a,.045)); g.tor.rotation_euler[0]=R(7); n.location=(0,-.47,-.62+.75*u); n.rotation_euler=(R(-10),R(3),0); [g.mano(s,V((s*.30,-.10,.02)).lerp(V((s*.335,-.45,-.02)),u),(s,.1,-.5)) for s in(-1,1)]; n.hide_render=u<=0; [setattr(o,'hide_render',u<=0) for o in n.children]; K.va(ss(0,T_,t),((.10,-5.7,1.35),(.03,-3.5,1.25),44),((.04,-5.45,1.33),(.0,-3.5,1.26),47),(-.05,-3.9,1.2),3.2,t=t,mano=.005,lin_=True)
        if t>T_: w=ss(T_,T_+.6,t); K.pon((.04-.02*w,-5.45-.75*w,1.33-.3*w),(0,-3.5,1.26-.52*w),47-14*w,(-.05,-3.95,1.0),3.6)
    return an
for _n in list(REG):
    if _n[0]=='A': REG[_n]=envuelve(_n,REG[_n])
if __name__=='__main__': main()
