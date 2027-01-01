import sys; sys.path.insert(0,'/root/w/f')
from cosas import *
import bpy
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
        e_=R(el+g.uniform(-3,3)); a=R(az+g.uniform(-4,4)); d=V((math.cos(e_)*math.sin(a),-math.cos(e_)*math.cos(a),math.sin(e_))); b=V((d.x*rx,d.y*ry,d.z*rz)); h=.044+g.uniform(-.006,.006)+.014*max(0,min(1,alza))
        q=(d+V((0,0,.35+.25*alza))+V((.10,0,0))).normalized(); tubo([b-d*.078,b-d*.026,b+q*h],[.092,.080,.006],m,p,w,n=12)
    P=[(x,-ry*1.012*math.sqrt(max(0,1-(x/rx)**2-(z/rz)**2)),z) for x,z in((-.11,.285),(-.06,.300),(-.01,.304),(.04,.298))]; tubo(P,[.007,.012,.012,.006],mat('#8680b8',ru=.4,amb=.35),p,0,n=8)
vol.pelo_mateo=pelo_serenata
q=sys.argv[1]; W,H,n=map(int,sys.argv[2:5]); limpia()
def texto(s,c,t,m,p=None,gr=.012,rot=(90,0,0)):
    cu=D.curves.new('T','FONT'); cu.body=s; cu.size=t; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=gr; cu.font=D.fonts.load('/root/w/f/LilitaOne-Regular.ttf',check_existing=True); cu.materials.append(m); o=D.objects.new('T',cu); G.S.collection.objects.link(o); o.parent=p; o.location=c; o.rotation_euler=[R(a) for a in rot]; return o
def sofa(p,c='#c8473f',a=1.9,w=.018,coj=2):
    """frente hacia -Y, asiento en z=.50"""
    q=vac(p); m=mat(c,ru=.85,amb=.12,bump=.08,esc=40); m2=mat(c,ru=.8,amb=.20,bump=.08,esc=40); pa=mat('#4a2e22',amb=.1)
    caja((0,0,.27),(a,.86,.26),m,q,.06,w); caja((0,.36,.66),(a,.24,.72),m,q,.10,w)
    for k in(-1,1): caja((k*(a/2-.02),-.02,.44),(.24,.90,.52),m,q,.11,w); [caja((k*(a/2-.10),y,.07),(.09,.09,.14),pa,q,.01,w*.6) for y in(-.32,.32)]
    l=(a-.28)/coj; [caja((-(a-.28)/2+l*(i+.5),-.08,.46),(l-.015,.70,.17),m2,q,.06,w*.8) for i in range(coj)]; return q
def silla(p,c='#e0a13a',w=.014):
    q=vac(p); m=mat(c,ru=.6,amb=.14); caja((0,0,.47),(.46,.46,.06),m,q,.02,w)
    for x in(-.19,.19):
        for y in(-.19,.19): tubo([(x,y,0),(x,y,.46)],.026,m,q,w*.7,n=8)
        tubo([(x,.20,.47),(x,.24,1.0)],.026,m,q,w*.7,n=8)
    [caja((0,.225,z),(.40,.03,.09),m,q,.01,w*.7) for z in(.72,.93)]; return q
def mesa(p,c='#8a5a3c',a=1.2,w=.016):
    q=vac(p); m=mat(c,'#744a30',5,ru=.55,amb=.12,est=(1,8,1)); caja((0,0,.70),(a,.75,.07),m,q,.02,w); [tubo([(x*(a/2-.09),y,0),(x*(a/2-.09),y,.68)],.036,m,q,w*.8,n=8) for x in(-1,1) for y in(-.28,.28)]; return q
def casita(p,c,t,w=.05,al=3.6):
    """frente hacia -Y"""
    q=vac(p); m=mat(c,ru=.8,amb=.14); bl=mat('#fbf6ea',ru=.7,amb=.2); v=mat('#7fb7e0',ru=.15,amb=.28,brillo=.7); caja((0,2.2,al/2),(5,4.4,al),m,q,.04,w)
    obj([(-2.9,-.4,al-.05),(2.9,-.4,al-.05),(2.9,4.8,al-.05),(-2.9,4.8,al-.05),(-2.9,2.2,al+1.9),(2.9,2.2,al+1.9)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(3,2,1,0)],mat(t,ru=.8,amb=.14),q,w,False)
    for x in(-1.55,1.55): caja((x,-.03,al*.62),(1.15,.10,1.25),bl,q,.02,w*.5); caja((x,-.06,al*.62),(.95,.10,1.05),v,q,.01,0); caja((x,-.10,al*.62),(.05,.06,1.05),bl,q,0,0); caja((x,-.10,al*.62),(.95,.06,.05),bl,q,0,0)
    caja((0,-.04,1.0),(1.0,.10,2.0),mat('#5b3a52',ru=.5,amb=.15),q,.02,w*.5); bola((.34,-.12,1.0),.05,mat('#f0c24a',amb=.25),q,0,n=10); return q
