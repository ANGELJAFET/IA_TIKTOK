"""trenzas de Lía acostada: busca el giro (fijo en la toma) que no toca cobija, cama ni ropa. python tren_cama.py ID → calc/ID.cama"""
import sys,json
import motor_k
from motor_k import *
for f in ('tomas_k1','tomas_k2','tomas_k3','tomas_k4','tomas_k5'): __import__(f)
from mathutils.bvhtree import BVHTree
id_=sys.argv[1]; D_={a:(c-b)/24 for a,b,c in json.load(open('tiempos.json'))['tomas']}
motor_k.CAMA_K.clear(); limpiar(); random.seed(1); lib.FALDA=True; an=REG[id_](D_[id_]); S=next(s for s in DURMEN if getattr(s.g,'trenzas',None)); g=S.g
def geo(o,M,dg):
    e=o.evaluated_get(dg); me=e.to_mesh(); r=([M@v.co for v in me.vertices],[tuple(p.vertices) for p in me.polygons]); e.to_mesh_clear(); return r
T=[]
for t in np.linspace(0,.99,4)*D_[id_]:
    an(float(t)); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); B=[]; ce=g.cab.matrix_world.translation
    for o in lib.S.collection.objects:
        if o.type!='MESH' or o.hide_render or not o.visible_camera: continue
        L=[];q=o
        while q: L.append(q); q=q.parent
        n=o.name.split('.')[0]
        if any(q.name.startswith('Tre') for q in L) or (g.cab in L and n!='Cab') or n in('Empedrado','Lajas','SueloM','Bo'): continue
        bb=np.array([o.matrix_world@V(c) for c in o.bound_box])
        if ((bb.min(0)-np.array(ce))>1.1).any() or ((np.array(ce)-bb.max(0))>1.1).any(): continue
        B.append((n,BVHTree.FromPolygons(*geo(o,o.matrix_world,dg))))
    T.append((B,{tr.name:(tr.matrix_world@tr.matrix_basis.inverted()).copy() for _,tr in g.trenzas}))
R_=[]
for q,tr in g.trenzas:
    H=[o for o in tr.children if o.type=='MESH']; loc=[geo(o,o.matrix_basis,dg) for o in H]; alto=[sum(a.z for a in v)/len(v)>-.11 for v,_ in loc]; best=None; g0=tuple(tr.rotation_euler)
    for dx,dy in sorted(((x,y) for x in range(-60,100,8) for y in range(-24,172,8)),key=lambda c:abs(c[0])+abs(c[1])):
        k=0
        for B,PM in T:
            M=PM[tr.name]@Matrix.Translation(tr.location)@Euler((R(24+dx),R(-q*2-q*dy),0)).to_matrix().to_4x4()
            for (v,c),al in zip(loc,alto):
                m=sum(v,V((0,0,0)))/len(v); x=BVHTree.FromPolygons([M@(m+(a-m)*1.08) for a in v],c)
                for n,y in B:
                    if n=='Cab' and al: continue
                    k+=len(x.overlap(y))*(.15 if n=='Almo' else 1)
                    if best and k>=best[0]: break
        if best is None or k<best[0]-.01: best=(k,dx,dy)
        if k==0: break
    R_+=[best[1],best[2]]; print(id_,q,best,flush=True)
json.dump(R_,open(f'calc/{id_}.cama','w'))
