"""Muñecos con poses, boca y objetos en la mano."""
from gente_f import *; import poses as PO, gente_f as F_
from base_m import sua,sal,ent,lp,V
PO.ST['mochila']=False
EX.update(calma=E(ci=.012,ce=.004,ex=1.0,ey=1.02,ls=.16,pu=1.0,mw=.056,mh=0.,mc=.35),dormido=E(ls=.0,ap=0.,bl=1.,mw=.034,mh=.022,mc=0.),pena=E(ci=.055,ce=-.012,ex=1.06,ey=1.14,ls=.10,pu=.95,my=-.5,mw=.060,mh=0.,mc=-.9),furia=E(ci=-.056,ce=.038,ex=1.06,ey=1.05,ls=.16,li=.05,la=1.4,pu=.85,mw=.104,mh=.070,mc=-.35,le=1,jaw=.06,roj=.6,tem=.4),harto=E(ci=.0,ce=.0,ex=1.0,ey=.95,ls=.50,pu=.95,mw=.060,mh=0.,mc=-.35),feliz=E(ci=.040,ce=.030,ex=1.06,ey=1.12,pu=1.1,mw=.110,mh=.070,mc=.6,le=1),pero=E(ci=.03,ce=.0,cd=.03,ex=1.05,ey=1.1,ls=.08,pu=.8,mw=.05,mh=.0,mc=-.4),serio=E(ci=-.012,ce=.006,ex=1.,ey=1.,ls=.26,pu=1.,mw=.055,mh=0.,mc=-.25),creido=E(ci=.02,ce=.02,cd=.05,ex=1.02,ey=1.,ls=.42,pu=1.1,mw=.09,mh=.02,mc=1.,dt=1,ma=.02))
for q_ in EX.values(): q_['on']=min(q_['on'],1.)
L_=lambda c,m,a=0.:((-c[0],c[1]),(-m[0],m[1]),a)
P_=lambda c,m,a=0.:((c[0],c[1]),(m[0],m[1]),a)
PZ=dict(lados=((.33,1.02),(.36,.78),0),caja=((.36,1.0),(.262,.985),0),arriba=((.42,1.36),(.38,1.68),1),cara=((.36,1.10),(.235,1.40),.7),jarra=((.42,1.04),(.21,.86),0),saluda=((.42,1.28),(.50,1.60),1),pecho=((.35,.98),(.10,1.06),.5),tapa=((.35,1.14),(.095,1.50),1),senala=((.38,1.20),(.62,1.27),.15),abajo=((.36,1.0),(.52,.72),.3),piensa=((.35,1.0),(.13,1.255),0),ofrece=((.42,1.55),(.262,2.02),0),abraza=((.35,.98),(.20,1.13),0),cuelga=((.27,1.46),(.055,1.80),0),alza=((.30,1.44),(.24,1.80),1),frente=((.34,1.08),(.30,1.22),1),cruz=((.35,1.0),(-.10,1.05),0),boca=((.40,1.14),(.225,1.40),.6),mira=((.35,.98),(.12,1.20),0),baja=((.35,.94),(.13,1.03),0),plato=((.34,.98),(.15,1.00),0),manub=((.38,1.0),(.40,1.02),0),carga=((.42,1.30),(.30,1.66),.4),sacu=((.36,1.0),(.21,.86),0))
def lado_p(n,k): c,m,a=PZ[n]; return (np.array((k*c[0],c[1])),np.array((k*m[0],m[1])),a)
def brazos(b,u,d=.24):
    """b: 'caja' | ('caja','saluda') | [(t,pose),...]"""
    L=b if isinstance(b,list) else [(-9,b)]; f=lambda q:[lado_p(q if isinstance(q,str) else q[i],(-1,1)[i]) for i in(0,1)]; r=f(L[0][1])
    for ti,q in L[1:]:
        if u<=ti: break
        g=f(q); w=(u-ti)/d; k=1-math.exp(-w*3.4)*math.cos(w*2.4) if w<3 else 1.; r=[tuple(x+(y-x)*k for x,y in zip(r[i],g[i])) for i in(0,1)]
    return [(tuple(c),tuple(m),max(0,min(1,a))) for c,m,a in r]
