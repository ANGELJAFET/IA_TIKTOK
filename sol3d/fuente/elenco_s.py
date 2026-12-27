"""Liv, su abuela, don Viktor, los ricos, los vecinos, los gatos, el parquímetro y la moneda. Miran a -Y."""
from nieve import *
PA='#f0c19e'
def manop(g,m):
    for q in g.br:
        for o in q[2:4]: o.data.materials[0]=m
def pelo_liv(g):
    """melena rubia corta que sale por debajo del gorro"""
    Pe=g.Pe; superel('Cas',(0,.060,.300),(.372,.318,.300),Pe,g.cab,2.5,f=lambda q:np.array([q[0],q[1] if q[1]>-.18 else -.18+(q[1]+.18)*.2,max(q[2],-.66)]))
    for i,x in enumerate((-.225,-.12,-.01,.10,.21)): tubo('Fle',[(x*.95,-.225,.600),(x*1.02,-.292+.45*x*x,.535),(x*1.06+.012,-.300+.55*x*x,.478-.2*x*x)],[.052,.060,.026],Pe,g.cab,nr=14,nu=12)
    for s in(-1,1): tubo('Pat',[(s*.345,-.09,.46),(s*.382,-.105,.33),(s*.380,-.095,.19),(s*.345,-.085,.105)],[.050,.066,.060,.012],Pe,g.cab,nr=16,nu=12)
def liv():
    m=pinta('AbrL','#c92f63',.85,.10,4,.35); g=Muneco('Liv',PA,'#e2b04c',m,m,'#5a3a2c',1.02,1.,pelo_liv); g.tm=m; capa_(g,'#8e1f45',False,-.175,'#f7ecd2'); gorro_marino(g,'#2a8f96'); esfera('PomL',(0,.10,.785),(.095,.095,.088),mat('PomB','#fff6e4',.98,bump=.9,bumpe=60),g.cab,nu=26,nv=18)
    bu=pinta('BufL','#f7ecd2',.95,.10,9,.6); toro('BufT',(0,.0,.458),.140,.050,bu,g.tor,nu=36,nv=12); manop(g,pinta('MitL','#2a8f96',.95,.10,14,.6))
    for s,t,b in g.pi: t.o.data.materials[0]=pinta('PantL','#3a4468',.9)
    g.cejas(.1,-.1); g.boc(.4); return g
def pelo_abu(g):
    Pe=g.Pe; superel('Cas',(0,.055,.390),(.370,.312,.310),Pe,g.cab,2.5,f=lambda q:np.array([q[0],q[1] if q[1]>-.55 else -.55,max(q[2],-.40)])); esfera('MonA',(0,.13,.76),(.165,.160,.140),Pe,g.cab,nu=28,nv=18); toro('MonL',(0,.12,.675),.105,.026,pinta('LigA','#8a4f8f',.7),g.cab,(R(-12),0,0),nu=26,nv=9)
    for s in(-1,1): tubo('FleA',[(s*.02,-.255,.625),(s*.15,-.262,.585),(s*.27,-.205,.500),(s*.335,-.110,.385)],[.050,.062,.056,.030],Pe,g.cab,nr=18,nu=12)
def abuela():
    ro=pinta('VesA','#5d6fa3',.9,.10,4,.35); g=Muneco('Abuela','#efc3a4','#eef0f4',ro,None,'#8a4f8f',.98,1.14,pelo_abu,pinta('FalA','#46527c',.9,.12,5,.35)); la=mat('Laton','#d9a441',.3,metal=.9)
    for s in(-1,1): toro('Len',(s*.128,-.332,.340),.088,.0095,la,g.cab,(R(90),0,s*R(10)),nu=30,nv=8)
    tubo('LenP',[(-.045,-.345,.350),(0,-.352,.362),(.045,-.345,.350)],.008,la,g.cab,nu=7)
    # chal tejido sobre los hombros
    ch=mat('Chal','#b98ac0',.95,bump=.9,bumpe=26); loft('ChalM',suaviza([(.165,.302,.262,0),(.175,.322,.280,0),(.24,.306,.266,0),(.34,.268,.226,0),(.425,.205,.180,0),(.470,.140,.135,0)],24),ch,g.tor,44,exp=.95)
    for i in range(22): a=tau*(i+.5)/22; tubo('Fl',[(.315*cs(a),.273*sn(a),.175),(.322*cs(a),.280*sn(a),.115)],[.011,.008],ch,g.tor,nr=4,nu=6)
    for s,q in g.cej: q.scale=(1.1,1.2,1.2)
    for s,t,b in g.pi: t.o.data.materials[0]=pinta('MedA','#cfc6d8',.9)
    g.cejas(.2,-.3); g.boc(.3,0,.065); return g
