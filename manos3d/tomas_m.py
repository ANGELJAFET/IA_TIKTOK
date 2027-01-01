"""Las 51 tomas de Las manos. tomas_m.py tomas carpeta ancho alto muestras paso|fracciones|lote:i/n
Narradas: NN_iii.jpg (sirven a los dos idiomas). Con diálogo: NNe_iii.jpg y NNs_iii.jpg"""
from mundo_m import *
from tomas_base import paso,polvo,negro_
import json
from shapely.geometry import Point,LineString,Polygon
from shapely.ops import unary_union as un
TIE=json.load(open(AQ+'/tiempos_m.json')); DIA={16,21,33,34,35,39,40,48,49,50,51}; G.L='en'
du=lambda n:TIE[G.L if n in DIA else 'x'][str(n)]['D']
AB=(1,1); MU=('#ff8fb4','#fffaf2')
EX['silba']=dict(EX['reojo'],mw=.026,mh=.030,mc=.0,ls=.18,pu=.9,sud=0,mx=0,my=0)
EX['furia2']=dict(EX['decidido'],mw=.10,mh=.05,mc=-.5,le=1)
EX['gozo']=dict(EX['feliz'],mw=.115,mh=.060,ls=0)
EX['come']=dict(EX['feliz'],mw=.07,mh=.05); EX['sopla']=dict(EX['galan'],mw=.03,mh=.03,mc=0)
EX['ojon']=dict(EX['asombro'],ex=1.24,ey=1.55,pu=.42)
def q_(f,x,y,z=0,g=0,e='asombro',a='lados',b='lados',s=1.,se=0.,**k): v=Actor(f,None,(x,y,z),(0,0,g),s,se=se); v.pon(1.,e,a,b,**k); v.x,v.y,v.z=x,y,z; return v
GP=[(-2.0,2.2,14,'panico'),(2.1,2.4,-14,'asombro'),(-1.2,3.6,6,'asombro'),(1.45,3.9,-6,'panico'),(-2.7,4.0,10,'helado'),(2.8,4.4,-10,'asombro'),(.3,5.2,0,'asombro')]
def grupo(L=GP,a='lados',b='lados',e=None,i0=0,**k): return [q_(vec(i+i0,(i*2+(i>2))%2 if 0 else i%2),x,y,0,g,e or ex,a,b,**k) for i,(x,y,g,ex) in enumerate(L)]
def salta(V_,t,h=.10,v=2.2):
    for i,q in enumerate(V_): q.v.location[2]=q.z+h*abs(math.sin(t*v*math.pi+i*1.3))
def gotas(n,c,sem=4,r=(.02,.05),cs=MU):
    g=np.random.default_rng(sem); o=[bola((0,0,-9),g.uniform(*r),mat(cs[i%len(cs)],amb=.24),None,.006,n=10) for i in range(n)]; ve=[V((g.uniform(-1.6,1.6),g.uniform(-1.4,.2),g.uniform(.6,3.2))) for _ in o]
    def f(q,c=c):
        for a,v in zip(o,ve): p=V(c)+v*q-V((0,0,4.2*q*q)); a.location=p if q>0 and p.z>.02 else (0,0,-9)
    return f

def correr(m,t,y,x=0.,e='panico',v=2.9,al=1.,a='flota',b='flota',se=0.,**k):
    kw,h=paso(t+se,v,al); q=math.sin((t+se)*v*tau); m.en((x,y,h),(0,3*q,4*q)); kw.update(k); m.pon(t,e,a,b,inc=kw.pop('inc',12),cab=kw.pop('cab',(-4,0,-3*q)),abre=kw.pop('abre',AB),**kw); return m
def con_cono(m,rot=(-3,7,0),dz=0.): cono(m.K,(0,.01,.235+dz),rot,1.28)
PAT=dict(a=(.40,-.12,.84),b=(.40,-.12,.80))
def cargando(m,t,e='panico',**k):
    k.setdefault('pies',((-.26,-.06,0),(.26,.10,0))); k.setdefault('rod',((-.25,-.22,.40),(.25,-.10,.40))); k.setdefault('mira',(0,.1)); k.setdefault('cab',(-6,0,-3)); m.pon(t,e,PAT['a'],PAT['b'],abre=AB,dedos=((-.15,-.1,1),(.15,-.1,1)),palma=((.3,-.2,.9),(-.3,-.2,.9)),H=.74,C=1.18,**k)
# ============================================================ 1 a 10: el mundo
@toma(1)
def _():
    pueblo('dia'); lu((0,-.3,0),z=1.4); c=Cam(); D_=du(1); g=grupo([(-1.35,1.5,12,'panico'),(1.4,1.7,-12,'helado'),(-2.3,2.7,10,'asombro'),(2.3,2.9,-10,'panico'),(-.7,3.6,4,'helado'),(.8,3.9,-4,'asombro')]); m=Actor(senor(False),se=.3)
    def f(t):
        h=abs(math.sin(t*5.2*math.pi/1.1)); m.en((0,-.1,.05*h)); m.pon(t,'gozo',(.05+.20*h,-.42,.30),(.05+.20*h,-.42,.30),dedos=((.15,-.25,1),(-.15,-.25,1)),palma=((1,0,0),(-1,0,0)),cab=(-4,0,6*math.sin(t*9)))
        k=sua(.1,D_,t)
        for i,q in enumerate(g): q.v.location[1]=q.y+.9*k; q.v.location[0]=q.x*(1+.18*k)
        c.pon(lp((.55,-3.9,1.25),(.05,-2.15,1.48),k),lp((0,0,1.25),(0,0,1.44),k),27,lp(-5,0,k),.03*(h<.15),t)
    return f
@toma(2)
def _():
    pueblo('dia',barras=True); lu((0,-.3,0),z=1.4); c=Cam(); D_=du(2); grupo([(-1.7,2.4,12,'panico'),(1.8,2.6,-12,'helado'),(-2.6,3.6,10,'panico'),(2.7,3.8,-10,'panico'),(.1,4.8,0,'helado')],'arriba','arriba'); m=Actor(senor(False,zap='#f6f4ee'),se=.3); M=Mano(1.25); ZP=mat('#2c2430',ru=.5,amb=.12); [(bola((s*.13,-.10,.06),(.085,.145,.07),ZP,None,.013,n=20)) for s in(-1,1)]; p=polvareda(12,(0,-.05,0),.5,4,'#cfe0b8',(.05,.12)); T0=.26
    def f(t):
        k=max(0,t-T0); z=1.15+ (3.4*(1-sal(0,T0,t)) if k<=0 else 3.0*k+9*k*k); M.pon('abre' if t<T0*.7 else 'pinza',(.60,.95,z-.10),(0,0,0)); zm=0 if k<=0 else z-1.15
        m.en((.0,-.1,zm),(0,8*math.sin(t*16)*(k>0),0)); m.pon(t,[(0,'gozo'),(.14,'ojon'),(T0,'panico')],'lados' if t<.1 else 'flota','lados' if t<.1 else 'flota',abre=AB,pies=((-.22,-.10+.16*math.sin(t*30),.16),(.22,-.10-.16*math.sin(t*30),.16)) if k>0 else None,mira=(0,1.1 if t<T0 else -.3)); polvo(p,k,.5)
        zc=min(7,zm); c.pon((.15,-4.9,.85+.15*zc),(.1,0,1.55+.80*zc),27,-3,.10*(0<k<.15),t)
    return f
@toma(3)
def _():
    pueblo('dia'); lu((0,-1.4,0),z=1.6,f=1.1); c=Cam(); D_=du(3); g=grupo([(-.75,-.6,8,'serio'),(.8,-.2,-8,'calma'),(-1.7,1.4,10,'calma'),(.0,1.9,0,'serio'),(1.8,1.7,-10,'calma'),(-2.6,3.6,10,'serio'),(-.8,4.3,4,'calma'),(1.1,4.5,-4,'calma'),(2.7,4.0,-10,'serio'),(0,7,0,'calma'),(-2.2,7.4,0,'calma'),(2.2,7.6,0,'serio')]); m=q_(abuela,.02,-1.75,0,0,'calma',s=.93)
    def f(t):
        for i,q in enumerate([m]+g): a=math.sin(t*6.5+i*1.1); q.v.rotation_euler[1]=R(5*a); q.v.location[2]=.05*abs(a)
        k=sal(0,D_,t); c.pon(lp((.1,-3.6,1.15),(.0,-5.4,3.3),k),lp((0,0,1.25),(0,2.,.75),k),27,lp(4,0,k),0,t)
    return f
def bolsita(p,c,i,s=1.):
    q=vac(p,c,(0,0,0),s); mm=mat(('#d9a566','#f4f1ea','#d9502f')[i%3],ru=.8,amb=.16); [tubo([(x*.3,0,.36),(x,0,.06)],.008,mm,q,.004,n=6) for x in(-.09,.09)]; caja((0,0,-.10),(.27,.17,.34),mm,q,.02,.010)
    if i%3==0: tubo([(-.03,0,.0),(.02,0,.26)],.040,mat('#e8b45e','#c98a3a',9,amb=.2),q,.008,n=10)
    elif i%3==1: [tubo([(x,0,.02),(x*1.6,0,.22)],[.022,.03],mat('#5fb04a',amb=.2),q,.007,n=8) for x in(-.05,.0,.05)]
    else: [bola((x,0,.09),.05,mat(c_,amb=.2),q,.007,n=12) for x,c_ in((-.06,'#f2b632'),(.05,'#e0463c'))]
    return q
@toma(4)
def _():
    pueblo('dia'); l=lu((0,-.3,0),z=1.3); c=Cam(); D_=du(4); m=Actor(vec(4,1),se=.2); g=grupo([(-2.3,4.6,10,'calma'),(2.4,5.2,-10,'calma')])
    def f(t):
        y=1.4-1.25*t; l.location=(0,y,0); correr(m,t,y,0,[(0,'esfuerzo'),(.9,'decidido')],1.5,.5,'lados','lados',inc=4,cab=(4*math.sin(t*9),0,0)); b=vac(m.K,(0,-.30,-.135)); s=7*math.sin(t*9.5)
        for i in range(6): x=(i-2.5)*.235; z=-.44-.13*(i%2)-.05*abs(i-2.5); v=vac(b,(0,0,0),(s*.6,0,0)); tubo([(0,0,0),(x,-.05,z+.34)],.007,mat('#8a6a4a',amb=.15),v,.003,n=6); bolsita(v,(x,-.05,z),i,.92)
        c.pon((.45,y-2.9,1.10),(.02,y,1.26),27,-2+4*t/D_,.02,t)
    return f
@toma(5)
def _():
    pueblo('dia'); lu((0,-.2,0),z=1.6); c=Cam(); D_=du(5); m=Actor(policia,se=.3); A=vac(None); carro(A,'#e0463c',rojo=False); B=vac(None); carro(B,'#f2b632',rojo=False); T1=D_*.46
    EX['ceja1']=UP=dict(EX['serio'],ci=.085,ce=.085,ex=1.05,ey=1.1,ls=.1); EX['ceja2']=DN=dict(EX['serio'],ci=-.085,ce=.02,ls=.45)
    def f(t):
        e=mez(DN,UP,sal(.06,.18,t)*(1-sal(T1,T1+.12,t))); m.pon(t,e,'lados','lados',cab=(-3+6*(t>T1),0,0),mira=(-1.1 if t<T1 else 1.1,0)); A.location=(lp(-4.5,5.5,sua(.12,T1+.25,t)),2.5,0); A.rotation_euler=(0,0,R(90)); k=sal(T1-.25,T1+.16,t); B.location=(lp(5.5,2.05,k),3.9,0); B.rotation_euler=(R(5*reb(T1+.14,t,8,6)),0,R(-90)); c.pon(lp((.12,-2.3,1.62),(.0,-1.55,1.70),sua(0,D_,t)),(0,0,1.68),27,0,.03*(T1<t<T1+.15),t)
    return f
