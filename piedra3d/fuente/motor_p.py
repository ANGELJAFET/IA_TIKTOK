"""Armazón de La piedra que camina: luces del valle, piedras que se arrastran, viento, gente."""
import base3 as B3
from base3 import toma,REG,DU,INI,TI,voz,palabra,habla,Cam
from playa import *
import esc_p as EP
from esc_p import cielo_noche,luna_
_l=B3.listo
B3.listo=lambda sal,w,h,n,ex=0: _l(sal,w,h,n,ex,'AgX - Punchy')
def sale(f,ex): f.ex=ex; return f
def sv(u): return u*u*(3-2*u)
# ---- luces
def luz(q='oro',rot=None,isl=(-120,520,46)):
    k={'oro':(17,222,.115,.62,1.05,3.1,4.6,'#ffd9a8'),'dia':(46,205,.11,.45,1.05,1.3,4.4,'#fff0d8'),'rosa':(7,238,.15,.75,1.05,5.2,4.4,'#ffb877'),'hielo':(13,236,.17,.7,1.1,2.2,5.0,'#ffd6a4'),'alba':(9,150,.16,.6,1.05,4.3,3.8,'#ffcf9a'),'aire':(27,250,.15,.3,1.,1.,6.2,'#ffd9a4')}
    if q=='noche': cielo_noche(); sol((-.55,.62,-.60),1.9,'#a9bdff',1.2); lejos('#27243c','#4a4260',5200,'#26305e',.5); isl and islote(110,560,50,osc=.12); return .95
    a=list(k[q]); a[1]=rot or a[1]; kw={'rosa':dict(col_nube=('#b88aa0','#ffd9b0'),tinte='#ffe4d0'),'hielo':dict(col_nube=('#93a3c0','#fff0dc')),'oro':dict(col_nube=('#b7a9b8','#fff1de')),'alba':dict(col_nube=('#c9a0a8','#ffe2c4'),tinte='#ffeadb')}.get(q,{}); RL.cielo(*a,**kw)
    if q=='rosa': lejos('#6b4640','#b98068',5200,'#d6a9a8',.75)
    elif q=='hielo': lejos(bc='#c3c6d6')
    elif q=='alba': lejos('#6a4c44','#b88a70',5200,'#d9b8b4',.8)
    elif q!='aire': lejos()
    isl and q!='aire' and islote(*isl); return {'oro':.8,'dia':.3,'rosa':.75,'hielo':.7,'alba':.8,'aire':.45}[q]
def ruta(x,y,dx=2.,largo=60,amp=1.,sem=1,y_=1): return EP.curva(x,y,dx,largo,amp,sem,14,y_)
def sig(x,y,dx=1.2,largo=5.,pas=(.35,.5)):
    """tramo que falta: del punto hacia la cámara"""
    return [(x+dx*u*u+pas[0]*sn(pas[1]*9*u)*u*.3,y-largo*u) for u in np.linspace(.12,1,7)]
# ---- gestos de piedra
def pest(t,ts,d=.17):
    """parpadeo en los momentos ts: 0..1"""
    return max([max(0,1-abs(t-q-d/2)/(d/2))**.6 for q in ts if q<t<q+d]+[0])
def cara(p,t,a=.12,b=.05,mx=0,mz=0,al=0,en=0,di=0,son=.5,ab=0,an=.34,zb=.24,pp=(),a2=None):
    k=pest(t,pp); p.parp(a+(1-a)*k,b,None if a2 is None else a2+(1-a2)*k); p.mira(mx,mz); p.cejas(al,en,di); p.hab(son,ab,an,zb)
def dice(id_,t,p,**k):
    """mueve la boca con la voz"""
    v=habla(id_,t); v=v if v>.03 else 0.; mu=float(np.abs(B3._x).max())<.001
    if mu: f=voz(id_); v=max([(.5+.4*sn(t*22))*(a<t<b) for a,b in f]+[0])
    k.setdefault('son',.4); cara(p,t,ab=.05+.62*v if v else 0,an=k.pop('an',.32)*(1-.18*v),**k)
def mata(p,t,v=1.,q=0.): p.mata.rotation_euler=(R(5*v*sn(t*5.3+q)),R(-9*v+8*v*sn(t*4.1+1+q)),0)
def flor(p,t,v=1.): p.flor.rotation_euler=(R(26+3*v*sn(t*3.7)),R(-16-5*v+6*v*sn(t*4.3+.5)),0)
def tiron(t,v=.5,f=1.5,k=.75):
    """avance a tironcitos: metros recorridos; nunca hacia atrás"""
    return v*(t-k*sn(tau*f*t)/(tau*f))
def desliza(S_,k,p,q,t=0,gz=0,e=1.,wob=1.,dz=-.004,rx=0,mira_=0.):
    """pone la piedra a q metros por el rastro k"""
    x,y,r=S_.en(k,q); p.pon(x,y,-.030*min(1,1)+dz,r+gz,rx-1.6*wob*abs(sn(q*6.3)),1.8*wob*sn(q*5.1),e); return x,y,r
