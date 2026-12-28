"""Los tres lugares del corto: la batalla, el árbol de los multiversos (de batalla.py y arbol.py, ya aprobados) y el mundo cuántico (propio). Todo con piezas que se mueven."""
import sys,os; A0=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A0,A0+"/com"]
from base_m import *; import random
from gente_b import KK
CO6=[(1,.35,.08),(.1,.45,1),(1,.75,.12),(1,.15,.5),(.45,.2,1),(.1,.9,.8)]
def m3(n,c,r=.8,e=0,ec=None,obj_=False):
    """material de las muestras; obj_: el brillo de cada pieza se apaga con el alfa de su color"""
    m=D.materials.new(n); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(*c,1); p.inputs['Roughness'].default_value=r
    if e:
        p.inputs['Emission Color'].default_value=(*(ec or c),1); p.inputs['Emission Strength'].default_value=e
        if obj_: N=m.node_tree.nodes; o=N.new('ShaderNodeObjectInfo'); q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=e; m.node_tree.links.new(o.outputs['Alpha'],q.inputs[0]); m.node_tree.links.new(q.outputs[0],p.inputs['Emission Strength'])
    return m
def fuerza(m,e): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=e
def curva3(P,m,bev=1,res=3,org=(0,0,0),padre=None,u=5):
    cu=D.curves.new('c','CURVE'); cu.dimensions='3D'; cu.bevel_depth=bev; cu.bevel_resolution=res; cu.resolution_u=u; sp=cu.splines.new('BEZIER'); sp.bezier_points.add(len(P)-1)
    for b,(p,r) in zip(sp.bezier_points,P): b.co=V(p)-V(org); b.radius=r; b.handle_left_type=b.handle_right_type='AUTO'
    o=D.objects.new('c',cu); G.S.collection.objects.link(o); o.location=org; o.parent=padre; cu.materials.append(m); return o
def corteza():
    m=m3('corteza',(.16,.075,.05),.9); N=m.node_tree; p=N.nodes['Principled BSDF']; w=N.nodes.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=1.6; w.inputs['Detail'].default_value=8; tc=N.nodes.new('ShaderNodeTexCoord'); mp=N.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(2.2,2.2,.35); N.links.new(tc.outputs['Object'],mp.inputs[0]); N.links.new(mp.outputs[0],w.inputs['Vector']); ra=N.nodes.new('ShaderNodeValToRGB'); E=ra.color_ramp.elements; E[0].position=.35; E[0].color=(.05,.022,.03,1); E[1].position=.68; E[1].color=(.34,.17,.1,1); N.links.new(w.outputs[0],ra.inputs[0]); N.links.new(ra.outputs[0],p.inputs['Base Color']); bu=N.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.9; bu.inputs['Distance'].default_value=.25; N.links.new(w.outputs[0],bu.inputs['Height']); N.links.new(bu.outputs[0],p.inputs['Normal']); return m
def area(loc,al,e,c,sz): l=D.lights.new('A','AREA'); l.energy=e; l.size=sz; l.color=c; o=D.objects.new('A',l); G.S.collection.objects.link(o); o.location=loc; o.rotation_euler=(V(al)-V(loc)).to_track_quat('-Z','Y').to_euler(); return l
def ico(r,loc,m,sub=1,esc=(1,1,1),rot=(0,0,0),liso=False):
    import bmesh; k=('ico',sub,m.name,liso); me=D.meshes.get(str(k))
    if not me: bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); me=D.meshes.new(str(k)); bm.to_mesh(me); bm.free(); me.materials.append(m); (me.shade_smooth() if liso else None)
    o=D.objects.new('ico',me); G.S.collection.objects.link(o); o.location=loc; o.scale=[r*q for q in esc]; o.rotation_euler=rot; return o
def toro(loc,R_,r,m,rot=(0,0,0)): bpy.ops.mesh.primitive_torus_add(location=loc,rotation=rot,major_radius=R_,minor_radius=r,major_segments=56,minor_segments=8); o=bpy.context.object; o.data.materials.append(m); return o
def calidad(w,h,n):
    ajusta(w,h,n,.08); S=G.S; c=S.cycles; c.max_bounces=2; c.diffuse_bounces=1; c.transparent_max_bounces=14; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Punchy'
class Base:
    def muñecos(w,n=8,ns=8):
        w.mats=[]
        for i in range(n): m=mat_plano(False,'m%d'%i); m.node_tree.nodes['E'].inputs[1].default_value=1.85; w.mats.append(m)
        w.mu=[Plano3(m) for m in w.mats]; w.som=[sombra_c('#07040c',.80) for _ in range(ns)]; w.cam=camara_nueva()
    def nada(w): [q.fuera() for q in w.mu]; [setattr(q,'hide_render',True) for q in w.som]
    def sombra(w,j,p,rx,ry): o=w.som[j]; o.location=p; o.scale=(rx,ry,1); o.hide_render=False
