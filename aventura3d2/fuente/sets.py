"""Detrás del cielo, el valle de afuera, el cuarto y las cosas."""
from gente import *
def zt(x,y,k=4.6): return -k*(math.hypot(x,y)/30)**2.2
def tex_tablas():
    if os.path.exists(T+'tablas.png'): return
    from PIL import Image, ImageDraw, ImageFilter
    r=random.Random(3); W=2048; im=Image.new('RGB',(W,W)); d=ImageDraw.Draw(im,'RGBA')
    for i in range(16):
        g=r.uniform(.8,1.12); c=tuple(int(q*g) for q in(156,112,76)); d.rectangle((i*128,0,i*128+128,W),fill=c)
        for _ in range(60): x=i*128+r.uniform(4,124); y=r.uniform(0,W); l=r.uniform(100,700); s=r.choice([-1,1]); d.line([(x+3*sn(q*2),y+l*q) for q in np.linspace(0,1,9)],fill=(255,220,170,26) if s>0 else (70,40,24,46),width=r.randint(1,4))
        d.line((i*128,0,i*128,W),fill=(52,32,24,255),width=7); y=r.uniform(0,900)
        while y<W: d.line((i*128,y,i*128+128,y),fill=(52,32,24,230),width=6); [d.ellipse((i*128+q-5,y+z-5,i*128+q+5,y+z+5),fill=(60,46,44,255)) for q in(26,102) for z in(-20,20)]; y+=r.uniform(600,1100)
    im.filter(ImageFilter.GaussianBlur(.8)).save(T+'tablas.png')
def tablas(n='Tablas',esc=(6,6),c='#fff'):
    tex_tablas(); return mat(n,c,.8,img=T+'tablas.png',esc=esc,bump=.3,bumpe=3)
def engrane(p,loc,r,n,m,g=.28,rot=(0,0,0),rad=5):
    e=vac('Eng',loc,p); e.rotation_euler=rot; q=vac('EngG',(0,0,0),e); pts=[]
    for i in range(n):
        for a,k in((-.30,.88),(-.18,1.0),(.18,1.0),(.30,.88)): an=tau*(i+a)/n; pts.append((r*k*cs(an),r*k*sn(an)))
    v=[(x,s*g/2,z) for s in(-1,1) for x,z in pts]+[(.70*r*cs(tau*i/len(pts)-.3*tau/n),s*g/2,.70*r*sn(tau*i/len(pts)-.3*tau/n)) for s in(-1,1) for i in range(len(pts))]; N=len(pts); F=[]
    for i in range(N): j=(i+1)%N; F+=[(i,j,2*N+j,2*N+i),(N+j,N+i,3*N+i,3*N+j),(j,i,N+i,N+j),(2*N+i,2*N+j,3*N+j,3*N+i)]
    malla('Dien',v,F,m,q,None,False); 
    for i in range(rad): bl('Ray',(.36*r*cs(tau*i/rad),0,.36*r*sn(tau*i/rad)),(.72*r,g*.6,r*.13),m,q,.02,(0,-tau*i/rad,0))
    cil('Cub',(0,0,0),r*.17,g*1.5,mat('Laton','#d9a441',.3,metal=.9),q,rot=(R(90),0,0)); return q
def polea(p,loc,r,rot=(0,0,0)):
    g=vac('Pol',loc,p); g.rotation_euler=rot; m=madera('MadP2','#8a5a34'); q=vac('PolG',(0,0,0),g)
    for s in(-1,1): cil('Po',(0,s*.09,0),r,.05,m,q,rot=(R(90),0,0),nu=32)
    cil('Po',(0,0,0),r*.82,.16,m,q,rot=(R(90),0,0),nu=32); 
    for i in range(5): esfera('Pt',(r*.55*cs(tau*i/5),-.12,r*.55*sn(tau*i/5)),r*.08,mat('Laton','#d9a441',.3,metal=.9),q,nu=10,nv=7)
    return q
def candil(p,loc,e=1,gas=.35,luz=30):
    """lámpara de gas sobre su hoyo de estrella; devuelve (grupo, llama, luz, gas)"""
    g=vac('Candil',loc,p); g.scale=(e,)*3; la=mat('Laton','#d9a441',.3,metal=.9); vi=vidrio(); cil('Ba',(0,0,.03),.17,.06,la,g); loft('Tan',suaviza([(.05,.08,.08,0),(.09,.15,.15,0),(.18,.18,.18,0),(.27,.13,.13,0),(.31,.06,.06,0)],16),vi,g,24); ga=loft('Gas',suaviza([(.065,.07,.07,0),(.09,.13,.13,0),(.18,.165,.165,0),(.27,.12,.12,0),(.30,.05,.05,0)],14),mat('Gas','#e8912f',.2,em=.25),g,20); ga.scale=(1,1,1)
    h=.065+gas*.23; v=[(x,y,min(z,h)) for x,y,z in [tuple(q.co) for q in ga.data.vertices]]; ga.data.vertices.foreach_set('co',[c for q in v for c in q])
    cil('Cu',(0,0,.335),.075,.06,la,g); loft('Tubo',suaviza([(.36,.075,.075,0),(.44,.105,.105,0),(.54,.08,.08,0),(.70,.055,.055,0)],14),vi,g,20,tapa=False); toro('As',(.20,0,.18),.075,.014,la,g,(R(90),0,0),nu=20,nv=7)
    f=vac('Lla',(0,0,.37),g); loft('Llam',suaviza([(0,.012,.012,0),(.04,.036,.036,0),(.09,.03,.03,0),(.17,.003,.003,0)],14),mat('Llama','#ffb445',.5,em=14),f,14); l=punto((0,-.0,.46),luz,'#ffb050',.07,g); return g,f,l,ga
