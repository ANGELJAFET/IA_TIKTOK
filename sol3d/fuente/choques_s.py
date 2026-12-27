"""choques_s.py S01 ...: recorre la toma (NU momentos) y dice qué mallas se atraviesan: personajes entre sí, con cosas y lugar, y manos, pelo y adornos contra su propio cuerpo"""
import sys; A_=sys.argv[1:]; sys.argv=['x']
from tomas_s import *
from mathutils.bvhtree import BVHTree
PER=('Liv','Abuela','Viktor','RicoA','RicaB','Gato'); per=lambda n: n in PER or n.startswith('Vec')
COSAS=('Parq','Tumb','Sillon','Baston','PalaN','Barril','Frasco','PaloC','Calc','Cart2','Saco','CamG','Farol','Lapiz','Papel','Sombri','Mon','Mon0','Mon1','MonG','MuN','Espejo','Cama','Mesi')+tuple('Cob%d'%i for i in range(12))
NO=('Suelo','PiA','Monte','Copo','Halo','Rayo','Hum','Vah','Gra','TapaS','SolE','PvN','Foco','Cable','NubMar','Cerr','CerrT','Rubor','Rub','Abeto','GBi','Es','Num','MonN','LuV','LenV','LenA')
def grupo(o):
    c=None
    while o:
        n=o.name.split('.')[0]
        if per(n) and o.type=='EMPTY' and (n in PER or not n.endswith(('tor','cab','cad'))): return o.name
        if n in COSAS and c is None: c=o.name
        o=o.parent
    return c
# contactos que son agarre o apoyo
AG={'Man','Pul'}; ASA={'BaP','PnP','PcP','MoC','MoA','LpP','LpC','as','MnP','MnB','Hoj','ClT','PqC','PqV','PqR','PqD','CaB','CaO','MoS','MoR'}
def ok(a,b): return (a in BLANDO and b in BLANDO|{'Falda','Cuer','ChalM','Fle','Colc'}) or {a,b}=={'Falda','Colc'} or (b in BLANDO and a in {'Falda','Cuer','ChalM','Fle'}) or (a in AG and b in ASA) or (b in AG and a in ASA) or {a,b} in OKS
DEB={'Man','Pul','Bra','Fl','Boc','BInt','Btn'}
BLANDO={'Cobi','CoS','AlmG','Almo','CaC','Sab'}
OKS=[{'Pla','MoC'},{'Pla','MoA'},{'PcP','ClB'},{'PcP','ClT'},{'PcP','CalB'},{'ToF','MoC'},{'ToF','MoA'},{'ToF','MoS'},{'ToF','MoR'}]
CE={}
def cen(o,i): return CE[o.name][i]
VIVO=('Bra','Pie','GCo','Boc','BInt','Cob')
for id_ in A_:
    limpiar(); lib._M.clear(); random.seed(1); an=REG[id_](DU[id_]); T={}; ST={}
    for t in np.linspace(.01,DU[id_]-.03,int(os.environ.get('NU','6'))):
        an(float(t)); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); G_={}
        for o in lib.S.collection.objects:
            n=o.name.split('.')[0]
            if o.type!='MESH' or o.hide_render or n in NO or n.startswith(('Nieve',)): continue
            b=np.array([o.matrix_world@V(q) for q in o.bound_box]); 
            if b[:,2].max()<-30: continue
            G_.setdefault(grupo(o) or 'lugar',[]).append((n,o,b.min(0),b.max(0)))
        def bv(o):
            viv=o.name.startswith(VIVO) or len(o.modifiers); M=(tuple(np.round(np.array(o.matrix_world).ravel(),5)),float(t) if viv else 0); s=ST.get(o.name)
            if s and s[0]==M: return s[1]
            e=o.evaluated_get(dg); m=e.to_mesh(); k=len(m.vertices); r=None
            if k and len(m.polygons): c=np.empty(k*3,np.float32); m.vertices.foreach_get('co',c); W=np.array(o.matrix_world); c=c.reshape(-1,3)@W[:3,:3].T+W[:3,3]; m.calc_loop_triangles(); q=np.empty(len(m.loop_triangles)*3,np.int32); m.loop_triangles.foreach_get('vertices',q); q=q.reshape(-1,3); CE[o.name]=c[q].mean(1); r=BVHTree.FromPolygons(c.tolist(),q.tolist())
            e.to_mesh_clear(); ST[o.name]=(M,r); return r
        def ch(A,B,a,b):
            for x in A:
                for y in B:
                    if x[1] is y[1] or (x[2]>y[3]).any() or (y[2]>x[3]).any() or ok(x[0],y[0]): continue
                    p,q=bv(x[1]),bv(y[1]); ov=p.overlap(q) if p and q else []; k=len(ov)
                    if k and 'Bra' in(x[0],y[0]) and ((x[0] if y[0]=='Bra' else y[0]) in ASA): # dentro del guante no se ve
                        H=[(h[2]+h[3])/2 for h in G_.get(a,[])+G_.get(b,[]) if h[0]=='Man']; k=sum(min(np.linalg.norm(cen(x[1],i)-h) for h in H)>.10 for i,_ in ov) if H else k
                    if k>2 and not (id_=='S22' and a=='Abuela' and b.startswith('Cob') and x[0] in DEB and x[0]!='Boc'): z=T.setdefault((a,x[0],b,y[0]),[t,t,0]); z[1]=t; z[2]=max(z[2],k)
        bb={g:(np.min([q[2] for q in L],0),np.max([q[3] for q in L],0)) for g,L in G_.items()}; P=[g for g in G_ if per(g.split('.')[0])]; vis=set()
        for a in P:
            for b in G_:
                if a==b or (b,a) in vis or (bb[a][0]>bb[b][1]).any() or (bb[b][0]>bb[a][1]).any(): continue
                vis.add((a,b)); ch(G_[a],[q for q in G_[b] if (q[2]<=bb[a][1]).all() and (q[3]>=bb[a][0]).all()],a,b)
            f=lambda *N:[x for x in G_[a] if x[0].startswith(N)]; ch(f('Man','Pul'),f('Cuer','Falda','Cab','Bot','BufT','ChalM','Fl','Pat','Fle','Gor','Dob','Big','MonA','Cin','Sol','MedV','CadV','Pech','Pier','Vira','Btn','Bols','Bas'),a,'sí'); ch(f('Pat','BigV','PomL','GorP','Pom'),f('Bra','Cuer','Man','Falda','BufT','Toa'),a,'sí')
        L=[g for g in G_ if g.split('.')[0] in COSAS]
        for i,a in enumerate(L):
            for b in L[i+1:]+['lugar']:
                if b not in G_ or (bb[a][0]>bb[b][1]).any() or (bb[b][0]>bb[a][1]).any(): continue
                ch(G_[a],[q for q in G_[b] if (q[2]<=bb[a][1]).all() and (q[3]>=bb[a][0]).all()],a,b)
    print('CHOQUE',id_,'LIMPIA' if not T else ' | '.join(f'{a}.{b}×{c}.{d} {v[0]:.1f}-{v[1]:.1f}s({v[2]})' for (a,b,c,d),v in sorted(T.items(),key=lambda z:-z[1][2])[:14]),flush=True)