class Grava:
    """granitos que saltan delante de la piedra al avanzar"""
    def __init__(s,n=26,sem=3,c='#a98660',r=(.006,.018)):
        g=random.Random(sem); m=mat('GravaM'+c,c,1); s.O=[(esfera('Grano',(0,0,-99),g.uniform(*r),m,nu=8,nv=6),g.random(),g.uniform(-1.2,1.2),g.uniform(.25,.7),g.uniform(.5,1.1)) for _ in range(n)]
    def __call__(s,t,p,r,v=1.,rad=.36,per=.62):
        d=V((sn(R(r)),-cs(R(r)),0)); l=V((d.y,-d.x,0))
        for o,f,a,vv,k in s.O:
            u=((t/per+f)%1)*per
            if v<=0: o.location=(0,0,-99); continue
            dr=(d*cs(a)+l*sn(a)); q=V(p)+dr*(rad+.02+vv*u*1.3); z=.012+k*1.5*u-4.9*u*u*.9; o.location=(q.x,q.y,max(.010,z) if u<.5 else -99)
class Arena:
    """viento con arena que cruza el cuadro"""
    def __init__(s,cen,med=(3.2,1.6,1.3),n=110,vel=5.5,sem=5,c='#dcc09a',r=(.0024,.0058)):
        g=random.Random(sem); m=mat('ArenaV'+c,c,1,alfa=.72); s.v=vel; s.c=V(cen); s.m=med; s.O=[]
        for _ in range(n): o=esfera('Grano',(0,0,-99),1,m,nu=7,nv=5); q=g.uniform(*r); o.scale=(q*g.uniform(4,11),q,q); s.O.append((o,g.random(),g.uniform(-1,1),g.random()**1.6,g.uniform(.75,1.3)))
    def __call__(s,t,k=1.,evita=()):
        for i,(o,f,y,z,v) in enumerate(s.O):
            if i>=k*len(s.O): o.location=(0,0,-99); continue
            x=((f+t*s.v*v/(2*s.m[0]))%1)*2-1; p=s.c+V((x*s.m[0],y*s.m[1],.04+z*s.m[2]+.05*sn(t*7+i)))
            if any((p-V(c)).length<r or (abs(p.x-c[0])<r and p.y<c[1]) for c,r in evita) or (p-lib.S.camera.location).length<.9: p=V((0,0,-99))
            o.location=p
def piedritas(S_,n,sem,cx,cy,rx,ry,e=(.03,.12),lejos_=()):
    g=random.Random(sem); L=[]
    for i in range(n*6):
        if len(L)>=n: break
        x,y=cx+g.uniform(-rx,rx),cy+g.uniform(-ry,ry); h=abs(float(S_.alto(np.array([[x]]),np.array([[y]]))[0][0,0])); r=g.uniform(*e)
        if h>.0004 or any(math.hypot(x-a,y-b)<c+r for a,b,c in lejos_) or any(math.hypot(x-a,y-b)<(c+r)*1.4 for a,b,c in L): continue
        piedrita(20+i,x,y,r,None); L.append((x,y,r))
# ---- otras piedras del valle
def nana(e=1.): s=Piedra('Nana',31,(.40,.30,.29),('#7d6552','#b09a80','#574436'),'#4a3a30',('#5a6f3a','#25300f'),oj=.25,ox=.30,oz=.20,cor=15); s.root.scale=(e,)*3; return s
def beto(e=1.): s=Piedra('Beto',47,(.27,.25,.36),('#4d4a4c','#7a7675','#2e2c2f','#bdb5a8'),'#232226',('#6a5a8a','#241c3a'),oj=.33,ox=.35,oz=.26,cor=14); s.root.scale=(e,)*3; return s
# ---- gente
def turista(e=1.62):
    g=Muneco('Turista','#e0a07a','#7a4a2c','#e8604c',tela('Haw','flores.png',(2,2)),'#6b5138',e,1.0,pelo_corto,None,None,lambda q:sombrero(q,1.0)); g.sh=pinta('Short','#c8b07a',.9); g.cuerpo.data.materials[0]=tela('Haw','flores.png',(.5,.5))
    for k in(-1,1): superel('Pompi',(k*.130,.02,-.015),(.190,.235,.130),g.sh,g.tor,2.3); g.pi[0 if k<0 else 1][1].o.data.materials[0]=g.sh
    superel('Pompi',(0,.01,-.01),(.262,.21,.112),g.sh,g.tor,2.3); return g
def sienta(g,u,zf,pf=.66):
    """u=0 de pie delante de la piedra, 1 sentado; zf: altura de la cadera sentado (en el muñeco)"""
    z=zf+(.62-zf+.40)*(1-u)*.62; y=-.50*(1-u); g.cad.location=(0,y,z); zt=z-.02
    for k,T1,_b in g.pi: hip=V((k*.15,y-.10,zt)); f=V((k*.20,-pf,.13)); kn=(hip+f)/2+V((k*.02,-.24*u-.03,.17*u)); T1.pon([hip,hip.lerp(kn,.55)+V((0,0,.03*u)),kn,kn.lerp(f,.5)+V((0,-.02*u,0)),f],[.10,.10,.095,.09,.085]); g.pie_b(k,(k*.20,-pf,0))
