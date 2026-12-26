"""El ojo, el pez, el reencuentro y los otros faros."""
from motor_f import *
from tomas2_f import barco_solo,lamp_proa,silueta,sur_noche
# ---------------- la loma y el ojo
def loma_noche(luzo=.35,mar_=True): noche_f(.62,(150,28),1.5,hor='#1d4a5e'); I=Isla(True,2.2,luzo=luzo,dien=False,cx=0,cy=-20,n=360); area((-6,-17,6),(1.6,-7,2.5),1000,4,'#8fd8e8'); punto((3.4,-12.6,2.6),60,'#7ff5e2',.6); return I
@toma('F56')
def _(d):
    I=loma_noche(); a=marina(); K=Cam()
    def an(t):
        I.luz.an(.12,t); I.mar.an(t); I.ojo(.010*max(0,sn(t*9))*ss(1.0,1.6,t)+.020*ss(d-.5,d,t)); q=1-ss(1.5,1.9,t); s=min(t,1.7); x,y=-3.15+1.55*ss(0,1.8,t)*1.0,-9.75-.55*ss(0,1.8,t); sigue(a,x,y,106 if t<1.4 else 106+54*ss(1.4,1.9,t)); camina(a,t,5.6,.16*q,.10*q,1.,5*q,False); w=sn(t*5.6*math.pi)*q; a.mano(1,(.36,-.14-.10*w,.05)); a.mano(-1,(-.36,-.14+.10*w,.05)); vida(a,t); cara(a,(-6,0,0),(.2,.3),(.5,-.3),(.0,.2,.045)); K.va(t/d,((-4.0,-14.6,1.75),(.9,-7.4,2.35),36),((-3.4,-14.6,1.65),(1.2,-7.2,2.45),38),(1.5,-8.5,2.4),6,t=t,mano=.006)
        K.o.location=V(K.o.location)+tiembla(t,.35*ss(1.0,1.5,t))
    return an
@toma('F57')
def _(d):
    I=loma_noche(.45); K=Cam(); h=voz('F57')[0][0]
    def an(t):
        A=.03+.10*ss(.1,.35,t)+.79*ss(h-.10,h+.75,t); q=ss(h+1.0,h+1.35,t); m=(lambda u:(-2-16*u,-1+9*u))(q); I.luz.an(.12,t); I.mar.an(t); I.ojo(A,m); K.va(t/d,((-1.3,-15.1,1.70),(2.0,-6.9,2.55),40),((-1.0,-14.2,1.65),(2.1,-6.9,2.65),41),(2,-9.4,2.6),6,t=t); K.o.location=V(K.o.location)+tiembla(t,.8*(1-ss(h+.6,h+1.2,t)))
    return an
def parp_ojo(t,ts,d=.17): return max([0]+[1-min(1,abs(t-q)/d) for q in ts])
@toma('F58')
def _(d):
    I=loma_noche(.55); a=marina(); sigue(a,-.35,-10.35,160); K=Cam()
    def an(t): I.luz.an(.12,t); I.mar.an(t); I.ojo(.92*(1-parp_ojo(t,(1.35,))),(-9+2*sn(t*.9),9+1.5*sn(t*.7))); vida(a,t); quieto(a); cara(a,(-10,0,-6),bo=(.1,.4,.05)); a.tor.rotation_euler=(R(-3*ss(0,1,t)),0,0); K.va(t/d,((-2.0,-15.4,1.5),(1.45,-7.2,2.55),39),((-2.7,-16.6,1.85),(1.45,-7.2,2.55),38),(1.8,-9,2.6),6,t=t)
    return an
@toma('F64')
def _(d):
    I=loma_noche(.60); a=marina(); sigue(a,1.05,-10.95,172); K=Cam(); area((-1.8,-14.0,4.6),(1.2,-10.8,2.2),150,1.4,'#cfe0ff'); h=palabra('F64','ella')
    def an(t): I.luz.an(.12,t); I.mar.an(t); I.ojo(.90*(1-parp_ojo(t,(1.6,4.0),.22))-.16*ss(h-.3,h+1.2,t),(-3+3*sn(t*.6),5)); vida(a,t); k=ss(.6,2.0,t); a.mano(-1,(-.35,-.14,.02)); a.mano(1,V((.35,-.14,.02)).lerp(V((.26,-.42,.42)),k),(.9,.1,-.5)); cara(a,(-13,0,-18),bo=(.5,0,.05)); K.va(t/d,((-1.55,-15.6,2.45),(1.40,-8.4,2.02),36),((-1.05,-15.0,2.45),(1.45,-8.4,2.05),38),(1.05,-10.9,2.6),5,t=t)
    return an
