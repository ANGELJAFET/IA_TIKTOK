"""Si mientes, flotas: 40 tomas."""
from base3 import *
from antigua import *
from gigante import papelito
from mundo_n import *
import base3 as _B3
MUDA=float(np.abs(_B3._x).max())<.001
def hb(id_,t):
    v=habla(id_,t); f=[q for q in TI['frases'] if q[4]==id_]
    if v>.02: return v
    return max([(.55+.45*sn(t*23))*(a-INI[id_]<t<b-INI[id_]) for _,a,b,_,_ in f]+[0]) if MUDA else v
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
def brazos(g,t,k=1,f=3.): [g.mano(s,(s*(.47+.03*sn(t*f+s)),-.10,.40+.09*k*sn(t*f*1.7+s*1.3)),(s*.4,.5,-.7)) for s in(-1,1)]
def suelta(g,lado=(-1,1)): [g.mano(s,(s*(.372*g.w if not g.fal else .43),-.07,.05)) for s in lado]
def tapa(al,a=1,dz=0): [al.mano(s,V((s*.50,-.10,.05)).lerp(V((s*.245,-.51,.215+dz)),a)+V((s*.10,-.12,.10))*sn(math.pi*min(1,max(0,a))),(s,-.35,.25)) for s in(-1,1)]
def mano_w(g,s,p,codo=None): g.mano(s,g.tor.matrix_world.inverted()@V(p),codo)
def nino6(n='Nico6'): g=nico(0,n); g.root.scale=(.80,)*3; return g
def flotapies(g,t,k=1.): g.pie(-1,(-.13,.05*k+.05*sn(t*5),-.05*k),0,R(35*k)); g.pie(1,(.13,-.02*k-.05*sn(t*5),-.02*k),0,R(28*k))
G_=9.8*.55
def reposo(n=22,sem=7,cx=0.,cy=-3.62):
    r=random.Random(sem); P=[]
    for _ in range(4000):
        a,b,e=cx+r.gauss(0,.66),cy+r.gauss(0,.30),r.uniform(.055,.105)
        if b>-3.36 or b<-4.35: continue
        if all(math.hypot(a-x,b-y)>(e+f)*1.6 for x,y,f in P): P.append((a,b,e))
        if len(P)>=n: break
    return P
def matp(i): return mat('PieC%d'%(i%3),['#6f7d8c','#56606c','#8796a3'][i%3],.85,bump=.5,bumpe=14,ruido=.3)
class Caen:
    """piedras que salen de las bolsas y quedan en el suelo sin cruzarse"""
    def __init__(s,n=22,t0=0.,cada=.09,z0=.62,x0=0.,y0=-3.30,grande=1.):
        s.P=reposo(n); r=random.Random(4); s.O=[(piedra_n(e*grande,None,(0,0,-99),i+1,matp(i)),V(((-1)**i*.21+x0,y0-.13-.02*(i%3),z0)),V((a+x0,b,.06+e*.60)),t0+cada*i,r.uniform(-3,3)) for i,(a,b,e) in enumerate(s.P)]; s.R0=[o.rotation_euler.copy() for o,*_ in s.O]
    def __call__(s,t):
        for (o,p,q,t0,w),r0 in zip(s.O,s.R0):
            u=t-t0; T=math.sqrt(2*(p.z-q.z)/G_)
            if u<0: o.location=(0,0,-99); continue
            k=min(1,u/T); o.location=(p.x+(q.x-p.x)*k,p.y+(q.y-p.y)*k,p.z-.5*G_*u*u if u<T else q.z+.05*abs(sn(math.pi*min(1,(u-T)/.16)))*(u<T+.16)); o.rotation_euler=(r0[0]+w*(1-min(1,u/(T+.16))),r0[1],r0[2])
    def todas(s): s(99)
def bolsas(g,u):
    """u: 0 llenas .. 1 vacías"""
    for b in g.bol:
        b.scale=(1,1-.45*u,1)
        for o in b.children: 
            if o.name.startswith('Piedra'): o.hide_render=u>.25
def pasos(t,f): p=t*f; return math.exp(-((p%1)*6))
# ---------------- la regla
@toma('S01')
def _(d):
    RL.cielo(24,222,.15,.40,1.,2.,5.4,'#ffd9a4'); plaza(casas=False); Casa(1,1.6,7.2,'rosa',3.4,7,False,'vpv',flores=1); buganvilia(A.AN+A.AC,1,3.4,3.3,2.4,3); K=Cam()
    g=nico(); V_=[]
    for i,(k,x,y,z,rz,al) in enumerate(((1,1.75,9.5,3.4,-28,1.2),(3,-2.6,15,7.0,30,1.15),(4,3.6,24,12.2,-15,1.2),(2,-9.0,36,12.8,40,1.25),(5,12.5,46,17.,-35,1.2),(0,-2.,50,24.5,10,1.2))): v=vecino(k,x,y,z,rz,al); v.cejas(1.,-.6); v.boc(-.3,.9,.05); V_.append((v,z,i))
    def an(t):
        pon(g,-.95,2.9,176,cab=(-20-4*t,0,-12)); vida(g,t)
        for v,z,i in V_: v.root.location[2]=z+(.5+.12*i)*t; brazos(v,t+i,1.,3+.3*i); flotapies(v,t+i,1.4); v.root.rotation_euler[0]=R(-8+5*sn(i+t)); v.root.rotation_euler[1]=R(9*cs(i*1.7+t*1.3))
        K.va(t/d,((.25,-2.9,1.05),(.15,14,4.4),25),((.25,-2.0,1.15),(.15,14,5.0),26),(-.95,2.9,1),7,t=t,mano=.006)
    return an
def pez(d,id_):
    """el que presume del pescado: abre las manos y se despega"""
    plaza_dia(30,200); K=Cam(); a=vecino(4,0,0); b=vecino(1,0,0); c=vecino(3,0,0); return K,a,b,c
@toma('S02')
def _(d):
    K,a,b,c=pez(d,'S02')
    def an(t):
        u=ss(.0,.45,t); pon(a,.25,-3.3,-12,.045,(-4,4*sn(t*5),6),(-.4,.1),(.9,-.2),(1.1,.55+.3*sn(t*16),.075)); vida(a,t); [a.mano(s,(s*(.18+.30*u),-.34+.10*u,.34+.02*sn(t*9)),(s*.7,.2,-.6)) for s in(-1,1)]; pon(b,-1.15,-3.0,40,.045,(-2,6,8),(.6,.1),(.4+.5*u,.9),(-.6,)); vida(b,t,1); b.mano(1,(.10,-.32,.46)); suelta(c); pon(c,1.55,-2.0,-30,.045,(0,-4,0),(-.6,.0),(.5,0),(.2,)); vida(c,t,2)
        K.va(t/d,((.35,-7.4,1.25),(-.10,-3,1.18),31),((.25,-7.0,1.25),(-.05,-3,1.2),32),(.2,-3.4,1.2),5,t=t,mano=.008)
    return an
