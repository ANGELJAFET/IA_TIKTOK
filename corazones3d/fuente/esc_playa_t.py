import cedeno2 as C2, mar_t as MT, utiles_t as UT; UT.lib.S=S
EXG=.10; C2.cedeno2(RAP); MT.de_dia(); cielo(30,-128,.13,.55,1.0,3.4,4.6,'#ffdcb4',est=(.7,1.2,0)); AV=aves(5,-14,60,16,12,.55,5)
for o in [o for o in S.collection.objects if o.name.split('.')[0]=='Concha' and abs(o.location.x)<1.6 and -2<o.location.y<4]: D.objects.remove(o,do_unlink=True)
for o in [o for o in S.collection.objects if o.name.split('.')[0]=='Ramitas']:   # la zona de los personajes queda sin ramitas
    n=len(o.data.vertices)//10; c=np.empty(n*30); o.data.vertices.foreach_get('co',c); c=c.reshape(n,10,3); q=c.mean(1); c[(q[:,0]>-1.5)&(q[:,0]<1.8)&(q[:,1]>.1)&(q[:,1]<2.4),:,2]-=2; o.data.vertices.foreach_set('co',c.ravel()); o.data.update()
def su(x,y): dq=x-orilla(y); return -.02+max(-3,min(0,dq))*.10+max(0,min(3,dq))*.055+max(0,dq-3)*.02+.006
def sin_charcos():
    """donde la lámina de agua queda al ras de la arena se hunde, para que no asomen pedacitos sueltos"""
    o=D.objects['Mar']; me=o.data; c=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',c); c=c.reshape(-1,3); q=(np.abs(c[:,1])<14); d=c[q,0]-orilla(c[q,1]); z=-.02+np.clip(d,-3,0)*.10+np.clip(d,0,3)*.055; h=c[q,2]-z; c[q,2]-=.06*np.clip((.007-h)/.005,0,1); me.vertices.foreach_set('co',c.ravel()); me.update()
def viento(T):
    lib.MAR(T); sin_charcos(); muta('MarR',(.12*T,.05*T,.35*T)); AV(T)
    for o,top,i in lib.PALMAS: q=Euler((R(1.3*sn(T*1.1+i)),R(1.8*sn(T*.9+i*1.3)),R(1.0*sn(T*1.4+i))),'XYZ').to_matrix().to_4x4(); o.matrix_world=Matrix.Translation(top)@q@Matrix.Translation(-top)
# letrero de don Chepe: tres pescados
LX,LY=.98,4.6; LZ=su(LX,LY); LP=Lote()
for s in(-1,1): LP.barra((LX+s*.52,LY+.05,LZ-.3),(LX+s*.52+.02*s,LY+.05,LZ+1.62),.040,9,.034)
LP.sale('PaloLe',D.materials['PaloR']); caja('LetT',(LX,LY,LZ+1.14),(1.24,.045,.95),D.materials['TablaR'],None,.012); plano('Letr',(LX,LY-.026,LZ+1.14),1.16,.882,mat('LetreroM','#ffffff',.75,img='tex/letrero3.png',bump=.2,bumpe=30),None,(R(90),0,0))
LT='#fff0da'
CABEZA=lambda s:P_((s*.285,-.13,.72),(-s*.10,.05,1),(-s,.10,-.1),"suelta",(s,.1,-.4))
def sombrero_(C,en=None):
    """en=None: puesto; en=(x,y,giro): sobre la arena"""
    h=C.somb
    if en is None: h.parent=C.h; h.location=(0,.012,.150); h.rotation_euler=(R(-5),0,0)
    else: h.parent=None; h.location=(en[0],en[1],su(*en[:2])+.040); h.rotation_euler=(R(3),R(-2),R(en[2]))
def cuenta(): p=vac('Cuenta'); o=plano('CuP',(0,0,0),.25,.341,mat('CuentaM','#ffffff',.8,img='tex/cuenta.png'),p,(R(90),0,0)); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.0025; return p
@toma('I1')
def _():
    P=PULPO(); X,Y=-.66,.55; Z=su(X,Y)
    def g(T,t,f):
        viento(T); moja=ruta([(-.24,-.15,.17),(-.40,-.26,.13),(-.58,-.36,.05),(-.74,-.40,-.02),(-.88,-.40,-.085),(-.98,-.36,-.10)]); pecho=ruta([(.27,-.12,.24),(.36,-.20,.38),(.33,-.27,.53),(.25,-.315,.66)]+[(.19,-.325,.735)])
        P.pon((X,Y,Z,-8),lean=(-3,6,0),mira=(-17,-13),lid=(4,-4,-6),ceja=(.016,-16),boca=(.16,-.85,.1,.25),brazos=((-1,moja),(1,pecho)),suelo=((20,1,.4,1),(75,1,-.6,1),(125,1,.6,1),(165,.95,-.4,1),(300,.80,.8,1),(236,.76,-.8,.9))); corazones(P,1.2,1,1)
        luces((X,Y-.1,.55+Z),35,16,col=LT,d=1.7); CK(t,(0,1,(-.98,-1.72,.86),(-.84,1.0,.66),33,5.6,(X,Y-.2,.45)))
    return g
MU=lambda *a: dict(P_(*a),w=1)
def pulpo_tirado(g,Z,ab=(-66,-44,-24,-6,12,32,52,72),l0=.62,rz=0,dedo=0):
    """tentáculos flojos sobre la arena, abiertos hacia donde quedan los pies del cuerpo"""
    I=g.M.inverted(); c=g.M@V((0,0,.10)); ax=(g.M.to_3x3()@V((0,0,-1))); ax=V((ax.x,ax.y,0)).normalized(); la=V((-ax.y,ax.x,0)); q=random.Random(4)
    for k,a in enumerate(ab):
        d=(ax*cs(R(a))+la*sn(R(a))); n=(-d.y,d.x); n=V((*n,0)); az=R(90+a*2.0+(0 if k%2 else 14)); s0=V((cs(az)*.10,sn(az)*.10,.28)); s1=V((cs(az)*.150,sn(az)*.145,.14)); L=l0*(1-.10*(k%3)); P=[s0,s1]; r=[.070,.064]; ri=(1 if a>0 else -1)
        for j,u in enumerate(np.linspace(.22,1,6)): w=c+d*(L*u)+n*(ri*.10*u*u+.03*sn(u*5+k)); rad=.040*(1-u)+.012; w.z=su(w.x,w.y)+rad+.006; P.append(I@w); r.append((.056-.044*u)); 
        g.tentaculo([tuple(p) for p in P],r,(0,0,-1) if 0 else tuple(I.to_3x3()@V((0,0,-1))))
