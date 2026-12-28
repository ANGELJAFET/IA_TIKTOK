"""Lo común de los cortos planos de Mateo: materiales con ambiente propio, niebla, árboles, muñeco plano, luces, cielo y cámara."""
import bpy, math, numpy as np, time, os, random
from mathutils import Vector as V, Matrix, noise
from plano import lin
D=bpy.data
R=math.radians; tau=2*math.pi
def sua(a,b,x): u=min(1,max(0,(x-a)/(b-a))); return u*u*(3-2*u)
def sal(k): k=min(1,max(0,k)); return 1-(1-k)**3
def ent(k): k=min(1,max(0,k)); return k**3
def lp(a,b,k): return V(a)+(V(b)-V(a))*k
def ruido(t,s): return V((noise.noise(V((t*7,s,0))),noise.noise(V((t*7,s,9))),noise.noise(V((t*7,s,17)))))
def fr(p,oc=5,h=.55): return noise.fractal(V(p),h,2.1,oc)
class G: S=None; NIE=None; mats={}
def limpiar():
    bpy.ops.wm.read_factory_settings(use_empty=True); G.S=bpy.context.scene; G.mats={}; G.NIE=None; G.S.view_settings.view_transform='Standard'
def niebla(col='#2f4a72',den=.0075,fue=.5,z0=None,z1=None):
    """niebla por distancia (y por altura si se da z0 arriba, z1 abajo)"""
    g=D.node_groups.new('Niebla','ShaderNodeTree'); g.interface.new_socket('S',in_out='INPUT',socket_type='NodeSocketShader'); g.interface.new_socket('S',in_out='OUTPUT',socket_type='NodeSocketShader'); n=g.nodes; l=g.links; i=n.new('NodeGroupInput'); o=n.new('NodeGroupOutput')
    c=n.new('ShaderNodeCameraData'); m=n.new('ShaderNodeMath'); m.operation='MULTIPLY'; m.inputs[1].default_value=-den; m.name='DEN'; l.new(c.outputs['View Distance'],m.inputs[0]); e=n.new('ShaderNodeMath'); e.operation='EXPONENT'; l.new(m.outputs[0],e.inputs[0]); k=e
    if z0 is not None:
        ge=n.new('ShaderNodeNewGeometry'); sp=n.new('ShaderNodeSeparateXYZ'); l.new(ge.outputs['Position'],sp.inputs[0]); h=n.new('ShaderNodeMapRange'); h.inputs[1].default_value=z0; h.inputs[2].default_value=z1; h.inputs[3].default_value=1; h.inputs[4].default_value=.08; l.new(sp.outputs[2],h.inputs[0]); k=n.new('ShaderNodeMath'); k.operation='MULTIPLY'; l.new(e.outputs[0],k.inputs[0]); l.new(h.outputs[0],k.inputs[1])
    em=n.new('ShaderNodeEmission'); em.name='NIEBLA'; em.inputs[0].default_value=(*lin(col),1); em.inputs[1].default_value=fue; mx=n.new('ShaderNodeMixShader'); l.new(k.outputs[0],mx.inputs[0]); l.new(em.outputs[0],mx.inputs[1]); l.new(i.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],o.inputs[0]); G.NIE=g; return g
def mat(n,c1,c2=None,esc=1.,bump=.3,est=(1,1,1),em=0,det=4,amb=.10,nie=True,coord='Object',brillo=0,pos=(.36,.64)):
    if n in G.mats: return G.mats[n]
    m=D.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); d=N.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(*lin(c1),1); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(c1),1); e.inputs[1].default_value=em or amb; e.name='E'; d.name='D'
    if c2:
        t=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=est; K.new(t.outputs[coord],mp.inputs[0]); z=N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=esc; z.inputs['Detail'].default_value=det; K.new(mp.outputs[0],z.inputs['Vector']); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=pos[0]; r.color_ramp.elements[1].position=pos[1]; r.color_ramp.elements[0].color=(*lin(c1),1); r.color_ramp.elements[1].color=(*lin(c2),1); K.new(z.outputs[0],r.inputs[0]); K.new(r.outputs[0],d.inputs[0]); K.new(r.outputs[0],e.inputs[0])
        if bump: b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.15/esc; K.new(z.outputs[0],b.inputs['Height']); K.new(b.outputs[0],d.inputs['Normal'])
    if em: s=e
    else: a=N.new('ShaderNodeAddShader'); K.new(d.outputs[0],a.inputs[0]); K.new(e.outputs[0],a.inputs[1]); s=a
    if nie and G.NIE: g=N.new('ShaderNodeGroup'); g.node_tree=G.NIE; K.new(s.outputs[0],g.inputs[0]); s=g
    K.new(s.outputs[0],o.inputs[0]); G.mats[n]=m; return m