@toma('F65')
def _(d):
    I=loma_noche(.5); K=Cam(); z=Z(*PO); n=Neblina(V((PO[0],PO[1],z+.86)),26,1.05,alfa=.6,vid=2.2,r0=.22,r1=.62,alt=2.2,esp=.16,sale=2.4,c='#a9cfe0',em=.20)
    def an(t): I.luz.an(.12,t); I.mar.an(t); A=.74*(1-ss(.1,1.5,t))+.05*sn(math.pi*ss(1.5,1.9,t)); I.ojo(A,(-4,5-3*ss(.1,1.4,t))); n.an(t+20,lambda q:ss(21.5,21.9,q)); K.va(t/d,((-4.0,-17.2,2.6),(.9,-6.4,2.35),36),((-5.4,-17.0,2.9),(-.1,-5.8,2.35),36),(0,-7,2.4),7,t=t)
    return an
# ---------------- el pez entero
class Pez:
    """la misma isla, con el pez debajo y el agua cortada"""
    def __init__(s,sube=.36,barco=True,luna=(-19,8.2),luzh=1.):
        noche_f(.62,luna,1.3,hor='#24506a'); terreno(corte=-.55); pasto(lejos=True); s.L=torre(2.4,0); casa_f(True); pozo(); muelle(); s.O=loma(.0); s.D=dientes(sube); s.D[1][-1].hide_render=True; pez_f(.6); dientes_lado(); bajo_agua(); s.luz=Luz(s.L,2.4,False); s.B=barquito((21.5,0,.05),180) if barco else None; barco and punto((0,0,1.35),60,'#ffb45e',.2,s.B)
        area((-10,-45,30),(-10,0,-14),170000,40,'#4fc0c8'); area((-30,30,-8),(-10,0,-14),130000,30,'#3aa0d8'); area((30,-60,-20),(8,0,-16),90000,30,'#6a86e0'); s.sp=spot((TOP.x+5,TOP.y,TOP.z+2),(21,0,-10),260000,'#7ff5e2',62,.5,.8); s.h=Haz((TOP.x+.8,0,TOP.z+1.0),(22.5,0,-20),.6,7.5,.32); punto((13.5,0,-9),22000,'#ff6a7a',1.5); s.K=Cam(); s.K.c.dof.use_dof=False
        r=random.Random(9); bm=mat('Burb','#c9fff6',.2,em=1.2,alfa=.6); s.bu=[(esfera('Burb',(0,0,0),r.uniform(.05,.16),bm,None,nu=10,nv=7),r.uniform(-60,34),r.uniform(-24,-19.5),r.uniform(-34,0),r.uniform(.8,1.8)) for _ in range(90)]
    def an(s,t,loc,al,lens,sh): s.luz.an(0,t); s.K.pon(loc,al,lens); s.K.c.shift_y=sh; [setattr(o,'location',(x+.3*sn(t*1.3+z),y,-((-z-v*t)%34)-.4)) for o,x,y,z,v in s.bu]
@toma('F59')
def _(d):
    P=Pez(); h=palabra('F59','no')
    def an(t): k=ss(h-.45,h+1.7,t); q=t/d; L=95+(54-95)*k-2*q; P.B.location=(21.5,0,.05+.06*sn(t)); P.B.rotation_euler=(0,R(1.5*sn(t*.9)),R(180)); P.h.an(1.); x=-1+(-20+1)*k; P.an(t,(x,-98,2.),(x,0,2.),L,.34*(1-k)+(-.20)*k)
    return an
@toma('F62')
def _(d):
    P=Pez(); a=voz('F62'); t0=a[0][0]; h=a[1][0]
    def an(t): k=ss(h-.6,h+.7,t); P.B.location=(21.5-1.2*ss(h-.3,d,t),0,.05-.30*k); P.B.rotation_euler=(0,R(1.5*sn(t*.9)+8*k),R(180)); P.h.an(1.); P.an(t,(14,-98,2.),(14,0,2.),150-62*k,.52*(1-k)-.10*k)
    return an
