"""Las 34 tomas de El jefe dormido. tomas_j.py 1,2-5 carpeta ancho alto muestras paso|fracciones(0.1,0.9)|lote:i/n"""
from mundo_j import *
import json
TI={int(k):v for k,v in json.load(open(AQ+'/tiempos_j.json')).items()}
du=lambda n:TI[n]['D']
pal=lambda n,i,d=.5:TI[n]['W'][i][0] if len(TI[n]['W'])>i else d
def vive(o,t,v=7.,am=1.,des=0.):
    o.fo and o.fo(t,v); o.b and o.b(t,am,des)
CARA=(.40,0,1.24)
# ============================================================ ciudad
@toma(1)
def _():
    o=frente(cel=False); c=Cam(); D_=du(1)
    def f(t):
        vive(o,t,des=.25); o.m.pon(t,[(0,'helado'),(.9,'alerta')],cab=(0,2*math.sin(t*3),3),mira=(-.25,0) if t<.9 else None); o.j.pon(t); k=sal(.05,D_,t)
        c.pon(lp((.42,-.98,1.30),(.03,-2.45,1.34),k),lp((.40,0,1.27),(.08,.4,1.17),k),lp(30,37,k),lp(-5,3,k),.012,t)
    return f
@toma(2)
def _():
    o=frente(cel=False); c=Cam(); D_=du(2)
    def f(t):
        vive(o,t,des=.60); o.m.pon(t,'reoj',cab=(0,0,4)); o.j.pon(t); k=sua(-.1,D_*.80,t)
        c.pon(lp((-.10,-1.75,1.36),(-.36,-.20,1.28),k),lp((.05,.4,1.22),(-.36,1.24,1.17),k),lp(36,34,k),lp(4,-4,k),.012,t)
    return f
@toma(3)
def _():
    puente(); c=Cam(); D_=du(3); A=[auto(vac(None),h) for h in('#12161c','#1c222b','#1c222b')]; L=[]
    for i,(q,_) in enumerate(A): L+=[area((k*.7,-2.6,.7),(k*.5,-9,0),26,'#eaf6ff',.3) for k in(-1,1)] if i==0 else []; [setattr(l,'parent',q) for l in L[-2:]] if i==0 else None
    area((3,-9,5),(0,0,.8),420,'#ffae52',2.); area((-5,-6,4),(0,0,.8),330,'#4fc3d8',2.)
    def f(t):
        k=t/D_; y=lp(7.2,-3.5,k**1.1); 
        for (q,_),dx,dy in zip(A,(0,-1.9,1.7),(0,4.6,6.6)): q.location=(.15+dx,y+dy,.012*math.sin(t*31+dy)); q.rotation_euler=(R(.4*math.sin(t*23)),0,0)
        c.pon(lp((-1.5,-7.6,.34),(-1.75,-7.4,.55),k),(lp(.1,.25,k),max(y-2.0,-5.0),lp(1.5,.95,k)),lp(31,27,k),lp(-3,-9,k),.05*max(0,k-.6),t)
    return f
@toma(4)
def _():
    o=frente(cel=False); c=Cam(); D_=du(4); w=pal(4,4,1.2)
    def f(t):
        vive(o,t,des=.45); a=sua(w-.05,w+.12,t); o.m.pon(t,[(0,'serio'),(w-.05,'decidido')],cab=(4*a,0,2),dz=.01*a*math.sin(t*50)); o.j.pon(t); k=sua(.25,w+.05,t)
        c.pon(lp((.30,-1.55,1.34),(.44,-1.32,1.10),k)+V((0,.10*a,0)),lp((.40,0,1.27),(.40,-.35,.84),k),33,lp(3,-6,k),.02*a,t)
    return f
@toma(5)
def _():
    o=frente(cel=False); c=Cam(); D_=du(5)
    def f(t):
        vive(o,t,des=.75); k=sua(.30,.55,t); o.m.pon(t,[(0,'serio'),(.28,'calla')],cab=(-2*k,0,-3)); o.j.pon(t)
        for s in(-1,1): bola((s*.140,-.182,-.158),(.045+.032*k,.040+.034*k,.040+.026*k),mat('#d99a6c',ru=.55,amb=.10,brillo=.3),o.m.a.K,.009*k,n=18)
        c.pon(lp((.20,-1.55,1.10),(.38,-1.05,1.14),sal(0,.6,t)),(.40,0,1.17),33,lp(5,1,t/D_),.008,t)
    return f
@toma(6)
def _():
    o=frente(cel=False); c=Cam(); D_=du(6)
    def f(t):
        vive(o,t,des=.1); g=10*math.sin(.4+t*1.1); o.m.pon(t,[(0,'serio'),(.45,'reoj')],cab=(0,-10+4*t,2)); o.j.pon(t,cab=(6,-7,-8)); a=lp(-38,-6,sua(-.2,D_+.2,t)); r=2.35
        c.pon((.12+r*math.sin(R(a)),.35-r*math.cos(R(a))-.35,1.40),(.10,.45,1.18),33,-3,.010,t)
    return f
@toma(7)
def _():
    o=frente(cel=False); c=Cam(); D_=du(7)
    def f(t):
        vive(o,t,des=.35,am=1.15); o.m.pon(t,'serio'); o.j.pon(t,cab=(3,-5,0)); k=sua(-.3,D_+.3,t)
        c.pon(lp((-.42,-.30,1.24),(-.36,.24,1.20),k),(-.345,1.24,1.15),35,lp(-5,2,k),.006,t)
    return f
