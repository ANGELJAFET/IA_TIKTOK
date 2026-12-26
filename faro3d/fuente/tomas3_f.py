"""La casa por dentro: la canción, la foto, el cuaderno, la carta."""
from motor_f import *
import espejo as ES
AN_=ES.AN_ if hasattr(ES,'AN_') else __import__('antigua')
def marina_c():
    """Marina en camisón"""
    c=pinta('Camison','#9cc7d3',.95,.08,6,.4); g=Muneco('Marina','#c78a60','#2a1a18',c,c,'#f3ead8',1.0,1,pelo_marina,c); concha(g.cab,(.355,-.085,.500),.098,rot=(R(-6),R(24),R(62))); w=pinta('Encaje','#fff6e4',.9,.05,20)
    toro('Cuello',(0,.005,.458),.128,.030,w,g.tor,nu=40,nv=10); toro('Vuelo',(0,0,-.222),.366,.016,w,g.tor,nu=60,nv=8,esc=(1,.89,1))
    for q in(-1,1):
        for x,z in((.165,.262),(.215,.275),(.190,.236)): esfera('Peca',(q*x,-.300+.42*max(0,x-.13),z),(.008,.004,.008),mat('Peca','#9a5a38',.7),g.cab,(0,0,q*R(30)),nu=10,nv=6)
    for s,t in((q[0],q[1]) for q in g.pi): t.o.data.materials[0]=pinta('MediaM','#f3ead8',.95)
    return g
def rizos_atras(a):
    """más rizos en la nuca y la coronilla, para cuando se le ve la cabeza por detrás"""
    r=random.Random(8)
    for z,n,rr in((.455,8,.104),(.560,6,.106),(.645,4,.100)):
        k=max(.05,1-(abs(z-.375)/.33)**2.5)**.4
        for i in range(n): q=R((8 if n>6 else 20)+(164 if n>6 else 140)*i/(n-1)); esfera('Riz',(.372*k*cs(q),.050+.318*k*sn(q),z+r.uniform(-.015,.015)),(rr,rr,rr*.84),a.Pe,a.cab,nu=20,nv=13)
def lampara(p,loc,e=60):
    g=vac('Lampara',loc,p); la=mat('Laton','#d9a441',.3,metal=.9); cil('LaB',(0,0,0),.10,.03,la,g); cil('LaT',(0,0,.24),.085,.03,la,g,r2=.03); esfera('LaL',(0,0,.095),(.032,.032,.070),mat('LlamaC','#ffb445',.5,em=22),g,nu=16,nv=12); v=mat('VidL2','#fff6e0',.03,coat=1); b=v.node_tree.nodes['Principled BSDF'].inputs; b['Transmission Weight'].default_value=1; b['IOR'].default_value=1.05; o=loft('LaV',[(.015,.070,.070,0),(.10,.088,.088,0),(.22,.066,.066,0)],v,g,28,tapa=False); o.visible_shadow=False
    for i in range(4): a=tau*i/4+.4; cil('LaP',(.092*cs(a),.092*sn(a),.12),.006,.23,la,g,nu=6)
    toro('LaA',(0,0,.30),.055,.007,la,g,(R(90),0,0),nu=24,nv=6); return g,punto((0,0,.10),e,'#ffb870',.07,g)
