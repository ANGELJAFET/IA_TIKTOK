"""Mateo con y sin zapato, limpio o lleno de lodo. ST manda: media=pie en calcetín, lodo=0..1"""
from expre import *
import gente2 as G2
from gente2 import pol, KC
ST=dict(media=False,lodo=0.,mochila=True)
LO,LOs,LOc='#5a4028','#3c2919','#7a5a3a'; CAL,CALs='#f3ead6','#c3b596'
def rasgos(e,yaw=0.):
    """ojos y boca: ni las manchas ni las ojeras se pintan encima"""
    mh=e['mh']*1.05; J=max(0,e['jaw'])*.62; Y=-.178-J*.42+e['mof']; mw=min(.150,e['mw']*1.12); xm,c=bola(e['ma']*190,-.17,yaw*58); mw*=.30+.70*max(.1,c); Z=[elip(xm,Y+mh*.02-e['mc']*0,mw+.020,mh*1.12+.020)] if mh>.010 else []
    if e['ap']<.5:
        for k in(-1,1):
            f=e['od'] if k>0 else 1.; x,c=bola(k*21.5,-.018,yaw*58)
            if c>.10: Z.append(elip(x,-.018,min(.088,.070*e['ex']*f**.5)*(.35+.65*c)+.014,.072*e['ey']*f+.014))
    U=Polygon()
    for z in Z: U=U.union(z)
    return A.translate(A.scale(U,e['sx'],e['sy'],origin=(0,-.12)),0,0)
def bota(d,f,ade,esc=1,punta=1,frente=False,cal=False):
    c=(CAL if cal else BOTA) if ade else ('#d9cdb2' if cal else '#432b1e'); som=(CALs if cal else '#3a2417') if ade else None
    if frente: b=elip(f[0],f[1]+.05*esc,.075*esc,.085*esc)
    else: b=A.translate(A.rotate(blob([(-.07,.10),(-.08,.0),(.0,-.015),(.15,-.01),(.17,.045),(.07,.09),(.055,.13)]),punta,origin=(0,.05)),f[0],f[1]+.02)
    d.f(b,c,som=som,d=.03)
    if cal:
        if not frente:
            tr_=lambda g:A.translate(A.rotate(g,punta,origin=(0,.05)),f[0],f[1]+.02).intersection(b)
            d.f(tr_(elip(.165,.03,.062,.085)),'#d8362f' if ade else '#9c1f27',0); d.f(tr_(box(-.02,-.1,.005,.2)),'#d8362f' if ade else '#9c1f27',0)
        if frente: d.f(box(f[0]-.2,f[1]+.085*esc,f[0]+.2,f[1]+.105*esc).intersection(b),'#d8362f',0)
    if not cal:
        tr_=(lambda g:g) if frente else (lambda g:A.translate(A.rotate(g,punta,origin=(0,.05)),f[0],f[1]+.02)); d.f((tr_(box(-.2,-.05,.3,.018)) if not frente else box(-9,-9,9,f[1]+.004)).intersection(b),'#241610',0)
        if not frente and ade: [d.l([tuple(tr_(Point(x,y)).coords[0]) for x,y in((q,.088-.55*(q-.06)),(q+.028,.060-.55*(q-.06)))],.0065,'#e8d9b8') for q in(.055,.085)]
    if ST['lodo']>.3: d.f(b.intersection(box(-9,-9,9,f[1]+(.05 if not frente else .055*esc))) if abs(punta)<20 or frente else b.intersection(elip(f[0]+.05,f[1],.08,.06)),LO,0)
