"""La niña grande, su mano con dedos y su cuarto. El pueblo queda a su tamaño normal sobre la mesa."""
from antigua import *
from sets import tablas
import lib
E_=40.
class ManoG:
    """mano regordeta de niña: muñeca en el origen, antebrazo hacia +Z, dedos hacia -Z, palma hacia -Y, pulgar hacia +X*lado"""
    def __init__(g,e=2.6,lado=1,piel='#c8875a',vox=.045,largo=14):
        g.lado=lado; g.r=vac('ManoG'); g.r.scale=(e,)*3; g.e=e; P=wm('PielG',lambda:(lambda q:q.fin(q.mz(q.rg(q.ru(q.nd('ShaderNodeTexCoord').outputs['Object'],2.2,5),.35,.7),'#c07f54','#d2946a'),.52,q.bu(q.ru(q.nd('ShaderNodeTexCoord').outputs['Object'],34,5,.6),.16,.02),0,Subsurface_Weight=.12).m)(G('PielG'))); g.P=P
        g.me=D.meshes.new('ManoG'); g.o=D.objects.new('ManoGM',g.me); lib.S.collection.objects.link(g.o); g.o.parent=g.r; g.me.materials.append(P); q=g.o.modifiers.new('r','REMESH'); q.mode='VOXEL'; q.voxel_size=vox; q.use_smooth_shade=True; s=g.o.modifiers.new('s','SMOOTH'); s.factor=.6; s.iterations=9
        un=mat('UnaG','#e9b79c',.22,coat=.7); g.un=[esfera('UnaG',(0,0,0),(.078,.03,.10),un,g.r,nu=16,nv=10) for _ in range(5)]
        mg=mat('MangaG','#fff',.9,img=T+'rayas.png',esc=(1,1),bump=.5,bumpe=26); g.mg=mg; loft('PunoG',suaviza([(.02,.46,.36,0),(.06,.53,.43,0),(.34,.53,.43,0),(.40,.46,.37,0),(.44,.52,.43,0),(1.0,.58,.50,0),(largo,.62+.013*largo,.54+.013*largo,0)],40),mg,g.r,44,uvk=(1,1.1),tapa=False); g.pon()
    def pon(g,cur=(12,12,12,12),abr=0,pul=(35,30),doble=1.):
        """cur: doblez de cada dedo (índice..meñique) en grados; pul: (abre hacia el lado, dobla hacia la palma)"""
        v=[];F=[]; L=g.lado
        def ad(p,f): b=len(v); v.extend([tuple(q) for q in p]); F.extend([tuple(b+i for i in q) for q in f])
        def bola(c,r,nu=16,nv=10): r=(r,)*3 if not hasattr(r,'__len__') else r; ad([(c[0]+r[0]*sn(math.pi*j/(nv-1))*cs(tau*i/nu),c[1]+r[1]*sn(math.pi*j/(nv-1))*sn(tau*i/nu),c[2]+r[2]*cs(math.pi*j/(nv-1))) for j in range(nv) for i in range(nu)],[q[::-1] for q in rejilla(nu,nv)])
        def cap(a,b,ra,rb):
            a,b=V(a),V(b); n=max(2,int((b-a).length/(min(ra,rb)*.45))); [bola(a.lerp(b,k/n),ra+(rb-ra)*k/n,14,9) for k in range(n+1)]
        cap((0,0,.35),(0,0,-.15),.36,.36); bola((0,0,-.52),(.50,.27,.52),24,16); bola((.10*L,-.10,-.45),(.36,.24,.42)); bola((-.18*L,-.05,-.55),(.32,.25,.45))
        g.tip=[]
        for i,(x,lg,ra) in enumerate(((.33,.88,.142),(.11,.98,.148),(-.12,.92,.143),(-.33,.74,.126))):
            a=R(cur[i]); sp=(x*abr*.9); p=V((x*L,-.02,-.90+.10*abs(x)*(i==3))); an=a*.8
            seg=(.44,.32,.24); pr=p-V((0,0,-.25)); cap(pr,p,ra*1.1,ra*1.04); r0=ra
            for k,s in enumerate(seg): d=V((sn(R(8)*x*3+sp)*L,-sn(an),-cs(an))).normalized(); q=p+d*s*lg; cap(p,q,r0,r0*(.96 if k<2 else .90)); p=q; r0*=.96; u=an; an+=a*doble*(1. if k==0 else .7)
            g.tip.append(p); dn=V((0,cs(u),-sn(u))); g.un[i].location=p-d*.02+dn*(r0*.80); g.un[i].rotation_euler=(R(0)+(-u),0,0) if True else 0
        if pul[0]=='p': k=pul[1]; q=V((.62*L,-.12,-.62)).lerp(V((.40*L,-.50,-.74)),k); w=V((.86*L,-.22,-.98)).lerp(V((.33*L,-.76,-1.24)),k)
        else: a,b=R(pul[0]),R(pul[1]); d=V((sn(a)*L,-sn(b),-cs(a))).normalized(); q=V((.30*L,-.06,-.30))+d*.48; w=q+V((sn(a*.45)*L,-sn(b*1.3),-cs(a*.45))).normalized()*.38
        p=V((.27*L,-.08,-.30)); cap(p,q,.20,.165); cap(q,w,.165,.140); dd=(w-q).normalized(); nn=V((.25*L,-1,.1)); nn=(nn-dd*nn.dot(dd)).normalized(); g.un[4].location=w+nn*.112; g.un[4].rotation_euler=Matrix((nn.cross(dd),nn,dd)).transposed().to_euler(); g.punta=w
        g.me.clear_geometry(); g.me.from_pydata(v,[],F); g.me.update(); return g
