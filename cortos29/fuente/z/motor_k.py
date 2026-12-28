"""motor_k.py: lo común de las tomas de Alguien se robó mi casa (calle, camas, cangrejos, playa y utilería)."""
import sys,json,os
from tomas_c import *
from escenas_c import *
import tomas_c as TC, base3 as B3, render as _R, lib
REG.clear(); B3.REG.clear() if B3.REG is not REG else None
EXA=[.8]
def _listo(sal,w,h,n,ex=0):
    S=lib.S; S.world.cycles.sampling_method='MANUAL'; S.world.cycles.sample_map_resolution=256; _R.listo(sal,w,h,n,EXA[0],'AgX - Punchy')
B3.listo=_listo
def _j(n): return json.load(open(n)) if os.path.exists(n) else {}
BRAZ_K,TREN_K,CAMA_K=_j('brazos_k.json'),_j('trenzas_k.json'),_j('cama_k.json'); CUR=['']; DURMEN=[]
FIJAS=set()          # tomas que ponen las trenzas a mano (acostada)
def envuelve(n,f):
    def ff(d):
        CUR[0]=n; DURMEN.clear(); lib.LIAS.clear(); lib.GENTE.clear(); TC.APO[0]=None; an=f(d); GN=list(lib.GENTE); NEG['ex']=EXA[0]
        def cn(t):
            an(t)
            for q in GN: TC._brazos(q,BRAZ_K.get(n,{}))
        T_=TC.Trenzas(cn,d); T_.piso=False; T_.dos=False
        if getattr(an,'fijas',0): T_.L=[g for g in T_.L if g not in an.fijas]
        def bn(t):
            if T_.of is None: T_.of={k:tuple(v) for k,v in TREN_K.get(n,{}).items()}
            cn(t); T_.pon()
        bn.__dict__.update(getattr(an,'__dict__',{})); bn.T_=T_; bn.crudo=an; bn.GN=GN; return bn
    return ff
def toma(n):
    def d(f): REG[n]=envuelve(n,f); return f
    return d
# ---------------- movimiento
hbk=TC.hb
def L_(x,y,rz=0,z=.045): g=lia(); g.root.location=(x,y,z); g.root.rotation_euler[2]=R(rz); return g
def D_(x,y,rz=0,z=.03,e=.62): return gallo_(x,y,rz,e,z)
def dv(d,t,s=0,cab=(0,0,0),m=(0,0),al=None,pi=0):
    gvida(d,t,s); d.cab.rotation_euler=tuple(R(a) for a in cab); d.mira(*m); pico(d,pi)
    if al is not None: palas(d,al)
def ojd(d,k):
    """párpados de Domingo"""
    if not hasattr(d,'cerr'): d.cerr=[tubo('CerrG',[(s*.072+q*.040*cs(R(28)),-.098-.022+abs(q)**2*.012+s*q*.040*sn(R(28)),.128-.014*(1-q*q)) for q in(-1,-.5,0,.5,1)],[.004,.007,.008,.007,.004],mat('Pestana','#1c1214',.5),d.cab,nu=8,nr=16) for s in(-1,1)]
    f=k>.86
    for _,o,_p in d.ojos: o.scale=(1,1,max(.07,1-k)); [setattr(q,'hide_render',f) for q in o.children_recursive]
    for c in d.cerr: c.hide_render=not f
def mir(g,t,s=0,x=None,y=0,rz=0,z=None,cab=(0,0,0),oj=(0,0),cej=(0,0),bo=(.4,0,.06),k=1):
    """vida + pose; si x es None no mueve el lugar"""
    vida(g,t,s,k); g.cab.rotation_euler=tuple(R(q) for q in cab); g.mira(*oj); g.cejas(*cej); g.boc(*bo)
    if x is not None: g.root.location=(x,y,g.root.location[2] if z is None else z); g.root.rotation_euler[2]=R(rz)