class Emp:   # casa por dentro
    def __init__(s,luz=95,luna=(12,30),camas=True,mesa=(0.,.55),rotar=0.,mesa_=True,mapa=False):
        noche_f(.8,luna,1.6,1.6); g=vac('CasaD'); s.g=g; X,Y0,Y1,H=2.15,-3.4,1.9,2.7; z0,z1,w=.92,1.86,.56; pa=pinta('ParD','#e6dcc2',.95,.10,1.6,.5); zo=AN_.mad('ZocD','#2f6f78','#4c929a',.4); ma=AN_.mad('MadD','#6b4528','#9c6c42',.3)
        def muro(cx,cy,cz,dx,dy,dz,m=pa): return bl('MurD',(cx,cy,cz),(dx,dy,dz),m,g,0)
        [muro(q*(X+w)/2,Y1+.1,H/2,X-w,.2,H) for q in(-1,1)]; muro(0,Y1+.1,z0/2,2*w,.2,z0); muro(0,Y1+.1,(H+z1)/2,2*w,.2,H-z1); [muro(q*(X+.1),(Y0+Y1)/2,H/2,.2,Y1-Y0+.4,H) for q in(-1,1)]
        n=24
        for i in range(n): x=-X+(i+.5)*2*X/n; bl('Zoc',(x,Y1-.02,.40),(2*X/n-.012,.05,.80),zo,g,.006)
        for q in(-1,1): [bl('Zoc',(q*(X-.02),Y1-(i+.5)*.18,.40),(.05,.168,.80),zo,g,.006) for i in range(26)]
        bl('ZocR',(0,Y1-.04,.82),(2*X,.08,.05),ma,g,.008); [bl('ZocR',(q*(X-.04),(Y0+Y1)/2,.82),(.08,Y1-Y0,.05),ma,g,.008) for q in(-1,1)]
        [bl('PisD',(-X+(i+.5)*.27,(Y0+Y1)/2,-.03),(.262,Y1-Y0+.2,.06),AN_.mad('PisD%d'%(i%3),('#7a5234','#83593a','#6f4a2e')[i%3],('#a87a50','#b0835a','#9b6e46')[i%3],.3),g,.004) for i in range(16)]
        bl('TecD',(0,(Y0+Y1)/2,H+.05),(2*X+.4,Y1-Y0+.4,.08),AN_.mad('TecM','#5c3d26','#85603c',.3),g,0); [bl('VigD',(0,Y0+.4+i*.95,H-.07),(2*X,.13,.15),ma,g,.015) for i in range(6)]
        bz=AN_.mad('MarD','#f0e8d4','#fffaf0',.3); [bl('VeD',(q*w,Y1+.02,(z0+z1)/2),(.08,.26,z1-z0-.066),bz,g,.012) for q in(-1,1)]; [bl('VeD',(0,Y1+.02,z),(2*w+.15,.26 if z>1.5 else .34,.07),bz,g,.012) for z in(z0,z1)]; bl('VeD',(0,Y1+.08,(z0+z1)/2),(.045,.05,z1-z0),bz,g,.006); bl('VeD',(0,Y1+.08,(z0+z1)/2+.1),(2*w,.045,.045),bz,g,.006)
        s.w=(z0,z1)
        if camas: s.mia=ES.cama(1.58,.92,'cobm',True,p=g); s.suya=ES.cama(-1.58,.92,'cobs',True,p=g)
        if mesa_:
            q=vac('MesaD',(mesa[0],mesa[1],0),g); s.mesa=q; bl('MeT',(0,0,.70),(1.15,.66,.05),ma,q,.015); [bl('MeP',(a*.50,b*.26,.34),(.06,.06,.68),ma,q,.01) for a in(-1,1) for b in(-1,1)]
        s.lam,s.ll=lampara(g,(0,-.2,0),luz); s.cor=tubo('CorL',[(0,0,.30),(0,0,.9)],.008,mat('Cuerda','#d9b98a',.95),s.lam,nr=4,nu=6); s.lu=luz
        a=area((-1.6,-2.8,2.2),(0,.6,.8),26,1.6,'#ffcf9c'); s.ar=a; al=area((0,2.9,2.4),(0,.6,.8),50,1.,'#9ec0ff')
    def colgada(s,x,y,t,k=1.,z=1.72,l=.92): 
        """la lámpara se mece colgada de la viga"""
        a=k*sn(t*3.1); b=.5*k*sn(t*2.6+1); s.lam.rotation_euler=(R(b),R(a),0); s.lam.location=(x-sn(R(a))*l,y+sn(R(b))*l,z+l*(1-cs(R(a)))); s.fl(t)
    def fl(s,t): s.ll.data.energy=s.lu*(1+.06*sn(t*9)+.04*sn(t*15.3))