def pie(p,c,rot=(0,0,0),piel='#e3a97c',ropa='#26232e',s=1.,w=.014,abre=0.):
    """pie descalzo con los dedos hacia -Y"""
    q=vac(p,c,rot,s); m=mat(piel,ru=.55,amb=.14); u=mat('#f7d5bd',ru=.3,amb=.22); bola((0,.0,.16),(.19,.42,.14),m,q,w,n=24); bola((0,.36,.18),(.16,.18,.18),m,q,w,n=20); tubo([(0,.38,.24),(0,.44,.75)],[.13,.14],m,q,w,n=18); tubo([(0,.43,.62),(0,.50,1.5)],[.22,.26],mat(ropa,ru=.8,amb=.14),q,w,n=20)
    for i,(x,r,y) in enumerate(((-.135,.075,-.42),(-.035,.052,-.44),(.040,.047,-.41),(.105,.042,-.37),(.160,.037,-.31))): x+=-abre*(i==0)*.05; bola((x,y,.16),(r,r*1.25,r),m,q,w*.8,n=16); bola((x,y-r*.95,.18+r*.35),(r*.55,r*.35,r*.45),u,q,w*.3,n=10)
    return q
def anillo(p,c,rot=(90,0,0),s=1.):
    q=vac(p,c,rot,s); A_=mat('#ffd24a',ru=.12,brillo=1.,amb=.25,cap=.6); tubo([(.088*math.cos(a),.088*math.sin(a),0) for a in np.linspace(0,tau,29)],.018,A_,q,.006,n=10,sua=False); bola((0,.125,0),(.050,.050,.050),mat('#bff1ff',ru=.05,brillo=1.,amb=.45,cap=.8),q,.006,n=8); return q
@toma(6)
def _():
    pueblo('dia',barras=False); arco(3.4); lu((0,-.5,0),z=.5,f=.55); c=Cam(); D_=du(6); N_=pie(None,(.34,0,.02),(0,0,-8),'#d99a6c','#fffaf4'); H=vac(None); pie(H,(0,0,0),(0,0,0),'#f0c096','#26232e'); an=vac(None); anillo(an,(0,0,0)); ha=halo(None,10,.03,.42); [bola((x,-.2+.7*i,.03),(.10,.10,.03),mat('#ff9fc0',amb=.25),None,.006,n=10) for i,x in enumerate((-.9,1.0,-.7,.9))]
    def f(t):
        k=sua(.15,D_*.62,t); H.location=lp((-.62,-.55,.28),(-.24,-.30,.20),k); H.rotation_euler=(R(-22+6*math.sin(t*11)*(1-k)),0,R(-46)); de=V((.34-.20,-.50,.18)); bpy.context.view_layer.update(); su=H.matrix_world@V((-.135,-.56,.17)); an.location=lp(su,de,sua(D_*.40,D_*.66,t)); an.rotation_euler=(0,0,R(lp(-46,-8,k))); q=t-D_*.68; ha.location=de+V((0,-.06,.14)); ha.rotation_euler[1]=t*1.5; ha.scale=(max(0,1-abs(q-.15)/.25),)*3 if q>-.1 else (0,0,0)
        c.pon(lp((.15,-2.6,.75),(.10,-1.75,.52),sua(0,D_,t)),(.05,-.1,.34),27,4-5*t/D_,0,t)
    return f
@toma(7)
def _():
    pueblo('dia',barras=True,casas=False); casita(vac(None,(0,1.3,0)),'#f2d27a','#a4583f'); casita(vac(None,(6.,1.6,0)),'#8cc3dc','#4b6b93'); casita(vac(None,(-6.,1.6,0)),'#e58a7a','#7a4a52'); lu((0,-.3,0),z=1.4); c=Cam(); D_=du(7); m=Actor(lambda p,e='decidido',**k:mama(p,e,con=False,**k),se=.3)
    def f(t): h=abs(math.sin(t*9)); m.en((-.10,.25,0),(0,0,3*math.sin(t*7))); m.pon(t,[(0,'decidido'),(D_*.42,'furia2')],'cintura','cintura',inc=10*sua(0,.25,t),cab=(-10+5*h,0,12),H=.80+.02*h); megafono(m,(.90,-.34,.26),1.0+.08*h); tubo([(.285*math.cos(a),-.02+.28*math.sin(a),-.10) for a in np.linspace(R(-62),R(242),24)],.012,mat('#2c2430',amb=.12),m.K,.004,n=6,sua=False); k=sal(0,D_,t); c.pon(*((lp((.5,-3.6,1.15),(.30,-3.1,1.2),k),(0.05,0,1.40),27,lp(5,2,k)) if t<D_*.44 else (lp((.35,-2.0,1.40),(.16,-1.75,1.48),k),(.10,0,1.52),27,lp(-7,-3,k))),.045*h,t)
    return f
@toma(8)
def _():
    pueblo('dia',barras=False); c=Cam(); D_=du(8); barra(1.5,5.6,ropa_=[(-3.6,'camisa','#ffd35a'),(3.5,'pan','#3f8fc9')],figs=[(0,'#d8362f')],fs=2.0,w=.035); barra(9,7.0,figs=[(-3.2,'#2f6fd0'),(3.4,'#2f6fd0')],fs=1.9); area((-2.5,-3.5,4),(0,1.5,5),260,'#fff2e0',2.5); g=grupo([(-1.1,.2,-4,'calma'),(1.2,.3,4,'serio')],cab=(-20,0,0))
    def f(t): k=sua(.0,D_*.92,t); c.pon(lp((.9,-3.6,.9),(-.15,-2.9,6.0),k),lp((0,1.2,1.1),(0,1.4,7.05),k),27,lp(5,-3,k),0,t)
    return f
@toma(9)
def _():
    pueblo('dia',barras=False); c=Cam(); D_=du(9); E=barra(2.2,4.6,ropa_=[(-2.3,'camisa','#ffd35a'),(2.3,'pan','#3f8fc9'),(3.6,'calz','#ffffff')],figs=[(0,'#2f6fd0')],fs=1.55,w=.03); barra(10,7.0,figs=[(-3.0,'#d8362f')],fs=1.9); lu((0,-.3,0),z=1.4); area((-2.5,-3.5,4),(0,2,4),220,'#fff2e0',2.5); A=[Actor(vec(i,i%2),None,(x,-.2,0),(0,0,-6*x),se=i*.3) for i,x in((0,-1.05),(1,1.05))]; T0=D_*.28
    def f(t): a=360*2*sua(T0,D_*.98,t); E.rotation_euler=(R(-a),0,0); d=sua(T0-.06,T0+.06,t); [q.pon(t,[(0,'calma'),(T0,'aprieta')],'lados','lados',H=.80-.22*d,C=1.24-.24*d,rod=((-.24,-.28,.34),(.24,-.28,.34)) if d>.3 else None,cab=(10*d,0,0)) for q in A]; c.pon((.2,-5.0,1.5),(0,0,2.75),27,0,.08*(T0<t<T0+.2),t)
    return f
@toma(10)
def _():
    pueblo('dia',barras=False); c=Cam(); D_=du(10); E=barra(4.,4.2,ropa_=[(-2.3,'camisa','#ffd35a'),(-.9,'calz','#ffffff'),(.6,'pan','#3f8fc9'),(2.1,'camisa','#ff8fb4')]); lu((0,-.3,0),z=1.4); A=[Actor(vec(i,i%2),None,(x,y,0),(0,0,-4*x),se=i*.3) for i,x,y in((2,-.92,.2),(3,-.02,-.15),(4,.90,.2))]; no=[vac(None) for _ in range(3)]; N_=mat('#17151d',ru=.4,amb=.1); [(bola((0,0,0),(.055,.03,.042),N_,v,.004,rot=(0,-20,0),n=12),tubo([(.048,0,.01),(.048,0,.20)],.011,N_,v,.003,n=6),tubo([(.048,0,.20),(.11,0,.13)],.014,N_,v,.003,n=6)) for v in no]
    def f(t):
        E.rotation_euler=(R(-220*t*math.exp(-t*.6)-0),0,0)
        for i,q in enumerate(A): q.pon(t,'silba','atras' if i==1 else 'lados','lados',mira=((-1.,1.)[i%2] if t<D_*.55 else (1.,-1.)[i%2],.7),cab=(-6,0,(-14,14,-10)[i]*(1 if t<D_*.55 else -1))); k=(t*1.3+i*.33)%1; no[i].location=(q.v.location.x+.28+.12*math.sin(k*8),-.35,1.72+.75*k); no[i].scale=(1.5*min(1,k*5)*(1-k),)*3
        c.pon((-.1,-3.6,1.5),(0,0,1.55),27,-2+4*t/D_,0,t)
    return f
# ============================================================ 11 a 24: la boda y el pastel
@toma(11)
def _():
    pueblo('dia'); arco(3.6); c=Cam(); D_=du(11); lu((-.3,1.2,0),z=1.4,f=.9); q_(novio,-.42,2.9,0,4,'feliz'); q_(novia,.42,2.9,0,-4,'sonrie'); grupo([(-1.9,2.6,20,'feliz'),(1.95,2.7,-20,'feliz'),(-2.5,4.0,14,'calma'),(2.5,4.1,-14,'feliz')]); mm=vac(None,(.95,-.55,0)); mesa(mm,'#f4efe2',1.1); pastel(mm,(0,0,.80),(0,0,0),.85); area((1.4,-3,3),(.9,-.5,1.6),90,'#fff2e0',2)
    def f(t): k=sua(-.1,D_,t); c.pon(lp((1.55,-2.7,2.25),(-.45,-1.7,1.5),k),lp((.95,-.4,1.65),(0,2.9,1.45),sua(D_*.2,D_*.9,t)),27,lp(7,-2,k),0,t)
    return f
@toma(12)
def _():
    pueblo('dia'); arco(4.6); c=Cam(); D_=du(12); l=lu((0,0,0),z=1.5); grupo([(-1.9,3.,16,'asombro'),(1.9,3.1,-16,'panico'),(.3,4.1,0,'asombro')]); m=Actor(mesero,se=.1); P=pastel(None,(0,0,0),(0,0,0),.80); T0=D_*.34; pi=caja((0,0,0),(.5,.3,.2),mat('#8f9097',amb=.15),None,.06,.014); pi.location=(-.35,-.35,.1)
    def f(t):
        k=sua(T0,D_,t); x=-.95+.9*min(t,T0)/T0*.75+.35*k; kw,h=paso(t,2.0,.6); m.en((x,0,h*.4*(k<=0)),(0,34*k,18)); 
        if k<=0: m.pon(t,[(0,'feliz')],'lados','lados',cab=(0,0,0),**kw)
        else: m.pon(t,[(0,'ojon'),(T0+.12,'panico')],'flota','flota',pies=((-.16,-.50*k,.35*k),(.16,.10,.0)),inc=-8*k,cab=(0,0,-14),mira=(.9,.8))
        q=max(0,t-T0); P.location=(x+.02+1.05*k+.25*q,-.05-.25*k,1.84+.55*q-.55*q*q); P.rotation_euler=(R(6*k),R(3*math.sin(t*15)*(k<=0)+30*k),R(20)); l.location=(x*.4,0,0); c.pon(lp((-.1,-4.2,1.3),(.35,-3.9,1.15),k),(lp(-.15,.20,k),0,1.72),27,-3,0,t)
    return f