def manos(g,a,b,ca=None,cb=None): g.mano(-1,a,ca); g.mano(1,b,cb)
def lerp(a,b,u): return V(a).lerp(V(b),max(0,min(1,u)))
def agacha(g,h=.16,ab=.10,ade=-.10):
    g.cad.location[2]=.40-h
    for s in(-1,1): g.pie(s,(s*(.115+ab*.3),ade,0),s*R(10))
def tiembla(t,ts,a=.03,f=31,dec=7): return a*sum(sn((t-q)*f)*math.exp(-(t-q)*dec) for q in ts if t>=q)
def fuera(r,cam_=False):
    """no se ve en cámara, pero su sombra sí"""
    for o in [r]+list(r.children_recursive): o.visible_camera=cam_
# ---------------- cangrejo
def kv(k,t,s=0,tri=0.,ab=-.02,bob=1.):
    k.antena(t+s); k.cu.location[2]=k.alto+.012*bob*sn(t*2.2+s); c=max(pul((t+s*1.3)%5.2,x,x+.06,.06) for x in(1.1,3.7)); k.parp(max(ab,c),tri)
def kcam(k,t,f=2.2,l=.13,h=.10):
    """camina hacia su -Y; pasos f por segundo, l largo (en unidades del cangrejo)"""
    for s in(-1,1):
        for i in(0,1):
            p=t*f*math.pi+(0 if (s>0)==(i==0) else math.pi); k.pata(s,i,(s*(.72+.06*i),-.42+.46*i-l*cs(p),max(0,h*sn(p))))
    k.cu.location[2]=k.alto+.018*abs(sn(t*f*math.pi)); k.cu.rotation_euler=(0,R(2.2*sn(t*f*math.pi)),0)
def pz(k,s,p,d,ab=16,codo=None): k.pinza(s,p,d,ab,codo)
BRA=((-.62,-.52,-.02),(-.30,-.45,.75)),((.55,-.52,-.10),(.10,-.75,.50))       # pinzas en reposo
# ---------------- lugares
def DIA(faltan=(1,),ex=.42,**k): EXA[0]=ex; luz_dia(1.05,40,k.pop('rot',168),.42,2.); return calle3(faltan,**k)
LUNA=(-.50,1,.42)
def NOCHE(faltan=(0,1,2,3,4,5),ex=.85,luna=LUNA,k=1.5,r=62,**kw): EXA[0]=ex; cielo_noche(luna,k,r); return calle3(faltan,True,**kw)
def PLAYA(ex=.95,luna=(.16,1,.20),k=1.25,r=78,ama=0.,mar=22.): EXA[0]=ex; cielo_noche(luna,k,r,ama); playa(True,mar)
def ALBA(ex=.40): EXA[0]=ex; RL.cielo(7,20,.17,.55,1.05,2.,3.4,'#ffb066',col_nube=('#c98f96','#ffdcae'),tinte='#ffd9b8'); playa(False)
CAS=[(-13.6,5.6,3.5,'crema',4,'vpvv'),(-6.6,5.2,3.4,'azul',3,'vpv'),(-.4,4.6,3.3,'mel',6,'vpv'),(5.1,4.2,3.1,'verde',5,'pv'),(10.0,3.6,2.9,'ocre',1,'pv')]
def casas_playa(L=CAS,luz=True):
    H_=[]
    for i,(x,l,H,c,s,pl) in enumerate(L):
        h=casa_suelta(l,H,c,s,pl,1.); y=12.4-.12*i; h.location=(x,y,zp(x,y)-.10); H_.append(h)
        if luz: punto((x-.2,9.6,1.6),46,'#ffb46a',.4)
    return H_
