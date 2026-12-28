"""Personajes de El jugador que nadie contó: todo de diseño propio, planos con contorno negro."""
import sys,os; A0=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A0,A0+'/com']
from expre import *
import poses as PO, gente2 as G2
from gente2 import pol, mano
from shapely.ops import unary_union
rad=math.radians
def mueve(d,x=0,y=0,g=0,e=1,o=(0,0)): return d.mueve(lambda q:A.translate(A.rotate(A.scale(q,e,e,origin=o),g,origin=o),x,y))
def tr(d,P,w,c=N): d.f(LineString(curva(P,6,False) if len(P)>2 else P).buffer(w,8),c,0)
# ---------- cara general
def caraf(e,piel=('#c98a5e','#9a6240'),yaw=0,t=0.,atras=None,adel=None,forma=None,ojo=1.,ceja=('#2a1d20',.0185),labio=None,arr=0.,naris=1.,cachete=None,lentes=None,oreja=1.):
    """atras/adel: funciones que pintan el pelo detrás o encima; arr = arrugas"""
    d=Dib(.020); P1,P2=piel; P1=mx3(P1,'#e0563c',sol_(e['roj'],0,1)*.6); J=max(0,e['jaw'])*.62; y=yaw*.075
    if atras: atras(d)
    for k in(-1,1): oreja and d.f(elip(k*.258+y*-.2,-.035,.046*oreja,.062*oreja),P1,som=P2,d=.015)
    cab=blob(forma or [(.255*math.cos(a),(.285*math.sin(a) if math.sin(a)>0 else (.285+J)*math.sin(a))) for a in np.linspace(0,tau_,20)[:-1]]); d.f(cab,P1,som=P2,d=.026); cl=cab.buffer(-.004)
    if cachete: [d.f(elip(k*.155+y,-.115,.043,.028).intersection(cl),cachete,0) for k in(-1,1)]
    ZE=-.018
    if arr:
        for k in(-1,1):
            for j in(0,1): tr(d,[(k*(.198)+y,ZE-.012-.026*j),(k*(.226)+y,ZE-.002-.036*j)],.0052,P2)
            tr(d,[(k*.052+y,ZE-.092),(k*.09+y,ZE-.100),(k*.125+y,ZE-.088)],.0052,P2); tr(d,[(k*.100+y,-.135),(k*.120+y,-.17),(k*.112+y,-.205)],.0058,P2)
    for k in(-1,1):
        x=k*.098+y; a,b=.070*ojo*e['ex'],.074*ojo*e['ey']
        if e['ap']>.5 or e['bl']>.6: tr(d,[(x-a*.8,ZE-.004),(x,ZE+.026*(1 if e['ap']>.5 else -1)),(x+a*.8,ZE-.004)],.0155)
        else:
            g=elip(x,ZE,a,b).intersection(cl); d.f(g,'#fffdf6',.0120); r=max(.0085,.037*e['pu']*ojo); px=x+sol_(.040*e['mx']+.022*yaw,-(a-r*.7),a-r*.7); pz=ZE+sol_(.036*e['my'],-(b-r*.8),b-r*.8); d.f(elip(px,pz,r,r*1.1).intersection(g),N,0); r>.016 and d.f(elip(px+r*.34,pz+r*.4,r*.33,r*.33).intersection(g),'#ffffff',0)
            ls,li=max(sol_(e['ls'],0,.9),.0),sol_(e['li'],0,1); an=e['la']*.030; zz=ZE+b-2*b*ls; G=g.buffer(.004)
            if ls>.02: d.f(G.intersection(Polygon([(x-k*.12,zz-an),(x+k*.12,zz+an),(x+k*.12,ZE+.3),(x-k*.12,ZE+.3)])),P2,0); d.f(LineString([(x-k*.12,zz-an),(x+k*.12,zz+an)]).buffer(.012).intersection(g.buffer(.012)),N,0)
            if li>.02: zi=ZE-b+2*b*li; d.f(G.intersection(box(x-.2,ZE-.3,x+.2,zi)),P1,0); tr(d,[(x-a*.9,zi),(x+a*.9,zi)],.007)
    if lentes:
        for k in(-1,1): q=elip(k*.098+y,ZE,.093*ojo,.094*ojo); d.f(q.buffer(.011).difference(q.buffer(-.004)),lentes,.007)
        tr(d,[(y-.012,ZE+.012),(y,ZE+.020),(y+.012,ZE+.012)],.010,lentes)
    if adel: adel(d,cab)
    for k in(-1,1):
        f=e['cd'] if k>0 else 0; T0=ZE+.074*ojo*(e['ey'] if e['ap']<.5 else 1)+(.034 if not lentes else .052); x=k*.098+y; tr(d,[(x-k*.062,T0+e['ci']+f*.5),(x,T0+.014+(e['ci']+e['ce'])*.45+f*.8),(x+k*.062,T0+e['ce']*.9+f*.7)],ceja[1],ceja[0])
    if naris: d.f(elip(y+.006,-.092,.032*naris,.025*naris),P1,.0105)
    mw,mh,mc=e['mw']*1.1,e['mh']*1.05,e['mc']; Y=-.180-J*.42+e['mof']; xm=y+e['ma']; U=np.linspace(-1,1,25)
    def bo(u,s): return (xm+u*mw,Y+mc*.040*u*u+e['ma']*.45*u+s*mh*(.85 if s>0 else 1.15)*(1-abs(u)**2.6)**.55)
    if mh<.010: d.f(LineString([bo(u,0) for u in U]).buffer(.0125,8).intersection(cl),N,0)
    else:
        M=Polygon([bo(u,1) for u in U]+[bo(u,-1) for u in U[::-1]]).buffer(0).intersection(cab.buffer(-.012)); d.f(M,'#3d0d16',.012)
        if e['dt']>.5: d.f(M.buffer(-.001),'#fffaf0',0); tr(d,[(xm-mw*.95,Y+mc*.036),(xm,Y),(xm+mw*.95,Y+mc*.036)],.0045); d.f(M.buffer(.004).difference(M.buffer(-.004)),N,0)
        else:
            if mh>.045: d.f(M.intersection(Polygon([(bo(u,1)[0],bo(u,1)[1]-min(.030,mh*.4)) for u in U]+[(xm+mw,Y+.4),(xm-mw,Y+.4)]).buffer(0)),'#fffaf0',0)
            if e['le']>.2: d.f(M.intersection(elip(xm,Y-mh*1.05,mw*.72,mh*.62)),'#e0555a',0)
    return d