@toma(8)
def _():
    o=tablero(); c=Cam(); D_=du(8); w=pal(8,2,.9)
    def f(t):
        o.fo(t); ver(o.h,0 if t<pal(8,0,.25)+.12 else 1); k=sua(w-.05,w+.20,t); ver(o.pa,0 if t<w else 1); o.lc.data.energy=26*k; s=reb(w,t,24,5); o.c.rotation_euler=(0,R(2.4*s),0)
        o.b.data.energy=60*max(0,math.sin(t*6)); c.pon(lp((-.62,-1.75,-.02),(.16,-2.35,.24),sua(w-.35,w+.15,t))+V((0,.10*t,0)),lp((-.50,-.2,.06),(.22,-.2,.14),sua(w-.35,w+.15,t)),36,lp(-5,3,t/D_),.010,t)
    return f
@toma(9)
def _():
    o=tablero(); c=Cam(); D_=du(9); ver(o.h,1)
    def f(t):
        o.fo(t); ver(o.pa,1 if t<.10 else 2); o.lc.data.energy=26; s=reb(.10,t,24,5); o.c.rotation_euler=(0,R(3*s),0); k=sal(0,.30,t); c.pon(lp((.20,-2.2,.30),(.40,-1.62,.28),k)+V((0,.12*t,0)),lp((.25,-.4,.15),(.42,-.4,.22),k),36,lp(6,-3,k),.02*(t<.35),t)
    return f
@toma(10)
def _():
    o=frente(); c=Cam(); D_=du(10)
    def f(t):
        vive(o,t,des=.5,am=.8); o.lc.data.energy=9*sal(0,.1,t); o.m.pon(t,[(0,'asombro'),(.55,'alerta')],cab=(-3*(1-sua(0,.3,t)),0,5)); o.j.pon(t); k=sal(0,.32,t); s=reb(.02,t,24,6); o.cel.rotation_euler=(0,R(3*s),0)
        c.pon(lp((.30,-1.35,1.24),(-.02,-2.55,1.30),k)+V((0,.10*t,0)),lp((.38,0,1.24),(.05,.4,1.16),k),38,lp(-4,3,k),.02*(t<.35),t)
    return f
@toma(11)
def _():
    o=frente(cel=True); c=Cam(); D_=du(11)
    def f(t):
        vive(o,t,des=.2,am=.9); o.lc.data.energy=5; o.m.pon(t,[(0,'abajo'),(.18,'arriba')],cab=(-3*sua(.2,.4,t),-2,2)); o.j.pon(t); k=sua(.38,D_,t)
        c.pon(lp((.34,-1.45,1.26),(.20,-1.72,1.44),k),lp((.38,0,1.27),(.20,-.45,1.60),k),35,lp(-3,3,k),.010,t)
    return f
@toma(12)
def _():
    o=espejo_cerca(); c=Cam(); D_=du(12)
    def f(t): cerca(o,t,'duerme'); k=sal(0,.35,t); c.pon(lp((.10,-2.9,.02),(.04,-2.0,.0),k)+V((0,.12*t,0)),lp((0,0,.10),(.02,0,.0),k),36,lp(6,-2,k),.008,t)
    return f
def cerca(o,t,e,cab=(2,0,0),am=1.,mece=1.,**k):
    o.pf and o.pf(t,0.)
    o.fo and o.fo(t); u=((t+.25)/1.05)%1; o.la.location[1]=lp(-.2,2.4,u); o.la.data.energy=(70*am*math.sin(math.pi*u)**1.6) if o.fo else 0; o.j.pon(t,e,cab=cab,mece=mece,**k)
    for q,x,z,f0 in o.bo:
        if o.fo: w=(t*.9+f0)%1; q.location=(x*(.25+1.6*w),-.03,-.55-z*(.2+1.1*w)); q.scale=(.3+1.5*w,)*3
        else: w=(t*.16+f0)%1; q.scale=(.7+.7*w,1,.7+.7*w)
@toma(13)
def _():
    noche(); o=Jefe(0,0,0,0); c=Cam(); D_=du(13); fo=ciudad(3.5,50); s_=mat('#4a2b2f',ru=.5,amb=.10,brillo=.5); caja((0,.58,.66),(3.,.24,1.1),s_,None,.09,.016); caja((0,.05,.22),(3.,.95,.40),s_,None,.08,.016); tel=vac(None); q=vac(tel,(0,0,0),(-58,0,-10)); caja((0,0,0),(.19,.026,.36),mat('#0b0d12',ru=.12,amb=.03,brillo=1.,cap=.6),q,.02,.009); gv=vac(q,(0,-.0145,0)); gl=[lamina(L_,mat('#8a6a3c',em=.55,nie=False),gv,.001,0) for L_ in([(-.040,-.15),(-.015,-.15),(.035,.15),(.010,.15)],[(.000,-.15),(.008,-.15),(.058,.15),(.050,.15)])]
    b=Barre(1.1,1.05); area((-1.6,-1.6,1.6),(0,0,.6),50,'#4fc3d8',1.); area((1.0,-2.0,1.4),(0,0,.6),26,'#ffc27a',1.2)
    def f(t):
        fo(t); b(t,1.,.2); o.pon(t,'duerme',mece=.3); tel.location=(.175,-.475,.580); u=((t+.35)/1.05)%1; gv.location[0]=lp(-.10,.07,u); [setattr(h_,'hide_render',not .18<u<.86) for h_ in gl]; k=sua(.05,D_*.7,t)
        c.pon(lp((-.12,-1.30,.98),(.20,-1.14,1.10),k),lp((.0,-.36,.58),(.16,-.44,.58),k),38,lp(-7,4,k),.008,t)
    return f