@toma('S03')
def _(d):
    K,a,b,c=pez(d,'S03'); po=polvo((.25,-3.3,.10),30,(.05,),esp=.18,cae=.5)
    def an(t):
        z=.045+1.25*ss(.02,d*1.25,t); pon(a,.25,-3.3,-12,z,(6,5*sn(t*6),4),(0,-.8),(1.2,-1),(-.4,.9,.055)); brazos(a,t,1.4,6); flotapies(a,t*1.5,1.2*min(1,t*4)); a.root.rotation_euler[1]=R(5*sn(t*4)); pon(b,-1.15,-3.0,40,.045,(-22*ss(.1,d,t),4,0),(.5,.7),(1.1,-.3),(-.2,.6,.045)); vida(b,t,1); b.mano(1,(.10,-.32,.46)); suelta(c); pon(c,1.55,-2.0,-30,.045,(-24*ss(.15,d,t),0,0),(-.4,.8),(1.1,-.3),(-.2,.6,.045)); po(t)
        K.va(t/d,((.45,-6.5,.42),(.05,-3,.95),30),((.40,-6.7,.38),(.05,-3,1.55),29),(.2,-3.4,1.2),5,t=t,mano=.012)
    return an
def cuarto():
    """el dormilón flota sobre la cama; devuelve (muñeco, grupo que sube)"""
    src=open('esc.py',encoding='utf-8').read(); a=src.index("if q=='cama':"); b=src.index("    cam((3.9,-1.0,1.70)"); cod=src[a:b].split('\n',1)[1]; import textwrap; ns=dict(globals()); exec(textwrap.dedent(cod),ns); v,o=ns['v'],ns['o']; f=vac('Sube'); [setattr(q,'parent',f) for q in (v.root,o)]; area((3.4,-2.4,3),(0,1,1.2),150,1.8,'#ffe9cc'); return v,f
@toma('S04')
def _(d):
    v,f=cuarto(); K=Cam()
    def an(t):
        u=ss(.7,1.5,t); f.location[2]=-.06+.30*u+.02*sn(t*2.6); vida(v,t,0,0); v.parp(.0); v.boc(.6,.15+.15*sn(t*3),.05); K.va(t/d,((4.1,-1.3,1.85),(-.45,1.15,1.35),27),((3.1,.0,1.60),(-.35,1.42,1.60),28),(.3,.9,1.5),4.5,t=t,mano=.006)
    return an
@toma('S05')
def _(d):
    v,f=cuarto(); K=Cam(); a,b=voz('S05')[0]
    def an(t):
        h=hb('S05',t); f.location[2]=.01*sn(t*2.2)+.10*ss(a+.45*(b-a),b,t); vida(v,t,1,0); v.parp(.45*(1-ss(.3,.6,t))); v.boc(1.0,.12+.95*h,.075); v.cejas(.8+.5*h,-.3); v.mira(.7+.3*sn(t*5),.1); v.cab.rotation_euler=(R(20+3*sn(t*8)),0,R(34)); K.va(t/d,((2.55,.70,2.02),(-.02,1.82,1.62),34),((2.40,.80,1.98),(-.02,1.84,1.70),35),(.25,1.55,1.75),4,t=t,mano=.010)
    return an
@toma('S06')
def _(d):
    plaza_dia(34,205); K=Cam(); W=[vecino(2,0,0),vecino(1,0,0),alcalde(),vecino(3,0,0),vecino(5,0,0)]; Q=[(-1.35,-.6,0,.55),(1.27,-2.3,180,1.25),(-.24,.6,0,9),(2.35,1.6,0,.95),(-2.6,-3.4,180,1.6)]
    def an(t):
        for i,(g,(x,y,r,t0)) in enumerate(zip(W,Q)):
            s=-cs(R(r)); h=.44*sum(pul(t,t0+k*1.1,t0+.45+k*1.1,.10,.12) for k in range(2)); v=.8; pon(g,x,y+s*v*t-(3.0 if 0 else 0),r,.045+h)
            if h>.02: flotapies(g,t,.6); brazos(g,t,.6); g.cejas(1.2,-.6); g.boc(-.2,.6,.04); g.cad.location[2]=.40; g.tor.rotation_euler=(0,0,0)
            else: camina(g,t+i*.3,2.4,.17,.08); g.cejas(.3,0); g.boc(.6)
            if i==2: g.tor.rotation_euler[1]*=1.6
            vida(g,t,i)
        K.va(t/d,((.45,-7.2,1.7),(-.05,0,1.15),27),((.30,-6.7,1.6),(-.05,0,1.2),27),(0,-2,1),7,t=t,mano=.006)
    return an
@toma('S07')
def _(d):
    plaza_dia(36,205); K=Cam(); a=vecino(4,0,0); b=vecino(1,0,0); c=vecino(2,0,0)
    def an(t):
        u=t/d; z=1.5+15.5*(u**1.35); a.root.location=(.25-.3*u,-1.6-.6*u,z); a.root.rotation_euler=(R(-58),R(12*sn(t*2)),R(20*sn(t*1.3))); a.cab.rotation_euler=(R(-14),0,R(6*sn(t*3))); a.mira(0,.6); a.cejas(1.3,-1); a.boc(-.7,.95,.06); brazos(a,t,1.6,8); flotapies(a,t*2,1.3); pon(b,-1.0,.2,150,cab=(-50,0,0)); pon(c,1.1,.6,-140,cab=(-50,0,0)); vida(a,t); K.va(u,((.1,-2.6,8.6),(0,-1.2,0),21),((.1,-2.4,18.6),(0,-1.1,0),21),tuple(a.root.location),7,t=t,mano=.01)
    return an
@toma('S08')
def _(d):
    plaza_dia(30,200); K=Cam(); a=vecino(4,0,0); b=vecino(1,0,0); c=vecino(3,0,0); T=d*.72; po=bocanada((.1,-3.1,.09),(T,),14,e=.055,vel=.6,sube=.08,c='#d9c3a4')
    def an(t):
        z=.045+3.4*(1-ss(.1,T,t))**1.0; q=t>=T; pon(a,.1,-3.2,-6,z,(10*(1-ss(.1,T,t)),0,0),(-.3,-.5),(1.,-.6),(-.1,.5*(t<T),.05) if t<T+.12 else (1.,.2,.07)); 
        if q: s=math.exp(-(t-T)*7)*sn((t-T)*16); a.cad.location[2]=.40-.05*s; a.pie(-1,(-.14,0,0)); a.pie(1,(.14,0,0)); [a.mano(k,(k*(.36-.03*s),-.12,.10)) for k in(-1,1)]
        else: brazos(a,t,1.2,6); flotapies(a,t,1.2)
        pon(b,-1.30,-3.0,58,.045,(-34*(1-ss(.1,T,t)),0,0),(.2,.5),(.8,-.9),(.4,.35+.35*sn(t*15)*(t<T*.8),.06)); b.mano(1,(.08,-.30,.24)); b.mano(-1,(-.13,-.30,.18)); vida(b,t); vida(a,t,1); suelta(c); pon(c,1.6,-2.2,-35,.045,(-28*(1-ss(.1,T,t)),0,0),(0,.4),(.9,-.3),(.8,.2,.05)); vida(c,t,2); po(t); K.va(t/d,((.35,-7.3,.95),(-.05,-3,1.75),27),((.25,-7.3,1.1),(-.05,-3,1.15),29),(0,-3.2,1.2),5,t=t,mano=.008)
    return an
