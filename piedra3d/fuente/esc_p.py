import sys; from playa import *; from render import *
def curva(x0,y0,dx,largo,amp,sem=1,n=14,y_=1):
    """rastro que sale de la piedra hacia el fondo; el último punto es la piedra"""
    r=random.Random(sem); return [(x0+dx*(1-(i/(n-1)))**1.25+amp*sn(5.5*(1-i/(n-1))+sem)*(1-i/(n-1)),y0+y_*largo*(1-i/(n-1))**1.7) for i in range(n)]
def e1():
    RL.cielo(17,222,.115,.62,1.05,3.1,4.6,'#ffd9a8',col_nube=('#b7a9b8','#fff1de')); s=Suelo([([(26,150),(10,95),(-9,62),(-11,40),(1.5,25),(5.2,15.5),(1.2,9.2),(-2.5,5.2),(-1.9,1.7),(.2,-.2),(.42,-1.5),(.12,-2.3),(0,-2.6)],.66)],cen=(0,-2.6)); lejos(); islote(-120,520,46)
    t=tito().pon(0,-2.6,s.z(0,-2.6)-.004,-8,-5,2); t.parp(.30,.25); t.mira(-.05,.25); t.cejas(.2,-.55); t.hab(.25,.0,.30); 
    for i,(x,y,e) in enumerate(((-2.2,3,.16),(1.9,6,.2),(-1.1,-1.3,.05),(.95,-2.0,.035),(-3.8,12,.3),(4.4,16,.32))): piedrita(30+i,x,y,e,s)
    cam((-.34,-5.0,1.22),(.06,-2,.60),29,(0,-2.9,.35),4.5); return .8
def e2():
    RL.cielo(46,205,.11,.45,1.05,1.3,4.4,'#fff0d8'); s=Suelo([(curva(0,-2.6,-2.2,140,1.1,4),.98)],cen=(0,-3.0)); lejos(); islote(150,560,50)
    t=tito().pon(0,-2.6,s.z(0,-2.6)-.004,0,0,0,1.6); t.parp(.52,.35); t.mira(.62,-.05); t.cejas(-.9,.1); t.hab(-.75,0,.26); t.mata.location=(.255,.03,t.arriba(.255,.03)-.004); t.mata.rotation_euler=(R(8),R(62),0); t.mata.scale=(.8,)*3
    top=-2.6; g=Muneco('Turista','#e0a07a','#7a4a2c','#e8604c',tela('Haw','flores.png',(3,3)),'#6b5138',1.62,1.0,pelo_corto,None,None,lambda q:sombrero(q,1.0)); z=t.root.location[2]+t.top*1.6
    sh=pinta('Short','#c8b07a',.9); g.root.location=(0,-2.42,0); g.root.rotation_euler[2]=R(180); g.cad.location[2]=(z-.0)/1.62+.140
    for k in(-1,1): superel('Pompi',(k*.130,.02,-.015),(.190,.235,.130),sh,g.tor,2.3); g.pie(k,(k*.20,-.66,.0))
    g.cuerpo.data.materials[0]=tela('Haw','flores.png',(.5,.5)); g.mano(-1,(-.26,-.33,.16)); g.mano(1,(.26,-.33,.16)); g.cab.rotation_euler=(R(6),0,R(10))
    for k in(-1,1): g.pi[0 if k<0 else 1][1].o.data.materials[0]=sh
    superel('Pompi',(0,.01,-.01),(.262,.21,.112),sh,g.tor,2.3); bpy.context.view_layer.update()
    def toca(): bpy.context.view_layer.update(); f=lambda o: BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons]); b=f(t.o); return any(b.overlap(f(o)) for o in g.tor.children if o.name.startswith(('Pompi','Cuer')))
    while not toca(): g.cad.location[2]-=.006
    g.cad.location[2]+=.007; zt=g.cad.location[2]-.02
    for k,T1,_b in g.pi: T1.pon([(k*.15,-.10,zt),(k*.18,-.42,zt+.02),(k*.20,-.60,zt-.05),(k*.20,-.64,zt*.55),(k*.20,-.66,.13)],[.10,.10,.095,.09,.085])
    c=cuervo(); c.root.location=(.99,-3.12,s.z(.99,-3.12)); c.root.rotation_euler[2]=R(-62); c.root.scale=(1.35,)*3; c.cab.rotation_euler=(R(4),0,R(-8))
    cam((-.10,-7.2,.72),(.19,-2,1.10),32.5,(0,-3.0,.4),5); return .3