@toma(13)
def _():
    pueblo('dia',barras=False); c=Cam(); D_=du(13); area((-1.,-2.5,4.),(0,0,1.),170,'#fff2e0',2.5); m=Actor(abuela,None,(0,0,0),(0,0,0),.95,se=.2); P=pastel(None,(0,0,0),(0,0,0),.95); so=lamina([(math.cos(a),math.sin(a)) for a in np.linspace(0,tau,41)[:-1]],negro_(.42),vac(None,(0,.1,.02),(-90,0,0)),.004,0); g=[q_(vec(i,i%2),x,y,0,0,'panico',cab=(-34,0,0),mira=(0,1)) for i,x,y in((0,-1.5,.6),(1,1.5,.7),(3,-.9,1.9),(5,1.1,2.0))]
    def f(t): k=(t/D_)**1.3; m.pon(t,[(0,'calma'),(D_*.30,'ojon'),(D_*.55,'panico')],'lados' if t<D_*.5 else 'flota','lados' if t<D_*.5 else 'flota',inc=-14,cab=(-38,0,0),mira=(0,1.)); z=lp(6.3,2.35,k); P.location=(.05,.12,z); P.rotation_euler=(R(18+22*k),R(-20+28*k),R(60*k)); so.scale=(.25+.75*k,1,.25+.75*k); so.parent.scale=(.3+.9*k,)*3; c.pon(lp((.35,-3.3,8.6),(.15,-3.1,5.0),k),lp((0,.1,2.2),(0,0,1.25),k),30,lp(-8,6,k),0,t)
    return f
def fiesta(): pueblo('dia'); arco(4.2); return [q_(vec(i+(i>3),(0,1,1,0,1,0)[i]),x,y,0,g,e,a,a) for i,(x,y,g,e,a) in enumerate([(-2.05,2.0,14,'panico','lados'),(2.1,2.2,-14,'asombro','lados'),(-1.35,3.3,6,'asombro','lados'),(1.45,3.5,-6,'panico','lados'),(-2.75,3.6,10,'helado','lados'),(2.8,3.9,-10,'asombro','lados')])]
@toma(14)
def _():
    fiesta(); lu((-.2,0,0),z=1.5); c=Cam(); D_=du(14); ab_=q_(abuela,.98,.30,0,-16,'panico','pecho','pecho',cab=(-10,0,0),mira=(-.3,.9),s=.93); m=Actor(persona,None,(-.28,0,0),(0,0,3)); P=pastel(None,(0,0,0),(0,0,0),.98); go=gotas(18,(-.25,-.1,2.1)); T0=.12
    def f(t):
        b=reb(T0,t,9,5); tr=.012*math.sin(t*60)*(t>T0); m.en((-.28+tr,0,0),(0,0,3)); cargando(m,t,[(0,'esfuerzo'),(T0+.12,'ojon'),(.5,'panico')],inc=0); P.location=(-.26+tr,-.10,1.89+(1.1*(1-t/T0) if t<T0 else -.05*b)); P.rotation_euler=(R(3),R(4+7*b+1.5*math.sin(t*23)),0); go(t-T0); a=R(lp(-118,-76,sal(0,D_,t))); c.pon((-.05+4.9*math.cos(a),.1+4.9*math.sin(a),1.05),(.05,.3,1.85),27,-3+5*t/D_,.08*(T0<t<T0+.15),t)
    return f
@toma(15)
def _():
    fiesta(); lu((-.2,0,0),z=1.6,f=.9); c=Cam(); D_=du(15); m=Actor(persona,None,(-.28,0,0),(0,0,3)); P=pastel(None,(-.26,-.10,1.89),(3,4,0),.98)
    def f(t): k=t/D_; cargando(m,t,[(0,'panico'),(D_*.35,'helado')],mira=(-1.2 if k<.45 else 1.2,.9),cab=(-4,0,(8 if k<.45 else -8))); m.v.location[0]=-.28+.006*math.sin(t*50); c.pon(lp((-.75,-1.75,1.55),(.12,-1.45,1.62),sua(D_*.25,D_*.75,t)),lp((-.60,0,1.56),(.02,0,1.58),sua(D_*.25,D_*.75,t)),27,lp(-5,4,k),0,t)
    return f
@toma(16)
def _():
    fiesta(); lu((.1,-.6,0),z=1.35); c=Cam(); D_=du(16); m=Actor(persona,None,(-.62,.75,0),(0,0,6)); cargando(m,1.,'helado',mira=(1.1,-.3)); P=pastel(None,(-.60,.65,1.89),(3,4,0),.98); w_=Actor(abuela,None,(.12,-.55,0),(0,0,-6),.95,se=.2)
    def f(t): h=abs(math.sin(t*8)); w_.pon(t,'decidido',(.34,-.34,.34+.14*h),(.34,-.34,.34+.14*(1-h)),habla=True,inc=8,cab=(4,0,5*math.sin(t*8)),mira=(-.6,.1)); c.pon(lp((.25,-3.1,1.35),(.16,-2.15,1.38),sal(0,.35,t)),(.02,-.4,1.43),27,lp(-7,-4,t/D_),.03*h,t)
    return f
@toma(17)
def _():
    pueblo('dia'); arco(4.2); lu((-.2,0,0),z=1.5); c=Cam(); D_=du(17); L=[(-1.9,1.2,12),(1.9,1.3,-12),(-1.4,2.9,6),(1.5,3.0,-6),(-2.8,2.9,8),(2.9,3.1,-8)]; A=[Actor(vec(i,i%2),None,(x,y,0),(0,0,g),se=i*.37) for i,(x,y,g) in enumerate(L)]; m=Actor(persona,se=.1); P=pastel(None,(0,0,0),(0,0,0),.90); s=D_*.55
    def f(t):
        for q in A: q.pon(t,[(0,'susto'),(s,'duda')],'lados','lados',cab=(-26 if t<s else 0,0,0),mira=(0,1.1) if t<s else (0,0))
        cargando(m,t,[(0,'susto'),(s,'alivio')],cab=(-22 if t<s else -2,0,0),mira=(0,1.1) if t<s else (0,-.2)); P.location=(.02,-.12,1.89-.03*sua(s,s+.2,t)); P.rotation_euler=(0,R(3*math.sin(t*5)),0); c.pon(lp((.7,-6.6,2.9),(.3,-6.0,2.5),t/D_),(0,.6,1.65),27,0,0,t)
    return f
@toma(18)
def _():
    pueblo('dia'); arco(4.2); lu((0,-.2,0),z=1.5); c=Cam(); D_=du(18); mm=vac(None,(1.75,2.2,0)); mesa(mm,'#f4efe2',1.1); pastel(mm,(0,0,.80),(0,0,0),.9); grupo([(-2.2,2.6,14,'helado'),(.6,3.2,0,'panico'),(-.9,3.4,4,'asombro')]); m=Actor(persona,None,(.50,-.1,0),(0,0,-8),se=.1); n_=Actor(lambda p,e='feliz',**k:novio(p,e,man=False,**k),None,(-.52,-.1,0),(0,0,8),se=.4); ha=halo(vac(None,(-.01,-.30,1.66)),12,.10,.34); T0=D_*.58
    def f(t):
        k=sua(T0-.20,T0,t); u=sua(T0-.45,T0-.18,t); b=reb(T0,t,9,6); n_.pon(t,[(0,'feliz'),(T0-.3,'gozo')],'lados',lp((.36,-.05,0),lp((.52,-.05,.60),(.47,-.34,.44),k),u),abre=(0,1),dedos=(None,(.05,-.1,1)),palma=(None,(.8,-.6,0)),cab=(0,0,8)); m.pon(t,[(0,'duda'),(T0-.25,'sonrie'),(T0+.15,'ojon')],lp((.36,-.05,0),lp((.52,-.05,.60),(.47,-.34,.44),k),u),'lados',abre=AB,dedos=((-.05,-.1,1),None),palma=((-.8,-.6,0),None),cab=(0,0,-8)); q=t-T0; ha.scale=(max(0,1.25-abs(q-.10)*5),)*3 if q>-.02 else (0,0,0); ha.rotation_euler[1]=t; c.pon(lp((-.3,-3.5,1.3),(.0,-2.75,1.52),sua(0,T0,t)),(0,0,1.50),27,lp(-3,2,t/D_),.10*(0<q<.12),t)
    return f
MAN=un([Polygon([(-1.,-2.6),(1.,-2.6),(1.05,.2),(-1.05,.2)]).buffer(.25)]+[LineString([(x*.85,0),(x*1.35,y)]).buffer(r) for x,y,r in((-.95,2.0,.27),(-.33,2.5,.29),(.33,2.4,.28),(.95,1.85,.24))]+[LineString([(-.9,-1.6),(-2.3,-.3)]).buffer(.30),LineString([(0,-2.6),(.3,-9)]).buffer(.95)]).buffer(.02)
@toma(19)
def _():
    pueblo('dia',barras=False); arco(4.2); c=Cam(); D_=du(19); area((0,-3,6),(0,1,1),200,'#fff2e0',3); L=[(-1.9,.9),(1.9,1.0),(-1.0,2.6),(1.3,2.8),(-2.5,2.9),(-2.2,-.8),(2.1,-.7)]; A=[Actor(vec(i,i%2),None,(x,y,0),(0,0,-4*x),se=i*.3) for i,(x,y) in enumerate(L)]; m=Actor(persona,None,(.42,-.1,0),se=.1); n_=Actor(lambda p,e='feliz',**k:novio(p,e,man=False,**k),None,(-.42,-.1,0),se=.4); mm=vac(None,(1.4,-1.5,0)); mesa(mm,'#f4efe2',1.1); pastel(mm,(0,0,.80),(0,0,0),.9); so=lamina(list(MAN.exterior.coords)[:-1],negro_(.50),vac(None,(0,0,2.35),(-90,0,0)),.004,0); so.visible_shadow=False
    def f(t):
        for q in A: q.pon(t,[(0,'asombro'),(D_*.4,'panico')],'lados','lados',cab=(-30,0,0),mira=(0,1.1))
        m.pon(t,[(0,'feliz'),(D_*.45,'ojon')],'lados','lados',abre=AB,cab=(-30*sua(.2,.4,t),0,0),mira=(0,1.1)); n_.pon(t,'feliz','arriba','arriba',abre=AB,cab=(-10,0,0)); k=sua(0,D_*.9,t); so.parent.location=lp((-3.2,8.5,2.35),(-.15,.3,2.35),k); so.parent.scale=(.92,)*3; so.parent.rotation_euler=(R(-90),0,R(200)); c.pon((.15,-4.6,7.2),(0,.6,.9),27,0,.02,t)
    return f
@toma(20)
def _():
    pueblo('dia'); arco(4.2); lu((0,-.2,0),z=1.5); c=Cam(); D_=du(20); grupo([(-2.2,2.6,14,'helado'),(1.9,2.6,-12,'panico'),(-.9,3.4,4,'helado'),(.9,3.6,-4,'helado')],cab=(-20,0,0),mira=(0,1)); m=Actor(persona,None,(.50,-.1,0),(0,0,-8),se=.1); co=vac(None); corbatin(co,1.5,'#17151d'); ZP=mat('#17151d',ru=.3,amb=.1); [bola((-.52+s*.12,-.14,.06),(.085,.145,.07),ZP,None,.013,n=20) for s in(-1,1)]
    def f(t): k=t/D_; z=2.5-1.55*k; co.location=(-.52+.14*math.sin(t*6),-.3,z); co.rotation_euler=(R(20*math.sin(t*9)),R(70*math.sin(t*6)),R(260*t)); m.pon(t,[(0,'ojon'),(D_*.5,'helado')],(.52,-.05,.52),'lados',abre=AB,dedos=((-.05,-.1,1),None),palma=((-.8,-.6,0),None),mira=(-1.2,1.-1.7*k),cab=(-8+12*k,0,-16)); c.pon((-.02,-3.3,1.42),(-.02,0,1.46),27,0,0,t)
    return f
