"""pelo de Mateo como en La serenata"""
from vol import *
import vol
def pelo_serenata(p,r,c='#15111f',alza=0.,w=.012):
    """pelo de La serenata: corto y parejo, puntas chicas; alza 0 a 1 lo levanta apenas"""
    m=mat(c,ru=.5,brillo=.28,amb=.12); rx,ry,rz=r[0]*1.10,r[1]*1.12,r[2]*1.30; nn=240; k=16; v=[];f=[]
    F=[(-180,-.20),(-112,-.16),(-98,-.10),(-88,-.02),(-76,.10),(-62,.185),(-50,.120),(-36,.225),(-24,.150),(-8,.235),(6,.155),(20,.230),(34,.145),(48,.205),(62,.125),(76,.10),(88,-.02),(98,-.10),(112,-.16),(180,-.20)]
    fx,fz=zip(*[(a,b+.050*max(0,min(1,(b+.02)/.12))) for a,b in F])
    for j in range(nn):
        az=-180+360*j/nn; t1=math.acos(max(-1,min(1,np.interp(az,fx,fz)/rz)))
        for i in range(k+1): t=t1*i/k; a=R(az); v.append((rx*math.sin(t)*math.sin(a),-ry*math.sin(t)*math.cos(a),rz*math.cos(t)))
    for j in range(nn):
        for i in range(k): a=j*(k+1)+i; b=((j+1)%nn)*(k+1)+i; f.append((a,b,b+1,a+1))
    obj(v,f,m,p,w,n='Pelo'); g=np.random.default_rng(11); L=[]
    for s in(-1,1): L+=[(e_,s*90) for e_ in(3,26,49,71)]      # las que se ven en el borde
    L+=[(88,0)]; L+=[(e_,180+o) for e_,O in((2,(-58,-20,20,58)),(28,(-50,0,50)),(54,(-35,35))) for o in O]
    L+=[(60,-58),(60,58)]
    for el,az in L:
        e_=R(el+g.uniform(-3,3)); a=R(az+g.uniform(-4,4)); d=V((math.cos(e_)*math.sin(a),-math.cos(e_)*math.cos(a),math.sin(e_))); b=V((d.x*rx,d.y*ry,d.z*rz)); h=.020+g.uniform(-.003,.003)+.008*max(0,min(1,alza))
        q=(d+V((0,0,.35+.25*alza))+V((.10,0,0))).normalized(); tubo([b-d*.078,b-d*.026,b+q*h],[.094,.084,.034],m,p,w,n=12)
    P=[(x,-ry*1.012*math.sqrt(max(0,1-(x/rx)**2-(z/rz)**2)),z) for x,z in((-.11,.285),(-.06,.300),(-.01,.304),(.04,.298))]; tubo(P,[.007,.012,.012,.006],mat('#8680b8',ru=.4,amb=.35),p,0,n=8)
vol.pelo_mateo=pelo_serenata
