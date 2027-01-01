"""Motor del borrador: actores que se vuelven a armar en cada cuadro, movimientos y tomas."""
import sys,os; sys.path.insert(0,'/root/f')
from cosas import *
from expre import mez, habla_v
FPS=24
EX.update(pena=E(ci=.055,ce=-.012,ex=1.06,ey=1.14,ls=.10,pu=.95,my=-.5,mw=.060,mh=0.,mc=-.9),aprieta=E(ci=.03,ce=-.02,ap=1.,mw=.085,mh=.045,mc=-.2,dt=1),cansado=E(ci=.02,ce=-.01,ls=.62,pu=.9,mw=.05,mh=0.,mc=-.6),serio=E(ci=.0,ce=.0,ls=.42,pu=.95,mw=.052,mh=0.,mc=-.25),llora=E(ci=.06,ce=-.01,ex=1.1,ey=1.2,pu=1.15,mw=.07,mh=.03,mc=-.6))
def sua(a,b,x): u=min(1,max(0,(x-a)/(b-a))) if b!=a else float(x>=a); return u*u*(3-2*u)
def sal(a,b,x): u=min(1,max(0,(x-a)/(b-a))); return 1-(1-u)**3
def ent(a,b,x): u=min(1,max(0,(x-a)/(b-a))); return u**3
def reb(a,x,f=9.,k=5.): return 0. if x<a else math.exp(-(x-a)*k)*math.sin((x-a)*f*2)
def lp(a,b,k): return V(a)+(V(b)-V(a))*k if hasattr(a,'__len__') else a+(b-a)*k
def kf(P,x,f=sua):
    """claves [(t,valor)...]"""
    if x<=P[0][0]: return P[0][1]
    for (a,p),(b,q) in zip(P,P[1:]):
        if x<b: return lp(p,q,f(a,b,x))
    return P[-1][1]
def ru(t,s,a=1.): return V((noise.noise(V((t*5,s,0))),noise.noise(V((t*5,s,9))),noise.noise(V((t*5,s,17)))))*a
def borra(o):
    for h in list(o.children): borra(h); d=h.data; D.objects.remove(h); (D.meshes.remove(d) if d and isinstance(d,bpy.types.Mesh) and d.users==0 else (D.lights.remove(d) if d and isinstance(d,bpy.types.Light) and d.users==0 else None))
G.r=1.; G.PAL=[]
def boca(e,t,on,se=0.):
    """la boca sigue la voz grabada: on distinto de None marca al que habla en la toma"""
    if on is None or not G.PAL: return e
    a=e['ap']; e=habla_v(e,t/G.r,G.PAL,1.25); return e if not e.pop('_v',0) else {**e,'ap':0.}
def boca_vieja(e,t,on,se=0.):
    if not on: return e
    q=t*5.6+se; i=int(q); g=np.random.default_rng(i*7+int(se*10)); h=(.018,.050,.075,.030,.060)[int(g.integers(5))]; w=(.050,.076,.092,.064)[int(g.integers(4))]; s=math.sin(math.pi*(q-i))**.6; return {**e,'mw':w,'mh':.012+h*s,'dt':0.,'le':1. if h*s>.03 else 0.,'jaw':h*s*.7,'ap':0. if e['ap']>.5 else e['ap']}
def gesto(P,t,d=.16):
    if isinstance(P,(str,dict)): return dict(EX[P]) if isinstance(P,str) else P
    e=dict(EX[P[0][1]])
    for ti,n in P[1:]:
        if t<=ti: break
        u=(t-ti)/d; e=mez(e,n,1-math.exp(-u*3.2)*math.cos(u*2.6) if u<3 else 1.)
    return e
PM=dict(lados=(.36,-.05,-.01),taza=(.33,-.36,.20),arriba=(.44,-.10,.86),saluda=(.50,-.08,.76),cabeza=(.25,-.16,.86),pecho=(.15,-.26,.20),senala=(.50,-.40,.42),ofrece=(.20,-.44,.26),cintura=(.27,-.10,.05),abierto=(.62,-.10,.30),toca=(.30,-.46,.46),sorbo=(.12,-.40,.50),cara=(.20,-.33,.50),jala=(.22,-.36,.70),flota=(.60,-.12,.62),atras=(.42,.18,.05))
def brazo(k,m,h=.44,hb=.10,sh=.215,l1=.265,l2=.265,polo=None):
    """codo por cinemática; m = mano (x hacia afuera), k = -1 izquierda en pantalla"""
    s=V((k*sh,0,h-hb)); m=V((k*m[0],m[1],m[2])); d=m-s; L=min(d.length,(l1+l2)*.995); d.normalize(); m=s+d*L; po=V(polo) if polo else V((k*.75,.12,-.9)); n=po-d*po.dot(d); n.normalize(); x=(l1*l1-l2*l2+L*L)/(2*L); hh=math.sqrt(max(0,l1*l1-x*x)); return (tuple(s+d*x+n*hh),tuple(m))