@toma(21)
def _():
    pueblo('dia'); arco(3.2); lu((0,-.3,0),z=1.5); c=Cam(); D_=du(21); grupo([(-1.5,1.6,14,'decidido'),(1.5,1.7,-14,'decidido'),(-2.3,2.5,10,'furia2'),(2.3,2.6,-10,'decidido')]); m=Actor(novia,se=.2)
    def f(t): k=sal(.02,.22,t)+.10*reb(.2,t,8,4); m.pon(t,'furia2','cintura','cintura',habla=True,pies=((-.10,.05,0),lp((.10,0,0),(.20,-.98,.66),k)),rod=((-.10,-.02,.42),lp((.12,-.06,.42),(.20,-.48,.72),k)),inc=-10*k,cab=(8,0,4*math.sin(t*13)),mira=(0,0)); c.pon(lp((.55,-3.9,.55),(.36,-3.15,.62),sal(0,D_,t)),(.05,0,1.22),27,-10,.05,t)
    return f
def turba(n=7,y0=2.2,i0=0): 
    P=[(-.9,0),(1.0,.3),(-1.8,.9),(1.9,1.1),(.1,1.5),(-1.0,2.3),(1.2,2.5),(-2.3,2.8),(2.4,3.0)][:n]; return [Actor(vec(i+i0,i%2),se=i*.13) for i in range(n)],P
def tur(A,P,t,y,y0=2.2,e='furia2',**k):
    for i,(q,(x,dy)) in enumerate(zip(A,P)):
        s=math.sin(t*2.7*tau+i*1.7); k2=dict(k); a=(.52+.06*s,.05,.45+.30*s); b=(.52-.06*s,.05,.45-.30*s); correr(q,t,y+y0+dy,x,e if i%3 else 'grito',2.7,1.,a,b,se=i*.13,dedos=((-.8,.5,.2),(.8,.5,.2)),**k2)
@toma(22)
def _():
    pueblo('dia',far=True); c=Cam(); D_=du(22); m=Actor(persona,se=.1); l=lu((0,0,0),z=1.3,f=1.1); A,P=turba(8); p=polvareda(20,(0,0,0),1.8,8,'#cfe0b8',(.08,.22)); nv=Actor(novia,se=.5)
    def f(t): y=3-4.6*t; l.location=(0,y,0); correr(m,t,y,0,[(0,'panico'),(1.,'grito')]); tur(A,P,t,y,2.0-.25*t); correr(nv,t,y+1.7-.3*t,-.75 if 0 else .95,'furia2',2.7,1.,'flota','flota',se=.4) if 0 else None; p.location=(0,y+1.5,0); c.pon((.10,y-3.4,.72),(.02,y,1.42),26,3*math.sin(t*4),.05,t)
    return f
@toma(23)
def _():
    pueblo('dia',far=True); c=Cam(); D_=du(23); l=lu((0,0,0),z=1.4,f=1.1); m=Actor(persona,se=.1); B=[Actor(vec(0,1),se=.1),Actor(vec(3,0),se=.3)]; Ma=Actor(lambda p,e='ojon',**k:mama(p,e,con=False,**k),se=.2); TT=[D_*.16,D_*.40,D_*.66]; ha=halo(vac(None),10,.05,.45); A,P=turba(5,i0=1); co=vac(None); cono(co,(0,0,0),(0,0,0),1.28)
    def f(t):
        y=2-3.4*t; l.location=(0,y,0); im=sum(reb(x,t,7,7)*s for x,s in zip(TT,(1,-1,.6))); tur(A,P,t,y,2.6,'decidido'); ca=(0,0,0)
        for i,(q,s) in enumerate(zip(B,(-1,1))):
            d=abs(t-TT[i]); x=s*(.60+min(1.9,d*6.)); q.en((x,y-.05,.05),(0,-s*26*max(0,1-d*5),-s*50)); kw,_h=paso(t,2.7,.7); q.pon(t,'aprieta','atras','atras',inc=18,**kw)
        correr(m,t,y,.13*im,[(0,'panico'),(TT[0],'aprieta'),(TT[0]+.14,'panico'),(TT[1],'aprieta'),(TT[1]+.14,'panico'),(TT[2],'aprieta'),(TT[2]+.16,'ojon')],cab=(0,0,26*im)); m.v.rotation_euler[1]=R(16*im)
        k=min(1,max(0,(t-TT[2]+.28)/.28)); Ma.en((1.15+1.5*max(0,t-TT[2]),y-.55-.2*(1-k)+2.4*max(0,t-TT[2]),0 if t>0 else 0),(0,8,-30)); Ma.pon(t,'ojon','flota','flota',cab=(0,0,10)) if t>TT[2]-.30 else Ma.en((0,0,-20))
        bpy.context.view_layer.update()
        if k>=1: con_cono(m,(-3,7-22*reb(TT[2],t,7,5),0)); co.location=(0,0,-9)
        elif t>TT[2]-.28: h=m.K.matrix_world@V((0,.01,.235)); co.location=lp(V((1.0,y-.6,1.75)),h,k)+V((0,0,.75*4*k*(1-k))); co.rotation_euler=(0,R(-360*(1-k)),0)
        else: co.location=(0,0,-9)
        j=min(range(3),key=lambda a:abs(t-TT[a])); q=t-TT[j]; ha.parent.location=((-.36,.36,.05)[j],y-.45,(1.72,1.72,2.05)[j]); ha.scale=(max(0,1-abs(q-.05)*8),)*3
        c.pon((.05,y-3.05,1.35),(.03,y,1.62),27,2,.10*(0<q<.10)+.02,t)
    return f
@toma(24)
def _():
    pueblo('ocaso',far=True); c=Cam(); D_=du(24); l=lu((0,0,0),'ocaso',1.4,1.1); area((0,-2,6),(0,4,1.5),300,'#ffd9b0',3); m=Actor(persona,se=.1); A,P=turba(6); so=lamina(list(MAN.exterior.coords)[:-1],negro_(.46),vac(None,(0,0,.05),(-90,0,0)),.004,0); so.visible_shadow=False; T0=D_*.34
    def f(t):
        k=max(0,t-T0); y=-.6*min(t,T0); l.location=(0,y,0)
        for i,(q,(x,dy)) in enumerate(zip(A,P)):
            gi=sua(0,.22,k-.03*i); yy=y+2.0+dy*.8+(0 if k<=0 else 6.5*max(0,k-.15)); kw,h=paso(t+i*.13,2.8,1. if k>.2 or k<=0 else .2); q.en((x,yy,h),(0,0,180*gi)); q.pon(t,[(0,'furia2'),(T0,'ojon')],'flota','flota',inc=12*(k<=0 or k>.2),**kw)
        m.en((0,y,0)); m.pon(t,[(0,'esfuerzo'),(T0+.12,'duda'),(T0+.6,'helado')],'flota' if t<T0 else 'lados','flota' if t<T0 else 'lados',abre=AB,mira=(0,0) if t<T0+.15 else (1.2,.2) if t<T0+.55 else (0,.9),cab=(0,0,0 if t<T0+.15 else 22*(1-sua(T0+.5,T0+.65,t))),**(paso(t,2.8,.9)[0] if t<T0 else {})); con_cono(m)
        so.parent.location=lp((0,13,.06),(0,2.6,.06),sua(T0+.1,D_,t)); so.parent.rotation_euler=(R(-90),0,R(180)); so.parent.scale=(1.5,)*3; c.pon(lp((0,-3.5,1.15),(0,-3.0,1.25),t/D_),(0,0,1.62),27,lp(0,-5,sua(T0,D_,t)),.04*(t>D_*.75),t)
    return f
# ============================================================ 25 a 36: la otra cosa
DEDOS['dedo']=[((-.58,-.05,2.62),(-.62,-.30,1.45),(-.55,-.52,.25),.235),((-.16,-.02,2.52),(-.08,-.80,2.50),(-.08,-.70,1.78),.245)]+DEDOS['corre'][2:]
def mezd(a,b,k): return [tuple(lp(V(x),V(y),k) for x,y in zip(p[:3],q[:3]))+(p[3],) for p,q in zip(DEDOS[a] if isinstance(a,str) else a,DEDOS[b] if isinstance(b,str) else b)]
def megafono(m,u=(.62,-.62,.30),s=1.,b=(0,-.275,-.10)):
    u=V(u).normalized(); v=vac(m.K,tuple(V(b)+u*.475*s),s=s); v.rotation_mode='QUATERNION'; v.rotation_quaternion=(-u).to_track_quat('Z','Y'); cono(v); return v
def ocaso3(y=0.):
    L=[area((-2.6,-3.6+y,2.6),(0,y,1.2),190,'#ffd9b0',2.),area((3.2,1.5+y,3.2),(0,y,1.3),260,'#ff8a5a',1.6),area((-3,1.6+y,2.6),(0,y,1.3),200,'#a78bff',1.6),area((-.5,-1.0+y,6.5),(.5,5+y,3.0),330,'#ffdcc0',3.)]
    P=[V(o.location) for o in L]
    def f(dy):
        for o,p in zip(L,P): o.location=p+V((0,dy,0))
    return f
@toma(25)
def _():
    pueblo('ocaso',far=True); ocaso3(); c=Cam(); D_=du(25); M=Mano(1.25); m=Actor(persona,None,(-.95,0,0),(0,0,4),se=.1); T0=D_*.30; p=polvareda(20,(.1,3.2,.1),1.4,8,'#d8bfae',(.10,.28))
    def f(t):
        b=reb(T0,t,8,6); z=5.5*(1-t/T0)**1 if t<T0 else .16*abs(b); M.pon("corre",(1.28,4.0,z),(4*b,-5,2)); m.pon(t,[(0,'duda'),(T0,'ojon'),(T0+.2,'panico')],'lados','lados',abre=AB,cab=(-18*sua(T0-.1,T0+.1,t),0,-16),mira=(.9,.9)); m.v.location[2]=.14*max(0,b); con_cono(m,(-3,7,0),.10*max(0,b)); polvo(p,t-T0,.55,2.2); c.pon((-.25,-4.3,.42),(.15,0,lp(2.5,2.15,t/D_)),24,-6,.16*(T0<t<T0+.22),t)
    return f
@toma(26)
def _():
    pueblo('ocaso',far=True); mo=ocaso3(); c=Cam(); D_=du(26); M=Mano(1.18); m=Actor(persona,se=.1); p=[polvareda(9,(0,0,0),.7,8+i,'#d8bfae',(.08,.22)) for i in(0,1)]; fr=1.9
    def f(t):
        y=3-3.6*t; mo(y); M.pon(dedos_corre(t*fr),(1.64,y+4.2-.25*t,.22*abs(math.sin(t*fr*tau))),(2*math.sin(t*fr*tau*2),-5+3*math.sin(t*fr*tau),2)); correr(m,t,y,-.74,'panico',3.0,1.); con_cono(m,(-3+4*math.sin(t*19),7,0))
        for i in(0,1): q=((t*fr+.5*i)%1)/fr; p[i].location=(1.64+(-.9 if i==0 else .05),y+3.4+3.*q,.05); polvo(p[i],q+.01,.42,1.6)
        c.pon((.02,y-4.4,.66),(.18,y,2.0),27.5,-4+2*math.sin(t*5),.05,t)
    return f
@toma(27)
def _():
    lugar('ocaso',piso_=False,far=True,casas=False); pasto(); [casita(vac(None,(x,y,0)),*c_) for x,y,c_ in((-7.2,7,('#e58a7a','#7a4a52')),(7.2,7,('#8cc3dc','#4b6b93')),(-7.4,15,('#f2d27a','#a4583f')),(7.4,15,('#a9d3a2','#56705a')))]; q_=vac(None,(0,7.5,0)); _,ca=iglesia(q_); mo=ocaso3(-2.); area((0,-3,5),(0,7.5,6),700,'#ffdcc0',4.); c=Cam(); D_=du(27); M=Mano(1.45); m=Actor(persona,se=.1)
    def f(t):
        k=t/D_; y=-1.2-1.6*t; correr(m,t,y,-.35,'panico',3.0,1.); con_cono(m,(-3,7,0)); mo(y+1); a=sua(0,1,k); Y=lp(15.5,1.5,k); Z=lp(1.,3.8,k)+9.2*4*k*(1-k)*.82; M.pon(mezd(dedos_corre(.20),dedos_corre(.45,1.2),k),(.9,Y,Z),(lp(-25,18,k),0,4)); to=max(0,t-D_*.38); ca.rotation_euler=(0,R(34*math.sin(to*13)*math.exp(-to*1.5)),0)
        c.pon((.15,y-4.6,.75),(.05,y,lp(3.1,2.5,sua(.5,1,k))),22,lp(5,-4,k),.04,t)
    return f