def lentes_sol(g,z=.345):
    neg=mat('LenN','#0c0d12',.08,coat=1); m=mat('AroD','#d9a441',.25,metal=.95)
    for s in(-1,1): q=vac('LS',(s*.128,-.318,z),g.cab); q.rotation_euler[2]=s*R(15); superel('LenV',(0,0,0),(.108,.022,.080),neg,q,2.8,nu=30,nv=16); superel('LenA',(0,.006,0),(.118,.018,.090),m,q,2.8,nu=30,nv=16); tubo('LenB',[(s*.105,.01,.03),(s*.205,.10,.035)],.010,m,q,nu=7)
    tubo('LenQ',[(-.035,-.338,z+.03),(0,-.345,z+.038),(.035,-.338,z+.03)],.012,m,g.cab,nu=8)
def pelo_vik(g):
    pelo_corto(g); m=g.Pe
    [tubo('CopO',P,[.045,.082,.088,.040],m,g.cab,nr=24,nu=16) for P in([(-.235,-.190,.545),(-.13,-.265,.645),(.07,-.262,.700),(.255,-.150,.610)],[(-.26,-.08,.60),(-.12,-.13,.705),(.09,-.12,.735),(.285,-.02,.60)],[(-.26,.06,.60),(-.10,.03,.72),(.10,.03,.73),(.28,.10,.58)])]
    for s in(-1,1): tubo('BigV',[(s*.010,-.332,.232),(s*.085,-.342,.226),(s*.165,-.318,.205),(s*.225,-.285,.245)],[.026,.044,.032,.007],m,g.cab,nu=12)
def viktor():
    P='#b8622c'; ba=pinta('BatV','#f3ecdc',.95,.06,9,.6); g=Muneco('Viktor',P,'#f6f4ee',ba,ba,'#8a5a34',1.42,1.18,pelo_vik); w=g.w; oro=mat('OroV','#e3ab3a',.22,metal=.95); vi=pinta('ViV','#8c2436',.8,.08,6,.35)
    loft('Falda',suaviza([(-.215,.325*w,.300*w,0),(-.185,.335*w,.310*w,0),(-.05,.300*w,.262*w,0),(.10,.262*w,.222*w,0),(.30,.216*w,.182*w,0),(.41,.180*w,.154*w,0)],30),ba,g.tor,44,exp=.92)
    for s in(-1,1): tubo('Sol',[(s*.115,-.020,.462),(s*.135,-.150,.395),(s*.085,-.222*w,.25),(s*.012,-.262*w,.09)],[.034,.044,.044,.028],vi,g.tor,nr=22,nu=12)
    loft('Cin',[(.045,.284*w,.246*w,0),(.052,.292*w,.254*w,0),(.105,.280*w,.242*w,0),(.112,.268*w,.230*w,0)],vi,g.tor,44,exp=.92); esfera('CinN',(0,-.275*w,.078),(.05,.032,.042),vi,g.tor,nu=18,nv=12)
    for s in(-1,1): tubo('CinT',[(s*.02,-.283*w,.06),(s*.05,-.305*w,-.04),(s*.055,-.330*w,-.13)],[.020,.026,.028],vi,g.tor,nr=10,nu=10)
    esfera('Pech',(0,-.130*w,.350),(.100,.052,.110),g.P,g.tor,nu=22,nv=14)
    toro('CadV',(0,-.092,.372),.105,.0105,oro,g.tor,(R(62),0,0),nu=40,nv=8); cil('MedV',(0,-.218*w,.300),.046,.016,oro,g.tor,rot=(R(80),0,0),nu=26)
    lentes_sol(g)
    for s,t,b in g.pi:
        t.o.data.materials[0]=g.P; b.data.materials[0]=g.P
        for yy in(-.045,.030): tubo('San',[(-.092,yy,-.028),(-.070,yy,.040),(0,yy-.004,.080),(.070,yy,.040),(.092,yy,-.028)],[.020]*5,mat('Cuer2','#6a4028',.7),b,nr=16,nu=8,).scale=(1,1,1)
        loft('Sue',[(-.082,.088,.135,0),(-.074,.096,.143,0),(-.050,.096,.143,0),(-.044,.088,.135,0)],mat('Cuer2','#6a4028',.7),b,30)
    for s,q in g.cej: q.scale=(1.3,1.3,1.7); q.location[2]=.50
    g.boc(.5); return g
