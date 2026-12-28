"""motor_e.py: lo común de El eco que tarda un año: calle a las cinco de la tarde, letras doradas y ollas."""
from motor_k import *
import motor_k as MK
BRAZ_E,TREN_E=MK._j('brazos_e.json'),MK._j('trenzas_e.json'); MK.BRAZ_K.clear(); MK.BRAZ_K.update(BRAZ_E); MK.TREN_K.clear(); MK.TREN_K.update(TREN_E)
YA=13.5; ORO='#ffcf4a'
def TARDE(hora=4.83,ex=.40,k=1.,elev=17,rot=158,vecinas=True):
    """calle completa con luz de las cinco; devuelve dict con reloj"""
    EXA[0]=ex; RL.cielo(elev,rot,.17*k,.50,1.05,2.,4.4*k,'#ffc98a',col_nube=('#c9a3a0','#ffe6c0'),tinte='#ffe6cc'); lib.S.world.cycles.sampling_method='MANUAL'
    C=calle(y0=-13,y1=30,hora=hora,vol=True,atras=True); return C
def fondo_sur():
    """para las tomas que miran hacia el sur: una casa y árboles cierran la calle"""
    m=_murE(); bl('CasaSur',(0,-16.5,2.0),(15,4,4.0),m,None,.04); poly('TechoF',[(-2.6,0),(2.6,0),(0,1.5)],15.8,tejaR(),None,(0,-16.5,4.0),(0,0,0),0) if 0 else tejas('Tejas',15.6,2.9,tejaR(),None,(0,-16.4,5.1),(R(24),0,R(180)),.22,.33,5); cal=AN_._mur('MuCal','#e9dfca','#f5eddc',None,peso=.7); y=-14.46
    for x in(-4.6,-1.7,1.7,4.6):
        if abs(x)<2: bl('VanoB',(x,y,1.55),(1.05,.08,1.35),mad('Marco','#5a3a26','#7d5638',.4),None,.02); bl('VidB',(x,y+.03,1.55),(.88,.06,1.18),vid(False),None,0); bl('RepB',(x,y+.10,.80),(1.35,.26,.11),cal,None,.01)
    bl('Hoja',(0,y,1.10),(1.0,.10,2.2),mad('Verde','#2f5a4a','#3f7560'),None,.01); bl('Cerco',(0,y-.02,2.32),(1.4,.12,.2),cal,None,.01); bl('Cornisa',(0,y+.05,3.92),(15,.3,.16),cal,None,.02)
    me=RL.arbol_malla('ArbA',5,5.2,RL.hojas('HArb','#2f5a22','#5c8234','#7a8f3c',1500),RL.simple('TArb','#5b4a38','#7d6a52',5),.20,7000)
    for x,y_,e in((-7,-22,1.5),(-2,-24,1.7),(4,-23,1.5),(9,-21,1.4),(-12,-19,1.3),(13,-18,1.2)): RL.clon(me,(x,y_,0),e,x)
    malla('SueloS',[(-60,-12.5,-.06),(60,-12.5,-.06),(60,-60,-.06),(-60,-60,-.06)][::-1],[(0,1,2,3)],RL.simple('PastoF','#5e6f3c','#83844e',.3,.95).m,None,None,False); empedrado(-14.4,-13,9)
def _murE(): return AN_._mur('MuSur','#cf9a5a','#dfb274','#8a5a3a',peso=.8)
def relleno_n(k=1.,y=3.): area((-1.2,y+3.5,4.2),(0,y-3.5,1.),330*k,4,'#ffd9b0'); area((2.8,y+1.5,1.4),(0,y-3.,1.),70*k,2,'#ffe6cc')
def rebota_sol(k=1.): area((-3.5,-6,5.5),(0,0,1),90*k,4,'#ffd9ae')
# ---------------- letras doradas
def orom(n='Oro',em=1.3,gas=True):
    def f():
        g=G('Oro'+n); P=g.P; r=g.ru(P,9,6,.65); nz=g.eje(g.nd('ShaderNodeTexCoord').outputs['Normal'],2); fr_=g.rg(nz,.55,.9); c=g.mz(fr_,'#7a3300',g.mz(g.rg(r,.35,.7),'#ffc000','#ffe040')); g.fin(c,.34,g.bu(g.ru(P,26,5),.35,.004),.25,Coat_Weight=.4); v=g.nd('ShaderNodeValue'); v.name='EM'; v.outputs[0].default_value=em; g.pon(g.b.inputs['Emission Color'],g.mz(fr_,'#5a1e00',g.mz(g.rg(r,.35,.7),'#ff9c00','#ffc400'))); g.pon(g.b.inputs['Emission Strength'],v.outputs[0]); return g.m
    return wm('Oro'+n,f)