def temb(t,k): return tiembla(t,k*.45)
def papel_m(n,img,w,h,p=None,curva=.0,N=18):
    """hoja con dibujo, mira hacia +Z"""
    v=[];uv=[]
    for j in range(N):
        for i in range(N): u,q=i/(N-1),j/(N-1); x,y=(u-.5)*w,(q-.5)*h; v.append((x,y,curva*((2*u-1)**2)+.3*curva*(2*q-1)**4)); uv.append((u,q))
    g=vac('Papel',(0,0,0),p); o=malla('Hoja',v,rejilla(N,N,False),mat('Pap'+img,'#fff',.85,img=T+img+'.png'),g,uv); k=o.modifiers.new('s','SOLIDIFY'); k.thickness=.003; k.offset=-1; return g
# ---------------- 4. la canción
def mesa_tiembla(id_):
    def f(d):
        E=Emp(110,mesa=(0.,.45)); tz=taza((0,0,0),'#2f7f8a',E.mesa); K=Cam(); a=acostada(E); tl=[esfera('Cuch',(0,0,0),1,mat('Lata','#c9ced0',.25,metal=.9),E.mesa,nu=6,nv=4)]; tl[0].hide_render=True
        foto=papel_m('Foto','foto',.30,.272,E.mesa); foto.location=(-.33,.13,.80); foto.rotation_euler=(R(74),0,R(12)); bl('PieF',(-.345,.205,.79),(.03,.06,.13),madera('MadE','#c08548'),E.mesa,.004,(R(-20),0,R(12)))
        def an(t):
            k=1. if id_=='F20' else 1-ss(d*.35,d*.62,t); q=t if id_=='F20' else DU['F20']+t; j=.030*q if id_=='F20' else .030*DU['F20']+.030*min(t,d*.45)-.0; tz.location=(.05+j*1.6+.004*sn(t*43)*k,-.12+j*.9+.004*sn(t*51)*k,.7255+.004*abs(sn(t*37))*k); tz.rotation_euler=(R(1.8*sn(t*41))*k,R(1.6*sn(t*47))*k,R(20+40*j*5)); E.colgada(-.05,.75,t+(0 if id_=='F20' else DU['F20']),7*k+1.2); tararea_c(a,t+q)
            K.va(t/d,*((((-.34,-.62,1.10),(.40,.62,.86),42),((-.24,-.50,1.06),(.42,.62,.86),44)) if id_=='F20' else (((-.66,-1.45,1.30),(.42,.55,.90),35),((-.56,-1.32,1.26),(.46,.55,.90),36))),(.12,.33,.78) if id_=='F20' else V((.12,.33,.78)).lerp(V((1.4,1.0,1.1)),ss(d*.62,d*.85,t)),3.2,t=t); K.o.location=V(K.o.location)+temb(t,.9*k)
        an.ex=.2; return an
    return f