@toma('I5')
def _():
    A,P,C=ANGEL(),PULPO(),CHEPE(); con_pato(A,False); X,Y=.10,.9; Z=su(X,Y)
    sombrero_(C,(X+.60,Y+1.02,20))
    def g(T,t,f):
        viento(T); P.pon((X-.42,Y,Z,0),lean=(4,87,0),sube=.283,mira=(0,0),par=1,lid=(0,0,0),ceja=(-.004,-14),boca=(0,-.35,0,0),suelo=())
        pulpo_tirado(P,Z); corazones(P,-.9,1.1,1.1); hx=X+.14
        C.pon(T,(hx+.80,Y+.02,su(hx+.8,Y),-90),lean=(76,0,0),sube=-.405,cab=(0,0,84),mira=(0,4),par=.0,lid=(-8,6,-4),ceja=(.010,-14),boca=(.16,-.4,.2,0),R_=MU((hx+.40,Y+.30,su(hx+.4,Y+.3)+.020),(-1,.1,-.25),(0,0,-1),'plana',(.5,1,.3)),L_=MU((hx+.38,Y-.27,su(hx+.38,Y-.27)+.020),(-1,-.1,-.25),(0,0,-1),'plana',(.5,-1,.3)),pies={s:((s*.12,.36,.02),-62) for s in(-1,1)})
        AXY=(X-.40,Y+.80); A.pon(T,(*AXY,su(*AXY),16),lean=(20,0,0),sube=-.40,cab=(2,0,2),mira=(10,-14),lid=(6,0,-8),ceja=(.014,-22),boca=(.18,-.9,.1,0),R_=SUPL(-1),L_=SUPL(1),pies={s:((s*.12,.30,.02),-60) for s in(-1,1)})
        luces((X+.1,Y,.6+Z),-20,16,col=LT,d=2.0); CK(t,(0,1,(X+.06,Y-2.6,1.02),(X+.08,Y+.2,.58),38,6,(X+.1,Y-.1,.45)))
    return g
@toma('I6')
def _():
    A,P,C=ANGEL(),PULPO(),CHEPE(); con_pato(A,False); CU=cosa('cuenta',cuenta); sombrero_(C); HI=D.objects['Hiel'],D.objects['HielT']; X,Y=.22,1.15; Z=su(X,Y)
    for o,z in zip(HI,(.21,.45)): o.location=(X,Y,Z+z); o.rotation_euler=(0,0,R(90))
    TZ=Z+.512
    def g(T,t,f):
        viento(T); a=ruta([(-.24,-.17,.24),(-.36,-.28,.27),(-.44,-.34,.36),(-.47,-.35,.47),(-.44,-.355,.56)])
        P.pon((X+.04,Y-.03,TZ,-6),lean=(-2,-5,0),mira=(-16,4),lid=(-20,8,4),par=0,ceja=(.004,10),boca=(.32,1,0,.25),brazos=((-1,a),(1,ruta([(.26,-.12,.22),(.36,-.16,.32),(.36,-.22,.46),(.30,-.28,.52),(.24,-.29,.46)]))),suelo=((14,.62,.4,.8),(60,.55,-.6,.7),(120,.55,.6,.7),(166,.62,-.4,.8),(300,.55,.8,.75),(240,.55,-.8,.75))); corazones(P,1.2,1,1)
        w=P.M@V((-.47,-.425,.53)); CU.location=w+V((-.045,-.012,-.10)); CU.rotation_euler=(R(4),R(-5),R(4))
        A.pon(T,(X-.74,Y+.30,su(X-.74,Y+.3),24),cab=(6,0,6),mira=(12,-12),lid=(14,-4,0),ceja=(.018,-8),ceja2=.008,boca=(.35,-.7,.3,.3),R_=CAE(-1),L_=CABEZA(1))
        C.pon(T,(X+.62,Y+.62,su(X+.62,Y+.62),-16),cab=(4,0,-6),mira=(-10,-6),lid=(-10,14,2),ceja=(.013,-2),boca=(.45,1,0,0),R_=CADERA(-1),L_=CADERA(1))
        luces((X-.1,Y,1.0+Z),-25,18,col=LT,d=2.2); CK(t,(0,1,(X-.18,Y-2.75,1.38),(X-.13,Y+.4,1.02),34,6.5,(X-.2,Y,1.0)))
    return g

# ================= TOMAS DEL VIDEO =================
HI=D.objects['Hiel'],D.objects['HielT']; HB=[(tuple(o.location),tuple(o.rotation_euler)) for o in HI]
def hielera(x=None,y=0,rz=90):
    if x is None: [(setattr(o,'location',a),setattr(o,'rotation_euler',b)) for o,(a,b) in zip(HI,HB)]; return
    z=su(x,y)
    for o,h in zip(HI,(.21,.45)): o.location=(x,y,z+h); o.rotation_euler=(0,0,R(rz))
    return z+.4985
_pt=pon_toma
def pon_toma(i): hielera(); [setattr(o,'hide_render',False) for o in LEO]; _pt(i)
LEO=[o for o in S.collection.objects if o.name.split('.')[0] in('PaloLe','LetT','Letr')]
PLATO=lambda k:cosa(f'plato{k}',lambda:UT.plato()); SOMBRI=lambda:cosa('sombri',UT.sombrilla)
def plato_en(P,k,b,alto=.0085,giro=0,ent=True):
    """pone el plato sobre la punta del tentáculo b (ruta local)"""
    o=PLATO(k); w=P.M@V(tuple(b[-1])); o.location=w+V((0,0,alto)); o.rotation_euler=(0,0,R(giro)); UT.lleno(o,ent); return o