def ambiente(k,solo=None):
    """sube o baja la luz propia de todos los materiales (o de los que se digan)"""
    for n,m in G.mats.items():
        if solo and n not in solo: continue
        e=m.node_tree.nodes.get('E')
        if e and not e.get('fijo'): e['a0']=e.get('a0',e.inputs[1].default_value); e.inputs[1].default_value=e['a0']*k
def vidrio(n='Vidrio',c='#9fc3e6',k=.045):
    if n in G.mats: return G.mats[n]
    m=D.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); t=N.new('ShaderNodeBsdfTransparent'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(c),1); e.inputs[1].default_value=.8; x=N.new('ShaderNodeMixShader'); x.inputs[0].default_value=k; K.new(t.outputs[0],x.inputs[1]); K.new(e.outputs[0],x.inputs[2]); K.new(x.outputs[0],o.inputs[0]); G.mats[n]=m; return m
def mat_plano(niebla_=False,k_=''):
    k='Plano'+str(niebla_)+k_
    if k in G.mats: return G.mats[k]
    m=D.materials.new(k); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); a=N.new('ShaderNodeAttribute'); a.attribute_name='col'; mu=N.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; mu.name='TINTE'; K.new(a.outputs[0],mu.inputs[6]); mu.inputs[7].default_value=(1,1,1,1); e=N.new('ShaderNodeEmission'); e.name='E'; e['fijo']=1; K.new(mu.outputs[2],e.inputs[0]); s=e
    if niebla_ and G.NIE: g=N.new('ShaderNodeGroup'); g.node_tree=G.NIE; K.new(s.outputs[0],g.inputs[0]); s=g
    K.new(s.outputs[0],o.inputs[0]); G.mats[k]=m; return m
def tinte(m,c,f=1.): m.node_tree.nodes['TINTE'].inputs[7].default_value=(*[x*f for x in (lin(c) if isinstance(c,str) else c)],1)
def vac(n='Vac',loc=(0,0,0),p=None): o=D.objects.new(n,None); G.S.collection.objects.link(o); o.location=loc; o.parent=p; return o
def obj(n,v,f,m,liso=False,padre=None,loc=(0,0,0),rot=(0,0,0)):
    me=D.meshes.new(n); me.from_pydata([tuple(p) for p in v],[],[tuple(q) for q in f]); me.materials.append(m); o=D.objects.new(n,me); G.S.collection.objects.link(o); o.parent=padre; o.location=loc; o.rotation_euler=rot
    if liso: me.shade_smooth()
    return o
def copia(o,loc=(0,0,0),rot=(0,0,0),esc=1,p=None): q=D.objects.new(o.name,o.data); G.S.collection.objects.link(q); q.location=loc; q.rotation_euler=rot; q.scale=(esc,)*3 if not hasattr(esc,'__len__') else esc; q.parent=p; return q
def caja(c,d,m,p=None,b=0,rot=(0,0,0),n='Caja'):
    """centro c, medidas d; b=canto redondeado"""
    x,y,z=(q/2 for q in d); o=obj(n,[(i*x,j*y,k*z) for i in(-1,1) for j in(-1,1) for k in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,False,p,c,rot)
    if b: q=o.modifiers.new('B','BEVEL'); q.width=b; q.segments=2; o.data.shade_smooth(); w=o.modifiers.new('W','WEIGHTED_NORMAL')
    return o
def cil(c,r,h,m,p=None,rot=(0,0,0),n=24,r2=None,liso=True):
    r2=r if r2 is None else r2; A=[tau*i/n for i in range(n)]; v=[(r*math.cos(a),r*math.sin(a),-h/2) for a in A]+[(r2*math.cos(a),r2*math.sin(a),h/2) for a in A]; o=obj('Cil',v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],m,False,p,c,rot)
    if liso: o.data.shade_auto_smooth() if hasattr(o.data,'shade_auto_smooth') else [setattr(q,'use_smooth',len(q.vertices)==4) for q in o.data.polygons]
    return o