def taza(loc,c,p): g=ES.taza(loc,c,p); g.scale=(1.25,)*3; return g
def acostada(E):
    """Marina acostada: se ve la cabeza en la almohada; la cobija tapa el cuerpo"""
    a=marina_c(); a.root.location=(1.58,.92-.875+.33-.30,1.02); a.root.rotation_euler=(R(-80),0,0)
    for o in a.root.children_recursive:
        q=o
        while q and q is not a.cab and q is not a.root: q=q.parent
        if q is not a.cab and o.type=='MESH': o.hide_render=True
    o=next(c for c in E.mia.children if c.name.startswith('Cobi')); me=o.data; c=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',c); c=c.reshape(-1,3); L=1.75; q=(c[:,1]+L/2)/L; X=c[:,0]; q2=np.clip(q/.71,0,1); c[:,1]=-L/2+.05+q2*(L*.525-.05)*1.03; A=.20+.24*q2**1.3; b=np.exp(-(np.abs(X)/.34)**3.2); lado=np.clip(1-(np.abs(X)-.40)/.10,0,1); c[:,2]+=A*b*lado*np.clip(q2*6,0,1)+.02*np.sin(X*17+c[:,1]*9)*b
    me.vertices.foreach_set('co',c.ravel()); me.update(); a.cob=(o,c.copy(),A*b*lado); y1=float(c[:,1].max()); a.y1=y1
    v=[];K=40
    for j in range(5):
        for i in range(K): u=2*i/(K-1)-1; x=u*.44; z=.60+(.20+.24)*math.exp(-(abs(x)/.34)**3.2)+.030+.018*math.sin(j/4*math.pi); v.append((x,y1-.17+.05*j,z))
    s=malla('Sab',v,rejilla(K,5,False),pinta('SabBl','#fff6e4',.95,.04,3),E.mia); m=s.modifiers.new('s','SOLIDIFY'); m.thickness=.02; al=superel('Almo',(1.58,1.645,.96),(.38,.095,.24),next(o for o in E.mia.children if o.name.startswith('Almo')).data.materials[0],E.g,2.6); al.rotation_euler[0]=R(-7); return a
def tararea_c(a,t):
    a.parp(1.); a.boc(.45,.10+.05*sn(t*5),.036); a.cab.rotation_euler=(R(6),R(3*sn(t*1.1)),R(-46+3*sn(t*.8))); a.cejas(.35,-.45); o,c,b=a.cob; q=c.copy(); q[:,2]+=.012*b/.4*math.sin(t*2.); o.data.vertices.foreach_set('co',q.ravel()); o.data.update()
REG['F20']=mesa_tiembla('F20'); REG['F22']=mesa_tiembla('F22')
@toma('F21')
def _(d):
    E=Emp(110,mesa_=False); a=acostada(E); K=Cam(); area((.1,-.4,2.1),(1.5,1.2,1.0),34,.8,'#ffd6a8')
    def an(t): k=1-ss(1.,3.6,t); E.colgada(.35,.9,t+1,6*k+1.2,1.55,1.1); tararea_c(a,t); K.va(t/d,((-.05,-.55,1.62),(1.40,1.02,1.06),36),((.25,-.10,1.62),(1.44,1.12,1.08),40),(1.45,1.15,1.15),3.4,t=t); K.o.location=V(K.o.location)+temb(t,.8*k)
    an.ex=.25; return an
def en_mesa(E,img,w,h,x,y,rz,cu=.004): g=papel_m('P',img,w,h,E.mesa,cu); g.location=(x,y,.727); g.rotation_euler[2]=R(rz); return g
@toma('F23')
def _(d):
    E=Emp(70,mesa=(0.,.45)); K=Cam(); E.cor.hide_render=True; foto=papel_m('Foto','foto',.40,.363,E.mesa); foto.location=(.02,.02,.835); foto.rotation_euler=(R(76),0,R(-4)); bl('PieF',(.02,.10,.80),(.05,.07,.15),madera('MadE','#c08548'),E.mesa,.004,(R(-20),0,R(-4))); con=concha(E.mesa,(.30,-.06,.765),.07,rot=(R(-70),0,R(20)))
    def an(t): E.lam.location=(-.36,.42,.742); E.fl(t); K.va(t/d,((.30,-1.05,1.20),(.03,.46,.86),42),((.05,-.36,.96),(.02,.46,.85),50),(.02,.45,.85),3.4,t=t)
    an.ex=.25; return an
