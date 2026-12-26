"""La isla por fuera, el mar, los barcos, las piedras y el muelle."""
from motor_f import *
from tomas1_f import de_dia
import bmesh
def rel(x,y,h): return (x,y,max(0,Z(x,y))+h)
def barco_solo(e=1.,luz=True):
    """el barquito de la mamá, con una lamparita en la proa"""
    B=barquito((0,0,0),0,e=e); return B
def lamp_proa(B,e=30):
    ma=madera('MadF','#8a5a38'); la=mat('Laton','#d9a441',.3,metal=.9); cil('PaL',(1.52,0,.86),.022,.62,ma,B,nu=10); fa=vac('Farol',(1.52,0,1.27),B); cil('b',(0,0,-.09),.060,.03,la,fa); cil('t',(0,0,.06),.060,.03,la,fa,r2=.03); esfera('lz',(0,0,-.015),(.045,.045,.06),mat('Llama','#ffb445',.5,em=14),fa); punto((0,0,-.01),e,'#ffa040',.06,fa); return fa
# ---------------- 1. gancho
@toma('F03')
def _(d):
    noche_f(.6,(64,24),1.0,hor='#24506a'); I=Isla(True,3.2,dien=False,flo=False,haz_=(-26,-70,2),cx=-10,cy=-60,n=420); ha=Halo(TOP+V((0,0,1.3)),6.5,2.6); lz=punto(TOP+V((0,-3.2,1.3)),9000,'#5fe8d4',1.); B=barco_grande((0,0,0),0,4.); K=Cam()
    def an(t):
        k=1-ss(.85,1.55,t); I.luz.an(1-k,t); I.haz.an(k*1.6); ha.an(k); lz.data.energy=9000*k; I.mar.an(t); I.mar.flota(B,52-1.6*t,62+.5*t,t,170,4.); K.va(t/d,((-6,-88,3.4),(14,0,9.2),40),((-4,-86,3.2),(15,0,9.0),41),(8,0,8),9,t=t,mano=.02)
    return an
@toma('F05')
def _(d):
    noche_f(.6,(14,13),1.1,hor='#24506a'); I=Isla(True,.0,dien=False,flo=False,cx=-10,cy=-70,n=420); K=Cam()
    def an(t): I.luz.an(1.,t); I.mar.an(t+5); K.va(t/d,((-34,-104,2.6),(-8,0,13),34),((-31,-104,3.6),(-8,0,14),34),(5,0,8),9,lin_=True)
    return an
# ---------------- 2. la isla, de día
@toma('F06')
def _(d):
    de_dia(3.,38); I=Isla(False,.5,cx=8,cy=-20,n=460); K=Cam(); n=Neblina(V((PO[0],PO[1],Z(*PO)+.9)),12,1.)
    def an(t): I.mar.an(t); n.an(t+3); K.va(t/d,((21,-44,8.2),(3.8,0,4.4),39),((13,-41,10.2),(2.9,0,4.7),40),(4,0,3),12,lin_=True,t=t)
    return an
def tablon(n,a,b):
    g=G(n); P=g.nd('ShaderNodeTexCoord').outputs['Object']; z=g.eje(P,2); f=g.ru(g.esc(P,(1.2,3,9)),3.,7,.65); k=g.ma('FRACT',g.ma('MULTIPLY',z,7.)); ra=g.rg(k,.0,.10,0,1); q=g.ru(P,2.2,7,.7); c=g.mz(g.rg(f,.3,.7),a,b); c=g.mz(g.rg(q,.55,.66),c,'#cfc3ac'); c=g.mz(g.rg(z,.15,-.25,0,.8),c,'#4f6a4a'); g.fin(g.mz(ra,'#2a2019',c),.9,g.bu(g.ma('ADD',ra,g.ma('MULTIPLY',f,.5)),.7,.04)); return g.m