@toma(14)
def _():
    o=frente(); c=Cam(); D_=du(14); w=.10; on=mat('#8ff0ff',em=1.6,nie=False)
    R_=[[lamina(Polygon([(x+s*.02,z) for x,z in L]),luzm('#eafcff',1.6),vac(o.cel,(s*(.100+.030*i),-.01,0)),.003,.0) for s in(-1,1)] for i,L in enumerate([[(-.004,-.035),(.003,-.035),(.011,0),(.003,.035),(-.004,.035),(.004,0)]]*2)]
    def f(t):
        vive(o,t,des=.0,am=.7); v=(w<t<.55) or (.68<t<1.10); o.cel.location=(.0+.012*v*math.sin(t*150),-.95,.97+.006*v*math.sin(t*131)); o.cel.rotation_euler=(0,R(5*v*math.sin(t*140)),0); o.lc.data.energy=11 if v else 5
        for i,r in enumerate(R_): [setattr(q,'hide_render',not(v and int(t*12)%3>=i)) for q in r]
        o.m.pon(t,[(0,'serio'),(w+.05,'susto'),(.6,'abajo')],cab=(4*sua(.5,.7,t),0,4),mira=(-.9,-.9)); o.j.pon(t); k=sua(0,D_,t); c.pon(lp((-.10,-1.95,1.04),(.03,-1.72,1.10),k),lp((.05,-.6,1.06),(.12,-.3,1.12),k),34,lp(6,-3,k),.02*v,t)
    return f
# ============================================================ desvío
@toma(15)
def _():
    noche('#3c7088',.16); c=Cam(); D_=du(15); g=np.random.default_rng(4); M_=mat('#12161c',ru=.22,amb=.10,cap=.7,brillo=.7)
    obj([(-9,-6,0),(.1,-6,0),(.55,3,0),(.2,14,0),(-9,14,0)],[(0,1,2,3,4)],mat('#2f3740','#272e36',2.,ru=.8,amb=.08),liso=False); obj([(-20,-10,-.05),(20,-10,-.05),(20,50,-.05),(-20,50,-.05)],[(0,1,2,3)],mat('#7a5636','#5e4028',1.3,ru=1,amb=.10,bump=.6),liso=False); [caja((-1.2,-4+2.4*i,.006),(.12,1.3,.01),mat('#e9e2c8',amb=.25),None,0,0) for i in range(6)]
    pinos(7,26,9,10,1.5,8.)(0); a=vac(None); auto(a); W=[vac(a,(k*.90,-1.35,.34)) for k in(-1,1)]
    for q in W: [caja((math.cos(R(z))*.19,0,math.sin(R(z))*.19),(.10,.0,.10),M_,q,0,0) for z in()]; 
    ru_=vac(a,(1.02,-1.35,.34)); [tubo([(0,.05*math.cos(R(z)),.05*math.sin(R(z))),(0,.17*math.cos(R(z)),.17*math.sin(R(z)))],.026,mat('#d5dbe6',ru=.25,amb=.2,brillo=.9),ru_,.006,n=8) for z in range(0,360,60)]
    hu=mat('#b08a62','#96724c',2,ru=1,amb=.20); P=[(bola((0,0,0),1.,hu,None,0,n=12),g.uniform(0,.9),g.uniform(-.35,.55),g.uniform(.10,.26),g.uniform(.2,.9)) for _ in range(70)]; pi=mat('#8a6a48',amb=.14); S_=[(caja((0,0,0),(.07,.06,.05),pi,None,.015,.008),g.uniform(.25,1.),V((g.uniform(.2,1.6),g.uniform(-.5,1.6),g.uniform(1.,2.4)))) for _ in range(22)]
    area((-2.5,-5,3.),(0,0,.4),520,'#9fd8f0',2.); area((4,1,3),(0,0,.5),190,'#58b6dc',2.); fl=[area((0,0,0),(0,-3,-.4),60,'#eaf6ff',.3) for _ in(0,1)]; [(setattr(l,'parent',a),setattr(l,'location',(k*.7,-2.5,.66))) for l,k in zip(fl,(-1,1))]
    def f(t):
        k=t/D_; x=lp(-2.1,.15,sua(.05,D_,t)); y=lp(2.6,-.3,k); g_=lp(-6,24,sua(.1,D_*.8,t)); z=.05*reb(.42,t,10,4)+.012*math.sin(t*40); a.location=(x,y,z); a.rotation_euler=(R(1.5*reb(.42,t,9,4)),R(-2*reb(.42,t,9,4)),R(g_)); ru_.rotation_euler=(R(-t*900),0,0)
        for q,t0,dx,r,vz in P: u=((t-t0)/.5)%1; q.hide_render=t<.22+t0*.15; s_=1 if dx>.05 else -1; q.location=(x+s_*(1.05+.55*u)+dx*.4,y-1.1+1.2*u,.05+vz*u*.45); q.scale=(.62*r*(.5+1.5*u)*(1-.85*u*u),)*3
        for q,t0,v in S_: u=t-t0; q.hide_render=u<0; q.location=V((x+1.0,y-1.3,.08))+v*u-V((0,0,4.9*u*u)); q.rotation_euler=(u*9,u*7,0)
        c.pon(lp((1.5,-5.5,.42),(1.25,-5.1,.34),k),(lp(-1.0,.35,k),y-1.3,lp(.75,.72,k)),lp(38,31,k),lp(4,-6,k),.03*(t>.42),t)
    return f
def palanca():
    """palanca de las luces, al lado del timón"""
    q=vac(None,(.50,-.47,.83)); tubo([(.02,0,0),(.24,-.01,.085),(.33,-.01,.115)],[.016,.014,.020],mat('#aab3c4',ru=.3,amb=.18,brillo=.8),q,.008,n=10); return q