FIL=[(-8.0,3.3,None),(-3.45,2.15,con_tubo),(-.22,1.62,con_tinaco),(2.08,1.22,con_barril),(4.00,.90,con_olla),(5.46,.55,con_lata)]
def fila_playa(solo=None,y0=3.6,abraza=True):
    K=[]
    for i,(x,e,f) in enumerate(FIL):
        if solo is not None and i not in solo: K.append(None); continue
        y=y0-.42*i; k=Cangrejo(e); f and f(k); k.root.location=(x,y,zp(x,y)-.02*e); k.root.rotation_euler[2]=R(8+2*i); k.mira(.25,-.25); k.parp(-.02,.25 if i==0 else 0); baja(k); K.append(k)
    if K[0] and abraza: abraza_(K[0])
    return K
def baja(k,j=0.): k.pinza(-1,(-.60,-.50,-.24+j),(-.12,-.95,.10),20); k.pinza(1,(.54,-.50,-.22+j),(.10,-.95,.05),20)
def abraza_(k,vivo=None):
    k.boc(-.8,.10); k.parp(.10,.5); k.mira(.5,-.7); k.pinza(-1,(-.44,-.62,-.20),(.45,-.75,.1),14); k.pinza(1,(.42,-.62,-.20),(-.45,-.75,.1),14); k.cr=concha_rota(k.cu,(.17,.20,.66),.50); return k.cr
# ---------------- camas
class CamaK(Cama):
    """cama con cobija que sube y se mueve: pon(hasta, extra)"""
    def __init__(s,x,y,rz=0,W=1.0,L=1.8,t=('#3f8f8a','#f3e6c8'),bulto=None,hasta=.12,z=0,almo=None,p=None):
        s.bul=bulto; super().__init__(x,y,rz,W,L,t,bulto,hasta,p,z,almo); lib.D.objects.remove(s.fr,do_unlink=True); s.fr=Tubo('Dobl',pinta('DobB','#fbf4e4',.95),s.g,30,10); s.h0=hasta; me=s.o.data; s.li=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',s.li); s.pon(hasta)
    def pon(s,hasta,extra=None):
        K,J=70,46; W,L=s.W,s.L; y0=-L/2+.05; q=np.arange(J)/(J-1); v=np.empty((J*K,3),np.float32); uv=np.empty((J*K,2),np.float32); us=2*np.arange(K)/(K-1)-1
        for j in range(J):
            Y=y0+(hasta-y0)*q[j]
            for i in range(K):
                X=us[i]*(W/2+.30); b=abs(X)-(W/2-.06); zz=.585+.010*sn(9*X+5*Y)+.008*sn(14*Y-3*X); xx=X
                if b>0: xx=math.copysign(W/2-.06+.115*min(1,b/.12),X); zz-=max(0,b-.03)*1.15; xx+=math.copysign(.014*sn(15*Y),X)
                elif s.bul: zz=max(zz,.585+s.bul(X,Y))
                if extra: zz+=extra(X,Y)
                k=j*K+i; v[k]=(xx,Y,zz); uv[k]=(us[i]*W*.62,(Y-hasta)*.62)
        me=s.o.data; me.vertices.foreach_set('co',v.ravel()); me.uv_layers[0].data.foreach_set('uv',uv[s.li].ravel()); me.update(); a=(J-1)*K; s.fr.pon([(v[a+i][0],hasta,v[a+i][2]+.020) for i in range(4,K-4,3)],[.034]*21); s.v=v; return s
def bul_(h,a,y0,y1=0):
    """cuerpo acostado bajo la cobija: alto h, medio ancho a"""
    def f(X,Y): k=max(0,1-abs(X/a)**3)**.5 if abs(X)<a else 0; return h*k*(.60+.40*ss(y1-.42,y1,Y))*ss(-1,-.72,Y/abs(y0))
    return f
