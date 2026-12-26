"""busca mallas que se atraviesan entre personajes, utilería y lugar; ignora pies en el piso y partes propias del mismo cuerpo"""
import bpy,numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector as V
SUELO=('Arena','Acera','Calz','Piso','Asf','Conc','Zac','Hoja','Hojas','Monte','Rio','Seca','Piedritas','Polvo','Mar','Ramitas','SuK','Hier','Bord','Grieta','Parche')
FX=('Esp_','Estr','Pluma','Flash','PluV','Onda')
amb={}; import sys; PROPIO='--propio' in sys.argv
BRAZO=('Manga','Ante','Puno','Man'); PELO=('Rizos','Lacio','PelI','Barba','PelC','Pel'); ROPA=('Torso','Manga','Ante','Puno','Man','Solapa','Lazo','Corr','Falda','Fald')
CARA=('Cab','Nariz','Ala','Oreja','OrejaD','Escl','Parp','Rubor','Labio','CejaT')
def importa(g,h,lado):
    a,b=g[0],h[0]
    for (n,i),(m,j) in(((a,g[1]),(b,h[1])),((b,h[1]),(a,g[1]))):
        if n in BRAZO:
            if m in BRAZO: return lado[i]!=lado[j]
            if m in PELO or m in CARA or m in('Fald','Falda','Pierna','Cint','Lazo','Pas','Tab'): return True
            if m in('Torso','Solapa','Corr','Zip','Bols','Fran'): return n in('Man','Puno','Ante')
        if n in PELO and m in ROPA: return True
        if n in('Fald','Falda') and m in('Pierna','Z','Zs'): return True
    return False
def tri(o,dg):
    ev=o.evaluated_get(dg); m=ev.to_mesh()
    if not m or not len(m.polygons): ev.to_mesh_clear(); return None
    n=len(m.vertices); c=np.empty(n*3,np.float32); m.vertices.foreach_get('co',c); c=c.reshape(-1,3); M=np.array(o.matrix_world); c=c@M[:3,:3].T+M[:3,3]; m.calc_loop_triangles(); t=np.empty(len(m.loop_triangles)*3,np.int32); m.loop_triangles.foreach_get('vertices',t); t=t.reshape(-1,3); ev.to_mesh_clear(); return c,t
def revisa(tid,LL,pose,PJ,S,CO):
    def de(o):
        while o:
            if 'de' in o: return o['de']
            o=o.parent
        return None
    tot={}
    for f in LL:
        S.frame_set(f); pose(f); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); A={}
        for o in list(S.collection.objects):
            if o.type!='MESH' or o.hide_render: continue
            n=o.name.split('.')[0]
            if n in FX and not de(o): continue
            d=de(o)
            if d is None: continue
            bb=[o.matrix_world@V(q) for q in o.bound_box]; 
            if min(q.z for q in bb)<-100: continue
            r=tri(o,dg)
            if r is not None: A.setdefault(d,[]).append((n,*r))
        # une cada grupo
        G={}
        for d,L in A.items():
            c=np.concatenate([x[1] for x in L]); k=np.cumsum([0]+[len(x[1]) for x in L]); t=np.concatenate([x[2]+k[i] for i,x in enumerate(L)]); nm=np.concatenate([[i]*len(x[2]) for i,x in enumerate(L)]); G[d]=(BVHTree.FromPolygons(c.tolist(),t.tolist()),c,t,nm,[x[0] for x in L],c.min(0),c.max(0))
        ds=list(G)
        def rep(a,b,na,nb,P,c,t):
            for i,j in P: tot.setdefault((a+':'+na(i),b+':'+nb(j)),[]).append((f,c[t[i]].mean(0)))
        for i,a in enumerate(ds):
            for b in ds[i+1:]:
                g,h=G[a],G[b]
                if (g[5]>h[6]).any() or (h[5]>g[6]).any(): continue
                P=g[0].overlap(h[0]); rep(a,b,lambda k:g[4][g[3][k]],lambda k:h[4][h[3][k]],P,g[1],g[2])
        for o in list(S.collection.objects):
            if o.type!='MESH' or o.hide_render or de(o): continue
            n=o.name.split('.')[0]
            if n in FX or n in SUELO or n.startswith(('Cerros','Volc','Nube')): continue
            bb=np.array([o.matrix_world@V(q) for q in o.bound_box]); lo,hi=bb.min(0),bb.max(0); cerca=[d for d in ds if not((G[d][5]>hi).any() or (lo>G[d][6]).any())]
            if not cerca: continue
            kk=(o.name,tuple(round(x,3) for q in o.matrix_world for x in q)); o_n=o.name
            if kk not in amb or n in('Mar',):
                r=tri(o,dg)
                if r is None: continue
                amb[kk]=BVHTree.FromPolygons(r[0].tolist(),r[1].tolist())
            for d in cerca: g=G[d]; P=g[0].overlap(amb[kk]); rep(d,'lugar',lambda k:g[4][g[3][k]],lambda k:n,P,g[1],g[2])
        # partes propias: pelo, ropa, manos y brazos contra el mismo cuerpo
        if PROPIO:
            for d in ds:
                T=[(x[0],i,BVHTree.FromPolygons(x[1].tolist(),x[2].tolist()),x[1],x[2],x[1].min(0),x[1].max(0)) for i,x in enumerate(A[d])]
                if sys.argv[-1]=='lista': print('PARTES',d,[x[0]+str(x[1]) for x in T]); continue
                lado={}; cu={}
                for x in T:
                    if x[0] in BRAZO: cu[x[0]]=cu.get(x[0],0)+1; lado[x[1]]=cu[x[0]]
                for i,g in enumerate(T):
                    for h in T[i+1:]:
                        if (g[5]>h[6]).any() or (h[5]>g[6]).any() or not importa(g,h,lado): continue
                        P=g[2].overlap(h[2])
                        if P: tot.setdefault((d+':'+g[0]+str(g[1]),d+':'+h[0]+str(h[1])),[]).extend((f,g[3][g[4][k]].mean(0)) for k,_ in P)
            continue
        # manos contra el propio cuerpo
        for d in ds:
            L=A[d]; m=[x for x in L if x[0] in('Man','Palma','Dedo','Pulgar')]; c=[x for x in L if x[0] in('Cabeza','Torso','Cab','Nariz','Copete','Copa','Ala','PeloSuelto','FaldaN','OjoE','Tronco','Cara','Orilla','Franja')]
            if m and c:
                U=lambda L:(np.concatenate([x[1] for x in L]),np.concatenate([x[2]+k for x,k in zip(L,np.cumsum([0]+[len(x[1]) for x in L]))]))
                a,b=U(m),U(c); P=BVHTree.FromPolygons(a[0].tolist(),a[1].tolist()).overlap(BVHTree.FromPolygons(b[0].tolist(),b[1].tolist()))
                if P: tot.setdefault((d+':mano',d+':cuerpo'),[]).extend((f,a[0][a[1][i]].mean(0)) for i,_ in P)
    print('CHOQUE',tid,'limpia' if not tot else '',flush=True)
    for (a,b),L in sorted(tot.items(),key=lambda q:-len(q[1])):
        p=np.mean([x[1] for x in L],0); fs=sorted({x[0] for x in L}); print('CHOQUE  ',tid,a,'x',b,len(L),'en',np.round(p,2).tolist(),'cuadros',fs[0],'-',fs[-1],f'({len(fs)}/{len(LL)})',flush=True)