@toma(16)
def _():
    o=frente(cel=True); c=Cam(); D_=du(16); p=palanca(); w=pal(16,2,.6)+.22; e0=[(l,l.data.energy,tuple(l.data.color)) for l in(o.l1,o.l2,o.l3)]; fr=area((.3,-3.0,1.0),(.3,0,1.1),0,'#ffd9a0',.8); az=area((2.0,-2.4,2.6),(.3,.2,1.2),0,'#58b6dc',1.4); WO=G.S.world.node_tree.nodes; bg=[n for n in WO if n.type=='BACKGROUND']; b0=[n.inputs[1].default_value for n in bg]
    def f(t):
        k=sua(w,w+.07,t); o.fo(t*.4,3.); o.b(t,0); fr.data.energy=75*(1-k); az.data.energy=48*k
        for l,e,_ in e0: l.data.energy=e*(1-k)+ (20*k if l is not o.l3 else 0)
        for n,b in zip(bg,b0): n.inputs[1].default_value=b*(1-.55*k)
        o.lc.data.energy=7; m=sua(.15,w-.12,t); bj=sua(w-.06,w,t); h=lp((.235,-.40,.275),(.405,-.475,.430-.045*bj),m); o.m.pon(t,[(0,'abajo'),(.3,'serio'),(w+.04,'terror')],cab=(0,0,-3),der=h if m>0 else None,dedd=(-.15,-.95,-.25),pald=(-.1,.2,-1),mira=(.9,-.6) if .2<t<w else None); o.j.pon(t); p.rotation_euler=(0,R(9*bj),0)
        c.pon(lp((.20,-2.50,1.22),(.34,-2.05,1.20),sua(0,D_,t)),lp((.26,.2,1.12),(.45,.1,1.10),sua(0,D_,t)),35,lp(-3,3,sua(w-.05,w+.1,t)),.02*(0<t-w<.2),t)
    return f
def lateral(n):
    noche('#3c7088',.15); c=Cam(); A,H_=1.25,1.0; marco(A,H_,'#12161c',.26,.10,'#14323f'); q=vac(None,(0,0,0)); M_=mat('#12161c',ru=.22,amb=.10,cap=.7,brillo=.7); caja((-1.45,-.10,-1.15),(2.2,.5,1.5),M_,None,.14,.03); tubo([(-.70,-.02,-.30),(-.95,-.05,-.55)],.12,M_,None,.025,n=14); g=np.random.default_rng(6); h=mat('#0b1e25',amb=.6,nie=False); tr=[]
    lamina([(-6,-4),(6,-4),(6,-1.37),(-6,-1.37)],h,vac(None,(0,-.016,0)),.004,0.)
    for i in range(26): s=g.uniform(.27,.52); v=vac(None,(0,-.018,0),(0,0,0),s); lamina([(-.34,0),(.34,0),(.17,.40),(.26,.36),(.11,.72),(.17,.70),(0,1.25),(-.17,.70),(-.11,.72),(-.26,.36),(-.17,.40)],h,v,.004,.010); tr.append((v,i/26,0,s))
    obj([(-5,1.,-1.0),(5,1.,-1.0),(5,40,-1.0),(-5,40,-1.0)],[(0,1,2,3)],mat('#6a5238','#553f2a',1.2,ru=1,amb=.10,bump=.4),liso=False); fo=pinos(3.,36,12,15,2.1,6.); [setattr(o_,'location',o_.location) for o_ in()]
    B=[]
    for y in(7.5,12.5):
        a=vac(None,(0,y,-1.0)); _,fa=auto(a,'#1c222b'); ha=[bola((k*.70,-2.42,.66),(.60,.01,.60),halo(),a,0,n=24) for k in(-1,1)]; lu_=[area((k*.7,-2.6,.66),(k*.5,-7,-.6),55,'#eaf6ff',.3) for k in(-1,1)]; [setattr(l,'parent',a) for l in lu_]; B.append((a,fa,ha,lu_))
    area((-2,-3,2),(0,0,0),75,'#58b6dc',2.); area((1.5,1.2,2.5),(0,6,-.5),520,'#58b6dc',2.); D_=du(n); off=0 if n==17 else du(17)
    def f(t):
        T_=t+off; w0=du(17)+.30; w1=du(17)+.66
        for v,f0,z,s in tr: u=(T_*.35+f0)%1; v.location=(lp(-2.9,3.2,u),-.018,-1.40)
        for i,(a,fa,ha,lu_) in enumerate(B):
            te=(w1,w0)[i]; on=T_<te or (te+.07<T_<te+.12); a.location=((-.95,1.55)[i]+.05*math.sin(T_*2+i),(7.5,12.5)[i]+(0 if on else 1.5*(T_-te)),-1.0+.02*math.sin(T_*17+i)); [setattr(q,'hide_render',not on) for q in fa+ha]; [setattr(l.data,'energy',55 if on else 0) for l in lu_]; a.hide_render=False; [setattr(h_,'hide_render',T_>te+.25) for h_ in a.children_recursive if h_.type=='MESH' and h_ not in fa+ha]
        fo(T_*.5,-0.0); k=sua(0,du(17)+du(18),T_); c.pon(lp((.55,-3.1,.16),(.10,-2.15,.02),k),lp((-.12,0,-.10),(.02,0,.0),k),36,lp(-6,2,k),.012,T_)
    return f