# ---------------- el papá
@toma('S09')
def _(d):
    F=plaza_noche(True); K=Cam(); g=nino6(); p=papa((True,True),barba=False)
    def an(t):
        F(t); pon(g,-.35,-3.3,170,.045,(-32-6*t/d,0,-4)); vida(g,t); g.mano(1,(.26,-.26,.66),(1,.2,-.3)); g.mano(-1,(-.24,-.26,.64),(-1,.2,-.3)); z=2.5+2.3*t; p.root.location=(.75+.2*t,1.0+.6*t,z); p.root.rotation_euler=(R(-6+4*sn(t*2)),R(7*sn(t*1.7)),R(-6)); brazos(p,t,.8,2.2); p.mano(-1,(-.30,-.36,.02)); flotapies(p,t*.7,1.1); p.cab.rotation_euler=(R(28),0,R(-8)); p.mira(-.2,-.7); p.cejas(.9,-1); p.boc(-.4,.2,.05); K.va(t/d,((-.05,-7.0,.75),(.15,0,2.5),24),((-.02,-7.0,.70),(.2,0,3.6),24),(-.3,-3.3,1),6,t=t,mano=.006)
    an.ex=.6; return an
@toma('S10')
def _(d):
    F=plaza_noche(True); K=Cam(); g=nino6(); p=papa((True,True),barba=False); punto((-1.6,-3.9,1.6),60,'#ff9a50',.3)
    def an(t):
        F(t); u=t/d; pon(g,-.1,-3.4,8,.045,(-46,0,3*sn(t*2)),(0,.7),(1.1,-1.1),(-.8,.45+.1*sn(t*9),.045)); g.mano(1,(.20,-.32,.74),(1,.2,-.2)); g.mano(-1,(-.24,-.28,.68),(-1,.2,-.2)); g.parp(0); z=3.05+1.7*u; p.root.location=(.42,-3.9,z); p.root.rotation_euler=(R(-10),0,R(190)); flotapies(p,t,1.); brazos(p,t,.6,2); K.va(u,((.15,-5.2,3.3),(-.05,-3.35,.95),36),((.15,-5.5,4.9),(-.05,-3.3,.9),35),(-.1,-3.5,1.),6,t=t,mano=.006)
    an.ex=.7; return an
@toma('S11')
def _(d):
    F=plaza_noche(True); K=Cam(); W=[vecino(2,-.6,-2.4,0,-118),vecino(1,.5,.6,0,-80),vecino(5,.9,-3.6,0,-120)]
    def an(t):
        F(t)
        for i,g in enumerate(W): vida(g,t,i); g.cab.rotation_euler=(R(-14),0,R(5*sn(t+i))); [g.mano(s,(s*(.33 if not g.fal else .33),-.33,.50),(s,.2,-.3)) for s in(-1,1)]; g.cejas(1.1,-1); g.boc(-.5,.6,.045); g.root.location[2]=.045
        K.va(t/d,((2.7,-6.9,1.2),(-3.8,-.4,2.3),25),((2.3,-6.2,1.25),(-3.9,-.5,2.5),25),(-3.5,-.8,2),7,t=t,mano=.012)
    an.ex=.45; return an
@toma('S12')
def _(d):
    F=plaza_noche(True); K=Cam(); al=alcalde(); W=[vecino(2,0,0),vecino(1,0,0),vecino(5,0,0),vecino(3,0,0)]; Q=[(-1.25,-2.5,10),(1.45,-2.3,-16),(-.45,-1.4,0),(.75,-1.2,-6)]; T=voz('S12')[0]; tk=T[0]+(T[1]-T[0])*.60; punto((-2.6,-4.6,2.2),110,'#ff9a50',.4)
    def an(t):
        F(t); k=ss(tk-.12,tk+.06,t); pon(al,.15,-3.4,2,.045,(-16-8*k,0,-8),(-.1,.7),(.2,1.3),(-.7,.25+.55*k*(.6+.4*sn(t*18)),.07)); al.mano(1,V((.36,-.30,.36)).lerp(V((.42,-.34,.66)),k),(1,.2,-.2)); suelta(al,(-1,)); vida(al,t)
        for i,(g,(x,y,r)) in enumerate(zip(W,Q)): j=ss(tk+.03*i,tk+.16+.03*i,t); pon(g,x,y,r,.045,(-20,0,4*sn(t*2+i)),(0,.7),(.3,1.1),(-.6,.5*j,.05)); s=1 if i%2 else -1; g.mano(s,V((s*(.43 if g.fal else .36*g.w),-.10,.10)).lerp(V((s*.36,-.38,.62)),j),(s,.2,-.2)); suelta(g,(-s,)); vida(g,t,i+1)
        K.va(t/d,((1.15,-7.5,.70),(.02,-3,1.42),30),((1.05,-7.0,.66),(.02,-3,1.5),30),(.1,-3.6,1.2),5,t=t,mano=.01)
    an.ex=.55; return an
@toma('S13')
def _(d):
    noche('#22336c','#070b22',1.,1.6,0.,None,'#3b5aa8'); sol((.45,.55,-.6),2.4,'#a9bcff',2); luna((0,420,150),44,e=2.4); p=papa((True,True),barba=False); K=Cam(); mn=m_nube_n(); [cumulo((x,y,z),e,i+1,22,mn) for i,(x,y,z,e) in enumerate(((-26,95,2,9),(24,110,-2,12),(-6,70,-9,9),(14,60,-14,8)))]
    def an(t):
        u=t/d; y=20+9*u; p.root.location=(.25*sn(t),y,2+y*.352-1.0+.5*u); p.root.rotation_euler=(R(4*sn(t*2)),R(9*sn(t*1.6)),R(14)); brazos(p,t,.7,2); flotapies(p,t,1.2); p.cab.rotation_euler=(R(22),0,0); p.cejas(.8,-1); p.boc(-.5); K.va(u,((0,0,2.),(0,20,8.2),40),((0,0,2.),(0,20,8.7),42),tuple(p.root.location),8,t=t,mano=.006)
    an.ex=.5; return an
# ---------------- el recreo
def recreo_():
    RL.cielo(34,150,.15,.38,1.,2.,5.4,'#ffe6c2'); plaza()
@toma('S14')
def _(d):
    recreo_(); K=Cam(); g=nico(); N=[nino(0),nino(1),nino(2)]; Q=[(.75,-1.5,-30),(1.7,-1.9,-52),(-2.3,-1.2,45)]
    def an(t):
        x=-1.35+.62*t; pon(g,x,-3.4,78); camina(g,t,1.9,.13,.05,.5); g.cab.rotation_euler=(R(20),0,0); g.mira(0,-.8); g.cejas(.5,-1); g.boc(-.7)
        for i,(n,(a,b,r)) in enumerate(zip(N,Q)): pon(n,a,b,r+8*sn(t*2+i),.045+.05*abs(sn(t*8+i)),(-2,5*sn(t*5+i),0),(-.4 if i<2 else .4,-.2),(.7,.4),(1.2,.6+.3*sn(t*9+i),.075)); suelta(n); vida(n,t,i)
        N[1].mano(-1,(-.12,-.33,.44)); K.va(t/d,((.35,-7.6,1.15),(-.35,0,1.42),26),((.45,-7.4,1.15),(-.15,0,1.42),26),(x,-3.5,1),5,t=t,mano=.006)
    return an
def hilo(h,fi):
    return Tubo('HilG',mat('HiloG','#f5efe0',.8),None,10,6)