def autobus(p,w=.03):
    q=vac(p); A_=mat('#ffc62e',ru=.3,amb=.14,cap=.5); N_=mat('#1b2438',ru=.15,amb=.12); caja((0,0,1.25),(4.6,1.7,1.9),A_,q,.16,w); [caja((-1.75+.88*i,-.86,1.62),(.70,.06,.62),N_,q,.05,w*.5) for i in range(5)]; caja((0,-.87,.92),(4.62,.05,.12),mat('#d8362f',amb=.16),q,0,0); caja((-2.31,0,1.55),(.06,1.4,.75),N_,q,.05,w*.5)
    for x in(-1.35,1.35):
        for y in(-.72,.72): tubo([(x,y-.14,.38),(x,y+.14,.38)],.38,mat('#17131d',amb=.08),q,w*.7,n=22); bola((x,y-.16,.38),(.17,.04,.17),mat('#c9cfd8',ru=.3,amb=.2),q,0,n=14)
    return q
@toma(28)
def _():
    pueblo('ocaso',far=True); mo=ocaso3(); c=Cam(); D_=du(28); M=Mano(1.15); B=autobus(None); m=Actor(persona,se=.1); T0=D_*.38; ha=halo(vac(None,(-.2,2.6,1.5)),12,.2,1.5); gr=q_(vec(1,0),-1.75,.9,0,14,'panico','arriba','arriba')
    def f(t):
        k=sal(T0-.07,T0+.03,t); q=max(0,t-T0); M.pon(mezd('pinza','abre',k),(-1.75,4.0,.25+.1*math.sin(t*9)),(0,-8+16*k,8)); B.location=(1.05+6.5*q,3.7+1.0*q,7.5*q-3.2*q*q); B.rotation_euler=(R(-70*q),R(-210*q),R(8+80*q)); e=t-T0; ha.scale=(max(0,1.2-abs(e-.06)*7),)*3 if e>-.02 else (0,0,0)
        y=.4-.9*t; correr(m,t,y,.62,[(0,'panico'),(T0,'ojon')],3.,1.,mira=(-.5,.6)); con_cono(m); mo(y); c.pon((.2,-4.6,.85),(.25,0,lp(1.75,2.1,k)),24,lp(4,-5,k),.14*(0<e<.2)+.03,t)
    return f
def poste(r=.045,h=12,y=-.36,w=.012): tubo([(0,y,0),(0,y,h/2),(0,y,h)],r,mat('#9aa3b2',ru=.25,brillo=.8,amb=.16,cap=.4),None,w,n=16,sua=False); [tubo([(0,y,z-.03),(0,y,z+.03)],r*1.6,mat('#5d6675',ru=.3,amb=.14),None,w,n=16,sua=False) for z in range(1,int(h),2)]
EX['muerde']=dict(EX['esfuerzo'],mw=.125,mh=.062,dt=1.); EX['muerde2']=dict(EX['muerde'],ex=1.25,ey=1.45,pu=.42)
def gente2(i,x,y,z=0,g=0,e='asombro',a='lados',b='lados',s=1.,**k): return q_(vec(i,i%2),x,y,z,g,e,a,b,s=s,**k)
def gusano(t,v=1.5): k=t*v; n=math.floor(k); f_=k-n; return (n+sua(.15,.75,f_))/v
@toma(29)
def _():
    pueblo('ocaso',far=True); ocaso3(); l=lu((0,-.2,0),'ocaso',1.3,1.1); c=Cam(); D_=du(29); poste(); M=Mano(1.1); m=Actor(persona,se=.1)
    def f(t):
        h=gusano(t,2.2); z=.9+1.7*h; s=math.sin(t*2.2*tau); M.pon(mezd('abre','pinza',.5+.5*math.sin(t*8)),(1.55,3.6,-1.2+1.1*t),(-10,-14,6)); m.en((0,.02,z),(0,6*s,0)); m.pon(t,[(0,'muerde'),(.5,'muerde')],'lados','lados',abre=AB,cab=(4,9*s,0),pies=((-.20,-.10-.10*s,.10+.12*s),(.20,-.10+.10*s,.10-.12*s)),rod=((-.30,-.2,.45),(.30,-.2,.45)),mira=(.4*s,-.8)); con_cono(m,(-3,7,0)); l.location=(0,0,z); c.pon((.55,-3.7,z+.45),(.05,0,z+1.0),25,-6+10*t/D_,.03,t)
    return f
@toma(30)
def _():
    pueblo('ocaso',far=True); ocaso3(3.); l=lu((0,-.3,4.),'ocaso',1.3,1.); area((.8,-2.6,5.9),(0,0,5.5),60,'#fff0dc',1.5); c=Cam(); D_=du(30); poste(); m=Actor(persona,se=.1); g=gotas(10,(0,-.38,5.45),7,(.008,.018),('#ffe27a','#ffffff'))
    def f(t): h=gusano(t,2.6); z=4.+.22*h*2; s=math.sin(t*2.6*tau); m.en((.006*math.sin(t*70),.02,z),(0,4*s,0)); m.pon(t,[(0,'muerde'),(D_*.5,'muerde2')],'lados','lados',abre=AB,cab=(2,7*s,0),pies=((-.2,-.1,.1),(.2,-.1,.2)),mira=(0,-.2 if t<D_*.5 else .1)); con_cono(m,(-3,7,0)); g((t*2.)%.5,V((0,-.40,z+1.42))); c.pon(lp((.25,-1.75,z+1.45),(.08,-1.25,z+1.46),sal(0,D_*.9,t)),(0,0,z+1.50),27,lp(6,-5,t/D_),.02,t)
    return f
YB,ZB=-1.,12.
def sentado(m,t,e,a=(.36,-.16,.02),b=(.36,-.16,.02),**k): k.setdefault('pies',((-.34,-.36,.10),(.34,-.34,.06))); k.setdefault('rod',((-.27,-.40,.72),(.27,-.40,.72))); k.setdefault('dedos',((0,-.4,-1),(0,-.4,-1))); m.pon(t,e,a,b,H=.86,C=1.30,**k); con_cono(m,(-3,-6,0)) if not k.get('nc') else 0
def en_barra(): barra(YB,ZB,40,[(-2.1,'calz','#ffffff'),(2.25,'camisa','#ffd35a')],.16,.022); return Actor(persona,None,(0,YB-.02,ZB-.62),(0,0,2),se=.1)
def cuarto(): niebla('#cfe6f5',.0015,.7); cielo([(0,'#ffe2b8'),(.35,'#f3b98a'),(1,'#b97a63')],'#ffe9d2',.85,1.,None,2.3,(1,1,2.6)); sol(2.6,'#fff0d2',(-.45,.75,-.8),2)
@toma(31)
def _():
    cuarto(); m=en_barra(); area((-2.5,-5.5,14.5),(0,YB,12.6),170,'#fff2e0',2.5); area((3,2,14.5),(0,YB,12.8),200,'#ffd0a0',1.5); c=Cam(); D_=du(31); s=D_*.35
    def f(t): k=sua(s,D_,t); sentado(m,t,[(0,'cansado'),(s,'asombro'),(s+.25,'ojon')],cab=(lp(14,-2,sal(s-.1,s+.1,t)),0,0),mira=(0,lp(-.6,-.05,sua(s,s+.2,t)))); c.pon(lp((.35,-4.4,13.1),(.0,-2.35,12.98),k),lp((0,YB,12.55),(0,YB,12.98),k),25,lp(-6,0,k),0,t)
    return f
@toma(32)
def _():
    futbolito(); B_=mat('#f8faf5',ru=.8,amb=.25); MA=mat('#a8623a','#8f4f2c',.35,ru=.45,amb=.14,est=(1,6,6),cap=.3); caja((0,-11.2,3.2),(38.8,2.4,7.0),MA,None,.3,.06); [tubo(P,.30,B_,None,.05,n=12,sua=False) for P in([(-4.1,-9.3,0),(-4.1,-9.3,4)],[(4.1,-9.3,0),(4.1,-9.3,4)],[(-4.1,-9.3,4),(4.1,-9.3,4)])]; [caja((x0,y0,.03),(a,b,.05),B_,None,0) for x0,y0,a,b in((0,0,14.4,.45),(-7,-5,.45,10),(7,-5,.45,10),(0,-9.6,32,.45))]; c=Cam(); D_=du(32)
    def f(t): k=min(2,int(3*t/D_)); u=(3*t/D_)-k; z=(17,30,53)[k]*(1+.10*u); y=(20,22,20)[k]; c.pon((0,y-.02*z,z),(0,y,0),25,(9,-7,0)[k],.25*(u<.18),t)
    return f
@toma(33)
def _():
    futbolito(); m=en_barra(); GI=gigantes(); [gente2(i,x,y,0,g,'asombro',(.5,-.1,.3),(.5,-.1,.3),s=1.25) for i,(x,y,g) in enumerate(((-2.6,15,8),(.4,15.2,-4),(2.6,17,-8)))]; area((-2.5,-5.5,14.5),(0,YB,12.6),170,'#fff2e0',2.5); c=Cam(); D_=du(33)
    def f(t):
        k=sal(.10,.55,t)
        for i,q in enumerate(GI): q.en(((-9.3,9.6)[i],61,-19-16*(1-reb_(t-.15-.12*i))),(0,0,(-6,6)[i])); q.pon(t,('asombro','sonrie')[i],cab=(13,0,(-4,4)[i]),mira=((.25,-.5),(-.2,-.5))[i],**{k_:v for k_,v in GA.items() if k_!='br'},a=GA['br'][1][0] and (.38,-.20,.10),b=(.38,-.20,.10))
        h=abs(math.sin(t*9)); sentado(m,t,'panico',(.50,-.26,.40+.25*h),(.50,-.26,.62-.2*h),abre=AB,dedos=((-.4,-.2,1),(.4,-.2,1)),habla=True,cab=(3,0,-3+6*math.sin(t*6)),mira=(0,-.1)); c.pon(lp((0,-2.9,13.15),(0,-5.6,14.1),k),lp((0,YB,13.0),(0,YB,12.86),k),25,lp(-4,0,k),.03,t)
    return f
def reb_(q): return 0 if q<=0 else 1-math.exp(-q*7)*math.cos(q*9)
@toma(34)
def _():
    cuarto(); m=en_barra(); g=Actor(nin(0),None,(0,0,0),(0,0,0),24,se=.2); area((-3,-5.5,15.5),(0,YB,12.6),150,'#fff2e0',2.5); area((-8,-2,24),(0,14,15),2600,'#fff2e0',6); c=Cam(); D_=du(34)
    def f(t): k=sal(0,.25,t); g.en((1.7,lp(26,17,k),14.2-1.50*24),(0,0,-3)); g.pon(t,'asombro' if t<D_*.4 else 'feliz','lados','lados',habla=True,cab=(4,0,4*math.sin(t*5)),mira=(-.1,-.35)); sentado(m,t,[(0,'helado'),(.3,'panico')],(.52,-.05,.60),(.52,-.05,.60),abre=AB,dedos=((-.05,-.1,1),(.05,-.1,1)),palma=((0,-1,0),(0,-1,0)),cab=(0,0,-8),mira=(.5,.6)); m.v.location[0]=-.72; c.pon((.1,-5.6,13.2),(.1,YB,13.15),25,lp(-4,3,t/D_),.05*(t<.25),t)
    return f