def pierna_(d,h,k,f,ade,esc=1,punta=1,frente=False,cal=False):
    c,cs=(PAN,PANs) if ade else (PANs,'#1f2637'); bota(d,f,ade,esc,punta,frente,cal); T=tubo([h,k,(f[0],f[1]+.11)],.088*esc**.3,.062*esc**.5); d.f(T,c,som=cs)
    if ST['lodo']>.05:
        q=np.array(k)*(1-ST['lodo']*.8)+np.array((f[0],f[1]+.11))*ST['lodo']*.8 if ST['lodo']<1 else np.array(k); d.f(tubo([tuple(q),(f[0],f[1]+.11)],.066,.064*esc**.5).intersection(T.buffer(-.003)),LO if ade else LOs,0)
def ik2(H,f,sg=1): return ik(H,f,.44,.46,sg)
def manchas(d,P,cl,rs):
    for (x,y),r in zip(P,rs): 
        b=blob([(x+r*(1+.20*math.sin(3*a+x*40))*math.cos(a),y+r*(.85+.16*math.cos(4*a+y*50))*math.sin(a)) for a in np.linspace(0,6.283,17)[:-1]],4).intersection(cl)
        d.f(b,LO,0); d.f(b.buffer(-r*.35).intersection(A.translate(b,-r*.2,r*.25)),LOc,0)
def cara_(e,yaw=0,t=0.,kc=KC):
    d=cara(e,yaw,t)
    if ST['lodo']>.05:
        L=ST['lodo']; U=elip(0,0,RX+.02,RY+.02).difference(rasgos(e,yaw)); y=yaw*.10; manchas(d,[(-.17-y*.3,.17),(.15+y,-.155),(-.15+y,-.13),(.09-y*.3,.235),(.02+y,-.262)],U,[.080*L,.062*L,.050*L,.055*L,.050*L])
        for x,l in((-.20-y*.2,.10),(.17+y,.07)): d.f(tubo([(x,.13 if x<0 else -.17),(x+.004,.13-l*L if x<0 else -.17-l*L)],.016,.012).intersection(U),LO,0)
    return d.mueve(lambda g:A.scale(g,kc,kc,origin=(0,0)))
def torso_l(d,H,u,v,lar):
    f=lambda x,y:tuple(H+v*x+u*y*lar/.5); B=blob([f(*q) for q in [(-.15,-.04),(-.17,.25),(-.13,.50),(.0,.54),(.13,.49),(.16,.25),(.15,-.04),(.0,-.08)]]).buffer(-.002)
    if ST['lodo']>.05: L=ST['lodo']; manchas(d,[f(.06,.36),f(-.08,.16),f(.10,.08),f(-.02,.0)],B,[.085*L,.07*L,.075*L,.09*L])
def brazo_(d,h,a1,a2,ade,ab=0.,e1=1.,e2=1.,z=1.):
    m=G2.brazo2(d,h,a1,a2,ade,ab,e1,e2,z)
    if ST['lodo']>.05: q=np.array(m)-pol(a2)*.10*e2; d.f(tubo([tuple(q-pol(a2)*.05),tuple(q+pol(a2)*.03)],.050,.048),LO if ade else LOs,0)
    return m
def brazo_a(d,h,m,ade,ab=0.,sg=1,ang=None):
    """brazo que llega a la mano m (con codo calculado)"""
    k,f=ik(h,m,.27,.25,sg); a1=math.degrees(math.atan2(*(k-np.array(h))[::-1])); a2=math.degrees(math.atan2(*(f-k)[::-1])); return brazo_(d,h,a1,a2,ade,ab)