@toma('S15')
def _(d):
    recreo_(); K=Cam(); N=[nino(1),nino(0),nino(2)]; Q=[(-.72,-3.15,16),(.12,-3.45,-2),(.98,-3.1,-18)]; gl=globo_n(None,(0,0,0),e=.28); hi=Tubo('HilG',mat('HiloG','#f5efe0',.8),None,12,6); hi.o.visible_shadow=False
    def an(t):
        h=hb('S15',t)
        for i,(n,(a,b,r)) in enumerate(zip(N,Q)): pon(n,a,b,r,.045+.07*abs(sn(t*7+.4*i)),(-6,9*sn(t*7+.4*i),0),(0,0),(1.,.4),(1.2,.15+.95*h,.08)); vida(n,t,i); [n.mano(s,(s*.36,-.18,.18+.10*abs(sn(t*7)))) for s in(-1,1)]
        n=N[1]; n.mano(1,(.37,-.32,.46)); bpy.context.view_layer.update(); p=n.tor.matrix_world@V((.38,-.34,.51)); f=p+V((.14+.10*sn(t*2.4),-.06,1.02+.03*sn(t*5))); gl.location=f; gl.rotation_euler=(0,R(8*sn(t*2.4)),0); b=f-V((0,0,.302)); hi.pon([p,p.lerp(b,.5)+V((-.03,-.03,0)),b],[.007]*3)
        K.va(t/d,((.15,-6.6,1.05),(.12,-3.2,1.38),31),((.13,-6.1,1.05),(.12,-3.2,1.42),32),(.12,-3.6,1.2),5,roll=2*sn(t*7),t=t,mano=.008)
    return an
@toma('S16')
def _(d):
    recreo_(); K=Cam(); g=nico(); n=nino(0); m=nino(1); k_=nino(2)
    def an(t):
        a=ss(.25,.6,t); vida(g,t); pon(g,-.55,-3.3,24,.045,(8,0,-6),(.7,-.2),(.2,-1),(-.5,)); suelta(g); pon(n,.62,-3.35,-38,.045+.16*pul(t,.1,.55,.15,.2),(-6+30*a,0,0),(-.2,-.7*a),(1.1,-.2),(-.1,.55*(1-.4*a),.045)); n.mano(-1,V((-.31,-.07,.05)).lerp(V((-.20,-.44,.06)),a)); n.mano(1,(.31,-.1,.05)); pon(m,-1.75,-2.6,58,.045,(18*a,0,0),(0,-.5*a),(.9,0),(-.2,.3,.04)); suelta(m); pon(k_,1.55,-2.4,-55,.045,(16*a,0,0),(0,-.5*a),(.9,0),(-.2,.3,.04)); suelta(k_); [vida(q,t,i) for i,q in enumerate((n,m,k_))]; K.va(t/d,((.15,-7.0,1.15),(-.02,-3.2,1.05),30),((.10,-6.5,.95),(-.05,-3.2,.90),30),(0,-3.5,1),5,t=t,mano=.006)
    return an
@toma('S17')
def _(d):
    recreo_(); K=Cam(); g=nico(); F=1.7; po=[polvo((0,0,0),14,(0,),i,esp=.10,cae=.9) for i in range(5)]
    def an(t):
        v=.42; pon(g,-.55+v*t,-4.1,78); camina(g,t,F,.13,.09,.35,8); g.cad.location[2]-=.02*pasos(t,F); g.cab.rotation_euler=(R(14),0,0); 
        for b in g.bol: b.rotation_euler[0]=R(-3+6*sn(t*F*math.pi*2)*math.exp(-((t*F)%1)*3))
        for i,p in enumerate(po): p(t-(i+.5)/F,(-.55+v*(i+.5)/F+.12,-4.1-.1*(-1)**i,.07))
        s=.014*pasos(t+.5/F,F); K.va(t/d,((-.05,-6.0,.36),(-.05,-4.1,.50),32),((.35,-5.9,.36),(.30,-4.1,.50),32),(-.2+v*t,-4.2,.4),4,t=t*6,mano=s)
    return an
# ---------------- el techo
@toma('S18')
def _(d):
    techo(); K=Cam(); g=nico(); fa=lamp(g)
    def an(t):
        y=-.9+.62*t; pon(g,-.55,y,180,ZT(y)+.13); camina(g,t,2.0,.12,.07,manos=False); lleva(g,(.40,-.16,.64),4*sn(t*6)); g.mano(-1,(-.355,-.10+.08*sn(t*6),.08)); g.cab.rotation_euler=(R(-14),0,R(6*sn(t*2))); K.va(t/d,((.35,-5.4,1.25),(.15,3,2.35),25),((.25,-4.6,1.25),(.15,3,2.65),25),(-.4,y,1),7,t=t,mano=.006)
    an.ex=.55; return an
@toma('S19')
def _(d):
    techo(); K=Cam(); g=nico(); fa=lamp(g); fa.children[0]; [setattr(l.data,'energy',90) for l in fa.children if l.type=='LIGHT']
    def an(t):
        vida(g,t); pon(g,-.55,1.0,-12,ZT(1.0)+.13,(-44,0,3*sn(t*1.8)),(0,.8),(1.,-.9),(.1,.12,.045)); lleva(g,(.40,-.16,.70+.04*sn(t*2.5)),4*sn(t*2)); suelta(g,(-1,)); K.va(t/d,((-.30,-1.9,4.4),(-.45,1.1,.9),30),((-.25,-3.0,8.2),(-.35,1.3,.3),28),(-.5,.9,1.3),6,t=t,mano=.006)
    an.ex=.75; return an
@toma('S20')
def _(d):
    techo(); K=Cam(); g=nico(); fa=lamp(g); z=zapato_papa(None,1.35); lz=punto((0,0,0),70,'#cfdcff',.3)
    def an(t):
        a=ss(.1,.5,t); vida(g,t); pon(g,-.55,.9,-28,ZT(.9)+.13,(-24-10*(1-t/d),0,10),(.2,.8),(1.,-.7),(0,.35+.4*a,.05)); lleva(g,(.40,-.16,.64),3*sn(t*3)); suelta(g,(-1,)); u=t/d; z.location=(.42,-.35,4.7-3.0*u**1.7); z.rotation_euler=(R(38+220*u),R(-24+60*u),R(40)); lz.location=z.location+V((-.5,-.9,.4)); K.va(u,((.15,-3.8,1.0),(.15,3,3.4),25),((.15,-3.6,1.0),(.15,3,2.45),26),(-.4,.9,1.3),7,t=t,mano=.006)
    an.ex=.55; return an
@toma('S21')
def _(d):
    techo(); K=Cam(); z=zapato_papa(None,1.35); g=nico(); po=polvo((.45,.10,ZT(.10)+.12),40,(.12,),esp=.12,cae=.8); punto((-.6,-.5,1.0),22,'#ffa850',.15); z0=ZT(.10)+.155
    def an(t):
        q=t-.12; b=0 if q<0 else .22*abs(sn(min(math.pi,q*9)))*(q*9<math.pi)+.06*abs(sn(min(2*math.pi,max(math.pi,q*13))))*(math.pi<q*13<2*math.pi); h=max(0,-q)*9; z.location=(.45,.10,z0+h+b); k=1-min(1,max(0,q)*3); z.rotation_euler=(R(16+30*k*(q>0)*sn(q*9)),R(10*k*sn(q*14)),R(52)); po(t); a=ss(.3,.7,t); pon(g,-1.25,1.35,-35,ZT(1.35)+.13,(26,0,0),(.2,-.7),(1.1,-.7),(-.1,.6,.05)); suelta(g); vida(g,t); s=.05*pul(t,.12,.16,.02,.15); K.va(t/d,((.10,-1.95,.78),(.22,.35,.60),27),((.13,-1.75,.76),(.24,.35,.60),28),(.45,.0,.3),5,t=t*8,mano=s)
    an.ex=.6; return an
