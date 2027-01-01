"""Estilo nuevo: muñecos con volumen, contorno negro y la cara de siempre pegada a una cabeza redonda. Mira hacia -Y."""
import bpy, math, numpy as np, bmesh, time
from mathutils import Vector as V, Matrix, noise
from shapely.geometry import Polygon, LineString, box
from shapely import affinity as A
import shapely
from plano import lin, curva, blob, elip, _tri
from expre import EX, E
EX.update(calma=E(ci=.012,ce=.004,ex=1.0,ey=1.02,ls=.16,pu=1.0,mw=.056,mh=0.,mc=.35),harto=E(ci=.0,ce=.0,ex=1.0,ey=.95,ls=.50,pu=.95,mw=.060,mh=0.,mc=-.35),feliz=E(ci=.040,ce=.030,ex=1.06,ey=1.12,pu=1.1,mw=.110,mh=.070,mc=.6,le=1))
D=bpy.data; R=math.radians; tau=2*math.pi
class G: S=None; m={}; nie=None
def limpia():
    bpy.ops.wm.read_factory_settings(use_empty=True); G.S=bpy.context.scene; G.m={}; G.nie=None
def niebla(c,d,f=1.): G.nie=(c,d,f)
def _col(c): return (*(lin(c) if isinstance(c,str) else c),1)
def mat(c,c2=None,esc=6.,ru=.62,amb=.10,bump=0.,em=0.,brillo=.25,nie=True,est=(1,1,1),n='',cap=0.):
    k=(c,c2,esc,ru,amb,bump,em,nie,est,n,cap)
    if k in G.m: return G.m[k]
    m=D.materials.new('M'); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial')
    p=N.new('ShaderNodeBsdfPrincipled'); p.inputs['Base Color'].default_value=_col(c); p.inputs['Roughness'].default_value=ru; p.inputs['Specular IOR Level'].default_value=brillo; p.inputs['Emission Color'].default_value=_col(c); p.inputs['Emission Strength'].default_value=em or amb
    if cap: p.inputs['Coat Weight'].default_value=cap; p.inputs['Coat Roughness'].default_value=.25
    if c2 or bump:
        t=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=est; K.new(t.outputs['Object'],mp.inputs[0]); z=N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=esc; z.inputs['Detail'].default_value=5; K.new(mp.outputs[0],z.inputs['Vector'])
        if c2: r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.64; r.color_ramp.elements[0].color=_col(c); r.color_ramp.elements[1].color=_col(c2); K.new(z.outputs[0],r.inputs[0]); K.new(r.outputs[0],p.inputs['Base Color']); K.new(r.outputs[0],p.inputs['Emission Color'])
        if bump: b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.12/esc; K.new(z.outputs[0],b.inputs['Height']); K.new(b.outputs[0],p.inputs['Normal'])
    s=p
    if nie and G.nie: s=pon_nie(N,K,p)
    K.new(s.outputs[0],o.inputs[0]); G.m[k]=m; return m
def pon_nie(N,K,p):
    c,d,f=G.nie; ca=N.new('ShaderNodeCameraData'); a=N.new('ShaderNodeMath'); a.operation='MULTIPLY'; a.inputs[1].default_value=-d; K.new(ca.outputs['View Distance'],a.inputs[0]); e=N.new('ShaderNodeMath'); e.operation='EXPONENT'; K.new(a.outputs[0],e.inputs[0]); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=_col(c); em.inputs[1].default_value=f; x=N.new('ShaderNodeMixShader'); K.new(e.outputs[0],x.inputs[0]); K.new(em.outputs[0],x.inputs[1]); K.new(p.outputs[0],x.inputs[2]); return x