@toma('F24')
def _(d):
    RL.cielo(5,188,.13,.70,1.,6.,2.6,'#ffb37a',col_nube=('#7a6f9a','#ffc9a0'),halo=1); M_=Mar(0,-14,noche=False,cal=1.,bru='#d9b9a8',col=('#0c2f42','#2a6076','#5fa0a0'),n=420); B=barquito((0,0,0)); M_.hueco(B); m=en_barco(B,.35,-90); [o.data.materials.__setitem__(0,m.Pe) for o in m.cab.children_recursive if o.type=='MESH' and o.data.materials[0].name.startswith('Cano')]; K=Cam(); ne=Neblina((0,8,.2),12,3.2,c='#f0d2c0',alfa=.30,vid=9,alt=1.0,esp=1.6,em=.55)
    def an(t): M_.an(t); M_.flota(B,.3+.10*t,-3.0+1.05*t,t,92); vida(m,t); m.mano(-1,(-.35,-.14,.02)); w=ss(.4,1.,t); m.mano(1,V((.35,-.14,.02)).lerp(V((.56+.04*sn(t*6),-.12,.50)),w),(.9,.1,-.4)); cara(m,(-3,0,4),(0,.2),(.4,-.8),(.2,0,.06)); ne.an(t+5); K.va(t/d,((-.9,-10.6,1.45),(.25,-1.,1.30),78),((-.9,-10.9,1.55),(.35,0,1.30),74),(0,-2.+t,1.2),6,t=t,mano=.006)
    return an
# ---------------- 5. el cuaderno
class Cuaderno:
    """abierto sobre la mesa; las hojas giran sobre el lomo"""
    def __init__(s,p,W=.30,H=.40,n=5):
        g=vac('Cuader',(0,0,0),p); s.g=g; s.W,s.H=W,H; ta=pinta('TapaC','#8a3f33',.6,.15,8,.5); bl('TapC',(0,0,.004),(2*W+.05,H+.03,.008),ta,g,.004); pa=pinta('HojB','#efe4c8',.9,.05,6); s.pa=pa; [bl('BloC',(q*(W/2+.003),0,.0145),(W-.006,H-.01,.013),pa,g,.004) for q in(-1,1)]; s.h=[]; N=s.N=16
        for i in range(n):
            uv=[(a/(N-1),b/(N-1)) for b in range(N) for a in range(N)]; o=malla('Hoj',[(a/(N-1)*W,(b/(N-1)-.5)*(H-.012),0) for b in range(N) for a in range(N)],rejilla(N,N,False),mat('PagM%d'%i,'#fff',.9,img=T+f'pag{i}.png'),g,uv); o2=malla('HojR',[(a/(N-1)*W,(b/(N-1)-.5)*(H-.012),0) for b in range(N) for a in range(N)],[q[::-1] for q in rejilla(N,N,False)],pa,g,uv); s.h.append((o,o2))
        s.gira([0.]*n)
    def gira(s,F):
        n=len(F); N=s.N
        for i,f in enumerate(F):
            z0=.0225+.0009*(n-i); z1=.0225+.0009*i; zz=z0+(z1-z0)*f; P=[(0,zz)]; ds=s.W/(N-1)
            for a in range(1,N): u=a/(N-1); ang=math.pi*min(1,max(0,f*1.55-.55*(1-u)*(1 if f<1 else 0)))if 0<f<1 else math.pi*f; ang=math.pi*(f*f*(3-2*f)) + (math.sin(math.pi*f)*(.9*u-.5)*-1.0); P.append((P[-1][0]+ds*math.cos(ang),P[-1][1]+ds*math.sin(ang)))
            mz=.0225; pts=[(x,max(z,mz+.0006)) for x,z in P]; v=np.array([(pts[a][0],(b/(N-1)-.5)*(s.H-.012),pts[a][1]) for b in range(N) for a in range(N)],np.float32); v2=v.copy(); v2[:,2]-=.0005*(1 if f<.5 else -1)
            for o,q in zip(s.h[i],(v,v2)): o.data.vertices.foreach_set('co',q.ravel()); o.data.update()