def bola(c,r,m,p=None,sub=3,esc=(1,1,1)):
    import bmesh; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=r); me=D.meshes.new('Bola'); bm.to_mesh(me); bm.free(); me.materials.append(m); me.shade_smooth(); o=D.objects.new('Bola',me); G.S.collection.objects.link(o); o.location=c; o.parent=p; o.scale=esc; return o
class Cuerda:
    def __init__(s,n,r,m,p=None): s.c=D.curves.new('Cu','CURVE'); s.c.dimensions='3D'; s.c.bevel_depth=r; s.c.bevel_resolution=2; sp=s.c.splines.new('POLY'); sp.points.add(n-1); s.o=D.objects.new('Cu',s.c); G.S.collection.objects.link(s.o); s.o.parent=p; s.c.materials.append(m)
    def pon(s,P): P=np.asarray(P,float); s.c.splines[0].points.foreach_set('co',np.c_[P,np.ones(len(P))].astype(np.float32).ravel()); s.o.update_tag(); s.c.update_tag(); return s
def tubo3(P,r,m,p=None): return Cuerda(len(P),r,m,p).pon(P).o
def arbol(sem,m,mt):
    g=np.random.default_rng(sem); vs=[];fs=[]
    for c in range(7):
        z0=.16+c*.115; r=.235*(1-c/7.6); n=22; b=len(vs); vs.append((0,0,z0+.24))
        for i in range(n): a=tau*i/n; q=r*(1+.22*(-1)**i+g.uniform(-.12,.12)); vs.append((q*math.cos(a),q*math.sin(a),z0-(.035 if i%2 else -.02)+g.uniform(-.012,.012)))
        fs+=[(b,b+1+i,b+1+(i+1)%n) for i in range(n)]
    k=len(vs); b=[(math.cos(a)*.022,math.sin(a)*.022,z) for z in(-.05,.4) for a in np.linspace(0,tau,8,False)]; me=D.meshes.new('Arbol'); me.from_pydata([tuple(p) for p in vs+b],[],fs+[(k+i,k+(i+1)%8,k+8+(i+1)%8,k+8+i) for i in range(8)]); me.materials.append(m); me.materials.append(mt); [setattr(q,'material_index',1) for q in me.polygons[len(fs):]]; o=D.objects.new('Arbol',me); G.S.collection.objects.link(o); o.location=(0,0,-900); return o