def B_PLATO(s,t,ab=.55,al=.50): w=.012*sn(t*3+s); return ruta([(s*.25,-.13,.23),(s*.36,-.20,.24),(s*(ab+.02),-.24,.32),(s*(ab+.03),-.25,al-.10+w),(s*(ab-.02),-.25,al-.02+w),(s*(ab-.05),-.25,al+w)])
X0,Y0=-.66,.55
@toma('T01')
def _():
    X,Y=X0,Y0; Z=su(X,Y)
    def g(T,t,f):
        viento(T); u=ss(0,2.2,t); P=JU(T,t,f,(X,Y,Z,-6),mira=(0,2),lid=(0,3,-2),ceja=(.010,-4),boca=(.0,.75,0,.1),brazos=((-1,B_CAE(T,-1)),(1,B_CAE(T,1))),suelo=tent(T,SUE)); latidos(P,t+.1); luces((X,Y-.1,.62+Z),35,14,col=LT,d=1.7)
        CK(t,(0,1,(X+.08,Y-1.06,Z+.78),(X+.02,Y,Z+.515),46,4.5,(X,Y-.14,Z+.6)),(0,2.3,(X+.04,Y-.92,Z+.76),(X+.02,Y,Z+.535),46,4.5,(X,Y-.14,Z+.6)))
    return g
@toma('T02')
def _():
    A=ANGEL(); con_pato(A,False); X,Y=-.10,.60; Z=su(X,Y); c=fr('Y ayer')
    def g(T,t,f):
        viento(T); q=pa('por',c[1])[0]-t0; P=JU(T,t,f,(X-.62,Y+1.25,su(X-.62,Y+1.25),-14),mira=(10,-4),boca=(0,.5,0,0),brazos=((-1,B_CAE(T,-1)),(1,B_CAE(T,1)))); latidos(P,t); u=ss(q-.1,q+.25,t)
        A.pon(T,(X,Y,Z,4),lean=mas(vivo(T,1,.6),(2+3*u,0,0)),cab=mas(cab_h('angel',f,T),(2+5*u,0,-5*u)),mira=tuple(kf(t,(0,(0,0)),(q-.1,(-12,-8),.18),(q+.75,(0,1),.2))),par=parp(T,4),lid=(-2,3,-4-4*u),ceja=(.006+.006*u,-10-10*u),boca=mas(hab('angel',f),(0,-.45*u,0,0)),R_=CAE(-1),L_=K(t,(0,CAE(1)),(q-.15,P_((.165,-.215,.17),(-.75,-.25,.5),(-.35,.9,.1),'abierta',(1,.3,-.7)),.35)))
        luces((X,Y,1.30+Z),-32,22,col=LT); CK(t,(0,1,(X-.16,Y-1.75,1.38+Z),(X-.05,Y,1.24+Z),44,4,(X,Y-.15,1.3+Z)),(0,2.9,(X-.12,Y-1.50,1.38+Z),(X-.03,Y,1.26+Z),44,4,(X,Y-.15,1.3+Z)))
    return g
@toma('T03')
def _():
    X,Y=X0,Y0; Z=su(X,Y); c=fr('Los pulpos')
    def g(T,t,f):
        viento(T); b=pa('sangre',c[1])[0]-t0; r=pa('tres',c[1])[0]-t0; fr_=-.3+2.1*max(0,t-b+.05)/1.15; P=JU(T,t,f,(X,Y,Z,tuple(kf(t,(0,(-10,0)),(r,(-4,0),.5)))[0]),lean=mas(vivo(T,3,.8),(-2-3*ss(b,b+.4,t),0,0)),mira=tuple(kf(t,(0,(0,3)),(b-.05,(-14,-14),.2),(b+.9,(12,-14),.25))),lid=(0+10*ss(b,b+.2,t),0,0),ceja=(.008+.012*ss(b,b+.2,t),-6),boca=(.25*ss(b,b+.2,t),.8,.2,0),brazos=((-1,KB(t,(0,B_CAE(T,-1)),(b-.15,B_ALTO(T,-1,.6),.4))),(1,KB(t,(0,B_CAE(T,1)),(b-.15,B_ALTO(T,1,.6),.4)))))
        a=[.25+.9*ss(r+.12*k,r+.12*k+.1,t) for k in(1,0,2)]; k=1-.75*ss(b,b+.3,t); corazones(P,*[x*k*lat(t,1,.1*i) for i,x in enumerate(a)]); azules(P,fr_ if t>b-.2 else -2); luces((X,Y-.1,.55+Z),35,14*(1-.35*ss(b,b+.3,t)),col=LT,d=1.7)
        CK(t,(0,1,(X-.30,Y-1.45,Z+.72),(X,Y,Z+.44),40,5,(X,Y-.14,Z+.5)),(b-.15,.8,(X-.12,Y-1.75,Z+.78),(X,Y,Z+.40),40,5,(X,Y-.14,Z+.5)))
    return g
@toma('T04')
def _():
    def g(T,t,f):
        viento(T); y=2.75-.62*t; X=-.12; Z=su(X,y); q=T*tau*1.6; P=JU(T,t,f,(X,y,Z+.012*abs(sn(q)),0),lean=(3,3.0*sn(q),0),mira=(6*sn(t*2),2),lid=(-6,6,2),ceja=(.010,6),boca=(0,1,0,.15),brazos=((-1,B_PLATO(-1,T)),(1,B_PLATO(1,T,.57,.60))),suelo=tuple((az+9*sn(q+i*1.9),l*(1+.12*sn(q+i*2.6)),g_,r_) for i,(az,l,g_,r_) in enumerate(SUE)))
        plato_en(P,0,B_PLATO(-1,T),giro=12); plato_en(P,1,B_PLATO(1,T,.57,.60),giro=-14); corazones(P,.25,1.3*lat(t),.25); luces((X,y-.1,.6+Z),-32,16,col=LT,d=1.9); CK(t,(0,1,(X+.16,y-1.80,Z+.62),(X+.02,y,Z+.47),36,5,(X,y-.15,Z+.5)),mano=2.2)
    return g