tau_=2*math.pi
# ---------- cuerpo general de frente
def boleto(n,x,y,g=0,e=1.):
    """boleto de rifa con gancho de ropa"""
    d=Dib(.012); w,h=.098,.070; c=box(-w,-h,w,h)
    for k in(-1,1): c=c.difference(elip(k*w,0,.020,.022))
    d.f(c,'#ffe08a',som='#e3b44f',d=.014); cifra(d,str(n),0,-.010,.080,'#a01c1c',.24); d.f(box(-.017,h-.028,.017,h+.050),'#d79b56',.010); d.l([(-.017,h+.012),(.017,h+.012)],.0055,'#7a8391'); d.l([(0,h+.022),(0,h+.048)],.0035,'#7c5226')
    return mueve(d,x,y,g,e)
SEG={'0':[[(.3,0),(.08,.18),(0,.5),(.08,.82),(.3,1),(.52,.82),(.6,.5),(.52,.18),(.3,0)]],'1':[[(.08,.78),(.34,1),(.34,0)]],'2':[[(0,.82),(.3,1),(.6,.78),(0,0),(.6,0)]],'3':[[(0,1),(.6,1),(.28,.58),(.6,.3),(.3,0),(0,.12)]],'4':[[(.46,0),(.46,1),(0,.34),(.62,.34)]],'5':[[(.58,1),(.06,1),(.04,.56),(.5,.58),(.6,.26),(.36,0),(0,.08)]],'6':[[(.52,1),(.05,.42),(.1,.04),(.5,.04),(.58,.36),(.3,.54),(.06,.38)]],'7':[[(0,1),(.6,1),(.2,0)]],'8':[[(.3,.55),(.05,.78),(.3,1),(.55,.78),(.3,.55),(0,.26),(.3,0),(.6,.26),(.3,.55)]],'9':[[(.55,.62),(.3,.46),(.03,.68),(.3,1),(.56,.8),(.5,.3),(.2,0)]]}
def cifra(d,tx,x,y,s,c,w=.165):
    W=len(tx)*.6+(len(tx)-1)*.28; X=x-W*s/2
    for q in tx: [d.f(LineString([(X+a*s,y+(b-.5)*s) for a,b in P]).buffer(w*s*.5,4),c,0) for P in SEG[q]]; X+=.88*s
def cuerpo(col,H=.80,C=1.25,sh=.205,ho=.225,ci=.175,cad=.17,br=(((-.33,1.02),(-.36,.78),0),((.33,1.02),(.36,.78),0)),manga=1.,falda=None,delantal=None,cuello=None,num=None,cab=None,hc=.27,pies=((-.10,0),(.10,0)),gb=1.,gp=1.,zap=('#5a3b28','#3a2417'),piel=('#c98a5e','#9a6240'),extra=None,enc=None,nx=.0,delante=(True,True),man=True):
    """col=(camisa,sombra,pantalón,sombra). H cadera, C cuello. gb/gp grosor de brazos y piernas"""
    d=Dib(); ca,cas,pa,pas=col
    if falda is None or falda[2]>.12:
        for i,k in enumerate((-1,1)):
            f=pies[i]; d.f(elip(f[0],f[1]+.05,.080*gp**.5,.080),zap[0],som=zap[1],d=.03); T=tubo([(k*.085*gp**.5,H),(k*.11*gp**.5,H*.52),(f[0],f[1]+.11)],.088*gp,.064*gp); d.f(T,pa if falda is None else piel[0],som=pas if falda is None else piel[1])
    if falda and falda[2]<=.12: [d.f(elip(k*.085,.045,.075,.06),zap[0],som=zap[1],d=.02) for k in(-1,1)]
    def bra(i):
        k=(-1,1)[i]; c,m,ab=br[i]; s=np.array((k*sh,C-.055)); c=np.array(c,float); m=np.array(m,float); u=m-c; an=math.degrees(math.atan2(u[1],u[0])); L=max(np.hypot(*u),1e-6); fin=m-u/L*min(.05,L*.5)
        if man: mano(d,m,an,True,ab) if piel[0]=='#d99a6c' else manof(d,m,an,ab,piel,1.0*gb**.3)
        if manga<1: d.f(tubo([tuple(s),tuple(c),tuple(fin)],.066*gb,.050*gb**.7),piel[0],som=piel[1]); q=s+(c-s)*(manga*1.35); d.f(tubo([tuple(s),tuple(q)],.078*gb,.076*gb),ca,som=cas)
        else: d.f(tubo([tuple(s),tuple(c),tuple(fin)],.070*gb,.056*gb**.7),ca,som=cas)
    for i in(0,1): (None if delante[i] else bra(i))
    if falda: c1,c2,z,an=falda[:4]; F=Polygon(curva([(-cad,H+.10),(-cad*1.06,H-.05),(-an,z+.02)],6,False)+[(-an*.5,z-.012),(0,z),(an*.5,z-.012)]+curva([(an,z+.02),(cad*1.06,H-.05),(cad,H+.10)],6,False)).buffer(0); d.f(F,c1,som=c2,d=.05); (falda[4](d,F) if len(falda)>4 else None)
    B=blob([(-cad,H-.05),(-ci-.01,H+.18),(-ho,C-.03),(-.12,C+.055),(.12,C+.055),(ho,C-.03),(ci+.01,H+.18),(cad,H-.05),(0,H-.08)]); d.f(B,ca,som=cas,d=.06)
    if extra: extra(d,B)
    if delantal is not None: delan(d,B,H,C,ci,cad,*delantal)
    if num is not None: d.mete(boleto(num,nx,C-.27,-5,1.12))
    if cab: d.mete(mueve(cab,0,C+hc))
    if enc: enc(d)
    for i in(0,1): (bra(i) if delante[i] else None)
    return d
def manof(d,m,a,ab,piel,e=1.):
    c,cs=piel; m=np.array(m,float)
    if ab>.25:
        for k in range(4): q=a+(-39+26*k)*ab; d.f(LineString([tuple(m),tuple(m+pol(q)*.092*e)]).buffer(.0165*e),c,.013)
        d.f(LineString([tuple(m),tuple(m+pol(a+75)*.072*e)]).buffer(.0165*e),c,.013); d.f(elip(m[0],m[1],.044*e,.044*e),c,0)
    else: d.f(elip(m[0],m[1],.056*e,.056*e),c,som=cs,d=.02)