def medio_barco(loc,rot,lado,e=2.1):
    """media barca vieja, partida en picos"""
    g=vac('Barco',loc); g.rotation_euler=rot; g.scale=(e,)*3; q=barquito((0,0,0)); bpy.context.view_layer.update(); gr=tablon('MadVieja','#6b5a46','#a08a6c'); ro=tablon('CascoViejo','#8a3f33','#b98474'); r=random.Random(3)
    for o in [c for c in q.children_recursive if c.type=='MESH']:
        me=o.data; b=bmesh.new(); b.from_mesh(me); b.transform(o.matrix_world); geo=list(b.verts)+list(b.edges)+list(b.faces); bmesh.ops.bisect_plane(b,geom=geo,plane_co=(.12*lado,0,0),plane_no=(lado*1.,.0,.28*lado),clear_inner=True)
        for v in b.verts:
            if abs(v.co.x*lado+.28*lado*v.co.z*lado-.12)<.03: v.co.x+=.16*sn(v.co.z*21+v.co.y*17)+.06*sn(v.co.y*41)
        if not b.verts: b.free(); D.objects.remove(o); continue
        b.to_mesh(me); b.free(); me.materials.clear(); me.materials.append(ro if o.name.startswith('Casco') and not o.name.startswith('CascoD') else gr); o.parent=g; o.matrix_world=Matrix(); o.matrix_parent_inverse=Matrix(); o.location=(0,0,0); o.rotation_euler=(0,0,0); o.scale=(1,1,1)
    D.objects.remove(q)
    if lado<0: cil('MasR',(-.35,.05,.62),.045,1.5,gr,g,rot=(R(14),R(-22),0),nu=12)
    for i in range(5): tubo('Cua',[(lado*(.35+.27*i),s_*.60*(1-.10*i),.30) if j==0 else (lado*(.33+.27*i),s_*.66*(1-.10*i),.62+r.uniform(-.1,.1)) for j in(0,1) for s_ in((-1)**i,)],[.03,.018],gr,g,nr=5,nu=6)
    return g
def rocas(P,sem=2):
    r=random.Random(sem); m=RL.simple('RocaC','#3d444a','#7d8583',1.6,.85,None,.9,.12).m
    for x,y,e in P:
        o=superel('Roca',(x,y,max(Z(x,y),-.6)+.10*e),(e*r.uniform(.8,1.1),e*r.uniform(.7,1.),e*r.uniform(.55,.8)),m,None,2.3,(R(r.uniform(-20,20)),R(r.uniform(-20,20)),r.uniform(0,6)),f=lambda q:q*(1+.12*math.sin(q[0]*5+q[1]*3)+.09*math.sin(q[2]*7+q[1]*4)))
@toma('F07')
def _(d):
    de_dia(7.,34,.62); I=Isla(False,.5,cx=-14,cy=-11,n=420,muel=False); K=Cam(); medio_barco((-15.3,-7.6,.55),(R(22),R(-24),R(-22)),1); medio_barco((-17.3,-6.9,.45),(R(-14),R(12),R(24)),-1); rocas([(-14.0,-8.9,.62),(-14.7,-7.3,.8),(-17.0,-8.9,.55),(-18.9,-7.3,.75),(-15.9,-4.9,.7),(-13.4,-7.4,.45),(-17.0,-7.0,.40)])
    def an(t): I.mar.an(t); K.va(t/d,((-17.6,-16.2,1.5),(-16.0,-6.6,1.2),38),((-16.2,-15.6,1.8),(-15.9,-6.6,1.2),39),(-16.4,-7,.8),5,lin_=True,t=t,mano=.008)
    return an
def ropa(x,y,z,w,h,m,rz=0):
    v=[];K,J=22,18
    for j in range(J):
        for i in range(K): u=i/(K-1); q=j/(J-1); v.append(((u-.5)*w,.035*sn(u*13)*(.25+q),-h*q))
    g=vac('Ropa',(x,y,z)); g.rotation_euler[2]=R(rz); o=malla('Tela',v,rejilla(K,J,False),m,g,[(i/(K-1),j/(J-1)) for j in range(J) for i in range(K)]); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.012; B=np.array(v)
    for s_ in(-1,1): bl('Pinza',(s_*(w/2-.06),0,.02),(.035,.05,.10),madera('MadE','#c08548'),g,.006)
    def an(t,f=0): 
        q=-B[:,2]/h; c=B.copy(); c[:,1]+=(.10+.05*np.sin(t*1.9+f))*q**1.4+.030*np.sin(B[:,0]*8+t*4+f)*q; o.data.vertices.foreach_set('co',c.astype(np.float32).ravel()); o.data.update()
    return an