@toma('T05')
def _():
    X,Y=.30,1.30
    def g(T,t,f):
        viento(T); TZ=hielera(X,Y); m=.80; co=ss(m-.05,m,t); ch=.5+.5*sn((t-m)*15); u=ss(.05,.55,t)-.0; b=KB(t,(0,ruta([(-.25,-.13,.23),(-.36,-.22,.22),(-.38,-.36,.24),(-.28,-.46,.25),(-.16,-.50,.25),(-.05,-.50,.25)])),(.15,ruta([(-.25,-.13,.23),(-.36,-.22,.24),(-.38,-.36,.28),(-.28,-.45,.30),(-.16,-.48,.31),(-.05,-.48,.31)]),.5))
        P=JU(T,t,f,(X,Y-.02,TZ,0),lean=(3-6*co,3*sn(t*9)*co,0),mira=(0,-16*(1-co)),par=max(.0,co*.96),lid=(4,6*co,0),ceja=(.010,-4),boca=(.55*(1-co)*ss(.2,.5,t)+.06*co*ch,.85-.1*ch*co,.1+.5*co*ch,.3*sn(t*8)*co),brazos=((-1,b),(1,KB(t,(0,B_ALTO(T,1,.3)),(m,B_ALTO(T,1,1.),.2)))),suelo=((14,.62,.4,.8),(60,.55,-.6,.7),(120,.55,.6,.7),(166,.62,-.4,.8),(300,.50,.8,.70),(240,.50,-.8,.70))); plato_en(P,0,b,.0175,8,t<m); corazones(P,.25,.25,1.3*lat(t)); luces((X,Y-.1,.55+TZ),-32,15,col=LT,d=1.8); CK(t,(0,1,(X-.10,Y-1.45,TZ+.62),(X-.01,Y,TZ+.36),42,4.5,(X,Y-.2,TZ+.4)),(m,.3,(X-.06,Y-1.25,TZ+.60),(X-.01,Y,TZ+.38),42,4.5,(X,Y-.2,TZ+.4)))
    return g
@toma('T06')
def _():
    A=ANGEL(); con_pato(A,False); X,Y=.34,1.25
    def g(T,t,f):
        viento(T); TZ=hielera(X,Y); W=.02*sn(T*1.3); pt=V((-.60,-.10,1.50+W)); b=ruta([(-.25,-.12,.24),(-.42,-.18,.34),(-.50,-.18,.62),(-.49,-.15,.95),(-.48,-.12,1.32),(-.50,-.10,1.56+W)]+[tuple(q) for q in rizo((-.60,-.10,1.66+W),.068,0,1.5,(1,0,0),(0,1,0),12,0,(0,0,.17))],44)
        P=JU(T,t,f,(X,Y,TZ,-8),lean=(-2,-5,0),mira=(-18,8),lid=(2,6,-4),ceja=(.010,-8),boca=(0,.9,0,0),brazos=((-1,b),(1,ruta([(.25,-.12,.22),(.36,-.17,.20),(.42,-.22,.22),(.40,-.29,.27),(.32,-.32,.29)]))),suelo=((14,.62,.4,.8),(60,.55,-.6,.7),(120,.55,.6,.7),(166,.62,-.4,.8),(300,.55,.8,.75),(240,.55,-.8,.75))); corazones(P,1.35*lat(t),.25,.25)
        o=SOMBRI(); o.location=P.M@V((-.60,-.10,1.74+W)); o.rotation_euler=(R(2),R(-5+2*sn(T*1.3)),R(20)); Ax=X-.92; A.pon(T,(Ax,Y+.12,su(Ax,Y+.12),10),lean=mas(vivo(T,2,.6),(0,0,0)),cab=mas(vivo(T,5,.8),(-3,0,tuple(kf(t,(0,(-6,0)),(.45,(12,0),.35)))[0])),mira=tuple(kf(t,(0,(0,3)),(.35,(14,-4),.18))),par=parp(T,6),lid=(-4,8,0),ceja=(.010,-4),boca=(0,.85,0,0),R_=CAE(-1),L_=CAE(1))
        luces((X-.45,Y,.75+TZ),-30,24,col=LT,d=2.3); CK(t,(0,1,(X-.46,Y-2.85,TZ+.62),(X-.46,Y,TZ+.62),38,6,(X-.3,Y,TZ+.6)),(0,1.9,(X-.44,Y-2.6,TZ+.64),(X-.46,Y,TZ+.64),38,6,(X-.3,Y,TZ+.6)))
    return g
@toma('T07')
def _():
    def g(T,t,f):
        viento(T); u=ss(.55,1.20,t); X=-1.02+.44*u; Y=.75; Z=su(X,Y); q=t*tau*3.2; k=pul(t,.5,1.25,.12); P=JU(T,t,f,(X,Y,Z+.03*abs(sn(q))*k,-34+22*u),lean=(-3,10*k,0),mira=(-16+8*u,-10),lid=(4+10*k,0,-4),ceja=(.010+.010*k,-14),boca=(.05+.5*k,-.5,.3*k,0),brazos=((-1,KB(t,(0,B_CAE(T,-1)),(.45,B_ALTO(T,-1,1.5),.2))),(1,KB(t,(0,B_CAE(T,1)),(.45,B_ALTO(T,1,1.5),.2)))),suelo=tuple((az+(14 if i<4 else 8)*k*sn(q+i*1.9),l*(1+.16*k*sn(q+i*2.6)),g_,r_) for i,(az,l,g_,r_) in enumerate(tent(T,SUE[:4]+((310,.92,.5,1),(230,.92,-.5,1)))))); latidos(P,t)
        luces((X,Y,.5+Z),30,18,col=LT,d=2.2); CK(t,(0,1,(-1.02,-2.05,.78),(-.98,1.2,.40),32,6,(X,Y,.4)),(0,2.2,(-.88,-1.75,.74),(-.76,1.2,.42),32,6,(X,Y,.4)))
    return g