def delan(d,B,H,C,ci,cad,c1='#fff1d6',c2='#e0463c',s1='#dcc39c',s2='#a82c2c'):
    """delantal de rayas con peto, de feria"""
    F=blob([(-.115,C-.10),(.115,C-.10),(.135,H+.20),(cad+.035,H+.12),(cad+.06,H-.20),(.10,H-.27),(-.10,H-.27),(-cad-.06,H-.20),(-cad-.035,H+.12),(-.135,H+.20)],5); d.f(F,c1,som=s1,d=.05)
    for j in range(-3,4): x=j*.080; R_=box(x-.020,-1,x+.020,3).intersection(F.buffer(-.001)); d.f(R_,c2,0)
    for k in(-1,1): d.l([(k*.10,C-.10),(k*.115,C+.03)],.016,c2)
    d.l([(-cad-.02,H+.125),(0,H+.105),(cad+.02,H+.125)],.017,s2); d.f(blob([(-.085,H+.03),(.085,H+.03),(.075,H-.09),(0,H-.105),(-.075,H-.09)],4),c1,.012)
# ---------- doña Tencha
RE,REs,REl='#d93a86','#a02063','#ffb03a'; FA,FAs='#1f8f86','#146560'; CA_,CAs_='#dcdfe8','#a9aec0'
PT=('#b97d55','#8d5a3b')
def pelo_t(d): d.f(elip(0,.325,.120,.105),CA_,som=CAs_,d=.02); d.l([(-.06,.33),(0,.37),(.06,.33)],.008,CAs_); d.f(elip(.115,.30,.022,.022),RE,.010); d.l([(.09,.30),(.20,.40)],.010,'#f2c14e'); d.f(blob([(.27*math.cos(a),-.01+.305*math.sin(a)) for a in np.linspace(-.35,math.pi+.35,16)]),CA_)
def flequi_t(d,cab):
    U=cab.buffer(.022).intersection(box(-1,-.02,1,1)); F=Polygon(curva([(-.30,-.03),(-.235,.02),(-.205,.105),(-.10,.185),(0,.215),(.10,.185),(.205,.105),(.235,.02),(.30,-.03)],6,False)+[(.3,-.5),(-.3,-.5)]).buffer(0); q=U.difference(F); d.f(q,CA_,som=CAs_,d=.018); [d.f(LineString(curva([(k*.015,.285),(k*.11,.235),(k*.225,.09)],6,False)).buffer(.0055).intersection(q),CAs_,0) for k in(-1,1)]
def cara_t(e,yaw=0,t=0.): return caraf(e,PT,yaw,t,pelo_t,flequi_t,ojo=.86,ceja=('#b9bdca',.0150),arr=1,cachete='#d9866a',lentes='#3b4a8a',naris=1.05)
def paraguas(cerr=True,e=1.):
    """cerrado, punta abajo; el mango en (0,0)"""
    d=Dib(.018); d.l([(0,.02),(0,-.80)],.011,'#5b3a24'); d.f(blob([(-.05,-.14),(.05,-.14),(.070,-.30),(.045,-.58),(0,-.72),(-.045,-.58),(-.070,-.30)]),'#f6c33c',som='#c98f22',d=.02); [tr(d,[(k*.02,-.17),(k*.034,-.34),(k*.012,-.66)],.0060,'#a87418') for k in(-1,1)]; d.f(box(-.034,-.36,.020,-.30),'#4f86c9',.008); tr(d,[(-.060,-.42),(0,-.44),(.060,-.42)],.012,'#c5472f'); d.f(LineString(curva([(0,.0),(0,.06),(.03,.10),(.075,.085),(.08,.04)],6,False)).buffer(.018),'#8a5a34',.012); return d if e==1 else mueve(d,e=e)
def tencha(e='sonrie',t=0.,br=None,para=True,yaw=0,num=7,pollo=False,ex=None,enc2=None,cabp=None):
    E_={**(EX[e] if isinstance(e,str) else e),**(ex or {})}; br=br or (((-.31,.98),(-.27,.74),0),((.37,1.02),(.42,.80),0))
    def fr(d,F):
        for z,c in((.17,REl),(.215,'#f3e9d2'),(.26,RE)): d.f(LineString([(-1,z+.010),(0,z-.004),(1,z+.010)]).buffer(.013).intersection(F.buffer(-.003)),c,0)
    def reb(d):
        R_=unary_union([blob([(-.27,1.20),(-.13,1.31),(0,1.27),(.13,1.31),(.27,1.20),(.275,1.06),(.12,.985),(0,.93),(-.12,.985),(-.275,1.06)])]); V_=Polygon([(-.075,1.34),(.075,1.34),(0,1.115)]); R_=R_.difference(V_); d.f(R_,RE,som=REs,d=.04)
        for q,c in((.022,REl),(.052,'#ffd9ea')): d.f(R_.buffer(-q).difference(R_.buffer(-q-.011)).intersection(box(-1,.5,1,1.13)),c,0)
        for x in np.linspace(-.24,.24,13): y=.945+1.35*x*x+.018; d.l([(x,y),(x*1.02,y-.045)],.0075,RE if int(x*100)%2 else REl)
        d.mete(boleto(num,.0,1.01,-4)) if num is not None else None
        if pollo: d.mete(mueve(gotera(t,.62),-.235,1.255))
    d=cuerpo(('#f5ead2','#d1bf99',FA,FAs),H=.78,C=1.20,ho=.205,ci=.185,cad=.20,br=br,falda=(FA,FAs,.085,.315,fr),zap=('#7a3b2e','#4e231c'),piel=PT,enc=lambda d:(reb(d),d.mete(mueve(cara_t(E_,yaw,t) if cabp is None else cabp,0,1.20+.255)),enc2 and enc2(d)),delante=(True,True))
    if para: d.mete(mueve(paraguas(),*br[1][1])); manof(d,br[1][1],-90,0,PT)
    return d.mueve(lambda g:A.scale(g,.80,.80,origin=(0,0)))