def contorno():
    if 'cont' in G.m: return G.m['cont']
    m=D.materials.new('Cont'); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); g=N.new('ShaderNodeNewGeometry'); lp=N.new('ShaderNodeLightPath'); inv=N.new('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1; K.new(lp.outputs['Is Camera Ray'],inv.inputs[1]); mx=N.new('ShaderNodeMath'); mx.operation='MAXIMUM'; K.new(g.outputs['Backfacing'],mx.inputs[0]); K.new(inv.outputs[0],mx.inputs[1]); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(.004,.004,.008,1); t=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); K.new(mx.outputs[0],x.inputs[0]); K.new(e.outputs[0],x.inputs[1]); K.new(t.outputs[0],x.inputs[2]); K.new(x.outputs[0],o.inputs[0]); G.m['cont']=m; return m
def obj(v,f,m,p=None,w=0.,liso=True,n='O',M=None):
    me=D.meshes.new(n); me.from_pydata([tuple(q) for q in v],[],[tuple(q) for q in f]); me.materials.append(m); me.update(); b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces) if w or liso else None; b.to_mesh(me); b.free()
    if liso: me.shade_smooth()
    o=D.objects.new(n,me); G.S.collection.objects.link(o); o.parent=p
    if M is not None: o.matrix_local=M
    return raya(o,w)
def raya(o,w):
    if w: o.data.materials.append(contorno()); q=o.modifiers.new('C','SOLIDIFY'); q.thickness=w; q.offset=1; q.use_flip_normals=True; q.use_rim=False; q.material_offset=1; q.use_quality_normals=True
    return o
def vac(p=None,l=(0,0,0),r=(0,0,0),s=1.): o=D.objects.new('V',None); G.S.collection.objects.link(o); o.parent=p; o.location=l; o.rotation_euler=[R(a) for a in r]; o.scale=(s,)*3 if not hasattr(s,'__len__') else s; return o
def bola(c,r,m,p=None,w=0.,rot=(0,0,0),n=32,forma=None):
    r=(r,)*3 if not hasattr(r,'__len__') else r; v=[];f=[]; k=n//2
    for i in range(k+1):
        t=math.pi*i/k
        for j in range(n):
            a=tau*j/n; q=[math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)]; q=forma(q) if forma else q; v.append([q[h]*r[h] for h in range(3)])
    for i in range(k):
        for j in range(n): f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    o=obj(v,f,m,p,0,n='Bola'); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); o.data.shade_smooth(); o.location=c; o.rotation_euler=[R(a) for a in rot]; return raya(o,w)
def tubo(P,r,m,p=None,w=0.,n=18,sua=True,punta=False):
    """tubo por puntos 3D con radios (uno o lista) y puntas redondas"""
    P=np.array(P,float); k=len(P); rr=np.interp(np.linspace(0,1,40),np.linspace(0,1,len(r)),r) if hasattr(r,'__len__') else np.full(40,float(r))
    if sua and k>2: Q=np.array(curva3(P,8)); 
    else: Q=np.array([P[0]+(P[-1]-P[0])*u for u in np.linspace(0,1,8)]) if k==2 else P
    u=np.linspace(0,1,len(Q)); rq=np.interp(u,np.linspace(0,1,40),rr); T=np.gradient(Q,axis=0); T/=np.maximum(np.linalg.norm(T,axis=1),1e-9)[:,None]
    S=[];C=6
    for i in range(C): a=math.pi/2*i/C; S.append((Q[0]-T[0]*rq[0]*math.cos(a),rq[0]*math.sin(a)+1e-4,T[0]))
    S+=[(Q[i],rq[i],T[i]) for i in range(len(Q))]
    for i in range(1,C+1): a=math.pi/2*i/C; S.append((Q[-1]+T[-1]*rq[-1]*math.sin(a),rq[-1]*math.cos(a)+1e-4,T[-1]))
    x=np.cross(T[0],(0,0,1)); x=x if np.linalg.norm(x)>.05 else np.cross(T[0],(0,1,0)); x/=np.linalg.norm(x); v=[];f=[]
    for c,rad,t in S:
        x=x-t*np.dot(x,t); x/=np.linalg.norm(x); y=np.cross(t,x); v+=[c+rad*(math.cos(tau*j/n)*x+math.sin(tau*j/n)*y) for j in range(n)]
    for i in range(len(S)-1):
        for j in range(n): f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    f+=[tuple(range(n)),tuple(range(len(v)-n,len(v)))]; return obj(v,f,m,p,w,n='Tubo')
def curva3(P,n=8):
    m=len(P); o=[]
    for i in range(m-1):
        a,b,c,d=P[max(0,i-1)],P[i],P[i+1],P[min(m-1,i+2)]
        for k in range(n): t=k/n; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[P[-1]]