@toma('T08')
def _():
    X,Y=X0,Y0; Z=su(X,Y); B0=ruta([(-.24,-.15,.17),(-.36,-.26,.16),(-.46,-.33,.20),(-.52,-.36,.30),(-.47,-.37,.38),(-.42,-.36,.36)]); B1=ruta([(-.24,-.15,.17),(-.40,-.26,.13),(-.58,-.36,.05),(-.74,-.40,-.02),(-.88,-.40,-.085),(-.98,-.36,-.10)]); PE=ruta([(.27,-.12,.24),(.36,-.20,.38),(.33,-.27,.53),(.25,-.315,.66),(.19,-.325,.735)])
    def g(T,t,f):
        viento(T); toca=ss(.95,1.05,t); tem=toca*(1-ss(1.05,1.75,t)); b=KB(t,(0,B0),(.10,B1,.85),(1.12,B0,.35)); b=b+np.outer(np.linspace(0,1,len(b))**2,(0,0,.012*sn(t*46)*tem)); P=JU(T,t,f,(X,Y,Z,-8),lean=mas((-3,6-5*toca,0),(0,.8*sn(t*46)*tem,0)),mira=(-17+3*toca,-13),lid=(4+8*toca,-4,-6),ceja=(.014+.008*toca,-16),boca=(.16+.25*toca,-.85,.1,.25*sn(t*30)*tem),par=0 if t<1.15 else parp(T,12),brazos=((-1,b),(1,PE)),suelo=((20,1,.4,1),(75,1,-.6,1),(125,1,.6,1),(165,.95,-.4,1),(300,.80,.8,1),(236,.76,-.8,.9))); latidos(P,t*1.25)
        luces((X,Y-.1,.55+Z),35,16,col=LT,d=1.7); CK(t,(0,1,(-.98,-1.72,.86),(-.84,1.0,.66),33,5.6,(X,Y-.2,.45)),(0,2,(-.96,-1.55,.80),(-.84,1.0,.62),33,5.6,(X,Y-.2,.45)))
    return g
@toma('T09')
def _():
    A=ANGEL(); con_pato(A,False); X,Y=.05,1.0; Z=su(X,Y)
    def g(T,t,f):
        viento(T); r=sn(t*24)*ss(.2,.4,t); A.pon(T,(X,Y,Z,18),lean=(-3+1.2*r,0,0),cab=mas(cab_h('angel',f,T),(-6+1.5*r,4,-4)),mira=(-6,-16),lid=(-10,14,3),ceja=(.014,2),boca=mas(hab('angel',f),(.12,.95,0,0)),par=0,R_=P_((-.36,-.36,.24),(-.55,-.75,-.30),(.1,.1,-1),'punta',(-1,.4,-.6)),L_=P_((.215,-.265,.05),(-.85,-.10,-.10),(-.1,1,.1),'abierta',(1,-.1,-.5)))
        luces((X,Y,1.28+Z),-32,22,col=LT); CK(t,(0,1,(X-.34,Y-1.95,1.08+Z),(X-.08,Y,1.15+Z),42,4.2,(X,Y-.2,1.2+Z)),(0,1.5,(X-.30,Y-1.80,1.08+Z),(X-.08,Y,1.16+Z),42,4.2,(X,Y-.2,1.2+Z)))
    return g
@toma('T10')
def _():
    X,Y=X0+.10,Y0; Z=su(X,Y); d=[ruta([(.25,-.12,.24),(.40,-.17,.48),(.42,-.17,.78),(.33,-.13,.99),(x+.09,-.04,1.135),(x,.02,1.140)]) for x in(.16,-.06)]
    def g(T,t,f):
        viento(T); op=abre('juanchi',f); k=.5+.5*sn(t*6.2-1.4); P=JU(T,t,f,(X,Y,Z,-4),lean=(-3,-5+7*k,0),mira=tuple(kf(t,(0,(16,6)),(.9,(-14,2),.3),(1.7,(0,1),.2))),lid=(-10,6,4),ceja=(.014,8),boca=bo('juanchi',f,1,.55,.15),brazos=((-1,B_CAE(T,-1)),(1,d[0]+(d[1]-d[0])*k))); latidos(P,t)
        luces((X,Y-.1,.6+Z),-32,14,col=LT,d=1.7); CK(t,(0,1,(X-.10,Y-1.42,Z+.72),(X+.04,Y,Z+.46),40,4.6,(X,Y-.14,Z+.55)),(0,2.4,(X-.06,Y-1.28,Z+.72),(X+.04,Y,Z+.48),40,4.6,(X,Y-.14,Z+.55)))
    return g
@toma('T11')
def _():
    A=ANGEL(); con_pato(A,True)
    def g(T,t,f):
        viento(T); q=T*tau*1.9; x=-.55-1.15*t; y=1.0-.10*t; x2=max(x,-3.6); z=su(max(x2,-4.0),y); e=ss(-1.4,-2.6,x2) if 0 else max(0,min(1,(-1.4-x2)/1.4)); A.pon(T,(x2,y,z,-90),lean=(6,3*sn(q),0),sube=-.03+.03*abs(sn(q+.6)),cab=(-4,0,4*sn(q)),mira=(0,0),boca=(.5,1,0,0),lid=(-4,8,0),ceja=(.014,-4),R_=P_((-.40,-.10+.05*sn(q),.38+.06*sn(q)),(-.7,-.2,.7),(0,-.6,-.7),'abierta',(-1,.4,-.4)),L_=P_((.40,-.10-.05*sn(q),.38-.06*sn(q)),(.7,-.2,.7),(0,-.6,-.7),'abierta',(1,.4,-.4)),pies=corre(q,.20,.13,.085))
        luces((x2,y,1.2),140,20,col=LT,d=2.2); CK(t,(0,1,(1.05,.02,1.12),(-1.6,1.0,.80),33,6,(x2,y,1.0)),(0,2.6,(.45,.05,1.08),(-2.6,1.0,.72),33,6,(x2,y,1.0)),mano=2)
    return g