class Durm:
    """alguien acostado boca arriba en una cama de su tamaño. e: alto del personaje, dep: grueso del cuerpo, W: ancho de cama"""
    def __init__(s,g,x,y,rz=0,z=.03,W=1.05,L=None,t=('#3f8f8a','#f3e6c8'),dep=.235,cab=20,sub=1.0,rul=0.):
        e=g.root.scale[0]; nm=[o.name.split('.')[0] for o in g.cab.children_recursive]; ex=.52 if 'GPc' in nm else .40 if 'GorT' in nm else .22 if g.n=='Nina' else .10 if 'Rp' in nm else .0; L=(L or 1.72*e+.42)+ex; s.e=e; LL=L; L=L-2*ex; rz0=.68+.27*e+rul; h=rz0+dep*e+.07-.585; a=min(W/2-.045,.30+.255*g.w*e); s.hm=L/2-.86*e; s.g=g
        s.L=LL; L=LL-2*ex; s.c=CamaK(x,y,rz,W,LL,t,bul_(h,a,-LL/2,L/2-1.50*e),s.hm-.34*e*(1-sub),z,((0,L/2-.33*e,.60+rul*.5),(W*.36,.27*e,.085+rul*.4)))
        g.root.parent=s.c.g; g.root.location=(0,L/2-1.70*e,rz0); g.root.rotation_euler=(R(-90),0,0); s.cab0=cab; g.cab.rotation_euler=(R(cab),0,0); s.sub(sub)
        for q in g.br: g.mano(q[0],(q[0]*.24*g.w,-.02,-.03))
        s.oc=[o for o in g.tor.children if o.name.split('.')[0] in('Peto','Bols','Bot','Pch','Falda','DelP','Lla','Lk','Lt','Bt')]
        [setattr(o,'hide_render',True) for q in g.pi for o in(q[1].o,q[2])]; [setattr(o,'hide_render',True) for q in g.br for o in(q[1].o,q[2],q[3])]
        s.tz=[tr for _,tr in getattr(g,'trenzas',[])]; s.peina(CAMA_K.get(CUR[0],(0,0,0,0))); DURMEN.append(s)
        if hasattr(g,'colas'): [setattr(o,'hide_render',True) for o in g.cab.children if o.name.split('.')[0] in('Nudo','Cola')]
    def peina(s,v):
        s.v_=v
        for (q,tr),(dx,dy) in zip(getattr(s.g,'trenzas',[]),(v[:2],v[2:])): tr.rotation_euler=(R(24+dx),R(-q*2-q*dy),0)
    def sub(s,u,extra=None): s.c.pon(s.hm-.34*s.e*(1-u),extra)
    def pon(s,t,ph=0,par=1.,giro=0,bo=(.5,.10,.05),sub=None,ex=None,cab=None,oj=(0,0),cej=(0,0)):
        """respira; par: párpados (uno o dos); giro: cabeza a un lado"""
        r=.5+.5*sn(t*1.9+ph); g=s.g; g.parp(par); g.boc(*bo); g.mira(*oj); g.cejas(*cej); g.cab.rotation_euler=(R(s.cab0 if cab is None else cab),R(giro*.3),R(giro)); W=s.c.W
        f=lambda X,Y: .016*r*max(0,1-(X/(W*.42))**2)*ss(-.5,.2,Y)+(ex(X,Y) if ex else 0)
        u=1. if sub is None else sub; s.sub(u,f)
        for o in s.oc: o.hide_render=u>.45
def gorrito(g,c1='#4a6fa0',c2='#f3e6c8',lado=1):
    """gorro de dormir"""
    if any(o.name.startswith('Mono') for o in g.cab.children): return g
    m=telaC('Gor'+c1,c1,c2,5); q=vac('Gorro',(0,.05,.0),g.cab); q.rotation_euler[0]=R(-12); loft('GorA',[(.56,.385,.345,0),(.56,.41,.37,0),(.63,.41,.37,0),(.63,.385,.345,0)],pinta('GorB','#fbf4e4',.95),q,40,tapa=False); tubo('GorT',[(0,0,.60),(0,.0,.74),(lado*.05,.03,.86),(lado*.20,.10,.92),(lado*.38,.14,.80),(lado*.43,.15,.62)],[.385,.33,.22,.13,.075,.045],m,q,nr=26,nu=26); esfera('GorP',(lado*.44,.155,.555),.075,pinta('GorB','#fbf4e4',.95),q,nu=18,nv=12); return g