def pellizca(g,k=1.):
    """índice y pulgar juntos (k=1) o abiertos (k=0); devuelve el punto del pellizco en coordenadas de la mano"""
    m=lambda a,b:a+(b-a)*k; g.pon((m(10,34),m(9,33),m(9,38),m(12,46)),.12*(1-k*.7),('p',k)); return (g.tip[0]+g.punta)/2
def cuelga(d,g,p,giro=0,bam=0,sale=-14):
    """Domingo colgado de la cola en el punto p de la mano"""
    if not hasattr(d,'gan'): d.gan=vac('Gan',(0,0,0)); d.esc=d.root.scale[0]
    M=g.r.matrix_world; e=d.esc; d.gan.location=M@V(p); d.gan.rotation_mode='QUATERNION'; d.gan.rotation_quaternion=(Matrix.Rotation(R(sale),3,'X')@Matrix.Rotation(R(bam),3,'Y')@Matrix.Rotation(R(giro),3,'Z')).to_quaternion(); Q=Euler((R(62),0,0)).to_matrix(); c=V((0,.60,.68))*e; d.root.parent=d.gan; d.root.rotation_euler=(R(62),0,0); d.root.location=-(Q@c)
def papel():
    """papel tapiz de cielo con nubes"""
    f=T+'papel.jpg'
    if not os.path.exists(f):
        from PIL import Image,ImageDraw,ImageFilter
        r=random.Random(5); im=Image.new('RGB',(2048,1536),(132,176,212)); d=ImageDraw.Draw(im)
        for i in range(16):
            x,y,e=(i%4)*512+r.randint(60,420),(i//4)*384+r.randint(80,280),r.uniform(.7,1.2)
            for dx,dy in((-2048,0),(0,0),(2048,0)):
                for a,b,q in((-75,10,42),(-30,-14,58),(28,-8,52),(74,12,38)): d.ellipse((x+dx+(a-q)*e,y+(b-q*.8)*e,x+dx+(a+q)*e,y+(b+q*.8)*e),fill=(244,240,228))
                d.rounded_rectangle((x+dx-112*e,y+4*e,x+dx+108*e,y+44*e),int(20*e),fill=(244,240,228))
        im.filter(ImageFilter.GaussianBlur(1.2)).save(f,quality=92)
    return mat('Papel','#fff',.92,img=f,esc=(1,1),bump=.15,bumpe=.4)
def carton(): return wm('CartonG',lambda:RL.simple('CartonG','#a27c52','#b98f62',.25,.95,None,.3,.05).m)
NI=[]
def juega(t):
    for i,(g,x) in enumerate(NI[:-2]): h=abs(sn(t*3.2+i*1.1)); g.root.location[2]=-6+9*h; [g.mano(s,(s*.40,-.05,.45+.4*h)) for s in(-1,1)]; g.boc(1.1,.6,.07)
    if NI: b,c=NI[-2:]; b.location=(-94+15*sn(t*1.6),150,56+18*abs(cs(t*1.6))); c.location=(-62+4*sn(t*1.2),182,96+5*sn(t*1.7)); c.rotation_euler[1]=R(18+10*sn(t*1.2))
def cuarto(lluvia=True,luz=1.,volc=True,ninos=False):
    """mesa, papel tapiz, ventana con lluvia, lámpara (el sol), yeso y muletas"""
    Z=-34; mp=papel(); W,PR,AL=150,112,130
    def pared(n,a,b,c,d,u,v): return malla(n,[a,b,c,d],[(0,1,2,3)],mp,None,[(0,0),(u,0),(u,v),(0,v)],False)
    # ventana en la pared del fondo a la izquierda: hueco
    vx0,vx1,vz0,vz1=-118,-44,16,92; y=PR; e=150.
    for a,b,c,d in((-W,vx0,Z,Z+AL),(vx1,W,Z,Z+AL),(vx0,vx1,Z,vz0),(vx0,vx1,vz1,Z+AL)): malla('ParF',[(a,y,c),(b,y,c),(b,y,d),(a,y,d)],[(0,1,2,3)],mp,None,[(a/e,c/e*1.33),(b/e,c/e*1.33),(b/e,d/e*1.33),(a/e,d/e*1.33)],False)
    for s in(-1,1): malla('ParL',[(s*W,-150,Z),(s*W,PR,Z),(s*W,PR,Z+AL),(s*W,-150,Z+AL)],[(0,1,2,3)],mp,None,[(0,Z/e*1.33),(262/e,Z/e*1.33),(262/e,(Z+AL)/e*1.33),(0,(Z+AL)/e*1.33)],False)
    malla('TechoG',[(-W,-150,Z+AL),(W,-150,Z+AL),(W,PR,Z+AL),(-W,PR,Z+AL)],[(0,3,2,1)],mat('TechoGm','#ece4d4',.95),None,None,False)
    malla('PisoG',[(-W,-150,Z),(W,-150,Z),(W,PR,Z),(-W,PR,Z)],[(0,1,2,3)],tablas('TabG',(3,3)),None,[(0,0),(1,0),(1,1),(0,1)],False)
    bl2=mat('BlancoG','#efe6d6',.55); mv=mat('MarcoVG','#f4eee2',.5)
    bl('ZocG',(0,PR-1.5,Z+6),(2*W,3,12),bl2,None,.4)
    for x in(vx0,(vx0+vx1)/2,vx1): bl('MarG',(x,PR-1,(vz0+vz1)/2),(4,5,vz1-vz0+4),mv,None,.6)
    for z in(vz0,vz0+(vz1-vz0)*.62,vz1): bl('MarG',((vx0+vx1)/2,PR-1,z),(vx1-vx0+4,5,4),mv,None,.6)
    bl('MarG',((vx0+vx1)/2,PR-6,vz0-3),(vx1-vx0+16,14,3.4),mv,None,.6)
    m=mat('CieloG','#b9cbd8',1,em=.95*luz); malla('AfueraG',[(-170,PR+80,-20),(0,PR+80,-20),(0,PR+80,130),(-170,PR+80,130)],[(0,1,2,3)],m,None,None,False).visible_shadow=False
    r=random.Random(4)
    for i in range(26): x=r.uniform(-140,-20); q=r.uniform(8,17); esfera('ArG',(x,PR+62,r.uniform(2,26)),(q,3,q),mat('ArGm','#7d9a86',1,em=.35),None,nu=16,nv=10)
    if ninos:
        NI.clear()
        for i,x in enumerate((-110,-78)): v=vecino([2,3][i],x,134+4*i,-6,0); v.root.scale=(30,)*3; NI.append((v,x))
        b=esfera('Pelota',(-84,156,50),6,mat('PelR','#e0483a',.35,coat=.5),None); c=vac('Cometa',(-62,182,96)); poly('ComP',[(0,-14),(9,3),(0,12),(-9,3)],.5,mat('ComA','#f2b63c',.8),c,b=.05); poly('ComQ',[(0,-14),(9,3),(0,3)],.7,mat('ComB','#2f7f7a',.8),c,b=.02); NI.extend([b,c]); area((-80,120,120),(-84,138,30),900000,50,'#fff2d8')
    if lluvia:
        go=mat('GotaG','#dfeaf0',.05,coat=1,em=.35)
        for i in range(150): x,z=r.uniform(vx0+3,vx1-3),r.uniform(vz0+3,vz1-3); l=r.choice([.5,.7,1,5,8]); esfera('GoG',(x,PR+.5,z),(.35,.3,.45*l),go,None,nu=8,nv=6)
    # cortinas
    ct=mat('CortG','#fff',.95,img=T+'cuadros.png',esc=(5,3),bump=.2,bumpe=2)
    for s in(-1,1):
        v=[];uv=[];K=40;J=10; x0=(vx0-9) if s<0 else (vx1+9); 
        for j in range(J):
            for i in range(K): u=i/(K-1); t=j/(J-1); v.append((x0-s*(1-u)*22*(1-.25*t),PR-9+2.4*sn(u*26),vz1+9-(vz1-vz0+20)*t)); uv.append((u*.6,t*1.6))
        malla('CorG',v,rejilla(K,J,False),ct,None,uv)
    cil('BarraG',((vx0+vx1)/2,PR-9,vz1+10),1.1,vx1-vx0+44,mat('LatonG','#b98a3c',.35,metal=.9),None,rot=(0,R(90),0))
    # mesa
    mm=mad('MesaG','#6b4024','#93603a',.1); bl('MesaG',(0,10.6,-1.75),(46,53,3.2),wm('MesaT',lambda:(lambda g:g.fin(g.mz(g.rg(g.ru(g.esc(g.P,(.05,1.1,1)),1,7,.65,.6),.3,.7),'#6e4326','#a06a3e'),.38,g.bu(g.ru(g.esc(g.P,(.05,1.1,1)),1,7,.65,.6),.3,.05),0,Coat_Weight=.25).m)(G('MesaT'))),None,.5)
    for a in(-1,1):
        for b in(-1,1): bl('PataG',(a*19.5,10.6+b*23,(Z-3)/2),(4,4,-Z-3),mm,None,.5)
    # lámpara: el "sol" del pueblo
    la=mat('LatonG','#b98a3c',.35,metal=.9); tubo('LamB',[(19.2,33.6,-.2),(27,42,30),(25,38,58),(12,28,72)],1.0,la,None,nu=12); cil('LamP',(19.2,33.6,.55),3.2,1.4,la,None); loft('LamC',[(-6.5,9.5,9.5,0),(-6.2,9.7,9.7,0),(3,4.2,4.2,0),(4.4,2.2,2.2,0)],mat('PantG','#d9563b',.45,coat=.4),None,40,loc=(10,26.5,71),rot=(R(14),R(-14),0),tapa=False); esfera('FocoG',(9.2,25.6,67.5),3.2,mat('FocoGm','#ffe9b8',.5,em=22*luz),None,nu=24,nv=14); punto((8.6,24.5,61),150000*luz,'#ffd49a',3)
    area(((vx0+vx1)/2,PR-10,(vz0+vz1)/2),(0,10,6),420000*luz,60,'#c4d8ea',62)
    # volcán de cartón pintado
    if volc:
        g=vac('VolCa',(-17.6,26.5,.05)); g.rotation_euler=(0,0,R(16)); bl('VolS',(0,1.1,1.2),(.35,2.0,2.4),carton(),g,.05); pts=[(-4.8,0)]+[(-4.8+4.8*u,8.6*u**1.5) for u in np.linspace(.1,.97,12)]+[(4.8-4.8*u,8.6*u**1.5) for u in np.linspace(.97,.1,12)]+[(4.8,0)]; poly('VolC',pts,.35,carton(),g,b=.05); poly('VolP',[(x*.985,z*.985+.06) for x,z in pts],.06,wm('VolPin',lambda:(lambda q:q.fin(q.mz(q.rg(q.eje(q.P,2),2.5,7),'#4f7a4c','#6f8792'),.95).m)(G('VolPin'))),g,(0,-.22,0),b=.01)
    # muletas
    mu=mad('Mule','#a87444','#c99663',.1)
    for k,x in enumerate((52,61)):
        g=vac('Mul',(x,PR-8,Z)); g.rotation_euler=(R(-9),R(4+3*k),0); g.scale=(E_*.62,)*3
        for s in(-1,1): tubo('MuB',[(s*.02,0,.02),(s*.09,0,.62),(s*.10,0,1.75)],.022,mu,g,nu=9)
        cil('MuT',(0,0,1.78),.055,.30,mat('EspG','#5b6b7a',.9),g,rot=(0,R(90),0),bev=.03); cil('MuA',(0,0,1.10),.020,.2,mu,g,rot=(0,R(90),0)); cil('MuG',(0,0,.02),.04,.07,mat('GomaG','#2b2826',.8),g)
def lia_g(e=E_,y=48,z=-17,x=0):
    """la misma Lía, sentada detrás de la mesa"""
    g=lia(); g.root.scale=(e,)*3; g.root.location=(x,y,z)
    for o in g.root.children_recursive:   # de cerca se le verían las aristas
        if o.type=='MESH' and o.name.split('.')[0] in('Fle','Tz','Tp','Laz','Mo','Cj','Nar','Man','Pul','Boca','Cuer','Buf','Rub','Br'): q=o.modifiers.new('sub','SUBSURF'); q.levels=q.render_levels=2
    return g
def yeso(g,pie=(.83,-.21,.17)):
    """pierna izquierda enyesada sobre un banco: yeso de color, pie hacia arriba con los dedos afuera"""
    ye=wm('YesoM',lambda:(lambda q:q.fin(q.mz(q.rg(q.ru(q.P,.5,6),.35,.7),'#58b3b5','#86d0cb'),.95,q.bu(q.ma('ADD',q.ma('MULTIPLY',q.ru(q.P,.6,6),.6),q.ru(q.esc(q.P,(1.1,.1,.1)),1,3)),.7,.5)).m)(G('YesoM'))); bn=mat('VendaB','#f3efe6',.95,bump=.5,bumpe=30); a=V((.115,-.05,.34))+V(g.cad.location)-V((0,0,.40)); b=V(pie); g.pie(1,tuple(b)); u=(b-a).normalized(); q=u.to_track_quat('Z','Y').to_euler()
    tp=[k for k in g.pi if k[0]==1][0]; tp[1].pon([a+V((0,0,.05)),a.lerp(b,.18),a.lerp(b,.40)],[.105,.10,.088]); tp[2].hide_render=True
    t=Tubo('Yeso',ye,g.root,20,26); t.pon([a.lerp(b,.34),a.lerp(b,.55),a.lerp(b,.82),b],[.118,.112,.096,.092]); toro('YesoO',tuple(a.lerp(b,.34)),.112,.024,bn,g.root,q,nu=30,nv=8); toro('YesoO',tuple(a.lerp(b,.68)),.100,.012,bn,g.root,q,nu=30,nv=8)
    # el pie: planta ancha hacia quien mira, punta abierta y los cinco dedos bien visibles
    gz=math.atan2(u.y,u.x); f=vac('PieY',tuple(b+u*.03),g.root); f.rotation_euler=(0,R(14),gz-R(34)); superel('YesoP',(0,0,.065),(.088,.118,.172),ye,f,2.8); superel('YesoP',(.012,0,.165),(.068,.134,.090),ye,f,2.6); toro('YesoO',(.010,0,.238),.088,.014,bn,f,(0,0,0),nu=34,nv=8,esc=(.70,1.40,1))
    for i,(y,r,h) in enumerate(((-.086,.042,.302),(-.032,.031,.300),(.016,.028,.292),(.058,.025,.282),(.093,.023,.270))): esfera('DedoP',(.010,y,h),(r*.95,r,r*1.45),g.P,f,nu=20,nv=14); esfera('UnaP',(-.010-r*.72,y,h+r*.55),(r*.30,r*.62,r*.60),mat('UnaPm','#e9b79c',.25,coat=.6),f,nu=12,nv=8)
    fl=mat('FlorY','#f4c23c',.6); [esfera('FlY',(.095,.030*cs(tau*k/5),.075+.030*sn(tau*k/5)),(.010,.021,.021),mat('FlorYb','#e8674a',.6),f,nu=12,nv=8) for k in range(5)]; esfera('FlY',(.100,0,.075),(.012,.017,.017),fl,f,nu=12,nv=8)
    co=mat('CoraY','#d8453a',.6); es=mat('EstrY','#f4c23c',.6)
    for k,(w,s,tp_) in enumerate(((.47,.036,0),(.60,.030,1),(.76,.032,0))):
        r=.112-.02*(w-.34)/.5; p=a.lerp(b,w)+V((0,-r,.012)); h=vac('Firma',tuple(p),g.root); h.rotation_euler=(R(12),R(14*(-1)**k),0)
        if tp_: estrella((0,0,0),s,es,h)
        else: esfera('Cor',(-s*.45,0,s*.45),(s*.62,.012,s*.62),co,h,nu=14,nv=10); esfera('Cor',(s*.45,0,s*.45),(s*.62,.012,s*.62),co,h,nu=14,nv=10); poly('CorP',[(-s*1.0,s*.32),(0,-s*.95),(s*1.0,s*.32)],.022,co,h,b=.002)
    bk=mad('BancoG','#7a4a2a','#a56d42',.1); zz=pie[2]-.092; x=pie[0]-.04; bl('Banco',(x,pie[1],zz-.03),(.36,.36,.06),bk,g.root,.02); cil('BancoP',(x,pie[1],(zz-.42)/2-.03),.05,zz+.36,bk,g.root); cil('BancoB',(x,pie[1],-.40),.14,.05,bk,g.root); return t
def silla_g(g):
    m=mad('SillaG','#8a4f2c','#b67a4a',.1)
    for s in(-1,1): bl('SiR',(s*.27,.43,.13),(.06,.06,1.10),m,g.root,.02)
    for z in(.36,.50,.63): bl('SiT',(0,.43,z),(.56,.04,.12),m,g.root,.02)
    bl('SiA',(0,.12,.20),(.60,.66,.07),m,g.root,.02)

def panadero():
    def go(g):
        pelo_corto(g); m=mat('GorroP','#f7f3ea',.95,bump=.4,bumpe=12); q=vac('GP',(0,.05,.60),g.cab); q.rotation_euler=(R(-8),R(5),0); loft('GPb',[(0,.31,.29,0),(.02,.325,.30,0),(.15,.325,.30,0),(.17,.31,.29,0)],m,q,40); [esfera('GPc',(.17*cs(tau*i/6),.15*sn(tau*i/6),.30),(.19,.18,.17),m,q,nu=20,nv=14) for i in range(6)]; esfera('GPc',(0,0,.36),(.22,.2,.17),m,q)
    g=Muneco('Pan','#a8693f','#1f1512',pinta('RopaP','#f1ebdf',.9,.05,3,.3),None,'#4a3426',1.2,1.35,go,None,None,None); loft('DelP',[(-.13,.345,.285,0),(-.06,.365,.297,0),(.08,.35,.285,0),(.16,.32,.262,0)],mat('DelP','#fff',.9,img=T+'cuadros.png',esc=(4,2)),g.tor,40)
    for s in(-1,1): tubo('BigP',[(s*.01,-.325,.232),(s*.08,-.335,.222),(s*.15,-.305,.205),(s*.20,-.27,.235)],[.018,.030,.022,.005],g.Pe,g.cab,nu=10)
    return g

def orienta(m,x=-50,z=180,y=0): m.r.rotation_mode='QUATERNION'; m.r.rotation_quaternion=(Matrix.Rotation(R(x),3,'X')@Matrix.Rotation(R(y),3,'Y')@Matrix.Rotation(R(z),3,'Z')).to_quaternion()
def papelito(img,p=None,w=.46,curva=.05):
    """hoja de cuaderno que mira a -Y, un poco curva"""
    g=vac('Papel_',(0,0,0),p); K=14;J=14; h=w*1.11; v=[];uv=[]
    for j in range(J):
        for i in range(K): a,b=i/(K-1)-.5,j/(J-1)-.5; v.append((a*w,curva*(a*a*2.2-.2)+.012*sn(b*7),b*h)); uv.append((a+.5,b+.5))
    o=malla('Hoja_',v,rejilla(K,J,False),mat('PA'+img,'#fff',.85,img=T+img+'.png'),g,uv); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.003; return g