@toma('F71')
def _(d):
    P=Pez(.06,luna=(-30,12)); P.sp.data.energy=40000; lz=(punto((-8.3,-16.9,2.4),220,'#ffc98a',.3),esfera('LzB',(-7.35,-16.9,1.7),(.16,)*3,mat('LlamaG','#ffc46b',.5,em=30))); P.B.parent=None
    def an(t): P.B.location=(-7.35,-16.6,.10+.05*sn(t)); P.B.rotation_euler=(0,0,R(84)); P.h.an(.0); k=ss(.1,d,t); P.an(t,(-9-9*k,-98,2.),(-9-9*k,0,2.),110-60*k,.10-.34*k); P.luz.an(.80,t)
    return an
# ---------------- el pez de lo hondo
def entero():
    """el pez sin el corte de arriba: aquí no lleva isla"""
    import pez_f as PF,inspect; ns=PF.__dict__; g0=(PF.f_cuerpo,PF.f_quijada,PF.superficie)
    src=inspect.getsource(PF.f_cuerpo).replace('return smx(d,Z_+1.35,.5)','return d'); q=inspect.getsource(PF.f_quijada).replace('d=smx(d,Z_+.55,.6); ',''); exec(src.replace('def f_cuerpo','def _fc')+q.replace('def f_quijada','def _fq'),ns); PF.f_cuerpo,PF.f_quijada=ns['_fc'],ns['_fq']; PF.superficie=lambda n,f,lo,hi,p,m: g0[2](n,f,lo,(hi[0],hi[1],7),p,m); PF.pez_f(.6,.25); PF.f_cuerpo,PF.f_quijada,PF.superficie=g0
class Hondo:
    """el mismo animal, en pequeño y a oscuras: caña, luz y boca"""
    def __init__(s):
        w=D.worlds.new('Neg'); lib.S.world=w; w.use_nodes=True; b=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND'); b.inputs[0].default_value=lin('#01060d'); b.inputs[1].default_value=1.; G('Diente'); m=D.materials['Diente'] if 'Diente' in D.materials else None
        g=G.__new__(G); dientes(.34); [setattr(o,'hide_render',True) for o in lib.S.collection.objects if o.name.startswith('Encia')]; entero(); dientes_lado(); pi=piel_pez(); s.cana=Tubo('Cana',pi,None,70,20); s.bo=esfera('BolaL',(0,0,0),(.85,.85,.95),s.luzm(),None,nu=48,nv=30); s.l=punto((0,0,0),60000,'#7ff5e2',.8); s.K=Cam(); r=random.Random(5); n=mat('Nieve','#9fd8d8',.8,em=.25); s.ni=[(esfera('Nie',(0,0,0),r.uniform(.03,.09),n,None,nu=7,nv=5),V((r.uniform(0,46),r.uniform(-44,4),r.uniform(-34,14))),r.uniform(.2,.6)) for _ in range(240)]
    def luzm(s): g=G('LuzH'); lw=g.nd('ShaderNodeLayerWeight',{0:.35}).outputs['Facing']; no=g.ru(g.nd('ShaderNodeTexCoord').outputs['Object'],2.2,5,.6,1.2); e=g.nd('ShaderNodeEmission',{0:g.mz(g.rg(no,.35,.65),'#19b8a8','#d8fff4'),1:g.ma('MULTIPLY',g.rg(lw,1.,.15,.35,1.),9.)}); g.t.links.new(e.outputs[0],g.o.inputs[0]); s.em=e.inputs[1]; s.mk=next(n for n in g.t.nodes if n.type=='MATH' and n.operation=='MULTIPLY'); return g.m
    def an(s,t,k=1.,kb=1.):
        w=1.0*sn(t*1.1); P=V((33.0+.6*w,-1.,4.6+.5*sn(t*.8))); s.cana.pon([(9.0,0,.2),(10.2,0,7.5),(16.5,-.3,13.6),(25.+.3*w,-.6,13.6),(31.6+.5*w,-.9,9.6),P],[1.05,.72,.54,.42,.32,.24]); s.bo.location=P; s.l.location=P+V((-.6,-1.6,0)); q=1+.10*sn(t*4.3); s.l.data.energy=90000*q*k; s.mk.inputs[1].default_value=9*q*kb+.001; s.P=P
        for o,p,v in s.ni: o.location=p+V((.4*sn(t*.4+p.y),0,-((v*t+p.z)%48)-34-p.z+14)) if False else V((p.x+.4*sn(t*.4+p.y),p.y,(p.z+34-v*t)%48-34))