@toma('F08')
def _(d):
    de_dia(5.); I=Isla(False,.5,cx=0,cy=-16,n=360); K=Cam(); y=-1.75; x0,x1=-8.1,-3.7; zt=max(Z(x0,y),Z(x1,y),Z(-5.5,y))+1.62; ma=madera('MadF','#8a5a38')
    for x in(x0,x1): cil('PosT',(x,y,(zt+Z(x,y))/2),.05,zt-Z(x,y)+.12,ma,nu=14)
    tubo('Tend',[(x0,y,zt),(x0*.75+x1*.25,y,zt-.035),((x0+x1)/2,y,zt-.045),(x0*.25+x1*.75,y,zt-.035),(x1,y,zt)],.010,D.materials['Cuerda']); C=[mat('SabR','#fff',.95,img=T+'rayas.png',esc=(1,1.2),bump=.3,bumpe=40),pinta('SabB','#e8b64a',.95,.08,3),pinta('SabA','#3f7fa0',.95,.10,3)]
    R_=[ropa(-6.45,y,zt-.05,.95,.80,C[1]),ropa(-5.35,y,zt-.055,.62,.55,C[2]),ropa(-4.62,y,zt-.05,.55,.62,C[0])]; a=marina(); b=simon(); sigue(a,-4.05,y-.62,-30); sigue(b,-7.62,y-.70,34)
    def an(t):
        I.mar.an(t); [r(t,i*1.7) for i,r in enumerate(R_)]; vida(a,t); vida(b,t+1); k=ss(1.0,1.6,t); a.mano(-1,(-.24,-.36,.52+.02*sn(t*3)),(-.8,.1,-.5)); a.mano(1,(.34,-.14,.03)); b.mano(1,(.36,-.36,.42+.02*sn(t*2.6)),(.8,.2,-.6)); b.mano(-1,(-.42,-.12,.02)); cara(a,(-6,0,-14+8*sn(t*1.2)),(-.8,.3),(.5,-.2),(.9,.12*abs(sn(t*4)),.065)); cara(b,(-2,0,16+3*sn(t)),(.8,.1),(.3,-.3),(.6,0)); K.va(t/d,(rel(-5.4,-7.6,1.15),(-5.5,y,Z(-5.5,y)+1.02),40),(rel(-5.1,-7.1,1.15),(-5.45,y,Z(-5.5,y)+1.02),40),(-5.5,y-.6,Z(-5.5,y)+1),5,t=t,mano=.006)
    return an
# ---------------- 3. rarezas
@toma('F14')
def _(d):
    de_dia(8.,36,.7); I=Isla(False,.5,cx=-8,cy=-22,n=420); a=marina(); K=Cam(); x,y=MU[0]+.05,MU[1]-6.35; z=.755+.02; sigue(a,x,y,-28,True,z); cub=cubeta(x-.62,y+.55,.755,'#c93f30'); [setattr(c,'hide_render',True) for c in cub.children if c.name.startswith('CubP')]
    ca=vac('Cana',(0,0,0),a.tor); tubo('CanP',[(0,.30,-.12),(0,0,0),(0,-1.0,.42),(0,-2.0,.72)],[.020,.018,.011,.005],madera('MadE','#c08548'),ca,nr=20); hi=mat('Hilo','#f2efe6',.6); hl=Tubo('Hilo',hi,None,14,5); bo=esfera('Boya',(0,0,0),(.055,.055,.07),pinta('BoyaR','#e2463e',.4),None,nu=16,nv=12)
    def an(t):
        I.mar.an(t); vida(a,t); a.tor.rotation_euler=(R(3),0,R(2*sn(t*.7))); ca.location=(.02,-.40,.16); ca.rotation_euler=(R(1.5*sn(t*1.1)),0,0); a.mano(1,(.10,-.385,.155),(.8,.2,-.6)); a.mano(-1,(-.06,-.30,.10),(-.8,.2,-.6)); s=ss(1.6,2.2,t); cara(a,(4,R(0),-10+6*sn(t*.6)),(-.1,-.7+.3*sn(t*.9)),(-.2+.3*s,-.5),(-.35,.22*pul(t,2.4,3.1),.045)); bpy.context.view_layer.update(); p=ca.matrix_world@V((0,-2.0,.72)); f=V((p.x+.25,p.y-.5,I.mar.z(p.x+.25,p.y-.5,t)+.02)); hl.pon([p,p.lerp(f,.5)+V((0,0,-.12)),f],[.004]*3); bo.location=f
        K.va(t/d,((x+2.1,y-4.7,1.62),(x-.15,y-.3,1.45),38),((x+1.7,y-4.5,1.62),(x-.15,y-.35,1.50),40),(x,y,1.6),4.5,t=t,mano=.006)
    return an