def cerrado(p):
    g=vac('Cuader',(0,0,0),p); ta=pinta('TapaC','#8a3f33',.6,.15,8,.5); bl('TapC',(0,-.022,0),(.30,.010,.40),ta,g,.004); bl('TapC',(0,.022,0),(.30,.010,.40),ta,g,.004); bl('Hojs',(.006,0,0),(.282,.036,.385),pinta('HojB','#efe4c8',.9,.05,6),g,.003); tubo('Lomo',[(-.150,0,-.20),(-.150,0,.20)],.027,ta,g,nr=4,nu=12); estrella((.02,-.029,.04),.06,mat('EstO','#f0c24a',.4,metal=.4),g); return g
@toma('F26')
def _(d):
    E=Emp(100,mesa_=False); a=marina_c(); K=Cam(); c=cerrado(a.tor); a.root.location=(-.62,.30,.05); a.root.rotation_euler[2]=R(28); area((.6,-2.2,2.0),(-.6,.3,1.),30,1.,'#ffd6a8'); alm=next(q for q in E.suya.children if q.name.startswith('Almo')); alm.location[0]-=.10; alm.rotation_euler[2]=R(24)
    def an(t): k=ss(.0,1.0,t); E.colgada(.35,.6,t,1.4,1.62,1.02); vida(a,t); z=.02+.16*k; y=-.400-.02*k; c.location=(0,y-.035,z); c.rotation_euler=(R(-22+6*k),0,R(1.5*sn(t*1.4))); [a.mano(s,(s*.195,y-.015,z-.03),(s*.9,.2,-.6)) for s in(-1,1)]; cara(a,(13,0,0),(0,-.8),(.65*ss(.8,1.3,t),-.1),(.0,.30*pul(t,1.1,1.8),.045)); K.va(t/d,((-.05,-1.85,1.32),(-.62,.25,.98),40),((-.15,-1.45,1.28),(-.60,.25,1.00),42),(-.6,-.05,1.0),3.8,t=t,mano=.004)
    an.ex=.2; return an
def cuad(id_):
    def f(d):
        E=Emp(80,mesa=(0.,.45)); E.cor.hide_render=True; C=Cuaderno(E.mesa); C.g.location=(-.02,-.04,.726); C.g.rotation_euler[2]=R(-5); K=Cam(); tubo('Lapiz',[(.40,-.16,.733),(.47,.06,.733)],[.007,.007],pinta('LapA','#e8b64a',.5),E.mesa,nr=4,nu=6); cn=concha(E.mesa,(-.45,-.20,.765),.07,rot=(R(-70),0,R(-30)))
        def an(t):
            E.lam.location=(-.38,.66,.742); E.fl(t); w=d/4.4; F=[0]*5
            if id_=='F28': F=[ss(.12+w*i,.12+w*i+.52,t) for i in range(4)]+[0]
            C.gira(F); q=t/d; K.va(q,((.16,-.40,1.56),(.09,.40,.75),50),((.15,-.30,1.42),(.10,.41,.75),56),(.13,.41,.74),4,lin_=True,t=t) if id_=='F27' else K.va(q,((.15,-.30,1.42),(.10,.41,.75),56),((.14,-.24,1.38),(.09,.41,.75),58),(.13,.41,.74),4,lin_=True,t=t)
        an.ex=.2; return an
    return f