TOMAS[17]=lambda:lateral(17); TOMAS[18]=lambda:lateral(18)
def adelante(x0=0.):
    """camino entre pinos con la silueta al fondo; cámara adentro del carro"""
    obj([(x0-1.5,-4,0),(x0+1.5,-4,0),(x0+1.2,60,0),(x0-1.2,60,0)],[(0,1,2,3)],mat('#4a4034','#3a3228',1.2,ru=1,amb=.10,bump=.4),liso=False); obj([(x0-40,-4,-.03),(x0+40,-4,-.03),(x0+40,80,-.03),(x0-40,80,-.03)],[(0,1,2,3)],mat('#12262b',ru=1,amb=.10),liso=False); g=np.random.default_rng(3); m=mat('#1c2f35',amb=.05); h=mat('#16343a',ru=.9,amb=.06)
    for i in range(44):
        s=1 if i%2 else -1; y=2.+i*.75; x=x0+s*(2.0+g.uniform(0,1.6)); e=g.uniform(1.1,1.7); tubo([(x,y,0),(x,y,2.4*e)],[.16,.08],m,None,.02,n=8); [torre([(0,(1.-.17*j)*e,(1.-.17*j)*e),(.95*e,.03,.03)],h,vac(None,(x,y,(.6+.58*j)*e)),.022,n=14,ex=2) for j in range(4)]
    o=type('O',(),{})(); o.p=vac(None,(x0+.10,17,0)); persona_lejos(o.p); o.li=bola((x0+.30,16.3,1.15),.16,luzm('#ffffff',14.),None,0,n=16); o.ha=bola((x0+.30,16.35,1.15),(.62,.01,.62),halo(),None,0,n=24); o.l=punto((x0+.3,15.6,1.3),0,'#eefaff',.15); o.l2=area((x0+.3,16.2,1.2),(x0,2,1.),0,'#eefaff',.3); o.cont=punto((x0+.0,19.,1.6),0,'#eefaff',.3); area((x0+2,-2,7),(x0,10,0),700,'#58b6dc',4.); area((x0-4,14,8),(x0,12,0),500,'#3f93b8',5.); return o
def halo():
    if 'halo' in G.m: return G.m['halo']
    m=D.materials.new('Halo'); m.use_nodes=True; N_=m.node_tree.nodes; K=m.node_tree.links; N_.clear(); ou=N_.new('ShaderNodeOutputMaterial'); tc=N_.new('ShaderNodeTexCoord'); ln=N_.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; K.new(tc.outputs['Object'],ln.inputs[0]); r=N_.new('ShaderNodeMapRange'); r.inputs[1].default_value=0; r.inputs[2].default_value=.62; r.inputs[3].default_value=.75; r.inputs[4].default_value=0; K.new(ln.outputs['Value'],r.inputs[0]); pw=N_.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.; K.new(r.outputs[0],pw.inputs[0]); e=N_.new('ShaderNodeEmission'); e.inputs[0].default_value=(.85,.96,1,1); e.inputs[1].default_value=1.6; t=N_.new('ShaderNodeBsdfTransparent'); x=N_.new('ShaderNodeMixShader'); K.new(pw.outputs[0],x.inputs[0]); K.new(t.outputs[0],x.inputs[1]); K.new(e.outputs[0],x.inputs[2]); K.new(x.outputs[0],ou.inputs[0]); G.m['halo']=m; return m
def prende(o,on,f=1.): [setattr(q,'hide_render',not on) for q in(o.li,o.ha)]; o.l.data.energy=260*on*f; o.l2.data.energy=150*on*f; o.cont.data.energy=420*on*f
def parabrisas(x0=0.,y=-1.3):
    T_=mat('#1a1e28',ru=.6,amb=.09); caja((x0,y,.50),(4,.9,.50),T_,None,.14,.02); caja((x0,y-.1,2.62),(4,.8,.3),T_,None,.06,.02); return None
@toma(19)
def _():
    noche('#3c7088',.14); o=adelante(); parabrisas(); c=Cam(); D_=du(19); area((-1.5,13,7),(.1,17,.8),260,'#7fc4e6',3.); prende(o,0)
    def f(t):
        k=sua(0,D_,t); o.p.location=(.10,lp(18.5,17.4,k),0); a=pal(19,5,1.3); on=t>a+.05; [setattr(q,'location',(.32,o.p.location[1]-.55,1.15)) for q in(o.li,o.ha)]; prende(o,0); z=sal(a,a+.3,t); o.li.hide_render=not on; o.li.scale=(.35,)*3; 
        c.pon(lp((.0,-3.9,1.55),(.05,-2.9,1.42),k),lp((.08,12,1.10),(.10,17,1.15),k),lp(44,92,sua(0,D_,t)),lp(-3,1,k),.014,t)
    return f
@toma(20)
def _():
    W_=[pal(20,i,(.14,.9,1.4)[i]) for i in(0,1,2)]; noche('#3c7088',.14); o=adelante(); X=60.; c=Cam(); D_=du(20)
    # el carro con Mateo, lejos del camino
    import types; C_=vac(None,(X,0,0)); antes=set(D.objects); carro_dentro(); volante(None,(.40,-.44,.79)); M_=Mateo(vol_=False); J_=Jefe(); pf=pinos(3.6,30,5,16); espejo_frente('esp_bosque',.9); a1=area((2.6,-1.6,2.4),(.4,.1,1.2),45,'#58b6dc',1.); a2=area((-2.4,-.6,2.2),(-.3,1.2,1.2),40,'#58b6dc',1.); fl=area((-.9,-4.,1.6),(.2,.4,1.2),0,'#f2fbff',.25)
    for q in set(D.objects)-antes:
        if q.parent is None: q.parent=C_
    def f(t):
        k=0 if t<W_[1]-.03 else 1 if t<W_[2]-.03 else 2; q=t-W_[k]; on=0<=q<(.30,.34,.30)[k] or (k==2 and q>.62)
        if k==1: fl.data.energy=520*on; M_.pon(t,[(W_[1]-.05,'alerta'),(W_[1]+.04,'panico')],cab=(-4*sal(0,.1,q),0,4),alza=.7); J_.pon(t); prende(o,0); c.pon((X+.16,-2.05+.25*q,1.28),(X+.26,.3,1.18),36,lp(4,-2,q),.03*on,t)
        else:
            y=(17.,0,10.5)[k]; o.p.location=(.10,y,0); [setattr(h,'location',(.32,y-.56,1.15)) for h in(o.li,o.ha)]; o.l.location=(.3,y-1.3,1.3); o.l2.location=(.3,y-.8,1.2); o.cont.location=(0,y+2.,1.7); prende(o,on,1. if k==0 else .7); c.pon(lp((.0,-2.4,1.45),(.05,-1.4,1.35),q),(.12,y,1.25),(50,0,46)[k]+8*q,(-3,0,5)[k],.03*on,t)
    return f
