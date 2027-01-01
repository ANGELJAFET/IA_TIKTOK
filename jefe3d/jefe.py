"""El jefe dormido: interior del carro de noche, el jefe y la puerta de la casa. jefe.py A|D|C ancho alto muestras hilos"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mundo_s import *
import vol,pelo_s; exec(compile(open(AQ+'/pelo_s.py').read().replace('brillo=.28','brillo=.04').replace('ru=.5,','ru=.8,'),'pelo_s','exec'),vars(pelo_s)); vol.pelo_mateo=pelo_s.pelo_serenata
EX.update(alerta=E(ci=.050,ce=.012,ex=1.16,ey=1.36,pu=.46,mx=-.95,mw=.050,mh=.0,mc=-.9,pel=.3),
 terror=E(ci=.062,ce=-.004,ex=1.24,ey=1.60,od=1.04,pu=.26,mx=-.55,mw=.078,mh=.034,mc=-.6,dt=1,pel=1.),
 duerme=E(ls=.90,li=.14,ey=.96,mw=.055,mc=-.75), habla=E(ls=.90,li=.14,ey=.96,ci=-.02,mw=.060,mh=.046,mc=-.5,le=.6), risa=E(ci=-.03,ce=.03,ls=.25,pu=.5,mw=.125,mh=.052,mc=1.0,dt=1),
 bravo=E(ci=-.058,ce=.030,ex=1.06,ey=1.08,ls=.10,la=.9,pu=.62,mw=.070,mh=.050,mc=-.8,le=.5))
ABR,SOLA,SOMB='#1f4a43','#123029','#1c2a2c'
def sombrero(K,c=(0,0,.10),rot=(14,0,0),w=.014,s=1.):
    """ala ancha y copa hundida; baja por delante con rot x positivo"""
    q=vac(K,c,rot,s); m=mat(SOMB,ru=.75,amb=.13,bump=.05,esc=40); ci=mat('#c8a24a',ru=.4,amb=.25,brillo=.6)
    n=72; v=[];f=[]; P=[(.27,.262,.0),(.36,.35,-.006),(.47,.455,.012),(.475,.46,.028),(.36,.35,.016),(.27,.262,.03)]
    for a,b,z in P:
        for i in range(n): t=tau*i/n; v.append((a*math.cos(t),b*math.sin(t),z+(.050*abs(math.cos(t))**3*(a>.4))-(.030*max(0,-math.sin(t))**2*(a>.4))))
    for j in range(len(P)-1):
        for i in range(n): k=(i+1)%n; f.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    obj(v,f,m,q,w); torre([(-.01,.292,.285),(.03,.290,.283),(.14,.268,.265),(.235,.240,.240),(.265,.205,.210),(.262,.14,.15),(.225,.05,.10)],m,q,w,ex=2.1); torre([(.018,.297,.290),(.075,.285,.279)],ci,q,w*.5,ex=2.1); return q
def anillo(T,m,s=1.): bola(m,(.030*s,.030*s,.030*s),mat('#2fe07a',em=.9,ru=.1),T,.007,n=14)
def abrigo(T,w=.014,alto=True,c=ABR,sol_=SOLA):
    """abrigo encima del tronco, con cuello parado"""
    m=mat(c,ru=.8,amb=.12,bump=.06,esc=40); d=mat(sol_,ru=.8,amb=.12)
    torre([(-.20,.262,.215),(.0,.258,.215),(.2,.275,.212),(.34,.262,.178),(.43,.16,.125)],m,T,w)
    for k in(-1,1):
        tubo([(k*.02,-.222,.02),(k*.06,-.222,.20),(k*.15,-.170,.37),(k*.15,-.05,.45)],[.03,.05,.055,.05],d,T,w*.8,n=12)
        if alto: lamina([(0,-.02),(.19,.02),(.20,.20),(.03,.14)] if k>0 else [(0,-.02),(-.19,.02),(-.20,.20),(-.03,.14)],d,vac(T,(k*.055,-.175,.345),(-8,0,k*26)),.045,w)
    [bola((.0,-.226,z),.020,mat('#c8a24a',ru=.3,amb=.25),T,.006,n=10) for z in(.03,.13)]
def hombre(p,e,rot=(-5,0,0),zs=.165,w=.014,**k):
    """el jefe: canas a los lados, barba corta gris, sombrero echado atrás y abrigo verde"""
    def ex(K,T,r):
        m=mat('#9a9ea8',ru=.7,amb=.16); [bola((s*.262,.045,.03),(.036,.12,.10),m,K,w*.7,n=18) for s in(-1,1)]
        bola((0,-.205,-.262),(.100,.075,.055),m,K,w*.8,n=20); abrigo(T,w); sombrero(K,(0,-.01,zs),rot,w)
    return persona(p,e,tipo='pay',piel=('#c08a66','#945f42'),ropa=ABR,ropa2=SOLA,pan='#262c36',zap='#17151d',pelo='#8b8f98',extra=ex,w=w,sh=.245,**k)
def volante(p,c,w=.013,r=.29):
    q=vac(p,c,(-62,0,0)); m=mat('#20242e',ru=.5,amb=.12,cap=.3); tubo([(r*math.cos(t),0,r*math.sin(t)) for t in np.linspace(0,tau,41)],.030,m,vac(q,(0,0,0),(0,0,0)),w,n=12,sua=False)
    for a in(200,340,90): tubo([(0,0,0),(r*math.cos(R(a)),0,r*math.sin(R(a)))],.026,m,q,w*.7,n=8)
    bola((0,0,0),(.085,.035,.085),m,q,w,n=20); return q
def asiento(p,x,y,c='#4a2b2f',w=.016,cab=True,an=.62):
    q=vac(p,(x,y,0),(-6,0,0)); m=mat(c,ru=.5,amb=.10,brillo=.5); d=mat('#33201f',ru=.5,amb=.08); caja((0,0,.80),(an,.17,.86),m,q,.08,w); [caja((k*an*.22,-.085,.80),(.018,.02,.70),d,q,0,0) for k in(-1,1)]
    if cab: [tubo([(k*.07,0,1.2),(k*.07,0,1.34)],.014,mat('#aab3c4',amb=.12),q,w*.5,n=8) for k in(-1,1)]; caja((0,0,1.42),(.36,.14,.21),m,q,.06,w)
    return q
def celular(p,c,rot=(0,0,0),s=1.,pant='#8ff0ff',em=1.5,lin=None):
    q=vac(p,c,rot,s); caja((0,0,0),(.17,.022,.33),mat('#14161d',ru=.3,amb=.1),q,.02,.009); caja((0,-.013,0),(.150,.004,.305),mat(pant,em=em,nie=False),q,.008,0); return q
def luces_ciudad(y=6,n=60,sem=4,am='#ffb54a',az='#5fd0e6'):
    g=np.random.default_rng(sem); M=[luzm(am,2.6),luzm(az,1.6),luzm('#ff5a48',1.6)]
    for i in range(n): bola((g.uniform(-5,5),y+g.uniform(0,6),g.uniform(.5,3.6)),g.uniform(.03,.075),M[int(g.choice(3,p=(.6,.28,.12)))],None,0,n=10)
def carro_dentro(tablero=True,w=.016):
    """carro visto desde el parabrisas; el chofer va a la derecha de la pantalla"""
    T_=mat('#20232e',ru=.6,amb=.10); G_=mat('#2b2f3c',ru=.7,amb=.10)
    asiento(None,.40,.36); asiento(None,-.40,.36) if False else None
    # asiento de atrás, techo y pilares
    c=mat('#4a2b2f',ru=.5,amb=.10,brillo=.5); d=mat('#33201f',amb=.08); caja((0,1.86,.66),(2.0,.24,.98),c,None,.09,w); [caja((x,1.735,.66),(.02,.02,.80),d,None,0,0) for x in(-.66,-.33,0,.33,.66)]; caja((0,1.45,.26),(2.0,.9,.3),c,None,.08,w)
    caja((0,.75,1.97),(2.3,2.9,.10),G_,None,.04,w); [tubo([(k*1.12,2.15,1.05),(k*.96,1.95,1.95)],.085,G_,None,w,n=12) for k in(-1,1)]; [tubo([(k*1.16,-.9,.95),(k*1.0,-.55,1.95)],.07,G_,None,w,n=12) for k in(-1,1)]; [tubo([(k*1.10,.62,.9),(k*1.02,.62,1.95)],.08,G_,None,w,n=12) for k in(-1,1)]
    [caja((k*1.15,.6,.45),(.12,3.2,.95),G_,None,.05,w) for k in(-1,1)]; caja((0,2.10,1.06),(2.1,.40,.10),G_,None,.03,w)
    if tablero: caja((0,-.98,.56),(2.4,.52,.50),T_,None,.12,w)
def noche(am='#3f6f86',fa=.18): niebla('#16323f',.02,.7); cielo([(0,'#1f4a5c'),(.25,'#123042'),(1,'#081420')],am,fa,1.,('#2a5a6a',.35),2.2,(1,1,3))
def mateo_maneja(e,cab=(0,0,0),alza=.1,mira=None,inc=0,der=None,**k):
    P=vac(None,(.40,.02,0)); H=.56; C=1.0; br=(brazo(-1,(.235,-.40,.275),.44),brazo(1,(.235,-.40,.275),.44))
    if der: br=(br[0],brazo(1,der,.44,polo=(.4,.3,-.9)))
    return persona(P,e,br=br,H=H,C=C,cab=cab,alza=alza,mira=mira,inc=inc,pies=((-.12,-.62,.0),(.12,-.62,.0)),rod=((-.13,-.42,.50),(.13,-.42,.50)),dedos=((.35,-.45,.55),(-.35,-.45,.55) if not der else (.75,-.55,.15)),palma=((.3,-.9,-.3),(-.3,-.9,-.3) if not der else (-.3,-.6,-.75)),w=.013,**k)
def imagen(f,em=1.):
    m=D.materials.new('Img'); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); t=N.new('ShaderNodeTexImage'); t.image=D.images.load(f); e=N.new('ShaderNodeEmission'); e.inputs[1].default_value=em; K.new(t.outputs[0],e.inputs[0]); K.new(e.outputs[0],o.inputs[0]); return m
def pantalla(p,f,a,h,y,em=1.):
    me=D.meshes.new('P'); me.from_pydata([(-a/2,y,-h/2),(a/2,y,-h/2),(a/2,y,h/2),(-a/2,y,h/2)],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(imagen(f,em)); o=D.objects.new('P',me); G.S.collection.objects.link(o); o.parent=p; return o
def bosque(y=4.,sem=5,n=34):
    g=np.random.default_rng(sem); m=mat('#1c2f35',amb=.05); h=mat('#173a38',ru=.9,amb=.05)
    for i in range(n):
        x=g.uniform(-5.5,5.5); yy=y+g.uniform(0,7); tubo([(x,yy,-.5),(x+g.uniform(-.2,.2),yy,2.6)],[g.uniform(.10,.20),.07],m,None,.02,n=8)
        for j in range(3): torre([(0,.75-.16*j,.75-.16*j),(.75,.03,.03)],h,vac(None,(x,yy,.9+.45*j+g.uniform(-.1,.1))),.02,n=14,ex=2)
def jefe_atras(e,x=-.34,cab=(6,-7,0)):
    B=vac(None,(x,1.24,.03),(0,-4,0)); T,K=hombre(B,e,H=.50,C=.94,cab=cab,br=(((-.36,-.10,.14),(-.085,-.30,.02)),((.36,-.10,.14),(.085,-.33,.04))),pies=((-.15,-.55,0),(.15,-.55,0)),rod=((-.15,-.45,.42),(.15,-.45,.42))); anillo(T,(.06,-.395,.055)); return T,K
def espejo(): caja((-.02,-.50,1.80),(.44,.05,.15),mat('#20242e',ru=.4,amb=.12),None,.04,.013); tubo([(-.02,-.48,1.86),(-.02,-.42,1.95)],.018,mat('#20242e',amb=.1),None,.01,n=8)
if __name__=='__main__':
    q=sys.argv[1]; W,H,n=map(int,sys.argv[2:5]); hi=int(sys.argv[5]) if len(sys.argv)>5 else 2; limpia(); G.vi=[]
    if q=='A':
        noche(); luces_ciudad(5.5,70); carro_dentro(); espejo(); volante(None,(.40,-.44,.80)); mateo_maneja('alerta',cab=(0,0,5)); jefe_atras('duerme')
        celular(None,(.0,-.95,.97),(-14,0,168),.8); tubo([(.0,-.93,.95),(.0,-.86,.90),(.0,-.90,.78)],.022,mat('#15181f',amb=.08),None,.009,n=8)
        area((.02,-.80,.86),(.38,0,1.15),8,'#7fe8ff',.35); area((2.4,-2.2,3.0),(.35,.1,1.2),120,'#ffae52',.5); area((-2.6,-1.4,2.4),(-.3,1.2,1.1),90,'#4fc3d8',1.2); area((-1.3,-1.0,1.7),(-.34,1.2,1.25),42,'#ffb65e',.3); area((.9,2.6,2.0),(0,.6,1.2),40,'#5ad0e0',.8)
        camara((-.02,-2.55,1.30),(.05,.4,1.16),38,roll=3,foco=2.6,f=5.6)
    if q=='D':
        niebla('#16323f',.0,.0); cielo([(0,'#1f4a5c'),(1,'#0b1c2a')],'#4a7f90',.20); F_=mat('#3f7f9c',ru=.8,amb=.16); B_=mat('#f4efe2',ru=.7,amb=.18); N_=mat('#05070b',ru=1,amb=0,brillo=0)
        for i in range(22):
            for x,l in (((-1.97,2.88),(2.16,2.88)) if i<13 else ((.1,7.),)): caja((x,.10,.09+i*.18),(l,.16,.172),F_,None,.012,.008)
        caja((0,-.9,-.10),(7,2.0,.20),mat('#8b8f96',ru=.8,amb=.12),None,.02,.02); caja((.1,-.62,.02),(1.0,.52,.03),mat('#7a4a2e',ru=1,amb=.14,bump=.3),None,.01,.01)
        [caja((.1+k*.57,0,1.12),(.12,.10,2.30),B_,None,.02,.014) for k in(-1,1)]; caja((.1,0,2.24),(1.26,.11,.12),B_,None,.02,.014); pass
        W_=mat('#c98a4a','#b87a3e',5,ru=.9,amb=.10,est=(6,1,1)); [caja((.1+k*.56,2.6,1.1),(.06,5.1,2.5),W_,None,0,.01) for k in(-1,1)]; caja((.1,2.6,2.28),(1.2,5.1,.06),mat('#7a5a3a',amb=.08),None,0,0); caja((.1,2.6,-.02),(1.2,5.1,.05),mat('#5e3c28',ru=.5,amb=.08),None,0,0); caja((.1,5.1,1.1),(1.2,.06,2.5),mat('#e7b56a',em=.55),None,0,0)
        h=vac(None,(-.39,.06,0),(0,0,76)); R_=mat('#c8392f',ru=.5,amb=.20); caja((.49,0,1.07),(.98,.06,2.12),R_,h,.015,.014); [caja((.49+x*.22,-.035,z),(.32,.02,a_),mat('#a62a24',ru=.5,amb=.16),h,.015,.007) for x in(-1,1) for z,a_ in((.50,.62),(1.45,.86))]; bola((.90,-.075,1.02),.045,mat('#f0c24a',ru=.2,brillo=.9,amb=.3),h,.010,n=14)
        s_=mat('#0a0d12',ru=1,amb=.0,brillo=0); P=vac(None,(.16,2.3,0)); bola((.035,0,1.50),(.145,.15,.185),s_,P,0,rot=(0,13,0),n=24); torre([(.30,.235,.16),(.70,.215,.15),(1.02,.225,.15),(1.20,.235,.15),(1.29,.16,.12),(1.36,.07,.07)],s_,P,0); [(tubo([(k*.10,0,.5),(k*.105,0,.03)],[.085,.07],s_,P,0,n=12),tubo([(k*.20,0,1.20),(k*.275,0,.92),(k*.27,-.02,.60)],[.070,.058,.046],s_,P,0,n=12)) for k in(-1,1)]
        area((.1,4.9,1.5),(.16,0,.4),170,'#ffc873',.35)
        caja((1.45,.0,1.45),(.95,.08,1.05),B_,None,.02,.014); caja((1.45,-.03,1.45),(.80,.05,.90),mat('#12202b',ru=.2,amb=.05,brillo=.8),None,.01,0); caja((1.45,-.06,1.45),(.03,.04,.90),B_,None,0,0); caja((1.45,-.06,1.45),(.80,.04,.03),B_,None,0,0)
        caja((-1.0,-.02,1.95),(.34,.06,.24),B_,None,.02,.012); texto('27',(-1.0,-.07,1.95),.19,mat('#1a1720',amb=.05))
        caja((.1,-.10,2.62),(.16,.16,.10),mat('#20242e',amb=.1),None,.02,.01); bola((.1,-.16,2.50),.10,luzm('#ffe3a0',2.6),None,.012,n=18)
        for x,c in((-1.25,'#e0a13a'),(1.35,'#c8693a')): torre([(0,.15,.15),(.26,.20,.20),(.28,.21,.21),(.30,.19,.19)],mat(c,ru=.7,amb=.15),vac(None,(x,-.45,0)),.014,ex=2); g=np.random.default_rng(int(x*10)%7); [tubo([(x+g.uniform(-.08,.08),-.45,.28),(x+d*.5,-.45-.08*abs(d),.55+g.uniform(0,.12)),(x+d,-.50,.62+g.uniform(0,.3))],[.03,.045,.006],mat('#3f9a5a',amb=.15),None,.009,n=8) for d in(-.28,-.16,0,.14,.27)]
        area((.1,-1.0,2.7),(.1,-.1,1.),38,'#ffd48a',.3); area((-3,-4,3),(0,0,1.2),70,'#5fb8d8',1.5); camara((.55,-5.6,1.0),(.16,0,1.30),43,roll=-4)
    if q=='C':
        noche('#3c7088',.13); bosque(4.6); carro_dentro(); espejo(); volante(None,(.40,-.44,.78)); mateo_maneja('terror',cab=(0,-3,-6),alza=.8,der=(.572,-.21,.300)); jefe_atras('habla',-.24,(-2,0,6))
        caja((1.085,-.16,.97),(.03,.40,.17),mat('#15181f',amb=.06),None,.02,.010); tubo([(1.065,-.33,.965),(1.02,-.30,.965),(1.02,-.02,.965),(1.065,.0,.965)],.024,mat('#cdd6e4',ru=.2,brillo=1.,amb=.2),None,.008,n=10)
        area((-1.3,-3.2,1.5),(.15,.5,1.2),330,'#eefaff',.12); area((2.6,1.4,2.2),(.4,.1,1.2),70,'#4fb0d8',.8); area((-2.4,1.2,1.8),(-.3,1.2,1.2),55,'#4fb0d8',.8)
        camara((.50,-2.62,1.24),(.43,.4,1.15),35,roll=-4)
    for m_ in D.materials:
        if m_.name.startswith('Cara'): [setattr(n_.inputs['Specular IOR Level'],'default_value',.08) for n_ in m_.node_tree.nodes if n_.type=='BSDF_PRINCIPLED']
    saca(f'/root/w/o/{q}.png',W,H,n,hi)