def cejv(g,a=0,e=0): g.cejas(a+1.1,e)     # las cejas de Viktor van arriba de los lentes
# ---------- ricos y vecinos
def tumbona(c1='#e8564c',c2='#fff3dc',p=None):
    """silla de playa inclinada; el que se acuesta apoya la espalda en el plano. Devuelve (raíz, plano)"""
    g=vac('Tumb',(0,0,0),p); ma=madera('MadE','#c08548'); q=vac('TumP',(0,0,.34),g); q.rotation_euler[0]=R(-52)     # eje z del plano = a lo largo del cuerpo
    n=9
    for i in range(n): bl('TeT',(-.36+.72*(i+.5)/n,.030,.085),(.72/n+.002,.022,.95),pinta('Tela'+(c1 if i%2 else c2),c1 if i%2 else c2,.9),q,.0)
    for s in(-1,1): bl('LaT',(s*.395,.04,.085),(.05,.06,1.05),ma,q,.012); bl('PaT',(s*.44,.36,.30),(.045,.05,.62),ma,g,.012,(R(-30),0,0)); bl('PaT',(s*.44,-.18,.30),(.045,.05,.74),ma,g,.012,(R(34),0,0))
    for z in(-.40,.57): cil('TrT',(0,.04,z),.022,.80,ma,q,rot=(0,R(90),0),nu=12)
    return g,q
def acuesta(g,q,z=-.02,y=None):
    """acuesta al muñeco g en el plano q"""
    y=(-.385 if g.n.startswith('Rica') else -.345) if y is None else y; g.root.parent=q; g.root.location=(0,y,z-.40*g.alto); g.root.rotation_euler=(0,0,0)
    return g
def rico(n='RicoA'):
    m=tela('BanR','rayas2.png',(2.2,1.6)); g=Muneco(n,'#e08a5a','#6b3a22',m,mat('Piel#e08a5a','#e08a5a',.5,sss=.12,bump=.06,bumpe=30),'#e08a5a',1.18,1.22,bigote); lentes_sol(g); 
    for s,t,b in g.pi: t.o.data.materials[0]=g.P; b.data.materials[0]=g.P
    loft('Bas',[(-.112,.262*g.w,.214*g.w,0),(-.10,.280*g.w,.232*g.w,0),(-.03,.280*g.w,.230*g.w,0),(-.015,.262*g.w,.212*g.w,0)],pinta('BasR','#c8553f',.8),g.tor,38,exp=.85); g.boc(.8); return g
def rica(n='RicaB'):
    m=pinta('BatR','#3fa7a0',.9,.08,6,.4); g=Muneco(n,'#d9804e','#f4f1ea',m,None,'#e9c46a',1.14,1.06,None,m); lentes_sol(g); to=pinta('Toal','#fff3f3',.98,.05,14,.9)
    superel('ToaB',(0,.045,.425),(.380,.325,.300),to,g.cab,2.4,f=lambda q:np.array([q[0],q[1] if q[1]>-.70 else -.70,max(q[2],-.10)])); tubo('ToaT',[(.18,-.26,.60),(-.08,-.26,.70),(-.22,-.10,.80),(-.02,.10,.92),(.14,.05,.84)],[.075,.115,.135,.120,.070],to,g.cab,nr=26,nu=16)
    for s in(-1,1): esfera('AreR',(s*.375,-.03,.19),(.028,.028,.036),mat('OroV','#e3ab3a',.22,metal=.95),g.cab,nu=14,nv=9)
    g.boc(.7,0,.06); return g