REG['F27']=cuad('F27'); REG['F28']=cuad('F28')
@toma('F29')
def _(d):
    E=Emp(120,mesa_=False,luna=(200,34)); [setattr(c,'hide_render',True) for c in E.g.children if c.name.startswith('VeD') and min(c.dimensions)<.052]; a=marina_c(); a.root.location=(-.08,1.26,.16); a.root.rotation_euler[2]=R(174); tb=AN_.mad('TabE','#dfe3dc','#f6f4ea',.4); [[bl('TabE',(q*(.60+.95),2.02,.09+.19*i),(1.9,.05,.182),tb,E.g,.008) for q in(-1,1)] for i in range(14)]; [bl('TabE',(0,2.02,.09+.19*i),(1.24,.05,.182),tb,E.g,.008) for i in range(14) if .09+.19*i<.78 or .09+.19*i>2.02]; bl('PostV',(-.95,2.06,1.39),(.62,.05,1.06),pinta('PostF','#2f7f8a',.6),E.g,.02); bl('PostV',(.95,2.06,1.39),(.62,.05,1.06),pinta('PostF','#2f7f8a',.6),E.g,.02); K=Cam(); area((.9,4.6,2.6),(0,1.4,1.2),70,1.2,'#a9c8ff')
    def an(t): E.colgada(.62,.55,t,1.6,1.5,1.12); vida(a,t); quieto(a,.36,-.13,.03); k=ss(.2,1.2,t); cara(a,(2-15*k,0,-6+16*sn(t*.8)*k),(.5*sn(t*.8),.9),(.5*k,-.2),(-.1,.18*k,.045)); K.va(t/d,((.55,4.05,1.12),(-.02,1.4,1.36),58),((.30,3.70,1.14),(-.03,1.4,1.37),60),(-.08,1.55,1.25),4,t=t,mano=.004)
    an.ex=.3; return an
class Vaso:
    def __init__(s,p,loc):
        g=vac('Vaso',loc,p); s.g=g; v=mat('VidV','#eefaff',.04,coat=1,alfa=.16); loft('VasV',suaviza([(0,.070,.070,0),(.004,.078,.078,0),(.26,.092,.092,0),(.264,.090,.090,0),(.26,.087,.087,0),(.016,.072,.072,0),(.012,.002,.002,0)],34),v,g,40,tapa=False); a=mat('AguaV','#7fd6ea',.05,coat=1,alfa=.42); s.K=48; s.o=malla('AguV',[(0,0,0)]*(2*s.K+2),[(i,(i+1)%s.K,s.K+(i+1)%s.K,s.K+i) for i in range(s.K)]+[((i+1)%s.K,i,2*s.K) for i in range(s.K)]+[(s.K+i,s.K+(i+1)%s.K,2*s.K+1) for i in range(s.K)],a,g); s.bo=toro('BorA',(0,0,0),.083,.0028,mat('BorAg','#e8fbff',.2,em=.5),g,nu=48,nv=6)
    def an(s,h,ang,az=0):
        v=[]
        for i in range(s.K): a=tau*i/s.K; v.append((.070*cs(a),.070*sn(a),.018))
        for i in range(s.K): a=tau*i/s.K; r=.0835; v.append((r*cs(a),r*sn(a),h+math.tan(R(ang))*r*cs(a-az)))
        v+=[(0,0,.018),(0,0,h)]; s.o.data.vertices.foreach_set('co',np.array(v,np.float32).ravel()); s.o.data.update(); s.bo.location=(0,0,h); s.bo.rotation_euler=(0,-R(ang),0); s.bo.scale=(1/cs(R(ang)),1,1)
@toma('F30')
def _(d):
    E=Emp(105,mesa=(0.,.45)); a=marina_c(); a.root.location=(.12,1.10,.05); a.root.rotation_euler[2]=R(-4); V_=Vaso(E.mesa,(-.02,-.05,.726)); area((-.9,-1.6,1.7),(.05,.9,1.1),16,.8,'#ffd6a8'); K=Cam(); h=palabra('F30','nosotros')
    def an(t): E.colgada(-.55,.75,t,3.5,1.6,1.05); E.lam.rotation_euler=(0,R(7*sn(t*.9)),0); q=9*sn(t*.9+.3); V_.an(.155,q); vida(a,t); quieto(a); k=ss(h,h+.4,t); cara(a,(14,0,2),(-.3,-.75),(.8*k,-.2),(-.1,.35*pul(t,h+.1,h+1.),.045)); K.va(t/d,((-.10,-.98,1.10),(.02,.60,.95),42),((-.08,-.72,1.03),(.01,.60,.93),44),V((-.02,.40,.85)).lerp(V((.1,.85,1.2)),ss(d*.55,d*.7,t)),3.,t=t,roll=-4.5*sn(t*.9))
    an.ex=.2; return an