def colgado(m,M,t,x,y,z,sw=8,e='panico',**k):
    a=sw*math.sin(t*7); m.en((x,y,z),(0,a,0)); m.pon(t,e,'flota','flota',abre=AB,pies=((-.22,-.10+.16*math.sin(t*19),.16),(.22,-.10-.16*math.sin(t*19),.16)),**k); M.pon('pinza',(x+.60,y+1.05,z+1.05),(0,0,0))
@toma(35)
def _():
    cuarto(); g=Actor(nin(1),None,(0,0,0),(0,0,0),24,se=.2); m=Actor(persona,se=.1); M=Mano(1.25); area((-3,-5.5,15.5),(0,YB,12.6),150,'#fff2e0',2.5); area((-8,-2,24),(0,14,15),2600,'#fff2e0',6); c=Cam(); D_=du(35)
    def f(t): z=lp(11.4,12.3,sal(0,D_*.8,t)); g.en((0,19,15.4-1.50*24),(0,0,3)); g.pon(t,'serio','lados','lados',habla=True,cab=(6,0,8*math.sin(t*4)),mira=(-.1,-.5)); colgado(m,M,t,-.35,-1,z,10,[(0,'panico'),(D_*.5,'pena')],cab=(0,0,4*math.sin(t*7)),mira=(.2,.5)); con_cono(m,(-3,-6,0)); c.pon((.15,-6.2,lp(12.3,13.1,sal(0,D_,t))),(.1,-1,lp(12.9,13.5,sal(0,D_,t))),25,lp(5,-2,t/D_),0,t)
    return f
@toma(36)
def _():
    caja_zapatos(); cielo([(0,'#ffe2b8'),(1,'#f3c9a0')],'#ffe9d2',.9,1.); sol(2.2,'#fff0d2',(-.35,.45,-1.),3); area((-2,-4,4),(0,0,1),170,'#fff2e0',2.5); S=vac(None,(0,.45,0)); media(S); m=Actor(persona,se=.1); c=Cam(); D_=du(36); T0=D_*.42; p=polvareda(10,(0,.3,.3),.9,5,'#fff6ea',(.08,.18))
    def f(t):
        k=min(1,t/T0); b=reb(T0,t,8,5)
        if t<T0: m.en((0,.25,lp(5.5,.0,k**1.6)),(0,lp(-170,0,k),0)); m.pon(t,'grito','flota','flota',abre=AB,pies=((-.3,-.2,.3),(.3,-.3,.2))); con_cono(m)
        else: m.en((0,.15,-.10+.22*abs(b)),(0,3*b,0)); m.pon(t,[(T0,'aprieta'),(T0+.25,'duda')],(.44,-.06,-.22),(.44,-.06,-.22),abre=AB,H=.80,C=1.24,pies=((-.30,-.78,.72+.2*abs(b)),(.30,-.78,.72+.2*abs(b))),rod=((-.27,-.40,.82),(.27,-.40,.82)),cab=(0,0,8*math.sin(t*8)),mira=(.8*math.sin(t*6),.1)); con_cono(m,(-3,12,0))
        S.scale=(1+.08*b,1,1-.22*abs(b)); polvo(p,t-T0,.5,1.6); c.pon((.25,-3.9,1.9),(.02,0,lp(2.5,1.15,sua(0,T0,t))),25,lp(8,-3,k),.10*(T0<t<T0+.15),t)
    return f
# ============================================================ 37 a 45: la caja
def en_caja(): caja_zapatos(); cielo([(0,'#ffe2b8'),(1,'#f3c9a0')],'#ffe9d2',.9,1.); sol(2.2,'#fff0d2',(-.35,.45,-1.),3)
CJ=[(-1.95,1.0,16,'feliz'),(1.95,1.1,-16,'feliz'),(-2.9,2.0,14,'sonrie'),(2.9,2.1,-14,'feliz'),(-1.0,2.3,6,'gozo'),(1.1,2.4,-6,'sonrie'),(0,3.3,0,'feliz'),(-2.1,3.4,8,'feliz'),(2.2,3.5,-8,'gozo')]
def aplaude(q,t,e='gozo',v=5.2,**k): h=abs(math.sin(t*v*math.pi/1.1+q.se)); q.pon(t,e,(.05+.20*h,-.42,.30),(.05+.20*h,-.42,.30),dedos=((.15,-.25,1),(-.15,-.25,1)),palma=((1,0,0),(-1,0,0)),cab=(-4,0,6*math.sin(t*9+q.se*5)),**k)
def fiesta_caja(L=CJ): 
    o=[Actor(vec(i,i%2),None,(x,y,0),(0,0,g),se=i*.37) for i,(x,y,g,e) in enumerate(L)]
    for q,(x,y,g,e) in zip(o,L): q.x,q.y,q.z,q.e=x,y,0,e
    return o
def baila(o,t):
    for i,q in enumerate(o):
        q.v.location[2]=.10*abs(math.sin(t*7+i)); h=.15*math.sin(t*8+i)
        if i%3==0: aplaude(q,t,q.e)
        elif i%3==1: q.pon(t,q.e,(.46,-.12,.75+h),(.46,-.12,.75-h),abre=AB,dedos=((-.1,-.1,1),(.1,-.1,1)),palma=((0,-1,0),(0,-1,0)))
        else: q.pon(t,q.e,(.50,-.16,.30+h),(.46,-.12,.78-h),abre=AB,dedos=((-.3,-.1,1),(.1,-.1,1)),palma=((0,-1,0),(0,-1,0)))
@toma(37)
def _():
    en_caja(); G.sm=False; area((-2.5,-4,4),(0,1,1.2),240,'#fff2e0',2.5); o=fiesta_caja(); s=Actor(senor(False),None,(-.62,.1,0),(0,0,8),se=.3); n_=Actor(lambda p,e='feliz',**k:novio(p,e,man=False,**k),None,(.66,.2,0),(0,0,-8),se=.6); c=Cam(); D_=du(37)
    def f(t): baila(o,t); aplaude(s,t); h=.12*math.sin(t*16); n_.pon(t,'feliz',(.36,-.05,0),(.50+h,-.12,.70),abre=(0,1),dedos=(None,(.1+h,-.1,1)),palma=(None,(0,-1,0)),cab=(0,6*math.sin(t*8),0)); a=lp(-112,-74,sua(-.1,D_,t)); c.pon((4.1*math.cos(R(a)),.4+4.1*math.sin(R(a)),1.55),(0,.5,1.42),25,lp(5,-5,t/D_),0,t)
    return f
@toma(38)
def _():
    en_caja(); G.sm=False; area((-2.5,-4,4),(0,0,1.2),230,'#fff2e0',2.5); o=fiesta_caja(CJ[2:]); A=[Actor(vec(i,az),None,(x,y,0),(0,0,g),se=.2*i) for i,az,x,y,g in((0,0,-1.02,.35,10),(3,1,0,.75,0),(5,0,1.02,.35,-10))]; mm=vac(None,(0,-.75,0)); mesa(mm,'#8a5a3c',.9); F=vac(mm,(0,0,.80)); fuente_nachos(F,.010); c=Cam(); D_=du(38)
    def f(t):
        baila(o,t)
        aplaude(A[1],t,'gozo')
        for j in(0,2):
            q=A[j]; u=.5+.5*math.sin(t*9+j); d=(.16+.20*u,-.36-.10*u,.30-.42*u); q.pon(t,'feliz' if u>.5 else 'come',d if j==2 else 'lados',d if j==0 else 'lados',cab=(6*u,0,0),dedos=(None,(-.3,-.2,1)) if j==0 else ((.3,-.2,1),None)) 
        k=sua(0,D_,t); c.pon(lp((-1.1,-3.1,1.75),(1.0,-2.9,1.55),k),lp((-.35,.2,1.25),(.3,.2,1.35),k),25,lp(-7,6,k),0,t)
    return f
@toma(39)
def _():
    en_caja(); G.sm=False; area((-2.0,-3.4,3.2),(0,0,1.3),130,'#fff2e0',2.); o=fiesta_caja([CJ[i] for i in(2,3,4,5,7,8)]); n_=Actor(lambda p,e='feliz',**k:novio(p,e,man=False,**k),None,(0,-.1,0),se=.4); c=Cam(); D_=du(39); EX['emo']=dict(EX['feliz'],ls=.10,ci=.06,dt=0)
    def f(t): baila(o,t); h=.05*math.sin(t*14); s=D_*.45; k=sua(s-.1,s+.12,t); n_.pon(t,[(0,'pena'),(s,'emo')],(.26,-.40,.30+h),(.26,-.40,.30-h) if k<.5 else (.40,-.14,.66+1.2*h),abre=AB,dedos=((-.1,-.15,1),(.1,-.15,1)),palma=((0,-1,0),(0,-1,0)),habla=True,cab=(lp(8,-4,k),8*math.sin(t*5)*k,0),mira=(lp(-.3,0,k),lp(-.9,0,k))); c.pon(lp((.35,-2.6,1.6),(.05,-1.75,1.50),sua(0,D_,t)),(0,0,1.47),27,lp(-5,3,t/D_),0,t)
    return f
def asomados(x=(-3.9,3.9),s=13.,y=16.,z=11.6): return [Actor(nin(i),None,(x[i],y,z-1.5*s),(0,0,(4,-4)[i]),s,se=.3*i) for i in(0,1)]
@toma(40)
def _():
    en_caja(); G.sm=False; GI=asomados((-2.6,4.9)); area((-3,-4,5),(0,1,1.2),240,'#fff2e0',2.5); area((-4,4,16),(0,16,9.6),1500,'#fff2e0',5); o=fiesta_caja([(-1.3,.3,10,'panico'),(1.2,.4,-10,'panico'),(0,1.5,0,'helado'),(-2.2,1.7,10,'panico'),(2.2,1.8,-10,'helado')]); n_=Actor(lambda p,e='feliz',**k:novio(p,e,man=False,**k),None,(0,-.3,0),se=.4); M=[Mano(1.15,-1),Mano(1.15)]; c=Cam(); D_=du(40)
    def f(t):
        for i,q in enumerate(GI): q.pon(t,('ojon','asombro')[i] if t>D_*.35 else 'duda',*((GA['br'][0][0],GA['br'][1][0]) if 0 else ('lados','lados')),habla=(i==0),cab=(10,0,(6,-6)[i]+4*math.sin(t*6)),mira=((.1,-.6),(-.3,-.5))[i])
        for i,q in enumerate(o+[n_]): q.pon(t,[(0,'feliz'),(D_*.25,'ojon'),(D_*.45,'panico')],(.50,-.12,.66),(.50,-.12,.66),abre=AB,dedos=((-.1,-.1,1),(.1,-.1,1)),palma=((0,-1,0),(0,-1,0)),cab=(-22*sua(D_*.15,D_*.3,t),0,0),mira=(0,1.1))
        k=sua(D_*.55,D_*1.05,t)
        for i in(0,1): M[i].pon('abre',((-3.2,3.3)[i],3.8,lp(15.5,3.1,k)),(0,(10,-10)[i],0))
        c.pon((.05,lp(-5.0,-5.6,k),.95),(.05,0,lp(3.0,2.75,k)),22,lp(5,-3,t/D_),.03,t)
    return f