def boca(e,t,on,se=0.,f=1.):
    """labios provisionales mientras no hay voz: sílabas"""
    if not on: return e
    q=t*5.6+se; i=int(q); g=np.random.default_rng(i*7+int(se*10)); h=(.018,.050,.075,.030,.060)[int(g.integers(5))]*f; w=(.050,.076,.092,.064)[int(g.integers(4))]; s=math.sin(math.pi*(q-i))**.6; return {**e,'mw':w,'mh':.012+h*s,'dt':0.,'le':1. if h*s>.03 else 0.,'on':0.,'jaw':h*s*.7,'ap':e['ap'] if e['ap']<.5 else e['ap']}
def ojos(e,t,se,mir): 
    if mir: e={**e,'mx':mir[0],'my':mir[1]}
    if e['ap']<.5 and e['bl']<.5 and (t*1.0+se*1.7)%3.1<.10: e={**e,'bl':1.}
    return e
def pizza2(ab=0.,reb=1,pio=None,t=0.):
    """caja; ab = cuánto se abre la tapa (0 a 1)"""
    if ab<=.02: return pizza(z=1.12)
    d=Dib(.020); h=.09+.30*ab; d.f(Polygon([(-.25,.115),(-.235,h+.02),(.235,h+.02),(.25,.115)]),'#f0c58a',som='#cf9a58',d=.02); d.f(elip(0,(h+.13)/2,.09,.085*ab),'#e0463c',0); d.f(Polygon([(-.25,.035),(-.225,.115),(.225,.115),(.25,.035)]),'#8a5a34'); 
    if reb: d.f(Polygon([(-.13,.050),(.13,.050),(0,.118)]).buffer(.012),'#ffd45c',som='#e79f1e',d=.012); [d.f(elip(x,y,.020,.011),'#c5382f',0) for x,y in((-.05,.062),(.045,.060),(0,.085))]
    if pio is not None: d.mete(mueve(gotera(t,.50,pio),0,.075))
    d.f(box(-.25,-.045,.25,.035),'#e3ac68',som='#b67d3d',d=.02); d.f(box(.105,-.075,.205,.020),'#fffdf4',.009); [d.l([(.12,y),(.12+w,y)],.0045,'#8f8a9c') for y,w in((.002,.06),(-.018,.05),(-.038,.068))]; return mueve(d,e=1.12)
def costal(d,arriba=.90,n=0):
    c,cs=[('#c79a5e','#9a7038'),('#b98a55','#8a6234'),('#d3aa70','#a57c44')][n%3]; F=blob([(-.255,arriba),(-.285,.55),(-.30,.18),(-.24,.02),(0,-.005),(.24,.02),(.30,.18),(.285,.55),(.255,arriba),(.12,arriba-.025),(-.12,arriba-.025)],5); d.f(F,c,som=cs,d=.06); d.l([(-.25,arriba-.055),(0,arriba-.085),(.25,arriba-.055)],.010,cs); q=box(-.10,.32,.07,.50); d.f(A.rotate(q,8),'#e0463c' if n%2 else '#3fa7a0',.012); [d.l([(x,.29),(x+.01,.33)],.006,N) for x in(-.07,-.01,.04)]
def cuchara(d,x,y,huevo=True,g=0,rot=0):
    d.f(LineString([(x*.2,y),(x,y-.075)]).buffer(.012),'#c9d2de',.010); d.f(elip(x,y-.085,.062,.028),'#dfe6ef',.012); huevo and d.f(A.rotate(elip(x,y-.022,.048,.060),rot,origin=(x,y-.05)),'#fff6e6',som='#d9c7a8',d=.015)
def venda(d,x,y,k=1.1,c='#e0463c'): d.f(A.scale(blob([(-.268,.065),(0,.085),(.268,.065),(.268,-.050),(0,-.045),(-.268,-.050)],5),k,k,origin=(0,0)).buffer(0) if 0 else A.translate(A.scale(blob([(-.262,.065),(0,.085),(.262,.065),(.262,-.050),(0,-.045),(-.262,-.050)],5),k,k,origin=(0,0)),x,y),c,som='#a52c2a',d=.02); [d.l([(x+k*.24*s,y+.01),(x+k*.33*s,y-.06-.03*j)],.018,c) for s in(1,) for j in(0,1)]
def papelito(tx=None,t=0.,oro=False,w=.30,h=.20):
    d=Dib(.016); c,cs=('#ffcf3a','#d99a1e') if oro else ('#fffdf4','#d8d2c0'); d.f(box(-w,-h,w,h),c,som=cs,d=.02)
    if oro: [d.f(box(-w+.03,s*(h-.045)-.007,w-.03,s*(h-.045)+.007),'#c5472f',0) for s in(-1,1)]
    if tx: cifra(d,tx,0,0,h*1.0,'#a01c1c',.2)
    return d