class Pececito:
    def __init__(s,p=None,e=1.):
        g=vac('Pecec',(0,0,0),p); s.g=g; g.scale=(e,)*3; m=pinta('PezA','#f2a24a',.35,.15,4); m2=pinta('PezB','#ffdca4',.4)
        loft('PeC',suaviza([(-.75,.05,.10,0),(-.45,.14,.26,0),(0,.24,.40,0),(.40,.20,.32,0),(.62,.10,.16,0),(.70,.02,.03,0)],30),m,g,28,rot=(0,R(90),0)); s.co=vac('PeCo',(-.70,0,0),g); poly('PeT',[(0,.03),(-.42,.34),(-.32,0),(-.42,-.34),(0,-.03)],.04,m2,s.co,(0,0,0),(0,0,0),.01); poly('PeD',[(.25,.0),(-.30,.0),(-.20,.24),(.05,.28)],.035,m2,g,(0,0,.34),(0,0,0),.01); s.al=[]
        for q in(-1,1): esfera('PeO',(.40,q*.165,.09),(.085,.05,.085),mat('Escl','#fffaf2',.25,coat=.8),g,nu=18,nv=12); esfera('PeN',(.415,q*.205,.09),(.052,.025,.056),mat('OjoN','#1c1214',.12,coat=1),g,nu=14,nv=10); a=vac('PeA',(.05,q*.22,-.06),g); poly('PeL',[(.08,0),(-.20,.06),(-.24,-.14)],.03,m2,a,(0,0,0),(R(q*25),0,0),.008); s.al.append((q,a))
        s.l=punto((0,-1.6,.9),5200*e*e,'#ffd9a0',.3,g)
    def an(s,t,p,rz=0,ry=0,v=1.): s.g.location=p; s.g.rotation_euler=(0,R(ry),R(rz+5*sn(t*9*v))); s.co.rotation_euler=(0,0,R(26*sn(t*9*v-1.2))); [setattr(a,'rotation_euler',(0,R(q*0),R(q*(20+16*sn(t*7*v))))) for q,a in s.al]
@toma('F60')
def _(d):
    H=Hondo(); P=Pececito(None,1.5)
    def an(t): H.an(t,.0011); u=ss(.2,d,t); p=H.P+V((13.5-9.4*u,-1.2,-2.6+2.4*u+.35*sn(t*1.7))); P.an(t,p,180,0,.8+.4*u); H.K.c.dof.use_dof=False; H.K.va(t/d,((37.5,-62,4.6),(37.5,0,4.4),92),((35.5,-50,4.3),(35.5,0,4.2),92),t=t)
    an.ex=.2; return an
@toma('F61')
def _(d):
    H=Hondo(); P=Pececito(None,1.5); h=voz('F61')[0][1]
    def an(t):
        q=1-ss(h+.05,h+.22,t); H.an(t,(.0011+1.3*ss(.4,d*.5,t))*q,q); u=ss(0,h-.4,t); p=H.P+V((4.1-1.3*u,-1.2,-.2+.25*sn(t*1.7))); k=ss(h-.7,h-.45,t); P.an(t,p,180,0,1.2-k); P.g.scale=(1.5,)*3; [setattr(o,'hide_render',t>h+.12) for o in P.g.children_recursive if o.type=='MESH' or o.type=='LIGHT']; H.K.c.dof.use_dof=False; H.K.va(t/d,((35.5,-50,4.3),(35.5,0,4.2),92),((20.5,-60,.5),(20.5,0,-1.8),44),t=t)
    an.ex=.2; return an
# ---------------- la otra mitad
MUZ=.775
def noche_muelle(luna=(35,17),luz=1.2,**k): noche_f(.62,luna,1.4,hor='#24506a'); I=Isla(True,2.0,cx=-7,cy=-18,n=440,**k); area((-15,-21,5),(-8.5,-14.5,1.5),1500,3,'#a9c8ff'); return I
def con_farol(m): fa=farolito(m,1,(.39,-.27,.10),34); return fa
def levanta(m,fa,t,k=0.):
    p=V((.375,-.23,.235)).lerp(V((.40,-.30,.42)),k); m.mano(1,p,(.9,.1,-.6)); fa.location=p+V((.015,-.04,-.135)); fa.rotation_euler=(R(4*sn(t*2)),R(5*sn(t*1.7)),0)
