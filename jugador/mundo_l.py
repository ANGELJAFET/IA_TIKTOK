"""Los lugares del largo: feria (con trampas que se abren), cocina, afuera (carpa, camino, casita)."""
from feria import *; import gente_f as F_
from plano import Dib,elip,blob,curva,tubo
from shapely.geometry import box,Polygon,LineString
import bmesh
def texto3(tx,loc,rot,alto,m,padre=None,ex=.012):
    c=D.curves.new('Tx','FONT'); c.body=tx; c.font=D.fonts.load(os.path.join(A0,'LilitaOne-Regular.ttf'),check_existing=True); c.size=alto; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=ex; c.materials.append(m); o=D.objects.new('Tx',c); G.S.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.parent=padre; return o
texto3.f=None
def translucido(n,c,a,f=1.):
    if n in G.mats: return G.mats[n]
    m=D.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); e.name='EM'; e.inputs[0].default_value=(*lin(c),1); e.inputs[1].default_value=f; t=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); x.name='MX'; x.inputs[0].default_value=a; K.new(t.outputs[0],x.inputs[1]); K.new(e.outputs[0],x.inputs[2]); K.new(x.outputs[0],o.inputs[0]); G.mats[n]=m; return m
class Lugar:
    """figuras planas con memoria de mallas, sombras, foco y luz general"""
    def arma(w):
        w.pool=[]; w.np=0; w.vacia=D.meshes.new('Vacia'); w.vacia.use_fake_user=True; w.cache={}; w.tmp=[]; w.spool=[]; w.ns=0; w.luces=[(o.data,o.data.energy) for o in D.objects if o.type=='LIGHT']; w.fondo=None; w.lk=1.
        W=G.S.world.node_tree.nodes; w.bgs=[(n,n.inputs[1].default_value) for n in W if n.type=='BACKGROUND']
        w.cono=[]; 
        for k in range(3):
            n=28; v=[(0,0,0)]+[(math.cos(tau*i/n),math.sin(tau*i/n),-1) for i in range(n)]; o=obj('Cono',v,[(0,1+i,1+(i+1)%n) for i in range(n)],translucido('Luz%d'%k,'#fff0b0',.10,1.)); d=obj('Disco',[(math.cos(tau*i/n),math.sin(tau*i/n),0) for i in range(n)],[tuple(range(n))],translucido('LuzD%d'%k,'#fff0b0',.34,1.)); l=foco((0,0,9),(0,0,0),0,'#fff3cf',26,.2); [setattr(q,'visible_shadow',False) for q in(o,d)]; w.cono.append((o,d,l))
    def limpia(w):
        for q in w.pool: q.hide_render=True
        for q in w.spool: q.hide_render=True
        w.np=w.ns=0
        for q in w.pool: q.data=w.vacia
        for m in w.tmp: D.meshes.remove(m)
        w.tmp=[]
        for o,d,l in w.cono: o.hide_render=d.hide_render=True; l.data.energy=0; l.hide_render=True
    def malla(w,d,eps=.0005):
        v,t,c=d.malla(eps); me=D.meshes.new('Mu'); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.astype(np.float32).ravel()); me.loops.add(len(t)*3); me.loops.foreach_set('vertex_index',t.ravel()); me.polygons.add(len(t)); me.polygons.foreach_set('loop_start',np.arange(len(t))*3); a=me.color_attributes.new('col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32).ravel()); me.update(); return me
    def fig(w,d,x,y,z=0.,esc=1.,girar=0.,key=None,lejos=False,som=1.,plano=False,ey=None,suelo=0.):
        """d = Dib o función que lo hace; key = guarda la malla"""
        if key is not None and key in w.cache: me=w.cache[key]
        else:
            d=d() if callable(d) else d
            if not d.it: return
            me=w.malla(d)
            if key is not None: w.cache[key]=me; me.use_fake_user=True
            else: w.tmp.append(me)
        if w.np>=len(w.pool):
            o=D.objects.new('Fig',me); G.S.collection.objects.link(o); o.visible_shadow=o.visible_diffuse=o.visible_glossy=False; w.pool.append(o)
        o=w.pool[w.np]; w.np+=1; o.data=me; o.hide_render=False; m=w.mpn if lejos else w.mp
        if not me.materials: me.materials.append(m)
        elif me.materials[0]!=m: me.materials[0]=m
        ex=esc if not hasattr(esc,'__len__') else esc[0]; ez=esc if not hasattr(esc,'__len__') else esc[1]
        r=w.cam.matrix_world.to_3x3()@V((1,0,0)); r.z=0; r.normalize(); u=V((0,0,1)); n=r.cross(u); o.matrix_world=Matrix.Translation((x,y,z))@Matrix((r,u,n)).transposed().to_4x4()@Matrix.Rotation(R(girar),4,'Z')@Matrix.Diagonal((ex,ez,ex,1))
        if som and z>-.05+suelo:
            if w.ns>=len(w.spool): s=sombra_c('#1a0614',.62); w.spool.append(s)
            s=w.spool[w.ns]; w.ns+=1; s.hide_render=False; a=max(.35,1-(z-suelo)*.35); s.location=(x,y+.02,suelo+.012); s.scale=(.50*ex*som*a,.25*ex*som*a,1)
        return o
    def alumbra(w,x,y,z=0.,r=1.0,alto=9.,k=0,c='#fff0b0',f=1.,desde=None):
        o,d,l=w.cono[k]; a=V(desde) if desde else V((x,y-1.,alto)); b=V((x,y,z)); o.hide_render=d.hide_render=l.hide_render=False; L=(b-a).length; q=min(1,max(0,((w.cam.matrix_world.translation-b).length-3.0)/1.2)); o.hide_render=q<=0; o.matrix_world=Matrix.Translation(a)@(b-a).to_track_quat('-Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((r,r,L,1)); d.location=(x,y,z+.016); d.scale=(r,r*.8,1)
        for n in('Luz%d'%k,'LuzD%d'%k): G.mats[n].node_tree.nodes['EM'].inputs[0].default_value=(*lin(c),1)
        G.mats['Luz%d'%k].node_tree.nodes['MX'].inputs[0].default_value=.014*f*q; G.mats['LuzD%d'%k].node_tree.nodes['MX'].inputs[0].default_value=.34*f; l.data.energy=1500*f; l.data.color=lin(c); l.location=a; l.rotation_euler=(b-a).to_track_quat('-Z','Y').to_euler()
    def luz(w,k,fig=None):
        """luz general; fig = cuánto se oscurecen los dibujos"""
        if abs(k-w.lk)>1e-4 or fig is not None:
            w.lk=k; ambiente(k); [setattr(d,'energy',e*k) for d,e in w.luces]; [setattr(n.inputs[1],'default_value',e*k) for n,e in w.bgs]
        f=(.25+.75*min(1,k)) if fig is None else fig; [tinte(m,(1,1,1),f) for m in(w.mp,w.mpn)]
# ------------------------------------------------------------ feria
PALO=(5.6,9.0); ALTO=9.6; MAQ=(0,17.5); EMQ=1.9; PTA=(-6.2,30.0)
class FeriaL(Feria,Lugar):
    def __init__(w):
        w.t_={}; Feria.__init__(w,(),palo=PALO,filas=((1.5,9.3,10.5,1.3),(11.5,10.6,12.5,1.5),(15.5,11.0,11.5,1.6))); w.puertas(); w.arma(); w.focos=[o for o in D.objects if o.name.startswith('Bola') and o.data.materials and o.data.materials[0].name.startswith('Foco')]
    def piso(w,ab):
        L=w.LADO; m=[mat('Tab%d'%k,c1,c2,1.1,.25,(1,7,1),amb=.07) for k,(c1,c2) in enumerate((('#a8492a','#c86a35'),('#d99c4e','#e8b56a')))]; w.mt=m; bor=mat('Junta','#4a1c22',amb=.12); hoy=mat('Hoyo','#2a0d20',amb=.10,nie=False); luz=mat('HoyoL','#7a2a3a','#3a1024',.6,0,amb=.35,nie=False); hier=mat('Bisagra','#e8b23c',amb=.3)
        obj('Base',[(-40,-22,-6),(40,-22,-6),(40,48,-6),(-40,48,-6)],[(0,1,2,3)],hoy); w.zona=[(i,j) for i in range(-5,6) for j in range(-4,5)]; jun=[]
        for i in range(-9,10):
            for j in range(-10,18):
                x,y=i*L,j*L
                if (i,j) in w.zona:
                    e=vac('Tr',(x,y,0)); fijo=[caja((s*(L/2-.03),0,-1.5),(.06,L,3.),luz,e) for s in(-1,1)]+[caja((0,s*(L/2-.03),-1.5),(L,.06,3.),luz,e) for s in(-1,1)]+[caja((s*(L/2),0,.012),(.09,L+.09,.035),bor,e) for s in(-1,1)]+[caja((0,s*(L/2),.012),(L+.09,.09,.035),bor,e) for s in(-1,1)]+[caja((s*(L/2-.05),q*.5,.03),(.16,.22,.03),hier,e) for q in(-1,1) for s in(-1,1)]
                    ho=[]
                    for s in(-1,1): h=vac('H',(s*(L/2-.02),0,0),e); caja((-s*(L/4-.012),0,-.05),(L/2-.024,L-.045,.10),m[(i+j)%2],h); ho.append((h,s))
                    j_=obj('Jt',[(x-L/2,y-L/2,-.11),(x+L/2,y-L/2,-.11),(x+L/2,y+L/2,-.11),(x-L/2,y+L/2,-.11)],[(0,1,2,3)],bor); w.t_[(i,j)]=(fijo,ho,j_); [setattr(f,'hide_render',True) for f in fijo]; continue
                caja((x,y,-.08),(L-.045,L-.045,.16),m[(i+j)%2],b=0); jun.append((x,y))
        v=[];f=[]
        for x,y in jun: b=len(v); v+=[(x-L/2,y-L/2,-.10),(x+L/2,y-L/2,-.10),(x+L/2,y+L/2,-.10),(x-L/2,y+L/2,-.10)]; f.append((b,b+1,b+2,b+3))
        obj('Junta',v,f,bor); g=np.random.default_rng(3); cm=[mat('Conf%d'%k,c,amb=.5) for k,c in enumerate(COL)]; w.ap={}
        for k in range(150):
            x,y=g.uniform(-14,14),g.uniform(10,18); obj('cf',[(-.05,-.03,0),(.05,-.03,0),(.05,.03,0),(-.05,.03,0)],[(0,1,2,3)],cm[k%6],loc=(x,y,.006),rot=(0,0,g.uniform(0,6)))
    def trampas(w,d):
        """d = {(i,j): 0..1}; lo que no esté queda cerrado"""
        for q in set(w.ap)|set(d):
            k=d.get(q,0.)
            if q not in w.t_ or w.ap.get(q,0.)==k: continue
            fijo,ho,j_=w.t_[q]; [setattr(f,'hide_render',k<=0) for f in fijo]; j_.hide_render=k>0
            for h,s in ho: h.rotation_euler=(0,R(-s*92*k),0)
        w.ap={q:k for q,k in d.items() if k>0}
    def puertas(w):
        x,y=PTA; ma=mat('Mad',''); r=mat('PuRoja','#b3243a','#8f1a30',2,.2,(6,1,.5),amb=.16); o=mat('Oro',''); cr=mat('PBl',''); neg=mat('Negro','#120616',amb=.05)
        def marco(x,c,a=1.0,h=2.5): [caja((x+s*(a/2+.10),y,h/2),(.20,.22,h+.1),ma) for s in(-1,1)]; caja((x,y,h+.12),(a+.42,.24,.24),ma)
        marco(x,0,1.3); caja((x,y+.35,1.25),(1.3,.04,2.5),neg); w.pu=[]
        for s in(-1,1): h=vac('Pu',(x+s*.65,y,0)); caja((-s*.325,0,1.25),(.63,.07,2.46),r,h,b=.01); caja((-s*.33,-.045,1.75),(.42,.03,.9),mat('PuR2','#d8455a',amb=.16),h); caja((-s*.33,-.045,.65),(.42,.03,.8),mat('PuR2',''),h); bola((-s*.56,-.08,1.15),.05,o,h,2); w.pu.append((h,s))
        # letrero chiquito
        caja((x,y-.12,3.02),(1.9,.06,.34),cr,b=.01); texto3('Repartidores, por abajo',(x,y-.165,3.02),(math.pi/2,0,0),.18,mat('Tinta','#7a1f2c',amb=.10))
        # clóset de escobas y ventana pintada
        cx=x+4.2; marco(cx,0,1.2); caja((cx,y+.75,1.25),(1.2,.05,2.5),neg); [caja((cx+s*.6,y+.4,1.25),(.05,.75,2.5),mat('Clo','#5a3040',amb=.12)) for s in(-1,1)]; cl=[mat('Pel%d'%k,COL[k],amb=.3) for k in range(6)]
        for k in range(5): xx=cx-.42+.21*k; cil((xx,y+.45,1.15),.022,1.5,ma); cil((xx,y+.45,.28),.13,.42,cl[k],r2=.05)
        cil((cx+.1,y+.3,.16),.18,.32,cl[2],r2=.22); w.clo=vac('Clo',(cx-.6,y,0)); caja((.6,0,1.25),(1.18,.07,2.46),mat('PuVerde','#1f7f76','#176058',2,.2,(6,1,.5),amb=.16),w.clo,b=.01); bola((1.05,-.08,1.15),.05,o,w.clo,2)
        w.vx=x-4.4; d=Dib(.03); d.f(box(-.8,-.6,.8,.6),'#7cc4ee'); d.f(elip(.35,.25,.17,.17),'#fff3b0',0); d.f(blob([(-.8,-.6),(-.5,-.25),(-.1,-.35),(.3,-.15),(.8,-.4),(.8,-.6)]).intersection(box(-.8,-.6,.8,.6)),'#6ccc42',0); [d.l(P,.035,'#8a4a2a') for P in([(-.8,0),(.8,0)],[(0,-.6),(0,.6)],[(-.8,-.6),(.8,-.6)],[(-.8,.6),(.8,.6)],[(-.8,-.6),(-.8,.6)],[(.8,-.6),(.8,.6)])]; d.l([(-.6,-.62),(-.6,-.85)],.02,'#7cc4ee'); dib3(d,w.mpn,(w.vx,y+.2,1.7),(math.pi/2,0,0))
        caja((w.vx,y+.5,2.5),(3.4,.05,5),mat('LonaC',''))
        # escotilla con escalera, junto a la puerta
    def abre(w,k=0.,clo=0.):
        for h,s in w.pu: h.rotation_euler=(0,0,R(s*(-1)*-95*k*(1 if s>0 else 1)))
        w.clo.rotation_euler=(0,0,R(-100*clo))
# ------------------------------------------------------------ cocina de abajo
class Cocina(Lugar):
    def __init__(w):
        limpiar(); random.seed(3); niebla('#3a4a6a',.006,.25); w.mp=mat_plano(False); w.mpn=mat_plano(True); az=[mat('Az%d'%k,c,amb=.10) for k,c in enumerate(('#d8d2bc','#7fa8a2'))]; L=1.0
        for q in(0,1):
            v=[];f=[]
            for i in range(-13,13):
                for j in range(-8,14):
                    if (i+j)%2==q: b=len(v); v+=[(i,j,0),(i+1,j,0),(i+1,j+1,0),(i,j+1,0)]; f.append((b,b+1,b+2,b+3))
            obj('Piso',v,f,az[q])
        pa=mat('Pared','#c98a5a','#b8764a',1.2,.2,amb=.10); zo=mat('Zoc','#f0dcb4',amb=.12); mv=mat('Verde','#2f8f86',amb=.12); me=mat('Metal','#b9c2cf',amb=.16); ma=mat('Mad','#8a4a2a','#a8623a',1.5,.2,(1,1,6),amb=.14); pl=mat('Plato','#fbf7ec',amb=.30); pl2=mat('Plato2','#9fd3e8',amb=.26); mu=mat('Mugre','#b5793a',amb=.2)
        PX=8.6   # puerta de salida en la pared de atrás
        for x0,x1 in((-13,PX-.8),(PX+.8,13)): caja(((x0+x1)/2,14,2.6),(x1-x0,.2,5.2),pa); caja(((x0+x1)/2,13.86,.7),(x1-x0,.1,1.4),mv)
        caja((PX,14,3.95),(1.6,.2,2.5),pa); [caja((s*13,3,2.6),(.2,22,5.2),pa) for s in(-1,1)]; [caja((s*12.86,3,.7),(.1,22,1.4),mv) for s in(-1,1)]; caja((0,3,5.25),(26,22,.1),mat('Techo','#7a4a3a',amb=.08)); [caja((0,y,5.05),(26,.25,.3),ma) for y in(-4,0,4,8,12)]
        # noche tras la puerta
        w.noche=[obj('Cie',[(PX-9,24,-1),(PX+9,24,-1),(PX+9,24,9),(PX-9,24,9)],[(0,1,2,3)],mat('Noche','#26346a',em=1.1,nie=False)),bola((PX+.45,23.4,3.3),.55,mat('Luna','#fff6cf',em=1.6,nie=False),None,3)]; obj('Pasto',[(PX-9,14.1,-.02),(PX+9,14.1,-.02),(PX+9,24,-.02),(PX-9,24,-.02)],[(0,1,2,3)],mat('Pasto','#2f5a4a',amb=.25)); w.ps=vac('Ps',(PX-.8,14,0)); caja((.8,0,1.35),(1.58,.09,2.68),mat('PuR','#b3243a','#8f1a30',2,.2,(6,1,.5),amb=.16),w.ps,b=.01); [caja((PX+s*.88,13.95,1.4),(.16,.3,2.8),ma) for s in(-1,1)]; caja((PX,13.95,2.86),(1.95,.3,.16),ma); caja((PX,13.82,3.2),(2.3,.06,.42),zo,b=.01); texto3('Salida de repartidores',(PX,13.775,3.2),(math.pi/2,0,0),.21,mat('Tinta','#7a1f2c',amb=.1)); w.PX=PX
        # mesas largas con torres de platos
        g=np.random.default_rng(2)
        def torre(x,y,z,n,e=None):
            for k in range(n): cil((x+g.uniform(-.02,.02),y+g.uniform(-.02,.02),z+.025+.045*k),.17,.035,(pl,pl2)[int(g.random()<.25)],e,n=16,r2=.21)
            if g.random()<.6: bola((x,y,z+.045*n+.02),.10,mu,e,2,(1.2,1,.35))
        for x,y,l in((-5.2,10.6,8.5),(3.2,10.6,5.0),(-7.5,6.2,4.4),(6.4,6.6,4.0)):
            caja((x,y,.45),(l,.9,.9),mv); caja((x,y,.93),(l+.15,1.05,.08),me,b=.01)
            for k in range(int(l/.52)): 
                if g.random()<.78: torre(x-l/2+.35+.52*k,y+.12+g.uniform(-.1,.1),.97,int(g.integers(5,24)))
        for k in range(16): torre(-11.6+g.uniform(-.7,.7),2+k*.62,0,int(g.integers(18,52)))
        for k in range(12): torre(11.7+g.uniform(-.6,.6),2.4+k*.7,0,int(g.integers(12,46)))
        # montaña de peluches
        cl=[mat('Pel%d'%k,c,amb=.24) for k,c in enumerate(COL)]; bl=mat('PBl','#fff0d2',amb=.3); neg=mat('Ojo','#140a1c',amb=.05); w.mont=(-9.0,-1.0)
        def oso(x,y,z,m,s=1.,rz=0.,rx=0.):
            e=vac('Oso',(x,y,z)); e.scale=(s,)*3; e.rotation_euler=(rx,0,rz); bola((0,0,.17),.19,m,e,2); bola((0,-.04,.44),.155,m,e,2); [bola((q*.11,-.02,.57),.06,m,e,1) for q in(-1,1)]; [bola((q*.055,-.17,.47),.022,neg,e,1) for q in(-1,1)]; bola((0,-.17,.40),.05,bl,e,1); [bola((q*.17,-.06,.22),.075,m,e,1) for q in(-1,1)]; [bola((q*.10,-.14,.05),.08,m,e,1) for q in(-1,1)]; return e
        w.oso=oso
        for k in range(150): r=2.6*math.sqrt(g.random()); a=g.uniform(0,tau); oso(-8.6+r*math.cos(a),4.2+r*.8*math.sin(a),max(0,1.75*(1-r/2.6)-.1)+g.uniform(0,.1),cl[int(g.integers(6))],g.uniform(.9,1.5),g.uniform(-.7,.7),g.uniform(-.3,.3))
        # cabezas de piñata en la pared
        w.cab=[]
        for k in range(17):
            x=-11.4+1.12*k; 
            if abs(x-PX)<1.4 or x>12.4: continue
            d={0:F_.burrito,1:F_.gallo,2:F_.estrella}[k%3](0,k); dib3(d,w.mpn,(x,13.70,3.45+.10*(k%2)),(math.pi/2,0,0),1.15); bola((x,13.8,4.10),.05,me,None,1)
        # lámparas y escalera
        for x,y in((-5,8),(3,8),(-1,2.5),(6.5,3.2),(-7.5,3)): cil((x,y,4.4),.02,1.6,neg); cil((x,y,3.55),.42,.30,mat('Lamp','#e0463c',amb=.25),r2=.10); bola((x,y,3.42),.13,mat('Foco','#fff0b8',em=2.6,nie=False),None,2); punto((x,y,3.15),260,'#ffd59a',.5)
      
        w.esc=[]; 
        for k in range(12): caja((-10.6+.42*k,-2.2,3.75-.33*k),(.44,1.7,.08),ma)
        cielo('#2a2a3f','#3a3048',.3,'#ffc79a',.42); punto((0,-6,4),420,'#ffe2b8',1.5); punto((PX,17,3),120,'#a9c4ff',1.); w.cam=camara_nueva(); w.arma()
    def puerta(w,k): w.ps.rotation_euler=(0,0,R(105*k))
# ------------------------------------------------------------ afuera, de noche
class Afuera(Lugar):
    """carpa en (0,26); camino por x=0 hacia la cámara; casita en (60,0); recuerdo de la cama en (120,0)"""
    def __init__(w):
        limpiar(); random.seed(8); niebla('#2b3a78',.006,.55); w.mp=mat_plano(False); w.mpn=mat_plano(True); ps=mat('Pasto','#2c5a4c','#3a7058',.5,.3,amb=.22); cam=mat('Camino','#8a6a5a','#a07c66',.8,.3,amb=.20)
        obj('Suelo',[(-160,-60,0),(260,-60,0),(260,160,0),(-160,160,0)],[(0,1,2,3)],ps); obj('Cam',[(-2.6,-60,.01),(2.6,-60,.01),(2.2,16,.01),(-2.2,16,.01)],[(0,1,2,3)],cam); w.rayas=[]
        for k in range(26): w.rayas.append(caja((0,-56+k*2.8,.02),(.14,1.1,.01),mat('Raya','#f2dca0',amb=.35)))
        g=np.random.default_rng(4); hi=mat('Hierba','#3f7f5c',amb=.25); pi=mat('Piedra','#6a6f8c',amb=.2); w.mov=[]
        for k in range(150):
            x=g.uniform(3.2,20)*(1 if g.random()<.5 else -1); y=g.uniform(-30,60); o=cil((x,y,.16),.16,.34,hi,n=6,r2=.02) if g.random()<.75 else bola((x,y,.05),g.uniform(.15,.4),pi,None,1,(1,1,.6)); w.mov.append(o)
        for k in range(26):
            a=g.uniform(-1.3,1.3); r=g.uniform(60,95); x,y=r*math.sin(a),r*math.cos(a); cil((x,y,1.2),.3,2.4,mat('Tronco','#4a3040',amb=.1),n=8); bola((x,y,3.8),g.uniform(1.8,2.8),mat('Copa','#23523f',amb=.2),None,2)
        a_=mat('LonaR','#c8283a','#a81c33',.5,.15,amb=.42); b_=mat('LonaC','#f2d19c','#e3b678',.5,.15,amb=.42); w.carpas=[]
        def carpa(cx,cy,R_,H1,H2,z0=0.,falda=True):
            n=28; e=vac('Carpa',(cx,cy,z0)); P=lambda i,z,r:(r*math.sin(tau*i/n),r*math.cos(tau*i/n),z)
            for q,m in((0,a_),(1,b_)):
                v=[];f=[]
                for i in range(q,n,2):
                    A=([(0,R_)] if falda else [])+[(H1,R_),(H1+(H2-H1)*.30,R_*.62),(H1+(H2-H1)*.62,R_*.30),(H2,.12)]; b=len(v)
                    for z,r in A: v+=[P(i,z,r),P(i+1,z,r)]
                    f+=[(b+2*k,b+2*k+1,b+2*k+3,b+2*k+2) for k in range(len(A)-1)]
                obj('L',v,f,m,padre=e); v=[];f=[]
                for i in range(1-q,n,2): b=len(v); v+=[P(i,H1+.05,R_*1.03),P(i+1,H1+.05,R_*1.03)]+[P(i+1-k/8,H1-.10*(H1 if falda else 3)-.12*(H1 if falda else 4)*math.sin(math.pi*k/8)**.7,R_*1.03) for k in range(9)]; f.append(tuple(range(b,b+11)))
                obj('O',v,f,m,padre=e)
            fo=bola((0,0,-99),.16 if falda else .08,mat('Foco','#fff0b8',em=2.6,nie=False),None,1)
            for i in range(n):
                for k in range(7): u=k/7; z=H1+(H2-H1)*(1-(1-u)**.62)*.98; r=R_*(1-u)**1.35+.1; i%2==0 and copia(fo,P(i,z-.1*math.sin(math.pi*u),r*1.02),p=e)
            cil((0,0,H2+.5),.05,1.2,mat('Mad','#8a4a2a',amb=.2),e); w.ban=obj('Ban',[(0,0,H2+1.05),(1.1,0,H2+.8),(0,0,H2+.55)],[(0,1,2)],a_,padre=e); return e
        w.cp=carpa(0,30,13,5.2,15); punto((0,14,5),2600,'#ffcf8f',1.5); caja((0,17.05,1.6),(2.6,.3,3.2),mat('Boca','#ffcf6a',em=1.2,nie=False)); 
        # casita de doña Tencha con la carpa de techo
        x=60; pa=mat('Adobe','#e59a6a','#d98656',1.,.2,amb=.26); ma=mat('Mad','')
        [caja((x+s*1.95,6,1.3),(2.3,.2,2.6),pa) for s in(-1,1)]; caja((x,6,2.35),(1.8,.2,.5),pa); caja((x,6,.45),(1.8,.2,.9),pa); [caja((x+s*3.0,8,1.3),(.2,4.2,2.6),pa) for s in(-1,1)]; caja((x,10,1.3),(6.2,.2,2.6),mat('Adentro','#f2c27a',amb=.55)); [caja((x+s*.92,5.88,1.5),(.10,.1,1.3),ma) for s in(-1,1)]; [caja((x,5.88,.88+1.24*k),(1.95,.12,.10),ma) for k in(0,1)]; caja((x+2.1,5.86,1.0),(.95,.08,2.0),mat('PuAz','#3b7fc4',amb=.25)); punto((x,8,2.2),160,'#ffd08a',.4); w.techo=carpa(x,8,6.4,2.7,7.4,0,False); punto((x,1,4),700,'#ffdca8',1.)
        for k in range(5): bola((x-4+k*.35,4.5+.2*(k%2),.22),.28,hi,None,1)
        # recuerdo: la cama bajo la gotera
        x=120; caja((x,3.2,2),(9,.2,4.4),mat('Pared2','#6a7fb0','#5c70a2',1.5,.2,amb=.22)); caja((x,0,-.05),(9,7,.1),mat('Piso2','#7a5a52',amb=.16)); caja((x,1.2,.42),(3.0,1.7,.36),ma); caja((x,1.2,.68),(2.9,1.6,.22),mat('Colch','#f3e9d2',amb=.25),b=.05); caja((x-1.45,1.2,.95),(.12,1.7,1.5),ma); caja((x+2.4,2.4,.5),(.7,.6,1.),ma); cil((x+2.4,2.4,1.25),.24,.34,mat('Lamp2','#ffd98a',em=1.3),r2=.14); punto((x+2.3,1.4,1.8),60,'#ffd08a',.3); punto((x-1,-3,3.4),190,'#a9c0ff',1.); d=Dib(.02); d.f(box(-.55,-.5,.55,.5),'#26346a'); d.f(elip(.2,.15,.13,.13),'#fff6cf',0); d.l([(0,-.5),(0,.5)],.03,'#8a4a2a'); d.l([(-.55,0),(.55,0)],.03,'#8a4a2a'); dib3(d,w.mpn,(x-2.9,3.05,2.3),(math.pi/2,0,0),1.2)
        cielo('#141c4a','#2a3a86',.75,'#6f86d8',.55); est=mat('Est','#ffffff',em=2,nie=False)
        for k in range(130): a=g.uniform(-1.2,1.2); e_=g.uniform(.10,.9); r=300; bola((r*math.sin(a)*math.cos(e_),r*math.cos(a)*math.cos(e_),r*math.sin(e_)),g.uniform(.3,.75),est,None,1)
        bola((-95,250,120),13,mat('Luna','#fff6cf',em=1.2,nie=False),None,3); sol(1.0,'#9fb4ff',(-.4,.7,-.8)); w.cam=camara_nueva(); w.arma()
    def rueda_camino(w,s):
        """el camino pasa bajo la moto (s metros)"""
        for k,o in enumerate(w.rayas): o.location.y=-56+((k*2.8+s)%72.8)
        for o in w.mov:
            if 'y0' not in o: o['y0']=o.location.y
            o.location.y=-30+((o['y0']+30+s)%90)