TELAS=[('#b5503c','#f0d9a8'),('#4a6fa0','#e6e0cf'),('#7a5b8f','#f0e2c8'),('#d99a2f','#f7ecd0'),('#5f8a4f','#efe6cc'),('#c06a7a','#f6e6d8')]
def chente():
    """don Chente: viejito de bigote blanco y gorro de baño"""
    g=Muneco('Chente','#b97a52','#e9e4da','#7fb4c4',None,'#6b4630',1.12,1.05,bigote); g.cej[0][1].scale=g.cej[1][1].scale=(1.3,1.5,1.7); return g
def fila_camas(quien='bpcvwl',y=-4.2,t_=None):
    """los del pueblo acostados, de la cama más grande a la más chica; devuelve dict"""
    Q={}
    if 'b' in quien: Q['b']=Durm(berta(),-6.35,y+.35,0,.16,1.62,None,TELAS[2],.36,14,rul=.06)
    if 'p' in quien: Q['p']=Durm(panadero(),-4.45,y+.25,0,.16,1.42,None,TELAS[0],.33,8,rul=.10)
    if 'c' in quien: Q['c']=Durm(gorrito(chente(),'#4a6fa0'),-1.93,y+.12,0,.03,1.12,None,TELAS[1],.25)
    if 'v' in quien: Q['v']=Durm(gorrito(vecino(2,0,0),'#b5503c'),-.62,y+.05,0,.03,1.10,None,TELAS[4],.25)
    if 'w' in quien: Q['w']=Durm(vecino(3,0,0,alto=1.02),.70,y,0,.03,1.04,None,TELAS[3],.25)
    if 'l' in quien: Q['l']=Durm(lia(),1.98,y-.05,0,.03,1.0,None,('#3f8f8a','#f3e6c8'))
    return Q
# ---------------- utilería
def escoba_(): return escoba()
def taza(p=None,loc=(0,0,0),c='#e8564c',e=1.):
    g=vac('Taza',loc,p); g.scale=(e,)*3; m=pinta('Taz'+c,c,.35,.1,4,.2); loft('TazM',[(0,.050,.050,0),(.01,.062,.062,0),(.13,.070,.070,0),(.135,.064,.064,0),(.03,.055,.055,0),(.03,.002,.002,0)],m,g,30,tapa=False); toro('TazA',(.090,0,.07),.036,.011,m,g,(R(90),0,0),nu=20,nv=8); cil('TazC',(0,0,.105),.060,.004,mat('Cafe','#2a150c',.15,coat=1),g,bev=.001); return g
def horno(x,y,rz=0,z=.03):
    """horno de barro del panadero, con pan adentro"""
    g=vac('Horno',(x,y,z)); g.rotation_euler[2]=R(rz); b=wm('BarroH',lambda:RL.simple('BarroH','#b98a5e','#d6ad7e',3,.95,None,.6,.02).m); bl('HoB',(0,0,.32),(1.35,1.25,.64),piedra('PiedH','#968c7a','#b9ad94'),g,.04); loft('HoD',[(.64+.72*sn(a),.62*cs(a)**.8,.58*cs(a)**.8,0) for a in np.linspace(0,1.50,16)],b,g,44); poly('HoM',arco(.50,.40),.10,mat('HuecoV','#15110f',.95),g,(0,-.575,.66),b=.01); poly('HoA',arco(.64,.48),.07,b,g,(0,-.555,.65),b=.02); punto((0,-.75,.86),9,'#ff9a40',.08,g); esfera('HoF',(0,-.60,.72),(.16,.03,.05),mat('Llama','#ffb445',.5,em=14),g,nu=16,nv=10); cil('HoC',(.0,.22,1.40),.09,.34,b,g); return g
