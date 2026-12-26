"""El pez completo (rape abisal), por debajo de la isla, y la noche."""
from isla import *
def el(X,Y,Z_,c,r,rot=0.):
    x,y,z=X-c[0],Y-c[1],Z_-c[2]
    if rot: a=R(rot); x,z=x*cs(a)+z*sn(a),-x*sn(a)+z*cs(a)
    k0=np.sqrt((x/r[0])**2+(y/r[1])**2+(z/r[2])**2); k1=np.sqrt((x/r[0]**2)**2+(y/r[1]**2)**2+(z/r[2]**2)**2)+1e-6; return k0*(k0-1)/k1
def f_cuerpo(X,Y,Z_):
    d=el(X,Y,Z_,(-14,0,-19.5),(33,16.5,18.5),-4); d=sm(d,el(X,Y,Z_,(4,0,-15.),(15,14.5,13.6)),6.); d=sm(d,el(X,Y,Z_,(-2.2,0,-5.2),(21.5,17.2,6.6)),3.)
    d=sm(d,el(X,Y,Z_,(-46,0,-17),(16,4.6,7.5),-6),7.); d=sm(d,el(X,Y,Z_,(8.4,-10.4,-9.),(5.,3.6,4.2)),3.); d=sm(d,el(X,Y,Z_,(8.4,10.4,-9.),(5.,3.6,4.2)),3.)
    d=sm(d,el(X,Y,Z_,(6,0,-27),(16,12.5,9.)),7.); d=d+.32*ruidoN(X,Y,Z_)+.10*ruidoN(X*3.1,Y*3.1,Z_*3.1,2)
    d=smx(d,(X-(15.0+Z_*.60)-.018*Y*Y*0)*.86,1.3); d=smx(d,-el(X,Y,Z_,(16.,0,-9.5),(8.5,7.6,10.5),-31),1.2)     # la cara inclinada y el paladar hueco
    return smx(d,Z_+1.35,.5)
def rim(X): return -20.5+20.*np.clip((X-2.)/21.5,0,1)**1.45      # orilla de la quijada: de la comisura a la punta
QC,QR=(13.4,0,-12.6),(20.6,13.2,17.)
def f_quijada(X,Y,Z_):
    a=el(X,Y,Z_,QC,QR,4); b=el(X,Y,Z_,(13.4,0,-9.4),(14.6,10.7,16.8),6); d=smx(a,-b,1.0); d=d+.26*ruidoN(X,Y,Z_,1)+.08*ruidoN(X*3,Y*3,Z_*3,4); d=smx(d,Z_+.55,.6); return smx(d,(Z_-rim(X))*.74,1.1)
def aleta(n,base,rayos,m,mr,p=None,es=.16):
    """membrana entre rayos; rayos: lista de puntas"""
    B=[V(b) for b in base]; T=[V(t) for t in rayos]; J=14; v=[];N=len(T); K=(N-1)*6+1
    for j in range(J):
        u=j/(J-1)
        for i in range(K):
            q=i/6; a=min(int(q),N-2); w=q-a; b=B[a].lerp(B[a+1],w); t=T[a].lerp(T[a+1],w); fe=1-.20*sn(math.pi*w)*u; pnt=b+(t-b)*u*fe; pnt.y+=.35*sn(math.pi*w)*u*(1 if a%2 else -1); v.append(pnt)
    o=malla(n,v,rejilla(K,J,False),m,p); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=es
    for b,t in zip(B,T): tubo('RayA',[b,b.lerp(t,.5)+V((0,-.15,0)),t],[es*2.6,es*1.7,es*.5],mr,p,nr=18,nu=8)