# ---------- Gotera, el pollito
def gotera(t=0.,e=1.,enojo=1.):
    d=Dib(.024); w=.02*math.sin(t*14)
    for k in(-1,1): d.l([(k*.055,.05),(k*.06,.0)],.012,'#ef8a2b'); [d.l([(k*.06,.004),(k*.06+q,-.012)],.009,'#ef8a2b') for q in(-.035,0,.035)]
    d.f(blob([(-.165,.16),(-.14,.29),(-.06,.375),(.06,.375),(.14,.29),(.165,.16),(.11,.055),(0,.030),(-.11,.055)]),'#ffd23f',som='#e79f1e',d=.035)
    for k in(-1,1): d.f(blob([(k*.145,.20),(k*(.235),.215+w),(k*.215,.135+w),(k*.135,.115)]),'#ffd23f',som='#e79f1e',d=.012)
    C_=[(-.125,.315)]+[(-.125+.25*i/8,.285+(.035 if i%2 else .0)) for i in range(9)]+[(.125,.315),(.085,.415),(0,.445),(-.085,.415)]; d.f(Polygon(C_).buffer(0),'#fff6e6',som='#d9c7a8',d=.02)
    for k in(-1,1): x=k*.058; g=elip(x,.215,.040,.043); d.f(g,'#fffdf6',.013); d.f(elip(x-k*.008,.212,.018,.021),N,0); d.f(elip(x-k*.002,.221,.006,.006),'#ffffff',0); enojo and tr(d,[(x-k*.040,.244),(x+k*.040,.274)],.0125)
    d.f(Polygon([(-.030,.176),(.030,.176),(0,.128)]).buffer(.006),'#f08a24',.012); return d if e==1 else mueve(d,e=e)
# ---------- don Rolo
PR=('#d3925f','#a56a3f'); MO,MOs='#6f4bd0','#4a2f98'
def cara_r(e,yaw=0,t=0.):
    PEL='#6b3a1c'
    def ade(d,cab):
        U=cab.buffer(.014).intersection(box(-1,.150,1,1)); d.f(U,PEL,som='#4a2611',d=.02); d.f(blob([(-.215,.19),(-.215,.29),(-.10,.345),(.09,.365),(.235,.335),(.265,.255),(.215,.19),(.05,.215)]),PEL,som='#4a2611',d=.03); [tr(d,[(x,.235),(x+.04,.29),(x+.10,.325)],.006,'#a0602f') for x in(-.13,-.03,.07)]; d.f(cab.buffer(.017).intersection(box(-1,.150,1,.205)),'#f04a3e',.013); d.f(box(-1,.170,1,.185).intersection(cab.buffer(.014)),'#ffe7c2',0)
    d=caraf(e,PR,yaw,t,None,ade,forma=[(-.235,.12),(-.245,-.06),(-.255,-.19),(-.17,-.31),(0,-.335),(.17,-.31),(.255,-.19),(.245,-.06),(.235,.12),(.14,.25),(0,.275),(-.14,.25)],ojo=.84,ceja=(PEL,.026),naris=1.25)
    d.f(blob([(0,-.118),(.055,-.108),(.115,-.135),(.175,-.105),(.150,-.170),(.06,-.172),(0,-.150),(-.06,-.172),(-.150,-.170),(-.175,-.105),(-.115,-.135),(-.055,-.108)],6),PEL,.011); tr(d,[(-.025,-.292),(0,-.300),(.025,-.292)],.007,PR[1]); return d
def rolo(e='galan',t=0.,br=None,num=1,yaw=0,ex=None):
    E_={**(EX[e] if isinstance(e,str) else e),**(ex or {})}; br=br or (((-.60,1.22),(-.40,.98),0),((.66,1.40),(.50,1.72),0))
    d=Dib(); ca=PR
    for i,k in enumerate((-1,1)):
        f=(k*.13,0); d.f(elip(f[0],.055,.105,.085),'#f4f1ea',som='#b9b4c4',d=.03); d.l([(f[0]-.06,.06),(f[0]+.06,.06)],.010,'#f04a3e'); d.f(tubo([(k*.10,.72),(k*.135,.42),(f[0],.13)],.105,.062),PR[0],som=PR[1]); d.f(tubo([(k*.10,.74),(k*.128,.50)],.125,.128),'#23304f',som='#141d35'); d.l([(k*.225,.70),(k*.245,.46)],.012,'#f6c33c')
    T=blob([(-.17,.70),(-.20,.90),(-.36,1.22),(-.36,1.36),(-.20,1.45),(.20,1.45),(.36,1.36),(.36,1.22),(.20,.90),(.17,.70),(0,.66)]); d.f(T,PR[0],som=PR[1],d=.06)
    S_=T.intersection(blob([(-.23,1.60),(-.15,1.18),(0,1.12),(.15,1.18),(.23,1.60),(.27,1.60),(.33,1.05),(.30,.55),(-.30,.55),(-.33,1.05),(-.27,1.60)],4).union(box(-.30,.55,.30,1.12))); d.f(S_,MO,som=MOs,d=.05); d.f(box(-1,.80,1,.835).intersection(S_),'#ffd23f',0)
    d.mete(boleto(num,.0,.985,-4,1.15))
    for i,k in enumerate((-1,1)):
        c,m,ab=br[i]; s=(k*.36,1.33); c=np.array(c); m=np.array(m); u=(m-c)/np.hypot(*(m-c)); d.f(tubo([tuple(c),tuple((c+m)/2),tuple(m-u*.05)],.105,.062),PR[0],som=PR[1]); d.f(tubo([s,tuple((np.array(s)+c)/2+np.array((0,.03))),tuple(c)],.135,.105),PR[0],som=PR[1]); 
        if k>0: q=(np.array(s)+c)/2; d.f(elip(q[0]+.02,q[1]+.075,.115,.085,20),PR[0],som=PR[1],d=.03)
        d.f(LineString([tuple(m-u*.075),tuple(m-u*.055)]).buffer(.063),'#f04a3e',.014); manof(d,m,math.degrees(math.atan2(u[1],u[0])),ab,PR,1.35)
    d.mete(mueve(cara_r(E_,yaw,t),0,1.45+.27)); return d