VE=[(PA,'#7a4a2c','#4d7a5a','#c8553f'),('#e9b48f','#2b1c18','#7a5a9a','#e6e0cf'),('#c98a5e','#1d1412','#c98a34','#3c6ea5'),('#f0c9ab','#b5552a','#3c6ea5','#d8a93c'),('#8a5636','#15100f','#a8443a','#6b8f5a'),('#efc3a4','#d8c9a0','#566a78','#c85a8a')]
def vecino_n(i,x=0,y=0,z=0,rz=0,gorro=True):
    a,b,c,d=VE[i%6]; m=pinta('AbrV%d'%(i%6),c,.9,.10,4,.35); g=Muneco('Vec%d'%i,a,b,m,m,['#4a3527','#3a3038','#5b4636'][i%3],[1.24,1.12,1.32,1.16,1.27,1.06][i%6],[1.05,1.14,1.02,1.,1.12,1.][i%6],[bigote,fleco,pelo_corto,fleco,bigote,pelo_corto][i%6]); g.tm=m; capa_(g,'#2c2a30',False,-.175,'#efe6d2')
    if gorro: gorro_marino(g,d); esfera('PomL',(0,.10,.775),(.085,.085,.08),mat('PomB','#fff6e4',.98,bump=.9,bumpe=60),g.cab,nu=20,nv=14)
    toro('BufT',(0,.0,.458),.140*g.w**.5,.050,pinta('BufV'+d,d,.95,.10,9,.6),g.tor,nu=32,nv=12); manop(g,pinta('MitV'+d,d,.95,.10,14,.6))
    for s,t,b in g.pi: t.o.data.materials[0]=pinta('PanV%d'%(i%3),['#3b3f52','#4a3b3a','#40463f'][i%3],.9)
    g.root.location=(x,y,z); g.root.rotation_euler[2]=R(rz); g.cejas(.2,-.4); g.boc(.05); return g
# ---------- gatos
GA=[('#e8923c','#fff1dc'),('#3b3a44','#f4f1ea'),('#cfc6ba','#ffffff'),('#6b5140','#f1dcc0')]
class Gato:
    def __init__(g,k=0,pose='sentado',e=.62):
        a,b=GA[k%4]; m=pinta('GaM'+a,a,.95,.16,6,.6); w=pinta('GaB'+b,b,.95,.06,6,.6); ro=pinta('GaR','#e88f8a',.5); g.root=vac('Gato'); g.root.scale=(e,)*3; g.cu=vac('GCu',(0,0,0),g.root); g.pose=pose
        if pose=='sentado':
            loft('GCue',suaviza([(.0,.17,.20,.05),(.04,.225,.265,.05),(.16,.225,.255,.05),(.32,.175,.185,.0),(.46,.130,.135,-.04),(.54,.09,.09,-.05)],26),m,g.cu,32); esfera('GPec',(0,-.115,.30),(.105,.085,.17),w,g.cu,(R(-14),0,0),nu=22,nv=14); hc=(0,-.085,.54)
            for s in(-1,1): tubo('GPa',[(s*.085,-.10,.32),(s*.090,-.185,.16),(s*.088,-.205,.045)],[.060,.050,.046],m,g.cu,nr=12,nu=12); esfera('GPi',(s*.088,-.235,.038),(.056,.075,.040),w,g.cu,nu=16,nv=10); esfera('GMu',(s*.175,.055,.10),(.095,.165,.115),m,g.cu,nu=18,nv=12)
            g.cola=Tubo('GCo',m,g.cu,18,12); co=[(.05,.27,.06),(.24,.27,.05),(.36,.08,.05),(.30,-.14,.05)]
        else:
            superel('GCue',(0,.05,.135),(.185,.36,.140),m,g.cu,2.2); hc=(0,-.30,.150)
            for s in(-1,1): tubo('GPa',[(s*.10,-.20,.10),(s*.11,-.36,.050),(s*.11,-.50,.045)],[.058,.050,.044],m,g.cu,nr=12,nu=12); esfera('GPi',(s*.11,-.525,.042),(.052,.060,.040),w,g.cu,nu=16,nv=10); esfera('GMu',(s*.165,.22,.10),(.075,.155,.10),m,g.cu,nu=18,nv=12)
            g.cola=Tubo('GCo',m,g.cu,18,12); co=[(.0,.40,.09),(.12,.54,.05),(.30,.50,.045),(.38,.32,.045)]
        g.co=co; g.colea(0)
        g.cab=vac('GCa',hc,g.cu); superel('GCab',(0,-.02,.115),(.190,.165,.150),m,g.cab,2.25,nu=36,nv=22); esfera('GHo',(0,-.150,.070),(.085,.060,.055),w,g.cab,nu=20,nv=12); esfera('GNa',(0,-.207,.092),(.020,.014,.014),ro,g.cab,nu=12,nv=8)
        for s in(-1,1):
            loft('GOr',[(0,.070,.036,0),(.06,.050,.028,0),(.125,.006,.006,0)],m,g.cab,16,loc=(s*.115,-.01,.225),rot=(R(-6),R(s*16),0)); loft('GOi',[(0,.044,.012,0),(.05,.030,.010,0),(.085,.004,.004,0)],ro,g.cab,12,loc=(s*.117,-.040,.235),rot=(R(-6),R(s*16),0))
            [tubo('GBi',[(s*.05,-.190,.068+.012*q),(s*.20,-.170,.070+.040*q)],[.0035,.0015],mat('Bigo','#ffffff',.6),g.cab,nr=4,nu=5) for q in(-1,0,1)]
        neg=mat('OjoN','#1c1214',.12,coat=1); g.ab=[];g.ce=[]
        for s in(-1,1): o=vac('GOj',(s*.078,-.166,.142),g.cab); o.rotation_euler[2]=s*R(18); esfera('GOb',(0,0,0),(.040,.018,.044),mat('GOv','#c9e07a',.2,coat=.9),o,nu=20,nv=12); esfera('GOp',(0,-.010,0),(.020,.012,.036),neg,o,nu=16,nv=10); esfera('GObr',(-.009,-.019,.014),(.008,.004,.010),mat('Brillo','#ffffff',.3,em=2.5),o,nu=8,nv=6); g.ab+=list(o.children); q=tubo('GCe',[(s*.078-.036,-.178,.136),(s*.078,-.190,.154),(s*.078+.036,-.178,.136)],[.006,.009,.006],neg,g.cab,nr=10,nu=8); g.ce.append(q)
        tubo('GBo',[(-.030,-.200,.062),(-.014,-.208,.052),(0,-.208,.066),(.014,-.208,.052),(.030,-.200,.062)],[.0045]*5,neg,g.cab,nr=16,nu=7); g.ojos(False)
    def ojos(g,abre=True):
        for o in g.ab: o.hide_render=not abre
        for o in g.ce: o.hide_render=abre
    def colea(g,t,k=1.): P=g.co; q=.05*k*sn(t*2.2); g.cola.pon([P[0],P[1],(P[2][0]+q*.4,P[2][1]+q,P[2][2]),(P[3][0]+q,P[3][1]+q*.6,P[3][2]+.03*k*abs(sn(t*1.6)))],[.050,.046,.042,.030])
    def an(g,t,s=0.): g.colea(t+s); k=1+.022*sn(t*2.4+s); g.cu.scale=(k,k,1+.03*sn(t*2.4+s)); g.cab.rotation_euler=(R(3*sn(t*.9+s)),R(4*sn(t*.7+s*2)),0)
    def en(g,x,y,rz=0,z=0): g.root.location=(x,y,z); g.root.rotation_euler[2]=R(rz); return g