def lineas(n=9,r=.5,r2=.75,c='#fff6ea',w=.012,a0=0,a1=360): 
    d=Dib(); [d.f(LineString([(r*math.cos(a),r*math.sin(a)),(r2*math.cos(a),r2*math.sin(a))]).buffer(w),c,.006) for a in np.radians(np.linspace(a0,a1,n,endpoint=a1-a0<360))]; return d
def reloj(m,s=0.):
    """m = minutos que faltan para las 12"""
    d=Dib(.05); d.f(elip(0,0,.98,.98),'#e0463c',som='#a52c2a',d=.05); d.f(elip(0,0,.80,.80),'#fff6e0',.03); 
    for i in range(12): a=math.pi/2-i*tau_/12; d.f(LineString([(.66*math.cos(a),.66*math.sin(a)),(.74*math.cos(a),.74*math.sin(a))]).buffer(.030 if i%3==0 else .016),N,0)
    a=math.pi/2+m*tau_/60; d.f(LineString([(0,0),(.60*math.cos(a),.60*math.sin(a))]).buffer(.035),N,0); a2=math.pi/2+m*tau_/720; d.f(LineString([(0,0),(.38*math.cos(a2),.38*math.sin(a2))]).buffer(.050),N,0); 
    if s is not None: a3=math.pi/2-s*tau_/60; d.f(LineString([(0,0),(.68*math.cos(a3),.68*math.sin(a3))]).buffer(.014),'#e0463c',0)
    d.f(elip(0,0,.06,.06),'#e0463c',.02); return d
def pinata(t,palo=0.,ang=0.,enojo=1.):
    """piñata gigante con forma de rocola; colgada: (0,0) es el gancho"""
    d=Dib(.04); d.l([(0,0),(0,.9)],.02,'#5b3a24'); F=Polygon([(-.95,-2.7),(-.95,-1.0)]+[(.95*math.cos(a),-1.0+.95*math.sin(a)) for a in np.linspace(math.pi,0,24)]+[(.95,-1.0),(.95,-2.7)]); d.f(F,BA[1])
    fl=Dib(); flecos(fl,F,-2.75,0,BA,.17,0); d.mete(fl)
    for k in(-1,1): d.f(elip(k*.36,-1.0,.27,.29),'#fffdf6',.035); d.f(elip(k*.33,-1.03,.11,.13),N,0); d.f(LineString([(k*.10,-.78),(k*.62,-.60)]).buffer(.045),N,0)
    M=blob([(-.5,-1.75),(0,-1.62),(.5,-1.75),(.35,-2.15),(0,-2.25),(-.35,-2.15)]); d.f(M,'#3d0d16',.035); [d.f(Polygon([(x-.09,-1.66),(x+.09,-1.66),(x,-1.85)]).intersection(M),'#fff6df',.012) for x in(-.33,-.11,.11,.33)]
    s=np.array((.92,-1.55)); a=rad(ang); 
    if palo>0:
        m=s+np.array((math.cos(a),math.sin(a)))*.85; d.f(LineString([tuple(s),tuple(m)]).buffer(.10),BA[0],.035); u=np.array((math.cos(a-.35),math.sin(a-.35))); d.f(LineString([tuple(m-u*.3),tuple(m+u*1.9)]).buffer(.065),'#a86b38',som='#7a4a22',d=.03); d.f(elip(m[0],m[1],.16,.16),BA[2],.035)
    d.f(LineString([(-.92,-1.6),(-1.35,-2.1)]).buffer(.10),BA[0],.035); d.f(elip(-1.35,-2.1,.15,.15),BA[2],.035); return d
def mesa_huevos(n=9):
    d=Dib(.03); d.f(box(-2.6,0,2.6,.62),'#c5472f',som='#8f2a22',d=.05); [d.f(box(-2.6+.65*i,0,-2.6+.65*i+.325,.62),'#fff1d6',0) for i in range(8)]; d.f(box(-2.75,.60,2.75,.74),'#8a5a34',som='#5b3a24',d=.03); return d