# ---------- piñatas (cabezas de los enmascarados)
BA=['#ff5a7a','#ffc93c','#39b6e8','#7bd34f','#a56bff','#ff8a2b']
def flecos(d,F,y0,y1,cols=BA,h=.052,ph=0,ang=0,dc=.016):
    """bandas de papel con flecos, de abajo hacia arriba, para que cada una tape a la de abajo"""
    n=int((y1-y0)/h)+2; F_=F.buffer(-.0005)
    for i in range(n):
        y=y0+i*h; c=cols[(i+ph)%len(cols)]; X=np.arange(-1.2,1.2,.032); P=[(-1.2,y+h*1.25)]+[(x+(.016 if j%2 else 0),y-(.018 if j%2 else -.004)) for j,x in enumerate(X)]+[(1.2,y+h*1.25)]; q=Polygon(P).buffer(0); q=A.rotate(q,ang,origin=(0,(y0+y1)/2)).intersection(F_); d.f(q,c,0); s=q.difference(A.translate(q,0,.012)); d.f(s,mx3(c,'#3a1030',.38),0)
def huecos(d,P,r=.034,brillo=True):
    for x,y in P: d.f(elip(x,y,r,r*1.15),'#140a1c',.012); brillo and d.f(elip(x+r*.25,y+r*.3,r*.24,r*.24),'#ffffff',0)
def burrito(t=0.,ph=0,trist=False,boca=0):
    """cabeza de piñata: burrito"""
    d=Dib(.021)
    for k in(-1,1): O=A.rotate(blob([(-.062,.0),(-.085,.17),(-.035,.34),(.0,.375),(.035,.34),(.085,.17),(.062,.0)]),-k*17+2*math.sin(t*3+k),origin=(0,0)); O=A.translate(O,k*.135,.21); d.f(O,BA[0]); flecos(d,O,.20,.64,BA,.052,ph+1); d.f(A.translate(A.scale(O,.42,.62),0,-.01),'#ffd6e2',.010)
    F=blob([(-.215,.14),(-.255,.02),(-.235,-.13),(-.20,-.27),(-.09,-.345),(.09,-.345),(.20,-.27),(.235,-.13),(.255,.02),(.215,.14),(.12,.255),(-.12,.255)]); d.f(F,BA[1]); flecos(d,F,-.36,.28,BA,.052,ph)
    H=blob([(-.185,-.20),(-.13,-.135),(.13,-.135),(.185,-.20),(.165,-.295),(.08,-.335),(-.08,-.335),(-.165,-.295)]); d.f(H,'#fff1d6',som='#dcc39c',d=.02); [d.f(elip(k*.075,-.205,.018,.024),'#5b3a2e',0) for k in(-1,1)]; tr(d,[(-.075,-.272-boca*.0),(0,-.290),(.075,-.272)],.0095)
    for k in(-1,1): d.f(elip(k*.108,.045,.066,.070),'#fffdf6',.013); huecos(d,[(k*.100,.038)],.036); tr(d,[(k*.055,.135+(.03 if trist else 0)),(k*.115,.148),(k*.170,.128-(.02 if trist else 0))],.0145)
    for i in range(6): x=-.09+.036*i; d.f(A.rotate(blob([(-.022,0),(-.012,.12),(.012,.13),(.022,0)],4),18-7*i,origin=(0,0)).buffer(0),BA[(i+2)%6],.009) if 0 else d.it.extend([]) 
    cr=Dib(.014); [cr.f(A.translate(A.rotate(blob([(-.026,0),(-.018,.105),(0,.135),(.018,.105),(.026,0)],4),24-12*i,origin=(0,0)),-.10+.05*i,.215),BA[(i*2+1)%6]) for i in range(5)]; d.mete(cr); return d
def estrella(t=0.,ph=0):
    d=Dib(.021); P=[]; pts=[]
    for i in range(7):
        a=rad(90+i*360/7); L=.40; b=rad(90+(i+.5)*360/7); P+=[(L*math.cos(a),L*math.sin(a)-.02),(.225*math.cos(b),.225*math.sin(b)-.02)]; pts.append((L*math.cos(a),L*math.sin(a)-.02,a))
    for i,(x,y,a) in enumerate(pts):
        for j in(-1,0,1): q=(.10+.02*((i+j)%2)); u=np.array((math.cos(a)*.6,math.sin(a)*.6-.75+j*.0)); u=u/np.hypot(*u); d.f(LineString(curva([(x,y),(x+u[0]*q*.5+j*.018,y+u[1]*q*.5),(x+u[0]*q+j*.040+.01*math.sin(t*4+i),y+u[1]*q)],5,False)).buffer(.009),BA[(i+j+ph)%6],.006)
    F=Polygon(P).buffer(.02).buffer(-.005); d.f(F,BA[1]); 
    for i,(x,y,a) in enumerate(pts):
        b0,b1=a-math.pi/7,a+math.pi/7; T=Polygon([(0,-.02),(.24*math.cos(b0),.24*math.sin(b0)-.02),(x*1.06,(y+.02)*1.06-.02),(.24*math.cos(b1),.24*math.sin(b1)-.02)]).intersection(F); d.f(T,BA[(i+ph)%6],0)
        for r in(.27,.33): m=(r*math.cos(a),r*math.sin(a)-.02); v=(-math.sin(a)*.2,math.cos(a)*.2); d.f(LineString([(m[0]-v[0],m[1]-v[1]),(m[0]+v[0],m[1]+v[1])]).buffer(.012).intersection(T),mx3(BA[(i+ph)%6],'#ffffff',.55),0)
    d.f(elip(0,-.02,.205,.205),'#ffc93c'); flecos(d,elip(0,-.02,.203,.203),-.23,.20,['#ffc93c','#ff8a2b'],.052)
    for k in(-1,1): d.f(elip(k*.082,.012,.060,.066),'#fffdf6',.012); huecos(d,[(k*.078,.005)],.034)
    d.f(blob([(-.070,-.095),(0,-.112),(.070,-.095),(.045,-.150),(0,-.165),(-.045,-.150)]),'#3d0d16',.011); return d