def con_zapato(g,z,dz=0):
    z.parent=g.tor; z.location=(-.05,-.50,.25+dz); z.rotation_euler=(0,R(-4),R(90)); g.mano(-1,(-.285,-.50,.30+dz),(-1,-.2,.7)); g.mano(1,(.285,-.50,.30+dz),(1,-.2,.7))
@toma('S22')
def _(d):
    techo(); K=Cam(); g=nico(); z=zapato_papa(None,1.0); farolS((-.62,.35,ZT(.35)+.30)); punto((-.6,-.9,1.4),16,'#ffa850',.2)
    def an(t):
        vida(g,t); pon(g,-.05,.6,8,ZT(.6)+.13,(16,0,4),(0,-.7),(1.,-1.2),(-.5+.9*ss(.4,d,t),.12,.045)); con_zapato(g,z,.02*ss(0,.4,t)); K.va(t/d,((.35,-2.6,1.65),(-.02,.6,1.32),36),((.25,-2.2,1.62),(-.02,.6,1.34),37),(0,.2,1.3),4,t=t,mano=.006)
    an.ex=.6; return an
@toma('S23')
def _(d):
    techo(); K=Cam(); g=nico(); z=zapato_papa(None,1.0); farolS((-.62,.35,ZT(.35)+.30)); punto((-.6,-.9,1.4),16,'#ffa850',.2); n=papelito('nota_n',g.tor,.125,.0)
    def an(t):
        a=ss(.45,1.15,t); vida(g,t); pon(g,-.05,.6,8,ZT(.6)+.13,(22-10*a,0,4),(.1,-.7+.3*a),(.6+.6*a,-.6),(-.2,.25,.04)); z.parent=g.tor; z.location=(-.05,-.54,.13); z.rotation_euler=(0,0,R(90)); g.mano(1,(.285,-.54,.21),(1,-.2,.7)); p=V((-.11,-.55,.47+.06*a)); n.location=p; n.rotation_euler=(0,0,0); g.mano(-1,p+V((-.135,-.015,.0)),(-1,-.1,-.5)); K.va(t/d,((.35,-2.0,1.85),(.0,.4,1.02),36),((.25,-1.9,1.75),(.02,.4,1.10),36),(0,.2,1.1),4,t=t,mano=.006)
    an.ex=.6; return an
@toma('S24')
def _(d):
    techo(); K=Cam(); P=mat('Piel#d09468','#d09468',.5,sss=.12,bump=.06,bumpe=30); n=papelito('nota_n',None,.62,.04); n.rotation_euler=(R(-12),R(-3),0); D_=[superel('Dedo_',(0,0,0),(.055,.035,.09),P,None,2.4) for s in(-1,1)]; punto((-.5,-1.3,2.45),20,'#ffb060',.12); X0,Y0,Z0=.0,-.6,2.05
    def an(t):
        b=.006*sn(t*3)-.35*(1-ss(0,.16,t)); n.location=(X0,Y0,Z0+b)
        for s,o in zip((-1,1),D_): o.location=(X0+s*.285,Y0-.092,Z0-.20+b); o.rotation_euler=(R(-12),R(-s*16),0)
        K.va(t/d,((X0,Y0-1.75,Z0+.02),(X0,Y0,Z0-.01),42),((X0,Y0-1.6,Z0+.02),(X0,Y0,Z0-.01),43),(X0,Y0,Z0),5,t=t,mano=.004)
    an.ex=.5; return an
# ---------------- la plaza
def gente(cam_=False):
    return [alcalde(),vecino(1,0,0),vecino(4,0,0),nino(0),vecino(3,0,0),nino(1)]
QG=[(1.62,-1.5,-28),(-1.72,-1.7,30),(-.95,.3,8),(.88,-.2,-10),(2.75,.4,-40),(-2.75,-.2,40)]
@toma('S25')
def _(d):
    plaza_dia(26,215); K=Cam(); W=gente(); g=nico()
    def an(t):
        y=.9-2.1*t; y=max(y,-3.0); pon(g,0,y,0); camina(g,t,2.7,.18,.08,.6) if y>-3.0 else (g.pie(-1,(-.12,0,0)),g.pie(1,(.12,0,0)),suelta(g)); g.cab.rotation_euler=(R(4),0,0); g.cejas(-.2,.9); g.boc(-.4)
        for i,(q,(a,b,r)) in enumerate(zip(W,QG)): rr=math.degrees(math.atan2(-(0-a),-(y-b)))*-1; rr=math.degrees(math.atan2((0-a),-(y-b))); pon(q,a*1.12,b,max(-75,min(75,rr)),.045,(0 if i not in(3,5) else -6,0,0),(0,0),(.5,.2),(-.2,.15,.04)); suelta(q); vida(q,t,i)
        K.va(t/d,((-.15,-7.9,.95),(.05,0,1.25),26),((-.10,-7.3,.90),(.05,0,1.25),26),(0,y,1),6,t=t,mano=.006)
    return an
@toma('S26')
def _(d):
    plaza_dia(26,215); K=Cam(); g=nico(); W=gente(); [pon(q,a,b,r,cej=(.8,-.3),bo=(-.1,.4,.045)) for q,(a,b,r) in zip(W,QG)]; c=Caen(12,.55,.085,.46)
    def an(t):
        u=ss(.5,1.3,t); a=ss(.08,.4,t); vida(g,t); pon(g,0,-3.0,0,.045,(16,0,0),(0,-.8),(-.1,.7),(-.4,)); sh=.03*sn(t*26)*(t>.45); [g.mano(s,V((s*.355,-.07,.05)).lerp(V((s*.235,-.375+.02*u,.285+sh)),a),(s,-.2,.2)) for s in(-1,1)]; bolsas(g,u); c(t); [suelta(q) for q in W[:0]]; K.va(t/d,((.40,-5.7,.95),(.02,-3.1,.60),36),((.30,-5.4,.80),(.02,-3.15,.48),35),(0,-3.4,.6),4,t=t,mano=.007)
    return an
@toma('S27')
def _(d):
    plaza_dia(26,215); K=Cam(); g=nico(0); W=gente(); [pon(q,a,b,r) for q,(a,b,r) in zip(W,QG)]; c=Caen(22,-.50,.062,.46)
    def an(t):
        pon(g,0,-3.0,0,.045); suelta(g); c(t); e=max(0,t-.8); g.root.location[2]=.045+.12*e; s=.012*(t<1.0); K.va(t/d,((.30,-5.7,1.45),(0,-3.45,.12),31),((.18,-5.45,1.30),(0,-3.45,.14),32),(0,-3.6,.2),5,t=t*9,mano=s)
    return an
@toma('S28')
def _(d):
    RL.cielo(26,215,.15,.40,1.,2.,5.4,'#ffdcae'); plaza(); K=Cam(); g=nico(0); W=gente(); c=Caen(22); c.todas()
    def an(t):
        z=.10+1.45*ss(-.3,d*1.15,t); pon(g,0,-3.0,0,z,(14,0,-4),(0,-.5),(.8,-.9),(-.2,.7,.05)); brazos(g,t,.8,4); flotapies(g,t,1.3*ss(-.1,.4,t)); g.root.rotation_euler[1]=R(-5*sn(t*2+.6)); vida(g,t,0,0)
        for i,(q,(a,b,r)) in enumerate(zip(W,QG)): pon(q,a,b,r,.045,(-18*ss(0,d,t),0,3*sn(t+i)),(0,.7),(1.1,-.4),(-.2,.75,.05)); suelta(q); vida(q,t,i)
        W[1].mano(1,(.16,-.33,.44)); K.va(t/d,((-.30,-7.3,.45),(.05,-.5,1.35),25),((-.30,-7.1,.55),(.05,-.5,1.85),25),(0,-3,1.6),6,t=t,mano=.006)
    return an
