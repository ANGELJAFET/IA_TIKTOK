"""choques_c.py A01 ...: busca mallas que se atraviesan (personajes, manos, utilería y lugar)"""
import sys
from tomas_g import *
from mathutils.bvhtree import BVHTree
PISO=('Copo','PimG','Bo','NieveS','VolcA','Empedrado','TierraC','Lajas','SueloF','PisoN','PisoG','Polvo'); REGD=[]; NI=int(os.environ.get('NI','9'))
def grupo(o):
    while o:
        if o.type=='EMPTY' and o.name.split('.')[0] in RA: return o.name
        o=o.parent
RA=('Pingu','Solc','SolE','Olla','Casc','Gira','Plato','Lia','Berta','Pan','Vec0','Vec1','Vec2','Vec3','Vec4','Domingo','ManoG','Paloma','Papel_','Bandeja','Broch','Goma')
def mall(o,dg):
    e=o.evaluated_get(dg); m=e.to_mesh(); n=len(m.vertices)
    if not n or not len(m.polygons): e.to_mesh_clear(); return
    c=np.empty(n*3,np.float32); m.vertices.foreach_get('co',c); M=np.array(o.matrix_world); c=c.reshape(-1,3)@M[:3,:3].T+M[:3,3]; m.calc_loop_triangles(); t=np.empty(len(m.loop_triangles)*3,np.int32); m.loop_triangles.foreach_get('vertices',t); e.to_mesh_clear(); return c,t.reshape(-1,3)
for id_ in sys.argv[1:]:
    import tomas_g; tomas_g.id_=id_; limpiar(); random.seed(1); d=DU[id_]; an=REG[id_](d); tot={}; amb={}
    for u in np.linspace(.0,.995,NI).tolist():
        an(u*d); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); G_={}; E=[]
        for o in lib.S.collection.objects:
            if o.type!='MESH' or o.hide_render: continue
            n=o.name.split('.')[0]; g=grupo(o)
            if n in PISO or n.startswith(('Mig','Gota','GoG')): continue
            bb=np.array([o.matrix_world@V(q) for q in o.bound_box]); 
            if bb[:,2].max()<-50 and n!='x': 
                if g or not n.startswith(('Mesa','Pata')): continue
            (G_.setdefault(g,[]) if g else E).append((n,o,bb.min(0),bb.max(0)))
        B={g:(np.min([q[2] for q in L],0),np.max([q[3] for q in L],0)) for g,L in G_.items()}; ks=list(G_); H={}
        def bv(o):
            if o.name not in H: r=mall(o,dg); H[o.name]=BVHTree.FromPolygons(r[0].tolist(),r[1].tolist()) if r else None
            return H[o.name]
        def ch(A,Bq,ga,gb):
            for n1,o1,a1,b1 in A:
                for n2,o2,a2,b2 in Bq:
                    if (a1>b2).any() or (a2>b1).any(): continue
                    x,y=bv(o1),bv(o2)
                    if x and y: P=x.overlap(y); 
                    else: continue
                    if len(P)>2: k=(ga.split('.')[0]+':'+n1,gb.split('.')[0]+':'+n2); q=tot.setdefault(k,[0,0]); q[0]+=1; q[1]=max(q[1],len(P))
        for g,L in G_.items():
            A=[q for q in L if q[0] in('Man','Pul','PiV','Dedo')]; B_=[q for q in L if q[0] in('Cab','Cuer','Falda','Tz','Tp','Mo','Laz','Fle','Peto','Bols','Buf','DelP','Cami','Nar','Pch','Bot','Pier')]; T_=[q for q in L if q[0] in('Tz','Tp','Mo','Laz')]; C_=[q for q in L if q[0] in('Cuer','Bra','Man','Peto','Cami','Tir')]; ch(A,B_,g,g); ch(T_,C_,g,g)
            ch([q for q in L if q[0] in('Pk','Pk2','Bar')],[q for q in L if q[0] in('DCue','Plu')],g,g); ch([q for q in L if q[0]=='PingF'],[q for q in L if q[0]=='PingD'],g,g)
    print('CHOQUE',id_,'limpia' if not tot else ' | '.join(f'{a} x {b} {n}/9 {m}' for (a,b),(n,m) in sorted(tot.items(),key=lambda q:-q[1][1])[:14]),flush=True)