@toma(21)
def _():
    o=frente(bosq=True); c=Cam(); D_=du(21)
    def f(t):
        w=.12; o.fo(t,1.2); k=sal(w,w+.35,t); o.lc.data.energy=lp(1.5,17,k); o.lc.location[2]=lp(.55,.90,k); s=reb(w,t,24,5); o.cel.rotation_euler=(0,R(4*s),0); o.m.pon(t,[(0,'susto'),(w+.08,'abajo')],cab=(6*k,0,5)); o.j.pon(t); c.pon(lp((.34,-1.95,1.40),(.30,-1.55,1.26),sua(0,D_,t)),(.35,0,1.20),35,lp(-4,2,t/D_),.008,t)
    return f
# ============================================================ la foto
def casa_(n):
    niebla('#16323f',.0,.0); cielo([(0,'#1f4a5c'),(1,'#0b1c2a')],'#4a7f90',.20); exec(PUERTA,globals()); c=Cam(); D_=du(n); A=du(22); T2=A+du(23); off=0 if n==22 else A; la=[l for l in D.objects if l.type=='LIGHT']; e0=[l.data.energy for l in la]; P=G.siluet
    def f(t):
        T_=t+off; k=sua(.1,T2+.1,T_); w=A+pal(23,1,.6); h=1.
        if w-.10<T_<w+.45: h=.25 if int(T_*24)%5 in(0,1,3) else 1.
        for l,e in zip(la,e0): l.data.energy=e*(h if l.data.color[2]<.5 and l.location[1]>1 else 1)
        G.pared.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.55*h; P.rotation_euler=(0,R(9*sua(w+.1,w+.6,T_)),0); P.location[1]=2.3
        c.pon(lp((.75,-6.6,1.0),(.20,-1.95,1.34),k),lp((.16,0,1.32),(.17,2.3,1.38),k),lp(40,46,k),lp(-6,1,k),.006+.02*(w<T_<w+.3),T_)
    return f
_t=open(AQ+'/jefe.py').read(); _a=_t.index("F_=mat('#3f7f9c'"); _b=_t.index("camara((.55,-5.6,1.0)"); import textwrap
PUERTA='\n'.join(l[8:] if l.startswith('        ') else l for l in _t[_a:_b].split('\n')).rstrip('; ').replace("P=vac(None,(.16,2.3,0));","P=vac(None,(.16,2.3,0)); G.siluet=P;").replace("mat('#e7b56a',em=.55)","pared_()")
def pared_(): m=mat('#e7b56a',em=.55); G.pared=m; return m
TOMAS[22]=lambda:casa_(22); TOMAS[23]=lambda:casa_(23)
# ============================================================ la orden y el jefe
def gota(K,z,x=.17,s=1.): r=(.275,.262,.29); y=-.262*math.sqrt(max(.02,1-(x/.275)**2-(z/.29)**2)); bola((x,y-.012,z),(.016*s,.012*s,.024*s),mat('#a9e0ff',ru=.1,amb=.4,brillo=1.),K,.006,n=12)
@toma(24)
def _():
    o=frente(bosq=True); c=Cam(); D_=du(24); w=pal(24,2,1.)
    def f(t):
        o.fo(t,0.); o.lc.data.energy=12; g=reb(w-.30,t,6,5); o.m.pon(t,[(0,'abajo'),(.35,'traga'),(w,'terror')],cab=(5-5*sua(.3,.6,t),0,3),mira=(-.5,-.9) if t<.35 else (-.1,0)); gota(o.m.a.K,lp(.10,-.16,ent(.2,D_,t)),.205); o.j.pon(t); k=sua(0,D_,t); c.pon(lp((.30,-1.35,.96),(.36,-1.30,1.30),k),lp((.40,0,1.13),(.40,0,1.27),k),34,lp(6,-3,k),.008,t)
    return f
@toma(25)
def _():
    o=frente(bosq=True); c=Cam(); D_=du(25); w=pal(25,2,.55)
    def f(t):
        o.fo(t,0.); o.lc.data.energy=10; x=kf([(0,0.),(.25,-.2),(w+.15,-1.9),(w+.42,-1.9),(w+.56,.1),(9,.1)],t); tem=.02*math.sin(t*70)*(abs(x)>1); o.m.pon(t,'terror',cab=(0,-5*min(1,-x/1.9)*(x<0),4),mira=(x+tem,0)); gota(o.m.a.K,-.13,.20); o.j.pon(t); c.pon(lp((.36,-1.18,1.27),(.38,-.98,1.27),sua(0,D_,t)),(.40,0,1.26),34,lp(-3,1,t/D_),.006,t)
    return f
def puerta_carro():
    """tapa de la puerta con manija de jalar, a la derecha"""
    G_=mat('#2b2f3c',ru=.7,amb=.12); caja((1.075,-.15,.965),(.05,.46,.22),mat('#15181f',amb=.10),None,.03,.012); M_=mat('#cdd6e4',ru=.2,brillo=1.,amb=.22); tubo([(1.07,-.34,.985),(1.005,-.32,.985),(.99,-.15,.985),(1.005,.02,.985),(1.07,.04,.985)],.021,M_,None,.008,n=12); return M_