def lado_(e,t,H,inc,pies,br,yaw=.8,cab=0.,lar=.50,hund=0.,ab=(0,0),punta=(0,0),rod=(1,1),mochila=None,kc=KC,manos=None,encima=False):
    """de lado mirando a +x. pies=[lejos,cerca]; br=[(a1,a2) lejos,(a1,a2) cerca]; manos=[m o None,...] manda sobre br"""
    d=Dib(); H=np.array(H,float); a=math.radians(inc); u=np.array((math.sin(a),math.cos(a))); v=np.array((u[1],-u[0])); C=H+u*lar; hb=C-u*(.05-.04*hund); mo=ST['mochila'] if mochila is None else mochila; J=max(0,e['jaw']); hb2=C-u*(.06-.04*hund+.75*J)
    def ar(i,h,ade):
        if manos and manos[i] is not None: brazo_a(d,h,manos[i],ade,ab[i],1 if len(manos)<3 else (manos[2][i] if isinstance(manos[2],tuple) else manos[2]))
        else: brazo_(d,h,*br[i],ade,ab[i])
    ar(0,hb,False); k,f=ik2(H,pies[0],rod[0]); pierna_(d,tuple(H),tuple(k),tuple(f),False,punta=punta[0])
    if mo: G2.mochila(d,C,u,v)
    k,f=ik2(H,pies[1],rod[1]); pierna_(d,tuple(H),tuple(k),tuple(f),True,punta=punta[1],cal=ST['media']); G2.tronco(d,H,u,v,lar); torso_l(d,H,u,v,lar)
    hc=C+u*((.27-.09*hund)*kc/.92+.75*J)+v*.03; cb=lambda: d.mete(cara_(e,yaw,t,kc).mueve(lambda g:A.translate(A.rotate(g,-inc*.35+cab,origin=(0,0)),*hc)))
    if encima: ar(1,hb2,True); cb()
    else: cb(); ar(1,hb2,True)
    return d
def corre(p,e,t,inc=22,alo=0.,yaw=.8,cab=0.,hund=0.,grita=0.):
    """carrera de lado hacia +x; alo = manoteo; grita = una mano junto a la boca, la otra llamando"""
    b=math.cos(4*math.pi*(p-.19)); H=(0,.82-.055*b); lar=.50*(1-.05*b); q=2*math.pi*p; s=math.sin(q+math.pi/2); F=[];Pu=[]
    for z in(p+.5,p): x,y=zancada(z); F.append((x*1.05,y*1.1)); Pu.append(-55*min(1,y/.35))
    nA=(-90-inc+68*-s,-90-inc+68*-s+88); nB=(-90-inc+68*s,-90-inc+68*s+88); fA=(142+24*math.sin(q+1),104+38*math.sin(q+.3)); fB=(-20+22*math.sin(q+2.6),18+38*math.sin(q+2.0)); m=lambda a,b_,k:tuple(x+(y-x)*k for x,y in zip(a,b_))
    if grita: gA=(96+8*math.sin(t*9),84+40*math.sin(t*15)); gB=(2+10*math.sin(t*9),14+30*math.sin(t*15+.5)); br=[m(nA,gA,grita),m(nB,gB,grita)]
    else: br=[m(nA,fA,alo),m(nB,fB,alo)]
    return lado_(e,t,H,inc-10*alo,F,br,yaw,cab+4*b,lar,hund,(max(alo,grita),max(alo,grita)),Pu)