def gallo(t=0.,ph=0):
    d=Dib(.021); d.f(blob([(-.15,.20),(-.17,.34),(-.10,.325),(-.075,.42),(0,.345),(.055,.43),(.085,.33),(.165,.35),(.15,.20)],5),'#ef3b36',som='#a8202a',d=.02)
    F=blob([(-.215,.12),(-.24,-.05),(-.265,-.22),(-.16,-.33),(.16,-.33),(.265,-.22),(.24,-.05),(.215,.12),(.12,.24),(-.12,.24)]); d.f(F,BA[2]); flecos(d,F,-.35,.26,['#39b6e8','#fff1d6','#7bd34f','#a56bff'],.052,ph)
    for k in(-1,1): d.f(elip(k*.108,.040,.066,.070),'#fffdf6',.013); huecos(d,[(k*.100,.034)],.036)
    d.f(blob([(-.045,-.155),(-.055,-.225),(0,-.265),(.055,-.225),(.045,-.155)]),'#ef3b36',som='#a8202a',d=.015); d.f(Polygon([(-.085,-.055),(0,-.030),(.085,-.055),(0,-.175)]).buffer(.012),'#ffb52e',som='#d9821a',d=.015); tr(d,[(-.075,-.066),(0,-.092),(.075,-.066)],.0075); return d
def mascara(tipo,t=0.,br=None,ph=0,hc=.30,col=None):
    c=col or [('#fbe7c4','#d3b98c','#4a4f7a','#31355a'),('#bfe3ea','#8fbac6','#5a4a63','#3d3046'),('#ffd9c2','#d9a98c','#3f5d57','#2a423d')][ph%3]
    return cuerpo(c,br=br,delantal=(),cab={'burrito':burrito,'estrella':estrella,'gallo':gallo}[tipo](t,ph),hc=hc) if br else cuerpo(c,delantal=(),cab={'burrito':burrito,'estrella':estrella,'gallo':gallo}[tipo](t,ph),hc=hc)
# ---------- don Chepito
PC=('#c08a63','#936240')
def cara_c(e,yaw=0,t=0.):
    PEL='#5a5560'; PES='#3c3843'
    def atr(d):
        for x,y,x2,y2,q in((-.10,.20,-.20,.40,.05),(.03,.24,-.02,.45,.05),(.13,.20,.27,.39,.05),(-.17,.12,-.37,.27,.05),(.20,.10,.38,.23,.05),(-.21,.02,-.39,.05,.05),(.21,.0,.40,.03,.05),(-.20,-.08,-.34,-.17,.05),(.20,-.08,.33,-.19,.05)): u=np.array((x2-x,y2-y)); n=np.array((-u[1],u[0]))/np.hypot(*u); d.f(blob([tuple(np.array((x,y))+n*.085),tuple(np.array((x,y))+u*.6+n*.055),(x2+n[0]*.03,y2+n[1]*.03+.01),tuple(np.array((x,y))+u*.6-n*.035),tuple(np.array((x,y))-n*.085)],5),PEL,som=PES,d=.02)
        d.f(blob([(.262*math.cos(q),.315*math.sin(q)) for q in np.linspace(0,tau_,16)[:-1]]),PEL,0)
    def ade(d,cab): 
        B=cab.buffer(.030).union(blob([(-.21,-.12),(.21,-.12),(.17,-.36),(.06,-.41),(0,-.44),(-.07,-.40),(-.17,-.36)],4)).intersection(Polygon([(-.33,-.03),(-.215,-.055),(-.12,-.122),(0,-.112),(.12,-.122),(.215,-.055),(.33,-.03),(.33,-.6),(-.33,-.6)])); d.f(B,PEL,som=PES,d=.025); [d.f(LineString([(x,-.27),(x*1.05+.01,-.36)]).buffer(.0055).intersection(B),'#8a8592',0) for x in(-.12,-.05,.03,.10)]
    return caraf(e,PC,yaw,t,atr,ade,forma=[(.225*math.cos(a),.290*math.sin(a)) for a in np.linspace(0,tau_,20)[:-1]],ojo=1.02,ceja=(PES,.0185),naris=1.35)
def chepito(e='alivio',t=0.,cabeza_mano=True,yaw=0,ex=None,br=None,num=None):
    E_={**(EX[e] if isinstance(e,str) else e),**(ex or {})}; br=br or (((-.36,1.06),(-.40,.82),0),((.36,1.00),(.44,.80),0))
    def esp(d):
        for x,y,r in((-.10,.70,.035),(-.05,.74,.026),(.09,.64,.032),(.12,.70,.022)): d.f(elip(x,y,r,r),'#ffffff',.006)
    d=cuerpo(('#e9e2cf','#bfb498','#5a4a63','#3d3046'),ho=.185,ci=.135,cad=.145,sh=.170,gb=.80,gp=.82,br=br,delantal=(),num=num,cab=cara_c(E_,yaw,t),hc=.29,piel=PC,H=.82,C=1.30)
    esp(d)
    if cabeza_mano: m=br[1][1]; d.mete(mueve(burrito(t),m[0]+.275,m[1]-.02,-6,.86)); manof(d,(m[0]+.015,m[1]-.02),-20,1,PC)
    return d