def pez_f(sube=.5,brillo=1.):
    m=piel_pez(); superficie('PezC',f_cuerpo,(-66,-19,-41),(22,19,1),.62,m); superficie('PezQ',f_quijada,(-7,-15,-33),(36,15,1),.42,m)
    al=simple_('AletaM','#6a4a5c','#3a3f55'); mr=simple_('RayoA','#8a6a70','#5a4c58')
    aleta('Cola',[(-58,0,-13.6),(-58.6,0,-14.8),(-59,0,-16),(-59,0,-17.2),(-58.6,0,-18.4),(-58,0,-19.6)],[(-70,0,-2),(-74,0,-8.5),(-75.5,0,-14.5),(-75,0,-20.5),(-73,0,-27),(-68,0,-32.5)],al,mr)
    aleta('Lom',[(-33,0,-6),(-36,0,-7.2),(-39,0,-8.6),(-42,0,-10),(-45,0,-11)],[(-41,0,-1.5),(-46.5,0,-1.9),(-50.5,0,-3.9),(-53,0,-6.8),(-54,0,-9.6)],al,mr,es=.13)
    aleta('Pec',[(-13,-15.4,-15.5),(-13.6,-15.7,-17.2),(-14,-15.8,-19),(-14,-15.7,-20.8),(-13.4,-15.3,-22.6)],[(-24,-20.5,-10.5),(-27.5,-21.5,-16),(-28.5,-21.8,-21.5),(-27,-21.5,-27),(-23,-20.5,-31.5)],al,mr)
    aleta('Vent',[(-34,0,-32.5),(-37,0,-31.2),(-40,0,-29.6),(-43,0,-27.8)],[(-37,0,-41),(-42.5,0,-40.5),(-47.5,0,-37.6),(-51,0,-33.5)],al,mr,es=.13)
    # luces de la piel
    bm=mat('Biol','#59f0da',.5,em=5.5*brillo); r=random.Random(5)
    from mathutils.bvhtree import BVHTree
    o=D.objects['PezC']; me=o.data; c=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',c); bv=BVHTree.FromPolygons(c.reshape(-1,3).tolist(),[tuple(p.vertices) for p in me.polygons])
    def pega(x,z,rr):
        h=bv.ray_cast(V((x,-60,z)),V((0,1,0)))
        if h[0]: esfera('Bio',h[0]+h[1]*rr*.2,(rr,rr*.6,rr),bm,nu=14,nv=9)
    for i in range(26): u=i/25; pega(2-54*u,-12.5+3.2*sn(u*4.2)-4*u,.34-.18*u)
    for i in range(20): u=i/19; pega(-1-44*u,-22+2*sn(u*3+1)+1.5*u,.24-.10*u)
    for i in range(44): pega(r.uniform(-50,6),r.uniform(-32,-7),r.uniform(.06,.15))
    # dientes de arriba: por la orilla de la cara, apuntan a la quijada
    md=D.materials['Diente']
    for i in range(8):
        z=-3.4-1.95*i; x=15.0+z*.60-1.3
        for k in(-1,1):
            h=bv.ray_cast(V((x,k*60,z)),V((0,-k,0)))
            if not h[0]: continue
            H=(3.6,2.5)[i%2]*(1-.055*i); w=.46*(1-.04*i); loft('DieA',suaviza([(-1.4,w*1.1,w*1.1,0),(0,w*1.05,w,0),(H*.4,w*.76,w*.74,0,.05),(H*.7,w*.42,w*.42,0,.2),(H,.04,.04,0,.5)],22),md,None,18,loc=(x+.9,h[0].y-k*1.2,z),rot=(0,R(118),0))
def dientes_lado():
    """los dientes de los lados, bajo el agua, por la orilla de la quijada"""
    md=D.materials['Diente']; r=random.Random(21)
    for s in(-1,1):
        for i in range(8):
            x=4.6+1.95*i; z=float(rim(x)); q=1-((x-QC[0])/QR[0])**2-((z-QC[2])/QR[2])**2; y=s*(QR[1]*max(0,q)**.5-1.15); H=r.uniform(2.7,3.5)*(1.2 if i%2 else .78)*(.72+.05*i); w=.36+.03*i
            loft('DieL',suaviza([(-1.4,w*1.1,w*1.1,0),(0,w*1.05,w,0),(H*.4,w*.76,w*.74,0,-.05),(H*.7,w*.42,w*.42,0,-.2),(H,.04,.04,0,-.5)],22),md,None,18,loc=(x,y,z-.35),rot=(0,R(-38),0))