def torre(S,m,p=None,w=0.,n=36,ex=2.4):
    """secciones (z, medio ancho, medio fondo[, dx, dy]) unidas suave"""
    S=np.array([list(s)+[0]*(5-len(s)) for s in S],float); Q=np.array(curva3(S,6)); v=[];f=[]
    for z,a,b,dx,dy in Q:
        for j in range(n): t=tau*j/n; c,s=math.cos(t),math.sin(t); v.append((dx+a*abs(c)**(2/ex)*(1 if c>0 else -1),dy+b*abs(s)**(2/ex)*(1 if s>0 else -1),z))
    for i in range(len(Q)-1):
        for j in range(n): f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    f+=[tuple(range(n)),tuple(range(len(v)-n,len(v)))]; return obj(v,f,m,p,w,n='Torre')
def caja(c,d,m,p=None,b=.02,w=0.,rot=(0,0,0),seg=3):
    x,y,z=(q/2 for q in d); me=D.meshes.new('Caja'); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); [setattr(q,'co',V((q.co.x*d[0],q.co.y*d[1],q.co.z*d[2]))) for q in bm.verts]
    if b: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=b,segments=seg,profile=.5,affect='EDGES')
    bm.to_mesh(me); bm.free(); me.materials.append(m); o=D.objects.new('Caja',me); G.S.collection.objects.link(o); o.parent=p; o.location=c; o.rotation_euler=[R(a) for a in rot]
    if b: me.shade_smooth(); o.modifiers.new('N','WEIGHTED_NORMAL').keep_sharp=False
    return raya(o,w)
def lamina(P,m,p=None,gr=.02,w=0.,M=None,b=0):
    """figura plana (x,z) con grueso en y"""
    v=[];f=[]
    P=P if hasattr(P,'exterior') else Polygon(P)
    n=len(P.exterior.coords)-1; c=list(P.exterior.coords)[:n]; v=[(x,-gr/2,z) for x,z in c]+[(x,gr/2,z) for x,z in c]
    for i in range(n): f.append((i,(i+1)%n,n+(i+1)%n,n+i))
    f+=[tuple(range(n)),tuple(range(n,2*n))]; return obj(v,f,m,p,w,False,'Lam',M)