def vidrio():
    if 'Vidrio' in lib._M: return lib._M['Vidrio']
    m=D.materials.new('Vidrio'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); mx=nt.nodes.new('ShaderNodeMixShader'); t=nt.nodes.new('ShaderNodeBsdfTransparent'); g=nt.nodes.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.08; f=nt.nodes.new('ShaderNodeFresnel'); f.inputs[0].default_value=1.4; t.inputs[0].default_value=(.93,.97,.96,1); nt.links.new(f.outputs[0],mx.inputs[0]); nt.links.new(t.outputs[0],mx.inputs[1]); nt.links.new(g.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0]); lib._M['Vidrio']=m; return m
def luzmat(n,c,fu,uv=True):
    """material de rayo de luz: se desvanece por la v de la malla"""
    if n in lib._M: return lib._M[n]
    m=D.materials.new(n); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new; o=N('ShaderNodeOutputMaterial'); mx=N('ShaderNodeAddShader'); t=N('ShaderNodeBsdfTransparent'); e=N('ShaderNodeEmission'); e.inputs[0].default_value=lin(c); u=N('ShaderNodeUVMap'); s=N('ShaderNodeSeparateXYZ'); L(u.outputs[0],s.inputs[0]); r=N('ShaderNodeMath'); r.operation='POWER'; L(s.outputs[1],r.inputs[0]); r.inputs[1].default_value=1.6; k=N('ShaderNodeMath'); k.operation='MULTIPLY'; L(r.outputs[0],k.inputs[0]); k.inputs[1].default_value=fu; L(k.outputs[0],e.inputs[1]); L(t.outputs[0],mx.inputs[0]); L(e.outputs[0],mx.inputs[1]); L(mx.outputs[0],o.inputs[0]); lib._M[n]=m; return m
def rayo(a,b,r1,r2,c='#ffd58a',fu=.25,n='Rayo',nu=20):
    """cono de luz de a (fuerte) a b (se apaga)"""
    a,b=V(a),V(b); d=(b-a).normalized(); q=d.to_track_quat('Z','Y'); L=(b-a).length; v=[];uv=[]
    for j in range(7):
        u=j/6; r=r1+(r2-r1)*u
        for i in range(nu): v.append(a+q@V((r*cs(tau*i/nu),r*sn(tau*i/nu),L*u))); uv.append((i/nu,1-u))
    o=malla('Rayo',v,rejilla(nu,7),luzmat(n,c,fu),None,uv); o.visible_shadow=False; o.visible_diffuse=False; return o
def pez(p,loc,rot,e=1,c='#9fc3cf'):
    g=vac('Pez',loc,p); g.rotation_euler=rot; g.scale=(e,)*3; m=pinta('Pez'+c,c,.3,.14,5); loft('Pz',suaviza([(-.26,.012,.02,0),(-.18,.025,.05,0),(0,.05,.11,0),(.14,.045,.095,0),(.24,.02,.04,0),(.26,.006,.012,0)],22),m,g,18,rot=(0,R(90),0)); poly('PzC',[(-.24,0),(-.38,.11),(-.34,0),(-.38,-.11)],.02,m,g,b=.004)
    for s in(-1,1): esfera('Pzo',(.16,s*.043,.03),(.022,.010,.022),mat('Escl','#fffaf2',.25,coat=.8),g,nu=12,nv=8); esfera('Pzp',(.163,s*.052,.03),(.011,.006,.011),mat('OjoN','#1c1214',.12,coat=1),g,nu=10,nv=7)
    return g
def tambor(p,loc,e=1):
    g=vac('Tambor',loc,p); g.scale=(e,)*3; m=madera('MadTa','#9a4f2c'); so=pinta('Soga','#d8b06a',.9); loft('Tb',suaviza([(0,.62,.62,0),(.3,.72,.72,0),(.7,.76,.76,0),(1.15,.70,.70,0)],20),m,g,44); cu=vac('Cuero',(0,0,1.16),g); cil('Cuer',(0,0,.02),.72,.06,pinta('CueroT','#efdcb4',.7),cu,nu=48,bev=.02); toro('Ar',(0,0,1.08),.735,.035,so,g,nu=48); toro('Ar',(0,0,.25),.725,.03,so,g,nu=48)
    for i in range(14): a,b=tau*i/14,tau*(i+.5)/14; tubo('Z',[(.745*cs(a),.745*sn(a),1.08),(.79*cs((a+b)/2),.79*sn((a+b)/2),.66),(.735*cs(b),.735*sn(b),.25)],.016,so,g,nu=6); tubo('Z',[(.745*cs(a),.745*sn(a),1.08),(.79*cs(a-(b-a)/2),.79*sn(a-(b-a)/2),.66),(.735*cs(a-(b-a)),.735*sn(a-(b-a)),.25)],.016,so,g,nu=6)
    return g,cu
