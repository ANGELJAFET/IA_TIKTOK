"""Luz, su papá, los vecinos en pijama y la vaca. Miran a -Y."""
from lago import *
import espejo as ES
def pelo_luz(g):
    Pe=g.Pe; superel('Cas',(0,.050,.380),(.374,.318,.330),Pe,g.cab,2.5,f=lambda q:np.array([q[0],q[1] if q[1]>-.25 else -.25+(q[1]+.25)*.25*(1 if q[2]<.45 else 1),max(q[2],-.55)]))
    for i,x in enumerate((-.265,-.16,-.055,.055,.16,.265)): tubo('Fle',[(x*.62,-.04,.705),(x*.92,-.215,.640),(x*1.04,-.292+.55*x*x,.535),(x*1.05,-.298+.60*x*x,.468-.25*x*x)],[.045,.066,.066,.030],Pe,g.cab,nr=18,nu=14)
    for s in(-1,1): tubo('Pat',[(s*.335,-.10,.50),(s*.372,-.135,.36),(s*.372,-.125,.20),(s*.355,-.115,.12)],[.045,.050,.038,.008],Pe,g.cab,nr=14,nu=12)
    g.colaL=Tubo('Cola',Pe,g.cab,30,20); g.colaL.pon([(0,.20,.66),(0,.40,.76),(0,.56,.60),(.02,.60,.32),(.05,.55,.04),(.03,.50,-.10)],[.075,.105,.135,.130,.090,.012]); toro('Liga',(0,.265,.700),.104,.034,pinta('LigaR','#ffce3a',.6),g.cab,(R(-63),0,0),nu=28,nv=12)
def luz(n='Luz',farol=False):
    ro=pinta('CamL','#f0604a',.85,.10,4,.35); g=Muneco(n,'#b87848','#1d1210',ro,ro,'#f2b51d',1.02,1.,pelo_luz); je=pinta('Jean','#3d6fa8',.9,.16,4,.5)
    loft('Pant',[(-.150,.262,.216,0),(-.115,.275,.226,0),(-.02,.272,.224,0),(.02,.262,.216,0),(.03,.24,.20,0)],je,g.tor,36,exp=.85); loft('Bast',[(.012,.262,.218,0),(.020,.278,.232,0),(.045,.276,.230,0),(.055,.255,.21,0)],ro,g.tor,36,exp=.85)
    for s,t,b in g.pi: t.o.data.materials[0]=g.P; toro('BoL',(0,.10,.92),.86,.17,pinta('BoLa','#d9992a',.5),b,esc=(1.05,.72,1.6),nu=26,nv=10)
    ry=[(-.012,.115),(.052,.115),(.018,.022),(.062,.022),(-.040,-.120),(-.006,-.020),(-.052,-.020)]; poly('RayC',ry,.016,pinta('RayA','#ffd54a',.6),g.tor,(0,-.222,.205),(R(10),0,0),.004); toro('CueL',(0,.0,.448),.120,.026,pinta('CueB','#fff1dc',.8),g.tor,nu=32,nv=10)
    pe=mat('Peca','#8d5230',.7); [esfera('Pec',(s*(.155+dx),-.291+.28*dx,.268+dz),(.0085,.004,.0085),pe,g.cab,nu=8,nv=5) for s in(-1,1) for dx,dz in((0,0),(.035,.012),(.018,-.022))]
    g.cejas(.2,-.4); g.boc(.3); return g