def brillo_m(m,x): m.node_tree.nodes['EM'].outputs[0].default_value=x
class Letras:
    """palabras sólidas que flotan. filas: lista de textos; alto: tamaño de letra. Se leen desde -Y. pon(x,y,z,...)"""
    def __init__(s,filas,alto=.8,luz=60,n='Oro',ext=.09,fuente='LilitaOne-Regular.ttf',sep=.04,p=None):
        s.m=orom(n); s.g=vac('Letras',(0,0,0),p); s.L=[]; s.fo={}; s.alto=alto; H=len(filas)
        for j,f in enumerate(filas):
            x=0; R_=[]
            for ch in f:
                if ch==' ': x+=alto*.26; continue
                o=texto('Letra',ch,(0,0,0),alto*1.18,s.m,None,alto*ext,(0,0,0),fuente,'LEFT'); o.data.align_y='BOTTOM_BASELINE'; o.data.bevel_depth=alto*.022; o.data.bevel_resolution=2; bpy.context.view_layer.update(); b=[V(q) for q in o.bound_box]; a,c=min(q.x for q in b),max(q.x for q in b); q=vac('LetraV',(0,0,0),s.g); o.parent=q; w=c-a; o.location=(-(a+c)/2,-alto*.36,0); o.rotation_euler=(0,0,0); q.rotation_euler=(R(90),0,0); z=o.copy(); z.data=o.data.copy(); bpy.context.scene.collection.objects.link(z); z.data.materials.clear(); z.data.materials.append(pinta('LetraF','#3b1a08',.9)); z.data.offset=alto*.048; z.data.extrude=alto*.02; z.data.bevel_depth=0; z.location=o.location+V((0,0,-alto*(ext+.03))); s.fo[o]=z; R_.append((q,x+w/2,o)); x+=w+alto*sep
            W=x-alto*sep; s.L+= [(q,xx-W/2,((H-1)/2-j)*alto*1.02,j*7+i,o) for i,(q,xx,o) in enumerate(R_)]
        s.w=max(abs(q[1]) for q in s.L)*2+alto*.6; s.h=H*alto*1.02; s.pt=[punto((k*s.w*.3,-1.3,-.35),luz*.45,'#ffc04a',.35,s.g) for k in((-1,1) if s.w>1.5 else (0,))]; s.luz=luz*.45
        s.ch=[esfera('Chis',(0,0,-99),1,mat('ChisO','#ffd76a',.5,em=9),None,nu=6,nv=4) for _ in range(46)]; r=random.Random(5); s.cr=[(r.uniform(-1,1),r.uniform(-1,1),r.uniform(0,1),r.uniform(.4,1.)) for _ in s.ch]
    def pon(s,t,x,y,z,e=1.,rz=0,onda=1.,br=1.,des=0.,cola=1,sac=0.,apl=1.,chis=1.):
        """cola: hacia dónde quedan las chispas (+1 atrás en +Y, -1 en -Y); des 0..1 se deshace; sac: sacudida; apl: aplastado contra algo"""
        s.g.location=(x,y,z); s.g.rotation_euler=(0,0,R(rz)); s.g.scale=(e,)*3; brillo_m(s.m,.42*br); a=s.alto
        for l in s.pt: l.data.energy=s.luz*br*(1-des)
        for q,xx,zz,k,o in s.L:
            r=random.Random(k*3+1); u=ss(0,1,des*1.6-.6*r.random()); q.location=(xx+.02*a*sn(t*2+k)+des*r.uniform(-1,1)*a*.8*u,onda*a*.10*sn(t*2.6+k*.8)+r.uniform(-1,1)*a*u*.6,zz+onda*a*.07*sn(t*3.1+k*.9)+u*a*r.uniform(.2,1.)); q.rotation_euler=(R(90+onda*5*sn(t*2.2+k)+sac*22*sn(t*47+k*2)),R(sac*10*sn(t*39+k)),R(onda*4*sn(t*1.9+k*1.3))); f=max(.001,(1-u)); q.scale=(f,f,f*apl); o.hide_render=s.fo[o].hide_render=u>.97
        for o,(a1,b1,c1,d1) in zip(s.ch,s.cr):
            u=(c1+t*.55*d1)%1; k=(1-u)*min(1,u*8)*.022*a**.5*(1+des*1.5)*chis
            if k<.0012: o.location=(0,0,-99); continue
            o.location=V((x,y,z))+V((a1*s.w*.5*e+.1*sn(t*2+a1*9),cola*(.15+u*2.2)*a,(b1*s.h*.55-.25*u+des*u*.8)*e)); o.scale=(k,)*3