def caja_peces(p,loc,txt='YORO',e=1,rot=(0,0,0)):
    g=vac('Caja',loc,p); g.scale=(e,)*3; g.rotation_euler=rot; m=madera('MadCa','#b9834e')
    for z in(.14,.38,.62):
        for s in(-1,1): bl('Ta',(0,s*.42,z),(1.3,.05,.21),m,g,.012); bl('Ta',(s*.64,0,z),(.05,.84,.21),m,g,.012)
    for x in(-.62,.62):
        for y in(-.44,.44): bl('Esq',(x,y,.38),(.09,.09,.76),madera('MadP','#6d4a35'),g,.012)
    bl('Fd',(0,0,.03),(1.25,.8,.05),m,g,.01); texto('Yo',txt,(0,-.455,.40),.42,pinta('PintCr','#fbf1d8',.7),g,.006,font='LilitaOne-Regular.ttf'); r=random.Random(4); P=[]
    for i in range(30): P.append(pez(g,(r.uniform(-.48,.48),r.uniform(-.28,.28),.42+.012*i),(r.uniform(-.5,.5),r.uniform(-.7,.3),r.uniform(0,tau)),r.uniform(.7,1.0),['#9fc3cf','#c9d6d2','#e2a86a'][i%3]))
    return g,P
def farol_sol(p,loc,R_=1.7,sab=True):
    g=vac('Sol',loc,p); la=mat('Laton','#d9a441',.3,metal=.9); em=mat('SolM','#ffc65a',.5,em=1.2); o=esfera('SolE',(0,0,0),R_,em,g,nu=48,nv=30)
    for i in range(8): a=math.pi*i/8; toro('Me',(0,0,0),R_*1.01,.04,la,g,(R(90),0,a),nu=64,nv=8)
    for z in(-.5,0,.5): toro('Pa',(0,0,z*R_*1.25),R_*(1-(z*1.25)**2)**.5*1.01,.04,la,g,nu=64,nv=8)
    for i in range(16): a=tau*i/16; poly('Rayi',[(-.2*R_,0),(.2*R_,0),(0,(.55 if i%2 else .36)*R_)],.08,la,g,(1.03*R_*cs(a),0,1.03*R_*sn(a)),(0,math.pi/2-a,0),.02)
    neg=mat('SolCara','#8a4a1c',.6)
    for s in(-1,1): tubo('OjD',[(s*.52-.22,-R_*.93,.22),(s*.52,-R_*.96,.10),(s*.52+.22,-R_*.93 if s<0 else -R_*.90,.22)],.045,neg,g,nu=8)
    tubo('BoD',[(-.24,-R_*.99,-.35),(0,-R_*1.0,-.44),(.24,-R_*.99,-.35)],.04,neg,g,nu=8); cil('Pie',(0,0,-R_*1.12),R_*.5,R_*.25,la,g); return g,em
def sabana(p,loc,R_,alto,seed=0,abre=0):
    """tela que cae sobre una bola de radio R_ con la base a 'alto' por debajo del centro"""
    K=96;J=40; v=[];uv=[]
    for j in range(J):
        s=j/(J-1)*(math.pi/2*R_*1.06+alto*1.12); 
        for i in range(K):
            a=tau*i/K; r1=R_*1.05; q=min(s/r1,math.pi/2); r=r1*sn(q); z=r1*cs(q); ex=max(0,s-r1*math.pi/2); f=ex/alto; on=sn(11*a+1.3*sn(3*a))*.6+sn(17*a+2)*.25; r+=f*(.35+.26*on)*R_*.62; z-=ex*(.98-.05*f); z=max(z,-alto+.02+.03*on); v.append((r*cs(a),r*sn(a),z)); uv.append((a*2,s*1.0))
    m=mat('Sabana','#fff',.95,img=T+'rayas2.png',esc=(.0001,.22),bump=.2,bumpe=14,sss=0); m=pinta('SabanaB','#efe9dc',.95,.06,2,.35); o=malla('Sab',v,[q[::-1] for q in rejilla(K,J)],m,p,None,True,loc); return o
def pintado(tx,x,y,size,m,p=None,zf=None,ext=.012,rz=0):
    c=D.curves.new('Pin','FONT'); c.body=tx; c.font=D.fonts.load(os.path.abspath('LilitaOne-Regular.ttf'),check_existing=True); c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=ext; c.resolution_u=3; o=D.objects.new('Pin',c); lib.S.collection.objects.link(o); bpy.context.view_layer.update(); me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); D.objects.remove(o); me.materials.clear(); me.materials.append(m); o=D.objects.new('Pint',me); lib.S.collection.objects.link(o); o.parent=p; M_=Matrix.Rotation(rz,3,'Z')
    for q in me.vertices: w=M_@q.co; w=V((w.x+x,w.y+y,q.co.z)); w.z+=(zf or zt)(w.x,w.y)+.012; q.co=w
    return o
LETRAS=[('AFUERA TODO',9.3,2.0),('ES HIELO.',7.25,2.0),('AQUÍ LES PINTÉ',5.1,1.8),('UN CIELO.',3.0,2.1),('NO TOQUEN',.7,2.3),('LA LUNA',-1.6,2.4),('HASTA QUE',-4.0,2.2),('YO TOQUE',-6.2,2.3),('TRES VECES.',-8.5,2.2)]
def letrero_abuelo():
    pb=pinta('PinturaB','#f3ead6',.9,.10,2.5,.5)
    for tx,y,s in LETRAS: pintado(tx,0,y,s,pb)