# ---------- cara pegada a la cabeza
class Cara:
    def __init__(s,p,r=(.275,.262,.29),c=(0,0,0)): s.r=r; s.p=p; s.k=0; s.V=[];s.F=[];s.C=[]
    def y(s,x,z): rx,ry,rz=s.r; q=1-(x/rx)**2-(z/rz)**2; return -ry*math.sqrt(max(q,.0025))
    def f(s,g,c,em=None):
        if g.is_empty: return
        s.k+=1; g=g.intersection(box(-s.r[0]*.985,-.6,s.r[0]*.985,.6)); x0,z0,x1,z1=g.bounds; h=.022; c=lin(c) if isinstance(c,str) else c
        for i in range(int((x1-x0)/h)+1):
            for j in range(int((z1-z0)/h)+1):
                q=g.intersection(box(x0+i*h,z0+j*h,x0+(i+1)*h,z0+(j+1)*h))
                for a in (q.geoms if hasattr(q,'geoms') else [q]):
                    if a.geom_type!='Polygon' or a.area<1e-9: continue
                    for t in _tri(a):
                        n=len(s.V); o=1+.0065/s.r[0]+s.k*.0011/s.r[0]
                        for (x,z) in list(t.exterior.coords)[:3]: s.V.append((x*o,s.y(x,z)*o,z*o)); s.C.append(c)
                        s.F.append((n,n+1,n+2))
    def l(s,P,w,c='#0b0a10'): s.f(LineString(curva(P,6,False) if len(P)>2 else P).buffer(w,8),c)
    def fin(s,amb=.30):
        me=D.meshes.new('Cara'); me.from_pydata(s.V,[],s.F); a=me.color_attributes.new('col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[np.array(s.C),np.ones(len(s.C))].astype(np.float32).ravel()); m=G.m.get('cara%.2f'%amb) or D.materials.new('Cara'); nu='cara%.2f'%amb not in G.m; G.m['cara%.2f'%amb]=m; m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); t=N.new('ShaderNodeAttribute'); t.attribute_name='col'; p=N.new('ShaderNodeBsdfPrincipled'); p.inputs['Roughness'].default_value=.35; K.new(t.outputs[0],p.inputs['Base Color']); K.new(t.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=amb; K.new(p.outputs[0],o.inputs[0]); 
        # normales de la cabeza, para que la luz caiga igual
        nn=[V((x/s.r[0]**2,y/s.r[1]**2,z/s.r[2]**2)).normalized() for x,y,z in s.V]
        for q in me.polygons:
            if q.normal.dot(nn[q.vertices[0]])<0: q.flip()
        me.materials.append(m); me.normals_split_custom_set_from_vertices(nn); ob=D.objects.new('Cara',me); G.S.collection.objects.link(ob); ob.parent=s.p; ob.visible_shadow=False; return ob
def rasgos(p,e,r,piel2,ceja=('#1d1720',.0205),ojo=1.,naris=True,amb=.30,arr=False,ment=0.):
    s=Cara(p,r); ZE=-.012; N='#0b0a10'
    cl=elip(0,0,r[0]*.97,r[2]*.97)
    for k in(-1,1):
        x=k*.104; f=e['od'] if k>0 else 1.; a,b=.078*ojo*e['ex'],min(.100,.078*ojo*e['ey']*f)
        if e['ap']>.5: s.l([(x+k*.05,ZE+.046),(x-k*.05,ZE+.002),(x+k*.05,ZE-.042)],.0165); continue
        g=elip(x,ZE,a,b); s.f(g.buffer(.0135),N); s.f(g,'#fffdf6'); q=max(.010,.040*e['pu']*ojo); px=x-k*.010+max(-(a-q*.7),min(a-q*.7,.044*e['mx'])); pz=ZE+max(-(b-q*.8),min(b-q*.8,.040*e['my'])); s.f(elip(px,pz,q,q*1.12).intersection(g),N); s.f(elip(px+q*.34,pz+q*.40,q*.34,q*.34).intersection(g),'#ffffff'); s.f(elip(px-q*.36,pz-q*.42,q*.15,q*.15).intersection(g),'#ffffff')
        ls,li,an=max(0,min(.9,e['ls'])),max(0,min(1,e['li'])),e['la']*.030; zz=ZE+b-2*b*ls; H=g.buffer(.004)
        if ls>.02: s.f(H.intersection(Polygon([(x-k*.13,zz-an),(x+k*.13,zz+an),(x+k*.13,ZE+.3),(x-k*.13,ZE+.3)])),piel2); s.f(LineString([(x-k*.13,zz-an),(x+k*.13,zz+an)]).buffer(.0125).intersection(g.buffer(.0125)),N)
        if li>.02: zi=ZE-b+2*b*li; s.f(H.intersection(box(x-.2,ZE-.3,x+.2,zi)),piel2); s.f(LineString([(x-.13,zi),(x+.13,zi)]).buffer(.0075).intersection(g.buffer(.0125)),N)
        if arr: [s.l([(k*.200,ZE-.02-.026*j),(k*.226,ZE-.008-.036*j)],.0050,piel2) for j in(0,1)]; s.l([(k*.055,ZE-.105),(k*.10,ZE-.115),(k*.145,ZE-.10)],.0055,piel2)
    for k in(-1,1):
        f=e['od'] if k>0 else 1.; b=.080*ojo*(e['ey']*f if e['ap']<.5 else .9); q=e['cd'] if k>0 else 0; T0=ZE+b+.030; x=k*.104; w=.070; s.k=max(s.k,44); s.l([(x-k*w,min(.150,T0+e['ci']+q*.5)),(x,min(.160,T0+.014+(e['ci']+e['ce'])*.45+q*.8)),(x+k*w,min(.138,T0+e['ce']*.9+q*.7))],ceja[1],ceja[0])
    mw,mh,mc=min(.155,e['mw']*1.15),e['mh']*1.05,e['mc']; J=max(0,e['jaw'])*.3; Y=-.172-J*.42+e['mof']-ment; xm=e['ma']; U=np.linspace(-1,1,25)
    def bo(u,g): return (xm+u*mw,Y+mc*.040*u*u+e['ma']*.45*u+g*mh*(.85 if g>0 else 1.15)*(1-abs(u)**2.6)**.55)
    if mh<.010: s.f(LineString([bo(u,0) for u in U]).buffer(.0135,8).intersection(cl),N)
    else:
        M=Polygon([bo(u,1) for u in U]+[bo(u,-1) for u in U[::-1]]).buffer(0).intersection(cl); s.f(M.buffer(.0125),N); s.f(M,'#3d0d16')
        if e['dt']>.5: s.f(M,'#fffaf0'); s.f(LineString([(xm+u*mw,(bo(u,1)[1]+bo(u,-1)[1])/2) for u in U]).buffer(.0048).intersection(M),N); [s.f(LineString([(xm+q*mw,Y-.2),(xm+q*mw,Y+.2)]).buffer(.0036).intersection(M),N) for q in(-.5,0,.5)]
        else:
            if mh>.045: s.f(M.intersection(Polygon([(bo(u,1)[0],bo(u,1)[1]-min(.030,mh*.4)) for u in U]+[(xm+mw,Y+.4),(xm-mw,Y+.4)]).buffer(0)),'#fffaf0')
            if e['le']>.2: s.f(M.intersection(elip(xm,Y-mh*1.05,mw*.72,mh*.62)),'#e0555a')
    s.fin(amb); return s
# ---------- pelo de Mateo
def pelo_mateo(p,r,c='#2b2233',alza=0.,w=.012):
    m=mat(c,ru=.42,brillo=.6,amb=.12); rx,ry,rz=[q*1.075 for q in r]; n=96; k=14; v=[];f=[]
    F=[(-180,-.20),(-112,-.17),(-98,-.10),(-84,-.03),(-74,.075),(-60,.150),(-47,.108),(-32,.200),(-16,.142),(2,.212),(18,.148),(34,.206),(48,.112),(61,.150),(74,.075),(84,-.03),(98,-.10),(112,-.17),(180,-.20)]
    fx,fz=zip(*[(a,b+.072*max(0,min(1,(b+.02)/.12))) for a,b in F])
    for j in range(n):
        az=-180+360*j/n; z1=np.interp(az,fx,fz); t1=math.acos(max(-1,min(1,z1/rz)))
        for i in range(k+1): t=t1*i/k; a=R(az); v.append((rx*math.sin(t)*math.sin(a),-ry*math.sin(t)*math.cos(a),rz*math.cos(t)))
    for j in range(n):
        for i in range(k): a=j*(k+1)+i; b=((j+1)%n)*(k+1)+i; f.append((a,b,b+1,a+1))
    o=obj(v,f,m,p,w,n='Pelo')
    g=np.random.default_rng(5); L=[]
    for el,nn,off in((18,9,0),(44,8,20),(70,5,10),(-8,6,0)):
        for i in range(nn):
            az=off+360*i/nn if el>0 else 180+(-75+150*i/(nn-1)); 
            if el<30 and abs((az+180)%360-180)<62: continue
            L.append((61 if el==44 and abs((az+180)%360-180)<75 else el,az))
    if alza<=-1: return
    for el,az in L:
        e_=R(el+g.uniform(-4,4)); a=R(az+g.uniform(-7,7)); d=V((math.cos(e_)*math.sin(a),-math.cos(e_)*math.cos(a),math.sin(e_))); b=V((d.x*rx*.86,d.y*ry*.86,d.z*rz*.86)); h=.088+g.uniform(-.012,.022)+.11*alza; up=V((0,0,1)); q=(d*(.9)+up*(.30+.8*alza)+V((.18,0,0))).normalized(); P=[b,b+d*h*.55,b+d*h*.62+q*h*.60]; tubo(P,[.078,.050,.004],m,p,w,n=12)
def mano(p,c,m,di=(0,0,-1),abre=0.,w=.011,s=1.,nor=(0,-1,0)):
    """mano: di = hacia dónde van los dedos; nor = hacia dónde mira la palma"""
    c=V(c); di=V(di).normalized(); no=V(nor).normalized(); la=di.cross(no).normalized(); no=la.cross(di)
    bola(c,(.058*s,.050*s,.058*s),m,p,w,n=20)
    for i in range(4):
        q=(i-1.5)*.030*s; b=c+la*q+di*.028*s; ab=(i-1.5)*.16*abre
        if abre>.3: P=[b,b+(di+la*ab)*.055*s,b+(di+la*ab*1.5)*.095*s]
        else: P=[b,b+di*.030*s+no*.012*s,b+di*.028*s+no*.050*s]
        tubo(P,[.021*s,.020*s,.017*s],m,p,w*.8,n=10)
    b=c-la*.045*s; tubo([b,b-la*.030*s+di*.030*s+no*.02*s,b-la*(.035*s+.02*abre)+di*.060*s+no*.03*s],[.022*s,.021*s,.018*s],m,p,w*.8,n=10)
def persona(p,e='calma',piel=('#d99a6c','#b57447'),ropa='#d8362f',ropa2='#8f1c22',pan='#46587c',zap='#5a3b28',br=None,pies=None,cab=(0,0,0),pelo='mateo',alza=0.,mira=None,tipo='mateo',H=.80,C=1.24,w=.013,abre=(0,0),dedos=None,palma=None,inc=0.,sh=.215,ojo=1.,rod=None,amb=.10,extra=None,hombro=.10,cz=.262):
    """br=((codo,mano) izq en pantalla, der); puntos 3D"""
    e={**(EX[e] if isinstance(e,str) else e)}
    if mira: e['mx'],e['my']=mira
    mp=mat(piel[0],ru=.55,amb=amb,brillo=.3); mr=mat(ropa,ru=.72,amb=amb,bump=.10,esc=46); mo=mat(ropa2,ru=.72,amb=amb); mj=mat(pan,ru=.85,amb=amb,bump=.12,esc=60); mz=mat(zap,ru=.5,amb=amb)
    T=vac(p,(0,0,H),(inc,0,0)); h=C-H; g=1.18 if tipo=='papa' else 1.
    pies=pies or ((-.105,0,0),(.105,0,0)); rod=rod or [None,None]
    for i,k in enumerate((-1,1)):
        f=V(pies[i]); a=V((k*.088,0,H-.02)); b=V((f.x,f.y+.02,f.z+.14)); q=V(rod[i]) if rod[i] else (a+b)/2+V((k*.012,-.03,0)); tubo([a,q,b],[.098*g**.5,.082,.070],mj,p,w)
        if tipo=='papa': torre([(0,.066,.11,0,-.03),(.03,.078,.125,0,-.03),(.075,.070,.10,0,-.03),(.11,.045,.05,0,-.02),(.12,.01,.01,0,-.02)],mz,vac(p,f),w)
        else: q=vac(p,f); bola((0,-.045,.055),(.080,.135,.066),mz,q,w,forma=lambda u:[u[0],u[1],max(u[2],-.72)]); caja((0,-.045,.014),(.155,.27,.030),mat('#2c1c14',amb=amb),q,.012,w*.7)
    # tronco
    if tipo=='papa': S_=[(-.20,.215,.165),(-.05,.215,.180),(.12,.235,.195),(.28,.225,.165),(h-.03,.185,.125),(h+.035,.10,.085)]
    else: S_=[(-.055,.178,.130),(.0,.190,.140),(.16,.188,.135),(.30,.212,.135),(h-.035,.190,.115),(h+.030,.10,.080)]
    torre(S_,mr,T,w)
    if tipo=='mateo':
        torre([(-.085,.176,.128),(-.060,.192,.143),(-.025,.192,.143),(-.010,.180,.133)],mo,T,w*.8); tubo([(0,-.142,.0),(0,-.140,.16),(0,-.139,.30),(0,-.112,h-.03)],.0075,mat('#f0b13a',ru=.3,brillo=.8,amb=.2),T,w*.45,n=8)
        for k in(-1,1): tubo([(k*.015,-.108,h-.045),(k*.085,-.085,h+.005),(k*.120,-.01,h+.035),(k*.06,.075,h+.05)],.036,mo,T,w*.8,n=12); tubo([(k*.10,-.133,.05),(k*.155,-.118,.13)],.0075,mo,T,0,n=8)
    if tipo=='papa':
        for k in(-1,1): tubo([(k*.012,-.196,.06),(k*.055,-.185,.24),(k*.115,-.12,h-.02),(k*.10,-.02,h+.045)],[.022,.034,.036,.034],mo,T,w*.8,n=12)
        tubo([(-.232,0,.055),(-.16,-.155,.045),(0,-.203,.04),(.16,-.155,.045),(.232,0,.055)],.026,mo,T,w*.8,n=12); [tubo([(k*.012,-.212,.03),(k*.035,-.222,-.05),(k*.045,-.205,-.13)],.018,mo,T,w*.7,n=10) for k in(-1,1)]; torre([(.20,.075,.02,0,-.135),(h-.02,.075,.02,0,-.105),(h,.05,.02,0,-.085)],mat('#f3ead8',amb=amb),T,0)
    # cabeza
    r=(.275,.262,.29) if tipo!='papa' else (.270,.258,.292); K=vac(T,(0,-.015,h+cz),cab); bola((0,0,0),r,mp,K,w,n=48,forma=(lambda u:[u[0]*(1+.05*max(0,-u[2])),u[1],u[2]]) if tipo=='papa' else None); tubo([(0,0,h-.06),(0,-.008,h+.10)],.075,mp,T,0)
    for k in(-1,1): bola((k*r[0]*.985,.015,-.030),(.040,.050,.066),mp,K,w,rot=(0,k*-8,k*18),n=20); bola((k*r[0]*1.055,-.025,-.030),(.014,.020,.032),mat(piel[1],amb=amb),K,0,n=12)
    ce=('#241b2b',.0215) if tipo=='mateo' else (pelo if pelo.startswith('#') else '#4a4650',.024)
    bola((.004,-r[1]*.985,-.088),(.034,.036,.027),mp,K,w*.75,n=18); rasgos(K,e,r,piel[1],ce,ojo,arr=tipo=='papa',amb=.30,ment=.035 if tipo=='papa' else 0)
    if tipo=='mateo': pelo_mateo(K,r,alza=alza)
    if extra: extra(K,T,r)
    # brazos
    br=br or (((-.33,-.02,-.22+h),(-.36,-.05,-.45+h)),((.33,-.02,-.22+h),(.36,-.05,-.45+h)))
    for i,k in enumerate((-1,1)):
        s=V((k*sh,0,h-hombro)); c,m=V(br[i][0]),V(br[i][1]); u=(m-c).normalized(); fi=m-u*.055; tubo([s,s+(c-s)*.55+V((k*.012,0,0)),c,c+(fi-c)*.5,fi],[.082,.074,.068,.064,.062],mr,T,w); tubo([fi-u*.012,fi+u*.014],.066,mo,T,w*.8,n=16); di=dedos[i] if dedos and dedos[i] else u; mano(T,m+V(di)*.0,mp,di,abre[i],w*.85,nor=palma[i] if palma and palma[i] else (0,-1,0))
    return T,K
def taza(p,c=(0,0,0),humo=True,s=1.,w=.010,rot=(0,0,0)):
    q=vac(p,c,rot,s); m=mat('#fff3dd',ru=.25,brillo=.6,amb=.16,cap=.4); torre([(-.075,.050,.050),(-.070,.060,.060),(0,.066,.066),(.075,.070,.070)],m,q,w,ex=2); tubo([(.062,0,.040),(.105,0,.046),(.118,0,.0),(.100,0,-.040),(.060,0,-.045)],.0125,m,q,w*.8,n=10); bola((0,0,.074),(.062,.062,.006),mat('#4a2513',ru=.15,brillo=.8,amb=.15),q,0,n=24)
    torre([(-.022,.0665,.0665),(.018,.0685,.0685)],mat('#e0463c',ru=.3,amb=.2),q,0,ex=2)
    if humo:
        h=float(humo)
        for k,(x,a) in enumerate(((-.022,1),(.020,-1),(0,1))): tubo([(x,0,.10),(x+.026*a,0,.10+.07*h),(x-.020*a,0,.10+.15*h),(x+.030*a,0,.10+.24*h+.03*k*h),(x-.004*a,0,.10+.32*h+.05*k*h)],[.010,.016,.018,.014,.003],humo_m(),q,0,n=10)
    return q
def humo_m():
    if 'hu' in G.m: return G.m['hu']
    m=D.materials.new('Hu'); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); l=N.new('ShaderNodeLayerWeight'); l.inputs[0].default_value=.35; t=N.new('ShaderNodeBsdfTransparent'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=_col('#fff2dc'); e.inputs[1].default_value=.95; x=N.new('ShaderNodeMixShader'); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=0; r.inputs[2].default_value=.75; r.inputs[3].default_value=.62; r.inputs[4].default_value=0; K.new(l.outputs['Facing'],r.inputs[0]); K.new(r.outputs[0],x.inputs[0]); K.new(t.outputs[0],x.inputs[1]); K.new(e.outputs[0],x.inputs[2]); K.new(x.outputs[0],o.inputs[0]); G.m['hu']=m; return m
# ---------- luces, cámara, dibujo
def sol(e,c,d,a=3): l=D.lights.new('S','SUN'); l.energy=e; l.color=lin(c); l.angle=R(a); o=D.objects.new('S',l); G.S.collection.objects.link(o); o.rotation_euler=V(d).to_track_quat('-Z','Y').to_euler(); return o
def punto(p,e,c,r=.1,pa=None): l=D.lights.new('P','POINT'); l.energy=e; l.color=lin(c); l.shadow_soft_size=r; o=D.objects.new('P',l); G.S.collection.objects.link(o); o.location=p; o.parent=pa; return o
def area(p,al,e,c,t=2.): l=D.lights.new('A','AREA'); l.energy=e; l.color=lin(c); l.size=t; o=D.objects.new('A',l); G.S.collection.objects.link(o); o.location=p; o.rotation_euler=(V(al)-V(p)).to_track_quat('-Z','Y').to_euler(); return o
def cielo(pares,am,fa=.5,f=1.,nub=None,esc=2.2,est=(1,1,3)):
    """degradado por altura [(z,color)...] con nubes encima"""
    W=D.worlds.new('W'); G.S.world=W; W.use_nodes=True; N=W.node_tree.nodes; K=W.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputWorld'); t=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); K.new(t.outputs['Generated'],s.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-.2; mr.inputs[2].default_value=1; K.new(s.outputs[2],mr.inputs[0]); r=N.new('ShaderNodeValToRGB'); E_=r.color_ramp.elements
    for i,(z,c) in enumerate(pares): q=E_[i] if i<2 else E_.new(z); q.position=z; q.color=_col(c)
    K.new(mr.outputs[0],r.inputs[0]); c=r.outputs[0]
    if nub: mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=est; K.new(t.outputs['Generated'],mp.inputs[0]); z=N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=esc; z.inputs['Detail'].default_value=8; z.inputs['Distortion'].default_value=.6; K.new(mp.outputs[0],z.inputs['Vector']); q=N.new('ShaderNodeMapRange'); q.interpolation_type='SMOOTHSTEP'; q.inputs[1].default_value=.42; q.inputs[2].default_value=.66; q.inputs[4].default_value=nub[1]; K.new(z.outputs[0],q.inputs[0]); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; K.new(q.outputs[0],x.inputs[0]); K.new(c,x.inputs[6]); x.inputs[7].default_value=_col(nub[0]); c=x.outputs[2]
    b1=N.new('ShaderNodeBackground'); K.new(c,b1.inputs[0]); b1.inputs[1].default_value=f; b2=N.new('ShaderNodeBackground'); b2.inputs[0].default_value=_col(am); b2.inputs[1].default_value=fa; lp=N.new('ShaderNodeLightPath'); mx=N.new('ShaderNodeMixShader'); K.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); K.new(b2.outputs[0],mx.inputs[1]); K.new(b1.outputs[0],mx.inputs[2]); K.new(mx.outputs[0],o.inputs[0]); W.cycles.sampling_method='MANUAL'; W.cycles.sample_map_resolution=64
def camara(p,al,lens,roll=0,foco=None,f=2.8):
    c=D.cameras.new('C'); o=D.objects.new('C',c); G.S.collection.objects.link(o); G.S.camera=o; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.lens=lens; c.clip_start=.02; c.clip_end=3000; o.matrix_world=Matrix.Translation(p)@(V(al)-V(p)).to_track_quat('-Z','Y').to_matrix().to_4x4()@Matrix.Rotation(R(roll),4,'Z')
    if foco: c.dof.use_dof=True; c.dof.focus_distance=foco; c.dof.aperture_fstop=f
    return o
def saca(f,w,h,n=40,hilos=0):
    S=G.S; S.render.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=n; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=2; c.transparent_max_bounces=24; c.caustics_reflective=c.caustics_refractive=False; S.render.resolution_x,S.render.resolution_y=w,h; S.view_settings.view_transform='Standard'; S.render.image_settings.file_format='PNG'; S.render.filepath=f
    if hilos: S.render.threads_mode='FIXED'; S.render.threads=hilos
    t=time.time(); bpy.ops.render.render(write_still=True); print('dibujo %.0f s'%(time.time()-t),flush=True)