def simple_(n,a,b): return RL.simple(n,a,b,.5,.6,None,.5,.10).m
def noche_f(e=.30,luna=(38,24),luz=1.1,estre=1.,hor='#1c4358',alt='#050d1f'):
    """noche con estrellas y luna: luna=(rumbo desde +Y, altura)"""
    w=D.worlds.new('Noche'); lib.S.world=w; w.use_nodes=True; t=w.node_tree; g=G.__new__(G); g.t=t; bg=next(x for x in t.nodes if x.type=='BACKGROUND'); d=g.nd('ShaderNodeTexCoord').outputs['Generated']; z=g.eje(d,2)
    co=g.mz(g.rg(z,-.02,.55),hor,alt); az,ev=R(luna[0]),R(luna[1]); sv=V((sn(az)*cs(ev),cs(az)*cs(ev),sn(ev))); dt=g.ma('MAXIMUM',g.nd('ShaderNodeVectorMath',{0:d,1:tuple(sv)},operation='DOT_PRODUCT').outputs['Value'],0.)
    vl=g.nd('ShaderNodeTexNoise',{'Vector':g.esc(d,(1.4,1.4,3)),'Scale':1.7,'Detail':8,'Roughness':.62}).outputs[0]; co=g.mz(g.ma('MULTIPLY',g.rg(vl,.5,.78),.5),co,'#2f5a78')
    def st(sc,a,b,k): q=g.nd('ShaderNodeTexVoronoi',{'Vector':d,'Scale':sc}); return g.ma('MULTIPLY',g.ma('MULTIPLY',g.rg(q.outputs['Distance'],a,b),g.rg(g.eje(q.outputs['Color'],0),.45,1.)),k)
    s=g.ma('ADD',st(120.,.085,.02,5.*estre),st(42.,.045,.008,22.*estre)); s=g.ma('MULTIPLY',s,g.rg(z,.0,.10)); disc=g.rg(dt,.99955,.99970); glo=g.ma('ADD',g.ma('MULTIPLY',g.ma('POWER',dt,220.),.55),g.ma('MULTIPLY',g.ma('POWER',dt,14.),.16)); man=g.rg(g.ru(d,38,4,.6),.35,.65,.62,1.)
    a=g.nd('ShaderNodeVectorMath',{0:co,1:g.nd('ShaderNodeCombineXYZ',{0:s,1:s,2:s}).outputs[0]},operation='ADD').outputs[0]; k=g.ma('ADD',glo,g.ma('MULTIPLY',g.ma('MULTIPLY',disc,man),9.)); b=g.nd('ShaderNodeVectorMath',{0:(1.,.93,.76),3:k},operation='SCALE').outputs[0]; f=g.nd('ShaderNodeVectorMath',{0:a,1:b},operation='ADD').outputs[0]
    t.links.new(f,bg.inputs[0]); bg.inputs[1].default_value=e; sol(tuple(-sv),luz,'#a9c4f2',1.); return sv
def haz(a,b,r1,r2,c='#7ff5e2',fu=.12):
    """cono de luz que se desvanece"""
    a,b=V(a),V(b); g=G('Haz'+str(random.random())); uv=g.nd('ShaderNodeUVMap').outputs[0]; k=g.rg(g.eje(uv,1),1.,0.); lw=g.nd('ShaderNodeLayerWeight',{0:.5}).outputs['Facing']; q=g.ma('MULTIPLY',g.ma('POWER',g.ma('SUBTRACT',1.,lw),2.2),g.ma('MULTIPLY',g.ma('POWER',k,1.3),fu)); em=g.nd('ShaderNodeEmission',{0:c,1:q}); tr=g.nd('ShaderNodeBsdfTransparent'); ad=g.nd('ShaderNodeAddShader',{0:em.outputs[0],1:tr.outputs[0]}); g.t.links.new(ad.outputs[0],g.o.inputs[0])
    L=(b-a).length; o=loft('Haz',[(0,r1,r1,0),(L,r2,r2,0)],g.m,None,64,tapa=False,uvk=(1,1/L),loc=a); o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler(); o.visible_shadow=False; o.visible_diffuse=False; o.visible_glossy=False; return o