def huevo(t,abre=0.,r=1.,ojosd=True):
    d=Dib(.03); d.f(elip(0,.30,.23,.30),'#fff6e6',som='#d9c7a8',d=.05); 
    if ojosd: [ (d.f(elip(k*.08,.32,.045,.05),'#fffdf6',.012),d.f(elip(k*.075,.32,.018,.02),N,0),tr(d,[(k*.03,.36),(k*.13,.40)],.014)) for k in(-1,1)] if r<0 else None
    P=[(-.23,.30),(-.14,.36),(-.07,.27),(.02,.37),(.10,.28),(.17,.35),(.23,.29)]; abre>0 and d.l([p for p in P[:max(2,int(len(P)*abre))]],.013,N,False); return d
def oso_p(c='#ff8a2b',cs='#c9601a'):
    d=Dib(.035); [d.f(elip(k*.30,.20,.20,.17),c,som=cs) for k in(-1,1)]; d.f(elip(0,.52,.44,.48),c,som=cs,d=.08); d.f(elip(0,.48,.26,.30),'#ffe2b8',0); [d.f(A.rotate(elip(k*.46,.66,.14,.26),k*35),c,som=cs) for k in(-1,1)]; [d.f(elip(k*.29,1.48,.15,.15),c,som=cs) for k in(-1,1)]; [d.f(elip(k*.29,1.48,.075,.075),'#ffe2b8',0) for k in(-1,1)]; d.f(elip(0,1.18,.40,.37),c,som=cs,d=.07); d.f(elip(0,1.07,.17,.13),'#ffe2b8',.02); d.f(elip(0,1.13,.055,.04),N,0); [d.f(elip(k*.15,1.26,.040,.048),N,0) for k in(-1,1)]; [d.f(elip(k*.15+.012,1.275,.013,.013),'#ffffff',0) for k in(-1,1)]; d.l([(-.07,1.045),(0,1.02),(.07,1.045)],.014); return d
def moto_f(t=0.,luz=True):
    """moto de frente; llanta en (0,0)"""
    d=Dib(.026); d.f(elip(0,.30,.10,.31),'#2b2433',som='#17131d',d=.03); d.f(elip(0,.30,.035,.17),'#8d93a6',0); [d.l([(k*.13,.30),(k*.12,.78)],.022,'#8d93a6') for k in(-1,1)]; d.f(blob([(-.15,.56),(0,.66),(.15,.56),(.13,.47),(0,.52),(-.13,.47)],5),'#f0b13a',som='#b87518',d=.02); d.f(blob([(-.20,.72),(-.17,.98),(0,1.06),(.17,.98),(.20,.72),(0,.66)]),'#f0b13a',som='#b87518',d=.04); d.f(elip(0,.86,.125,.125),'#fff6cf' if luz else '#b9c2cf',.022); d.l([(-.44,1.02),(-.2,1.0),(.2,1.0),(.44,1.02)],.020,'#3a3f52' if luz is not None else '#a9b2c6'); [d.f(LineString([(k*.36,1.02),(k*.47,1.025)]).buffer(.030),'#17131d',.01) for k in(-1,1)]; [d.l([(k*.30,1.02),(k*.38,1.22)],.010,'#3a3f52' if luz is not None else '#a9b2c6') or d.f(elip(k*.40,1.26,.065,.045),'#9fc3e6',.016) for k in(-1,1)]; return d
def humo_d(t,n=5,c='#d8d2dc'):
    d=Dib(.018); 
    for j in range(n): q=(t*.7+j/n)%1; d.f(elip(.25*math.sin(j*2.1+t)*q,q*1.3,.10+.16*q,.09+.14*q),c,.014 if q<.8 else 0)
    return d
def plato(d,x,y,r=.13): d.f(elip(x,y,r,r*.95),'#fbf7ec',som='#cfd3de',d=.02); d.f(elip(x,y,r*.6,r*.56),'#e6ecf2',0)
def bandeja(d,x,y): d.f(elip(x,y,.27,.055),'#c9d2de',som='#8d93a6',d=.015)
def espuma(d,L): [d.f(elip(x,y,r,r),'#ffffff',.008) for x,y,r in L]