def piso(c='#b9b6ae',c2='#a7a39b'):
    obj([(-3.6,-12,0),(3.6,-12,0),(3.6,90,0),(-3.6,90,0)],[(0,1,2,3)],mat(c,c2,.9,ru=.9,amb=.10,bump=.10),liso=False); j=mat('#77736c',amb=.08)
    [caja((0,-9+i*2.4,.003),(7.2,.035,.008),j,None,0) for i in range(36)]; [caja((x,38,.003),(.035,100,.008),j,None,0) for x in(-1.2,1.2)]
    g=mat('#6fae4a','#5a9a3e',.8,ru=.95,amb=.12,bump=.3); [caja((s*23.7,38,-.06),(40,100,.18),g,None,0) for s in(-1,1)]; b=mat('#d6d2c8',amb=.12); [caja((s*3.72,38,.03),(.26,100,.20),b,None,.03,.015) for s in(-1,1)]
def calle(cs=(('#e58a7a','#7a4a52'),('#8cc3dc','#4b6b93'),('#f2d27a','#a4583f'),('#a9d3a2','#56705a'),('#c9a9dc','#5f5384'),('#f0b48a','#7f5240'))):
    for i in range(7):
        for s in(-1,1): a=cs[(i*2+(s>0))%6]; c=casita(vac(None,(s*6.6,4+i*6.6,0),(0,0,-90*s)),*a,al=3.2+.5*((i*3+s)%3))
def arbol(x,y,h=3.4): tubo([(x,y,0),(x,y,h*.5)],[.16,.12],mat('#6b4a34',amb=.1),None,.03,n=10); [bola((x+dx,y+dy,h*.5+dz),r,mat('#5fa045','#4b8a3a',2,ru=.9,amb=.14),None,.03,n=18) for dx,dy,dz,r in((0,0,.9,.95),(.6,.1,.5,.65),(-.55,-.1,.55,.7))]
def farol(x,y,cort=None,w=.02,luz=None):
    m=mat('#2e3446',ru=.4,amb=.1); h=4.2
    if cort: tubo([(x,y,0),(x,y,cort)],.07,m,None,w,n=10,punta=True); o=vac(None,(x,y,cort),(0,0,0)); return o,m,h-cort
    tubo([(x,y,0),(x,y,h)],.07,m,None,w,n=10); bola((x,y,h+.18),.24,luzm(luz or '#fff3cf',2. if luz else .8),None,w,n=18)
def burrito(p,c=(0,0,0),rot=(0,0,0),s=1.,w=.010):
    q=vac(p,c,rot,s); tubo([(0,0,-.13),(0,0,.02),(0,0,.10)],[.062,.066,.060],mat('#f0d3a0','#d9a968',14,ru=.8,amb=.16),q,w,n=18); torre([(-.20,.050,.050),(-.17,.070,.070),(-.02,.074,.074),(-.015,.070,.070)],mat('#d5dbe6',ru=.25,brillo=.9,amb=.18,bump=.3,esc=22),q,w,ex=2)
    for i,(c_) in enumerate(('#6fb24a','#d8432f','#6b3c22','#f3d24a','#6fb24a')): a=tau*i/5; bola((.030*math.cos(a),.030*math.sin(a),.152),.024,mat(c_,amb=.2),q,w*.5,n=10)
    return q