@toma('F66')
def _(d):
    I=noche_muelle(dien=False); a=marina(); sigue(a,-9.35,-7.9,-6,True,MUZ); B=barco_solo(); I.mar.hueco(B); s=silueta(B); fa=farolito(s.m,1,(.38,-.30,.30),60); K=Cam(); h=voz('F66')[0][0]
    def an(t): I.luz.an(.12,t); I.mar.an(t); k=ss(.0,3.,t); I.mar.flota(B,1.5-2.2*k,-32+2.6*k,t,150); p=s(t,.6); fa.location=p+V((0,-.04,-.135)); vida(a,t); quieto(a); q=ss(.9,1.4,t); a.parp(1-ss(.5,.7,t) if t<.7 else 0) if t<1.2 else 0; cara(a,(2-8*q,0,-4+30*q),(.9*q,.2),(.9*q,-.4),(.2,.4*q,.045)); K.va(t/d,((-10.9,-11.9,1.75),(-8.6,-8.3,1.75),34),((-10.6,-11.6,1.75),(-8.6,-8.3,1.78),36),(-9.35,-8.1,1.9),4,t=t,mano=.005)
    return an
@toma('F67')
def _(d):
    I=noche_muelle(dien=False); a=marina(); K=Cam()
    def an(t): I.luz.an(.12,t); I.mar.an(t); f=4.9; v=2*.19*f; y=-9.0-v*t; y=max(y,-15.0); m=y>-15.0; sigue(a,-9.4,y,3*sn(t*5),True,MUZ+.05*abs(sn(t*f*math.pi))*m); camina(a,t,f,.19*m,.11*m,1.,8*m,False); w=sn(t*f*math.pi)*m; a.mano(1,(.37,-.16-.13*w,.10+.05*abs(w))); a.mano(-1,(-.37,-.16+.13*w,.10+.05*abs(w))); vida(a,t); cara(a,(-6,0,0),(.4,.1),(.8,-.5),(.7,.45,.055)); K.va(t/d,((-7.6,-20.6,1.55),(-9.2,y,1.65),44),((-7.8,-20.4,1.60),(-9.2,y,1.70),46),(-9.4,y,1.7),4.5,t=t,mano=.012)
    return an
def en_bote(I,x=-7.35,y=-14.6,mrz=-40):
    B=barquito((0,0,0)); I.mar.hueco(B); m=en_barco(B,.30,mrz-84); return B,m,con_farol(m)
@toma('F68')
def _(d):
    I=noche_muelle((62,16),dien=False); B,m,fa=en_bote(I); K=Cam(); fa_=area((-10.5,-18.6,3.2),(-7.5,-15.5,2.0),160,1.,'#ffe0b8')
    def an(t): I.luz.an(.12,t); I.mar.an(t); k=ss(0,d+.4,t); I.mar.flota(B,-7.1-.25*k,-18.0+3.3*k,t,84); vida(m,t); levanta(m,fa,t,.8); m.mano(-1,(-.34,-.14,.02)); q=ss(1.2,1.6,t); tar=1-q; m.parp(tar); cara(m,(3-6*q,3*sn(t*1.2)*tar,4),(-.2,-.05),(.3+.5*q,-.7),(.5-.2*q,.12+.12*q,.040)); K.va(t/d,((-9.7,-20.0,1.75),(-7.3,-17.2,1.95),44),((-9.3,-18.4,1.95),(-7.35,-14.9,2.15),46),(-7.3,-17.6+3*k,2.1),4,t=t,mano=.005)
    return an
def lagrimas(m,n=2): return [(s,esfera('Lagr',(s*.125,-.32,.285),(1,1,1),mat('Lagri','#dff6ff',.05,coat=1),m.cab,nu=12,nv=8)) for s in(-1,1)]
def cae_lag(L,t,a,b,r=(.012,.008,.016)):
    for s,o in L: w=ss(a+.25*(s>0),b,t); o.location=(s*(.128+.045*w),-.322+.018*w,.300-.055*w); o.scale=tuple(q*(.02+.98*min(1,w*3)) for q in r)
@toma('F69')
def _(d):
    I=noche_muelle((62,16),dien=False); B,m,fa=en_bote(I,mrz=-34); K=Cam(); L=lagrimas(m); area((-9.6,-17.6,3.0),(-7.4,-14.7,2.2),130,.9,'#ffe0b8')
    def an(t): I.luz.an(.12,t); I.mar.an(t); I.mar.flota(B,-7.35,-14.7,t,84); vida(m,t+1,.3); levanta(m,fa,t,.5); m.mano(-1,V((-.34,-.14,.02)).lerp(V((-.13,-.36,.20)),ss(.1,.9,t))); k=ss(.2,1.1,t); cara(m,(8,0,-6-3*k),(-.15,-.35),(.75,-1.)); dice(m,'mama','F69',t,.85); cae_lag(L,t,.5,d); K.va(t/d,((-8.75,-17.9,2.15),(-7.45,-14.7,2.26),62),((-8.70,-17.6,2.17),(-7.45,-14.7,2.29),66),(-7.5,-14.95,2.3),3.6,t=t,mano=.003)
    return an