def nz(p): return noise.noise(V(p))
def suelo(x,y):
    """altura del campo; plano donde pisan"""
    z=noise.noise(V((x*.16,(y-25)*.16,0)))*1.3+noise.noise(V((x*.7,(y-25)*.7,0)))*.35-.2; k=sua(5.0,10.0,abs(x))+sua(8,16,y); return z*(.12+.88*min(1,k))-.0
class Batalla(Base):
    def __init__(w):
        limpiar(); random.seed(3); w.muñecos(9,9)
        w.hil=[m3(f'h{i}',c,.4,7,c) for i,c in enumerate(CO6)]; n=170; X=np.linspace(-45,45,n); Y=np.linspace(-20,70,n); v=[(x,y,suelo(x,y)) for y in Y for x in X]; w.tie=m3('tierra',(.10,.06,.08),.95); obj('Suelo',v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],w.tie,True)
        pi=m3('piedra',(.34,.28,.36),.85); w.pi=pi; w.lava=m3('brasa',(1,.32,.06),.5,9,(1,.32,.06)); w.ray=m3('raya',(1,.8,1),.5,11,(.95,.6,1)); w.ray2=m3('raya2',(1,.8,1),.5,11,(.95,.6,1)); w.fue=m3('fuego',(1,.30,.04),.6,2.6,(1,.25,.03)); w.fue2=m3('fuego2',(1,.75,.3),.6,7,(1,.55,.12))
        for i in range(250):
            x=random.uniform(-24,24); y=random.uniform(-9,50); r=random.uniform(.12,.8)*(1+max(0,y)/40)
            if abs(x)<4.6+r and y<14: continue
            w.roc=getattr(w,'roc',[]); w.roc.append((ico(r,(x,y,suelo(x,y)+.05),pi if i%3 else w.tie,1,(1,random.uniform(.5,1),random.uniform(.4,.9)),(random.random()*6,random.random()*6,0)),x,y,r))
        w.col=[]
        for x,y,a,rx,ry in((-7,6,7,.05,.1),(7.6,8,9,0,-.12),(-11,16,12,0,.06),(12,20,14,.04,-.05),(-5.6,24,8,0,-.2),(6.4,30,13,0,.1),(-17,30,18,0,.04),(18,34,17,0,-.07)):
            e=vac('Col',(x,y,suelo(x,y)-.3)); w.col.append(e)
            for k in range(int(a/1.5)): o=cil((ry*k*1.5+random.uniform(-.1,.1),0,k*1.5+.8),1.15-.02*k,1.45,pi,e,(rx,ry+random.uniform(-.03,.03),random.random()),14,None,False)
        for i in range(26):
            x=random.uniform(-15,15); y=random.uniform(2,34)
            P=[(V((x,y,suelo(x,y)+.03)),1)]
            for k in range(4): x+=random.uniform(-1.6,1.6); y+=random.uniform(-1,2); P.append((V((x,y,suelo(x,y)+.05)),.7))
            if all(abs(p.x)>4.5 or p.y>13 for p,_ in P): curva3(P,w.lava,.07,1)
        random.seed(3); [random.random() for _ in range(40)]
        def grieta(p,d,l,r,n,m):
            P=[(p,r)]; q=p.copy()
            for i in range(6): q=q+(d+V((random.uniform(-.75,.75),0,random.uniform(-.55,.55))))*l/6; P.append((q.copy(),r*(1-i*.13)))
            o=curva3(P,m,1,1); w.cie=getattr(w,'cie',[])+[o]
            for b in o.data.splines[0].bezier_points: b.handle_left_type=b.handle_right_type='VECTOR'
            if n:
                for k in range(2): grieta(P[random.randrange(2,6)][0],V((random.choice((-1,1))*random.uniform(.5,1),0,random.uniform(-.8,.5))),l*.55,r*.55,n-1,m)
        grieta(V((-20,60,46)),V((.8,0,-.35)),44,.5,3,w.ray); grieta(V((24,60,50)),V((-.7,0,-.55)),36,.42,3,w.ray2)
        w.colp=[(e.location.copy(),V((math.copysign(x_,e.location.x),y_,suelo(math.copysign(x_,e.location.x),y_)-.3))) for e,(x_,y_) in zip(w.col,((22,12),(24,15),(26,24),(28,28),(31,34),(33,36),(30,44),(31,47)))]; w.lav=[]
        w.hum=[sombra_c(c,k) for c,k in(('#7d3a48',.50),('#8c3f48',.62),('#a34c4a',.66),('#b85a48',.70))]
        for o in w.hum: o.rotation_euler=(math.pi/2,0,0); o.hide_render=True
        w.por=[]
        for i,(x,z,R_) in enumerate(((-15,30,4.2),(16,24,3.2),(3,43,5))): w.por+=[(toro((x,58,z),R_+k*.5,.10,w.hil[(i*2+k)%6],(math.pi/2,0,0)),i,k) for k in range(3)]
        g=np.random.default_rng(5); w.bra=[(ico(g.uniform(.02,.06),(0,0,0),w.lava,1),g.random(4)) for _ in range(70)]
        w.deb=[(ico(g.uniform(.10,.32),(0,0,-99),pi,1,(1,.7,.8)),g.random(4)) for _ in range(26)]; w.bola=[[ico(1,(0,0,-99),w.fue if k else w.fue2,2,liso=True) for k in range(7)] for _ in range(3)]
        w.luz=ico(.16,(0,0,-99),m3('luzc',(.2,1,.9),.5,14,(.25,1,.9)),3,liso=True); w.anl=[toro((0,0,-99),1,.05,w.hil[k]) for k in(5,1,3)]
        area((-10,-12,12),(0,4,2),2600,(.6,.7,1),7); area((9,-9,6),(0,4,2),2600,(1,.5,.25),6); area((0,24,18),(0,4,2),9000,(1,.45,.7),16); w.pl=punto((0,0,-90),0,'#ff9a50',1.)
        wo=D.worlds.new('w'); G.S.world=wo; wo.use_nodes=True; n=wo.node_tree; bg=n.nodes['Background']; w.bg=bg; tc=n.nodes.new('ShaderNodeTexCoord'); sx=n.nodes.new('ShaderNodeSeparateXYZ'); no=n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=3; no.inputs['Detail'].default_value=9; ad=n.nodes.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.45; r=n.nodes.new('ShaderNodeValToRGB'); E=r.color_ramp.elements
        E[0].position=.12; E[0].color=(1,.3,.08,1); E[1].position=.9; E[1].color=(.02,.012,.06,1); x=E.new(.38); x.color=(.42,.08,.16,1); x=E.new(.6); x.color=(.1,.035,.17,1)
        n.links.new(tc.outputs['Generated'],sx.inputs[0]); n.links.new(tc.outputs['Generated'],no.inputs['Vector']); n.links.new(no.outputs[0],ad.inputs[0]); n.links.new(sx.outputs[2],ad.inputs[2]); n.links.new(ad.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.9; wo.cycles.sampling_method='MANUAL'; wo.cycles.sample_map_resolution=64
    def paso_libre(w,si):
        """para los robots: ruinas y piedras fuera de su camino"""
        for e,(p0,p1) in zip(w.col,w.colp): e.location=p1 if si else p0
        for o,x,y,r in w.roc: o.hide_render=bool(si and abs(x)<23 and 4<y<44 and r>.10)
        for o in w.cie: o.location=(4,0,{0:0,1:33,2:26}[int(si)]) if si else (0,0,0)
        [setattr(o,'hide_render',True) for o in w.hum]
        for o,i,k in w.por: o.hide_render=bool(si and i<2)
        for o,i,k in w.por: o.location.z=(30,24,43)[i]+{0:0,1:28,2:23}[int(si)]
    def vivo(w,t,boom=(),bx=0):
        """rayos, portales, brasas y explosiones. boom=[(t0,(x,y,z),radio)]"""
        k=lambda s:max(0,noise.noise(V((t*5.3,s,0)))*2.6)**1.5; fuerza(w.ray,3.5+16*min(1.6,k(1))); fuerza(w.ray2,3.5+16*min(1.6,k(8))); fl=min(1,k(1)*.5+k(8)*.4); w.bg.inputs[1].default_value=.85+.35*fl
        for o,i,q in w.por: s=1+.05*math.sin(t*3.1+i*2-q*.9); o.scale=(s,s,1); o.rotation_euler=(math.pi/2,0,0)
        for o,a in w.bra: u=(a[2]+t*(.10+.12*a[3]))%1; o.location=(-9+18*a[0]+.5*math.sin(t*2+a[3]*9)+bx,-8+22*a[1],.3+11*u)
        w.pl.data.energy=0
        for b in w.bola:
            for o in b: o.location=(0,0,-99)
        for o,a in w.deb: o.location=(0,0,-99)
        for j,(t0,p,R_) in enumerate(boom[:3]):
            u=t-t0
            if 0<=u<1.2: q=1-math.exp(-u*9); s=R_*q*max(0,1-(u/.75)**2.2); [(setattr(o,'location',(p[0]+(0 if k==0 else R_*.62*q*math.cos(k*1.05+j)),p[1]+(-.4*R_ if k==0 else .1),p[2]+R_*.5*q+(0 if k==0 else R_*.5*q*math.sin(k*1.05+j)+R_*.5*u))),setattr(o,'scale',(max(.001,s*(.62 if k==0 else .52+.08*(k%3))),)*3)) for k,o in enumerate(w.bola[j])]; w.pl.location=(p[0],p[1]-2.5,p[2]+2.5); w.pl.data.energy=max(w.pl.data.energy,22000*(R_/3)**2*math.exp(-u*5))
            if 0<=u<2.2:
                for o,a in w.deb[j*8:j*8+8]: an=a[0]*math.pi; v=5+7*a[1]; z=p[2]+(7+7*a[2])*u-7.5*u*u; o.location=(p[0]+math.cos(an)*v*u,p[1]+(a[3]-.5)*4*u,z if z>-.3 else -99); o.rotation_euler=(t*7*a[0],t*9*a[1],0)
KOK=V((0,-4.0,6.5))
class Arbol(Base):
    def __init__(w):
        limpiar(); random.seed(7); w.muñecos(5,3); cor=corteza(); w.hil=[m3(f'h{i}',c,.4,7,c,True) for i,c in enumerate(CO6)]; w.mun=[m3(f'm{i}',c,.25,1.1,c,True) for i,c in enumerate(CO6)]
        hojas=[m3(f'f{i}',c,.7,.25,c) for i,c in enumerate([(.03,.3,.28),(.05,.42,.34),(.12,.5,.5),(.25,.3,.6)])]; w.hojas=hojas
        for i in range(11):
            a=i/11*2*math.pi; R_=1.75; curva3([(V((math.cos(a)*7.5,math.sin(a)*5.8,-2.7)),.16),(V((math.cos(a)*3.6,math.sin(a)*3,.5)),1),(V((math.cos(a+.3)*R_*1.15,math.sin(a+.3)*R_,4.5)),1.15),(V((math.cos(a+.7)*R_*.95,math.sin(a+.7)*R_*.95,9)),1.1),(V((math.cos(a+1)*R_*1.1,math.sin(a+1)*R_*1.1,13)),.9),(V((math.cos(a+1.1)*R_*2.1,math.sin(a+1.1)*R_*1.7,16)),.25)],cor,1.05,4)
        pun=[]
        def rama(p,d,l,r,n):
            P=[(p,r)]; q=p.copy()
            for i in range(3): d=(d+V((random.uniform(-.25,.25),random.uniform(-.25,.25),random.uniform(-.12,.2)))).normalized(); q=q+d*l/3; P.append((q.copy(),r*(1-.2*(i+1))))
            curva3(P,cor,1,2); pun.extend(x[0] for x in P[1:])
            if n:
                for k in range(3 if n>1 else 2): rama(q,(d+V((random.uniform(-.8,.8),random.uniform(-.7,.7),random.uniform(-.25,.45)))).normalized(),l*.68,r*.46,n-1)
        for i in range(11): a=i/11*2*math.pi+.2; rama(V((math.cos(a)*1.3,math.sin(a)*1.3,12.4)),V((math.cos(a)*1.25,math.sin(a)*.8,.55+.4*(i%3))).normalized(),8.2,.95,2)
        me=[]
        for m in hojas: q=D.meshes.new('hoja'); q.from_pydata([(0,-.34,0),(.17,0,.06),(0,.4,0),(-.17,0,.06)],[],[(0,1,2,3)]); q.materials.append(m); me.append(q)
        for t in pun:
            if t.z<13: continue
            for _ in range(26): o=D.objects.new('h',random.choice(me)); o.location=t+V((random.gauss(0,1),random.gauss(0,.9),random.gauss(.35,.6))); o.rotation_euler=[random.uniform(0,6.28) for _ in range(3)]; o.scale=[random.uniform(1,1.9)]*3; G.S.collection.objects.link(o)
        # las líneas de los multiversos: cada una cuelga de su rama y se mece desde ahí
        cand=[t for t in pun if t.y<4 and (abs(t.x)>2.6 or t.y>1.5)]; random.shuffle(cand); w.lin=[]; cand=cand[:95]+[V((sx*random.uniform(9,15.5),random.uniform(-2.5,4),random.uniform(14,16.5))) for sx in(1,1,-1) for _ in range(11)]
        for i,t in enumerate(cand):
            m=i%6; L=random.uniform(5,17); fin=max(-7,t.z-L); P=[(t,1)]; x,y=t.x,t.y; gr=random.choice((.028,.04,.06)); rs=random.uniform(.28,.6)
            for k in range(1,6): f=k/5; P.append((V((x+math.sin(f*5+i)*.4*f,y+math.cos(f*4+i)*.3*f,t.z+(fin-t.z)*f)),1-.35*f))
            # que ninguna pase por donde están Koki, Mateo o la cámara
            if any((abs(x-a)<c and abs(y-b)<d and fin<z) for a,b,c,d,z in((0,-4.1,3.9,1.7,11),(MAT.x,MAT.y,1.9,1.7,4.5),(4.7,-6.6,1.3,1.6,4))): fin=random.uniform(9.5,12); P=[(p if j==0 else V((p.x,p.y,t.z+(fin-t.z)*j/5)),r) for j,(p,r) in enumerate(P)]; 
            G_=[curva3(P,w.hil[m],gr,1,t,None,4)]; e=P[-1][0]
            if i%4==0: s=ico(rs,e,w.mun[m],3,liso=True); s.parent=G_[0]; s.location=e-t; G_.append(s)
            else: G_+=[(lambda o:(setattr(o,'parent',G_[0]),setattr(o,'location',(0,0,0)),o)[2])(curva3([(P[3][0],.8),(P[4][0]+V((s*.5,0,.2)),.6),(e+V((s*1.0,0,-.6)),.3)],w.hil[m],.03,1,t,None,3)) for s in(-1,1)]
            w.lin.append((G_,i,t.copy(),t.z-fin))
        me=ico(1,(0,0,-4.4),m3('roca',(.09,.06,.13),.95),5,(9.5,7.5,3.4)); ro=me.data.materials[0]
        for v in me.data.vertices:
            n=noise.noise(v.co*2.6)*.35
            if v.co.z>.1: v.co.z=.75+noise.noise(v.co*3)*.02
            else: v.co*=1+n; v.co.z*=1.5
        w.fl=[]
        for i in range(16): a=random.uniform(0,6.28); R_=random.uniform(11,17); q=ico(random.uniform(.25,.9),(math.cos(a)*R_,math.sin(a)*8+3,random.uniform(-9,3)),ro,2,(1,.8,random.uniform(.7,1.5))); q.location.y+=11 if (q.location.x>0 and q.location.y<3) else 0; w.fl.append((q,q.location.copy(),random.uniform(0,6)))
        # la corteza lo envuelve de la cintura para abajo
        for i,x in enumerate((-2.5,-1.9,-1.25,-.6,.05,.7,1.3,1.95,2.55)):
            z=4.30+.30*abs(x)+(.22 if i%2 else -.08); curva3([(V((x*1.9,-5.6-.3*(i%2),-1.9)),.5),(V((x*1.45,-5.1,.6)),.74),(V((x*1.12,-4.6,z-1.7)),.6),(V((x*.98,-4.35,z-.35)),.36),(V((x*.93,-4.25,z+.15)),.1)],cor,1,4)
        w.res=area((0,-4.6,6),(0,0,6),260,(1,.75,.4),3); w.lu=[area(a,(0,0,9),e,c,s) for a,c,e,s in(((-13,-14,16),(.45,.6,1),5200,8),((14,-10,9),(1,.45,.75),3600,8),((0,14,20),(.5,.95,1),6000,10))]; w.le=[l.energy for l in w.lu]
        wo=D.worlds.new('w'); G.S.world=wo; wo.use_nodes=True; n=wo.node_tree; w.bg=n.nodes['Background']; tc=n.nodes.new('ShaderNodeTexCoord'); no=n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.4; no.inputs['Detail'].default_value=9; no.inputs['Distortion'].default_value=1.2; r=n.nodes.new('ShaderNodeValToRGB'); E=r.color_ramp.elements; E[0].position=.36; E[0].color=(.004,.004,.02,1); E[1].position=.78; E[1].color=(.5,.16,.42,1); x=E.new(.52); x.color=(.03,.025,.13,1); x=E.new(.64); x.color=(.13,.06,.3,1); n.links.new(tc.outputs['Generated'],no.inputs['Vector']); n.links.new(no.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],w.bg.inputs[0]); w.bg.inputs[1].default_value=.8; wo.cycles.sampling_method='MANUAL'; wo.cycles.sample_map_resolution=64
        es=m3('estrella',(1,1,1),1,6); g=np.random.default_rng(2)
        for i in range(620): a=g.uniform(0,tau); R_=g.uniform(85,110); ico(float(g.choice((.05,.07,.1,.17))),(R_*math.sin(a),R_*math.cos(a),g.uniform(-60,110)),es,1)
        w.caen=[(D.objects.new('h2',me_),g.random(4)) for me_ in [me2 for me2 in [m_ for m_ in [o.data for o in G.S.collection.objects if o.name.startswith('h')][:9]]]]; [G.S.collection.objects.link(o) for o,_ in w.caen]
    def vivo(w,t,apaga=0.,parpa=0.):
        """apaga 0..1: las líneas se van apagando una por una; parpa: titilan"""
        n=len(w.lin)
        for G_,i,p,L in w.lin:
            q=(i*37%n)/n; k=1-sua(q*.80,q*.80+.10,apaga); k*=1-parpa*max(0,math.sin(t*23+i*2.4))*.8
            G_[0].rotation_euler=(.030*math.sin(t*1.25+i),.036*math.sin(t*1.05+i*1.9)+.012*math.sin(t*2.7+i),0)
            for o in G_: o.color=(1,1,1,.02+.98*k if k<1 else 1)
        f=1-.72*apaga; [setattr(l,'energy',e*f) for l,e in zip(w.lu,w.le)]; w.res.energy=260*(1-apaga); w.bg.inputs[1].default_value=.8*(1-.55*apaga)
        for o,p,a in w.fl: o.location=p+V((0,0,.35*math.sin(t*.8+a))); o.rotation_euler=(0,0,t*.15+a)
        for o,a in w.caen: u=(a[2]+t*(.10+.05*a[3]))%1; o.location=(-7+14*a[0]+.8*math.sin(t*1.6+a[3]*9),-7.6-2.5*a[1],13-15*u); o.rotation_euler=(t*2+a[0]*6,t*1.4,a[1]*6); o.scale=(1.6,)*3