def aspiradora(p,w=.014): q=vac(p); torre([(0,.25,.25),(.02,.27,.27),(.09,.27,.27),(.11,.24,.24)],mat('#3a3f52',ru=.3,brillo=.7,amb=.12),q,w,ex=2); torre([(.108,.13,.13),(.125,.12,.12)],mat('#58d6c4',em=.8),q,0,ex=2); return q
def perro(p,w=.016,s=1.):
    """sentado, mira hacia -Y"""
    q=vac(p,s=s); B=mat('#d99a4e',ru=.75,amb=.14); C_=mat('#fff0d8',ru=.75,amb=.16); N_=mat('#1b1720',ru=.3,amb=.06)
    bola((0,.06,.22),(.15,.17,.22),B,q,w,n=22); bola((0,-.06,.22),(.10,.09,.16),C_,q,0,n=18); [tubo([(k*.07,-.06,.26),(k*.075,-.13,.03)],[.045,.042],B,q,w,n=10) for k in(-1,1)]; [bola((k*.13,.02,.06),(.07,.11,.065),B,q,w,n=14) for k in(-1,1)]; tubo([(0,.20,.10),(.12,.28,.20),(.14,.26,.34)],[.03,.03,.02],B,q,w,n=8)
    K=vac(q,(0,-.05,.52),(0,0,0)); bola((0,0,0),(.155,.145,.15),B,K,w,n=22); bola((0,-.125,-.045),(.075,.07,.055),C_,K,w*.8,n=16); bola((0,-.195,-.02),(.028,.02,.022),N_,K,0,n=10); [bola((k*.15,.02,-.01),(.045,.07,.12),mat('#9a6430',amb=.12),K,w,rot=(0,k*-14,0),n=14) for k in(-1,1)]
    for k in(-1,1): bola((k*.062,-.125,.040),(.042,.030,.048),mat('#fffdf6',amb=.35),K,w*.6,n=14); bola((k*.058,-.152,.038),(.019,.010,.022),N_,K,0,n=10)
    tubo([(-.03,-.17,-.085),(0,-.178,-.105),(.03,-.17,-.085)],.010,N_,K,0,n=6); bola((.012,-.168,-.125),(.026,.014,.035),mat('#ef7d86',amb=.2),K,w*.5,n=10); return q
def trampolin(p,w=.02): q=vac(p); m=mat('#3f6fd0',ru=.5,amb=.15); tubo([(1.0*math.cos(tau*i/40),1.0*math.sin(tau*i/40),.55) for i in range(41)],.075,m,q,w,n=10,sua=False); torre([(.535,.95,.95),(.545,.95,.95)],mat('#22242e',amb=.08),q,0,ex=2); [tubo([(.95*math.cos(a),.95*math.sin(a),.52),(1.0*math.cos(a),1.0*math.sin(a),.03)],.04,mat('#aab3c4',amb=.12),q,w*.6,n=8) for a in(.6,2.5,3.8,5.6)]; return q
def llana(p,s=1.,w=.03):
    """llana de albañil: hoja en el plano xz, mango arriba"""
    q=vac(p,s=s); caja((0,0,0),(1.5,.05,.62),mat('#cdd6e4',ru=.18,brillo=1.,amb=.16,cap=.5),q,.015,w*.7); tubo([(-.35,-.09,.05),(-.35,-.30,.12),(.35,-.30,.12),(.35,-.09,.05)],.045,mat('#5a606e',amb=.1),q,w*.6,n=10,sua=False); return q
