import mar_t as MT, cedeno2 as C2
EXG=-.12; C2.cedeno2(RAP); MT.de_dia('#b4c6d3'); MT.costa(RAP); MT.de_dia('#b4c6d3'); cielo(27,-128,.13,.62,1.0,5.2,4.4,'#ffdcb4',est=(.7,1.2,0))
for o in S.collection.objects:
    if o.name.split('.')[0] in('Mar',): o.hide_render=True
AX,AY=-105.,4.
_,OLA=MT.mar_abierto(AX,AY,1.2)
def flota(x,y,T,e=.8):
    h=lambda a,b: float(MT.altura(np.array(a),np.array(b),T,1.2)); z=h(x,y); return z,(-math.degrees(math.atan((h(x,y-e)-h(x,y+e))/(2*e))),-math.degrees(math.atan((h(x+e,y)-h(x-e,y))/(2*e))))
LT='#ffeeda'
def angel_mar(T,rz,**k):
    A=ANGEL(); con_pato(A,True); z,(ix,iy)=flota(AX,AY,T); OLA(T,((AX,AY,.36),)); d=dict(lean=(ix*.3+3,iy*.3,0),cab=(-2,0,0),R_=REP(-1),L_=REP(1),pies={s:((s*.12,.10*s,.10),20) for s in(-1,1)}); d.update(k); A.pon(T,(AX,AY,z-.665,rz),**d); return A,z
@toma('I2')
def _():
    def g(T,t,f):
        A,z=angel_mar(T,-90+18,mira=(10,4),lid=(12,-2,-6),ceja=(.020,-20),boca=(.75,-.5,.35,0),L_=SALUDA(1),cab=(-6,0,10)); luces((AX,AY,z+.45),-30,20,col=LT,d=2.0); CK(t,(0,1,(AX-2.9,AY-.66,z+.92),(AX+2,AY+.20,z+.38),30,6,(AX,AY,z+.4)))
    return g
@toma('I3')
def _():
    def g(T,t,f):
        A,z=angel_mar(T,-90,L_=SALUDA(1),R_=SALUDA(-1),boca=(.8,-.4,.3,0)); LUZ and [setattr(o,'hide_render',True) for o in LUZ]; CK(t,(0,1,(AX-16,AY-5,11.5),(AX+14,AY+3,-1.0),26,11,(AX,AY,z)))
    return g

# ================= TOMAS DEL VIDEO =================
import utiles_t
def pulpo_mar(T,x,y,hund,rz,cosas=(),**k):
    """Juanchi en el agua con la cabeza afuera; hund = cuánto queda debajo"""
    P=PULPO(); z=float(MT.altura(np.array(x),np.array(y),T,1.2)); d=dict(suelo=(),lean=(-8,0,0)); d.update(k); P.pon((x,y,z-hund,rz),**d); return P,z
@toma('T12')
def _():
    c=fr('Y el mar')
    def g(T,t,f):
        w=pa('conmigo',c[1])[0]-t0; u=ss(w-.35,w-.05,t); A,z=angel_mar(T,-90+14,cab=(-14+16*u,0,tuple(kf(t,(0,(4,0)),(w-.1,(-34,0),.25),(w+.55,(20,0),.3)))[0]),lean=(-7+9*u,0,0),mira=tuple(kf(t,(0,(0,0)),(w-.15,(-18,2),.12),(w+.5,(18,2),.15))),par=1-u,lid=(0+14*u,0,-4*u),ceja=(.006+.014*u,2-18*u),boca=(.25*u,.9-1.3*u,.3*u,0),R_=K(t,(0,REP(-1)),(w,P_((-.30,-.26,.20),(-.2,-.8,.4),(.2,.2,-1),'abierta',(-1,.5,-.3)),.2)),L_=REP(1)); luces((AX,AY,z+.45),-30,20,col=LT,d=2.0); [setattr(q.o,'hide_render',True) for q in A.short.values()]   # bajo el agua no se ve
        CK(t,(0,1,(AX-1.75,AY-.35,z+.86),(AX,AY+.02,z+.50),40,4.5,(AX,AY,z+.5)),(w-.4,1.1,(AX-6.2,AY-1.7,z+2.5),(AX+4,AY+.8,z+.35),34,7,(AX,AY,z+.4)))
    return g
@toma('T13')
def _():
    def g(T,t,f):
        op=abre('angel',f); A,z=angel_mar(T,-90+18,mira=(12,4),lid=(14,-2,-7),ceja=(.022,-22),boca=(max(.35,op)*1.05,-.6,.35,0),cab=(-8,2*sn(T*7),10),L_=P_((.40+.05*sn(t*11),-.16,.50),(.25*sn(t*11),-.15,1),(-.4,-1,.1),'abierta',(.8,.3,-.8)),R_=P_((-.40+.05*sn(t*11+2),-.16,.48),(.25*sn(t*11+2),-.15,1),(.4,-1,.1),'abierta',(-.8,.3,-.8))); luces((AX,AY,z+.45),-30,20,col=LT,d=2.0); CK(t,(0,1,(AX-2.3,AY-.52,z+.80),(AX+2,AY+.16,z+.50),32,5.6,(AX,AY,z+.5)),(0,1.0,(AX-1.95,AY-.44,z+.78),(AX+2,AY+.14,z+.54),32,5.6,(AX,AY,z+.5)),sh=.5)
    return g