@toma('F31')
def _(d):
    E=Emp(100,camas=False,mesa_=False); X=-2.12; m=papel_m('Mapa','mapa',1.70,1.105); m.rotation_euler=(R(90),0,R(90)); m.location=(X+.012,-.9,1.52); ma=AN_.mad('MadD','#6b4528','#9c6c42',.3); [bl('MarM',(X+.015,-.9+q*.875,1.52),(.035,.05,1.099),ma,None,.006) for q in(-1,1)]; [bl('MarM',(X+.015,-.9,1.52+q*.575),(.035,1.80,.05),ma,None,.006) for q in(-1,1)]
    r=random.Random(12); ro=mat('AlfR','#d8362f',.25,coat=.7); P=[]; y,z=.45,.28
    for i in range(12): P.append(V((X+.045,-.9+y,1.52+z))); y-=r.uniform(.045,.13); z=max(-.36,min(.36,z+r.uniform(-.21,.17)))
    for i,p in enumerate(P): esfera('Alf',p,.020,ro,None,nu=16,nv=12); cil('AlfP',p-V((.018,0,0)),.004,.04,mat('Lata','#c9ced0',.35,metal=.8),None,rot=(0,R(90),0),nu=6)
    for a_,b_ in zip(P,P[1:]): tubo('HilM',[a_-V((.012,0,0)),b_-V((.012,0,0))],.0035,pinta('HiloR','#c94a40',.8),None,nr=3,nu=5)
    a=marina_c(); rizos_atras(a); a.root.location=(-1.02,-.42,.05); a.root.rotation_euler[2]=R(-78); K=Cam(); area((.4,-2.4,2.2),(-2.0,-.9,1.5),40,1.,'#ffd6a8')
    def an(t): E.colgada(-.95,-1.75,t,1.6,1.55,1.1); vida(a,t); quieto(a); cara(a,(-10,0,16-10*ss(1,3,t)),(-.2,.5),(.2,-.6),(-.35,0,.05)); K.va(t/d,((-1.18,-1.10,1.55),(-2.1,-.95,1.55),34),((1.05,-1.75,1.52),(-2.1,-.72,1.32),38),V((-2.1,-.9,1.5)),4.2,t=t)
    an.ex=.2; return an
# ---------------- 6. la carta
@toma('F33')
def _(d):
    E=Emp(80,mesa=(0.,.45)); E.cor.hide_render=True; K=Cam(); from tomas2_f import botella; b=botella(); b.parent=E.mesa; b.location=(.42,.17,.80); b.rotation_euler=(R(90),0,R(62)); [setattr(c,'hide_render',True) for c in b.children if c.name.startswith(('PapR','PapC','Corch'))]; en_mesa(E,'carta_ch',.46,.2875,.12,-.10,-6,.012); en_mesa(E,'foto',.27,.245,-.27,-.06,8,.004)
    def an(t): E.lam.location=(-.38,.72,.742); E.fl(t); K.va(t/d,((-.20,-.40,1.42),(-.24,.38,.74),58),((.10,-.34,1.46),(.06,.36,.74),52),(0,.36,.74),4.5,t=t)
    an.ex=.2; return an
@toma('F34')
def _(d):
    noche_f(.05,(0,40),.0,0.); lib.S.world.node_tree.nodes; bl('Fon',(0,0,-.03),(6,4,.04),AN_.mad('MadD','#6b4528','#9c6c42',.3),None,0); p=papel_m('Carta','carta',1.92,1.2,None,.02,30); K=Cam(); l=punto((-1.05,.95,1.1),60,'#ffc890',.10); area((.8,-1.2,2.4),(0,0,0),34,1.4,'#ffe6c4')
    def an(t): l.data.energy=60*(1+.07*sn(t*9)+.05*sn(t*14.7)); K.va(t/d,((-.05,-.22,1.62),(-.05,.03,0),42),((-.08,-.18,1.42),(-.08,.03,0),42),(0,0,0),6,lin_=True,t=t)
    return an