# ---------- cosas
def moneda(p=None,r=.085,n='Mon'):
    """moneda con un sol grabado; el eje es Y (la cara mira a -Y)"""
    g=vac(n,(0,0,0),p); o=mat('OroM','#eeb63c',.20,metal=1.); o2=mat('OroM2','#c98a1e',.28,metal=1.); cil('MoC',(0,0,0),r,r*.20,o,g,rot=(R(90),0,0),nu=44,bev=r*.04)
    for s in(-1,1): toro('MoA',(0,s*r*.10,0),r*.88,r*.055,o,g,(R(90),0,0),nu=44,nv=8); esfera('MoS',(0,s*r*.095,0),(r*.34,r*.09,r*.34),o,g,nu=22,nv=12); [poly('MoR',[(-r*.055,r*.44),(r*.055,r*.44),(0,r*.72)],r*.10,o2,g,(0,s*r*.09,0),(0,tau*i/8,0),0) for i in range(8)]
    return g
def cartel_n(p,loc,li,w,h,c='#fff3dc',t='#26365c',rz=0,tam=.16):
    g=vac('CarN',loc,p); g.rotation_euler[2]=R(rz); bl('CaB',(0,0,0),(w,.05,h),pinta('CarF'+c,c,.6,.05,3,.1),g,.02); bl('CaO',(0,.012,0),(w+.07,.05,h+.07),pinta('CarO','#d9992a',.5),g,.03); n=len(li); O=[]
    for i,q in enumerate(li): tx,k=(q if isinstance(q,tuple) else (q,1.)); O.append(texto('CaT',tx,(0,-.030,h/2-(i+.5)*h/n),tam*k,mat('TinC'+t,t,.6),g,.004,font='LilitaOne-Regular.ttf'))
    return g,O