# ---------------- metal
def lata_m(): return mat('Alu','#aeb4ba',.32,metal=.95,bump=.25,bumpe=14)
def olla_en(g,e=.60,p=(0,-.66,.24),rx=-90):
    """olla en las dos manos, con el fondo hacia adelante"""
    o=olla(g.tor,p,e); o.rotation_euler=(R(rx),0,0); return o
def manos_olla(g,o,e=.60,ab=.03):
    p=o.location; [g.mano(s,(s*(.45*e+ab),p.y+.35*e+.0,p.z-.01),(s*.8,.25,-.5)) for s in(-1,1)]
def sarten(p=None,loc=(0,0,0),e=1.):
    g=vac('Sarten',loc,p); g.scale=(e,)*3; m=mat('HierroS','#3b3f46',.42,metal=.8,bump=.2,bumpe=20); loft('SaM',[(0,.02,.02,0),(0,.24,.24,0),(.02,.27,.27,0),(.07,.30,.30,0),(.075,.285,.285,0),(.03,.25,.25,0),(.02,.02,.02,0)],m,g,44,tapa=False); tubo('SaT',[(0,-.28,.06),(0,-.42,.085),(0,-.68,.10)],[.030,.022,.030],madera('MadE','#c08548'),g,nu=12); return g
def balde(p=None,loc=(0,0,0),e=1.,c='#8fb6c4'):
    g=vac('Balde',loc,p); g.scale=(e,)*3; m=mat('Zinc'+c,c,.35,metal=.75,bump=.2,bumpe=16); loft('BaM',[(0,.02,.02,0),(0,.19,.19,0),(.02,.20,.20,0),(.38,.27,.27,0),(.40,.285,.285,0),(.40,.26,.26,0),(.03,.18,.18,0),(.02,.02,.02,0)],m,g,44,tapa=False); [toro('BaA',(0,0,z),.205+.07*z/.4+.004,.008,m,g,nu=44,nv=6) for z in(.10,.30)]; return g
def tapita(p=None,loc=(0,0,0),e=1.,golpes_=30):
    """tapa chiquita con treinta golpes en la mitad de afuera; el lado de afuera mira a +Z"""
    g=vac('Tapita',loc,p); g.scale=(e,)*3; r=random.Random(11); D_=[]
    while len(D_)<golpes_:
        a=r.uniform(R(-80),R(80)); q=r.uniform(.03,.185); P_=(q*cs(a),q*sn(a))
        if all(math.hypot(P_[0]-b[0],P_[1]-b[1])>.026 for b in D_): D_.append(P_)
    v=[];K=110;J=44
    for j in range(J):
        rr=.20*j/(J-1)
        for i in range(K):
            a=tau*i/K; x,y=rr*cs(a),rr*sn(a); z=.045*(1-(rr/.2)**2)+.004*(rr>.19); z-=sum(.011*math.exp(-((x-b[0])**2+(y-b[1])**2)/.00011) for b in D_ if abs(x-b[0])<.03 and abs(y-b[1])<.03); v.append((x,y,z))
    m=mat('Tapa','#c3c8cc',.26,metal=.95); o=malla('TapM',v,rejilla(K,J),m,g); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.006; toro('TapB',(0,0,.002),.202,.009,m,g,nu=60,nv=8); cil('TapP',(0,0,.055),.010,.03,m,g); esfera('TapK',(0,0,.080),(.030,.030,.020),mat('Baq','#2a2422',.4,coat=.5),g,nu=18,nv=10); return g