def panes(x,y,n=6,rz=0,z=.5,p=None):
    """tabla con panes, del más grande al más chico"""
    g=vac('Panes',(x,y,z),p); g.rotation_euler[2]=R(rz); L=.0
    for i in range(n): r=.17-.018*i; L+=2*r+.02
    bl('PaT',(0,0,-.02),(L+.10,.42,.04),madera('MadE','#c08548'),g,.01); X=-L/2; m=pinta('PanM','#d79a4e',.75,.25,6,.3)
    for i in range(n): r=.17-.018*i; esfera('PanB',(X+r,0,r*.50),(r,r*.86,r*.62),m,g,nu=26,nv=16); X+=2*r+.02
    return g
def patas_(x,y,w=.9): [bl('PaP',(x+q*w,y,.24),(.06,.36,.46),madera('MadE','#c08548'),None,.01) for q in(-1,1)]
def tina(x,y,rz=0,z=.03):
    """bañera con espuma"""
    g=vac('Tina',(x,y,z)); g.rotation_euler[2]=R(rz); m=mat('Enlo','#f6f3ea',.18,coat=1); A=[(.12,.30,.62,0),(.16,.38,.74,0),(.40,.46,.86,0),(.62,.50,.92,0),(.66,.55,.97,0),(.69,.55,.97,0),(.69,.49,.90,0),(.40,.42,.80,0),(.22,.32,.66,0),(.20,.02,.02,0)]; loft('TinB',A,m,g,56,tapa=False,exp=.92); la=mat('Laton','#d9a441',.3,metal=.9)
    for a in(-1,1):
        for b in(-1,1): tubo('TinP',[(a*.27,b*.50,.17),(a*.36,b*.58,.10),(a*.34,b*.60,.02)],[.05,.04,.045],la,g,nu=10)
    r=random.Random(3); es=mat('Espu','#ffffff',.55,sss=.2)
    for i in range(150):
        a=r.uniform(0,tau); q=r.random()**.5; X,Y=.42*q*cs(a),.80*q*sn(a); 
        if math.hypot(X/.36,(Y-.20)/.36)<1: continue
        esfera('Esp',(X,Y,.60+.10*(1-q)+r.uniform(-.02,.05)),r.uniform(.045,.105),es,g,nu=12,nv=8)
    return g
def cepillo(p,loc=(0,0,0),rot=(0,0,0)):
    g=vac('Cepillo',loc,p); g.rotation_euler=rot; bl('CeM',(0,0,.0),(.05,.03,.62),madera('MadE','#c08548'),g,.012); bl('CeC',(0,0,.34),(.09,.04,.20),madera('MadE','#c08548'),g,.012); [cil('CeP',((-.024+.024*i),-.045,.27+.028*j),.007,.055,mat('Cerda','#f6efe0',.8),g,rot=(R(90),0,0),nu=6) for i in range(3) for j in range(6)]; return g