# ---------------- la mentira
def vela(loc,p=None,e=30):
    """vela encendida sobre un platito; devuelve función(t) que mueve la llama"""
    g=vac('Vela',loc,p); loft('VeP',[(0,.10,.10,0),(.012,.13,.13,0),(.03,.15,.15,0),(.022,.12,.12,0),(.02,.02,.02,0)],mat('Laton','#d9a441',.3,metal=.9),g,28); ce=mat('Cera','#f6ecd2',.45,sss=.3); loft('VeC',suaviza([(.02,.048,.048,0),(.10,.046,.046,0),(.22,.045,.045,0),(.27,.042,.042,0),(.262,.02,.02,0)],16),ce,g,22)
    for a,h in((.4,.10),(2.4,.15),(4.3,.07)): tubo('VeG',[(.043*cs(a),.043*sn(a),.265),(.050*cs(a),.050*sn(a),.265-h*.6),(.049*cs(a),.049*sn(a),.265-h)],[.010,.012,.015],ce,g,nu=8)
    tubo('VeM',[(0,0,.262),(.004,0,.30)],.005,mat('Mecha','#2a1a12',.9),g,nu=6); L=[(Tubo('Llama_',mat('Llam%d'%i,c,.6,em=q),g,14,12),r) for i,c,q,r in((0,'#ff9c08',1.6,1.),(1,'#ffe07a',4.5,.62))]; l=punto((0,0,.40),e,'#ffb45a',.05,g)
    def an(t):
        x=.018*sn(t*5)+.010*sn(t*11.3)
        for o,r in L: H=.17*r*(1+.07*sn(t*9)); o.pon([(x*u*u+.004,-.001*r,.283+H*u) for u in(0,.2,.45,.7,.88,1)],[.012*r,.030*r,.036*r,.022*r,.010*r,.001])
        l.data.energy=e*(1+.10*sn(t*13)+.06*sn(t*31))
    return an
@toma('S29V')
def _(d):
    """la escuela antes del fuego: la vela encendida en el pupitre y Nico chiquito que se va"""
    mundo('#2a3a78',.30); K=Cam(); pi=mad('PisoE','#5f3d26','#8a5f3c',.3); [bl('Du',(-4+.32*i,.5,-.03),(.31,9,.06),pi,None,.006,seg=2) for i in range(26)]; w=A._mur('ParE','#c9b48a','#dccba4',None,peso=.35); bl('ParEs',(0,3.6,2.2),(9,.2,4.6),w,None,0); m=mad('MesE','#7a4c2a','#a4703f',.25)
    bl('Piz',(.75,3.46,1.75),(2.5,.06,1.25),mat('PizV','#1f4a3a',.8,bump=.2,bumpe=30),None,.01); [bl('PizM',(.75+x,3.44,1.75+z),(a,.10,b),m,None,.01) for x,z,a,b in((0,.66,2.66,.09),(0,-.66,2.66,.09),(-1.29,0,.09,1.4),(1.29,0,.09,1.4))]; texto('PizT','ABC',(.75,3.42,1.78),.62,mat('Tiza','#f2f0e6',.9),None,.003,font='PatrickHand-Regular.ttf')
    for x,y in((-1.05,1.9),(1.55,1.7)): bl('PuT',(x,y,.66),(.95,.62,.06),m,None,.02); [bl('PuP',(x+a*.40,y+b*.24,.31),(.07,.07,.62),m,None,.01) for a in(-1,1) for b in(-1,1)]
    bl('PuT',(.30,-.95,.66),(1.35,.80,.07),m,None,.02); [bl('PuP',(.30+a*.6,-.95+b*.33,.31),(.08,.08,.62),m,None,.01) for a in(-1,1) for b in(-1,1)]; [bl('Hoj',(.02+.16*i,-.86-.10*(i%2),.700+.006*i),(.34,.44,.005),mat('Hoja%d'%(i%2),('#f4eeda','#e8dfc4')[i%2],.9),None,0,(0,0,R((-14,9,24,-6)[i]))) for i in range(4)]
    ve=vela((.42,-1.08,.728),None,42); g=nino6(); area((-3,-2,3),(0,1,.6),40,1.6,'#8fa8f0')
    def an(t):
        ve(t); pon(g,-.42-.22*t,.25+.85*t,194,.03); camina(g,t,3.0,.17,.08); K.va(t/d,((.05,-3.25,1.18),(.10,.2,.98),32),((.18,-2.75,1.10),(.25,.0,.95),33),(.42,-1.08,.98),2.4,t=t,mano=.005)
    an.ex=1.0; return an
@toma('S29')
def _(d):
    F=plaza_noche(True); K=Cam(); g=nino6(); p=papa((True,True),barba=False); punto((-2.2,-4.2,1.9),95,'#ff9a50',.35)
    def an(t):
        F(t); vida(g,t); pon(g,-.42,-3.25,74,.045,(-10,0,6*sn(t*3)),(.1,.3),(1.,-1.2),(-.9,.25+.12*sn(t*11),.045)); g.tor.scale=(1,1,1+.03*sn(t*9)); suelta(g); pon(p,.62,-3.10,-68,.045,(14,0,-4),(-.2,-.4),(.9,-1.1),(.2,)); p.cad.location[2]=.25; p.pie(-1,(-.17,-.12,0)); p.pie(1,(.17,.10,0),0,R(20)); p.tor.rotation_euler[0]=R(12); vida(p,t,1); suelta(p,(-1,)); bpy.context.view_layer.update(); mano_w(p,1,(-.36,-3.635,.55),(1,.3,-.2)); K.va(t/d,((.35,-7.4,1.05),(.02,-3,1.05),30),((.20,-6.4,1.05),(.06,-3,1.05),32),(0,-3.3,1),5,t=t,mano=.005)
    an.ex=.6; return an
@toma('S30')
def _(d):
    F=plaza_noche(True); K=Cam(); g=nino6(); p=papa((True,True),barba=False); punto((-2.0,-4.2,1.8),80,'#ff9a50',.35)
    def an(t):
        F(t); h=hb('S30',t); pon(g,-.42,-3.25,74,.045,(-12,0,0)); vida(g,t); suelta(g); pon(p,.62,-3.10,-68,.045,(12+2*sn(t*3),0,-6),(-.2,-.3),(1.,-1.3),(.7,.08+.6*h,.055)); p.cad.location[2]=.25; p.pie(-1,(-.17,-.12,0)); p.pie(1,(.17,.10,0),0,R(20)); p.tor.rotation_euler[0]=R(12); vida(p,t,1); suelta(p,(-1,)); bpy.context.view_layer.update(); mano_w(p,1,(-.36,-3.635,.55),(1,.3,-.2)); K.va(t/d,((-.55,-5.65,1.42),(.16,-3.12,1.28),33),((-.45,-5.45,1.42),(.18,-3.12,1.32),34),(.4,-3.2,1.4),4,t=t,mano=.005)
    an.ex=.65; return an