MAN=(.540,-.17,.392)     # mano cerrada por debajo de la manija, tocándola
def agarra(m,t,e,k=1.,**q):
    """k: 0 en el volante, 1 con los dedos en la manija"""
    h=lp((.235,-.40,.275),MAN,k); return m.pon(t,e,der=h,dedd=(1,-.10,.05) if k>.5 else (.35,-.45,.55),pald=(0,-.05,1),**q)
@toma(26)
def _():
    o=frente(bosq=True,cel=False); puerta_carro(); c=Cam(); D_=du(26); w=pal(26,5,1.1); area((.3,-2.2,1.6),(1.,-.15,.95),34,'#dff4ff',.5)
    def f(t):
        o.fo(t,0.); k=sua(.15,w-.02,t); tem=.010*math.sin(t*60)*(.3<t); h=lp((.33,-.52,.20),MAN,k); ab=1 if t<w-.10 else 0; o.m.pon(t,'terror',der=V(h)+V((0,0,tem)),dedd=(1,-.10,.05),pald=(0,-.05,1),abre=(0,ab)); o.j.pon(t); q=sua(0,D_,t); c.pon(lp((.62,-1.30,1.10),(.72,-1.02,1.06),q),lp((.90,-.2,.90),(.97,-.16,.95),q),35,lp(5,-3,q),.006+.008*(t>w),t)
    return f
@toma(27)
def _():
    o=frente(bosq=True,cel=False); c=Cam(); D_=du(27); o.l3.data.energy=8; o.l1.data.energy=30; la=area((-1.3,-.2,1.9),(-.34,1.2,1.1),26,'#9fd8f0',.4)
    def f(t): o.fo(t,0.); la.data.energy=lp(8,42,sua(0,D_,t)); agarra(o.m,t,'terror'); o.j.pon(t,cab=(8,-5,0),mece=.25); k=sua(-.2,D_+.2,t); c.pon(lp((-.42,-.45,1.26),(-.36,-.02,1.20),k),(-.34,1.24,1.14),35,lp(4,0,k),.004,t)
    return f
@toma(28)
def _():
    o=frente(bosq=True,cel=False); c=Cam(); D_=du(28); o.l3.data.energy=8; o.l1.data.energy=30; la=area((-1.3,-.2,1.9),(-.34,1.2,1.1),42,'#9fd8f0',.4)
    def f(t): o.fo(t,0.); agarra(o.m,t,'terror'); o.j.pon(t,cab=(4-3*sua(.9,1.3,t),-3,0),mece=.15); k=sua(0,D_,t); c.pon(lp((-.36,.30,1.20),(-.35,.56,1.20),k),lp((-.345,1.2,1.20),(-.345,1.2,1.19),k),33,lp(0,-3,k),.004,t)
    return f
def dos(n):
    o=frente(bosq=True,cel=False,jx=-.24); puerta_carro(); c=Cam(); D_=du(n); li=area((-1.3,-3.2,1.5),(.15,.5,1.2),0,'#eefaff',.14); la=area((-1.5,-.3,1.9),(-.24,1.2,1.1),20,'#9fd8f0',.4); A=du(29)
    def f(t):
        o.fo(t,0.)
        if n==29:
            w=pal(29,0,.45); li.data.energy=70; agarra(o.m,t,[(0,'terror'),(w+.12,'helado')],cab=(0,-2,-4),alza=.3+.6*sal(w+.1,w+.25,t),dz=-.02*reb(w+.1,t,8,5)); o.j.pon(t,cab=(2,0,3),mece=0.,habla=True); gota(o.m.a.K,lp(.02,-.17,ent(0,D_,t)),.20); k=sua(w-.05,D_,t); c.pon(lp((.50,-2.66,1.26),(.48,-2.36,1.24),k),lp((.43,.4,1.16),(.41,.4,1.17),k),lp(35,36,k),lp(-5,-2,k),.03*(0<t-w-.1<.15),t)
        else:
            w=pal(30,0,.43); li.data.energy=lp(70,420,sua(.6,D_,t)); la.data.energy=40; agarra(o.m,t,[(0,'helado')],cab=(0,-3,-4),alza=.9,mira=kf([(0,(0,0)),(w+.2,(0,0)),(w+.5,(-1.5,0)),(9,(-1.5,0))],t)); o.j.pon(t,cab=(1,2,4),mece=0.,habla=True); gota(o.m.a.K,-.17,.20); k=sua(.1,D_*.75,t); c.pon(lp((.30,-2.30,1.24),(-.16,-1.05,1.24),k),lp((.25,.4,1.17),(-.20,1.2,1.15),k),lp(37,35,k),lp(-2,3,k),.004,t)
    return f
TOMAS[29]=lambda:dos(29); TOMAS[30]=lambda:dos(30)
@toma(31)
def _():
    noche('#3c7088',.12); o=adelante(); c=Cam(); D_=du(31); G_=mat('#1b1f29',ru=.7,amb=.10); caja((0,-1.2,.30),(5,.4,1.0),G_,None,.10,.02); tubo([(-1.05,-1.3,.4),(-.80,-1.2,2.9)],.13,G_,None,.02,n=12); tubo([(1.10,-1.3,.4),(.95,-1.2,2.9)],.13,G_,None,.02,n=12); caja((0,-1.2,2.55),(5,.5,.4),G_,None,.06,.02); tr=mat('#0b171c',amb=.08); [tubo([(x,y,0),(x*1.02,y,9.)],r,tr,None,.02,n=10) for x,y,r in((-.72,5.2,.13),(1.0,6.,.15))]
    def f(t): y=lp(9.2,7.0,t/D_); x=.16+.10*math.sin(t*5); o.p.location=(x,y,.03*abs(math.sin(t*7))); [setattr(h,'location',(x+.22,y-.56,1.15)) for h in(o.li,o.ha)]; o.l.location=(x+.2,y-1.4,1.3); o.l2.location=(x,y-.8,1.2); o.cont.location=(0,y+2,1.7); prende(o,1,.6); k=t/D_; c.pon(lp((-.18,-3.1,1.36),(.10,-2.4,1.30),k),(x+.05,y,1.22),lp(40,52,k),lp(4,-3,k),.018,t)
    return f