MA={}
def puerta_marco(p=None,loc=(0,0,0),rz=0,rayas=6,roto=False,hoja=True,remiendo=False,alto=2.0):
    """el marco de la puerta de Lía, con las rayitas en el poste izquierdo"""
    g=vac('Marco',loc,p); g.rotation_euler[2]=R(rz); m=mad('MarcoL','#8a5a34','#b98250',.35); w=.98
    bl('MaP',(-w/2-.07,0,alto/2),(.15,.16,alto),m,g,.012); bl('MaP',(w/2+.07,0,alto/2),(.15,.16,alto),m,g,.012); bl('MaD',(0,0,alto+.075),(w+.36,.18,.15),m,g,.012)
    if hoja: h=vac('HojaL',(w/2,.0,0),g); MA['h']=h; mz_=mad('HojaL','#3f6f7f','#5f93a0',.35); bl('HoL',(-w/2,.02,alto/2),(w-.02,.06,alto-.02),mz_,h,.012); [bl('HoT',(-w/2+q*w*.23,-.02,zz),(w*.36,.03,hh),mz_,h,.01) for q in(-1,1) for zz,hh in((.50,.72),(1.42,.86))]; esfera('HoK',(-w+.10,-.06,1.0),.035,mat('Laton','#d9a441',.3,metal=.9),h,nu=14,nv=10)
    MA['ry']=[]; [MA['ry'].append(rayita(g,(-w/2-.07,-.083,z),k)) for k,z in enumerate(RAY[:rayas])]
    if remiendo:
        for z,a in((1.02,24),(1.20,-20)): bl('Rem',(-w/2-.07,-.10,z),(.09,.03,.42),madera('MadE','#c08548'),g,.008,(0,R(a),0)); [esfera('RemC',(-w/2-.07+q*.13*sn(R(a)),-.118,z+q*.13*cs(R(a))),.014,mat('Acero','#aab4bd',.3,metal=.9),g,nu=8,nv=6) for q in(-1,1)]
    return g
RAY=(.98,1.10,1.21,1.31,1.40,1.47,1.56)
def rayita(p,loc,k=0):
    q=vac('Raya',loc,p); m=mat('Lapiz','#2b2624' if k>=5 else '#5a4c42',.9); e=1.25 if k>=5 else 1.; o=tubo('RayM',[(-.055*e,0,.002*(-1)**k),(0,-.002,-.002),(.052*e,0,.003*(-1)**k)],.0052*e,m,q,nu=6); tubo('RayN',[(.062,0,.012),(.066,0,.030)],.0035,m,q,nu=5); return q
def lapiz(p=None,loc=(0,0,0),rot=(0,0,0),e=1.):
    g=vac('LapizG',loc,p); g.rotation_euler=rot; g.scale=(e,)*3; cil('LaM',(0,0,.13),.014,.20,pinta('LapA','#e8b437',.5),g,nu=6); cil('LaP',(0,0,.012),.002,.036,madera('MadR','#d3a066'),g,r2=.014,nu=10); cil('LaG',(0,0,.24),.015,.03,mat('Goma','#e88a90',.7),g,nu=10); return g
def llavero(p=None,loc=(0,0,0),e=1.):
    """aro con llaves; una enorme, la del campanario"""
    g=vac('Llavero',loc,p); g.scale=(e,)*3; la=mat('Laton','#d9a441',.3,metal=.9); fe=mat('Acero','#aab4bd',.3,metal=.9); toro('LlA',(0,0,0),.10,.011,la,g,(R(90),0,0),nu=36,nv=9); MA['gr']=vac('LlaveG',(0,0,-.095),g)
    toro('LgO',(0,0,-.075),.070,.017,la,MA['gr'],(R(90),0,0),nu=30,nv=10); cil('LgT',(0,0,-.36),.019,.44,la,MA['gr'],nu=14); bl('LgD',(.065,0,-.53),(.11,.022,.05),la,MA['gr'],.005); bl('LgD',(.055,0,-.45),(.09,.022,.04),la,MA['gr'],.005)
    MA['ch']=[]
    for i,a in enumerate((-52,-30,30,54)): q=vac('Llavec',(.10*sn(R(a)),-.006*(i-1.5),-.10*cs(R(a))),g); q.rotation_euler[1]=R(-a*.55); toro('LcO',(0,0,-.03),.028,.007,fe if i%2 else la,q,(R(90),0,0),nu=18,nv=6); cil('LcT',(0,0,-.125),.008,.14,fe if i%2 else la,q,nu=8); bl('LcD',(.018,0,-.18),(.034,.010,.024),fe if i%2 else la,q,.002); MA['ch'].append(q)
    return g