MAT=V((7.2,-3.3,-1.86))
RP=15.   # radio de la bolita donde cae Mateo
class Cuantico(Base):
    """lugar propio, visto por dentro: burbujas gigantes con filamentos, armazones microscópicos de malla, ramas de coral, hebras trenzadas, corrientes de polvo de luz y un sol al fondo, en seis distancias"""
    def __init__(w):
        limpiar(); w.muñecos(4,3); g=np.random.default_rng(23); tau_=2*math.pi; C=[(.0,.62,.95),(1.,.07,.42),(1.,.42,.03),(.30,.10,1.),(.02,.85,.48)]
        def gel(n,c,c2,k=1.):   # membrana: casi transparente al centro, borde encendido que vira de color
            m=D.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); t=N.new('ShaderNodeBsdfTransparent'); e=N.new('ShaderNodeEmission'); f=N.new('ShaderNodeLayerWeight'); f.inputs[0].default_value=.5; r=N.new('ShaderNodeValToRGB'); E=r.color_ramp.elements; E[0].position=.45; E[0].color=(*c2,1); E[1].position=.92; E[1].color=(*c,1); K.new(f.outputs['Facing'],r.inputs[0]); K.new(r.outputs[0],e.inputs[0]); e.inputs[1].default_value=1.5*k; q=N.new('ShaderNodeMath'); q.operation='POWER'; q.inputs[1].default_value=2.6; K.new(f.outputs['Facing'],q.inputs[0]); a=N.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.80; a.inputs[2].default_value=.05; K.new(q.outputs[0],a.inputs[0]); x=N.new('ShaderNodeMixShader'); K.new(a.outputs[0],x.inputs[0]); K.new(t.outputs[0],x.inputs[1]); K.new(e.outputs[0],x.inputs[2]); K.new(x.outputs[0],o.inputs[0]); return m
        ge=[gel('g%d'%i,c,C[(i+3)%5]) for i,c in enumerate(C)]; br=[m3('b%d'%i,c,.4,5.5,c) for i,c in enumerate(C)]; nu=[m3('n%d'%i,[.3*x for x in c],.35,1.5,c) for i,c in enumerate(C)]; te=[m3('t%d'%i,[.05+.35*x for x in c],.45,.16,c) for i,c in enumerate(C)]
        def dir_(): v=V(g.normal(size=3)); return v.normalized()
        # sol del fondo y velos de luz
        def velo(p,r,c,k,ry=None): o=sombra_c(c,k); o.location=p; o.rotation_euler=(math.pi/2,0,0); o.scale=(r,ry or r,1); return o
        w.vel=[velo((6,92,30),62,'#4a1d8f',.75,48),velo((-26,88,2),50,'#0a6c8c',.70),velo((22,86,-16),44,'#a0184f',.60),velo((7,80,27),25,'#ff5a7a',.80),velo((7,79,27),13,'#ffd08a',.95),velo((-14,46,-10),24,'#0f8f9a',.38,14),velo((17,40,-6),20,'#8a1c8a',.40,12)]
        w.sol=ico(4.2,(7,78,27),m3('sol',(1,.75,.35),.5,7,(1,.70,.30)),4,liso=True)
        # burbujas gigantes: membrana, núcleo y filamentos adentro
        w.bur=[]
        for i,(x,y,z,r) in enumerate(((-13,26,15,8.5),(15,33,8,9.5),(-4,52,33,11),(27,60,37,12),(-31,58,24,14),(4,48,-13,12),(-7.6,8,8.5,2.5),(8.2,9,3.2,2.2),(8.8,15,17,2.8),(-22,30,-9,9),(-3.6,18,19.5,1.6),(3.9,5.5,7.6,.8),(-4.4,4.0,2.6,.7))):
            v=vac('bu',(x,y,z)); a=ico(r,(0,0,0),ge[i%5],5 if r>5 else 4,liso=True); a.parent=v; n_=ico(r*.24,(r*.12,0,-r*.08),nu[(i+2)%5],4,liso=True); n_.parent=v
            for k in range(9 if r>5 else 5):
                d1=dir_(); d2=(d1+dir_()*.8).normalized(); o=curva3([(V((r*.12,0,-r*.08)),.5),(d1*r*.5+dir_()*r*.12,1),(d2*r*.93,.35)],br[(i+k%2)%5],r*.009,1,(0,0,0),v,6); q=ico(r*.035,d2*r*.93,br[(i+3)%5],2,liso=True); q.parent=v
            w.bur.append((v,a,V((x,y,z)),r,i))
        # armazones de malla, como esqueletos microscópicos
        w.arm=[]
        for i,(x,y,z,r,s) in enumerate(((-1.5,24,27,3.0,2),(-9,17,1.5,2.6,2),(-15,43,3,5.5,3),(19,47,21.5,4.6,2),(-1.0,30,9.5,2.3,2))):
            v=vac('ar',(x,y,z))
            for q_,k,m_,gr in((1,s,te[(i+1)%5],.055),(.62,2,br[(i+2)%5],.022)):
                o=ico(r*q_,(0,0,0),m_,k); o.data=o.data.copy(); o.scale=(1,1,1); o.data.transform(Matrix.Scale(r*q_,4)); z_=o.modifiers.new('w','WIREFRAME'); z_.thickness=r*gr; z_.use_even_offset=False; o.parent=v
            b=ico(r*.20,(0,0,0),br[(i+3)%5],3,liso=True); b.parent=v
            if s==2:
                for d in[V(p) for p in((0,0,1),(.89,0,.45),(-.72,.53,.45),(.28,.85,-.45),(-.89,0,-.45),(0,0,-1),(.28,-.85,.45))]: o=curva3([(d*r*.98,1),(d*r*1.55,.12)],te[(i+1)%5],r*.05,1,(0,0,0),v,2)
            w.arm.append((v,V((x,y,z)),i))
        # la bolita donde cae: piel oscura con venas y botones de luz
        s=m3('piso',(.075,.045,.20),.50,.10,(.25,.08,.9)); ico(RP,(0,0,-RP),s,7,liso=True); w.piso=lambda x,y:-RP+math.sqrt(max(0,RP*RP-x*x-y*y))
        def en(a,b,h=0): return V((math.sin(b)*math.cos(a)*(RP+h),math.sin(b)*math.sin(a)*(RP+h),math.cos(b)*(RP+h)-RP))   # b: ángulo desde la cima
        for i in range(26):
            a=g.uniform(0,tau_); b=g.uniform(.26,.5); P=[]
            for k in range(6): P.append((en(a,b,.0),1-.13*k)); a+=.17*math.sin(k*1.9+i)+g.uniform(-.08,.08); b+=.13
            curva3(P,br[(0,3,1)[i%3]],.035,1)
        for i in range(120):
            a=g.uniform(0,tau_); b=g.uniform(.25,1.5); r=g.uniform(.10,.55); p=en(a,b,r*.05)
            if abs(p.x)<2.6 and p.y<1.2: continue
            ico(r,p,nu[i%5] if i%3==0 else te[i%5],3,(1,1,.55),(0,b*math.sin(a+1.57),0),liso=True)
        # corales: ramas que se abren con puntas encendidas
        w.hie=[]
        def coral(p,u,l,r,n,mt,mp,v,o0):
            q=p+(u+dir_()*.28).normalized()*l; m_=p.lerp(q,.5)+dir_()*l*.10; curva3([(p,1),(m_,.8),(q,.6)],mt,r,2,(0,0,0),v,4)
            if n==0: b=ico(r*2.3,q,mp,2,liso=True); b.parent=v; return
            for k in range(2+(g.random()<.45)): coral(q,(u+dir_()*.85).normalized(),l*g.uniform(.62,.82),r*.62,n-1,mt,mp,v,o0)
        for i,(a,b,l,n) in enumerate(((2.35,.55,2.3,3),(.75,.52,2.0,3),(1.35,.78,3.2,3),(1.95,.95,3.4,3),(3.0,.62,1.7,3),(.15,.66,1.7,3),(2.75,.98,2.6,3),(.42,.95,2.8,3),(1.65,.42,.8,2),(3.35,.40,.8,2),(6.05,.40,.75,2))):
            p=en(a,b,-.1); v=vac('co',p); coral(V((0,0,0)),(p-V((0,0,-RP))).normalized(),l,l*.075,n,te[i%5],br[(i+2)%5],v,p); w.hie.append((v,i))
        # hierbitas finas con bolita
        for i in range(95):
            a=g.uniform(0,tau_); b=g.uniform(.22,1.1); p=en(a,b,-.05)
            if (abs(p.x)<2.5 and p.y<1.5) or p.y<-3: continue
            u=(p-V((0,0,-RP))).normalized(); h=g.uniform(.6,2.3); v=vac('hi',p); q=u*h+dir_()*.35*h; curva3([(V((0,0,0)),1),(u*h*.5,.8),(q,.4)],br[i%5] if i%3==0 else te[i%5],.032,1,(0,0,0),v,4); o=ico(.09,q,br[(i+2)%5],2,liso=True); o.parent=v; w.hie.append((v,i+20))
        # hebras trenzadas que cruzan el fondo
        w.heb=[]
        for i,(p0,p1,R_,n) in enumerate(((V((-46,74,-14)),V((52,82,22)),2.2,7),(V((39,44,-27)),V((-3,84,72)),2.0,7))):
            u=(p1-p0); e1=u.cross(V((0,0,1))).normalized(); e2=u.cross(e1).normalized(); N_=n*12; F=lambda k,f:p0+u*(k/N_)+(e1*math.cos(k*tau_/12+f)+e2*math.sin(k*tau_/12+f))*R_
            for f_,c_ in((0,0),(math.pi,1)): curva3([(F(k,f_),1) for k in range(0,N_+1)],nu[(i*2+c_*2)%5],.17,2,u=3)
            for k in range(0,N_,3): curva3([(F(k,0),1),(F(k,math.pi),1)],te[(i+3)%5],.07,1,u=1)
        # polvo de luz: capas enteras que giran despacio
        def nube(n,f,m_,r0,r1):
            vv=[];ff=[]
            for _ in range(n): p=V(f()); r=g.uniform(r0,r1); b=len(vv); vv+=[tuple(p+V(q)*r) for q in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]; ff+=[tuple(b+k for k in q) for q in((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))]
            return obj('Polvo',vv,ff,m_)
        w.pol=[]
        for i in range(5):   # brazos en espiral alrededor de la bolita
            def f(i=i): s_=g.random(); a=i*tau_/5+s_*2.6+g.normal()*.10; R_=17+26*s_; return R_*math.cos(a),R_*math.sin(a),-4+g.normal()*(1.0+3*s_)
            o=nube(230,f,br[i],.03,.13); o.rotation_mode='XYZ'; w.pol.append((o,i,.10))
        for i in range(3): o=nube(130,lambda:(g.uniform(-24,24),g.uniform(4,55),g.uniform(-14,34)),br[(i*2)%5],.03,.12); w.pol.append((o,i,0))
        w.pun=[(ico(g.uniform(.018,.05),(0,0,0),br[i%5],1),g.random(4)) for i in range(110)]
        w.bok=[(sombra_c(c,.42),a) for c,a in zip(('#19c8e8','#ff3f8f','#ffb040','#8a5cff','#3fe8a0','#ff3f8f','#19c8e8'),g.random((7,4)))]
        for o,_ in w.bok: o.rotation_euler=(math.pi/2,0,0)
        area((-9,-9,11),(0,2,2),1900,(.35,.80,1),7); area((10,-5,5),(0,2,0),1700,(1,.30,.65),6); area((7,26,20),(0,2,0),9000,(1,.62,.35),9)
        wo=D.worlds.new('w'); G.S.world=wo; wo.use_nodes=True; n=wo.node_tree; bg=n.nodes['Background']; tc=n.nodes.new('ShaderNodeTexCoord'); no=n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.3; no.inputs['Detail'].default_value=7; no.inputs['Distortion'].default_value=1.6; r=n.nodes.new('ShaderNodeValToRGB'); E=r.color_ramp.elements; E[0].position=.34; E[0].color=(.003,.008,.035,1); E[1].position=.80; E[1].color=(.55,.05,.25,1); x=E.new(.50); x.color=(.006,.06,.14,1); x=E.new(.64); x.color=(.09,.02,.28,1); n.links.new(tc.outputs['Generated'],no.inputs['Vector']); n.links.new(no.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1.; wo.cycles.sampling_method='MANUAL'; wo.cycles.sample_map_resolution=64
    def vivo(w,t):
        for v,a,p,r,i in w.bur: s=.035*math.sin(t*2.1+i); v.location=p+V((.05*r*math.sin(t*.7+i),0,.07*r*math.sin(t*.9+i*2))); v.rotation_euler=(.25*math.sin(t*.4+i),t*.10*(-1)**i+i,.3*math.sin(t*.3+i)); a.scale=(r*(1+s),r,r*(1-s))
        for v,p,i in w.arm: v.location=p+V((0,0,.35*math.sin(t*.8+i))); v.rotation_euler=(t*.22+i,t*.30*(-1)**i,i)
        for o,i in w.hie: o.rotation_euler=(.03*math.sin(t*1.3+i),.05*math.sin(t*1.5+i*.7),0)
        for o,i,k in w.pol: o.rotation_euler=(.30,-.18,t*k); o.location=(0,0,(0 if k else .5*math.sin(t*.5+i)))
        for o,a in w.pun: o.location=(-10+20*((a[0]+t*.012)%1),-3.5+18*a[1],.4+12*((a[2]+t*(.02+.03*a[3]))%1))
        for j,(o,a) in enumerate(w.bok): o.hide_render=True