@toma('F70')
def _(d):
    I=noche_muelle((-28,17),dien=False); a=marina(); sigue(a,-9.20,-14.75,40,True,MUZ); a.mano(1,(.34,-.14,.02)); a.mano(-1,(-.03,-.405,.530),(-.8,-.2,-.6)); de=tubo('Indice',[(-.012,-.415,.575),(-.008,-.405,.635),(-.006,-.392,.690)],[.026,.024,.019],a.P,a.tor,nr=10,nu=10); K=Cam(); L=lagrimas(a); area((-7.0,-17.4,2.8),(-9.2,-14.8,1.9),150,.9,'#ffd6a0'); m0=[V(o.location) for s,o in a.ojos] if False else 0
    def an(t): I.luz.an(.12,t); I.mar.an(t); vida(a,t+2,.4); a.mano(1,(.34,-.14,.02)); a.mano(-1,(-.03,-.405+.004*sn(t*2),.530),(-.8,-.2,-.6)); cara(a,(4,0,-2+3*sn(t*1.1)),(.25,.35),(.7,-.8)); dice(a,'marina','F70',t,.95,.052); cae_lag(L,t,1.0,d+.2); K.va(t/d,((-7.35,-17.55,2.05),(-9.15,-14.8,1.84),50),((-7.55,-17.25,2.05),(-9.15,-14.8,1.86),53),(-9.05,-15.0,1.95),3.6,t=t,mano=.003)
    return an
# ---------------- 12. el final
def tripula(e=1.25):
    """los tres en el barquito, con motorcito"""
    B=barquito((0,0,0),0,e=e); [setattr(c,'hide_render',True) for c in B.children if c.name.startswith('Banca')]; P=[]
    for f,x in((mama,-1.12),(simon,-.12),(marina,.88)): g=f(); g.root.parent=B; g.root.location=(x/e,0,-.06); s=g.root.scale[0]/e; g.root.scale=(s,)*3; g.root.rotation_euler[2]=R(90); quieto(g); P.append(g)
    ne=pinta('MotN','#2c3a44',.4,.1,3); bl('Mot',(-2.03,0,.62),(.20,.22,.30),ne,B,.05); cil('MotE',(-2.05,0,.0),.035,1.1,ne,B,nu=12); bl('MotS',(-1.93,0,.40),(.08,.16,.16),mat('Lata','#c9ced0',.35,metal=.8),B,.01); fa=lamp_proa(B,34); return B,P,fa
def madruga(luna=(-150,20)): noche_f(.62,luna,1.2,1.,hor='#4a6a86',alt='#071428')
class Faros:
    """otros faros en el horizonte; cada uno se enciende a su hora"""
    def __init__(s,Q):
        """Q: (x, y, escala, giro, hora)"""
        c=D.collections.new('FaroC'); S=lib.S.collection; antes=set(S.objects); L=torre(0.,0.); sup=superel('LomI',(1.5,0,-.3),(15,9.5,2.3),pinta('LomV','#33502c',.95,.2,3,.5),None,2.2); nu_=[o for o in S.objects if o not in antes]
        for o in nu_: S.objects.unlink(o); (o.type!='LIGHT' and not o.name.startswith(('Viva','Pun','VidL'))) and c.objects.link(o)
        g=G('LuzF'); oi=g.nd('ShaderNodeObjectInfo').outputs['Alpha']; e=g.nd('ShaderNodeEmission',{0:'#9ffbe8',1:g.ma('MULTIPLY',oi,16.)}); g.t.links.new(e.outputs[0],g.o.inputs[0])
        h=G('HalF'); oi=h.nd('ShaderNodeObjectInfo').outputs['Alpha']; lw=h.nd('ShaderNodeLayerWeight',{0:.5}).outputs['Facing']; q=h.ma('MULTIPLY',h.ma('POWER',h.ma('SUBTRACT',1.,lw),8.),h.ma('MULTIPLY',oi,1.1)); e=h.nd('ShaderNodeEmission',{0:'#5fe8d4',1:q}); tr=h.nd('ShaderNodeBsdfTransparent'); ad=h.nd('ShaderNodeAddShader',{0:e.outputs[0],1:tr.outputs[0]}); h.t.links.new(ad.outputs[0],h.o.inputs[0]); s.q=[]
        for x,y,e_,rz,t0 in Q:
            i=vac('FaroI',(x,y,0)); i.instance_type='COLLECTION'; i.instance_collection=c; i.scale=(e_,)*3; i.rotation_euler[2]=R(rz); p=Matrix.Rotation(R(rz),3,'Z')@(TOP*e_)+V((x,y,1.3*e_)); d=math.hypot(x,y); r=max(.62*e_,d*.0020); b=esfera('LuzF',p,(r,r,r),g.m,nu=16,nv=10); a=esfera('HalF',p,(r*7,)*3,h.m,nu=32,nv=20); a.visible_shadow=False; s.q.append((b,a,t0,r)); 
    def an(s,t):
        for i,(b,a,t0,r) in enumerate(s.q): k=ss(t0,t0+.35,t)*(1+.7*math.exp(-max(0,t-t0-.3)*3)*(t>t0+.3))*(1+.08*sn(t*2+i)); b.color=(1,1,1,k); a.color=(1,1,1,k)