def monstruo(p,br,e='furia',w=.045,ll=(0,0,0)):
    """albañil cubierto de 80 años de cemento, unos 4.6 de alto, mira hacia -Y. br: (codo,mano) izq y der; la der lleva la llana"""
    q=vac(p); C1=mat('#8f9097','#74757e',1.6,ru=.95,amb=.10,bump=.9); C2=mat('#a6a7ad','#85868e',2.2,ru=.95,amb=.10,bump=.9); g=np.random.default_rng(3)
    for k in(-1,1): tubo([(k*.55,0,1.25),(k*.62,-.06,.6),(k*.62,0,.22)],[.52,.46,.50],C1,q,w,n=22); bola((k*.64,-.16,.16),(.55,.70,.28),C2,q,w,n=22)
    torre([(.95,.95,.72),(1.5,1.18,.88),(2.3,1.42,1.0),(3.0,1.36,.92),(3.45,.80,.66)],C1,q,w,ex=2.2)
    for i in range(16): a=g.uniform(-1.5,1.5); z=g.uniform(1.2,3.0); r=g.uniform(.14,.34); bola((1.30*math.sin(a),-.90*math.cos(a),z),(r,r*.55,r*1.0),C2 if i%2 else C1,q,w*.7,n=14)
    for i in range(9): x=-1.0+i*.25; tubo([(x,-.72-.12*math.cos(x),1.35),(x,-.74-.12*math.cos(x),1.35-g.uniform(.2,.55))],[.12,.05],C2,q,w*.6,n=10)
    K=vac(q,(0,-.38,3.72)); bola((0,0,0),(.80,.72,.66),C1,K,w,n=34)
    for k in(-1,1):
        bola((k*.30,-.60,.04),(.20,.12,.17) if e=='furia' else (.23,.12,.23),mat('#16141b',amb=0),K,0,n=20); bola((k*.30,-.675,.03),(.095,.06,.095) if e=='furia' else (.12,.07,.12),luzm('#ffe27a',3.2),K,0,n=18)
        a=.13 if e=='furia' else -.06; tubo([(k*.10,-.70,.20-(a if e=='furia' else 0)),(k*.32,-.72,.27),(k*.54,-.60,.30+(a*.4 if e=='furia' else -.06))],[.07,.10,.07],C2,K,w*.7,n=12)
    if e=='furia': P=[(-.34,-.60,-.27),(-.17,-.67,-.22),(0,-.69,-.28),(.17,-.67,-.22),(.34,-.60,-.27)]; tubo(P,[.05,.09,.10,.09,.05],mat('#16141b',amb=0),K,0,n=12)
    else: bola((0,-.66,-.28),(.09,.07,.10),mat('#16141b',amb=0),K,0,n=16)
    Y_=mat('#e7a62e','#9a958c',1.5,ru=.7,amb=.14,bump=.4); torre([(.30,.98,.94,0,-.05),(.36,.98,.94,0,-.05),(.40,.80,.74),(.62,.74,.68),(.86,.44,.42),(.94,.05,.05)],Y_,K,w,ex=2); tubo([(0,-.78,.42),(0,-.66,.74),(0,-.2,.96),(0,.4,.84)],.07,Y_,K,w*.6,n=10)
    for i,k in enumerate((-1,1)): s=(k*1.22,0,2.95); c,m=br[i]; tubo([s,c,m],[.46,.38,.36],C1,q,w,n=20); bola(m,(.46,.42,.42),C2,q,w,n=22); [bola((m[0]+(j-1.5)*.22,m[1]-.34,m[2]-.06),(.14,.16,.20),C2,q,w*.7,n=12) for j in range(4)]; bola((s[0],s[1],s[2]+.05),(.56,.54,.50),C2,q,w,n=22)
    m=br[1][1]; l=vac(q,(m[0],m[1]-.34,m[2]),ll); llana(vac(l,(0,-.64,-.25),(0,0,180)),2.1,w); return q,K
def letrero(p,w=.022,alto=1.25):
    q=vac(p); M_=mat('#7a5236','#64412a',4,ru=.8,amb=.12,est=(1,1,6)); [caja((k*.62,.06,alto*.5+.35),(.11,.10,alto+.75),M_,q,.015,w) for k in(-1,1)]; caja((0,0,alto+.10),(1.62,.07,1.28),mat('#f6c832',ru=.5,amb=.20),q,.05,w); N_=mat('#1a1720',amb=.05)
    texto('DO NOT STEP',(0,-.045,alto+.50),.235,N_,q); caja((0,-.04,alto+.335),(1.36,.012,.025),N_,q,0); texto('WET',(0,-.045,alto+.12),.34,mat('#c62b22',amb=.25),q); texto('CEMENT',(0,-.045,alto-.17),.34,mat('#c62b22',amb=.25),q); texto('1946',(.54,-.045,alto-.44),.13,N_,q); return q
def hiedra(P,sem=1,n=26,p=None,w=.008,s=1.):
    """guía con hojas a lo largo de P"""
    g=np.random.default_rng(sem); Q=np.array(curva3(np.array(P,float),10)); tubo(P,.016*s,mat('#4b6b2c',amb=.12),p,w*.7,n=7); h=[mat(c,ru=.6,amb=.14) for c in('#4f9a3a','#67b34a','#3c7d31')]
    for i in range(n): c=Q[int(g.integers(0,len(Q)))]; r=g.uniform(.055,.095)*s; o=lamina([(0,-r),(r*.75,-r*.15),(r*.9,r*.55),(r*.3,r*.45),(0,r*1.0),(-r*.3,r*.45),(-r*.9,r*.55),(-r*.75,-r*.15)],h[i%3],vac(p,c+g.normal(size=3)*.035*s,(g.uniform(-35,35),g.uniform(-60,60),g.uniform(-40,40))),.010,w)