def pozo_cam(t,d,K,a,b): K.va(t/d,a,b,(PO[0],PO[1],Z(*PO)+1),4.5,t=t,mano=.005)
def soplo_p(t0,per=4.6): u=(t0%per)/per; return ss(0,.10,u)*(1-ss(.40,.52,u))
@toma('F15')
def _(d):
    de_dia(5.); I=Isla(False,.5,cx=0,cy=-20,n=320); z=Z(*PO); n=Neblina(V((PO[0],PO[1],z+.86)),26,1.05,alfa=.62,vid=2.6,r0=.22,r1=.62,alt=2.2,esp=.16,sale=2.4); K=Cam()
    def an(t): I.mar.an(t); n.an(t+2.8,lambda q:1-ss(d+1.7,d+2.3,q)); pozo_cam(t,d,K,((-.6,-8.4,z+1.35),(PO[0]-.1,PO[1],z+1.25),40),((-.9,-8.0,z+1.35),(PO[0]-.1,PO[1],z+1.28),41))
    return an
@toma('F16')
def _(d):
    de_dia(5.); I=Isla(False,.5,cx=0,cy=-20,n=320); z=Z(*PO); n=Neblina(V((PO[0],PO[1],z+.86)),26,1.05,alfa=.62,vid=2.2,r0=.22,r1=.62,alt=2.2,esp=.16,sale=2.4); a=marina(); x,y=-1.45,-6.75; sigue(a,x,y,-24); K=Cam(); de=[]
    for i,(q,al) in enumerate(((-.045,.085),(0,.100),(.045,.085))): de.append(tubo('Dedo',[(q*.7,-.01,.03),(q,-.012,.03+al*.7),(q*1.1,-.004,.03+al)],[.024,.022,.017],a.P,a.tor,nr=8,nu=10))
    def an(t):
        I.mar.an(t); n.an(t+2.2,lambda q:1-ss(2.3,2.7,q)); vida(a,t); h=V((.32,-.36,.44)); a.mano(1,h,(.9,.1,-.6)); [setattr(q,'location',h+V((.005,-.045,.03))) for q in de]; a.mano(-1,(-.34,-.14,.03)); k=ss(.1,.6,t); [setattr(q,'scale',(1,1,max(.02,ss(.10+.45*i,.35+.45*i,t)))) for i,q in enumerate(de)]; cara(a,(0,0,-24+16*k*0),(-.8,.1),(.35,.1),(.0,.10*abs(sn(t*5)),.04)); K.va(t/d,((-3.35,-10.6,1.95+1.0),(-1.95,-5.2,z+.95),38),((-3.15,-10.3,1.95+1.0),(-1.90,-5.2,z+.95),39),(x,y,z+1),5,t=t,mano=.006)
    return an
@toma('F17')
def _(d):
    O=type('O',(),{})(); noche_f(.75,(-42,26),1.); L=cuarto_luz(1.0,0.); lu=Luz(L,1.0,False); M_=Mar(TOP.x,TOP.y+30,noche=True,n=240); K=Cam(); r=random.Random(4); pm=mat('Punt2','#e6fff8',.4,em=16); P=[(esfera('Nad',(0,0,0),(.017,.009,.009),pm,L['g'],nu=10,nv=7),r.uniform(0,tau),r.uniform(-.8,.8),r.uniform(.5,1.1)*r.choice((-1,1)),r.uniform(.455,.505)) for _ in range(34)]
    def an(t):
        lu.an(0.,t); M_.an(t)
        for o,a0,e,v,rr in P: a=a0+v*t*.8; z=e+.22*sn(t*1.1+a0); q=(1-min(.95,abs(z))**2)**.5; o.location=(rr*q*cs(a),rr*q*sn(a),1.30+rr*z*1.03); o.rotation_euler=(0,0,a+math.pi/2)
        K.va(t/d,(TOP+V((-.35,-1.98,1.52)),TOP+V((0,0,1.32)),44),(TOP+V((.42,-1.80,1.38)),TOP+V((0,0,1.31)),50),TOP+V((0,-.5,1.3)),4,t=t)
    an.ex=-.25; return an
