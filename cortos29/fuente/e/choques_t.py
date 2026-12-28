"""choques_t.py A01...: el personaje contra sí mismo: trenzas, brazos, manos, cabeza, cola de Domingo"""
import sys; L_=sys.argv[1:]; sys.argv=['x']
from tomas_c import *; from mathutils.bvhtree import BVHTree
TR=('Tz','Tp','Laz','Mo'); BZ=('Bra','Man','Pul')
OT0={'t':BZ+('Cami','Peto','Tir','Bols','Pier','Bot','Cuer','Buf'),'b':('Cab','Cas','Fle','Pan','Peto','Bols','Pier','Bot')}
OT=dict(OT0); OT['b']=OT0['b']+('Falda','DelP')
def mm(o,dg):
    e=o.evaluated_get(dg); m=e.to_mesh(); n=len(m.vertices)
    if not n or not len(m.polygons): e.to_mesh_clear(); return
    c=np.empty(n*3,np.float32); m.vertices.foreach_get('co',c); M=np.array(o.matrix_world); c=c.reshape(-1,3)@M[:3,:3].T+M[:3,3]; m.calc_loop_triangles(); t=np.empty(len(m.loop_triangles)*3,np.int32); m.loop_triangles.foreach_get('vertices',t); e.to_mesh_clear(); return BVHTree.FromPolygons(c.tolist(),t.reshape(-1,3).tolist())
def quien(o):
    while o:
        if o.type=='EMPTY' and o.name.split('.')[0] in('Lia','Berta','Pan','Vec0','Vec1','Vec2','Vec3','Vec4'): return o.name
        o=o.parent
def lado(o):
    while o:
        if o.name.startswith('Tre'): return o.name
        o=o.parent
    return ''
VER[0]=1
for id_ in L_:
    limpiar(); random.seed(1); d=DU[id_]; an=REG[id_](d); fino(); tot={}
    for u in np.linspace(0,.995,8).tolist():
        an(u*d); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); G={}
        for o in lib.S.collection.objects:
            if o.type=='MESH' and not o.hide_render:
                n=o.name.split('.')[0]; g=quien(o)
                if g and n in TR+BZ+OT['t']+OT['b']: G.setdefault(g,[]).append((n,o))
        for g,L in G.items():
            H={}
            def bv(o):
                if o.name not in H: H[o.name]=mm(o,dg)
                return H[o.name]
            for k,(A,B) in {'t':(TR,OT['t']),'b':(BZ,OT['b'])}.items():
                for n1,o1 in L:
                    if n1 not in A: continue
                    for n2,o2 in L:
                        if n2 not in B or o1.parent==o2.parent and n1 in BZ and n2 in BZ: continue
                        x,y=bv(o1),bv(o2)
                        if x and y:
                            P=x.overlap(y)
                            if len(P)>3: q=tot.setdefault((g,n1 if k=='b' else 'TRENZA'+lado(o1)[3:],n2),[set(),0]); q[0].add(round(u,2)); q[1]=max(q[1],len(P))
    print('PROPIO',id_,'limpia' if not tot else ' | '.join(f'{a}:{b}x{c} {len(n)}/8 {m}' for (a,b,c),(n,m) in sorted(tot.items(),key=lambda q:-q[1][1])[:10]),flush=True)
