"""choques_k.py ID: mallas que se atraviesan en la toma (personajes, cangrejos, conchas, cosas, lugar; y cada quien consigo mismo)"""
import sys,json,os
import motor_z, motor_k
from motor_z import *
for f in ('tomas_z1','tomas_z2'): __import__(f)
from mathutils.bvhtree import BVHTree
NI=int(os.environ.get('NI','7')); D_={a:(c-b)/24 for a,b,c in json.load(open('tiempos.json'))['tomas']}
PISO=('MarF','ArenaP','HueZ','PisoT','Tabla','IslaL','Gota','Emp','Tejas','Chis','Gch','Aro','Bo','Empedrado','TierraC','Lajas','SueloM','LoteS','LoteH','ArenaP','MarF','ArSuE','Hue','HarinaP','PisR','LunaD','Copo','MotaR','GrA','LoteT2','TizaL','DenP','Barr','Ast','Vaho','PoF','HarG','Dedo_','DedZ')
RA=('Abril','El','Tino','Bote','CajaZ','TapaZ','Vela','Rollo','Carta','Letras','Sarten','Balde','Tapita','Foto','Julian','Lia','Berta','Panadero','Pan','Chente','Nina','Abuelo','Vec0','Vec1','Vec2','Vec3','Vec4','Vec5','Domingo','Cang','CamaC','Lata','Olla','CasaS','Campanario','Caracol','Barril','Tinaco','TuboC','Ropero','Mesa','Repisa','Silla','Horno','Panes','Tina','Cepillo','Taza','Marco','LapizG','Llavero','LlaveG','Pedazo','ZapL','HojaP','Tronco','Farol','Saco')
GENTE_=('Abril','El','Tino','Lia','Berta','Panadero','Pan','Chente','Nina','Abuelo','Vec0','Vec1','Vec2','Vec3','Vec4','Vec5')
def grupo(o):
    while o:
        if o.type=='EMPTY' and o.name.split('.')[0] in RA: return o.name
        o=o.parent
def cad(o):
    L=[]
    while o: L.append(o.name.split('.')[0]); o=o.parent
    return L
def mall(o,dg):
    e=o.evaluated_get(dg); m=e.to_mesh(); n=len(m.vertices)
    if not n or not len(m.polygons): e.to_mesh_clear(); return
    c=np.empty(n*3,np.float32); m.vertices.foreach_get('co',c); M=np.array(o.matrix_world); c=c.reshape(-1,3)@M[:3,:3].T+M[:3,3]; m.calc_loop_triangles(); t=np.empty(len(m.loop_triangles)*3,np.int32); m.loop_triangles.foreach_get('vertices',t); e.to_mesh_clear(); return c,t.reshape(-1,3)
def parte(L):
    n=L[0]
    if any(q in L for q in('CPi','CFi','CMo')): return 'pinza'
    if 'COj' in L: return 'ped' if n=='Ped' else 'ojo'
    return {'CPa':'pata','Capa':'cuerpo','Panz':'cuerpo','CBr':'brazo','Ante_':'antena','Codo-1':'brazo','Codo1':'brazo','Cola':'cola','CBo':'boca','Pec':'cuerpo','Mej':'cuerpo'}.get(n,'otro')