@toma('F18')
def _(d):
    de_dia(6.,36,.62); I=Isla(False,.5,cx=16,cy=-6,n=460); K=Cam()
    def an(t): I.mar.an(t); K.va(t/d,((12.2,-9.6,1.75),(18.8,-1.2,.45),36),((13.2,-9.9,1.85),(19.2,-1.2,.45),36),(16,-6.5,.6),6,lin_=True,t=t)
    return an
@toma('F19')
def _(d):
    de_dia(6.,36,.62); I=Isla(False,.5,cx=16,cy=-6,n=420); a=marina(); b=simon(); K=Cam(); sigue(a,11.3,-5.2,-18); sigue(b,9.70,-4.9,48); to=pinta('Toalla','#e2665a',.95,.12,7,.6); T_=superel('Toa',(0,0,0),(.20,.10,.075),to,a.tor,2.6); de=tubo('Indice',[(0,0,0),(0,0,.07),(0,.004,.115)],[.030,.028,.021],b.P,b.tor,nr=8,nu=10)
    def an(t):
        I.mar.an(t); vida(a,t); vida(b,t+1); q=.055*sn(t*8.5)*(1-ss(1.7,2.1,t)); h=V((.47+q,-.40,.36)); b.mano(1,h,(.9,.3,-.6)); de.location=h+V((.004,-.045,.055)); de.rotation_euler=(0,R(q*160),0); b.mano(-1,(-.42,-.12,.02)); T_.location=(0,-.405,.17); a.mano(1,(.235,-.36,.12),(.8,.2,-.6)); a.mano(-1,(-.235,-.36,.12),(-.8,.2,-.6)); k=ss(.7,1.3,t); cara(a,(-4+12*k,0,-22),(-.7+.4*k,.5-1.1*k),(.5,-.5),(-.1-.35*k,0,.05)); cara(b,(6,0,10+3*sn(t*8.5)*(1-ss(1.7,2.1,t))),(.5,-.5),(-.35,.35),(-.4,0)); K.va(t/d,((13.4,-10.6,max(0,Z(13.4,-10.6))+1.45),(10.6,-4.9,Z(10.7,-5)+.98),56),((13.0,-10.3,max(0,Z(13.0,-10.3))+1.4),(10.6,-4.9,Z(10.7,-5)+.98),58),(10.8,-5.1,2),5,t=t,mano=.006)
    return an
# ---------------- 6. la botella
def botella():
    g=vac('Botella',(0,0,0)); v=mat('VidB','#a9e0cf',.05,coat=1); b=v.node_tree.nodes['Principled BSDF'].inputs; b['Transmission Weight'].default_value=1.; b['IOR'].default_value=1.12
    loft('Bot_',suaviza([(-.17,.02,.02,0),(-.165,.062,.062,0),(-.14,.070,.070,0),(.03,.070,.070,0),(.08,.050,.050,0),(.12,.024,.024,0),(.18,.022,.022,0),(.19,.028,.028,0)],34),v,g,30); cil('Corch',(0,0,.205),.021,.055,pinta('Corcho','#b98a5c',.9,.2,20),g,r2=.026,nu=16); cil('PapR',(0,0,-.045),.034,.19,pinta('PapelR','#f4e6c2',.9,.10,6),g,nu=20); toro('PapC',(0,0,-.045),.035,.006,pinta('CintaR','#e8705c',.7),g,nu=24,nv=6); return g