@toma(41)
def _():
    pueblo('ocaso',far=True); ocaso3(); l=lu((0,-.2,0),'ocaso',1.4,1.1); c=Cam(); D_=du(41); M=Mano(1.15); w_=Actor(abuela,None,(-.42,0,0),(0,0,6),.95,se=.2); grupo([(-2.0,2.6,14,'panico'),(2.4,3.4,-14,'panico'),(-1.2,4.4,6,'helado')]); B=vac(None); ha=halo(vac(None),10,.06,.5); nT=D_/3
    b_=mat('#8c3f9a',ru=.5,amb=.16); caja((0,0,-.32),(.36,.16,.26),b_,B,.06,.012); tubo([(-.12,0,-.20),(0,0,0),(.12,0,-.20)],.018,b_,B,.005,n=8); bola((0,-.09,-.24),.03,mat('#ffd35a',amb=.25),B,.005,n=10)
    def f(t):
        u=(t/nT)%1; g=sal(0,.42,u)*(1-sua(.55,1,u)); q=u-.34; im=max(0,1-abs(q)*5) if q>-.1 else 0
        M.pon('dedo',(1.42+.22*im,.55,.74-.16*math.sin(t*3)+.1*im),(0,14+10*im,0)); hx=(lp(.38,.62,g),-.34,lp(1.00,.52,g)+.25*4*g*(1-g)*.3); G.fin.clear(); w_.pon(t,'furia2','cintura',hx,cab=(4,8*g,0),inc=6,mira=(.9,.2)); w_.v.location[2]=.08*g
        bpy.context.view_layer.update(); q_f=max((p.matrix_world@d for p,d in G.fin),key=lambda v:v.x); B.location=q_f+V((0,-.03,.05)); B.rotation_euler=(0,R(lp(38,-100,g)),0); ha.parent.location=(.66,-.50,1.17); ha.scale=(im,)*3; c.pon((.05,-3.9,.95),(.18,0,1.62),25,lp(-6,-2,t/D_),.06*im,t)
    return f
def sostiene(m,c,rot=(0,0,0),s=1.): return cono(m.v,c,rot,s)
@toma(42)
def _():
    en_caja(); area((-2.0,-3.4,3.2),(0,0,1.3),130,'#fff2e0',2.); m=Actor(persona,se=.1); co=vac(None); cono(co,(0,0,0),(0,0,0),1.); c=Cam(); D_=du(42); s=D_*.38
    def f(t):
        k=sua(.06,s,t); up=1-k; hz=lp(.64,-.34,k); hy=lp(-.08,-.42,k); m.pon(t,[(0,'helado'),(s*.8,'duda'),(D_*.72,'decidido')],(.27,hy,hz),(.27,hy,hz),dedos=((-.5,-.3,.5),(.5,-.3,.5)),cab=(lp(0,12,sua(s*.5,s,t))*(1-sua(D_*.68,D_*.78,t)),0,0),mira=(0,lp(.9,-1.,k)*(1-sua(D_*.68,D_*.78,t)))); z=1.72 if k<=0 else lp(1.74,.74,k)+.35*4*k*up; co.location=(0,lp(0,-.43,sua(.15,.7,k)),z); co.rotation_euler=(R(-3),R(7*up),R(20*k)); co.scale=(lp(1.28,1.,k),)*3
        c.pon(lp((.3,-3.1,1.55),(.06,-1.95,1.38),sua(0,D_,t)),(0,0,lp(1.50,1.36,k)),27,lp(4,-2,t/D_),0,t)
    return f
@toma(43)
def _():
    en_caja(); area((-2.0,-3.4,3.2),(0,0,1.3),150,'#fff2e0',2.); o=[q_(vec(i,i%2),x,y,0,g,'asombro') for i,x,y,g in((0,-1.7,1.6,10),(1,1.7,1.7,-10),(2,-.7,2.6,0),(5,1.0,2.9,0))]; G.sm=False; m=Actor(persona,se=.1); ho=[halo(vac(None),9,.35,.60,'#fff3d0') for _ in range(2)]; c=Cam(); D_=du(43)
    def f(t):
        h=abs(math.sin(t*9)); m.en((-.16,0,.03*h),(0,-5,0)); m.pon(t,'furia2','cintura',(.33,-.44,.34),cab=(-14,0,16),inc=-6+5*h,dedos=(None,(-.3,-.4,.6))); megafono(m,(.52,-.62,.34),1.05+.06*h); bpy.context.view_layer.update(); u=m.K.matrix_world.to_3x3()@V((.52,-.62,.34)).normalized(); b=m.K.matrix_world@V((0,-.275,-.10))
        for i,q in enumerate(ho): z=((t*2.6+i*.5)%1); q.parent.location=b+u*(.62+.9*z); q.parent.rotation_mode='QUATERNION'; q.parent.rotation_quaternion=u.to_track_quat('-Y','Z'); q.scale=((.5+1.0*z)*(1-z**3),)*3
        k=sua(0,D_,t); c.pon(*((lp((.35,-3.3,1.35),(.45,-2.9,1.45),k),(.08,0,1.50),25,lp(-7,-4,k)) if t<D_*.42 else (lp((.35,-2.3,1.50),(.62,-1.95,1.70),k),(.12,0,1.60),25,lp(6,2,k))),.05*h,t)
    return f
@toma(44)
def _():
    en_caja(); GI=asomados((-3.0,3.4)); area((-3,-4,5),(0,1,1.2),200,'#fff2e0',2.5); area((-4,4,16),(0,16,9.6),1500,'#fff2e0',5); m=Actor(persona,None,(-.50,-1.5,0),se=.1); c=Cam(); D_=du(44); s=D_*.42
    def f(t):
        k=max(0,t-s)
        for i,q in enumerate(GI): x=(-3.0,3.4)[i]+(14*k**1.5+2*k)*1.; q.en((x+(.12*math.sin(t*40) if k<=0 else 0),16-i*1.0,11.6-19.5+1.1*abs(math.sin(k*12))),(0,(10 if k>0 else 0),(4,-4)[i])); q.pon(t,[(0,'helado'),(s-.05,'panico')],'lados' if k<=0 else 'flota','lados' if k<=0 else 'flota',cab=(8,0,0 if t<s*.5 else (-28,28)[i]*(k<=0)),mira=(0,-.5) if t<s*.5 else ((1.1,0),(-1.1,0))[i])
        m.pon(t,[(0,'decidido'),(s+.1,'asombro')],'lados',(.30,-.38,-.10),dedos=(None,(-.3,-.3,.5)),cab=(-10,0,0),mira=(.3,.9)); sostiene(m,(.34,-.48,1.02),(0,-16,0),.9); c.pon((.05,-5.2,.95),(.05,0,2.9),22,lp(-4,5,t/D_),.16*(k>0),t)
    return f
@toma(45)
def _():
    en_caja(); area((-2.0,-3.4,3.2),(0,0,1.3),140,'#fff2e0',2.); m=Actor(persona,se=.1); G.sm=False; o=fiesta_caja([CJ[i] for i in(2,3,4,5)]); hu=[bola((0,0,-9),.10,mat('#ffffff',amb=.35),None,.008,n=12) for _ in range(6)]; c=Cam(); D_=du(45)
    def f(t):
        baila(o,t); so=t%.9<.5; m.pon(t,[(0,'sopla'),(D_*.62,'galan')],'cintura',(.30,-.42,.00),dedos=(None,(-.3,-.3,.5)),cab=(0,0,14 if t<D_*.62 else 0),mira=(.8,-.1) if t<D_*.62 else (0,0)); sostiene(m,(.34,-.50,.98),(0,-4,0),.92)
        for i,b in enumerate(hu): u=(t*1.5+i/6)%1; b.location=(.36+.10*math.sin(u*6+i)+.1*u,-.50,1.44+.75*u); b.scale=((.25+1.0*u)*(1-u**4),)*3
        c.pon(lp((-.25,-2.7,1.30),(.12,-2.05,1.42),sua(0,D_,t)),(.06,0,1.42),27,lp(7,-4,t/D_),0,t)
    return f
# ============================================================ 46 a 51: el pueblo con manos
ALTO=dict(dedos=((-.05,-.1,1),(.05,-.1,1)),palma=((0,-1,0),(0,-1,0)),abre=AB)
@toma(46)
def _():
    pueblo('dia'); lu((0,-.3,0),z=1.5); c=Cam(); D_=du(46); P=[(-1,.1,0),(1,.1,3),(-1,1.3,2),(1,1.3,1),(-1,2.5,4),(1,2.5,5),(-1,3.7,3),(1,3.7,0)]; A=[Actor(vec(i,n%2),se=.2*n) for n,(s,y,i) in enumerate(P)]
    def f(t):
        k=lp(.45,1,sua(-.15,D_*1.06,t))
        for (s,y,i),q in zip(P,A): x=s*lp(2.7+.25*y,.60,k); kw,h=paso(t+q.se,2.0,.8); q.en((x,y,h),(0,s*-6,-s*34*(1-.3*k))); q.pon(t,'gozo',(.30,-.14,.72) if s<0 else 'flota','flota' if s<0 else (.30,-.14,.72),inc=6,**ALTO,**kw)
        c.pon(lp((.0,-4.6,.9),(0,-3.5,1.35),t/D_),(0,.3,1.5),25,lp(-5,3,t/D_),0,t)
    return f
def perrito(p,w=.012):
    q=vac(p); M_=mat('#c98a4b',ru=.8,amb=.16); N_=mat('#1b1720',ru=.3,amb=.1); O_=mat('#8a5a30',ru=.8,amb=.14); bola((0,.20,.42),(.22,.34,.22),M_,q,w,n=22); [tubo([(x,y,.35),(x,y,.04)],[.07,.06],M_,q,w,n=12) for x in(-.13,.13) for y in(.0,.42)]; bola((0,-.12,.74),(.25,.22,.22),M_,q,w,n=24); bola((0,-.32,.67),(.13,.11,.09),mat('#f0d2a8',amb=.2),q,w,n=18); bola((0,-.42,.71),(.05,.03,.035),N_,q,0,n=12); [bola((s*.27,-.08,.72),(.07,.10,.19),O_,q,w,n=16) for s in(-1,1)]; [(bola((s*.10,-.31,.82),(.062,.03,.075),mat('#ffffff',ru=.2,amb=.35),q,.006,n=14),bola((s*.095,-.34,.82),(.028,.012,.034),N_,q,0,n=10)) for s in(-1,1)]; tubo([(0,.52,.50),(.05,.66,.70),(0,.70,.86)],[.05,.03],M_,q,w,n=10); return q
@toma(47)
def _():
    pueblo('dia'); lu((0,-.3,0),z=1.5); c=Cam(); D_=du(47); CU=[(0,1),(3,2),(4,5)]; X=[30*i for i in range(3)]; R_=[]
    ha=halo(vac(None),10,.05,.24)
    A=[[Actor(vec(a,0),se=.1),Actor(vec(b,1),se=.3)] for a,b in CU]; dg=vac(None,(0,0,-9)); perrito(dg); ex_=grupo([(-2.2,2.6,14,'gozo'),(2.2,2.7,-14,'gozo'),(0,3.8,0,'feliz')],'arriba','arriba')
    def f(t):
        n=min(2,int(3*t/D_)); u=3*t/D_-n; h=sua(0,.38,u); e=u-.38; im=max(0,1-abs(e-.05)*4) if e>-.05 else 0
        for i,(a,b) in enumerate(A):
            if i!=n: a.en((0,0,-30)); b.en((0,0,-30)); continue
            kx=.10*max(0,min(1,e*4)); K_=(.66,-.36,.40) if n==0 else (.44,-.34,.46) if n==1 else (.48,-.42,-.28); a.en((-.48,.05,0),(0,0,6)); b.en((.48+kx,.05,0),(0,8*max(0,min(1,e*5))*(n<2),-6)); w_=(.42,-.10,.80); a.pon(t,'gozo' if e<0.1 else 'pena','lados',lp(w_,K_,h),abre=(0,1),dedos=(None,(.25,-.2,1) if n<2 else (.3,-.6,-.5)),palma=(None,(.9,-.2,0) if n<2 else (0,0,-1)),cab=(0,0,10)); b.pon(t,'gozo' if e<0 else 'aprieta' if n<2 else 'duda',lp(w_,(.44,-.34,.46) if n==1 and 0 else w_,h),'lados',abre=(1,0),dedos=((-.05,-.1,1),None),palma=((0,-1,0),None),cab=(0,-14*max(0,min(1,e*5))*(n==0),(-8 if e<0 else 10*(n==0))))
        dg.location=(.12,-.55,0) if n==2 else (0,0,-9); dg.scale=(1,1,1-.10*im); ha.parent.location=((.30,-.52,1.45),(.20,-.5,1.52),(.1,-1.0,1.05))[n]; ha.scale=(im,)*3; c.pon(((-.1,-3.0,1.45),(.2,-3.1,1.5),(.0,-3.5,1.25))[n],(.02,0,(1.45,1.48,1.20)[n]),27,(-6,5,-4)[n],.07*im,t)
    return f