def _pie_b(g,s,p): b=[q for q in g.pi if q[0]==s][0][2]; b.location=V(p)+V((0,-.035,.07)); b.rotation_euler=(0,0,0)
Muneco.pie_b=_pie_b
def bata(n,piel_,pelo_,pei,e=1.35,lentes=True):
    g=Muneco(n,piel_,pelo_,'#eef0ee',None,'#4a4a52',e,1.05,pei,pinta('BataF','#eef0ee',.85,.06,3,.25)); mt=mat('AroL','#23242a',.35,metal=.5)
    if lentes:
        for s in(-1,1): toro('Aro',(s*.128,-.338,.345),.078,.0085,mt,g.cab,(R(90),0,s*R(10)),nu=30,nv=8)
        tubo('Pte',[(-.052,-.350,.352),(0,-.354,.362),(.052,-.350,.352)],.0075,mt,g.cab,nu=8)
    bl('Corb',(0,-.225,.30),(.05,.02,.14),pinta('Corb'+n,'#b8433f' if n=='Cien1' else '#2f6f86',.7),g.tor,.008); return g
def lupa(p=None,r=.15):
    g=vac('Lupa'); g.parent=p; m=mat('AroP','#c9a24a',.25,metal=.9); toro('LuA',(0,0,0),r,.016,m,g,(R(90),0,0),nu=40,nv=10); v=mat('VidrioL','#dff2ff',.02,alfa=.06,coat=.6); esfera('LuV',(0,0,0),(r*.97,.010,r*.97),v,g,nu=36,nv=14); cil('LuM',(0,0,-r-.085),.021,.14,mat('MangoL','#5a3524',.5),g); return g
# ---- cuadro
def main():
    choca_p() if len(sys.argv)>1 and sys.argv[1]=='choca' else B3.main()
# ---- choques en movimiento
IGN=('Sierra1','Sierra2','Islote','AguaP','Luna','Grano','Playa'); ADO=('PajT','TaF','PeF','CoF'); CAR=('CjP','PaP','PeP','EsP','BrP'); PERM={('Pompi','Pier'),('Man','LuM'),('Pul','LuM'),('Man','TabC'),('Pul','TabC'),('Man','LuA')}
def choca_p():
    from mathutils.bvhtree import BVHTree as BT
    ids=sys.argv[2:]; NU=int(os.environ.get('NU','7'))
    for id_ in ids:
        limpiar(); lib._M.clear(); random.seed(1); d=DU[id_]; an=REG[id_](d); T_={}; S_=getattr(an,'suelo',None)
        for u in np.linspace(.01,.99,NU):
            an(float(u*d)); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); I_=[]
            for o in lib.S.collection.objects:
                n=o.name.split('.')[0]
                if o.type!='MESH' or o.hide_render or n in IGN: continue
                r=o
                while r.parent and r.name.split('.')[0] not in('Lupa','Cuervo'): r=r.parent
                bb=np.array([o.matrix_world@V(q) for q in o.bound_box]); 
                if bb[:,2].max()<-20: continue
                I_.append((n,r.name,bb.min(0),bb.max(0),o))
            H={}
            def bv(o):
                if o.name not in H: e=o.evaluated_get(dg); m=e.to_mesh(); M=o.matrix_world; H[o.name]=BT.FromPolygons([M@q.co for q in m.vertices],[tuple(p.vertices) for p in m.polygons]) if len(m.polygons) else None; e.to_mesh_clear()
                return H[o.name]
            for i,(n,r,a,b,o) in enumerate(I_):
                for n2,r2,a2,b2,o2 in I_[i+1:]:
                    if (a>b2).any() or (a2>b).any() or (n,n2) in PERM or (n2,n) in PERM: continue
                    if r==r2:
                        bra=lambda q: q in('Man','Pul'); cab_=lambda q: q in('Cab','Pc','Ob','Aro','Som','SomA','Ala','Copa')
                        if not((n in ADO and n2 in CAR) or (n2 in ADO and n in CAR) or (n=='CjP' and n2 in('PaP','PeP','EsP')) or (n2=='CjP' and n in('PaP','PeP','EsP')) or (bra(n) and n2 in('Cab','Cuer','Corb','Aro','Falda')) or (bra(n2) and n in('Cab','Cuer','Corb','Aro','Falda'))): continue
                    x,y=bv(o),bv(o2); k=len(x.overlap(y)) if x and y else 0
                    if k>2: q=T_.setdefault((r.split('.')[0]+':'+n,r2.split('.')[0]+':'+n2),[0,0]); q[0]+=1; q[1]=max(q[1],k)
        print('CHOQUE',id_,'limpia' if not T_ else ' | '.join(f'{a} x {b} {c}/{NU} {m}' for (a,b),(c,m) in sorted(T_.items(),key=lambda q:-q[1][1])[:16]),flush=True)