class Plano3:
    """muñeco plano; pie = dónde queda el (0,0) del dibujo; mira a la cámara girando solo en vertical"""
    def __init__(s,m): s.o=D.objects.new('Mu',D.meshes.new('Mu')); G.S.collection.objects.link(s.o); s.m=m; o=s.o; o.visible_shadow=o.visible_diffuse=o.visible_glossy=False; s.d=None
    def pon(s,dib,pie,cam,girar=0,esc=1.,eps=.0012,eje=None):
        """eje: dirección horizontal fija del dibujo (su +x); si no, la de la cámara"""
        s.d=dib; v,t,c=dib.malla(eps); vie=s.o.data; me=D.meshes.new('Mu'); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.astype(np.float32).ravel()); me.loops.add(len(t)*3); me.loops.foreach_set('vertex_index',t.ravel()); me.polygons.add(len(t)); me.polygons.foreach_set('loop_start',np.arange(len(t))*3); a=me.color_attributes.new('col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32).ravel()); me.update(); me.materials.append(s.m); s.o.data=me; D.meshes.remove(vie)
        r=V(eje) if eje else cam.matrix_world.to_3x3()@V((1,0,0)); r.z=0; r.normalize(); u=V((0,0,1)); n=r.cross(u)
        if eje and (cam.matrix_world.translation-V(pie)).dot(n)<0: n=-n
        M=Matrix((r,u,n)).transposed().to_4x4(); s.o.matrix_world=Matrix.Translation(pie)@M@Matrix.Rotation(R(girar),4,'Z')@Matrix.Scale(esc,4); s.o.hide_render=False
    def fuera(s): s.o.hide_render=True; s.d=None
def espejo(d):
    """el dibujo mirando al otro lado"""
    from shapely import affinity as A
    return d.mueve(lambda g:A.scale(g,-1,1,origin=(0,0)))
class Lluvia3:
    """gotas de verdad en el lugar: rayitas que caen dentro de una caja (así los muebles y paredes las tapan)"""
    def __init__(s,n=420,c='#cfe0ff',f=.55,k=.42):
        m=D.materials.new('Gota'); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); t=N.new('ShaderNodeBsdfTransparent'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(c),1); e.inputs[1].default_value=f; x=N.new('ShaderNodeMixShader'); x.inputs[0].default_value=k; K.new(t.outputs[0],x.inputs[1]); K.new(e.outputs[0],x.inputs[2]); K.new(x.outputs[0],o.inputs[0])
        s.n=n; s.g=np.random.default_rng(3).random((n,4)); s.o=obj('Lluvia',np.zeros((n*4,3)),[(4*i,4*i+1,4*i+2,4*i+3) for i in range(n)],m); s.o.visible_shadow=False; s.o.hide_render=True
    def pon(s,t,a,b,cam,v=9.,l=.30,w=.006,dy=-.12):
        A,B=np.array(a,float),np.array(b,float); g=s.g; P=A+(B-A)*np.c_[g[:,0],g[:,1],(g[:,2]-t*v*(.8+.4*g[:,3])/(B[2]-A[2]))%1]; L=l*(.6+.8*g[:,3])[:,None]; c=np.array(cam.matrix_world.translation); d=P-c; d[:,2]=0; d/=np.maximum(np.linalg.norm(d,axis=1),1e-6)[:,None]; r=np.c_[-d[:,1],d[:,0],0*d[:,0]]*w; u=np.array([0,dy,1.])*L; Q=np.stack([P-r,P+r,P+r+u,P-r+u],1).reshape(-1,3); s.o.data.vertices.foreach_set('co',Q.astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=False
def sombra_c(m='#040610',k=.7):
    ms=D.materials.new('Som'); ms.use_nodes=True; N=ms.node_tree.nodes; K=ms.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); t=N.new('ShaderNodeTexCoord'); vl=N.new('ShaderNodeVectorMath'); vl.operation='LENGTH'; K.new(t.outputs['Object'],vl.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs[1].default_value=.25; mr.inputs[2].default_value=1; mr.inputs[3].default_value=k; mr.inputs[4].default_value=0; K.new(vl.outputs['Value'],mr.inputs[0]); tr_=N.new('ShaderNodeBsdfTransparent'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(m),1); mx=N.new('ShaderNodeMixShader'); K.new(mr.outputs[0],mx.inputs[0]); K.new(tr_.outputs[0],mx.inputs[1]); K.new(e.outputs[0],mx.inputs[2]); K.new(mx.outputs[0],o.inputs[0]); q=obj('Som',[(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[(0,1,2,3)],ms); q.visible_shadow=q.visible_diffuse=False; return q
def sol(e,c,r,a=4): l=D.lights.new('Sol','SUN'); l.energy=e; l.color=lin(c); l.angle=R(a); o=D.objects.new('Sol',l); G.S.collection.objects.link(o); o.rotation_euler=V(r).to_track_quat('-Z','Y').to_euler(); return l
def punto(p,e,c,r=.1,padre=None): l=D.lights.new('Pu','POINT'); l.energy=e; l.color=lin(c); l.shadow_soft_size=r; o=D.objects.new('Pu',l); G.S.collection.objects.link(o); o.location=p; o.parent=padre; return o
def foco(p,al,e,c,ang=50,r=.1,padre=None,bl=.4): l=D.lights.new('Fo','SPOT'); l.energy=e; l.color=lin(c); l.spot_size=R(ang); l.spot_blend=bl; l.shadow_soft_size=r; o=D.objects.new('Fo',l); G.S.collection.objects.link(o); o.location=p; o.rotation_euler=(V(al)-V(p)).to_track_quat('-Z','Y').to_euler(); o.parent=padre; return o
def cielo(c1,c2,f=.75,am='#4f6da0',fa=.6,esc=2.3,p0=.32,p1=.72,est=(1,1,2.8)):
    W=D.worlds.new('W'); G.S.world=W; W.use_nodes=True; N=W.node_tree.nodes; K=W.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputWorld'); t=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=est; K.new(t.outputs['Generated'],mp.inputs[0]); z=N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=esc; z.inputs['Detail'].default_value=7; z.inputs['Distortion'].default_value=.5; K.new(mp.outputs[0],z.inputs['Vector']); r=N.new('ShaderNodeValToRGB'); E=r.color_ramp.elements; E[0].position=p0; E[0].color=(*lin(c1),1); E[1].position=p1; E[1].color=(*lin(c2),1); K.new(z.outputs[0],r.inputs[0]); b1=N.new('ShaderNodeBackground'); b1.name='CIELO'; K.new(r.outputs[0],b1.inputs[0]); b1.inputs[1].default_value=f; b2=N.new('ShaderNodeBackground'); b2.name='AMB'; b2.inputs[0].default_value=(*lin(am),1); b2.inputs[1].default_value=fa; lp_=N.new('ShaderNodeLightPath'); mx=N.new('ShaderNodeMixShader'); K.new(lp_.outputs['Is Camera Ray'],mx.inputs[0]); K.new(b2.outputs[0],mx.inputs[1]); K.new(b1.outputs[0],mx.inputs[2]); K.new(mx.outputs[0],o.inputs[0]); W.cycles.sampling_method='MANUAL'; W.cycles.sample_map_resolution=64; return N
def camara_nueva():
    c=D.cameras.new('C'); o=D.objects.new('C',c); G.S.collection.objects.link(o); G.S.camera=o; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.clip_start=.05; c.clip_end=900; return o
def apunta(cam,loc,al,lens,roll=0): cam.matrix_world=Matrix.Translation(loc)@(V(al)-V(loc)).to_track_quat('-Z','Y').to_matrix().to_4x4()@Matrix.Rotation(R(roll),4,'Z'); cam.data.lens=lens
def ajusta(w,h,n,umb=.05):
    S=G.S; S.render.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=n; c.use_adaptive_sampling=True; c.adaptive_threshold=umb; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_quality='FAST'; c.denoising_prefilter='NONE'; c.max_bounces=1; c.diffuse_bounces=0; c.glossy_bounces=0; c.transmission_bounces=0; c.transparent_max_bounces=8; c.caustics_reflective=c.caustics_refractive=False
    S.render.resolution_x,S.render.resolution_y=w,h; S.render.use_persistent_data=True; S.view_settings.view_transform='Standard'; S.view_settings.look='None'; S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=95
def saca(f): t=time.time(); G.S.render.filepath=f; bpy.ops.render.render(write_still=True); return time.time()-t
def corre_main(Pel,NF,argv):
    """carpeta ancho alto muestras (a b paso | f1,f2,...)"""
    sal_,W_,H_,n=argv[1],*map(int,argv[2:5]); os.makedirs(sal_,exist_ok=True)
    F=[int(x) for x in argv[5].split(',')] if ',' in argv[5] else list(range(int(argv[5]),min(NF,int(argv[6])),int(argv[7]) if len(argv)>7 else 1))
    P=Pel(); ajusta(W_,H_,n); T=[]
    for f in F:
        fn=f'{sal_}/{f:04d}.jpg'
        if f>=NF or os.path.exists(fn): continue
        t=time.time(); P.cuadro(f); b=time.time()-t; q=saca(fn+'.tmp.jpg'); os.replace(fn+'.tmp.jpg',fn); T.append((b,q))
    if T: print('CUADROS',len(T),'prep %.2f dibujo %.2f s'%tuple(np.mean(T,0)),flush=True)