def parq(p=None,li=(('SOL',1.5),('10 MIN',.95),('1 MONEDA',.80)),som=False):
    """parquímetro de sol: poste, caja con ranura y letrero"""
    g=vac('Parq',(0,0,0),p); ro=pinta('ParR','#c8352c' if not som else '#3d5fa8',.35,.06,3,.1); ac=mat('Acero','#aab4bd',.3,metal=.9); neg=mat('Neg','#14161c',.6)
    cil('PqB',(0,0,.03),.20,.06,ac,g); cil('PqP',(0,0,.50),.055,.92,ac,g); bl('PqC',(0,0,1.16),(.34,.24,.46),ro,g,.05); poly('PqD',arco(.34,.17,12),.24,ro,g,(0,0,1.36),b=.03); cil('PqE',(0,-.125,1.36),.105,.03,mat('PqEs','#fff6e0',.3),g,rot=(R(90),0,0),nu=36); toro('PqA',(0,-.14,1.36),.105,.014,ac,g,(R(90),0,0),nu=36,nv=8); g_=vac('Agj',(0,-.150,1.36),g); poly('AgM',[(-.012,-.02),(.012,-.02),(0,.085)],.012,pinta('AgjM','#c8352c',.4),g_,b=0)
    bl('PqR',(0,-.125,1.10),(.15,.02,.15),ac,g,.012); bl('PqS',(0,-.137,1.10),(.020,.012,.105),neg,g,0); bl('PqV',(0,-.122,.99),(.17,.03,.045),neg,g,.006)
    esfera('PqN',(0,0,1.555),(.155,.115,.050),nieve_m(),g,nu=22,nv=10) if not som else None
    cil('PqQ',(0,.05,1.72),.030,.50,ac,g); q,O=cartel_n(g,(0,-.0,2.20),li,.86,.74); esfera('PqM',(0,0,2.585),(.44,.055,.050),nieve_m(),g,nu=26,nv=9) if not som else None; g['z']=1.10; return g,O,g_
def haz(x,y,r=2.6,de=(-19,-17,31),e=1.75e5,c='#ffb551',fu=.05,al=0.,dv=(-15,7,30)):
    """el círculo de sol que baja del espejo: foco lejano, cono visible. Devuelve un objeto con .pon(k) k=0..1 abierto"""
    H=type('Haz',(),{})(); f=V((x,y,al))+V(de)*3; d=(V((x,y,al))-f).length; H.s=spot(f,(x,y,al),e*d*d/1e3,c,math.degrees(2*math.atan(r/d)),.02,.10); H.e=H.s.data.energy; H.r,H.d=r,d
    H.o=rayo(V((x,y,al-.05)),V((x,y,al))+V(dv).normalized()*46,r*.96,r*.90,c,fu,'HazM',40); H.o.data.uv_layers[0]; H.m=H.o.data.materials[0]; H.fu=fu
    H.k=[n for n in H.m.node_tree.nodes if n.type=='MATH' and n.operation=='MULTIPLY'][0]; H.b=area(V((x,y,al+.05)),(x,y,al+4),0,r*1.5,c); H.b.data.energy=0
    def pon(k,luz=1.): H.s.data.energy=H.e*luz*(k>.001); H.s.data.spot_size=2*math.atan(r*max(.001,k)/d); H.k.inputs[1].default_value=fu*luz*k; H.o.scale=(1,1,1)
    H.pon=pon; return H

def gorro_noche(g,c='#7a5a9a',lado=1):
    m=pinta('GorD'+c,c,.95,.1,5,.5); q=vac('GorV',(0,0,0),g.cab); K,J=48,12; v=[]
    for j in range(J):
        for i in range(K): a=tau*i/K; b=.04+1.36*j/(J-1); d=np.array([sn(b)*cs(a),sn(b)*sn(a),cs(b)]); w=d*(np.abs(d)**2.4).sum()**(-1/2.4); v.append((w[0]*.392,w[1]*.350,w[2]*.28))
    malla('Gor',v,[x[::-1] for x in rejilla(K,J)],m,q,None,True,(0,.055,.435),(R(-8),0,0)); toro('GorB',(0,.055,.475),.375,.045,pinta('GorBl','#f5efe2',.95,.08,9,.7),q,(R(-8),0,0),nu=48,nv=12,esc=(1.03,.93,1)); tubo('GorP',[(0,.06,.62),(lado*.10,.08,.84),(lado*.32,.10,.86),(lado*.47,.11,.66),(lado*.485,.11,.55)],[.24,.175,.105,.060,.030],m,q,nr=30,nu=22); esfera('Pom',(lado*.488,.11,.50),(.070,.070,.070),pinta('GorBl','#f5efe2',.95),q,nu=20,nv=14)