@toma('S31')
def _(d):
    F=plaza_noche(True); K=Cam(); g=nino6(); p=papa((True,True),barba=False); punto((-2.0,-4.6,1.4),80,'#ff9a50',.35)
    def an(t):
        F(t); u=ss(.15,d*1.2,t); pon(p,.55,-3.10,-50,.045+1.5*u,(24,0,-10),(-.2,-.8),(1.2,-1.3),(-.6,.5,.05)); flotapies(p,t,1.1*min(1,t*3)); brazos(p,t,.8,4); p.mano(-1,(-.26,-.38,.06)); pon(g,-.62,-3.25,70,.045,(-14-22*u,0,0),(0,.6),(1.2,-1.2),(-.9,.7,.05)); vida(g,t); g.mano(1,V((.355,-.07,.05)).lerp(V((.34,-.34,.60)),ss(.35,.8,t)),(1,.2,-.2)); suelta(g,(-1,)); K.va(t/d,((.15,-6.3,.35),(.02,-3.1,.62),32),((.10,-6.5,.32),(.02,-3.1,1.35),29),(.3,-3.3,.7),5,t=t,mano=.007)
    an.ex=.6; return an
@toma('S32')
def _(d):
    plaza_dia(26,215,casas=False); K=Cam(); g=nico(0); f=voz('S32')[0]
    def an(t):
        h=hb('S32',t); z=5.2+.55*t; k=ss(f[0]-.08,f[0]+.08,t)*(1-ss(f[1],f[1]+.3,t)); pon(g,0,-3.0,-4,z,(-10*k+6*(1-k),5*sn(t*9)*k,0),(0,-.1),(1.,-1.4),(-.7,.1+1.1*h,.085)); [g.mano(s,(s*(.375+.07*k),-.16+.06*k,.12+.02*sn(t*22)*k),(s*.6,.5,-.4)) for s in(-1,1)]; g.parp(.75*k*(h>.35)); flotapies(g,t,1.2); g.tor.rotation_euler[0]=R(-8*k); g.root.rotation_euler[1]=R(4*sn(t*2)); K.va(t/d,((.25,-6.6,z+.65),(.02,-3,z+.88),31),((.10,-5.4,z+.75),(.0,-3,z+1.02),33),(0,-3.3,z+1),6,t=t*3,mano=.006+.012*k)
    return an
@toma('S33')
def _(d):
    plaza_dia(26,215); K=Cam(); g=nico(0); W=gente(); c=Caen(22); c.todas(); T=.30; bo=bocanada((0,-2.9,.10),(T,),16,e=.065,vel=.75,sube=.08,c='#d9c3a4'); po=polvo((0,-3.0,.10),40,(T,),esp=.2,cae=.9)
    def an(t):
        q=t-T; z=.045+(0 if q>=0 else 28*q*q*.5+0*q); pon(g,0,-3.0,0,max(.045,z),(10*math.exp(-max(0,q)*3),0,0),(0,-.1),(.6,-.4),(-.1,.3,.04))
        if q<0: brazos(g,t,1.,9); flotapies(g,t,.6)
        else: s=math.exp(-q*6)*cs(q*14); g.cad.location[2]=.40-.13*max(0,s); g.pie(-1,(-.17,0,0)); g.pie(1,(.17,0,0)); [g.mano(k,(k*(.40-.05*(1-math.exp(-q*4))),-.16,.14)) for k in(-1,1)]
        for i,(w,(a,b,r)) in enumerate(zip(W,QG)): pon(w,a,b,r,.045,(-20*(1-ss(.05,T,t)),0,0),(0,.3),(1.2,-.4),(-.2,.7,.05)); suelta(w); vida(w,t,i)
        bo(t); po(t); s=.05*pul(t,T,T+.03,.02,.2); K.va(t/d,((.10,-7.2,.62),(.03,-1,1.18),27),((.08,-6.9,.62),(.03,-1,1.18),27),(0,-3,1),6,t=t*8,mano=s)
    return an
@toma('S34')
def _(d):
    plaza_dia(26,215); K=Cam(); W=gente(); c=Caen(22); c.todas(); gl=globo_n(None,(0,0,0),e=.28); hi=Tubo('HilG',mat('HiloG','#f5efe0',.8),None,12,6)
    def an(t):
        for i,(w,(a,b,r)) in enumerate(zip(W,QG)): pon(w,a,b,r*.7,.045,(6,0,0),(0,-.3),(.6,-.9),(-.5,)); suelta(w); vida(w,t,i)
        n=W[3]; n.mano(1,(.30,-.30,.40)); n.cab.rotation_euler[0]=R(-14*ss(.4,d,t)); n.mira(0,.7*ss(.3,.8,t)); f=V((1.22,-.62,2.05+1.25*max(0,t-.15)**1.2)); gl.location=f+V((.08*sn(t*2),0,0)); b=gl.location-V((0,0,.302)); hi.pon([b,b-V((.03*sn(t*3),0,.4)),b-V((.07*sn(t*3+1),0,.85))],[.007]*3)
        K.va(t/d,((-1.1,-6.4,1.25),(-.35,0,1.35),27),((.9,-6.2,1.25),(.45,0,1.45),27),(0,-1,1.2),6,t=t,mano=.004)
    return an
@toma('S35')
def _(d):
    RL.cielo(40,215,.15,.46,1.,2.,5.4,'#ffdcae'); K=Cam(); g=nico(0); m=m_nube(); p=papa(); C=[cumulo((x,y,z),e,i+2,30,m) for i,(x,y,z,e) in enumerate(((-7,14,21,4.2),(8,18,25,5.),(0,26,36,6.),(-13,30,40,7),(14,34,46,8)))]; sol((.45,.5,-.7),1.,'#ffe2b8',3)
    def an(t):
        u=t/d; pon(g,-.30,0,150,0,(-46,0,0),(0,.8),(1,-.8),(0,.3,.05)); suelta(g); vida(g,t); p.root.location=(.9,20,33-3.5*t); p.root.rotation_euler=(R(20),0,R(6)); brazos(p,t,.5,2); flotapies(p,t,1.); K.va(u,((.15,-2.4,.35),(.1,6,6.0),24),((.15,-2.4,.45),(.4,8,11.0),26),(0,20,24),8,t=t,mano=.006)
    return an
@toma('S36')
def _(d):
    RL.cielo(30,205,.15,.46,1.,2.,5.4,'#ffdcae'); K=Cam(); m=m_nube(); p=papa(); [cumulo((x,y,z),e,i+2,30,m) for i,(x,y,z,e) in enumerate(((-6,13,11,3.6),(7.5,17,13,4.4),(-3,26,24,5.),(9,30,27,6),(-15,36,18,7)))]; g=nico(0)
    def an(t):
        u=ss(-.4,d*1.2,t); z=9.4-4.6*u; p.root.location=(.05,1.2,z); p.root.rotation_euler=(R(6+4*sn(t*2)),R(6*sn(t*1.6)),R(4)); p.cab.rotation_euler=(R(26),0,R(-4)); p.mira(0,-.6); p.cejas(1.,-1.); p.boc(.9,.25,.06); brazos(p,t,.6,2.4); flotapies(p,t*.7,1.); vida(p,t); p.barba.rotation_euler=(R(-29+4*sn(t*3)),R(4*sn(t*2.2)),0); K.va(t/d,((.35,-5.2,2.1),(.05,1,7.6),33),((.25,-5.0,2.1),(.05,1,5.9),37),(.05,1,z+1),7,t=t,mano=.006)
    return an