if q=='A':
    niebla('#cfe6f5',.008,.9); cielo([(0,'#d9efff'),(.3,'#8ecbf5'),(1,'#3b8fe0')],'#dcecff',.75,1.,('#ffffff',.62),2.4,(1,1,2.6)); piso(); calle(); [arbol(s*5.0,10.6+i*13.2) for i in range(3) for s in(-1,1)]; [farol(s*4.1,7.3+i*9) for i in range(4) for s in(-1,1)]
    sofa(vac(None,(-.95,3.1,0),(0,0,10)),'#3f8fc9'); sofa(vac(None,(-.62,-1.35,0),(0,0,9)),'#d9473c',a=1.5); silla(vac(None,(1.75,1.9,0),(0,0,-24)),'#f0b13a'); mesa(vac(None,(2.5,4.3,0),(0,0,-12))); sofa(vac(None,(-2.3,7.4,0),(0,0,25)),'#e7a63a'); silla(vac(None,(.9,6.2,0),(0,0,-15)),'#57b38c'); mesa(vac(None,(-.3,9.4,0)),'#9b6a48',1.6); sofa(vac(None,(1.9,12.5,0),(0,0,-20)),'#8b62c9'); [silla(vac(None,(-2.4+1.2*i,15.5+(i%2)*1.2,0),(0,0,i*23)),c) for i,c in enumerate(('#d9473c','#3f8fc9','#f0b13a','#57b38c','#e78ab0'))]; sofa(vac(None,(-1.6,20,0)),'#57b38c'); sofa(vac(None,(1.7,25,0)),'#d9473c'); 
    # abuelo en el trampolín
    trampolin(vac(None,(2.1,8.6,0))); papa(vac(None,(2.1,8.6,2.35),(0,0,-6)),'feliz',br=(((-.42,-.02,.44),(-.52,-.08,.78)),((.42,-.02,.44),(.52,-.08,.78))),pies=((-.26,-.10,.30),(.26,-.10,.30)),rod=((-.24,-.34,.52),(.24,-.34,.52)),abre=(1,1),w=.018)
    # perro en aspiradora
    a=vac(None,(.80,-.75,0),(0,0,-10)); aspiradora(a,.012); perro(vac(a,(0,0,.115)),.013,1.05)
    # mateo en el aire
    P=vac(None,(.06,.75,1.42),(0,-7,-3)); T,K=persona(P,'feliz',br=(((-.42,-.06,.38),(-.66,-.16,.60)),((.40,-.06,.30),(.62,-.22,.42))),pies=((-.34,-.34,.26),(.30,.18,.10)),rod=((-.28,-.36,.60),(.20,-.20,.46)),abre=(1,0),dedos=((-.5,-.1,.8),(.35,.1,.9)),palma=(None,(0,1,0)),alza=.8,cab=(6,0,-3),mira=(0,-.15),w=.015); burrito(T,(.66,-.08,.55),(-4,12,0),1.25)
    sol(3.6,'#fff0d2',(-.45,.75,-.95),2); area((-2.5,-4,3.),(0,.5,1.8),150,'#fff2e0',2.5); camara((.12,-4.7,1.28),(.06,.6,1.62),27.5)
