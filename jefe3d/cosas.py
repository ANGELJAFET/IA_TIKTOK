"""Lo que vuela: tornado, moto, bus, vaca, carpa, casa, carro, payaso."""
from vol import *
W_=.02
def plano_nudo(m): return m
def viento(perfil,semilla=0,c1='#1b2b46',c2='#8fb0d8',luz=(-.6,-.5,.5),giro=3.,esc=2.2,dens=(.40,.62),amax=.95,borde=.35,dentro=False,niv=90,n=128,calor=None,rad=None,p=None,fuerza=1.,capaz=(0,1),rug=.05):
    """pared de viento: perfil [(z, radio, dx, dy)]; se pinta sola con rayas que giran"""
    P=np.array(curva3(np.array([list(q)+[0]*(4-len(q)) for q in perfil],float),12)); u=np.linspace(0,1,niv); P=np.array([np.interp(u,np.linspace(0,1,len(P)),P[:,k]) for k in range(4)]).T
    H=P[-1,0]-P[0,0]; v=[];f=[];tc=[];al=[]
    for i,(z,r,dx,dy) in enumerate(P):
        for j in range(n):
            a=tau*j/n; rr=r*(1+rug*noise.noise(V((math.cos(a)*1.5,math.sin(a)*1.5,z/H*7+semilla)))); v.append((dx+rr*math.cos(a),dy+rr*math.sin(a),z)); b=a+giro*u[i]*tau*.5; tc.append((math.cos(b)*1.0,math.sin(b)*1.0,u[i]*4.2+semilla*3.1)); al.append(min(1,max(0,(u[i]-0)/max(1e-3,capaz[0]*1.+.001)))*min(1,max(0,(1-u[i])/max(1e-3,1-capaz[1]+.001))))
    for i in range(niv-1):
        for j in range(n): f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    me=D.meshes.new('Vi'); me.from_pydata(v,[],f); me.update(); me.shade_smooth()
    a=me.attributes.new('tc','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.array(tc,np.float32).ravel()); a=me.attributes.new('al','FLOAT','POINT'); a.data.foreach_set('value',np.array(al,np.float32))
    m=D.materials.new('Vi'); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); at=N.new('ShaderNodeAttribute'); at.attribute_name='tc'; ms=N.new('ShaderNodeMapping'); ms.inputs['Scale'].default_value=(1.3,1.3,2.6); G.vi=getattr(G,'vi',[]); G.vi.append((ms,giro)); K.new(at.outputs['Vector'],ms.inputs[0]); z=N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=esc; z.inputs['Detail'].default_value=9; z.inputs['Roughness'].default_value=.62; z.inputs['Distortion'].default_value=.5; K.new(ms.outputs[0],z.inputs['Vector'])
    g=N.new('ShaderNodeNewGeometry'); vm=N.new('ShaderNodeVectorMath'); vm.operation='DOT_PRODUCT'; vm.inputs[1].default_value=V(luz).normalized(); K.new(g.outputs['Normal'],vm.inputs[0]); lz=N.new('ShaderNodeMapRange'); lz.inputs[1].default_value=-1; lz.inputs[2].default_value=1; K.new(vm.outputs['Value'],lz.inputs[0])
    su=N.new('ShaderNodeMath'); su.operation='MULTIPLY_ADD'; su.inputs[1].default_value=1.15; su.inputs[2].default_value=-.40; K.new(z.outputs[0],su.inputs[0]); s2=N.new('ShaderNodeMath'); s2.operation='MULTIPLY_ADD'; s2.inputs[1].default_value=.62; K.new(lz.outputs[0],s2.inputs[0]); K.new(su.outputs[0],s2.inputs[2]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.clamp_factor=True; K.new(s2.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=_c(c1); mx.inputs[7].default_value=_c(c2); col=mx.outputs[2]
    if calor: # resplandor cálido alrededor de un punto
        pt,r0,cc,ff=calor; di=N.new('ShaderNodeVectorMath'); di.operation='DISTANCE'; di.inputs[1].default_value=pt; K.new(g.outputs['Position'],di.inputs[0]); q=N.new('ShaderNodeMapRange'); q.interpolation_type='SMOOTHERSTEP'; q.inputs[1].default_value=0; q.inputs[2].default_value=r0; q.inputs[3].default_value=ff; q.inputs[4].default_value=0; K.new(di.outputs['Value'],q.inputs[0]); x2=N.new('ShaderNodeMix'); x2.data_type='RGBA'; K.new(q.outputs[0],x2.inputs[0]); K.new(col,x2.inputs[6]); x2.inputs[7].default_value=_c(cc); col=x2.outputs[2]
    e=N.new('ShaderNodeEmission'); K.new(col,e.inputs[0]); e.inputs[1].default_value=fuerza
    ar=N.new('ShaderNodeMapRange'); ar.interpolation_type='SMOOTHSTEP'; ar.inputs[1].default_value=dens[0]; ar.inputs[2].default_value=dens[1]; ar.inputs[4].default_value=amax; K.new(z.outputs[0],ar.inputs[0]); A_=ar.outputs[0]
    if borde: lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; ad=N.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.use_clamp=True; ad.inputs[1].default_value=borde; K.new(lw.outputs['Facing'],ad.inputs[0]); K.new(A_,ad.inputs[2]); A_=ad.outputs[0]
    ab=N.new('ShaderNodeAttribute'); ab.attribute_name='al'; mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; K.new(A_,mu.inputs[0]); K.new(ab.outputs['Fac'],mu.inputs[1]); tr=N.new('ShaderNodeBsdfTransparent'); xs=N.new('ShaderNodeMixShader'); K.new(mu.outputs[0],xs.inputs[0]); K.new(tr.outputs[0],xs.inputs[1]); K.new(e.outputs[0],xs.inputs[2]); K.new(xs.outputs[0],o.inputs[0]); me.materials.append(m)
    ob=D.objects.new('Vi',me); G.S.collection.objects.link(ob); ob.parent=p; ob.visible_shadow=ob.visible_diffuse=ob.visible_glossy=False; return ob
def _c(c): return (*lin(c),1)
def luzm(c,f): return mat(c,em=f,ru=.4,nie=False)
def astillas(n,a,b,m,sem=1,t=(.03,.14),fn=None):
    """pedacitos volando"""
    g=np.random.default_rng(sem); v=[];f=[]
    for i in range(n):
        c=fn(g) if fn else V([g.uniform(a[k],b[k]) for k in range(3)]); s=g.uniform(*t); M=Matrix.Rotation(g.uniform(0,6),3,V(g.normal(size=3))); d=(s,s*g.uniform(.2,.7),s*g.uniform(.08,.3)); k=len(v); v+=[tuple(c+M@V((x*d[0],y*d[1],z*d[2]))) for x in(-1,1) for y in(-1,1) for z in(-1,1)]; f+=[tuple(k+q for q in w) for w in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
    return obj(v,f,m,liso=False)
def moto(p,w=.014,luz=True,giro=0.):
    """viene hacia -Y; el piso en z=0; asiento cerca de z=.80"""
    A_=mat('#f0b13a',ru=.28,brillo=.7,amb=.12,cap=.5); N_=mat('#24202c',ru=.6,amb=.10); M_=mat('#aab3c4',ru=.25,brillo=1.,amb=.12); q=vac(p)
    def llanta(y,d=None):
        r=vac(q,(0,y,.33),(0,0,0)); v=[];f=[];n=40;m=14
        for i in range(n):
            for j in range(m): a=tau*i/n;b=tau*j/m; R_=.255+.082*math.cos(b); v.append((.078*math.sin(b),R_*math.cos(a),R_*math.sin(a)))
        for i in range(n):
            for j in range(m): f.append((i*m+j,i*m+(j+1)%m,((i+1)%n)*m+(j+1)%m,((i+1)%n)*m+j))
        obj(v,f,N_,r,w); [tubo([(0,-.2*math.cos(a),-.2*math.sin(a)),(0,.2*math.cos(a),.2*math.sin(a))],.010,M_,r,0,n=8) for a in np.linspace(0,math.pi,5)[:-1]]; tubo([(-.05,0,0),(.05,0,0)],.045,M_,r,w*.7)
        [tubo([(.079*math.sin(b)+0,(.255+.084*math.cos(b))*math.cos(a),(.255+.084*math.cos(b))*math.sin(a)) for b in(-.7,0,.7)],.010,mat('#3b3547',amb=.1),r,0,n=6) for a in np.linspace(0,tau,26)[:-1]]
        return r
    llanta(-.68); llanta(.62)
    for k in(-1,1): tubo([(k*.115,-.68,.33),(k*.115,-.52,.92)],.026,M_,q,w*.7); tubo([(k*.10,.62,.33),(k*.10,.25,.50)],.026,N_,q,w*.7)
    tubo([(-.17,-.93,.55),(0,-.90,.70),(0,-.68,.735),(0,-.45,.70)][1:],[.05,.075,.05],A_,q,w)
    caja((0,-.10,.42),(.26,.52,.30),N_,q,.05,w); tubo([(.17,-.1,.32),(.19,.3,.30),(.19,.75,.40)],[.03,.045,.055],M_,q,w*.7)
    bola((0,-.13,.72),(.175,.30,.145),A_,q,w); bola((0,.42,.76),(.17,.42,.075),mat('#3a2a26',ru=.7,amb=.1),q,w); tubo([(0,.70,.62),(0,.92,.70)],[.10,.05],A_,q,w)
    tubo([(-.40,-.40,1.03),(-.22,-.50,.98),(0,-.52,.96),(.22,-.50,.98),(.40,-.40,1.03)],.022,N_,q,w*.7); [tubo([(k*.33,-.435,1.012),(k*.45,-.37,1.05)],.036,mat('#17131d',amb=.1),q,w*.7) for k in(-1,1)]
    tubo([(0,-.58,.84),(0,-.70,.85)],[.135,.145],A_,q,w,n=28); bola((0,-.77,.85),(.120,.075,.120),luzm('#fff2c4',2.6) if luz else mat('#dfe6ef',amb=.3),q,0)
    for k in(-1,1): tubo([(k*.20,-.56,.92),(k*.27,-.58,.92)],.035,mat('#ff8a2a',em=.7),q,w*.6,n=12); tubo([(k*.30,-.44,1.03),(k*.36,-.47,1.24)],.010,N_,q,w*.4,n=8); bola((k*.375,-.48,1.29),(.075,.022,.055),N_,q,w*.7,n=20); tubo([(k*.10,-.05,.30),(k*.27,-.05,.30)],.025,M_,q,w*.6,n=10)
    return q
def mateo_moto(p,e='panico',alza=.6,mira=None,w=.014,inc=14,cab=(-8,0,0),luz=True):
    q=moto(p,w,luz); H=.90; t=vac(q,(0,.26,0))
    def F(x,y,z): # punto de la moto en el tronco inclinado
        a=R(inc); y-=.26; z-=H; return (x,y*math.cos(a)+z*math.sin(a),-y*math.sin(a)+z*math.cos(a))
    T,K=persona(t,e,br=((F(-.52,-.02,1.12),F(-.40,-.395,1.075)),(F(.52,-.02,1.12),F(.40,-.395,1.075))),pies=((-.255,-.31,.30),(.255,-.31,.30)),rod=((-.255,-.36,.76),(.255,-.36,.76)),H=H,C=1.36,cz=.325,cab=cab,inc=inc,alza=alza,mira=mira,w=w,dedos=((-.25,-.9,-.15),(.25,-.9,-.15)),palma=((0,0,-1),(0,0,-1)))
    return q,T,K
def vaca(p,w=.02,e=1.):
    q=vac(p,s=e); B=mat('#f4efe6',ru=.7,amb=.12); N_=mat('#2b2530',ru=.7,amb=.1); R_=mat('#e79a93',ru=.6,amb=.15); bola((0,.15,0),(.36,.62,.34),B,q,w)
    for c,r in(((.26,.30,.14),(.13,.20,.15)),((-.26,-.02,.12),(.13,.19,.17)),((0,.50,.23),(.16,.16,.12)),((-.20,.45,-.10),(.15,.15,.12))): bola(c,r,N_,q,0,n=20)
    for x,y in((-.2,-.25),(.2,-.25),(-.2,.55),(.2,.55)): tubo([(x,y,-.2),(x*1.5,y*1.25,-.48),(x*1.9,y*1.15,-.66)],[.085,.07,.065],B,q,w); bola((x*1.95,y*1.14,-.71),(.075,.08,.06),N_,q,w,n=16)
    bola((0,.42,-.33),(.14,.15,.09),R_,q,w,n=18); tubo([(0,.75,.1),(.1,.95,.25),(.0,1.1,.45)],[.03,.02,.03],B,q,w)
    K=vac(q,(0,-.62,.22),(10,0,-8)); bola((0,0,0),(.22,.24,.25),B,K,w); bola((0,-.17,-.13),(.17,.13,.115),R_,K,w); [bola((k*.06,-.295,-.12),(.022,.012,.03),N_,K,0,n=10) for k in(-1,1)]; [bola((k*.27,.04,.08),(.12,.04,.06),N_ if k>0 else B,K,w,rot=(0,k*20,0),n=16) for k in(-1,1)]; [tubo([(k*.12,.02,.2),(k*.17,.0,.31),(k*.14,-.02,.37)],[.035,.025,.008],mat('#d9c39a',amb=.15),K,w*.8,n=10) for k in(-1,1)]
    for k in(-1,1): bola((k*.095,-.175,.075),(.083,.055,.090),mat('#0b0a10',amb=0),K,0,n=20); bola((k*.095,-.190,.075),(.072,.052,.078),mat('#fffdf6',amb=.35),K,0,n=20); bola((k*.090,-.237,.075),(.026,.010,.028),mat('#0b0a10',amb=0),K,0,n=14)
    return q
def bus(p,w=.03):
    q=vac(p); A_=mat('#f2b632',ru=.4,amb=.12,cap=.3); N_=mat('#24202c',amb=.1); V_=luzm('#ffdf9a',.95); caja((0,0,1.45),(2.2,6.6,2.3),A_,q,.22,w); caja((0,0,.42),(2.12,6.4,.35),N_,q,.05,w)
    for k in(-1,1):
        for j in range(6): caja((k*1.10,-2.5+j*1.0,1.85),(.06,.76,.72),V_ if j%3 else mat('#8fb6dc',amb=.2,ru=.2),q,.05,.018)
        caja((k*1.11,0,1.12),(.04,6.3,.14),mat('#c5352c',amb=.15),q,.01,0)
        for y in(-2.1,2.1): tubo([(k*.80,y,.45),(k*1.12,y,.45)],.46,N_,q,w,n=28); tubo([(k*1.13,y,.45),(k*1.16,y,.45)],.2,mat('#aab3c4',amb=.15),q,0,n=20)
        bola((k*.72,-3.30,.95),(.18,.08,.18),luzm('#fff2c4',2.),q,.02,n=20)
    caja((0,-3.29,1.85),(1.75,.08,.85),mat('#a9cbea',amb=.28,ru=.15),q,.06,.02); caja((0,-3.30,.66),(1.9,.10,.22),mat('#aab3c4',amb=.15),q,.04,.02); return q
def carro(p,c='#4f86c9',w=.02,rojo=True):
    q=vac(p); M_=mat(c,ru=.3,amb=.10,cap=.5); caja((0,0,.55),(1.6,3.6,.6),M_,q,.18,w); caja((0,.15,1.02),(1.35,1.9,.62),mat('#1b2438',ru=.15,amb=.08),q,.20,w); caja((0,.15,1.33),(1.2,1.5,.10),M_,q,.05,w)
    for k in(-1,1):
        for y in(-1.1,1.1): tubo([(k*.56,y,.32),(k*.72,y,.32)],.32,mat('#17131d',amb=.08),q,w,n=22)
        bola((k*.58,-1.80,.62),(.16,.05,.09),luzm('#ff3a2a',2.4) if rojo else luzm('#fff2c4',3.2),q,.012,n=16)
    return q
def franja(i): return mat('#d8362f',ru=.75,amb=.16,bump=.05,esc=20) if i%2 else mat('#fff1d6',ru=.75,amb=.16,bump=.05,esc=20)
def cupula(p,r=3.6,h=2.6,w=.03,gajos=16,cae=.35):
    """carpa abierta como paracaídas; boca en z=0"""
    q=vac(p); k=10; m=6; B=[]
    for g in range(gajos):
        v=[];f=[]
        for i in range(k+1):
            t=i/k
            for j in range(m+1):
                s=j/m; a=tau*(g+s)/gajos; bu=1+.07*math.sin(math.pi*s)*t; rr=r*math.sin(t*math.pi*.56)/math.sin(math.pi*.56)*bu; v.append((rr*math.cos(a),rr*math.sin(a),h*math.cos(t*math.pi*.5)))
        for j in range(m+1):  # faldón de picos
            s=j/m; a=tau*(g+s)/gajos; v.append((r*1.0*math.cos(a),r*1.0*math.sin(a),-cae*(.35+1.0*math.sin(math.pi*s))))
        for i in range(k+1):
            for j in range(m): a=i*(m+1)+j; f.append((a,a+1,a+m+2,a+m+1))
        obj(v,f,franja(g),q,0.0,n='Gajo'); a=tau*g/gajos; tubo([(r*1.02*math.sin(t*math.pi*.56)/math.sin(math.pi*.56)*math.cos(a),r*1.02*math.sin(t*math.pi*.56)/math.sin(math.pi*.56)*math.sin(a),h*1.01*math.cos(t*math.pi*.5)) for t in np.linspace(.03,1,9)],.028,mat('#0b0a10',amb=0),q,0,n=6); B.append(V((r*math.cos(a),r*math.sin(a),-.05)))
    # contorno de la boca y punta
    P=[(r*1.01*math.cos(tau*s/96),r*1.01*math.sin(tau*s/96),-.02) for s in range(97)]; tubo(P,.03,mat('#f0b13a',amb=.25),q,.02,n=8,sua=False); tubo([(0,0,h-.05),(0,0,h+.75)],.035,mat('#aab3c4',amb=.15),q,.02,n=8); lamina([(0,h+.35),(.75,h+.52),(0,h+.72)],mat('#f0b13a',amb=.3),q,.03,.02); return q,B
def bolsa(p,w=.02,s=1.):
    """la carpa cerrada, volando hecha bola"""
    q=vac(p,s=s)
    for g in range(12):
        v=[];f=[];k=12;m=5
        for i in range(k+1):
            t=i/k; z=1.5-3.0*t
            for j in range(m+1): a=tau*(g+j/m)/12+.5*math.sin(t*5); rr=(.12+1.05*math.sin(math.pi*min(1,t*1.12+.02))**.8*(1+.18*math.sin(3*a+t*9)))*(1+.10*math.sin(math.pi*j/m)); v.append((rr*math.cos(a),rr*math.sin(a)*.8,z+.15*math.sin(a*2+t*4)))
        for i in range(k):
            for j in range(m): a=i*(m+1)+j; f.append((a,a+1,a+m+2,a+m+1))
        obj(v,f,franja(g),q,0,n='B')
    return q
def payaso(p,e='calma',w=.013,br=None,**k):
    def ex(K,T,r):
        for s in(-1,1): [bola((s*(.30+.05*math.sin(j*2)),.03,.02+.10*(j-1)),.105,mat('#ff7a2a',ru=.8,amb=.18),K,w,n=16) for j in range(4)]
        bola((0,-.275,-.085),.055,mat('#e0322c',ru=.2,brillo=.8,amb=.25),K,w,n=20); torre([(.255,.10,.10),(.27,.17,.17),(.285,.105,.105),(.40,.095,.095),(.41,.02,.02)],mat('#3fa7a0',ru=.6,amb=.15),K,w,ex=2); [bola((.26*math.cos(a),-.02+.21*math.sin(a),.43),(.075,.075,.035),mat('#ffd45c',amb=.2),T,w*.8,n=14) for a in np.linspace(0,tau,15)[:-1]]; [bola((0,-.165,.10+.12*j),.03,mat('#e0322c',amb=.2),T,w*.7,n=12) for j in range(3)]
    return persona(p,e,piel=('#f6eee4','#cdbfae'),ropa='#7d58d6',ropa2='#ffd45c',pan='#3fa7a0',zap='#d8362f',pelo='#8a3b12',tipo='pay',extra=ex,br=br,w=w,**k)
def papa(p,e='harto',w=.013,**k):
    G_=mat('#8d8a94',ru=.6,amb=.12); N_='#35303c'
    def ex(K,T,r):
        o=[]; m=mat('#4a4650',ru=.5,brillo=.5,amb=.12); rx,ry,rz=[q*1.06 for q in r]; v=[];f=[];n=64;kk=10
        for j in range(n):
            az=-180+360*j/n; z1=np.interp(abs(az),[0,18,40,62,80,95,110,180],[.262,.250,.205,.150,.05,-.05,-.10,-.17]); t1=math.acos(max(-1,min(1,z1/rz)))
            for i in range(kk+1): t=t1*i/kk; a=R(az); v.append((rx*math.sin(t)*math.sin(a),-ry*math.sin(t)*math.cos(a),rz*math.cos(t)))
        for j in range(n):
            for i in range(kk): a=j*(kk+1)+i; b=((j+1)%n)*(kk+1)+i; f.append((a,b,b+1,a+1))
        obj(v,f,m,K,w); [bola((s*.268,.045,.055),(.030,.10,.085),G_,K,w*.8,n=18) for s in(-1,1)]
        for s in(-1,1): tubo([(s*.006,-.272,-.142),(s*.07,-.268,-.146),(s*.135,-.235,-.178)],[.038,.036,.010],m,K,w*.8,n=14)
    return persona(p,e,piel=('#cd8d5f','#a5683f'),ropa='#4a78b8',ropa2='#dfe8f5',pan='#7b8db0',zap='#c0503f',pelo='#4a4650',tipo='papa',extra=ex,w=w,sh=.235,ojo=.90,**k)
def casa(p,w=.03,abierta=True,tierra=True,ropa=True):
    """frente hacia -Y; piso en z=0; 5 de ancho"""
    q=vac(p); P_=mat('#e9d6b3','#dcc39a',3,ru=.85,amb=.10); T_=mat('#b8452f','#9c3524',4,ru=.8,amb=.10); Md=mat('#7a4c2c','#643b20',5,ru=.75,amb=.10,est=(1,1,6)); L_=luzm('#ffcf73',1.25); Bl=mat('#f7f0e0',amb=.14)
    d=[(-2.3,0),(2.3,0),(2.3,2.5),(0,3.75),(-2.3,2.5)]; hx=(-.05,.95)
    fr=Polygon(d).difference(box(hx[0],0,hx[1],2.05)).difference(box(-1.75,.95,-.65,1.95)).difference(box(1.30,.95,2.0,1.95))
    v=[];f=[]
    for t in shapely.constrained_delaunay_triangles(fr).geoms: n=len(v); v+=[(x,-2.0,z) for x,z in list(t.exterior.coords)[:3]]; f.append((n,n+1,n+2))
    obj(v,f,P_,q,0,False); caja((-2.25,0,1.25),(.12,4.0,2.5),P_,q,.01,w); caja((2.25,0,1.25),(.12,4.0,2.5),P_,q,.01,w); caja((0,1.98,1.25),(4.5,.1,2.5),P_,q,.01); lamina(d,P_,vac(q,(0,1.95,0)),.05)
    caja((0,.0,-.04),(4.9,4.4,.12),Md,q,.02,w); caja((0,1.2,1.3),(4.3,.05,2.5),mat('#f3c27a',amb=.5),q,0)
    for k in(-1,1):
        L=2.95; a=math.degrees(math.atan2(1.25,2.3)); caja((k*1.27,0,3.10),(L,4.9,.14),T_,q,.03,w,rot=(0,k*a,0))
        for j in range(9): z=-2.3+j*.575; tubo([(k*.03,z,3.90),(k*2.55,z,2.50)],.055,T_,q,.012,n=8)
    tubo([(0,-2.5,3.93),(0,2.5,3.93)],.09,T_,q,w,n=10); [tubo([(0,-2.04,3.72),(k*2.32,-2.04,2.46)],.045,Bl,q,.015,n=8) for k in(-1,1)]
    for x0,x1,z0,z1 in((-1.75,-.65,.95,1.95),(1.30,2.0,.95,1.95)):
        c=((x0+x1)/2,-1.90,(z0+z1)/2); caja(c,(x1-x0,.03,z1-z0),L_,q,0); [caja((x,-2.03,c[2]),(.09,.12,z1-z0+.18),Bl,q,.015,.014) for x in(x0,x1)]; [caja((c[0],-2.03,z),(x1-x0+.18,.12,.09),Bl,q,.015,.014) for z in(z0,z1)]; caja((c[0],-2.02,c[2]),(.05,.06,z1-z0),Bl,q,0); caja((c[0],-2.02,c[2]),(x1-x0,.06,.05),Bl,q,0)
    [caja((x,-2.04,1.02),(.10,.14,2.1),Md,q,.015,.014) for x in hx]; caja((.45,-2.04,2.09),(1.1,.14,.10),Md,q,.015,.014)
    G.puerta=vac(q,(-.02,-2.05,0),(0,0,-88 if abierta else 0)); caja((.47,-.035,1.03),(.93,.06,2.0),mat('#3f9d8f',ru=.6,amb=.14),G.puerta,.015,.014); [caja((.47,-.07,z),(.62,.02,.66),mat('#348577',ru=.6,amb=.14),G.puerta,.01,0) for z in(.55,1.48)]; bola((.83,-.10,1.0),.045,mat('#f0b13a',amb=.3),G.puerta,.01,n=12)
    punto((.45,-.9,1.7),26,'#ffbf66',.25,q); punto((.45,-2.9,1.9),14,'#ffbf66',.3,q)
    for x in(-2.35,2.35): tubo([(x,-3.35,0),(x,-3.35,2.15)],.06,Bl,q,.018,n=10)
    caja((0,-2.75,2.22),(5.0,1.55,.10),T_,q,.02,w,rot=(12,0,0)); caja((0,-2.9,-.05),(5.1,1.7,.14),Md,q,.02,w)
    if tierra:
        def fo(u): h=max(0,-u[2]); r=1+.16*noise.noise(V(u)*2.2); return [u[0]*r*(1-.25*h),u[1]*r*(1-.25*h),(min(u[2],.02))*(1+.35*noise.noise(V((u[0]*4,u[1]*4,0))))]
        bola((0,-.5,-.14),(3.9,3.7,2.6),mat('#5b3f2e','#3f2a20',1.6,ru=.95,amb=.08,bump=.6),q,w,n=64,forma=fo); bola((0,-.5,-.17),(3.95,3.75,.16),mat('#4f7d3f','#3b6432',2.4,ru=.95,amb=.10,bump=.5),q,w,n=56,forma=lambda u:[u[0]*(1+.10*noise.noise(V(u)*2.2)),u[1]*(1+.10*noise.noise(V(u)*2.2)),u[2]])
        g=np.random.default_rng(3); [tubo([(x,y,-1.6+.25*(abs(x)+abs(y))*.6),(x*1.05,y,-2.4),(x*1.1+g.uniform(-.3,.3),y+g.uniform(-.2,.2),-3.1-g.uniform(0,.5))],[.07,.04,.008],mat('#6b4a33',amb=.08),q,.015,n=8) for x,y in g.uniform(-2.2,2.2,(11,2))]
    return q
def rayo(P,m=None,r=.05,sem=1,p=None,ramas=3):
    g=np.random.default_rng(sem); m=m or luzm('#dfeaff',7.); a,b=np.array(P[0],float),np.array(P[1],float); L=np.linalg.norm(b-a); n=14; Q=[a+(b-a)*i/n+(g.normal(0,1,3)*L*.030 if 0<i<n else 0) for i in range(n+1)]; tubo(Q,[r,r*.7,r*.4],m,p,0,n=6,sua=False)
    for _ in range(ramas): i=int(g.integers(2,n-3)); d=(b-a)/L; e=Q[i]+(d*g.uniform(.10,.22)+g.normal(0,1,3)*.10)*L; tubo([Q[i],(Q[i]+e)/2+g.normal(0,1,3)*L*.02,e],[r*.45,r*.3,.004],m,p,0,n=6,sua=False)
def estrellas(n=260,r=900,sem=2,zmin=.3,m=None,t=(.8,2.4)):
    g=np.random.default_rng(sem); v=[];f=[]
    while len(f)<n:
        d=g.normal(size=3); d/=np.linalg.norm(d)
        if d[2]<zmin: continue
        c=V(d*r); x=c.cross(V((0,0,1))).normalized(); y=c.cross(x).normalized(); s=g.uniform(*t)*(2 if g.random()<.08 else 1); k=len(v); v+=[c+(x*math.cos(i*tau/8)+y*math.sin(i*tau/8))*s for i in range(8)]; f.append(tuple(range(k,k+8)))
    return obj(v,f,m or luzm('#fff6df',2.5),liso=False)

def busm(p,a=-3.3,b=3.3,w=.03):
    """bus entero o un pedazo, de y=a a y=b"""
    q=vac(p); A_=mat('#f2b632',ru=.4,amb=.12,cap=.3); N_=mat('#24202c',amb=.1); V_=luzm('#ffdf9a',.95); L=b-a; m=(a+b)/2; caja((0,m,1.45),(2.2,L,2.3),A_,q,.16,w); caja((0,m,.42),(2.12,L-.2,.35),N_,q,.05,w); [caja((x,m,2.62),(.09,L-.4,.05),mat('#c98f22',amb=.12),q,.02,0) for x in(-.7,0,.7)]
    for k in(-1,1):
        for j in range(6):
            y=-2.5+j; (a<y-.4 and y+.4<b) and caja((k*1.10,y,1.85),(.06,.76,.72),V_ if j%3 else mat('#8fb6dc',amb=.2,ru=.2),q,.05,.018)
        caja((k*1.11,m,1.12),(.04,L-.3,.14),mat('#c5352c',amb=.15),q,.01,0)
        for y in(-2.1,2.1):
            if a<y<b: tubo([(k*.80,y,.45),(k*1.12,y,.45)],.46,N_,q,w,n=28); tubo([(k*1.13,y,.45),(k*1.16,y,.45)],.2,mat('#aab3c4',amb=.15),q,0,n=20)
        a<-3.2 and bola((k*.72,-3.30,.95),(.18,.08,.18),luzm('#fff2c4',2.),q,.02,n=20)
    if a<-3.2: caja((0,-3.29,1.85),(1.75,.08,.85),mat('#a9cbea',amb=.28,ru=.15),q,.06,.02); caja((0,-3.30,.66),(1.9,.10,.22),mat('#aab3c4',amb=.15),q,.04,.02)
    for y,s in((a,-1),(b,1)):
        if abs(y)<3.2:
            c=mat('#3a2c2a',amb=.12); caja((0,y+s*.03,1.45),(1.95,.06,2.05),c,q,.02,0); g=np.random.default_rng(4); [lamina([(x-.16,2.55),(x+.16,2.55),(x+g.uniform(-.1,.1),2.55-g.uniform(.2,.5))],luzm('#ff9a3d',1.6),vac(q,(0,y+s*.10,0)),.03) for x in np.linspace(-.9,.9,6)]
    return q
def olla(p,w=.016,s=1.,boca=1):
    """boca hacia abajo (boca=-1) para la cabeza"""
    q=vac(p,s=s); m=mat('#9aa6b8',ru=.25,brillo=1.,amb=.14,cap=.4); torre([(-.20*boca,.33,.33),(-.17*boca,.34,.34),(.16*boca,.34,.34),(.19*boca,.36,.36)][::boca],m,q,w,ex=2); [tubo([(k*.33,-.07,.05*boca),(k*.44,-.06,.07*boca),(k*.44,.06,.07*boca),(k*.33,.07,.05*boca)],.026,mat('#24202c',amb=.1),q,w*.8,n=10) for k in(-1,1)]; return q
def bota(p,w=.016,s=1.): q=vac(p,s=s); m=mat('#8a5228',ru=.5,amb=.14); torre([(-.02,.11,.12),(.10,.115,.125),(.30,.12,.13),(.44,.135,.145),(.46,.12,.13)],m,q,w,ex=2); bola((0,-.13,.0),(.115,.21,.115),m,q,w,n=24); caja((0,-.09,-.10),(.21,.42,.05),mat('#2c1c14',amb=.1),q,.02,w*.8); return q
def radio(p,w=.016,s=1.):
    q=vac(p,s=s); caja((0,0,0),(.62,.20,.38),mat('#c9483f',ru=.35,amb=.14,cap=.3),q,.04,w); [tubo([(x,-.10,-.02),(x,-.125,-.02)],.115,mat('#24202c',amb=.1),q,.008,n=22) for x in(-.17,.17)]; [tubo([(x,-.125,-.02),(x,-.135,-.02)],.06,mat('#8d93a6',amb=.2),q,0,n=18) for x in(-.17,.17)]; caja((0,-.105,.135),(.40,.02,.06),luzm('#ffe6a6',.9),q,.01,.006); tubo([(.25,0,.19),(.36,.02,.55)],.010,mat('#aab3c4',amb=.2),q,.006,n=8); tubo([(-.27,0,.19),(-.25,0,.29),(.18,0,.29),(.20,0,.19)],.02,mat('#24202c',amb=.1),q,w*.6,n=8); return q