class Suave:
    """cuando una mano o la cabeza cambia de pose de golpe, reparte el cambio en 5 cuadros; lo que ya se mueve seguido no se toca"""
    activo=False; NF=5
    def __init__(s,tope,bulto=0.): s.tope=tope; s.b=bulto; s.p=None; s.o=None; s.n=99
    def __call__(s,q):
        q=np.array(q,float)
        if s.p is not None and np.abs(q-s.p).max()>s.tope: s.o=(s.ult-q); s.n=0
        s.p=q; s.n+=1
        if s.n<s.NF: u=s.n/s.NF; w=1-u*u*(3-2*u); Suave.activo=True; x=q+s.o*w; x[1]-=s.b*math.sin(math.pi*u)*min(1,np.linalg.norm(s.o)*2)
        else: x=q
        s.ult=x; return tuple(float(h) for h in x)
class Actor:
    def __init__(s,f,p=None,loc=(0,0,0),rot=(0,0,0),s_=1.,se=0.): s.f=f; s.v=vac(p,loc,rot,s_); s.se=se; s.T=s.K=None; s.sa,s.sb,s.sc=Suave(.15,.10),Suave(.15,.10),Suave(5.)
    def en(s,loc=None,rot=None,esc=None):
        if loc is not None: s.v.location=loc
        if rot is not None: s.v.rotation_euler=[R(a) for a in rot]
        if esc is not None: s.v.scale=esc if hasattr(esc,'__len__') else (esc,)*3
        return s
    def pon(s,t,e='calma',a='lados',b='lados',habla=None,cab=(0,0,0),alza=0.,mira=None,pies=None,taza_=None,abre=(0,0),inc=0.,base=None,**k):
        """a, b: pose o punto de cada mano (izquierda y derecha en pantalla)"""
        borra(s.v); e=boca(gesto(e,t),t,habla,s.se)
        if e['ap']<.5 and not habla and (t+s.se*1.7)%2.9<.09 and e['ey']<1.3: e['bl']=1.; e['ls']=.88
        A_,B_=(PM[q] if isinstance(q,str) else q for q in(a,b)); A_,B_,cab=s.sa(A_),s.sb(B_),s.sc(cab); H=k.pop('H',.80); C=k.pop('C',1.24); h=C-H; sh=.235 if s.f is papa else .215; br=k.pop('br',None) or (brazo(-1,A_,h,sh=sh),brazo(1,B_,h,sh=sh))
        de=[None,None]; pa=[None,None]; g=((-.35,-.5,.4),(-1,0,0)); s.mano=(br[0][1],br[1][1])
        if taza_: i=0 if taza_=='a' else 1; de[i]=(g[0][0]*(1 if i else -1),*g[0][1:]); pa[i]=(-1 if i else 1,0,0)
        for i,q in enumerate((a,b)):
            if q in('arriba','saluda','cabeza','jala','flota') and de[i] is None: de[i]=((-1,1)[i]*(.2 if q!='cabeza' else -.5),0,1)
        o=dict(e=e,br=br,cab=cab,alza=alza,mira=mira,pies=pies,inc=inc,H=H,C=C,abre=abre,dedos=k.pop('dedos',None) or de,palma=k.pop('palma',None) or pa); f=s.f; hum=k.pop('humo',True); hs=k.pop('hs',.85); o.update(k)
        if f is not persona and 'alza' in o: o.pop('alza')
        s.T,s.K=f(s.v,**o)
        if taza_: i=0 if taza_=='a' else 1; q=V(br[i][1]); q.x=abs(q.x)*(1 if i else -1); s.tz=taza(s.T,q+V(((-.115 if i else .115),-.06,.03)),s=1.05,rot=(0,0,0 if i else 180),humo=hs if hum else 0)
        return s