def bajo_agua(y0=-17.5,cy=-98):
    """agua cortada de frente: fondo que se oscurece, superficie y borde"""
    g=G('FondoA'); z=g.eje(g.P,2); q=g.mz(g.rg(z,0,-24),'#1b8f96','#0a3f58'); q=g.mz(g.rg(z,-20,-62),q,'#02101f'); x=g.ma('ABSOLUTE',g.ma('SUBTRACT',g.eje(g.P,0),14.)); q=g.mz(g.rg(x,20,120,0,.6),q,'#04182c'); e=g.nd('ShaderNodeEmission',{0:q,1:.42}); g.t.links.new(e.outputs[0],g.o.inputs[0]); fo=malla('FondoA',[(-300,90,0),(300,90,0),(300,90,-140),(-300,90,-140)],[(0,1,2,3)],g.m,None,None,False); fo.visible_shadow=False
    X,Y=np.meshgrid(np.linspace(-210,210,620),np.concatenate([np.linspace(y0,20,120),np.linspace(21,900,90)])); H=alto(X,Y); QQ=olas(X,Y,0,1.25)*np.clip(1.2-np.abs(Y)/500,.3,1); QQ=QQ-.0*H
    m=G('MarN'); P=m.P; h=m.ma('ADD',m.ru(m.esc(P,(1.4,1.,1)),1.1,8,.60,.5),m.ma('MULTIPLY',m.ru(P,.45,4),1.2)); m.fin(m.mz(m.rg(m.ru(P,.2,5),.35,.7),'#06303d','#0e5560'),.08,m.bu(h,.5,.16)); ny,nx=X.shape; malla('MarN',np.stack([X,Y,QQ],2).reshape(-1,3),rejilla(nx,ny,False),m.m)
    # lámina de adelante: tiñe con el fondo y marca la línea del agua
    g=G('Lamina'); z=g.eje(g.P,2); em=g.nd('ShaderNodeEmission',{0:g.mz(g.rg(z,0,-34),'#2fb7b2','#04263c'),1:.34}); tr=g.nd('ShaderNodeBsdfTransparent',{0:g.mz(g.rg(z,0,-40),'#d6f5f0','#6f9fb4')}); f=g.rg(z,-1.,-40,.10,.34); f=g.ma('ADD',f,g.rg(g.eje(g.nd('ShaderNodeUVMap').outputs[0],1),.985,1.,0,.55)); mx=g.nd('ShaderNodeMixShader',{0:f,1:tr.outputs[0],2:em.outputs[0]}); g.t.links.new(mx.outputs[0],g.o.inputs[0]); xs=np.linspace(-160,160,900); zt=olas(xs,np.full_like(xs,y0),0,1.25); V_=[];U=[]
    for q in np.linspace(0,1,40)**.35 if False else np.concatenate([np.linspace(0,.985,20),[.9925,1.]]):
        for x,zz in zip(xs,zt): V_.append((x,y0,-90+(zz+90)*q)); U.append((0,1-(1-q)*90/ .9*.03 if q>.985 else 0))
    o=malla('Lamina',V_,rejilla(900,22,False),g.m,None,U,False); o.visible_shadow=False; o.visible_diffuse=False
    r=np.random.default_rng(3); pn=mat('Nieve','#bff4ee',.6,em=.8)
    for i in range(170): esfera('Nv',(r.uniform(-75,40),r.uniform(-17,12) if r.random()<.0 else r.uniform(-17.2,-16.2),r.uniform(-44,-1.5)),r.uniform(.03,.10),pn,nu=7,nv=5)
def shift(c,y): c.data.shift_y=y