def sin_llaves(b): [setattr(o,'hide_render',True) for o in b.tor.children if o.name.split('.')[0] in('Lla','Lk','Lt')]; return b
def cuerda(pts,r=.013,nr=40,p=None): T_=Tubo('Cuerda',mat('Soga','#c9a46a',.9),p,nr,8,(1,20)); T_.pon(pts,[r]*len(pts)); return T_
def granos(ruta,n=1): pass
def grano(p=None,loc=(0,0,0)): return esfera('Maiz',loc,(.030,.022,.022),mat('Maiz','#ffbe2e',.4,em=.10),p,nu=12,nv=8)
def lata_calle(x,y,rz=152,z=.27,r=.225,L=.46): return lata(None,(x,y,z),r,L,(R(-90),0,R(rz)))
def cosas_fila(y=-3.3,olla_=True,cara=False):
    ropero(-2.05,y+1.7,24); mesa('#d98a3a',None,(-1.12,y+1.0,.02),(0,0,R(14)),(.95,.7,.74)); g=repisa(-.22,y+.10,8,caracolito=cara); silla('#3c6ea5',None,(.82,y+.05,.02),(0,0,R(4)),.95); olla(None,(1.40,y-.25,.03),.56); maceta(1.86,y-.45,.03,1.05,1); return g
def cosas_lejos():
    y=-3.0; ropero(-1.95,y+.75,14); mesa('#d98a3a',None,(-.28,y+.25,.02),(0,0,R(6)),(.95,.7,.74)); repisa(.98,y-.25,0,e=.92); silla('#3c6ea5',None,(1.90,y-.60,.02),(0,0,R(-8)),.95); olla(None,(2.30,y-1.08,.03),.44); maceta(2.42,y-1.55,.03,1.0,1)
def en_cama(x=-1.12,y=-4.95,rz=14):
    c=Cama(x,y,rz,1.05,1.75,('#3f8f8a','#f3e6c8'),bulto_piernas,-.03,almo=((0,.755,.70),(.36,.075,.17)),z=.03); return c,lia_cama(c)
def negro(K,t,a,b=None):
    """funde a negro bajando la exposición"""
    if t>=a: EXA[0]=NEG['ex']-11*ss(a,b or a+.12,t)
    else: EXA[0]=NEG['ex']
NEG={'ex':.8}
def main(): B3.main()
def hq(id_,q,t):
    """boca de q: solo suena mientras habla esa persona"""
    return hb(id_,t) if any(f[0]==q and f[4]==id_ and f[1]-INI[id_]-.02<=t<=f[2]-INI[id_]+.05 for f in TI['frases']) else 0
def fr(id_,k=0): return voz(id_)[k]
def mundo_a_tor(g,p): bpy.context.view_layer.update(); return g.tor.matrix_world.inverted()@V(p)
def barre(g,E,fin,rz,t,m1=1.15,m2=.80,amp=.22,f=1.1,inc=.16,lado=-.13,corre=.34):
    """barre: fin = centro del barrido en el piso (mundo)"""
    a=amp*sn(t*f*tau); c,s=cs(R(rz)),sn(R(rz)); fr_=V((s,-c,0)); la=V((c,s,0)); F=V(fin)+la*(a+corre); d=(fr_*inc+la*(a*.55+lado)+V((0,0,-.93))); escobazo(g,E,F,d,.98,m1,m2)
def mesita(x,y,rz=0,c='#d98a3a',dim=(1.3,.8,.80)): return mesa(c,None,(x,y,.03),(0,0,R(rz)),dim)
def arena_suelta(x,y,z,n=26,r=.6,sem=1):
    q=random.Random(sem); m=pinta('ArSu','#dcc394',.95,.15,9,.4); [esfera('ArSuE',(x+q.gauss(0,r*.5),y+q.gauss(0,r*.35),z),(q.uniform(.10,.30),q.uniform(.08,.22),q.uniform(.012,.030)),m,None,(0,0,q.uniform(0,3)),nu=18,nv=8) for _ in range(n)]