@toma('F32')
def _(d):
    de_dia(9.,30,.62,c='#ffe2b8'); I=Isla(False,.5,cx=-2,cy=-10,n=420); b=botella(); a=marina(); K=Cam(); y0=next(y for y in np.arange(-12.5,-8,.02) if Z(-3.2,y)>.10)
    def an(t):
        I.mar.an(t); k=ss(.1,1.7,t); y=y0-1.0+1.0*k-.10*ss(1.8,2.6,t); b.location=(-3.2,y,max(Z(-3.2,y),I.mar.z(-3.2,y,t))+.066); b.rotation_euler=(R(90)+.05*sn(t*3)*(1-k),R(200*k),R(64+14*k)); yy=-6.55-1.15*ss(.5,2.3,t); sigue(a,-2.35,yy,14); q=1-ss(2.1,2.4,t); camina(a,t,5.,.13*q,.08*q,1.,3,False); a.mano(1,(.36,-.16,.06)); a.mano(-1,(-.36,-.16,.06)); vida(a,t); cara(a,(8,0,-10),(-.4,-.6),(.7,0),(.5,.3*ss(1.6,2.2,t),.05)); K.va(t/d,((-3.95,y0-1.75,.62),(-2.85,y0+1.5,.80),31),((-3.90,y0-1.5,.60),(-2.85,y0+1.5,.84),32),(-3.2,y0-.1,.15),4,t=t,mano=.005)
    return an
# ---------------- 6-8. el barco chiquito en la noche
@toma('F35')
def _(d):
    noche_f(.62,(16,14),1.2,hor='#24506a'); M_=Mar(60,-60,n=420); B=barco_solo(); lamp_proa(B,26); M_.hueco(B); K=Cam(); sm=silueta(B)
    def an(t): M_.an(t); M_.flota(B,58+.5*t,-60+.3*t,t,150); sm(t); K.va(t/d,((56,-82,1.7),(58.6,-60,2.3),62),((57,-79,1.5),(59.4,-60,2.3),62),(58,-60,1),6,lin_=True,t=t)
    an.ex=0.25; return an
def silueta(B,alza=False,h0=.30,mi=(-.34,-.14,.02)):
    """alguien de pie en el barquito, a contraluz: no se le ve la cara"""
    m=mama(); m.root.parent=B; m.root.location=(.35,0,-.06); m.root.rotation_euler[2]=R(-90); osc=pinta('Sombra','#0b1420',.9,.05,2)
    for o in m.root.children_recursive:
        if o.type=='MESH': [o.data.materials.__setitem__(i,osc) for i in range(len(o.data.materials))]
    def an(t,k=0.):
        vida(m,t,0,0); m.mano(-1,mi); p=V((.37,-.24,h0)).lerp(V((.38,-.30,.56)),k); m.mano(1,p,(.9,.1,-.6)); an.p=p; return p
    an.m=m; return an
@toma('F42')
def _(d):
    noche_f(.62,(35,16),1.2,hor='#24506a'); I=Isla(True,3.0,dien=False,flo=False,haz_=(60,-52,.5),cx=55,cy=-52,n=420); Halo(TOP+V((0,0,1.3)),4.5,1.8); B=barco_solo(); lamp_proa(B,26); I.mar.hueco(B); s=silueta(B); K=Cam()
    def an(t): I.luz.an(0.,t); I.haz.an(1.); I.mar.an(t); k=ss(.3,2.0,t); I.mar.flota(B,60+.6*t*(1-k)-.9*t*k,-52+.1*t+.6*t*k,t,20+116*k); s(t); K.va(t/d,((70.5,-65.5,2.2),(56.5,-48,3.0),50),((70,-65,2.1),(55.5,-47,3.4),51),(60,-52,1),7,lin_=True,t=t)
    an.ex=0.45; return an
@toma('F43')
def _(d):
    noche_f(.62,(150,20),1.4,hor='#24506a'); M_=Mar(60,-60,n=420); B=barco_solo(); M_.hueco(B); s=silueta(B,h0=.44,mi=(-.27,-.24,.10)); s.m.root.location=(.55,0,-.06); s.m.root.rotation_euler[2]=R(90); fa=farolito(s.m,1,(.38,-.30,.30),60); K=Cam()
    def an(t): M_.an(t); k=ss(.5,1.5,t); M_.flota(B,60,-60+.5*t,t,86); p=s(t,k); fa.location=p+V((0,-.04,-.135)); fa.rotation_euler=(R(4*sn(t*2)),R(5*sn(t*1.7)),0); K.va(t/d,((62.6,-52.2,1.5),(60.0,-60,1.55),44),((62.2,-53.6,1.4),(60.0,-60,1.7),46),(60,-59.5,1.4),5,t=t,mano=.008)
    an.ex=0.6; return an