def e3():
    RL.cielo(7,238,.15,.75,1.05,5.2,4.4,'#ffb877',col_nube=('#b88aa0','#ffd9b0'),tinte='#ffe4d0'); s=Suelo([],cen=(0,-3.2)); lejos('#6b4640','#b98068',5200,'#d6a9a8',.75); islote(-190,620,54,7)
    r=rosa().pon(.02,-2.7,-.004,-10,0,-3,1.1); r.parp(.10,.12,.97); r.mira(-.25,.05); r.cejas(.35,-.25,-.25); r.hab(.95,0,.30)
    for i,(x,y,e) in enumerate(((1.5,1,.12),(-1.8,4,.2),(.8,-2.1,.04),(-.9,-2.0,.05),(3.4,12,.3))): piedrita(40+i,x,y,e,s)
    cam((.16,-4.95,.50),(.0,-2,.54),35,(0,-2.95,.35),3.6); return .75
def e4():
    RL.cielo(13,236,.17,.7,1.1,2.2,5.0,'#ffd6a4',col_nube=('#93a3c0','#fff0dc')); s=Suelo([(curva(0,-2.6,1.6,120,.9,3),.60)],cen=(0,-3.2),mojado=.55); lejos(bc='#c3c6d6'); islote(-150,540,48); charco()
    t=tito().pon(0,-2.6,s.z(0,-2.6)-.002,10,-3,3); t.parp(.0,.0); t.mira(.5,-.35); t.cejas(.9,-.5); t.hab(.7,.45,.26,.27)
    from shapely.geometry import LineString,Point; from shapely.affinity import scale as esh
    Q=s.T[0][2]; hueco=LineString([tuple(q) for q in Q[::12]]).buffer(.40,cap_style=2).union(esh(Point(0,-2.6).buffer(.45),1,.86))
    hielo(s,(0,5.),(11,12),hueco,cel=.62); cam((.26,-4.95,.82),(.02,-2,.50),30,(0,-2.8,.35),5); return .7
def e5():
    w=mundo('#33448c',.42); s=Suelo([(curva(-.32,-2.75,-2.4,150,1.2,6),.60),([(4.6,-.7),(3.0,-.95),(1.7,-1.35),(.62,-1.62)],.55)],cen=(0,-2.8)); lejos('#27243c','#4a4260',5200,'#26305e',.5); islote(110,560,50,osc=.12)
    cielo_noche(); sol((-.55,.62,-.60),1.9,'#a9bdff',1.2); luna_((-165,900,435),36)
    t=tito().pon(-.32,-2.75,s.z(-.32,-2.75)-.004,10,0,3); t.parp(1,.3); t.cejas(.1,-.2); t.hab(.2,.42,.15,.24,-.02,0)
    r=rosa().pon(.62,-1.62,s.z(.62,-1.62)-.004,-34,0,0,1); r.parp(.0,.0); r.mira(-.2,.35); r.cejas(.8,-.6); r.hab(.3,.0,.22)
    cam((.10,-5.2,.78),(.12,-2,.72),30,(-.2,-2.9,.35),5); return .95