# ---------- la Máquina: rocola de feria
def maquina(t=0.,animo='grita',foco='#ffe27a',papel=False,H=1.,mira=(0,0),loco=None,parp=0.):
    """unos 2.6 de ancho por 4 de alto; la base en y=0"""
    d=Dib(.050); RO,ROs='#c22f4e','#7d1836'; OR_,ORs='#f0b13a','#b87518'
    ar=lambda w,h:Polygon([(-w,0),(-w,h-w)]+[(w*math.cos(a),h-w+w*math.sin(a)) for a in np.linspace(math.pi,0,30)]+[(w,h-w),(w,0)])
    for k in(-1,1): d.f(box(k*1.02-.22,-.02,k*1.02+.22,.24),'#3a2030',som='#22121e',d=.05)
    E_=ar(1.30,3.85); d.f(A.translate(E_,0,.12),RO,som=ROs,d=.10)
    # tubos de luz
    for w,c,cl in((1.13,'#ff8a2b','#ffd9a0'),(1.00,'#38c7e8','#c8f6ff')):
        L=LineString([(-w,.42),(-w,3.97-1.30)]+[(w*math.cos(a),2.67+w*math.sin(a)) for a in np.linspace(math.pi,0,30)]+[(w,2.67),(w,.42)]); d.f(L.buffer(.052),c,.026); d.f(L.buffer(.018),cl,0)
    I_=A.translate(ar(.88,3.05),0,.42); d.f(I_,'#4a1c46',som='#2f0f33',d=.07)
    # foquitos del borde
    for i in range(23):
        a=math.pi*(1-i/22); x,y=1.235*math.cos(a),2.67+1.235*math.sin(a); d.f(elip(x,y,.046,.046),'#fff2b8' if (i+int(t*6))%2 else '#ffb13a',.018)
    for k in(-1,1):
        for j in range(6): d.f(elip(k*1.235,2.38-j*.33,.046,.046),'#fff2b8' if (j+int(t*6))%2 else '#ffb13a',.018)
    # ojos de foco
    for k in(-1,1):
        x=k*.43; d.f(elip(x,2.66,.375,.375),'#8d93a6',som='#5b6076',d=.05); d.f(elip(x,2.66,.300,.300),foco,.026); d.f(elip(x,2.66,.215,.215),'#fff6cf',0)
        for q in range(8): a=q*math.pi/4+.2; d.f(elip(x+.338*math.cos(a),2.66+.338*math.sin(a),.016,.016),'#3a3f52',0)
        px,py=(x-.02*k+.11*mira[0],2.62+.10*mira[1]) if loco is None else (x+.14*math.cos(loco*k),2.65+.14*math.sin(loco*k)); d.f(elip(px,py,.095,.110),N,0); d.f(elip(px+.035,py+.045,.030,.032),'#ffffff',0)
        PA=elip(x,2.66,.302,.302).intersection(Polygon([(x-k*.5,2.66+(.03 if animo!='triste' else .22)),(x+k*.5,2.66+(.26 if animo!='triste' else .06)),(x+k*.5,3.2),(x-k*.5,3.2)])) if not parp else elip(x,2.66,.302,.302).intersection(box(-2,2.96-.6*parp,2,4)); d.f(PA,'#c22f4e',.026)
    # camarita roja
    d.f(box(-.15,3.17,.15,3.40).buffer(.035),'#2b2433',som='#17131d',d=.03); d.f(elip(0,3.285,.092,.092),'#ff3b30',.020); d.f(elip(.028,3.315,.026,.026),'#ffd6d0',0)
    # boca de bocina
    ab={'grita':.50,'habla':.34,'cerrada':.14,'triste':.16}[animo]; B=blob([(-.62,1.62),(-.40,1.62+ab*.55),(0,1.62+ab*.70),(.40,1.62+ab*.55),(.62,1.62),(.42,1.62-ab*.95),(0,1.62-ab*1.18),(-.42,1.62-ab*.95)]); d.f(B.buffer(.075),OR_,som=ORs,d=.03); d.f(B,'#1c0a1c',.026); 
    for i in range(-6,7): d.f(LineString([(i*.10,0),(i*.10,3)]).buffer(.012).intersection(B),'#5e2a52',0)
    for i in range(12): d.f(LineString([(-1,1.0+i*.10),(1,1.0+i*.10)]).buffer(.012).intersection(B),'#5e2a52',0)
    T_=[]; 
    for i in range(-4,5):
        x=i*.125; yt=1.62+ab*.70*(1-(x/.66)**2)**.6; h=.115*(1 if i%2 else 1.25)*min(1,ab*3); d.f(Polygon([(x-.062,yt+.03),(x+.062,yt+.03),(x+.045,yt-h),(x-.045,yt-h)]).intersection(B),'#ffd45c' if i==1 else '#fff6df',.012)
    # tablero
    d.f(box(-.66,.62,.66,.90).buffer(.03),'#f7e5bf',som='#cfb27c',d=.03)
    for i in range(9): d.f(box(-.60+i*.135,.68,-.60+i*.135+.095,.84),['#ff5a7a','#39b6e8','#ffc93c'][i%3],.012)
    d.f(box(-.34,.46,.34,.545).buffer(.02),'#22121e',.018)
    if papel: d.f(blob([(-.27,.52),(.27,.52),(.30,.28),(.22,.10),(-.24,.06),(-.31,.26)],5),'#fffdf4',som='#d8d2c0',d=.03)
    # bocinas de trompeta a los lados
    for k in(-1,1): d.f(blob([(k*1.22,3.30),(k*1.52,3.62),(k*1.72,3.98),(k*2.02,3.66),(k*1.96,3.36),(k*1.62,3.24),(k*1.30,3.08)]),OR_,som=ORs,d=.06); d.f(A.rotate(elip(k*1.88,3.72,.13,.29),k*-45),'#7d1836',.030)
    # copete
    d.f(blob([(-.42,3.94),(-.30,4.20),(-.12,4.12),(0,4.36),(.12,4.12),(.30,4.20),(.42,3.94)],4),OR_,som=ORs,d=.04); d.f(elip(0,4.06,.075,.075),'#ff3b60',.022); return d
# ---------- caja de pizza
def pizza(ab=0.,z=1.):
    """de frente, un poco desde arriba; centro en (0,0)"""
    d=Dib(.020); d.f(Polygon([(-.25,.035),(-.20,.125),(.20,.125),(.25,.035)]),'#f0c58a',som='#cf9a58',d=.02); d.f(box(-.25,-.045,.25,.035),'#e3ac68',som='#b67d3d',d=.02); d.f(elip(0,.082,.095,.030),'#e0463c',.0); d.f(elip(0,.084,.070,.020),'#ffd45c',0); [d.f(elip(x,y,.013,.006),'#a82c2c',0) for x,y in((-.03,.088),(.02,.078),(.035,.092))]; d.f(box(.105,-.075,.205,.020),'#fffdf4',.009); [d.l([(.12,y),(.12+w,y)],.0045,'#8f8a9c') for y,w in((.002,.06),(-.018,.05),(-.038,.068))]; d.l([(-.20,-.005),(-.02,-.005)],.010,'#c5472f'); return d if z==1 else mueve(d,e=z)
def mateo(e='helado',t=0.,caja=True,yaw=0,ex=None,**k):
    PO.ST['mochila']=False; E_={**(EX[e] if isinstance(e,str) else e),**(ex or {})}
    if caja: k.setdefault('br',(((-.36,1.00),(-.235,.965),0),((.36,1.00),(.235,.965),0)))
    d=PO.frente_(E_,t,yaw=yaw,mochila=False,**k)
    if caja: d.mete(mueve(pizza(z=1.12),0,1.015)); [mano(d,(s*.262,.985),90,True,0) for s in(-1,1)]
    return d