def gorro_dormir(g,c='#5a8fb5',lado=1):
    m=tela('GorD'+c,'rayas2.png',(2,2)) if c=='r' else pinta('GorD'+c,c,.95,.1,5,.5); q=vac('GorV',(0,0,0),g.cab); K,J=48,12; v=[]
    for j in range(J):
        for i in range(K): a=tau*i/K; b=.04+1.36*j/(J-1); d=np.array([sn(b)*cs(a),sn(b)*sn(a),cs(b)]); w=d*(np.abs(d)**2.4).sum()**(-1/2.4); v.append((w[0]*.392,w[1]*.350,w[2]*.28))
    malla('Gor',v,[x[::-1] for x in rejilla(K,J)],m,q,None,True,(0,.055,.435),(R(-8),0,0)); toro('GorB',(0,.055,.475),.375,.045,pinta('GorBl','#f5efe2',.95,.08,9,.7),q,(R(-8),0,0),nu=48,nv=12,esc=(1.03,.93,1))
    tubo('GorP',[(0,.06,.62),(lado*.10,.08,.84),(lado*.32,.10,.86),(lado*.47,.11,.66),(lado*.485,.11,.55)],[.24,.175,.105,.060,.030],m,q,nr=30,nu=22); esfera('Pom',(lado*.488,.11,.50),(.070,.070,.070),pinta('GorBl','#f5efe2',.95),q,nu=20,nv=14)
def pijama(g,c,c2=None):
    """botones, cuello y bastas de pijama"""
    m=pinta('Vivo'+(c2 or '#fff3dc'),c2 or '#fff3dc',.8); w=g.w
    [esfera('Bt',(0,-(y*w)-.006,z),(.020,.010,.020),m,g.tor,nu=12,nv=8) for z,y in((-.02,.219),(.10,.205),(.21,.186),(.32,.166))]; toro('CuP',(0,.0,.450),.128*w**.5,.030,m,g.tor,nu=32,nv=10)
def papa(n='Papa'):
    P=mat('Piel#a5683c','#a5683c',.5,sss=.12,bump=.06,bumpe=30); g=Muneco(n,'#a5683c','#1d1210',pinta('Franel','#f2ecdd',.9,.06,4,.4),P,'#7a4a2c',1.42,1.04,bigote,None,None,None,.95); pa=tela('PijP','rayas2.png',(2.2,1.6))
    loft('Pant',[(-.115,.258,.210,0),(-.06,.285,.232,0),(.05,.272,.226,0),(.07,.25,.21,0)],pa,g.tor,36,uvk=(5,4),exp=.85)
    for s,t,b in g.pi: t.o.data.materials[0]=pa
    g.cejas(.2,.2); g.boc(.2); return g
def chela(n='Chela'):
    """doña Chela: rulos y mascarilla de aguacate"""
    g=Muneco(n,'#c98b62','#6b4a44',pinta('BataC','#e88fa8',.9,.10,4,.4),None,'#f3c9d6',1.24,1.42,rulos,tela('Bata2','flores.png',(1.2,1.2))); ve=mat('Aguac','#9cc46a',.55,sss=.1,bump=.35,bumpe=14)
    for o in g.cab.children:
        if o.name.startswith('Cab'): o.data.materials[0]=ve
    for s in(-1,1): q=esfera('Aro',(s*.125,-.262,.345),(.098,.040,.112),g.P,g.cab,(0,0,s*R(14)),nu=28,nv=18)
    esfera('Aro',(0,-.268,.185),(.105,.035,.055),g.P,g.cab,nu=26,nv=16)
    for o in g.cab.children:
        if o.name.startswith('Rub'): o.hide_render=True
    toro('CuB',(0,.0,.452),.150,.050,pinta('Peluc','#fff1f3',.95,.08,9,.7),g.tor,nu=36,nv=12); return g
def vecino_p(i,x,y,z,rz=0,gorro=True):
    a,b,c=[('#8a5636','#1d1412','#7fb3c8'),('#c98a5e','#3a221a','#9fc08a'),('#6f4329','#15100f','#e7b45a'),('#d9a27a','#5a3620','#b79ad0'),('#a86d47','#241815','#e59a86'),('#b97a52','#2b1c18','#8fc7bd')][i%6]; rop=tela('PijR%d'%(i%2),['rayas2.png','puntos.png'][i%2],(2,2)) if i%3==0 else pinta('Pij'+c,c,.9,.10,4,.4)
    g=Muneco('Vec%d'%i,a,b,rop,None,['#7a3f2e','#3b5a7a','#5b4636'][i%3],[1.22,1.12,1.32,1.16,1.26,1.08][i%6],[1.0,1.15,1.05,.98,1.18,1.0][i%6],[pelo_corto,fleco,bigote,cola,bigote,mono][i%6]); pijama(g,c)
    if gorro and i%6!=5: gorro_dormir(g,['#4d7fa8','#c8553f','#d8a93c','#6b8f5a','#8a6bb0'][i%5],1 if i%2 else -1)
    g.root.location=(x,y,z); g.root.rotation_euler[2]=R(rz); return g