@toma(32)
def _():
    o=espejo_cerca(bosq=True); c=Cam(); D_=du(32)
    def f(t): cerca(o,t,'duerme',cab=(4,0,0),mece=.2); o.lb.data.energy=60; k=sal(0,.30,t); c.pon(lp((.75,-3.0,-.30),(.02,-2.45,.02),k)+V((0,.20*t,0)),lp((.5,0,-.35),(.02,0,.02),k),36,lp(-12,2,k),.006,t)
    return f
@toma(33)
def _():
    o=espejo_cerca(bosq=True); c=Cam(); D_=du(33); w=.62; lo=area((.16,-1.2,.2),(.16,1.3,.0),0,'#eefaff',.2)
    def f(t): a=sal(w,w+.07,t); cerca(o,t,[(0,'duerme'),(w,'despierto')],cab=(lp(4,-1,a),0,0),mece=0.); o.lb.data.energy=60; lo.data.energy=60*a; k=sal(w,w+.12,t); c.pon(lp((.02,-2.25,.02),(.14,-1.05,.05),k)+V((0,.10*t,0)),lp((.02,0,.02),(.16,1.2,.06),k),lp(36,40,k),lp(2,-3,k),.05*(0<t-w<.25),t)
    return f
@toma(34)
def _():
    niebla('#000000',0,0); cielo([(0,'#020406'),(1,'#020406')],'#000000',.0); j=Jefe(0,0,0,0); c=Cam(); D_=du(34); l=area((0,-1.6,1.5),(0,0,1.15),9,'#9fd8f0',.25)
    def f(t): j.pon(t,'despierto',cab=(0,0,0),mece=0.); l.data.energy=lp(11,4,sua(0,D_,t)); c.pon(lp((0,-1.75,1.12),(0,-1.45,1.14),t/D_),(0,0,lp(1.02,1.05,t/D_)),36,0,.004,t)
    return f
@toma(99)
def _():
    o=frente(); c=Cam(); [q.__setattr__('hide_render',True) for q in o.es.children_recursive]; area((-1.6,-1.2,1.9),(-.34,1.2,1.2),70,'#ffb765',.5); area((1.7,-2.2,2.0),(.4,0,1.25),80,'#ffc27a',.5)
    def f(t): o.fo(.4); o.b(.62); o.lc.data.energy=14; o.m.pon(t,'panico',cab=(-2,0,6),mira=(-.5,-.3),alza=.6); o.j.pon(.3,cab=(2,-2,0)); o.cel.location=(.0,-.95,.90); c.pon((.02,-2.42,1.34),(.05,.4,1.335),38,3,0,t)
    return f
TI[99]=dict(D=1.,W=[])
# ============================================================ dibujo
def corre(k,sal_,W,H,n,F):
    """dibuja los cuadros F; antes repasa los 6 anteriores para que el movimiento empate"""
    no=lambda i:f'{sal_}/{k:02d}_{i:03d}.jpg'; F=[i for i in F if not os.path.exists(no(i))]
    if not F: return
    t0=time.time(); nueva(); G.r=1.; G.PAL=TI[k]['W']; f=TOMAS[k](); ajusta(W,H,n); G.S.render.threads=int(os.environ.get('HILOS','1')); t1=time.time(); u=-1
    for i in F:
        for j in range(max(0,i-6) if u<0 else u+1,i) if (u<0 or i-u<9) else range(i-6,i): f(j/FPS)
        f(i/FPS); u=i
        for m_ in D.materials:
            if m_.name.startswith('Cara'): [setattr(n_.inputs['Specular IOR Level'],'default_value',.08) for n_ in m_.node_tree.nodes if n_.type=='BSDF_PRINCIPLED']
        G.S.render.filepath=no(i)+'.tmp.jpg'; bpy.ops.render.render(write_still=True); os.replace(no(i)+'.tmp.jpg',no(i))
    print(k,F[0],len(F),'armar %.1f por cuadro %.2f'%(t1-t0,(time.time()-t1)/len(F)),flush=True)
NF=lambda k:round(du(k)*FPS)
def lotes(noms,tam=12): return [(k,a,min(NF(k),a+tam)) for k in noms for a in range(0,NF(k),tam)]
if __name__=='__main__':
    import traceback
    a=sys.argv; noms=sum([list(range(int(q.split('-')[0]),int(q.split('-')[-1])+1)) for q in a[1].split(',')],[]); os.makedirs(a[2],exist_ok=True); W,H,n=map(int,a[3:6]); z=a[6] if len(a)>6 else '1'
    if z.startswith('lote:'): i,m=map(int,z[5:].split('/')); L=[(k,range(x,y)) for k,x,y in lotes(noms)[i::m]]
    else: L=[(k,[int(NF(k)*float(x)) for x in z.split(',')] if '.' in z else range(0,NF(k),int(z))) for k in noms]
    if os.environ.get('P'): i,m=map(int,os.environ['P'].split('/')); L=L[i::m]
    for k,F in L:
        try: corre(k,a[2],W,H,n,F)
        except Exception: print('FALLA',k); traceback.print_exc(limit=-3)