def frente_(e,t,H=(0,.82),C=None,pies=((-.10,0),(.10,0)),rod=((-.125,.42),(.125,.42)),br=(((-.33,1.05),(-.36,.80),0),((.33,1.05),(.36,.80),0)),yaw=0,rueda=0,hund=0.,esc=(1,1),delante=(True,True),ma=1,cab=(0,0),piernas_encima=False,mochila=None,kc=KC,punta_f=(None,None),ancho=1.):
    """de frente. H cadera, C base del cuello; pies y rodillas dados; br=[(codo,mano,abierta) izq de la pantalla, der]; ma = qué lado (−1/1) lleva calcetín"""
    d=Dib(); H=np.array(H,float); C=np.array(C if C is not None else H+(0,.47),float); mo=ST['mochila'] if mochila is None else mochila
    if mo: d.f(A.translate(blob([(-.22,-.02),(-.23,.34),(.0,.42),(.23,.34),(.22,-.02)]),*H),MOCHs)
    def pier():
        for i,k_ in enumerate((-1,1)): pierna_(d,(H[0]+k_*.085,H[1]),tuple(rod[i]),tuple(pies[i]),True,esc[i],punta_f[i] or 1,punta_f[i] is None,cal=ST['media'] and ma==k_)
    def bra(i):
        k_=(-1,1)[i]; c,m,ab=br[i]; s=C+np.array((k_*.20,-.04+.05*hund)); c=np.array(c,float); m=np.array(m,float); u=m-c; an=math.degrees(math.atan2(u[1],u[0])); d.f(tubo([tuple(s),tuple(c),tuple(m-u/max(np.hypot(*u),1e-6)*min(.05,np.hypot(*u)*.5))],.070,.056),ROJO,som=ROJOs)
        if ST['lodo']>.05: q=c+u*.6; d.f(tubo([tuple(q-u*.15),tuple(q+u*.15)],.052,.05),LO,0)
        G2.mano(d,m,an,True,ab)
    if not piernas_encima: pier()
    for i in(0,1): (None if delante[i] else bra(i))
    n=ancho; d.f(blob([(H[0]-.17*n,H[1]-.05),(H[0]-.185*n,H[1]+.2),(C[0]-.225*n,C[1]-.02),(C[0]-.12,C[1]+.06),(C[0]+.12,C[1]+.06),(C[0]+.225*n,C[1]-.02),(H[0]+.185*n,H[1]+.2),(H[0]+.17*n,H[1]-.05),(H[0],H[1]-.08)]),ROJO,som=ROJOs,d=.06); mx=lambda x,y:(H[0]+(C[0]-H[0])*y+x,H[1]+(C[1]-H[1])*y)
    if mo:
        for k in(-1,1): d.l([mx(k*.12,1.08),mx(k*.13,.68),mx(k*.155,.25)],.024,'#a88336')
    d.l([mx(0,1),mx(0,-.08)],.009,'#6d1319')
    if ST['lodo']>.05: L=ST['lodo']; manchas(d,[mx(-.08,.62),mx(.09,.30),mx(-.05,.08)],elip(H[0],(H[1]+C[1])/2,.17,.27),[.08*L,.075*L,.08*L])
    if piernas_encima: pier()
    d.mete(cara_(e,yaw,t,kc).mueve(lambda g:A.translate(A.rotate(g,rueda,origin=(0,0)),C[0]+cab[0],C[1]+(.275-.075*hund)*kc/.92+cab[1])))
    for i in(0,1): (bra(i) if delante[i] else None)
    return d
def vuela_(k,e,t):
    """en el aire hacia +x: sale estirado, manotea y cae de panza"""
    s=max(0,1-k*3.0); f=G2.sua_(.55,1.,k); inc=30*s+12*(1-s)+58*f; H=(0,.92); lar=.50*(1+.14*s); q=k*2.4; F=[]
    for z in(q+.5,q): x,y=zancada(z); F.append((x*.9+.05,.12+y*1.05))
    F=[(a*(1-s)+b*s,c*(1-s)+d_*s) for (a,c),(b,d_) in zip(F,[(-.72,.34),(-.42,.12)])]; F=[(a*(1-f)+b*f,c*(1-f)+d_*f) for (a,c),(b,d_) in zip(F,[(-.80,.62),(-.70,.40)])]
    w=math.sin(t*21); w2=math.sin(t*21+1.4); A1=(140+28*w)*(1-f)+(-10+8*w)*f; A2=(104+42*w2)*(1-f)+(10+10*w2)*f; B1=(-40+14*w2)*(1-f)+(-28+8*w)*f; B2=(-14+22*w)*(1-f)+(0+8*w2)*f
    return lado_(e,t,H,inc,F,[(A1,A2),(B1,B2)],.85,20*f+5*w*(1-f),lar,.0,(1,1),(-40-20*f,-15-30*f))
def zapato_solo(g=0):
    d=Dib(); b=ST['media'],ST['lodo']; ST['media']=False; ST['lodo']=0; bota(d,(0,0),True,punta=g); ST['media'],ST['lodo']=b; return d