def arrodillado(A,T,X,Y,rz,**k):
    d=dict(lean=mas(vivo(T,2,.5),(20,0,0)),sube=-.40,R_=SUPL(-1),L_=SUPL(1),resp=1,pies={s:((s*.12,.30,.02),-60) for s in(-1,1)}); d.update(k); A.pon(T,(X,Y,su(X,Y),rz),**d)
PX,PY=.10,.9; PZ=su(PX,PY)
def caido(P,T,**k):
    d=dict(lean=(4,87,0),sube=.283,mira=(0,0),par=1,lid=(0,0,0),ceja=(-.004,-14),boca=(0,-.35,0,0),suelo=()); d.update(k); P.pon((PX-.42,PY,PZ,0),**d); pulpo_tirado(P,PZ)
def che_oye(C,T,f,**k):
    hx=PX+.14; d=dict(lean=(76,0,0),sube=-.405,cab=(0,0,84),mira=(0,4),par=0,lid=(-8,6,-4),ceja=(.010,-14),boca=(.0,-.3,.1,0),resp=0,R_=MU((hx+.40,PY+.30,su(hx+.4,PY+.3)+.020),(-1,.1,-.25),(0,0,-1),'plana',(.5,1,.3)),L_=MU((hx+.38,PY-.27,su(hx+.38,PY-.27)+.020),(-1,-.1,-.25),(0,0,-1),'plana',(.5,-1,.3)),pies={s:((s*.12,.36,.02),-62) for s in(-1,1)}); d.update(k); C.pon(T,(hx+.80,PY+.02,su(hx+.8,PY),-90),**d)
PATOF=lambda:cosa('patof',lambda:personajes.pato(None))
def pato_lejos(T,x=-4.4,y=6.6): o=PATOF(); o.location=(x,y,.045+.03*sn(T*1.7)); o.rotation_euler=(R(4*sn(T*1.3)),R(5*sn(T*1.6+1)),R(60+12*sn(T*.4)))
@toma('T19')
def _():
    A,P=ANGEL(),PULPO(); con_pato(A,False)
    def g(T,t,f):
        viento(T); q=fr('Y ya no')[1]-t0; u=ss(-.25,.55,t); a=42+45*u-3*pul(t,.52,.60,.06,.12); caido(P,T,lean=(4,a,0),sube=.283*ss(20,87,a)**.5 if 0 else .283-.02*(1-u),par=kf(t,(0,.55),(.25,.35,.2),(.62,1,.35)),mira=(-8,-6),boca=(.12*(1-u),-.4,0,0)); c=1-ss(q+.15,q+1.0,t); corazones(P,(.9*c*lat(t,1.6) if c>.02 else 0) if c>.02 else -.9*ss(q+1.0,q+1.25,t),.8*lat(t,1.5),.8*lat(t,1.5,.1))
        arrodillado(A,T,PX-.40,PY+.80,16,lean=(16+6*u,0,0),cab=(2,0,2),mira=(10,-14),lid=(8,0,-8),ceja=(.016,-22),boca=(.25*(1-ss(.5,1.,t))+.10,-.9,.1,0),par=0,R_=K(t,(0,P_((-.27,-.40,.10),(.1,-.7,-.4),(0,-.3,-1),'suelta',(-1,.3,-.2))),(q-.1,SUPL(-1),.4)),L_=K(t,(0,P_((.27,-.40,.10),(-.1,-.7,-.4),(0,-.3,-1),'suelta',(1,.3,-.2))),(q-.1,SUPL(1),.4))); pato_lejos(T)
        luces((PX-.1,PY,.6+PZ),-20,16,col=LT,d=2.1); CK(t,(0,1,(PX-.40,PY-2.45,1.40),(PX-.14,PY+.3,.50),37,6,(PX,PY,.45)),(0,2.6,(PX-.24,PY-2.05,1.30),(PX-.06,PY+.3,.44),37,6,(PX,PY,.45)))
    return g
@toma('T20','T21')
def _():
    b=TID=='T21'; A,P,C=ANGEL(),PULPO(),CHEPE(); con_pato(A,False); sombrero_(C,(PX+.60,PY+1.02,20)); c1=fr('Uno'); d1,d2=[(pa(w,c1[1]-.01)[0]) for w in('uno','dos')]
    def g(T,t,f):
        viento(T); caido(P,T); g_=lambda x: .35+1.5*math.exp(-((T-x-.05)/.16)**2)
        corazones(P,-.95,*( (g_(d1),g_(d2)) if not b else (.35,.35)))
        w=pa('falta',c1[1])[0]-t0 if b else 9; che_oye(C,T,f,mira=tuple(kf(t,(0,(0,-3)),(.40,(-8,4),.15),(1.05,(8,4),.15))) if not b else tuple(kf(t,(0,(0,3)),(w,(-10,10),.15),(w+.7,(0,2),.15))),boca=hab('chepe',f,.9,-.1,.2),ceja=(.008+.006*b*ss(w,w+.15,t),-10-8*b*ss(w,w+.15,t)),par=parp(T,8) if b else (.55 if t<.35 else 0),lid=(-8+12*b*ss(w,w+.15,t),6,-4))
        arrodillado(A,T,PX-.40,PY+.80,16,cab=(2,0,2+6*b),mira=(12,-14) if not b else (14,-6),lid=(6+4*b,0,-8),ceja=(.014,-22),boca=(.12+.25*b*ss(w+.4,w+.6,t),-.9,.1,0),par=parp(T,6)); luces((PX+.1,PY,.6+PZ),-20,16,col=LT,d=2.0)
        if not b: CK(t,(0,1,(PX+.06,PY-2.6,1.02),(PX+.08,PY+.2,.58),38,6,(PX+.1,PY-.1,.45)),(0,2.0,(PX+.08,PY-2.3,.98),(PX+.10,PY+.2,.56),38,6,(PX+.1,PY-.1,.45)))
        else: CK(t,(0,1,(PX+.14,PY-1.62,.72),(PX+.18,PY,.52),44,4.5,(PX+.15,PY-.15,.5)),(0,1.7,(PX+.18,PY-1.42,.70),(PX+.22,PY,.52),44,4.5,(PX+.15,PY-.15,.5)))
    return g