class Moto:
    def __init__(s,p=None,loc=(0,0,0),rot=(0,0,0),s_=1.,luz=True): s.v=vac(p,loc,rot,s_); s.m=moto(s.v,luz=luz); s.a=Actor(persona,s.v,(0,.26,0)); s.a.se=.3; s.ll=[h for h in s.m.children if h.type=='EMPTY'][:2]
    def en(s,loc=None,rot=None): Actor.en(s,loc,rot); return s
    def pon(s,t,e='panico',alza=.7,mira=None,inc=14,cab=(-8,0,0),habla=None,vel=9.,b=None,sube=0.):
        H=.90+sube; a_=R(inc)
        def F(x,y,z): y-=.26; z-=H; return (x,y*math.cos(a_)+z*math.sin(a_),-y*math.sin(a_)+z*math.cos(a_))
        k=dict(br=((F(-.52,-.02,1.12),F(-.40,-.395,1.075)),(F(.52,-.02,1.12),F(.40,-.395,1.075))))
        if b: k['br']=(k['br'][0],b)
        s.a.pon(t,e,habla=habla,cab=cab,alza=alza,mira=mira,inc=inc,H=H,C=H+.46,cz=.325,pies=((-.255,-.31,.30),(.255,-.31,.30)),rod=((-.255,-.36,.76),(.255,-.36,.76)),dedos=((-.25,-.9,-.15),(.25,-.9,-.15) if not b else None),palma=((0,0,-1),(0,0,-1) if not b else None),**k)
        for l in s.ll: l.rotation_euler[0]=t*vel
        return s
def luces(p,tono='noche',z=1.2,f=1.):
    v=vac(p); L={'noche':[((-3.2,2.6,3.0),330,'#7fb0ff',2.),((2.6,2.2,2.2),170,'#9cc4ff',1.5),((1.4,-3.4,2.2),130,'#ffd9a8',1.6)],'ojo':[((2.6,2.6,2.6),240,'#ffb861',2.),((-3.2,1.6,2.2),190,'#6fa0ff',1.8),((-.3,-4.2,2.4),110,'#dfe8ff',2.)],'puerta':[((.4,3.2,1.6),60,'#ffb861',1.),((-3.2,-1.,2.6),130,'#6fa0ff',1.8),((1.0,-4.2,2.2),130,'#ffe2c0',2.)],'alba':[((3.4,2.6,2.8),260,'#ffb070',2.),((-3.2,-2.,2.6),150,'#b9c4ff',2.),((1.0,-4.2,2.0),110,'#ffe6cc',2.)],'dia':[((3.4,2.6,2.8),160,'#fff0c8',2.),((-1.,-4.2,2.4),120,'#ffffff',2.)]}[tono]
    for q,e,c,t in L: o=area(q,(0,0,z),e*f,c,t); o.parent=v
    return v
class Cam:
    def __init__(s): s.o=camara((0,-5,1),(0,0,1),35); s.o.data.sensor_height=36
    def pon(s,p,al,lens=35,roll=0,tiem=0.,t=0.):
        p,al=V(p),V(al); r=ru(t*1.6,3)*tiem if tiem else V((0,0,0)); r2=ru(t*1.6,31)*tiem*.6 if tiem else V((0,0,0)); s.o.matrix_world=Matrix.Translation(p+r)@(al+r2-p-r).to_track_quat('-Z','Y').to_matrix().to_4x4()@Matrix.Rotation(R(roll),4,'Z'); s.o.data.lens=lens
def gira_viento(t,v=.55,sube=0.):
    for ms,g in getattr(G,'vi',[]): ms.inputs['Rotation'].default_value=(0,0,-t*v*(1+.25*(g-3)/3)); ms.inputs['Location'].default_value=(0,0,-t*sube)
TOMAS={}
def toma(n):
    def d(f): TOMAS[n]=f; return f
    return d
def nueva(): limpia(); G.vi=[]
def ajusta(W,H,n):
    S=G.S; S.render.engine='CYCLES'; c=S.cycles; c.device='CPU'; S.render.use_persistent_data=True; c.max_bounces=1; c.diffuse_bounces=0; c.glossy_bounces=0; c.transparent_max_bounces=12; c.use_adaptive_sampling=False; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_quality='FAST'; c.denoising_prefilter='NONE'; c.denoising_input_passes='RGB'; c.samples=n; c.caustics_reflective=c.caustics_refractive=False; c.use_light_tree=False
    S.render.threads_mode='FIXED'; S.render.threads=1; S.render.resolution_x,S.render.resolution_y=W,H; S.view_settings.view_transform='Standard'; S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=95