def cielo_noche():
    w=D.worlds.new('WN'); lib.S.world=w; w.use_nodes=True; t=w.node_tree; g=G.__new__(G); g.t=t; bg=next(x for x in t.nodes if x.type=='BACKGROUND'); d=g.nd('ShaderNodeTexCoord').outputs['Generated']; z=g.eje(d,2); col=g.mz(g.rg(z,.0,.75),'#3b4f9a','#0a1033')
    v=g.nd('ShaderNodeVectorMath',{0:d,1:V((.62,-.10,.78)).normalized()},operation='DOT_PRODUCT').outputs['Value']; n=g.ru(d,3.4,8,.62); ban=g.rg(g.ma('ADD',g.ma('ABSOLUTE',v),g.ma('MULTIPLY',g.ma('SUBTRACT',n,.5),-.42)),.34,.0); col=g.mz(g.ma('MULTIPLY',ban,.55),col,'#8f8fd0'); col=g.mz(g.ma('MULTIPLY',g.ma('MULTIPLY',ban,g.rg(g.ru(d,7,8,.7),.50,.70)),.7),col,'#e9cfe0')
    for sc,th,k in((95,.045,1.),(210,.055,.55),(48,.026,1.6)):
        vv=g.nd('ShaderNodeTexVoronoi',{'Vector':d,'Scale':sc}); e=g.rg(vv.outputs['Distance'],th*1.6,th*.4,0,k); e=g.ma('MULTIPLY',e,g.rg(g.eje(vv.outputs['Color'],0),.45,.95,0,2.2)); a=g.nd('ShaderNodeVectorMath',{0:lin('#fff2dc')[:3],3:e},operation='SCALE').outputs[0]; col=g.nd('ShaderNodeVectorMath',{0:col,1:a},operation='ADD').outputs[0]
    t.links.new(col,bg.inputs[0]); bg.inputs[1].default_value=.75
def luna_(p,r): g=G('LunM'); c=g.mz(g.rg(g.ru(g.P,.035,5),.42,.62),'#fff6dc','#c9c2b4'); g.pon(g.b.inputs['Emission Color'],c); g.b.inputs['Emission Strength'].default_value=2.2; g.b.inputs['Base Color'].default_value=(0,0,0,1); esfera('Luna',p,r,g.m,nu=48,nv=30).visible_glossy=False
def corazon():
    c=lambda a: (.315*16*sn(a)**3,.315*(13*cs(a)-5*cs(2*a)-2*cs(3*a)-cs(4*a))+1.0); C=lambda a0,a1,n=16: [c(a0+(a1-a0)*i/(n-1)) for i in range(n)]
    y1,y0=c(0)[1],c(math.pi)[1]
    def liso(P,k):   # la ruta sin esquinas: se empareja y se promedia
        P=np.array(P,float); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; u=np.linspace(0,L[-1],600); Q=np.stack([np.interp(u,L,P[:,i]) for i in(0,1)],1); m=max(3,int(k/L[-1]*600)); E=np.r_[Q[:1].repeat(m,0),Q,Q[-1:].repeat(m,0)]; w=np.hanning(2*m+1); w/=w.sum(); Q=np.stack([np.convolve(E[:,i],w,'valid') for i in(0,1)],1); return [tuple(q) for q in Q[::14]]+[tuple(Q[-1])]
    A=liso([(-.52,y0+2.3),(-.52,y1-.6)]+C(-.62,-math.pi*.79,30),1.1); B=liso([(.52,y1-.5),(.52,y0+1.6),(.12,y0+.55)]+C(math.pi*.965,math.pi*.25,30),.75); w=.66
    return A,B,w
def e6():
    RL.cielo(27,250,.15,.3,1.,1.,6.2,'#ffd9a4')
    A,B,w=corazon()
    s=Suelo([(A,w),(B,w)],cen=(0,1),n=1500,unif=(16,26),monton=False); t=tito().pon(*A[-1],s.z(*A[-1])+.10,34,-20,0,1.8); r=rosa().pon(*B[-1],s.z(*B[-1])+.10,-24,-20,0,1.8)
    for q in(t,r): q.parp(.0,.0); q.mira(0,.75); q.cejas(.7,-.6); q.hab(.9,.35,.28,.27)
    for i in range(16): q=random.Random(i+3); x,y=q.uniform(-6,6),q.uniform(-12,13); (abs(s.alto(np.array([[x]]),np.array([[y]]))[0][0,0])<.0005 and min(math.hypot(x-t.root.location[0],y-t.root.location[1]),math.hypot(x-r.root.location[0],y-r.root.location[1]))>1) and piedrita(60+i,x,y,q.uniform(.05,.14),s)
    cam((0,-10.5,22),(0,.75,0),44.); lib.S.camera.data.dof.use_dof=False; return .45
if __name__=='__main__':
    q,sal,W,N=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); limpiar(); random.seed(1); ex=globals()['e'+q](); N or choca(); N and listo(sal,W,W*16//9,N,ex,'AgX - Punchy')