def viaja(B,M_,t,x=0.,y=0.,rz=90,v=.9): M_.flota(B,x+v*t*cs(R(rz)),y+v*t*sn(R(rz)),t,rz,1.25,al=.08)
def pelo_al_viento(g,t): pass
@toma('F72')
def _(d):
    noche_f(.66,(20,8),1.3,.8,hor='#4a6a86',alt='#071428'); I=Isla(True,2.0,dien=False,cx=6,cy=-46,n=440); B,P,fa=tripula(); I.mar.hueco(B); K=Cam(); area((14,-66,7),(5,-50,1),2600,4,'#c9d6ff')
    def an(t): I.luz.an(.45+.55*ss(.4,2.0,t),t); I.mar.an(t); viaja(B,I.mar,t,4.0,-47,-76,1.0); [vida(g,t+i) for i,g in enumerate(P)]; q=ss(.2,1.2,t); cara(P[0],(0,0,8)); cara(P[1],(0,0,-10)); cara(P[2],(-3,0,14*sn(t*.8)),bo=(.5,0,.05)); K.va(t/d,((9.6,-60.5,2.3),(6.0,-46,3.6),40),((9.9,-61.5,2.5),(6.2,-46,3.6),40),(4.5,-49,1.6),6,t=t,mano=.006)
    return an
@toma('F73')
def _(d):
    madruga((160,14)); M_=Mar(0,2,n=420); B,P,fa=tripula(); M_.hueco(B); K=Cam(); area((5.2,4.6,3.6),(0,.4,1.4),420,1.4,'#d4e0ff')
    def an(t): M_.an(t); viaja(B,M_,t); [vida(g,t+i*1.3) for i,g in enumerate(P)]; k=ss(.2,1.,t); cara(P[2],(-3,0,14-8*k),(.2,.2),(.3,-.2),(.45,0,.05)); cara(P[0],(4,0,-6),(0,-.3),(.3,-.7),(.8,0,.06)); cara(P[1],(4,0,6),(0,-.3),(.3,-.7),(.5,0)); y=.9*t; K.va(t/d,((3.5,4.0+y,1.85),(.10,.35+y,1.42),44),((3.2,3.8+y,1.85),(.08,.50+y,1.45),47),(0,1.15+y,1.5),3.4,t=t,mano=.005)
    return an
def horiz(id_,Q,la,lb,luna=(-150,20),mapa=False):
    def f(d):
        madruga(luna); M_=Mar(0,2,n=420,lejos=1500) if False else Mar(0,2,n=420); B,P,fa=tripula(); M_.hueco(B); K=Cam(); F=Faros(Q); area((-4.5,-5,4),(0,0,1.4),240,1.6,'#cfdcff')
        def an(t): M_.an(t); viaja(B,M_,t,v=.5); [vida(g,t+i*1.3) for i,g in enumerate(P)]; F.an(t); q=ss(.2,.8,t); cara(P[2],(-4*q,0,0),bo=(.2,.3,.05)); y=.5*t; b=lambda l:((l[0][0],l[0][1]+y,l[0][2]),(l[1][0],l[1][1]+y,l[1][2]),l[2]); K.va(t/d,b(la),b(lb),(0,1.2+y,1.6),9,t=t,mano=.004)
        return an
    return f