@toma('T14')
def _():
    def g(T,t,f):
        A,z=angel_mar(T,-90,cab=(0,0,24*sn(t*1.5)),L_=P_((.38+.06*sn(t*9),-.14,.52),(.3*sn(t*9),-.1,1),(-.3,-1,.1),'abierta',(.8,.3,-.8)),R_=REP(-1),boca=(.6,-.5,.3,0)); [setattr(o,'hide_render',True) for o in LUZ]; CK(t,(0,.01,(AX-9,AY-3,6.2),(AX+13,AY+2.2,-.6),28,9,(AX,AY,z)),(0,3.6,(AX-22,AY-6,15.5),(AX+14,AY+4,-1.5),28,11,(AX,AY,z)))
    return g
@toma('T15')
def _():
    c=fr('Y de pronto')
    def g(T,t,f):
        w=pa('algo',c[1])[0]-t0; x=AX+7.2-1.6*t; y=AY+.55-.20*t; e=ss(w-.55,w+.15,t); A,z=angel_mar(T,90-10,cab=(2,0,-8),mira=(-6,0)); u=1-e; P,zp=pulpo_mar(T,x,y,.60-.33*e+.02*sn(T*5),-90,mira=(0,3),lid=(6,-2,-6),ceja=(.010,-16),boca=(.10,-.5,.2,0),lean=(6,6*sn(T*5),0),brazos=((-1,ruta([(-.26,-.12,.24),(-.44,-.22,.34),(-.52,-.45,.40+.10*sn(T*5)),(-.46,-.70,.34+.14*sn(T*5)),(-.40,-.92,.20+.10*sn(T*5))])),(1,ruta([(.26,-.12,.24),(.44,-.22,.34),(.52,-.45,.40-.10*sn(T*5)),(.46,-.70,.34-.14*sn(T*5)),(.40,-.92,.20-.10*sn(T*5))])))); corazones(P,1.0*lat(t,.7),.6,.6); OLA(T,((AX,AY,.36),(x,y,.17),(x+.45,y,.26),(x+1.0,y,.38)))
        luces((x-.3,y,zp+.5),-60,16*e+.01,col=LT,d=2.0); [setattr(o,'visible_glossy',False) for o in LUZ]; CK(t,(0,1,(AX-1.15,AY-.62,z+1.02),(AX+5,AY+.52,z+.30),38,7,(AX+3.2,AY+.5,z+.3)),(w-.3,1.5,(AX-1.0,AY-.42,z+1.12),(x,y-.10,zp+.22),42,7,(x,AY+.5,z+.3)))
    return g
@toma('T18')
def _():
    def g(T,t,f):
        k=.5+.5*sn(t*4.2-1.2); A,z=angel_mar(T,90-8,mira=(tuple(kf(t,(0,(-14,2)),(.8,(0,0),.2)))[0],-2),cab=(0,0,tuple(kf(t,(0,(-34,0)),(.75,(-4,0),.3)))[0]),lid=(6,2,-6),ceja=(.014,-16),boca=(.18,-.2,.3,0)); x,y=AX-.92+.03*k,AY+.30; h=ruta([(-.24,-.13,.24),(-.38,-.24,.36),(-.42,-.42,.44),(-.36,-.60,.42),(-.24,-.70+.03*k,.34)]); h2=ruta([(.24,-.13,.24),(.38,-.24,.36),(.42,-.42,.44),(.40,-.60,.42),(.30,-.76+.03*k,.34)])
        P,zp=pulpo_mar(T,x,y,.21,90-6,mira=(-2,6),par=.42+.35*pul(t,.9,1.3,.2),lid=(0,0,-8),ceja=(.004,-20),boca=(.30*k+.08,-.6,.3,0),lean=(8+5*k,4*sn(t*4.2),0),brazos=((-1,h),(1,h2))); corazones(P,.55*(1+.6*sn(t*17)*(sn(t*5)>0)),.6,.6); OLA(T,((AX,AY,.37),(x,y,.17),(x-.5,y,.28),(x-1.1,y,.42)))
        luces((AX-.2,AY+.1,z+.6),150,26,col=LT,d=2.1); CK(t,(0,1,(AX+1.45,AY+2.25,z+.95),(AX-.42,AY+.10,z+.42),36,6,(AX-.2,AY,z+.45)),(0,2.2,(AX+1.55,AY+1.85,z+.90),(AX-.36,AY+.08,z+.42),36,6,(AX-.2,AY,z+.45)),mano=2)
    return g
@toma('T31')
def _():
    PT=cosa('pato31',lambda:personajes.pato(None)); [setattr(o,'hide_render',True) for o in LUZ]
    def g(T,t,f):
        z,(ix,iy)=flota(AX,AY,T); w=pa('sigue',fr('Y el pato')[1])[0]-t0; PT.location=(AX,AY,z+.045); PT.rotation_euler=(R(ix*.6),R(iy*.6),R(-90+tuple(kf(t,(0,(150,0)),(w-.35,(8,0),1.1)))[0]+4*sn(T*2))); OLA(T,((AX,AY,.36),)); luces((AX,AY,z+.2),-35,9,col=LT,d=1.8); CK(t,(0,1,(AX-4.6,AY-1.0,z+1.25),(AX+3,AY+.6,z+.55),32,7,(AX,AY,z+.1)),(.1,2.6,(AX-1.75,AY-.36,z+.62),(AX+3,AY+.62,z+.42),32,5.6,(AX,AY,z+.15)))
    return g