@toma('T23')
def _():
    X,Y=-.78,1.05; Z=su(X,Y); PE=ruta([(.27,-.12,.24),(.36,-.20,.38),(.35,-.25,.55),(.29,-.29,.70),(.22,-.29,.80)])
    def g(T,t,f):
        viento(T); u=ss(.5,1.1,t); P=JU(T,t,f,(X,Y,Z,-62),lean=(1+3*u,0,0),mira=(-4,-2-8*ss(1.4,1.8,t)),lid=(-8,2,-6),ceja=(.010,-18),boca=(0,-.35,0,.1),par=max(parp(T,9),.5*ss(1.7,2.2,t)),brazos=((-1,B_CAE(T,-1)),(1,KB(t,(0,B_CAE(T,1)),(.35,PE,.6))))); corazones(P,1.1*lat(t),.5*lat(t,1,.1),.5*lat(t,1,.2))
        luces((X,Y,.55+Z),-100,13,col=LT,d=1.8); CK(t,(0,1,(X-.55,Y-1.75,Z+.52),(X-.12,Y+.2,Z+.42),38,5,(X,Y-.1,Z+.5)),(0,3.1,(X-.72,Y-1.45,Z+.50),(X-.10,Y+.2,Z+.44),38,5,(X,Y-.1,Z+.5)))
    return g
@toma('T24','T27')
def _():
    b=TID=='T27'; A,P=ANGEL(),PULPO(); con_pato(A,False)
    def g(T,t,f):
        viento(T); caido(P,T,par=1 if not b else .0,mira=(0,0),boca=(0,.3 if b else -.35,0,0)); 
        if b: latidos(P,t)
        else: corazones(P,-.95,.5*lat(t,1.4),.5*lat(t,1.4,.1))
        s_=.8*sn(t*15)*(not b); arrodillado(A,T,PX-.40,PY+.80,18,lean=(22,0,0),cab=mas(cab_h('angel',f,T),(6,s_,2)),mira=(12,-16),lid=(4,4,-10) if not b else (-6,10,-2),ceja=(.016,-24) if not b else (.014,-10),boca=mas(hab('angel',f),(0,-.75 if not b else .8,0,0)),par=parp(T,3,1.6),R_=SUPL(-1) if not b else P_((-.15,-.24,.22),(.75,-.25,.5),(.35,.9,.1),'abierta',(-1,.3,-.7)),L_=SUPL(1) if not b else P_((.24,-.36,.06),(.1,-.8,-.2),(-.2,.1,-1),'suelta',(1,.3,-.4)))
        luces((PX-.40,PY+.62,.95+PZ),-28,20,col=LT); CK(t,(0,1,(PX-.10,PY-.72,.86),(PX-.36,PY+.7,.80),40,4,(PX-.38,PY+.55,.9)),(0,2.0,(PX-.16,PY-.55,.88),(PX-.37,PY+.7,.82),40,4,(PX-.38,PY+.55,.9)))
    return g
@toma('T25','T28')
def _():
    b=TID=='T28'; P=PULPO(); A=ANGEL(); con_pato(A,False)
    def g(T,t,f):
        viento(T); u=ss(.02,.30,t); caido(P,T,par=((1-u*.96),1) if not b else (.06,.06+.94*pul(t,1.25,1.5,.08)),lid=(-12,10,0) if not b else (-8,10,-2),mira=(-10*u,10*u) if not b else tuple(kf(t,(0,(-4,12)),(1.0,(0,2),.2))),ceja=(.004+.008*u,-2) if not b else (.012,-10),boca=bo('juanchi',f,.9,.25 if not b else .8,.1),lean=(4+(3 if b else 0),87,0)); arrodillado(A,T,PX-.40,PY+.80,16,cab=(4,0,2),mira=(12,-16),ceja=(.014,-18),boca=(.1,-.6 if not b else .5,0,0))
        if b: corazones(P,1.35*lat(t),.7*lat(t,1,.12),.7*lat(t,1,-.1))
        else: corazones(P,-.95,.5*lat(t,1.3),.5*lat(t,1.3,.1))
        luces((PX,PY-.1,.45),-25,11,col=LT,d=1.6); CK(t,(0,1,(PX-.02,PY-1.28,.62),(PX+.0,PY,.30),42,4.5,(PX,PY-.15,.28)),(0,1.9,(PX-.0,PY-1.08,.58),(PX+.02,PY,.29),42,4.5,(PX,PY-.15,.28)),rol=0)
    return g
@toma('T26')
def _():
    P=PULPO()
    def g(T,t,f):
        viento(T); caido(P,T,par=.0+.0,mira=(0,4),lid=(-14,12,0),boca=(0,-.1,0,0)); g_=lambda x,w=.07: math.exp(-((t-x)/w)**2); on=g_(.34)*.7+g_(.50)*.45+g_(.98,.08)*1.3; 
        v=(1.0*lat(t-1.02+.12)+.4*g_(1.06,.12)) if t>1.02 else (on if on>.05 else -.95*(1-ss(.9,1.0,t))); corazones(P,v,.5*lat(t,1.2),.5*lat(t,1.2,.1)); luces((PX+.1,PY-.1,.45),-25,10,col=LT,d=1.5); CK(t,(0,1,(PX+.42,PY-.80,.62),(PX+.17,PY,.27),46,4,(PX+.18,PY-.12,.27)),(0,1.7,(PX+.40,PY-.68,.58),(PX+.17,PY,.27),46,4,(PX+.18,PY-.12,.27)),sh=2.2*(g_(1.05,.12)+g_(.36,.08)*.4))
    return g