def tras(letras=True,luzf=1,tapa=True):
    """detrás del cielo: lomo de tablas, vigas, poleas; techo de afuera a z=+11"""
    n,k=40,96; v=[];uv=[]
    for j in range(n):
        r=34*j/(n-1)
        for i in range(k): a=tau*i/k; x,y=r*cs(a),r*sn(a); v.append((x,y,zt(x,y))); uv.append((x/68+.5,y/68+.5))
    malla('Lomo',v,rejilla(k,n),tablas('TabL',(4,4)),None,uv); m=madera('MadV','#6d4a35'); la=mat('Laton','#d9a441',.3,metal=.9)
    for s in(-1,1):
        for X in(11.5,18): 
            P_=[(s*X,y,zt(s*X,y)+.25) for y in np.linspace(-24,24,17)]; tubo('Viga',P_,.32,m,nu=8)
    for y in(-11.6,12.2,17,24): tubo('Viga',[(x,y,zt(x,y)+.2) for x in np.linspace(-24,24,17)],.28,m,nu=8)
    # bóveda de afuera
    if not tapa:
        if letras: letrero_abuelo()
        mundo('#7f8fd0',.42*luzf); fondo_camara('#171a33'); area((-9,-9,24),(0,0,0),4200*luzf,9,'#a9bcf4'); area((12,12,22),(0,0,0),2600*luzf,8,'#e2b6d8'); return
    v=[]; 
    for j in range(20):
        r=40*(j/19)
        for i in range(48): a=tau*i/48; v.append((r*cs(a),r*sn(a),12-24*(r/40)**2.4))
    bo=malla('Bov',v,rejilla(48,20),pinta('Boveda','#5a5f80',.95,.2,.6,.6)); bo.visible_diffuse=False; bo.visible_shadow=False
    for i in range(10):
        a=tau*i/10+.2; tubo('Cost',[(q*cs(a),q*sn(a),11.8-24*(q/40)**2.4) for q in np.linspace(1.6,38,14)],.38,m,nu=8)
    for i,(x,y) in enumerate([(-13,9),(13,11),(-15,-4),(14,-5),(-5,17),(6,18)]): h=11.6-24*(math.hypot(x,y)/40)**2.4; cil('Poste',(x,y,(h+zt(x,y))/2),.30,h-zt(x,y),m); tubo('Man',[(x,y,h-2.4),(x*.75,y*.75,h-.2+.9)],.16,m,nu=8)
    if letras: letrero_abuelo()
    mundo('#7f8fd0',.42*luzf); area((-9,-9,14),(0,3,0),2600*luzf,8,'#9db4f0'); area((12,12,13),(0,4,0),1500*luzf,7,'#d9a8d8')
def maquinas():
    """engranes, poleas y cuerdas; devuelve lista (objeto, velocidad)"""
    G=[]; lat=pinta('Cobre','#b8743c',.42,.2,3,.2); lat2=pinta('Verdin','#4f8f84',.5,.2,3,.2); ro=pinta('Rojo','#b5483a',.5,.18,3,.2); m=madera('MadV','#6d4a35')
    for loc,r,n,c,vel in(((-6.2,12.0,3.6),3.3,22,lat,.35),((-1.9,12.2,6.1),1.7,11,lat2,-.70),((3.4,12.6,3.4),2.6,17,ro,.45),((6.9,12.2,6.0),1.9,13,lat,-.60),((9.8,12.7,2.6),2.0,13,lat2,.6),((-10.6,11.7,5.6),1.6,11,ro,-.75)): G.append((engrane(None,loc,r,n,c),vel)); tubo('Eje',[(loc[0],loc[1]+.2,loc[2]),(loc[0],loc[1]+2,loc[2])],.18,m,nu=10); cil('Sop',(loc[0],loc[1]+1.2,(loc[2]+zt(loc[0],loc[1]))/2),.2,loc[2]-zt(loc[0],loc[1]),m)
    so=pinta('Soga','#d8b06a',.9)
    for i,(x,y,z,r) in enumerate([(-7.8,5.6,7.2,.7),(-3.4,8.6,8.2,.6),(7.6,6.4,7.4,.75),(3.2,9.4,8.6,.5)]):
        G.append((polea(None,(x,y,z),r),1.6*(-1)**i)); tubo('Cu',[(x,y,z+3),(x,y,z+r*.3)],.05,m,nu=6)
        for s in(-1,1): tubo('So',[(x+s*r*.84,y,z),(x+s*r*.84,y,zt(x,y)+(.2 if s>0 else 2.2))],.055,so,nu=7)
        esfera('Pesa',(x-r*.84,y,zt(x,y)+1.8),(.35,.35,.5),pinta('Hierro','#57606e',.4,.1),None); G
    return G
def pino(p,loc,e,seed=0,nieve=0):
    n='Pino%d%d'%(seed%3,nieve)
    if n not in D.meshes:
        v=[];F=[];r=random.Random(seed%3); K=16
        for q,(z,ra,h) in enumerate([(.55,.95,1.25),(1.25,.78,1.15),(1.95,.58,1.05),(2.6,.38,.95)]):
            b=len(v); 
            for i in range(K): a=tau*i/K; rr=ra*(1 if i%2 else .78)*r.uniform(.93,1.07); v.append((rr*cs(a),rr*sn(a),z-(.10 if i%2 else 0)))
            v.append((0,0,z+h)); v.append((0,0,z+.12)); F+=[(b+i,b+(i+1)%K,b+K) for i in range(K)]+[(b+(i+1)%K,b+i,b+K+1) for i in range(K)]
        b=len(v)
        for i in range(8): a=tau*i/8; v+=[(.13*cs(a),.13*sn(a),0),(.11*cs(a),.11*sn(a),.8)]
        fa=len(F); F+=[(b+2*i,b+2*((i+1)%8),b+2*((i+1)%8)+1,b+2*i+1) for i in range(8)]
        me=D.meshes.new(n); me.from_pydata(v,[],F); me.materials.append(nevado('PinoV','#3f7a55',nieve)); me.materials.append(madera('MadT','#7a5236')); me.polygons.foreach_set('material_index',[0]*fa+[1]*8); me.update()
    o=D.objects.new('Pino',D.meshes[n]); lib.S.collection.objects.link(o); o.parent=p; o.location=loc; o.scale=(e,e,e*(1+.15*sn(seed*3.1))); o.rotation_euler[2]=seed*1.7; return o