_r=random.Random(16); _Q=[(-22,185,1.1,20,.0)]
REG['F74']=lambda d: horiz('F74',[(-26,170,1.05,25,palabra('F74','vi')+.05)],((3.1,-3.9,2.55),(-1.5,6,1.75),40),((2.9,-3.5,2.5),(-1.7,6,1.85),44))(d)
def _q75():
    y=[palabra('F75','otro.')]; f=[p[0]-INI['F75'] for p in TI['palabras'] if INI['F75']-.01<=p[0]<INI['F75']+DU['F75'] and 'otro' in p[2].lower()]; Q=[(-52,190,1.05,25,-1),(38,210,1.1,150,f[0]),(-6,300,1.1,70,f[1])]; r=random.Random(4)
    for i in range(16): Q.append((r.uniform(-300,300),r.uniform(330,620),r.uniform(.9,1.2),r.uniform(0,360),f[1]+.25+.055*i))
    return Q
REG['F75']=lambda d: horiz('F75',_q75(),((0.6,-1.6,3.9),(.2,6,3.35),34),((.4,-.8,3.8),(.2,6,3.45),35))(d)
def _q78(t0=-1):
    r=random.Random(8); Q=[(-52,190,1.05,25,t0),(38,210,1.1,150,t0),(-6,300,1.1,70,t0)]
    while len(Q)<44:
        x,y=r.uniform(-520,520),r.uniform(170,760)
        if all(math.hypot(x-q[0],y-q[1])>34 for q in Q) and abs(x)<y*.95: Q.append((x,y,r.uniform(.85,1.25),r.uniform(0,360),t0))
    return Q
@toma('F76')
def _(d):
    madruga(); M_=Mar(0,2,n=420); B,P,fa=tripula(); M_.hueco(B); K=Cam(); F=Faros(_q78()); area((2.6,-3.4,3.6),(0,1,1.4),170,1.2,'#e4e8ff'); a=P[2]; a.root.rotation_euler[2]=R(20); mp=papel_mapa(a.tor)
    def an(t): M_.an(t); viaja(B,M_,t,v=.5); [vida(g,t+i*1.3) for i,g in enumerate(P)]; F.an(t); mp.location=(0,-.47,.36); mp.rotation_euler=(R(66),0,0); [a.mano(s,(s*.255,-.435,.31),(s*.9,.2,-.6)) for s in(-1,1)]; k=ss(.5,1.1,t); cara(a,(12-16*k,0,0),(0,-.7+.9*k),(.3+.4*k,-.2),(.1,.2*k,.045)); y=.5*t; P[0].root.hide_render=False; K.va(t/d,((2.9,-2.6+y,2.45),(-.1,2.2+y,1.62),38),((2.7,-2.2+y,2.4),(-.2,2.2+y,1.66),40),(0,1.1+y,1.5),5,t=t,mano=.004)
    return an
def papel_mapa(p):
    from tomas3_f import papel_m; return papel_m('MapaM','mapa',.48,.312,p,.012)
@toma('F77')
def _(d):
    madruga((165,16)); M_=Mar(0,2,n=420); B,P,fa=tripula(); [setattr(o,'hide_render',True) for o in B.children_recursive if o.name.startswith('PaL') or (o.parent is fa)]; M_.hueco(B); K=Cam(); F=Faros([(x,-y,e,r,t) for x,y,e,r,t in _q78()]); area((2.8,6.6,3.0),(0,1.2,1.5),150,1.,'#d8e2ff'); a=P[2]
    def an(t): M_.an(t); viaja(B,M_,t,v=.5); [vida(g,t+i*1.3) for i,g in enumerate(P[:2])]; vida(a,t+1.2,.3); F.an(t); quieto(a); k=ss(voz('F77')[0][0]-.3,voz('F77')[0][0]+.2,t); cara(a,(2,0,-18*(1-k)-13*k),(-.5*(1-k)-.12*k,.1),(-.15,-.35)); dice(a,'marina','F77',t,.1); y=.5*t; K.va(t/d,((1.75,4.4+y,1.72),(-.06,.75+y,1.50),46),((1.35,3.6+y,1.66),(-.05,.8+y,1.53),50),(0,1.2+y,1.6),3.6,t=t,mano=.003)
    return an
@toma('F78')
def _(d):
    madruga(); M_=Mar(0,2,n=440); B,P,fa=tripula(); M_.hueco(B); K=Cam(); F=Faros(_q78()); area((-5,-7,5),(0,0,1.4),110,2,'#cfdcff')
    def an(t): M_.an(t); viaja(B,M_,t,v=.8); [vida(g,t+i*1.3) for i,g in enumerate(P)]; F.an(t); k=ss(0,d,t); K.va(t/d,((3.0,-7.5,2.6),(0,9,2.4),36),((5.0,-20,9.5),(0,30,5.0),34),(0,2+.8*t,1.5),11,t=t)
    return an