@toma('F41')
def _(d):
    noche_f(.6,(-34,20),1.0,hor='#24506a'); I=Isla(True,3.0,dien=False,haz_=(70,-60,-4),cx=0,cy=-24,n=420); ha=Halo(TOP+V((0,0,1.3)),4.5,1.8); K=Cam()
    def an(t): u=.55*(1-ss(.2,1.5,t)); k=ss(.5,1.5,t); I.luz.an(u,t); I.haz.an(k*1.4,46-58*ss(.9,d,t)); ha.an(k); I.mar.an(t); K.va(t/d,((-6.5,-29,3.2),(8.2,0,8.6),35),((-5.0,-31,2.8),(8.8,0,8.4),34),(8,0,8),8,t=t)
    an.ex=0.35; return an
@toma('F44')
def _(d):
    noche_f(.62,(30,24),1.3,hor='#24506a'); I=Isla(True,2.4,cx=0,cy=-20,n=300,dien=False); z=Z(*PO); n=Neblina(V((PO[0],PO[1],z+.86)),26,1.05,alfa=.6,vid=2.2,r0=.22,r1=.62,alt=2.2,esp=.16,sale=2.4,c='#a9cfe0',em=.16); K=Cam(); area((-6,-9,5),(PO[0],PO[1],z+.9),420,2,'#a9c8ff')
    def an(t): I.luz.an(0,t); I.mar.an(t); n.an(t+2.2,lambda q:1-ss(2.5,2.75,q)); pozo_cam(t,d,K,((-.4,-8.6,z+1.45),(PO[0]-.1,PO[1],z+1.3),38),((-1.1,-7.0,z+1.35),(PO[0]-.05,PO[1],z+1.1),41))
    return an
# ---------------- 8. las piedras se levantan
def sur_noche(luna=(-120,20),n=460,dep=0,**k): noche_f(.6,luna,1.0,hor='#1d4a5e'); I=Isla(True,3.2,haz_=(22,0,0),cx=20,cy=-5,n=n,**k); I.haz.a=V(TOP+V((.8,0,1.2))); area((40,-22,9),(20,0,2),22000,8,'#7fbcec'); spot(TOP+V((1.2,0,1.2)),(21,0,0),15000,'#7ff5e2',58,.4,.8); return I
class Chorro:
    """agua que escurre de las piedras"""
    def __init__(s,I,n=5):
        m=mat('Gotas','#cfeef2',.15,em=.25); r=random.Random(6); s.q=[]
        for i,(q,H) in enumerate(I.D[1][:-1]):
            for k in range(n): a=r.uniform(0,tau); s.q.append((q,H,esfera('Got',(0,0,-99),1,m,nu=8,nv=6),a,r.uniform(.3,.92),r.uniform(0,1),r.uniform(.03,.07)))
    def an(s,t,f=1.):
        for q,H,o,a,h,f0,rr in s.q:
            u=(t*1.1+f0)%1; b=q.matrix_world.translation; z=b.z+H*h-4.9*(u*.9)**2*.9; w=.95*(1-h)+.12+.25*u; o.location=(b.x+w*cs(a)-(.9 if h>.6 else .2)*cs(q.rotation_euler[2])*(h-.35),b.y+w*sn(a)-(.9 if h>.6 else .2)*sn(q.rotation_euler[2])*(h-.35),z) if z>0 and b.z+H*h>.6 and f>.05 else (0,0,-99); o.scale=(rr*f,rr*f,rr*2.6*f)