def crema(K,w=.010):
    C_=mat('#fffaf2',ru=.55,amb=.26); R_=mat('#ff8fb4',ru=.35,amb=.22,cap=.3); g=np.random.default_rng(3); bola((0,-.19,-.03),(.285,.15,.27),C_,K,w,n=26); [bola((.20*math.cos(a)*b,-.30-.03*(1-b),-.03+.20*math.sin(a)*b),g.uniform(.05,.085),(C_,R_)[i%2],K,w*.7,n=14) for i,(a,b) in enumerate(zip(np.linspace(0,tau,13),g.uniform(.5,1.1,13)))]; [tubo([(x,-.30,-.18),(x,-.31,-.18-l)],[.035,.040],(C_,R_)[i%2],K,w*.6,n=8) for i,(x,l) in enumerate(((-.16,.14),(-.05,.20),(.07,.13),(.17,.18)))]
@toma(48)
def _():
    pueblo('dia'); arco(4.2); lu((0,-.3,0),z=1.5); c=Cam(); D_=du(48); W_=TIE[G.L]['48']['W']; T0=min(D_-.45,(W_[-1][1]+.04) if W_ else D_*.6); grupo([(-2.1,2.5,14,'gozo'),(2.1,2.6,-14,'gozo'),(0,3.4,0,'feliz')],'arriba','arriba'); w_=Actor(abuela,None,(.56,.05,0),(0,0,-14),.95,se=.2); m=Actor(persona,None,(-.48,-.05,0),(0,0,8),se=.1); P=vac(None); pastel(P,(0,0,0),(0,0,0),.34); go=gotas(26,(-.45,-.4,1.5),3,(.02,.06))
    def f(t):
        k=sua(T0-.14,T0,t); q=t-T0; w_.pon(t,[(0,'galan'),(T0-.1,'grito'),(T0+.15,'gozo')],lp((.24,-.36,-.06),(.66,-.34,.46),k),lp((.24,-.36,-.06),(.34,-.36,.30),k),habla=True,cab=(0,6*math.sin(t*6),8),mira=(-.7,0),abre=AB); m.pon(t,[(0,'duda'),(T0-.2,'ojon'),(T0,'aprieta')],'lados' if q<0 else 'flota','lados' if q<0 else 'flota',abre=AB,cab=(-14*max(0,reb(T0,t,5,4)) if q>0 else 0,0,-10*(q<0)),mira=(.9,0)); m.v.rotation_euler[0]=0
        if q<0: P.location=lp((.50,-.50,.80),(-.30,-.62,1.50),k); P.rotation_euler=(R(80*k),0,R(-20*k)); P.scale=(1,1,1)
        else: P.scale=(0,0,0); crema(m.K)
        go(q); c.pon(lp((.15,-3.1,1.5),(-.10,-2.35,1.5),sua(T0-.1,T0+.1,t)),lp((.05,0,1.42),(-.20,0,1.46),sua(T0-.1,T0+.1,t)),27,lp(5,-5,t/D_),.10*(0<q<.15),t)
    return f
def cielo_ninos(s=13.,z=12.,y=30,x=(-5.5,5.2)): area((-4,8,20),(0,y,z),4200,'#fff2e0',7); return [Actor(nin(i),None,(x[i],y,z-1.5*s),(0,0,(4,-4)[i]),s,se=.3*i) for i in(0,1)]
@toma(49)
def _():
    pueblo('dia',barras=False); lu((0,-.2,0),z=1.4); GI=cielo_ninos(11.,9.8,17,(-3.9,2.9)); c=Cam(); D_=du(49); m=Actor(persona,None,(0,0,0),se=.1); w_=Actor(abuela,None,(.95,.35,0),(0,0,-8),.95,se=.3); o=[Actor(vec(i,i%2),None,(x,y,0),(0,0,-5*x),se=.2*i) for i,x,y in((0,-1.05,.4),(1,1.9,1.3),(3,-2.0,1.4),(5,.2,1.9))]
    def f(t):
        for i,q in enumerate(GI): u=reb_(t-.02-.1*(1-i)); q.en(((-3.9,2.9)[i],17,9.8-16.5-8*(1-u)),(0,0,(4,-3)[i])); q.pon(t,('sonrie','gozo')[i],'lados','lados',habla=(i==1),cab=(12,0,(8,-4)[i]+4*math.sin(t*7)),mira=((.3,-.5),(-.2,-.5))[i])
        for i,q in enumerate([m,w_]+o): q.pon(t,[(0,'gozo'),(.18+.03*i,'ojon'),(.55,'helado')],(.46,-.12,.66),(.46,-.12,.66),**ALTO,cab=(-20*sua(.1,.3,t),0,0),mira=(0,1.1))
        crema_chica(m.K); c.pon((.1,-5.0,.75),(.05,0,lp(2.5,2.75,t/D_)),22,lp(-5,3,t/D_),.08*(t<.25),t)
    return f
def crema_chica(K): C_=mat('#fffaf2',ru=.55,amb=.26); R_=mat('#ff8fb4',ru=.35,amb=.22,cap=.3); [bola(p,r,(C_,R_)[i%2],K,.007,n=12) for i,(p,r) in enumerate((((-.20,-.20,-.10),.055),((.21,-.19,-.06),.05),((.05,-.26,-.235),.05),((-.10,-.235,.20),.05),((.13,-.10,.315),.07)))]
@toma(50)
def _():
    cuarto(); A=[Actor(nin(i),None,((-.40,.40)[i],(0.,-.06)[i],0),(0,0,(8,-8)[i]),se=.3*i) for i in(0,1)]; area((-1.5,-3,2.6),(0,0,1.5),90,'#fff2e0',2); area((0,-1.6,.5),(0,0,1.5),120,'#ff6a1e',1.2); c=Cam(); D_=du(50)
    def f(t):
        h=abs(math.sin(t*8))
        for i,q in enumerate(A): q.en(((-.40,.40)[i],(0.,-.06)[i],.04*h*(i==1)),(0,0,(8,-8)[i])); q.pon(t,('gozo','feliz')[i],'lados' if i==0 else (.40,-.2,.30+.2*h),'lados' if i==0 else (.40,-.2,.30+.2*h),habla=(i==1),cab=(-3,0,(10,-6)[i]),mira=(0,-.2),abre=AB)
        c.pon(lp((.05,-2.7,1.15),(.18,-1.75,1.32),sal(0,D_*.6,t)),(.10,0,1.52),25,lp(-9,-4,t/D_),.03*h,t)
    return f
@toma(51)
def _():
    pueblo('dia',barras=False); barra(9,7.6,ropa_=[(x*1.25,t,c_) for x,t,c_ in ROPA[1:]],figs=[(-3.3,'#2f6fd0')]); lu((0,-.3,.9),z=1.4); l2=lu((0,1.5,1.),z=1.4); c=Cam(); D_=du(51); m0=vac(None,(0,0,0)); mesa(m0,'#8a5a3c',1.1); m=Actor(persona,None,(0,0,.80),se=.1); T_=[(-1.55,1.3,0,8,1),(1.55,1.4,1,-8,1),(-2.6,3.0,3,10,1),(2.6,3.1,2,-10,1),(0,3.2,5,0,1)]; o=[]
    for i,(x,y,k,g,_u) in enumerate(T_): mm=vac(None,(x,y,0)); mesa(mm,('#8a5a3c','#f4efe2')[i%2],1.0); o.append(Actor(vec(k,i%2),None,(x,y,.80),(0,0,g),se=.2*i))
    ca=[Actor(abuela,None,(-4.3,7.6,3.0),(0,0,10),1.3,se=.4)] if 0 else []; dg=vac(None,(1.55,-.1,0)); mesa(dg,'#8a5a3c',.7); q=vac(dg,(0,-.05,.80)); perrito(q)
    def f(t):
        for i,a in enumerate(o): a.v.location[2]=.80+.015*math.sin(t*11+i); a.pon(t,[(0,'helado'),(1.3,'panico')],*(('pecho','pecho') if i%2 else ('cabeza','cabeza')),mira=(.9*math.sin(t*3+i),-.8),cab=(6,0,0))
        m.pon(t,[(0,'helado'),(.25,'reojo'),(1.4,'ojon')],(.52,-.10,-.10),(.52,-.10,-.10),abre=AB,dedos=((-.9,-.2,.1),(.9,-.2,.1)),palma=((0,-.3,-1),(0,-.3,-1)),habla=True,cab=(4,0,0),mira=(0,0) if t<.9 else (.8*math.sin(t*3),-.9)); crema_chica(m.K); k=sua(.1,min(1.8,D_),t); c.pon(lp((.1,-2.7,2.25),(.0,-4.7,2.0),k),lp((0,0,2.24),(0,.4,1.75),k),25,lp(4,0,k),0,t)
    return f
# ============================================================ dibujo
SU=lambda k:{'x':'','en':'e','es':'s'}[k]
def corre(k,l,sal_,W,H,n,F):
    no=lambda i:f'{sal_}/{k:02d}{SU(l)}_{i:03d}.jpg'; F=[i for i in F if not os.path.exists(no(i))]
    if not F: return
    G.L=l if l!='x' else 'en'; t0=time.time(); nueva(); G.manga=None; G.sm=k<46; vol.pelo_mateo=pelo_s.pelo_serenata; G.r=1.; G.PAL=TIE[l][str(k)]['W']; f=TOMAS[k](); ajusta(W,H,n); G.S.render.threads=int(os.environ.get('HILOS','1')); t1=time.time(); u=-1
    for i in F:
        for j in range(max(0,i-6) if u<0 else u+1,i) if (u<0 or i-u<9) else range(i-6,i): f(j/FPS)
        f(i/FPS); u=i; G.S.render.filepath=no(i)+'.tmp.jpg'; bpy.ops.render.render(write_still=True); os.replace(no(i)+'.tmp.jpg',no(i))
    print(k,l,F[0],len(F),'armar %.1f por cuadro %.2f'%(t1-t0,(time.time()-t1)/len(F)),flush=True)
NF=lambda k,l:round(TIE[l][str(k)]['D']*FPS)
if __name__=='__main__':
    import traceback
    a=sys.argv; noms=sum([list(range(int(q.split('-')[0]),int(q.split('-')[-1])+1)) for q in a[1].split(',')],[]); os.makedirs(a[2],exist_ok=True); W,H,n=map(int,a[3:6]); z=a[6] if len(a)>6 else '1'; KL=[(k,l) for k in noms for l in((os.environ.get('LEN','en,es').split(',')) if k in DIA else ('x',))]
    if z.startswith('lote:'): i,m=map(int,z[5:].split('/')); L=[(k,l,range(x,min(NF(k,l),x+12))) for k,l in KL for x in range(0,NF(k,l),12)][i::m]
    else: L=[(k,l,[int(NF(k,l)*float(x)) for x in z.split(',')] if '.' in z else range(0,NF(k,l),int(z))) for k,l in KL]
    for k,l,F in L:
        try: corre(k,l,a[2],W,H,n,F)
        except Exception: print('FALLA',k); traceback.print_exc(limit=-3)