if q=='B':
    niebla('#f08a5a',.012,.75); cielo([(0,'#ffb765'),(.22,'#f2774f'),(.5,'#8d4a7c'),(1,'#2b2a5c')],'#c79ad0',.55,1.,('#ffcf9a',.55),2.2,(1,1,3)); piso('#a8988f','#948379'); calle(); [farol(s*4.1,12+i*9,luz='#ffd98a') for i in range(3) for s in(-1,1)]; arbol(-5.0,10.6); arbol(5.,17)
    o,m,hh=farol(-2.9,2.6,1.35); r=vac(None,(-2.62,2.45,1.72),(0,-32,0)); tubo([(0,0,0),(0,0,hh)],.07,m,r,.02,n=10); bola((0,0,hh+.18),.24,luzm('#ffe7ae',2.),r,.02,n=18); astillas(26,0,0,mat('#ffd27a',em=1.2),4,(.012,.04),lambda g:V((-2.75+g.normal()*.22,2.4+g.normal()*.15,1.55+g.normal()*.2)))
    monstruo(vac(None,(.60,4.9,0),(0,0,4),1.22),(((-2.0,-.8,2.6),(-1.85,-2.0,2.9)),((2.05,-.3,3.6),(1.35,-.9,5.0))),'furia',ll=(-10,-20,0))
    g=np.random.default_rng(8); hu=mat('#cdb6aa','#b59c92',2,ru=1,amb=.25); [bola((.55+g.uniform(-1.9,1.9),4.0+g.uniform(-.5,.6),.10+g.uniform(0,.16)),g.uniform(.10,.26),hu,None,0,n=14) for _ in range(26)]
    P=vac(None,(-.42,0,.10),(0,3,2)); T,K=persona(P,'grito' if 'grito' in EX else 'panico',br=(((-.44,-.10,.16),(-.50,-.34,.40)),((.40,.06,.14),(.34,-.30,.16))),pies=((-.17,-.20,.34),(.16,.34,.16)),rod=((-.17,-.42,.56),(.15,-.10,.42)),abre=(1,0),dedos=((-.2,-.2,1),(.1,.1,1)),palma=(None,(0,1,0)),alza=1.,cab=(4,0,4),inc=9,mira=(0,0),w=.015); burrito(T,(.375,-.15,.27),(-4,8,0),1.25)
    sol(2.2,'#ffb070',(.55,-.35,-.45),3); area((-2.6,-3.6,2.6),(0,0,1.2),190,'#ffd9b0',2.); area((3.2,1.5,3.2),(0,0,1.3),260,'#ff8a5a',1.6); area((-3,1.6,2.6),(0,0,1.3),200,'#a78bff',1.6); area((0,-1.5,6.5),(.5,5,3.4),420,'#ffc9a0',3.); camara((.02,-4.4,.62),(.20,0,1.98),27.5,roll=-4)
if q=='C':
    niebla('#5a5f9c',.016,.6); cielo([(0,'#e58a6a'),(.16,'#9a5f8f'),(.45,'#3d3f7c'),(1,'#171a3e')],'#8f9ae0',.5,1.,('#7a6fb0',.5),2.2,(1,1,3)); piso('#8f8c95','#7b7883'); calle(); [farol(s*4.1,9+i*9,luz='#ffd98a') for i in range(3) for s in(-1,1)]; arbol(-5,10.6); arbol(5,10.6)
    L=vac(None,(.50,.75,0),(0,0,-4)); letrero(L)
    hiedra([(-.72,-.10,.75),(-.80,-.12,1.2),(-.74,-.12,1.7),(-.40,-.10,2.03),(.1,-.10,2.06)],2,34,L); hiedra([(.86,-.06,.05),(.80,-.10,.5),(.84,-.10,1.2),(.80,-.10,1.8)],5,30,L); hiedra([(.0,-.16,.06),(.35,-.18,.10),(.75,-.14,.06)],7,20,L)
    monstruo(vac(None,(1.05,4.3,0),(0,0,-5)),(((-2.0,-.3,2.1),(-1.9,-.7,1.35)),((1.98,-.3,3.2),(1.42,-.8,4.85))),'duda',ll=(-8,12,0))
    P=vac(None,(-.72,-.45,0),(0,0,8)); T,K=persona(P,'asombro',br=(((-.38,-.14,.12),(-.26,-.38,.30)),((.38,-.12,.10),(.47,-.34,.27))),pies=((-.15,0,0),(.15,-.05,0)),abre=(0,1),dedos=(None,(.8,.3,.35)),palma=(None,(0,-1,0)),alza=.6,cab=(2,0,-8),mira=(.0,0),w=.014)
    hiedra([(-.25,-.45,.48),(-.27,-.47,.32),(-.24,-.48,.05),(-.31,-.48,-.25),(-.26,-.46,-.55)],9,34,T,s=1.)
    sol(.9,'#aebcff',(.5,.7,-.7)); area((-1.6,-3.6,2.6),(0,.3,1.3),170,'#ffe2c0',1.8); area((-3,1.6,2.4),(-.6,0,1.2),170,'#8f8bff',1.5); area((3.,1.8,2.8),(.3,.6,1.4),170,'#ff9a6a',1.5); area((1,-.5,6.5),(1,4,3.2),330,'#b8c0ff',3.); camara((-.10,-4.75,1.20),(.00,0,1.94),30.5)
saca(f'/root/w/o/{q}.png',W,H,n,int(sys.argv[5]) if len(sys.argv)>5 else 1)