def cuchara_no(): pass
def oidos(g,k=1.,apr=1.):
    """manos en las orejas, ojos apretados"""
    for s in(-1,1): a=V((s*.33,-.06,.06)); b=V((s*.445*(1 if g.w<1.3 else 1.06),-.03,.76)); g.mano(s,a.lerp(b,k),(s*1.,.2,-.3))
    g.cejas(-.3*k,.9*k); g.boc(-.6*k+.4*(1-k),.0,.055)
def corre_(g,t,f=3.6,l=.26): camina(g,t,f,l,.13,1,9,True)
def anillo_(t,t0,loc,n=26,r0=.3,v=5.,c='#ffe08a',eje='y',m_=[0]):
    """onda de chispas del golpe; se arma una vez y se llama con objetos ya hechos"""
class Golpe:
    def __init__(s,loc,n=60,c='#ffe08a',luz=260):
        r=random.Random(9); s.p=V(loc); s.o=[(esfera('Gch',(0,0,-99),1,mat('ChisB',c,.5,em=14),None,nu=6,nv=4),V((r.gauss(0,1),r.uniform(.1,1.2),r.gauss(0,1))).normalized()*r.uniform(2.,6.5),r.uniform(.012,.034),r.uniform(.35,.8)) for _ in range(n)]; s.l=punto(loc,0,'#ffd47a',.4); s.luz=luz*.45; s.a=toro('Aro',loc,1,.030,mat('AroL','#ffe9a8',.5,em=7),None,(R(90),0,0),nu=72,nv=8); s.a.hide_render=True
    def pon(s,t,t0,sen=1):
        q=t-t0; s.l.data.energy=s.luz*math.exp(-q*9) if q>=0 else 0; f=0<=q<.42; s.a.hide_render=not f
        if f: k=.35+4.2*(1-(1-q/.42)**2); s.a.scale=(k,k,max(.05,1-q/.42)); 
        for o,v,e,d in s.o:
            if 0<=q<d: o.location=s.p+V((v.x,v.y*sen,v.z))*q*(1-.5*q/d)+V((0,0,-3*q*q)); u=e*(1-q/d); o.scale=(u,u,u)
            else: o.location=(0,0,-99)
def foto_(loc,rz=0,e=1.,p=None):
    """la foto de los dos, en su marco"""
    g=vac('Foto',loc,p); g.rotation_euler[2]=R(rz); g.scale=(e,)*3; m=mad('MarcoF','#6b3f22','#a06a3a',.25); w,h=.62,.78; bl('FoF',(0,.0,0),(w,.02,h),mat('Pap','#efe0c0',.9),g,0); plano('FoI',(0,-.012,0),w-.06,h-.06,mat('FotoI','#fff',.55,img=T+'foto_eco.png'),g)
    for s in(-1,1): bl('FoM',(s*(w/2+.02),-.012,0),(.07,.055,h+.11),m,g,.012); bl('FoM',(0,-.012,s*(h/2+.02)),(w+.11,.055,.07),m,g,.012)
    return g
def julian():
    """don Julián, joven: pelo negro, bigote y sombrero"""
    g=Muneco('Julian','#b97a52','#2b1c18',pinta('Camisa','#f3ead8',.9),None,'#6b4630',1.26,1.12,bigote,None,None,None,1); sombrero(g,.92,.60,-8); return g
def silla_(x,y,rz=180,c='#3c6ea5',z=.03): return silla(c,None,(x,y,z),(0,0,R(rz)),.95)
def sienta(g,x,y,rz,z=.03,alto=None):
    """sentado en la silla de silla_(x,y,rz)"""
    e=g.root.scale[0]; h=.49*.95; g.root.rotation_euler[2]=R(rz); g.root.location=(x,y,z); g.cad.location[2]=(h+.11*e)/e
    a=R(rz); fx,fy=sn(a),-cs(a); g.root.location=(x+fx*.12,y+fy*.12,z)
    for s in(-1,1): g.pie(s,(s*.13*g.w,-.40/e**.5,0))