OKC={('cuerpo','pata'),('brazo','cuerpo'),('brazo','pinza'),('cuerpo','ped'),('ojo','ped'),('antena','cuerpo'),('boca','cuerpo'),('cola','cuerpo'),('antena','ped'),('boca','otro')}
for id_ in sys.argv[1:]:
    limpiar(); random.seed(1); lib.FALDA=True; d=D_[id_]; an=REG[id_](d); tot={}
    for u in np.linspace(.0,.99,NI).tolist():
        an(u*d); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); G_={}; E=[]
        for o in lib.S.collection.objects:
            if o.type!='MESH' or o.hide_render or not o.visible_camera: continue
            n=o.name.split('.')[0]; g=grupo(o)
            if n in PISO: continue
            bb=np.array([o.matrix_world@V(q) for q in o.bound_box])
            if bb[:,2].max()<-5: continue
            (G_.setdefault(g,[]) if g else E).append((n,o,bb.min(0),bb.max(0)))
        B={g:(np.min([q[2] for q in L],0),np.max([q[3] for q in L],0)) for g,L in G_.items()}; ks=list(G_); H={}
        def bv(o):
            if o.name not in H: r=mall(o,dg); H[o.name]=BVHTree.FromPolygons(r[0].tolist(),r[1].tolist()) if r else None
            return H[o.name]
        def ch(A,Bq,ga,gb,ta=None,tb=None):
            for n1,o1,a1,b1 in A:
                for n2,o2,a2,b2 in Bq:
                    if o1 is o2 or (a1>b2).any() or (a2>b1).any(): continue
                    x,y=bv(o1),bv(o2)
                    if x and y: P=x.overlap(y)
                    else: continue
                    if len(P)>2: k=(ga+':'+(ta or n1),gb+':'+(tb or n2)); q=tot.setdefault(k,[set(),0]); q[0].add(round(u,2)); q[1]=max(q[1],len(P))
        for i,a in enumerate(ks):
            for b in ks[i+1:]:
                if (B[a][0]>B[b][1]).any() or (B[b][0]>B[a][1]).any(): continue
                ch(G_[a],G_[b],a,b)
            ch(G_[a],[q for q in E if not((q[2]>B[a][1]).any() or (B[a][0]>q[3]).any())],a,'lugar')
        for g,L in G_.items():
            q0=g.split('.')[0]
            if q0 in GENTE_ or q0=='Domingo':
                A=[q for q in L if q[0] in('Man','Pul','PiV','Dedo')]; B_=[q for q in L if q[0] in('Cab','Cuer','Falda','Tz','Tp','Mo','Laz','Fle','Peto','Bols','Buf','DelP','Cami','Nar','Pch','Bot','Pier','Bar')]; T_=[q for q in L if q[0] in('Tz','Tp','Mo','Laz')]; C_=[q for q in L if q[0] in('Cuer','Bra','Man','Peto','Cami','Tir')]; ch(A,B_,g,g); ch(T_,C_,g,g)
            if q0=='Cang':
                P={}
                for q in L: P.setdefault(parte(cad(q[1])),[]).append(q)
                K=sorted(P)
                for i,a in enumerate(K):
                    for b in K[i+1:]:
                        if (a,b) in OKC: continue
                        ch(P[a],P[b],g,g,a,b)
                pz=[[q for q in P.get('pinza',[]) if q[1].name in {o.name for o in h.children_recursive}] for h in [o for o in D.objects if o.name.startswith('CPi') and grupo(o)==g]]
                if len(pz)==2: ch(pz[0],pz[1],g,g,'pinza1','pinza2')
    def perm(a,b):
        a,b=a.split(':')[1],b.split(':')[1]
        for x,y in((a,b),(b,a)):
            if x=='Almo' or (x in('MaP','MaD') and y=='MuR') or (x=='PaT' and y=='PaP') or (x in('LcO','LlA','LcT') and y=='LgO') or (x=='HoP' and y in('Ded','Dient','Palm')) or (x=='Cuerda' and y in('Asa','Cobi','Dobl')) or (x=='RayM' and y in('CaA','LaP','LaM')): return True
            if (x in('Palo','TizaP') and y=='Bra') or (x=='EtqE' and y=='Man') or (x=='Esp' and y in('Bra','Pul','Man','Cuer')) or (x=='Bot' and y=='Man'): return True
            if x in('Man','Pul','Dedo') and y in('Zapato','Palo','CeM','TazM','TazA','TazC','SacM','LlA','as','ZpB','ZpI','ZpL','ZpS','PeM','RayM','RayN','Cuerda','LaM','LaG','LataE','LataI','TizaP'): return True
        return False
    tot={k:v for k,v in tot.items() if not perm(*k)}
    print('CHOQUE',id_,'limpia' if not tot else '\n    '+'\n    '.join(f'{a} x {b} {sorted(n)} {m}' for (a,b),(n,m) in sorted(tot.items(),key=lambda q:-q[1][1])[:16]),flush=True)