def pon(g,x,y,z,rz=0,cab=None,oj=None,cej=None,bo=None,p=None):
    if p: g.root.parent=p
    g.root.location=(x,y,z); g.root.rotation_euler[2]=R(rz)
    if cab: g.cab.rotation_euler=tuple(R(q) for q in cab)
    if oj: g.mira(*oj)
    if cej: g.cejas(*cej)
    if bo: g.boc(*bo)
    return g
# ---------- la vaca
def vaca_m():
    def f(): g=Gm('Vaca'); ob=g.nd('ShaderNodeTexCoord').outputs['Object']; n=g.ru(ob,1.15,3,.5,.5); c=g.mz(g.rg(n,.505,.525),'#f7f1e6','#3a2a26'); return g.fin(c,.75,g.bu(g.ru(ob,30,4),.2,.006)).m
    return wm('Vaca',f)
class Vaca:
    def __init__(g,sentada=False,sombrero_=False,cencerro=True):
        lib.GENTE.append(g) if False else None; m=vaca_m(); bla=pinta('VacB','#f7f1e6',.75,.05); ro=pinta('VacR','#eba79c',.45,.10,3,.2); cu=pinta('VacC','#e8d6ae',.4,.15,5); osc=pinta('VacO','#3a2a26',.7,.1); g.sen=sentada
        g.root=vac('Vaca'); g.cu=vac('VCu',(0,0,.80),g.root)
        if sentada: superel('VCue',(0,0,.0),(.40,.36,.56),m,g.cu,2.3,f=lambda q:np.array([q[0]*(1-.24*max(0,q[2])),q[1]*(1-.22*max(0,q[2])),q[2]])); esfera('VPan',(0,-.20,-.16),(.27,.20,.30),bla,g.cu); hc=(0,-.10,.62)
        else: superel('VCue',(0,.35,0),(.40,.78,.40),m,g.cu,2.4,f=lambda q:np.array([q[0],q[1],q[2]*(1+.06*q[1])])); tubo('VCuel',[(0,-.20,.05),(0,-.50,.26),(0,-.62,.40)],[.30,.25,.21],m,g.cu,nr=16,nu=24); hc=(0,-.66,.48)
        g.cab=vac('VCa',hc,g.cu); superel('VCab',(0,-.02,.20),(.275,.25,.29),m,g.cab,2.4); superel('VHo',(0,-.24,.06),(.215,.17,.145),ro,g.cab,2.4)
        for s in(-1,1): esfera('VNa',(s*.085,-.405,.10),(.030,.016,.040),pinta('VacN','#8d4a45',.6),g.cab,nu=16,nv=10); tubo('VCn',[(s*.17,.02,.42),(s*.30,.02,.52),(s*.31,.0,.66)],[.050,.042,.006],cu,g.cab,nu=12); q=vac('VOr',(s*.26,.03,.30),g.cab); q.rotation_euler=(0,R(s*14),R(-s*12)); superel('VOe',(s*.15,0,0),(.17,.045,.085),osc if s>0 else bla,q,2.1); superel('VOi',(s*.15,-.034,-.004),(.125,.020,.055),ro,q,2.1)
        [esfera('VFl',(x,-.16+.03*abs(x)*8,z),(.075,.075,.085),osc,g.cab,nu=16,nv=10) for x,z in(((-.075,.415),(.075,.415),(0,.40)) if sombrero_ else ((-.07,.485),(.06,.50),(0,.455)))]
        neg=mat('OjoN','#1c1214',.12,coat=1); g.ojos=[]
        for s in(-1,1): o=vac('VOj',(s*.115,-.232,.285),g.cab); o.rotation_euler=(R(-4),0,s*R(15)); esfera('Ob',(0,0,0),(.066,.030,.078),mat('Escl','#fffaf2',.25,coat=.8),o); pu=vac('Pu',(0,-.014,0),o); esfera('On',(0,0,-.004),(.046,.021,.056),neg,pu); esfera('Br',(-.014,-.020,.022),(.014,.007,.017),mat('Brillo','#ffffff',.3,em=2.5),pu,nu=12,nv=8); g.ojos.append((s,o,pu)); superel('VPa',(0,-.010,.048),(.074,.040,.046),bla if s<0 else osc,o,2.2)   # párpado a media asta
        g.boca=Tubo('VBo',mat('VBoL','#8d4a45',.5),g.cab,16,8); g.boca.pon([(-.10,-.372,.012),(-.05,-.398,-.010),(0,-.404,-.016),(.05,-.398,-.010),(.10,-.372,.012)],[.004,.008,.009,.008,.004])
        if cencerro: g.cen=vac('Cen',(0,-.30,-.02) if sentada else (0,-.58,.10),g.cu)
        g.pt=[]
        if sentada:
            for s in(-1,1): t=Tubo('VBr',m,g.cu,16,16); h=loft('VPe',[(0,.080,.080,0),(.02,.090,.090,0),(.10,.082,.082,0),(.12,.07,.07,0)],osc,g.cu,20); g.pt.append((s,t,h)); g.mano(s,(s*.42,-.18,-.02)); tubo('VPi',[(s*.20,-.10,-.42),(s*.25,-.42,-.40),(s*.26,-.52,-.60)],[.15,.125,.095],m,g.cu,nr=16,nu=16); loft('VPz',[(0,.088,.10,0),(.03,.10,.115,0),(.13,.092,.10,0),(.15,.07,.08,0)],osc,g.cu,20,loc=(s*.26,-.535,-.735))
        else:
            for s in(-1,1):
                for y in(-.18,.86): tubo('VPi',[(s*.24,y,-.15),(s*.25,y-.02,-.50),(s*.25,y,-.78)],[.14,.10,.085],m,g.cu,nr=12,nu=14); cil('VPz',(s*.25,y,-.74),.095,.12,osc,g.cu)
            tubo('VCo',[(0,1.10,.22),(.05,1.28,.12),(.09,1.30,-.20)],[.04,.030,.022],bla,g.cu,nu=10); esfera('VCp',(.09,1.30,-.28),(.06,.06,.11),osc,g.cu)
        if sombrero_: q=vac('Somb',(0,.05,.505),g.cab); q.rotation_euler=(R(-6),R(4),0); q.scale=(.385,.385,.46); mm=pinta('Junco2','#e9cd8c',.9,.16,16,.6); loft('Ala',suaviza([(-.02,.60,.56,0),(-.005,.61,.57,0),(.0,.50,.46,0),(.0,.37,.34,0),(.03,.335,.31,0),(.17,.30,.27,0),(.25,.24,.2,0),(.265,.12,.1,0),(.25,.02,.02,0)],40),mm,q,48); loft('Cinta',[(.025,.345,.32,0),(.03,.35,.325,0),(.08,.335,.31,0),(.085,.33,.305,0)],pinta('CintaS','#a8443a',.8),q,40,tapa=False)
    def mano(g,s,p,codo=None):
        a=V((s*.30,-.04,.28)); p=V(p); d=p-a; n=V(codo or (s*.6,.1,-.7)); n=(n-d*(n.dot(d)/max(1e-6,d.length_squared))).normalized(); m=(a+p)/2+n*max(0,.60**2-d.length_squared)**.5*.45; _,t,h=[q for q in g.pt if q[0]==s][0]; t.pon([a-V((s*.10,0,0)),a+(m-a)*.5+n*.02,m,p-(p-m)*.35,p],[.115,.105,.092,.082,.078]); f=(p-m).normalized(); h.location=p-f*.02; h.rotation_euler=f.to_track_quat('Z','Y').to_euler()
    def mira(g,x,z): 
        for s,o,pu in g.ojos: pu.location=(x*.016,-.014,z*.016)