@toma('F45')
def _(d):
    I=sur_noche(ojo=False); K=Cam(); C=Chorro(I)
    def an(t): I.luz.an(0,t); I.dien(lambda i: .50*ss(.35+.06*abs(i-7),d+.4+.05*(i%3),t),t); I.mar.an(t,rem=.45*ss(1,d,t)); bpy.context.view_layer.update(); C.an(t,ss(.5,1.,t)); K.va(t/d,((10.6,-11.0,2.0),(20.4,.6,1.3),40),((11.2,-11.4,2.2),(20.4,.6,2.0),41),(18,-3,1),7,t=t); K.o.location=V(K.o.location)+tiembla(t,.6)
    return an
@toma('F47')
def _(d):
    I=sur_noche(); B=barco_solo(); lamp_proa(B,40); I.mar.hueco(B); s=silueta(B); K=Cam(); C=Chorro(I)
    def an(t): I.luz.an(0,t); I.dien(.50+.10*ss(0,d,t),t); r=.5; I.mar.an(t,rem=r); I.mar.flota(B,23.0+.25*sn(t*.8),-1.1+.3*sn(t*.6),t,200+10*sn(t*.7),rem=r*.6); s(t); bpy.context.view_layer.update(); C.an(t,1.); K.va(t/d,((35.6,-12.4,6.6),(18.4,.4,3.4),36),((34.2,-10.4,8.2),(18.6,.4,3.8),37),(23,-1,1),8,t=t); K.o.location=V(K.o.location)+tiembla(t,.4)
    return an
@toma('F49')
def _(d):
    I=sur_noche(n=520); B=barco_solo(); lamp_proa(B,40); I.mar.hueco(B); s=silueta(B); K=Cam()
    def an(t):
        I.luz.an(0,t); I.dien(.60,t); r=.7+.5*ss(0,d,t); I.mar.an(t,rem=r); a=R(-20+62*t); q=3.7-.35*t; x,y=BX+q*cs(a),BY+q*sn(a); I.mar.flota(B,x,y,t,math.degrees(a)+100,rem=r); s(t); K.va(t/d,((30.5,-9.6,6.8),(20.4,-.2,.2),35),((29.0,-9.0,8.2),(20.4,.0,.0),36),(21,-1,0),7,t=t); K.o.location=V(K.o.location)+tiembla(t,.7)
    return an
@toma('F51')
def _(d):
    noche_f(.62,(30,18),1.2,hor='#24506a'); I=Isla(True,3.0,cx=8,cy=-20,n=420,haz_=(22,0,0)); K=Cam()
    def an(t): I.luz.an(.18,t); I.dien(.60,t); I.mar.an(t*1.5,rem=.8); K.va(t/d,((9,-38,6.4),(3.0,0,5.2),39),((8,-36,6.2),(3.4,0,5.4),39),(4,0,4),9,t=t); K.o.location=V(K.o.location)+tiembla(t,2.6)
    an.ex=0.55; return an
@toma('F54')
def _(d):
    I=sur_noche(ojo=False); K=Cam(); C=Chorro(I)
    def an(t): I.luz.an(0,t); I.dien(.62+.02*sn(t*30)*(1-ss(0,.9,t)),t); I.mar.an(t,rem=.9*(1-.5*ss(.4,d,t))); bpy.context.view_layer.update(); C.an(t,1-.6*ss(.8,d,t)); K.va(t/d,((13.0,-13.6,2.6),(19.4,1.0,3.3),33),((13.6,-13.9,2.6),(19.4,1.0,3.3),33),(18,-6,2),7,t=t); K.o.location=V(K.o.location)+tiembla(t,.7*(1-ss(.2,1.2,t)))
    return an
@toma('F55')
def _(d):
    I=sur_noche(); B=barco_solo(); lamp_proa(B,40); I.mar.hueco(B); s=silueta(B); K=Cam()
    def an(t): I.luz.an(0,t); I.dien(lambda i: .62*(1-ss(.1+.10*i,.95+.12*i,t)),t); I.mar.an(t,rem=.45*(1-ss(0,2,t))); I.mar.flota(B,22.6,-1.0,t,205+8*t,rem=.3*(1-ss(0,2,t))); s(t); K.va(t/d,((36.0,-12.0,7.0),(18.4,.4,3.0),36),((36.6,-11.4,7.6),(18.4,.4,2.6),36),(22,-1,1),9,t=t)
    return an