@toma('S37')
def _(d):
    RL.cielo(16,205,.15,.42,1.,2.,5.8,'#ffc88a',col_nube=('#a7a6c6','#ffe9cf')); plaza(); K=Cam(); p=papa(); g=nico(0); al=alcalde(); W=[vecino(1,0,0),vecino(4,0,0)]
    def an(t):
        a=ss(.0,.42,t); x=-1.80+(1.80-.72)*a; b=ss(.30,.55,t); pon(g,x,-3.27,104,.045,(-20*b-4,0,4),(.1,.7),(.9,-.9),(.7,.3*(1-b))); vida(g,t,0,0); g.parp(ss(.62,.72,t))
        if a<.98: camina(g,t,3.4,.18,.08)
        else: g.pie(-1,(-.12,0,0)); g.pie(1,(.12,0,0)); g.cad.location[2]=.40; g.tor.rotation_euler=(R(4),0,0)
        pon(p,.34,-2.94,-72,.045,(4+16*b,0,-6),(-.2,-.7),(.7,-.9),(.8,.2)); vida(p,t,1,0); p.parp(ss(.75,.85,t)); p.tor.rotation_euler[0]=R(9*b)
        bpy.context.view_layer.update(); S_=V((.31,-.95,0)); F_=V((.95,.31,0)); N_=V((g.root.location.x,-3.27,0))
        for s in(-1,1):
            mano_w(g,s,(N_+F_*.40-S_*(.21*s)+V((0,0,.90))).lerp(N_+F_*.44-S_*(.12*s)+V((0,0,.82)),b),(s,-.1,-.15)); q=V((-.72,-3.27,0)); mano_w(p,s,(q+F_*.42+S_*(.60*s)+V((0,0,.92))).lerp(q-F_*.05+S_*(.47*s)+V((0,0,.72)),b),(s,.3,-.2))
        pon(al,1.58,-2.55,-20,cab=(6,0,-8),oj=(.9,.2),cej=(1.0,-.9),bo=(-.8,)); tapa(al); vida(al,t,2)
        for i,(w,(xx,y,r)) in enumerate(zip(W,((-2.1,-.6,30),(1.1,.5,-10)))): pon(w,xx,y,r,.045,(0,0,4*sn(t+i)),(0,0),(.9,-.5),(1.,.25,.06)); [w.mano(s,(s*.12,-.36,.42)) for s in(-1,1)]; vida(w,t,i)
        K.va(t/d,((-.10,-7.9,.90),(.0,0,1.48),26),((-.12,-7.0,.95),(-.02,0,1.42),27),(-.2,-3,1.1),6,t=t,mano=.005)
    return an
@toma('S38')
def _(d):
    RL.cielo(16,205,.15,.42,1.,2.,5.8,'#ffc88a',col_nube=('#a7a6c6','#ffe9cf')); plaza(); K=Cam(); al=alcalde(); sudor(al); W=[vecino(1,0,0),vecino(3,0,0)]; T=voz('S38')[0][1]-.1; pi=piedra_n(.075,None,(0,0,-99),3,matp(1))
    def an(t):
        a=ss(.25,.6,t); e=ss(T+.15,T+.6,t); pon(al,.0,-3.2,-6,.045+.10*e,(6,3*sn(t*6)*a,10*sn(t*3)),(.8*sn(t*3.2),.1-.5*e),(1.1,-1.),(-.7,.10+.6*e,.05)); tapa(al,a,.01*sn(t*30)); vida(al,t)
        if e>0: al.pie(-1,(-.15,0,0),0,R(22*e)); al.pie(1,(.15,0,0),0,R(22*e))
        q=t-T; TT=math.sqrt(2*.42/G_); pi.location=(.42+.10*min(1,q/TT),-3.84-.06*min(1,q/TT),max(.105,.52-.5*G_*q*q)+(.04*abs(sn(math.pi*(q-TT)/.16)) if TT<q<TT+.16 else 0)) if q>0 else (0,0,-99)
        for i,(w,(xx,y,r)) in enumerate(zip(W,((-1.35,-1.4,46),(1.35,-1.1,-46)))): b=ss(T-.3,T+.1,t); pon(w,xx,y,r,.045,(2,0,-8*b*(1 if i else -1)),(.3*(1 if i==0 else -1)*b,-.1),(.5+.4*b,.4),(-.3,.25*b,.045)); suelta(w); vida(w,t,i)
        K.va(t/d,((.35,-7.2,1.05),(.02,-3,1.22),32),((.15,-6.3,.85),(.03,-3,1.02),33),(0,-3.4,1.1),5,t=t,mano=.006)
    return an
def final_():
    RL.cielo(14,205,.15,.42,1.,2.,5.8,'#ffbf80',col_nube=('#a7a6c6','#ffe9cf')); plaza(); g=nico(0); p=papa(); al=alcalde(); W=[vecino(1,0,0),vecino(4,0,0)]; [pon(w,x,y,r,cej=(.9,-.5),bo=(-.2,.5,.05)) for w,(x,y,r) in zip(W,((-2.2,.6,-30),(.6,1.6,-60)))]; return g,p,al,W
@toma('S39')
def _(d):
    g,p,al,W=final_(); K=Cam()
    def an(t):
        vida(g,t); pon(g,-.10,-3.7,0,.045,(4,0,10*(1-ss(.0,.3,t))),(.5*(1-ss(0,.3,t)),0),(.2,-.3),(.3,)); suelta(g); pon(p,-1.0,-2.7,14,.045,(16,0,0),(.3,-.4),(.6,-.4),(.9,)); suelta(p); vida(p,t,1); pon(al,1.22,-1.5,-16,.045,(4,0,0),(-.6,0),(1,-1),(-.7,)); tapa(al); K.va(t/d,((.05,-7.6,1.25),(.02,-3,1.18),31),((.05,-7.3,1.25),(.02,-3,1.18),31),(0,-3.9,1.2),4,t=t,mano=.004)
    return an
@toma('S40')
def _(d):
    g,p,al,W=final_(); K=Cam(); f=voz('S40')[0]; T=f[1]+.15; pis=[piedra_n(.08,None,(0,0,-99),i+3,matp(i)) for i in range(5)]
    def an(t):
        k=ss(.25,.6,t)*(1-ss(f[1]-.35,f[1],t)); vida(g,t); pon(g,-.10,-3.7,0,.045,(4+16*k,0,-5*ss(.3,f[1],t)),(0,-.8*k),(.3+.7*ss(f[1]-.2,f[1]+.1,t),-.2),(.2+.9*ss(f[1],f[1]+.35,t),)); suelta(g); pon(p,-1.0,-2.7,14,.045,(16,0,0),(.3,-.4),(.6,-.4),(.9,)); suelta(p); vida(p,t,1)
        u=max(0,t-T); z=.045+.55*u+.75*u*u; pon(al,1.22,-1.5,-16,z,(10,0,0),(-.4,-.6),(1.3,-1.2),(-.7,.1+.8*(u>0),.055)); vida(al,t,2)
        if u>0: brazos(al,t,1.2,8); flotapies(al,t,1.2*min(1,u*4))
        else: tapa(al)
        for i,o in enumerate(pis): q=t-T-.08*i; x1,y1=.82+.24*i,-2.15-.17*(i%2); o.location=(1.20+(x1-1.20)*min(1,q/.42),-2.10+(y1+2.10)*min(1,q/.42),max(.115,.62-.5*G_*q*q)) if q>0 else (0,0,-99)
        K.va(t/d,((.05,-7.3,1.25),(.02,-3,1.18),31),((.03,-6.5,1.22),(.03,-3,1.24),32),(-.08,-3.9,1.2),4.5,t=t,mano=.004)
    return an
if __name__=='__main__': main()