def nevado(n,c,k=1,c2='#f4f7fb',esc=1.5,um=.5):
    """color con manchas de nieve (arriba y según ruido); k 0..1 cuánta nieve"""
    n=n+str(k)
    if n in lib._M: return lib._M[n]
    m=pinta(n,c,.9,.18,esc*1.3,.3); nt=m.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; L=nt.links.new; src=b.inputs['Base Color'].links[0].from_socket
    ge=N('ShaderNodeNewGeometry'); sx=N('ShaderNodeSeparateXYZ'); L(ge.outputs['Normal'],sx.inputs[0]); z=N('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=esc; z.inputs['Detail'].default_value=3; L(ge.outputs['Position'],z.inputs[0]); a=N('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; L(sx.outputs[2],a.inputs[0]); a.inputs[1].default_value=.28; L(z.outputs[0],a.inputs[2]); r=N('ShaderNodeMapRange'); L(a.outputs[0],r.inputs[0]); u=.98-.42*k; r.inputs[1].default_value=u-.02; r.inputs[2].default_value=u+.03; mx=N('ShaderNodeMix'); mx.data_type='RGBA'; L(r.outputs[0],mx.inputs[0]); L(src,mx.inputs[6]); mx.inputs[7].default_value=lin(c2); L(mx.outputs[2],b.inputs['Base Color']); return m
def ruido2(x,y,s=0): return (sn(x*.021+s)*cs(y*.017+1.3*s)+.5*sn(x*.053+2.1+s)*sn(y*.047+s)+.25*sn(x*.11+y*.09+s))
def hv(x,y):  # altura del valle
    d=abs(x+18*sn(y*.008)); lado=max(0,(d-95)/60); return 3.2*ruido2(x,y,1)*min(1,max(0,(math.hypot(x,y)-36)/30))+26*lado**1.4*(1+.35*ruido2(x*1.7,y*1.7,4))
def cupula(x,y,nom=None,e=1,rz=0,z=None,seed=1,letrero=True,escot=True,alto=1.55):
    """un cielo visto por fuera"""
    r=random.Random(seed); g=vac('Cup',(x,y,hv(x,y)-.4 if z is None else z)); g.scale=(e,e,e*alto); g.rotation_euler[2]=rz; an=[(12.3*(1-(q/34)**2.6)**.5 if q<34 else 0,q,q,0) for q in list(34*np.sin(np.linspace(math.pi/2,.02,26)))]
    c=['#a9774f','#9a6b52','#b58557','#8f6a5a'][seed%4]; m=nevado('Cup'+c,c,.34,esc=.16); uvm=tablas('TabC',(1,1)); bn=m.node_tree.nodes['Principled BSDF']
    loft('CuT',an,m,g,72); mv=madera('MadV','#6d4a35'); la=mat('Laton','#d9a441',.3,metal=.9)
    for i in range(14): a=tau*i/14+.1; tubo('CoE',[(q*cs(a),q*sn(a),12.36*(1-(min(q,33.99)/34)**2.6)**.5) for q in 34*np.sin(np.linspace(math.pi/2,.11,16))],.27,mv,g,nu=7)
    toro('AniT',(0,0,12.12),3.75,.36,mv,g,nu=64,nv=8)
    for q in(12,21.5,29): toro('Ani',(0,0,12.33*(1-(q/34)**2.6)**.5),q,.22,mv,g,nu=80,nv=6)
    toro('Zoc',(0,0,.2),34.2,.7,pinta('PiedraZ','#8d8a92',.95,.2,1),g,nu=80,nv=10)
    # parches y chimeneas
    for i in range(9): a=r.uniform(0,tau); q=r.uniform(14,30); zz=12.4*(1-(q/34)**2.6)**.5; bl('Par',(q*cs(a),q*sn(a),zz),(r.uniform(2,3.4),r.uniform(1.4,2.2),.16),pinta('Par%d'%(i%3),['#c9925a','#6f8f8a','#b5604a'][i%3],.85),g,.04,(-(q/34)**2*.9*sn(a)*1.1,(q/34)**2*.9*cs(a)*1.1,r.uniform(0,3)))
    for i in range(3): a=r.uniform(0,tau); q=r.uniform(9,17); zz=12.2*(1-(q/34)**2.6)**.5; cil('Chi',(q*cs(a),q*sn(a),zz+.9),.35,2,pinta('Hierro','#57606e',.4,.1),g); cil('ChiS',(q*cs(a),q*sn(a),zz+2.1),.6,.2,pinta('Hierro','#57606e',.4,.1),g,r2=.1)
    if escot: escotilla(g,(0,0,12.34))
    if nom and letrero: q=cartel(g,(0,-36.5,1.5),nom,17); q.scale[2]=1/alto
    return g
def escotilla(p,loc,abre=0,r=1.35):
    g=vac('Escot',loc,p); la=mat('Laton','#d9a441',.3,metal=.9); toro('EsA',(0,0,.06),r,.17,la,g,nu=48,nv=12); h=vac('EsT',(0,r,.12),g); cil('EsTa',(0,-r,.06),r*.97,.14,tablas('TabE',(1,1)),h,nu=48,bev=.03); toro('EsTr',(0,-r,.09),r*.95,.05,la,h,nu=48,nv=8)
    for y in(-.6,.6): bl('EsB',(0,-r+y*r,.15),(r*1.5,.18,.05),la,h,.015)
    toro('EsAg',(0,-r*1.6,.22),.16,.03,la,h,(R(70),0,0),nu=20,nv=8); h.rotation_euler[0]=R(-abre); return g,h
def cartel(p,loc,tx,w,rz=0,post=True):
    g=vac('Cart',loc,p); g.rotation_euler[2]=rz; m=pinta('CarC','#f3e2bd',.8,.08,1); h=w*.24; 
    if post: 
        for s in(-1,1): cil('CaP',(s*w*.36,w*.046,h*.9),w*.028,h*2.2,madera('MadV','#6d4a35'),g)
    for i in(0,1): bl('CaT',(0,0,h*(1.35+.5*i)),(w*(1 if i else .97),w*.03,h*.48),m,g,.02*w,(0,R(1.2*(-1)**i),0))
    s=min(h*.80,w*1.45/max(4,len(tx))); texto('CaX',tx,(0,-w*.022,h*1.60),s,pinta('PintN','#28345c',.8),g,.01*w,font='LilitaOne-Regular.ttf'); return g
def cielo_afuera(sol_=(-.28,1,.12),k=1):
    w=D.worlds.new('WA'); lib.S.world=w; w.use_nodes=True; nt=w.node_tree; N=nt.nodes.new; L=nt.links.new; b=nt.nodes['Background']; tc=N('ShaderNodeTexCoord'); s=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'],s.inputs[0]); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements
    cols=[(0,'#ffd9a0'),(.03,'#ffd08e'),(.12,'#ffb98f'),(.26,'#e6b4bf'),(.45,'#a7c0e2'),(.8,'#6f9fdc')]; e[0].position=0; e[0].color=lin(cols[0][1]); e[1].position=1; e[1].color=lin('#5a8cd0')
    for p,c in cols[1:]: q=e.new(p); q.color=lin(c)
    L(s.outputs[2],r.inputs[0]); 
    d=V(sol_).normalized(); dp=N('ShaderNodeVectorMath'); dp.operation='DOT_PRODUCT'; L(tc.outputs['Generated'],dp.inputs[0]); dp.inputs[1].default_value=d; pw=N('ShaderNodeMath'); pw.operation='POWER'; mx0=N('ShaderNodeMath'); mx0.operation='MAXIMUM'; L(dp.outputs['Value'],mx0.inputs[0]); mx0.inputs[1].default_value=0; L(mx0.outputs[0],pw.inputs[0]); pw.inputs[1].default_value=26; m=N('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type='ADD'; L(pw.outputs[0],m.inputs[0]); L(r.outputs[0],m.inputs[6]); m.inputs[7].default_value=(1.3,.72,.28,1); L(m.outputs[2],b.inputs[0]); b.inputs[1].default_value=.8*k
    sol(tuple(-d*1.0+V((0,0,-.10))),4.2*k,'#ffc27a',3); q=esfera('SolD',tuple(d*1500),88,mat('SolDi','#fff0b8',.5,em=16),nu=40,nv=24); q.visible_shadow=False; q.visible_diffuse=False
def afuera(cups=True,pinos=420,k=1):
    cielo_afuera(k=k); 
    X=np.linspace(-330,330,111); Y=np.linspace(-90,560,110); v=[(x,y,hv(x,y)) for y in Y for x in X]; n=len(X); malla('Terr',v,rejilla(n,len(Y),False),nevado('Pasto','#8db55a',.46,esc=.05))
    r=random.Random(21); C=[(0,0,34)]
    if cups:
        L=[('GRACIAS',-52,112,1),('CHOLUTECA',42,128,1),('ANTIGUA',-20,215,1),('SUCHITOTO',68,235,1),('GRANADA',-78,285,1)]+[(None,x,y,1) for x,y in[(8,310),(-36,385),(52,345),(-100,190),(100,150),(20,440),(-70,470),(80,430),(-8,520),(120,310),(-130,370),(-120,90)]]
        for i,(nm,x,y,e) in enumerate(L):
            C.append((x,y,36)); 
            if i<5: cupula(x,y,nm,e,seed=i+1)
            else: lejos(x,y,i)
    c=0
    while c<pinos:
        x,y=r.uniform(-240,240),r.uniform(-60,480)
        if cups and any(nm and abs(x-a)<19 and b-82<y<b-30 for nm,a,b,_ in L): continue
        if any(math.hypot(x-a,y-b)<q+6 for a,b,q in C) or (abs(x+18*sn(y*.008))<60 and r.random()<.72): continue
        pino(None,(x,y,hv(x,y)-.2),r.uniform(2.6,4.6),c,.5); c+=1
    for j,(yy,al,c1) in enumerate([(610,92,'#8c96b8'),(760,140,'#a7a3c6'),(950,190,'#c6aec6')]):
        P_=[(x,al*(.55+.45*(.5*sn(x*.006+j*2)+.3*sn(x*.017+j)+.2*sn(x*.041+3*j)))) for x in np.linspace(-1000,1000,160)]; m=mat('Mont%d'%j,c1,1,em=.30); malla('Mont',[(x,yy,-20) for x,_ in P_]+[(x,yy+60,z) for x,z in P_],[(i,i+1,161+i,160+i) for i in range(159)],m)
def lejos(x,y,i):
    n='CupL'
    if n not in D.meshes:
        o=cupula(0,0,None,1,z=0,seed=2,escot=False); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); import bmesh; bm=bmesh.new(); ms=[]
        for q in o.children_recursive:
            if q.type!='MESH': continue
            me=D.meshes.new_from_object(q.evaluated_get(dg)); me.transform(q.matrix_world); k=len(ms); ms.append(q.data.materials[0]); me.polygons.foreach_set('material_index',[k]*len(me.polygons)); bm.from_mesh(me)
        me=D.meshes.new(n); bm.to_mesh(me); [me.materials.append(q) for q in ms]; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.use_fake_user=True
        for q in list(o.children_recursive)+[o]: D.objects.remove(q)
    o=D.objects.new('CupL',D.meshes[n]); lib.S.collection.objects.link(o); o.location=(x,y,hv(x,y)-.4); o.rotation_euler[2]=i; return o
class Guara:
    def __init__(g,e=1):
        g.r=vac('Guara'); g.r.scale=(e,)*3; ro=pinta('GuR','#d8362f',.6,.12,5); az=pinta('GuA','#2d6fb8',.6,.12,5); am=pinta('GuY','#f2bb35',.6,.1,5); loft('GuC',suaviza([(-.35,.03,.03,0),(-.15,.10,.10,0),(.1,.13,.13,0),(.3,.09,.09,0),(.42,.09,.09,0),(.52,.03,.03,0)],20),ro,g.r,16,rot=(R(90),0,0)); esfera('GuB',(0,-.50,-.03),(.03,.07,.05),mat('Pico2','#2c2622',.4),g.r,nu=12,nv=8); g.al=[]
        for s in(-1,1): 
            q=vac('GuW',(s*.08,-.08,.05),g.r); 
            for w0,w1,d,c in((0,.42,.30,ro),(.34,.72,.26,am),(.62,1.12,.22,az)): poly('Gw',[(s*w0,-d*.5),(s*w1,-d*.35),(s*w1*1.02,d*.45),(s*w0,d*.75)],.02,c,q,rot=(R(-90),0,0),b=.006)
            g.al.append((s,q))
        for x in(-.05,.05): tubo('GuT',[(x,.3,0),(x*1.6,.75,-.02),(x*1.2,1.15,-.05)],[.05,.05,.01],ro if x<0 else az,g.r,nu=8)
    def vuela(g,t,s=0): 
        a=math.sin(t*13+s)
        for q,o in g.al: o.rotation_euler=(0,-q*R(35*a+8),0)

def palmera(p,loc,e=1,sem=1,nieve=0):
    r=random.Random(sem); g=vac('Palm',loc,p); g.scale=(e,)*3; tubo('PlT',[(0,0,0),(.15,0,1.3),(.10,0,2.6),(.30,0,3.9)],[.22,.16,.14,.12],madera('MadPl','#a07a52'),g,nr=22,nu=12); m=nevado('Hpal','#4f9a55',nieve,esc=2); g2=vac('Cop',(.30,0,3.9),g)
    for i in range(11):
        a=tau*i/11+r.uniform(-.1,.1); L=r.uniform(1.7,2.2); v=[];K=11
        for j in range(K):
            u=j/(K-1); z=.55*sn(u*2.2)-1.35*u*u; w=.30*sn(math.pi*min(1,u*.93+.07))**.7*(1 if j%2 else .72)
            for k in(-1,0,1): v.append((L*u*cs(a)-k*w*sn(a),L*u*sn(a)+k*w*cs(a),z-abs(k)*.10))
        F=[(j*3+k,j*3+k+1,j*3+k+4,j*3+k+3) for j in range(K-1) for k in(0,1)]; o=malla('Hj',v,F,m,g2); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.02
    for i in range(4): esfera('Coco',(.16*cs(i*1.7),.16*sn(i*1.7),-.12),.12,pinta('Coco','#6b4a2e',.7),g2,nu=14,nv=10)
    return g,g2
def muneco_nieve(p,loc,e=1,rz=0):
    g=vac('MuN',loc,p); g.scale=(e,)*3; g.rotation_euler[2]=rz; n=pinta('NieveB','#f4f7fc',.9,.04,2,.3); ng=mat('OjoN','#1c1214',.12,coat=1)
    for z,q in((.42,.52),(1.10,.38),(1.65,.29)): esfera('Mn',(0,0,z),q,n,g)
    for s in(-1,1): esfera('Mo',(s*.10,-.26,1.72),.035,ng,g,nu=12,nv=8); tubo('Mb',[(s*.33,0,1.18),(s*.62,-.05,1.38),(s*.82,-.05,1.62)],[.03,.025,.015],madera(),g,nu=7)
    loft('Mz',[(0,.05,.05,0),(.30,.006,.006,0)],pinta('Zana','#ee8a34',.6),g,12,loc=(0,-.26,1.64),rot=(R(95),0,0)); tubo('Mbo',[(-.11,-.255,1.56),(0,-.275,1.52),(.11,-.255,1.56)],.014,ng,g,nu=6)
    q=vac('Cz',(0,0,1.10),g); class_=type('X',(),{})(); class_.cab=q; sombrero(class_,.82,.74,-6); toro('Bufn',(0,0,1.40),.27,.07,pinta('Bufanda','#e8564c',.95,.14,8,.6),g,nu=30,nv=10); return g
def flor(p,loc,c='#f06a7c',e=1):
    g=vac('Flor',loc,p); g.scale=(e,)*3; v=pinta('Tallo','#5f9a58'); tubo('Ta',[(0,0,0),(.02,0,.14),(0,0,.30)],.016,v,g,nu=7); q=vac('FlC',(0,0,.30),g); q.rotation_euler[0]=R(40)
    for i in range(6): a=tau*i/6; esfera('Pe',(.075*cs(a),.075*sn(a),.01),(.062,.04,.02),pinta('Pet'+c,c,.6),q,(0,0,a),nu=14,nv=9)
    esfera('Ce',(0,0,.02),.042,pinta('Cen','#f2b63c',.6),q,nu=14,nv=9)
    for s in(-1,1): esfera('Ho',(s*.07,0,.10),(.08,.025,.012),v,g,(0,R(-s*28),0),nu=12,nv=8)
    return g,q
def copos(n,caja_,c,sem=3,vel=(1.2,.3,-2.2),r0=(.012,.035)):
    r=random.Random(sem); m=mat('Copo','#ffffff',.8,em=.35); G=[(esfera('Cp',(0,0,-99),r.uniform(*r0),m,nu=7,nv=5),[r.random() for _ in range(3)],r.uniform(.8,1.25)) for _ in range(n)]; L=V(caja_); c=V(c)
    def an(t):
        for o,p,k in G: o.location=c+V([((p[i]+vel[i]*k*t/L[i])%1-.5)*L[i]+(.12*sn(t*3+p[0]*9) if i<2 else 0) for i in range(3)])
    return an
def volcan(x,y,al,ra):
    v=[];K=40;J=14
    for j in range(J):
        u=j/(J-1); rr=ra*(1-u)**1.35+ra*.07
        for i in range(K): a=tau*i/K; k=1+.06*sn(5*a+u*3)+.04*sn(11*a); v.append((x+rr*k*cs(a),y+rr*k*sn(a),hv(x,y)-3+al*u))
    malla('Volc',v,rejilla(K,J),nevado('Volcan','#6f7f9c',.25,esc=.05)); m=mat('Humo','#f3dcd2',1)
    for i in range(6): esfera('Hu',(x+i*3.2,y,hv(x,y)+al+2+i*3.6),3.2+i*1.1,m,nu=16,nv=10)
def arco_antigua(x,y,noche=True):
    """el arco amarillo de Antigua, estilizado"""
    g=vac('Arco',(x,y,0)); am=pinta('Ama','#eeb040',.85,.10,.9,.3); bl_=pinta('CalC','#f8ecd0',.85,.07,1.5,.3); w,h=9.0,5.6; pts=[(-w/2,0),(-w/2,h),(w/2,h),(w/2,0),(1.9,0)]+[(1.9*cs(a),2.6+1.9*sn(a)) for a in np.linspace(0,math.pi,15)]+[(-1.9,0)]; poly('Aa',pts,1.5,am,g,b=.03)
    for z in(h,3.95): bl('Ac',(0,0,z+.55*(z<h)),(w+.3,1.8,.18),bl_,g,.04)
    poly('Ab',[(2.05*cs(a),2.6+2.05*sn(a)) for a in np.linspace(0,math.pi,17)]+[(1.88*cs(a),2.6+1.88*sn(a)) for a in np.linspace(math.pi,0,17)],1.62,bl_,g,b=.01); bl('Tw',(0,0,h+.75),(1.7,1.5,1.5),am,g,.04); bl('Tc',(0,0,h+1.5),(1.95,1.75,.14),bl_,g,.03); reloj(g,(0,-.78,h+.80),.46,12); v=loft('Acu',[(h+1.55+.62*sn(a),.72*cs(a),.72*cs(a),0) for a in np.linspace(0,1.45,10)],pinta('CupA','#e9dfc8',.7,.08),g,30); cil('Al',(0,0,h+2.3),.12,.35,bl_,g)
    for s in(-1,1):
        for z,k in((1.0,1.3),(4.35,.8)): ventana(g,s*3.2,-.77,z,.7,k,bl_,mat('LuzN','#ffc46b',.5,em=5) if noche else mat('VidD','#5f7f92',.15,coat=.6))
    return g

def fondo_camara(c):
    """lo que ve la cámara detrás de todo, sin cambiar la luz"""
    nt=lib.S.world.node_tree; o=[q for q in nt.nodes if q.type=='OUTPUT_WORLD'][0]; b=nt.nodes['Background']; n=nt.nodes.new('ShaderNodeBackground'); n.inputs[0].default_value=lin(c); lp=nt.nodes.new('ShaderNodeLightPath'); m=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(lp.outputs['Is Camera Ray'],m.inputs[0]); nt.links.new(b.outputs[0],m.inputs[1]); nt.links.new(n.outputs[0],m.inputs[2]); nt.links.new(m.outputs[0],o.inputs[0]); return n
def cielo_grad(cols,k=.6):
    w=D.worlds.new('WG'); lib.S.world=w; w.use_nodes=True; nt=w.node_tree; b=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=lin(cols[0][1]); e[0].position=cols[0][0]; e[1].position=cols[-1][0]; e[1].color=lin(cols[-1][1])
    for p,c in cols[1:-1]: q=e.new(p); q.color=lin(c)
    nt.links.new(tc.outputs['Generated'],s.inputs[0]); nt.links.new(s.outputs[2],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs[0]); b.inputs[1].default_value=k