def final(T,t,f,b):
    A,P,C=ANGEL(),PULPO(),CHEPE(); con_pato(A,False); X,Y=.22,1.15; Z=su(X,Y); TZ=hielera(X,Y); tz=TZ+.003; SU=((14,.62,.4,.8),(60,.55,-.6,.7),(120,.55,.6,.7),(166,.62,-.4,.8),(300,.55,.8,.75),(240,.55,-.8,.75)); return A,P,C,X,Y,Z,TZ,tz,SU
@toma('T29')
def _():
    sombrero_(CHEPE())
    def g(T,t,f):
        viento(T); A,P,C,X,Y,Z,TZ,tz,SU=final(T,t,f,0); q=sn(t*9); b=B_PLATO(1,T,.55,.46); P.plano=True; P.pon((X+.04,Y-.03,tz,-6),lean=(-3+1.0*q,2*q,0),mira=(0,2),par=.92,lid=(0,10,0),ceja=(.012,-4),boca=(.05+.05*q,.95,.25+.25*q,.2*q),brazos=((-1,B_ALTO(T,-1,1.)),(1,b)),suelo=SU); plato_en(P,0,b,.0085,-10,False); latidos(P,t); A.pon(T,(X-.74,Y+.30,su(X-.74,Y+.3),24),lean=vivo(T,2,.6),cab=(3,0,4),mira=(12,-6),par=parp(T,6),lid=(-4,8,0),ceja=(.010,-6),boca=(0,.9,0,0),R_=CAE(-1),L_=CADERA(1)); C.pon(T,(X+.86,Y+.86,su(X+.86,Y+.86),-16),cab=mas(vivo(T,4,.6),(4,0,-6)),mira=(-10,-6),lid=(-10,14,2),ceja=(.013,-2),par=parp(T,8),boca=(.12,1,0,0),R_=CADERA(-1),L_=CADERA(1))
        luces((X-.1,Y,1.0+Z),-25,18,col=LT,d=2.2); CK(t,(0,1,(X-.02,Y-1.75,TZ+.56),(X+.0,Y+.3,TZ+.46),36,5.5,(X,Y,TZ+.4)),(0,2.4,(X-.06,Y-2.15,TZ+.62),(X-.03,Y+.3,TZ+.44),36,5.5,(X,Y,TZ+.4)))
    return g
@toma('T30')
def _():
    CU=cosa('cuenta',cuenta); sombrero_(CHEPE()); AR=ruta([(-.24,-.17,.24),(-.36,-.28,.27),(-.44,-.34,.36),(-.47,-.35,.47),(-.44,-.355,.56)]); AB=ruta([(-.24,-.17,.22),(-.34,-.24,.17),(-.42,-.28,.14),(-.47,-.31,.16),(-.46,-.32,.20)])
    def g(T,t,f):
        viento(T); A,P,C,X,Y,Z,TZ,tz,SU=final(T,t,f,1); w=pa('son',fr('Desde ayer')[1])[0]-t0; m=pa('comida',fr('Desde ayer')[1])[0]-t0; u=ss(w-.10,w+.30,t); a=KB(t,(0,AB),(w-.10,AR,.4))
        P.plano=True; P.pon((X+.04,Y-.03,tz,-6),lean=mas(vivo(T,3,.7),(-2,-5*u,0)),mira=tuple(kf(t,(0,(0,2)),(w-.15,(-16,4),.2))),lid=(-6-14*u,8,4*u),par=max(parp(T,12),0),ceja=(.004,10*u),boca=(.05+.27*u,1,0,.25*u),brazos=((-1,a),(1,ruta([(.26,-.12,.22),(.36,-.16,.32),(.36,-.22,.46),(.30,-.28,.52),(.24,-.29,.46)]))),suelo=tent(T,SU,.4)); latidos(P,t); q=a[-1]
        CU.location=P.M@V((q[0]-.03,q[1]-.070,q[2]-.03))+V((-.045,-.012,-.10)) if u>.0 else (0,0,-600); CU.rotation_euler=(R(4),R(-5+(1-u)*24),R(4)); e=ss(m+.15,m+.45,t)
        A.pon(T,(X-.74,Y+.30,su(X-.74,Y+.3),24),lean=mas(vivo(T,2,.6),(4*u,0,0)),cab=mas(vivo(T,5,.6),(4+5*u-4*e,0,6)),mira=tuple(kf(t,(0,(12,-4)),(w+.15,(12,-20),.15),(m+.55,(14,-6),.15))),par=max(parp(T,6),pul(t,m+.05,m+.12,.05)),lid=(-2+16*u,4-6*u,0),ceja=(.010+.008*u,-8),ceja2=.008*e,boca=(.02+.30*u,.8-1.5*u,.3*u,.3*e),R_=CAE(-1),L_=K(t,(0,CADERA(1)),(m+.10,CABEZA(1),.35)))
        C.pon(T,(X+.72,Y+.66,su(X+.72,Y+.66),-16),lean=vivo(T,4,.6),cab=mas(vivo(T,4,.7),(4,0,-6)),mira=(-10,-6),lid=(-10,14,2),ceja=(.013,-2),par=parp(T,8),boca=(.10+.40*e*(.7+.3*sn(t*20)),1,0,0),R_=CADERA(-1),L_=CADERA(1))
        luces((X-.1,Y,1.0+Z),-25,18,col=LT,d=2.2); CK(t,(0,1,(X-.10,Y-2.75,1.36),(X-.05,Y+.4,1.00),34,6.5,(X-.2,Y,1.0)),(w-.2,.6,(X-.18,Y-2.55,1.36),(X-.13,Y+.4,1.03),34,6.5,(X-.2,Y,1.0)))
    return g
