"""El pueblo bajo el cielo pintado: catedral, casas, cielo, nubes, luna, escaleras, sillas."""
from lib import *
import lib
def S_(): return lib.S
T='tex/'
def bl(n,loc,dim,m,p=None,b=.05,rot=(0,0,0),uvk=1,seg=4):
    o=caja(n,loc,dim,m,p,b,rot,uvk)
    for q in o.modifiers: q.segments=seg
    return o
def poly(n,pts,prof,m,p=None,loc=(0,0,0),rot=(0,0,0),b=.02):
    """silueta (x,z) extruida en y"""
    k=len(pts); v=[(x,-prof/2,z) for x,z in pts]+[(x,prof/2,z) for x,z in pts]; f=[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)]
    o=malla(n,v,f,m,p,None,False,loc,rot); 
    if b: q=o.modifiers.new('b','BEVEL'); q.width=b; q.segments=3; q.limit_method='ANGLE'; q.angle_limit=R(40); q.harden_normals=True; o.data.polygons.foreach_set('use_smooth',[True]*(k+2))
    return o
def arco(w,h,n=10): return [(-w/2,0)]+[(-w/2*cs(a),h-w/2+w/2*sn(a)) for a in np.linspace(0,math.pi,n)]+[(w/2,0)]
def pinta(n,c,ro=.7,am=.16,es=2.2,bump=.25):
    """pintura a mano: tono que varía, orillas gastadas"""
    if n in lib._M: return lib._M[n]
    m=mat(n,c,ro); nt=m.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; L=nt.links.new
    tc=N('ShaderNodeTexCoord'); z=N('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=es; z.inputs['Detail'].default_value=5; z.inputs['Distortion'].default_value=1.2; L(tc.outputs['Object'],z.inputs[0])
    r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; q=lin(c); import colorsys
    h,l,s=colorsys.rgb_to_hls(*q[:3]); e[0].position=.32; e[1].position=.68
    e[0].color=(*colorsys.hls_to_rgb((h-.015)%1,l*(1-am*1.6),min(1,s*1.05)),1); e[1].color=(*colorsys.hls_to_rgb((h+.01)%1,min(1,l*(1+am)),s),1); L(z.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color'])
    z2=N('ShaderNodeTexNoise'); z2.inputs['Scale'].default_value=es*7; z2.inputs['Detail'].default_value=3; L(tc.outputs['Object'],z2.inputs[0]); bu=N('ShaderNodeBump'); bu.inputs['Strength'].default_value=bump; bu.inputs['Distance'].default_value=.03; L(z2.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal'])
    return m
def madera(n='Madera',c='#a8693a'): 
    if n in lib._M: return lib._M[n]
    m=pinta(n,c,.6,.22,3,.35); z=[q for q in m.node_tree.nodes if q.type=='TEX_NOISE'][0]; mp=m.node_tree.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(5,5,.6); l=z.inputs[0].links[0]; s=l.from_socket; m.node_tree.links.new(s,mp.inputs[0]); m.node_tree.links.new(mp.outputs[0],z.inputs[0]); return m
def tejas(n,w,l,m,p=None,loc=(0,0,0),rot=(0,0,0),paso=.24,fila=.34,seed=1):
    """agua de tejas: x a lo ancho, baja por -y"""
    r=random.Random(seed); v=[];F=[]; nx=int(w/paso); ny=int(l/fila)+1; K=7
    for j in range(ny):
        for i in range(nx):
            x=(i+.5)*w/nx-w/2+r.uniform(-.012,.012); y0=-j*fila; y1=y0-fila*1.22; a=r.uniform(-.05,.05); dz=.02+r.uniform(0,.02); b0=len(v)
            for y,ra,z in((y0,paso*.46,dz),(y1,paso*.56,dz+.055)):
                for q in(1,.78):
                    for k in range(K): t=math.pi*k/(K-1); v.append((x-ra*q*cs(t)+a*(y-y0),y,z+ra*q*sn(t)*.75))
            for q0,q1 in((0,2),(3,1),(2,3)):
                for k in range(K-1): F.append((b0+q0*K+k,b0+q0*K+k+1,b0+q1*K+k+1,b0+q1*K+k))
    for i in range(1): b0=len(v); v+=[(-w/2,0,0),(w/2,0,0),(w/2,-l,0),(-w/2,-l,0)]; F.append((b0,b0+3,b0+2,b0+1))
    return malla(n,v,F,m,p,None,True,loc,rot)
TEJA=lambda: pinta('Teja','#c8603c',.75,.25,1.6,.3)
def ventana(p,x,y,z,w,h,marco,luz,post=None,rot=0,flor=None):
    g=vac('V',(x,y,z),p); g.rotation_euler[2]=rot; bl('VF',(0,.02,h/2),(w,.06,h),luz,g,.01); 
    for s in(-1,1): bl('VM',(s*w/2,-.03,h/2),(.09,.12,h+.12),marco,g,.03)
    for z_ in(0,h): bl('VM',(0,-.03,z_),(w+.2,.14,.1),marco,g,.03)
    bl('VC',(0,-.02,h/2),(.05,.06,h),marco,g,.01); bl('VC',(0,-.02,h*.55),(w,.06,.05),marco,g,.01)
    if post:
        for s in(-1,1): bl('Post',(s*(w/2+w*.27),-.06,h/2),(w*.46,.05,h),post,g,.02,(0,0,s*R(-14)))
    if flor:
        bl('Mac',(0,-.2,-.06),(w*.95,.22,.16),madera(),g,.03); r=random.Random(int(x*77+z*13))
        for i in range(12): esfera('Hoj',(r.uniform(-.45,.45)*w,-.2+r.uniform(-.08,.08),.06+r.uniform(0,.08)),r.uniform(.05,.08),pinta('Hoja','#5f9a58'),g,nu=10,nv=7)
        for i in range(9): esfera('Flo',(r.uniform(-.45,.45)*w,-.24+r.uniform(-.1,.06),.13+r.uniform(0,.09)),r.uniform(.035,.055),flor,g,nu=10,nv=7)
    return g
def casa(x,y,rz,w,d,h,c,post,seed=1,noche=False,p=None):
    r=random.Random(seed); g=vac('Casa',(x,y,0),p); g.rotation_euler[2]=rz; mu=pinta('Muro'+c,c,.85,.12,1.1,.35); mar=madera('MadC','#7d4b2c'); po=pinta('Post'+post,post,.6)
    luz=mat('LuzN','#ffc46b',.5,em=5) if noche else mat('VidD','#5f7f92',.15,coat=.6)
    bl('Cuerpo',(0,0,h/2),(w,d,h),mu,g,.09); bl('Zoc',(0,0,.18),(w+.08,d+.08,.42),pinta('Zoc','#9c6b57',.9),g,.05)
    al=h*.0+w*0+d*.32; ang=math.atan2(al,d/2+.35); L=math.hypot(al,d/2+.35)
    for s in(0,math.pi): q=vac('Agua',(0,0,h+al),g); q.rotation_euler[2]=s; tejas('Tejas',w+.7,L,TEJA(),q,(0,0,.02),(ang,0,0),seed=seed+int(s))
    poly('Hast',[(-d/2,0),(d/2,0),(0,al)],w*.98,mu,g,(0,0,h-.02),(0,0,R(90)),.02); tubo('Cumb',[(-w/2-.37,0,h+al+.05),(0,0,h+al+.03),(w/2+.37,0,h+al+.05)],.13,TEJA(),g)
    n=max(1,int(w/1.5)); pu=r.randrange(n)
    for i in range(n):
        x_=(i+.5)*w/n-w/2
        if i==pu: poly('Pue',arco(.86,1.75),.1,madera('MadP','#6d4a35'),g,(x_,-d/2-.02,0)); poly('PueM',arco(1.06,1.87),.08,mar,g,(x_,-d/2-.0,0)); esfera('Per',(x_+.28,-d/2-.1,.85),.04,mat('Laton','#d9a441',.3,metal=.9),g,nu=12,nv=8)
        else: ventana(g,x_,-d/2-.02,.95,.62,.85,mar,luz,po,flor=pinta('Flor'+str(seed%3),['#f06a7c','#f2b63c','#ffffff'][seed%3]))
    bl('Alero',(0,-d/2-.15,h-.05),(w+.3,.12,.12),mar,g,.03)
    return g
def azulejo():
    m=mat('Azulejo','#d9b13a',.25,coat=.6); nt=m.node_tree; k=nt.nodes.new('ShaderNodeTexChecker'); k.inputs['Scale'].default_value=7; k.inputs[1].default_value=lin('#e2bb3e'); k.inputs[2].default_value=lin('#3f8f5f'); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['UV'],k.inputs[0]); nt.links.new(k.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']); return m
def copon(p,x,y,z,e,m):
    return loft('Copon',[(q*e,a*e,a*e,0) for q,a in((0,.17),(.06,.17),(.09,.09),(.2,.1),(.34,.2),(.46,.19),(.54,.08),(.62,.1),(.7,.02))],m,p,20,loc=(x,y,z))
def reloj(p,loc,r,hora=11.87):
    g=vac('Reloj',loc,p); cil('RA',(0,0,0),r,.12,pinta('RelV','#2f6b66',.5),g,rot=(R(90),0,0),bev=.03,nu=48); cil('RB',(0,-.05,0),r*.86,.06,pinta('RelB','#f7f1e2',.6,.05),g,rot=(R(90),0,0),nu=48); cil('RC',(0,-.075,0),r*.5,.05,g.children[0].data.materials[0],g,rot=(R(90),0,0),nu=40)
    neg=mat('Neg','#26302f',.5)
    for i,t in enumerate(['XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI']): a=tau*i/12; texto('H',t,(r*.68*sn(a),-.088,r*.68*cs(a)),r*.2,neg,g,.004,(R(90),0,0),font='Poppins-ExtraBold.ttf').rotation_euler=Euler((R(90),a,0),'XYZ')
    man=[]; 
    for a,l,w in((hora/12*360,.42,.055),(hora%1*360,.64,.04)):
        q=vac('Man',(0,-.12,0),g); q.rotation_euler[1]=R(a); poly('M',[(-r*w,-r*.12),(r*w,-r*.12),(r*w*.6,r*l*.9),(0,r*l*1.05),(-r*w*.6,r*l*.9)],.02,pinta('ManC','#f2c14e',.4),q,b=.004)
    esfera('Eje',(0,-.13,0),r*.07,mat('Laton','#d9a441',.3,metal=.9),g); return g
def catedral(x,y,noche=False):
    """fachada mira a -Y; torre a la izquierda (como la de Comayagua)"""
    g=vac('Catedral',(x,y,0)); cr=pinta('Cal','#f0dcae',.88,.1,.8,.35); cl=pinta('CalC','#f8ecd0',.85,.07,1.5,.3); som=mat('Hueco','#2c2230',.9) if not noche else mat('HuecoN','#ffb65a',.6,em=2.2); mad=madera('MadG','#7a4424')
    # torre
    tx,tw=-4.0,3.0; t=vac('Torre',(tx,0,0),g)
    for z0,z1,k in((0,4.3,1.06),(4.3,6.7,1),(6.7,9.5,.96)): bl('T',(0,tw/2,(z0+z1)/2),(tw*k,tw*k,z1-z0),cr,t,.06); bl('Cor',(0,tw/2,z1),(tw*k+.26,tw*k+.26,.16),cl,t,.05); bl('Cor',(0,tw/2,z1-.14),(tw*k+.12,tw*k+.12,.1),cl,t,.03)
    br=mat('Bronce','#b9803c',.35,metal=.85)
    for z,h in((2.5,1.25),(5.0,1.15),(7.35,1.55)):
        for s in(-1,1):
            yf=tw/2-tw*(1.06 if z<4 else 1 if z<6 else .96)/2; poly('Arc',arco(.62,h),.1,som,t,(s*.72,yf-.005,z),b=.01); poly('ArcM',arco(.8,h+.1),.04,cl,t,(s*.72,yf+.0,z-.03),b=.01)
            if z>7: q=vac('Camp',(s*.72,yf-.16,z+1.2),t); loft('Campana',[(-.62,.27,.27,0),(-.58,.27,.27,0),(-.45,.19,.19,0),(-.2,.15,.15,0),(-.08,.11,.11,0),(0,.03,.03,0)],br,q,24)
    reloj(t,(0,tw/2-tw/2-.08,5.62),.5)
    zt=9.58; bl('Pr',(0,tw/2,zt+.12),(tw+.2,tw+.2,.22),cl,t,.04); az=azulejo()
    v=loft('Cupula',[(zt+.2+1.0*sn(a),1.3*cs(a),1.3*cs(a),tw/2) for a in np.linspace(0,1.45,12)],az,t,40,uvk=(3.4,1.2)); cil('Lin',(0,tw/2,zt+1.27),.22,.22,cl,t); 
    for a in(-1,1):
        for b in(0,1): copon(t,a*(tw/2-.05),b*tw+(.05 if b==0 else -.05),zt+.2,.9,cl)
    for q in((0,0,.35,.05,.05,.5),(0,0,.42,.3,.05,.05)): bl('Cruz',(0,tw/2,zt+1.3+q[2]),q[3:],mat('Laton','#d9a441',.3,metal=.9),t,.01)
    # nave y fachada
    fw=7.0; f=vac('Fach',(1.1,0,0),g); bl('Nave',(0,4.2,3),(fw,8,6),cr,f,.08)
    pts=[(-fw/2,0),(-fw/2,5.6)]+[(-fw/2+.75+1.15*u,5.7+1.55*ss(0,1,u)) for u in np.linspace(0,1,9)]+[(-.9,7.35),(-.7,7.75),(-.3,7.95),(0,8.0)]
    pts=pts+[(-a,b) for a,b in pts[::-1]][1:]; poly('Cara',pts,.4,cr,f,(0,0,0),b=.03)
    poly('Moldura',[(a*1.02,b+.1) for a,b in pts],.5,cl,f,(0,.02,.03),b=.04)
    for i in(-1,1):
        for X,Zs in((1.05,7.5),(2.75,6.9)):
            for z0,z1 in((.1,2.45),(2.7,4.35),(4.6,min(6.0,Zs-.7))):
                k=(z1-z0); loft('Colm',[(0,.2,.2,0),(.08,.2,.2,0),(.12,.145,.145,0),(k*.5,.15,.15,0),(k-.14,.125,.125,0),(k-.1,.19,.19,0),(k,.2,.2,0)],cl,f,20,loc=(i*X,-.28,z0))
            copon(f,i*X,-.2,(7.2 if X<2 else 6.05),.85,cl)
        for z,h in((.95,1.05),(3.05,.95),(4.85,.75)):
            X=1.9 if z<4.5 else .62; poly('Nic',arco(.5 if z<4.5 else .4,h),.1,pinta('NicS','#c9a77a',.9),f,(i*X,-.215,z),b=.01); poly('NicM',arco(.66 if z<4.5 else .54,h+.09),.08,cl,f,(i*X,-.215,z-.04),b=.01); loft('Santo',[(0,.13,.09,0),(.25,.11,.08,0),(.5,.12,.08,0),(.58,.05,.05,0)],cl,f,16,loc=(i*X,-.26,z+.02)); esfera('SaC',(i*X,-.27,z+.67),.075,cl,f,nu=14,nv=10)
        for z in(3.2,3.6,4.0): 
            for q in(-.55,.55): cil('Ros',(i*1.9+q,-.22,z),.1,.06,cl,f,rot=(R(90),0,0),nu=12)
        toro('Oval',(i*1.9,-.2,5.35),.36,.045,cl,f,(R(90),0,0)); 
        for a in(-75,-40,40,75,0): poly('Palma',[(-.02,0),(.02,0),(.055,.14),(0,.27),(-.055,.14)],.05,cl,f,(i*1.9,-.22,5.32),(0,R(a),0),.01)
        poly('PalT',[(-.035,-.26),(.035,-.26),(.025,.05),(-.025,.05)],.05,cl,f,(i*1.9,-.22,5.32),b=.01); esfera('PalC',(i*1.9,-.25,5.33),.055,cl,f,nu=12,nv=8)
    for z in(2.58,4.48,6.02): bl('Corn',(0,-.24,z),(6.1 if z<6 else 4.0,.4,.17),cl,f,.05); bl('Corn',(0,-.24,z-.13),(5.9 if z<6 else 3.8,.28,.1),cl,f,.03)
    poly('PorM',arco(1.6,2.35,16),.3,cl,f,(0,-.2,0),b=.04); poly('Porton',arco(1.22,2.1,16),.2,mad,f,(0,-.3,0),b=.02); bl('PorR',(0,-.41,1),(.05,.03,2),mat('Hueco2','#3a2016',.9),f,.0)
    for i in(-1,1):
        for z in(.35,.75,1.15,1.5):
            for q in(.18,.42): esfera('Clavo',(i*q,-.41,z),.035,br,f,nu=10,nv=7)
    toro('Oculo',(0,-.22,3.55),.36,.1,cl,f,(R(90),0,0)); cil('OcV',(0,-.2,3.55),.33,.05,som,f,rot=(R(90),0,0)); poly('NicC',arco(.42,.9),.1,pinta('NicS','#c9a77a',.9),f,(0,-.2,4.85),b=.01); poly('NicC2',arco(.44,.85),.1,pinta('NicS','#c9a77a',.9),f,(0,-.2,6.4),b=.01); loft('Santa',[(0,.13,.09,0),(.3,.11,.08,0),(.55,.1,.07,0),(.62,.05,.05,0)],cl,f,16,loc=(0,-.26,4.87)); esfera('SaC',(0,-.27,5.57),.075,cl,f,nu=14,nv=10); copon(f,0,-.05,8.0,1.0,cl)
    for i in range(3): bl('Grada',(-.3,-.75-.35*i,.24-.1*i),(11.2+.5*i,.9,.14),pinta('Grada','#c79a80',.9),g,.03)
    return g
ALT,RAD=11.3,34
def zc(x,y): r=math.hypot(x,y)/RAD; return ALT*max(0,1-r**2.6)**.5
def cielo(noche=False,luzp=.42):
    n,k=56,96; v=[];uv=[]
    for j in range(n):
        r=RAD*(j/(n-1))**.8 if j<n-1 else RAD
        for i in range(k): a=tau*i/k; x,y=r*cs(a),r*sn(a); v.append((x,y,zc(x,y))); uv.append((x/RAD/2+.5,y/RAD/2+.5))
    img=T+('cielo_noche.jpg' if noche else 'cielo_dia.jpg'); m=mat('Cielo'+str(noche),'#fff',.9,img=img); nt=m.node_tree; b=nt.nodes['Principled BSDF']; tx=[q for q in nt.nodes if q.type=='TEX_IMAGE'][0]
    nt.links.new(tx.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=luzp; bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.5; bu.inputs['Distance'].default_value=.06; nt.links.new(tx.outputs[0],bu.inputs['Height']); nt.links.new(bu.outputs[0],b.inputs['Normal'])
    o=malla('Cielo',v,[q[::-1] for q in rejilla(k,n)],m,None,uv); o.visible_shadow=False; o.visible_diffuse=False; return o
def nube(loc,e,seed=1,m=None,cuerda=True,p=None):
    r=random.Random(seed); m=m or mat('Algodon','#fffaf0',1,sss=0,bump=.6,bumpe=9); g=vac('Nube',loc,p); bs=[]
    for i in range(16): a=r.uniform(-1,1); q=r.uniform(.3,.52)*(1.15-.6*abs(a)); bs.append((a*1.15,r.uniform(-.32,.32),r.uniform(-.08,.3)*(1.2-abs(a)),q))
    me=D.metaballs.new('N'); me.resolution=.09; me.render_resolution=.07; me.threshold=.35
    for x,y,z,q in bs: el=me.elements.new(); el.co=(x,y,z); el.radius=q*1.55
    o=D.objects.new('N%d'%random.randrange(10**9),me); lib.S.collection.objects.link(o); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); q=D.meshes.new_from_object(o.evaluated_get(dg)); D.objects.remove(o); q.materials.clear(); q.materials.append(m); q.polygons.foreach_set('use_smooth',[True]*len(q.polygons))
    tx=D.textures.get('Pelusa') or D.textures.new('Pelusa','CLOUDS'); tx.noise_scale=.16; o=D.objects.new('Nube',q); lib.S.collection.objects.link(o); o.parent=g; o.scale=(e,e*.9,e*.85); d=o.modifiers.new('d','DISPLACE'); d.texture=tx; d.strength=.12; d.mid_level=.5; d.texture_coords='LOCAL'
    if cuerda:
        for s in(-.5,.5): X=loc[0]+s*e; h=zc(X,loc[1])-loc[2]; tubo('Hilo',[(s*e,0,.2*e),(s*e,0,h*.5),(s*e,0,h+.05)],.016,mat('Hilo','#c9a46a',.8),g,nr=4,nu=6); toro('Arg',(s*e,0,h-.05),.07,.018,mat('Laton','#d9a441',.3,metal=.9),g,(R(90),0,0),nu=16,nv=6)
    return g
def luna(loc,r,rot=(0,0,0),em=1.6):
    g=vac('Luna',loc); g.rotation_euler=rot; v=[(0,0,0)]; uv=[(.5,.5)]; K=64
    for j in range(1,9):
        q=j/8
        for i in range(K): a=tau*i/K; v.append((r*q*cs(a),-r*.22*(1-q*q)**.5,r*q*sn(a))); uv.append((.5+.48*q*cs(a),.5+.48*q*sn(a)))
    F=[(0,1+i,1+(i+1)%K) for i in range(K)]+[(1+a,1+d,1+c,1+b) for a,b,c,d in rejilla(K,8)]
    malla('Lu',v,F,mat('LunaM','#fff',.7,img=T+'luna.png',em=em),g,uv); la=mat('Laton2','#c98f3f',.35,metal=.85); toro('Aro',(0,0,0),r*1.03,r*.055,la,g,(R(90),0,0),nu=64,nv=12)
    for i in range(18): a=tau*i/18; esfera('Rem',(r*1.03*cs(a),-r*.055,r*1.03*sn(a)),r*.022,la,g,nu=10,nv=7)
    for z in(-.45,.45): bl('Bis',(-r*1.04,-.02,z*r),(r*.2,r*.13,r*.2),la,g,.02); cil('BisP',(-r*1.12,-.06,z*r),r*.045,r*.27,la,g)
    toro('Agarr',(r*.72,-r*.25,0),r*.1,r*.022,la,g,(R(90),0,0),nu=24,nv=8); return g
def estrella(loc,e,m,p=None,rot=(0,0,0)):
    pts=[((1 if i%2==0 else .5)*e*sn(tau*i/10),(1 if i%2==0 else .5)*e*cs(tau*i/10)) for i in range(10)]; return poly('Estr',pts,e*.35,m,p,loc,rot,e*.12)
def escalera(a,b,w=.55,m=None,p=None,n=None):
    a,b=V(a),V(b); d=b-a; L=d.length; g=vac('Esc',a,p); g.rotation_euler=d.to_track_quat('Z','Y').to_euler(); m=m or madera('MadE','#c08548')
    for s in(-1,1): bl('Lar',(s*w/2,0,L/2),(.07,.1,L),m,g,.02)
    for i in range(n or int(L/.34)): bl('Pel',(0,0,.3+i*.34),(w+.12,.07,.06),m,g,.02)
    return g
def silla(c,p=None,loc=(0,0,0),rot=(0,0,0),e=1,t=0):
    g=vac('Silla',loc,p); g.rotation_euler=rot; g.scale=(e,)*3; m=pinta('Si'+c,c,.55,.18,3)
    for x in(-.19,.19):
        for y in(-.18,.18): cil('Pa',(x,y,.22),.028,.44,m,g,nu=12)
        cil('Re',(x,.2,.68),.028,.5,m,g,nu=12); 
    bl('As',(0,0,.46),(.48,.46,.06),m if t%2 else pinta('Junco','#dcb56c',.8,.2,12),g,.02)
    for z in((.62,.74,.86) if t%3 else (.66,.86)): bl('Tr',(0,.2,z),(.4,.03,.07),m,g,.02)
    for x in(-.19,.19): cil('Tv',(x,0,.18),.018,.36,m,g,rot=(R(90),0,0),nu=8)
    return g
def mesa(c,p=None,loc=(0,0,0),rot=(0,0,0),dim=(1.1,.75,.72)):
    g=vac('Mesa',loc,p); g.rotation_euler=rot; m=pinta('Me'+c,c,.55,.18,3); w,d,h=dim; bl('Tab',(0,0,h-.03),(w,d,.07),m,g,.02)
    for x in(-1,1):
        for y in(-1,1): bl('Pt',(x*(w/2-.08),y*(d/2-.08),h/2-.03),(.07,.07,h-.06),m,g,.015)
    return g
def marimba(p=None,loc=(0,0,0),rot=(0,0,0)):
    g=vac('Marimba',loc,p); g.rotation_euler=rot; m=madera('MadM','#8a4b28'); k=madera('MadK','#d08a4a')
    for y in(-.22,.22): bl('Tr',(0,y,.62),(1.7,.06,.1),m,g,.02)
    for x in(-.75,.75):
        for y in(-.2,.2): bl('Pt',(x,y,.3),(.07,.07,.6),m,g,.015)
    for i in range(15): x=-.78+i*.111; bl('Tec',(x,0,.7),(.09,.62-.022*i,.035),k,g,.012); L=.5-.022*i; bl('Res',(x,0,.62-L/2),(.075,.11,L),m,g,.03)
    return g
def plaza(noche=False):
    m=mat('Piedra','#fff',.85,img=T+'piedra.png',esc=(9,9),bump=.2,bumpe=6); nt=m.node_tree; k=52; n=24; v=[((i/n-.5)*k*1.5,(j/n-.5)*k*1.5,0) for j in range(n+1) for i in range(n+1)]; F=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]
    return malla('Plaza',v,F,m,None,[(a[0]/k+.5,a[1]/k+.5) for a in v],False)
def arbol(x,y,e=1,seed=1):
    r=random.Random(seed); g=vac('Arbol',(x,y,0)); g.scale=(e,)*3; tubo('Tr',[(0,0,0),(.05,0,.8),(-.03,.02,1.6)],[.2,.13,.1],madera('MadT','#7a5236'),g); 
    for i in range(14): a=r.uniform(0,tau); q=r.uniform(0,.75); o=esfera('Copa',(q*cs(a),q*sn(a),2+r.uniform(-.35,.75)),r.uniform(.38,.6),pinta('Copa%d'%(i%3),['#5e9a55','#74ab5c','#4d8650'][i%3],.9,.2,4,.9),g,nu=18,nv=12)
    return g