# ---------- gente de relleno
PL=[('#d99a6c','#b57447'),('#a8704a','#7d4f31'),('#f0c39b','#c79369'),('#7d4f35','#573422'),('#c98a5e','#9a6240')]
def pelo_corto(c,cs):
    def f(d,cab): U=cab.buffer(.022).difference(Polygon([(-.4,-.6),(-.225,.03),(-.17,.13),(0,.165),(.17,.13),(.225,.03),(.4,-.6)])).intersection(box(-1,-.02,1,1)); d.f(U,c,som=cs,d=.02)
    return f
def pelo_largo(c,cs): return lambda d:d.f(blob([(-.27,.02),(-.24,.24),(0,.335),(.24,.24),(.27,.02),(.31,-.26),(.24,-.40),(-.24,-.40),(-.31,-.26)]),c,som=cs,d=.03)
def relleno(i,t=0.,e=None,num=None,br=None,dl=None,enc=None,E2=None):
    g=np.random.default_rng(100+i); p=PL[i%5]; E_=E2 or (EX[e or ['susto','duda','sonrie','asombro','calma2'][i%5]] if (e or i%5<4) else EX['sonrie']); num=None if num==0 else num if num is not None else [12,30,22,40,56,63,88,3,94,71,18,45][i%12]; k=i%12; S=[('#2a1d20','#171014'),('#6b3a1c','#4a2611'),('#8f8a9c','#6c6779'),('#d9a441','#a8781f')][(i*3)%4]; S=('#3a2420','#241513') if S[0]=='#d9a441' and i%5 in(1,3,4) else S; lar=k in(0,4,7,10); cf=pelo_corto(*S); at=pelo_largo(*S) if lar else None; ad=cf; fal=None; ext=None; col=('#4f86c9','#345f99','#3e4a63','#2a3349'); man=1.
    if k==0:   # enfermera
        col=('#f5f7fb','#c3cbdc','#8fd0c9','#66a39d'); ad=lambda d,cab:(cf(d,cab),d.f(blob([(-.14,.24),(-.17,.36),(0,.40),(.17,.36),(.14,.24),(0,.27)],4),'#fbfdff',som='#c3cbdc',d=.02),d.f(box(-.012,.29,.012,.365),'#e0463c',0),d.f(box(-.038,.316,.038,.340),'#e0463c',0))
    if k==1: col=('#2fa866','#1d7546','#f5f5f0','#c9c9c0'); man=.5; ext=lambda d,B:[d.f(box(x-.028,0,x+.028,2).intersection(B.buffer(-.002)),'#f5f5f0',0) for x in(-.12,.0,.12)]   # futbolista
    if k==2:   # señor en pijama
        col=('#8fb4ec','#6485c0','#8fb4ec','#6485c0'); ext=lambda d,B:[d.f(elip(x,y,.020,.020).intersection(B),'#fff3c4',0) for x,y in((-.10,.95),(.02,1.02),(-.04,.86),(.11,.90),(-.12,1.12),(.02,1.15))]; ad=lambda d,cab:(cf(d,cab),d.f(blob([(-.255,.13),(-.20,.30),(0,.40),(.20,.43),(.36,.30),(.40,.12),(.33,.20),(.24,.24),(.255,.13),(0,.19)],5),'#8fb4ec',som='#6485c0',d=.03),d.f(elip(.40,.10,.045,.045),'#fffdf4'))
    if k==3: col=('#ffffff','#cfd3de','#2b2f3d','#191c27'); ad=lambda d,cab:(cf(d,cab),d.f(blob([(-.21,.20),(-.29,.34),(-.17,.46),(0,.50),(.17,.46),(.29,.34),(.21,.20),(0,.235)],5),'#fffdf8',som='#cfd3de',d=.03))   # cocinero
    if k==4: col=('#ffb03a','#cf7d1c','#7a4fc0','#54348a'); fal=('#7a4fc0','#54348a',.34,.25)
    if k==5: col=('#3b4a8a','#27325f','#3b4a8a','#27325f'); ext=lambda d,B:(d.f(Polygon([(-.07,1.32),(.07,1.32),(0,1.02)]),'#ffffff',.010),d.f(Polygon([(-.018,1.24),(.018,1.24),(.026,1.03),(0,1.0),(-.026,1.03)]),'#e0463c',.008))   # oficinista
    if k==6: col=('#e0463c','#a52c2a','#6b5a49','#4a3d31'); ad=lambda d,cab:(cf(d,cab),d.f(blob([(-.42,.135),(-.24,.19),(0,.165),(.24,.19),(.42,.135),(.28,.235),(-.28,.235)],5),'#e8c680',som='#b98f4e',d=.02),d.f(blob([(-.18,.215),(-.15,.38),(0,.41),(.15,.38),(.18,.215),(0,.20)],5),'#e8c680',som='#b98f4e',d=.03))   # sombrero
    if k==7: col=('#ff7fa3','#cc5479','#3e4a63','#2a3349')
    if k==8: col=('#55606f','#3a4350','#c9a14a','#94712d'); ad=lambda d,cab:(cf(d,cab),d.f(blob([(-.27,.12),(-.235,.31),(0,.38),(.235,.31),(.27,.12),(0,.165)],5),'#ffd23f',som='#d49a1e',d=.03),d.f(blob([(-.29,.105),(0,.085),(.29,.105),(.27,.165),(0,.150),(-.27,.165)],5),'#ffd23f',.018))   # obrero
    if k==9: col=('#9fd66b','#6fa03f','#4a5a80','#323e5c')
    if k==10: col=('#c9b6f2','#9884c8','#e06a55','#a84737'); fal=('#e06a55','#a84737',.22,.27)
    if k==11: col=('#6cc3d5','#4392a3','#7a5a3a','#573e26')
    cab=caraf(E_,p,0,t,at,ad,ojo=.92+.12*g.random(),ceja=(S[1],.017),naris=.9+.4*g.random()); h=.92+.16*g.random()
    d=cuerpo(col,cab=cab,num=num,piel=p,delantal=dl,enc=enc,manga=man,falda=fal,extra=ext,br=br or (((-.32,1.02),(-.35,.78),0),((.32,1.02),(.35,.78),0)),zap=('#4a3a44','#2b2028')); return d.mueve(lambda q:A.scale(q,h,h,origin=(0,0)))
