"""Caras con gestos: cada expresión es una lista de números, así una se transforma en otra dentro de la misma toma."""
from plano import *
BASE=dict(ci=0.,ce=0.,cd=0.,ex=1.,ey=1.,od=1.,ls=0.,li=0.,la=0.,pu=1.,mx=0.,my=0.,mw=.06,mh=.0,mc=0.,ma=0.,dt=0.,on=0.,le=0.,jaw=0.,pal=0.,sud=0.,ven=0.,lag=0.,pel=0.,sx=1.,sy=1.,oje=0.,mof=0.,ap=0.,nar=0.,roj=0.,tem=0.,bl=0.)
def E(**k): return {**BASE,**k}
# ci/ce: ceja por dentro/por fuera (+ sube); cd: la derecha distinta; ls/li: párpados; la: párpado enojado; pu: pupila; mw,mh: boca; mc: comisuras; dt: dientes apretados; ap: ojos apretados
EX=dict(
 susto=E(ci=.040,ce=.020,ex=1.04,ey=1.15,pu=.80,mw=.034,mh=.036,mc=-.2,pel=.25,sud=0),
 panico=E(ci=.052,ce=.0,cd=.02,ex=1.20,ey=1.50,od=1.06,pu=.38,mw=.110,mh=.092,mc=-.35,le=1,jaw=.10,pel=.85,sy=1.06,sx=.96,pal=.30,tem=.8,sud=1),
 esfuerzo=E(ci=-.050,ce=.030,ex=1.02,ey=.90,ls=.32,li=.16,la=1.1,pu=.95,mw=.100,mh=.036,mc=-.25,dt=1,sy=.96,sx=1.04,roj=.55,sud=1),
 reojo=E(ci=.030,ce=.0,cd=.05,ex=1.06,ey=1.06,od=1.08,ls=.14,pu=.62,mx=-1.35,mw=.050,mh=.0,mc=-1.1,ma=.012,pel=.15,pal=.10,sud=1),
 decidido=E(ci=-.062,ce=.034,ex=1.0,ey=.88,ls=.42,li=.10,la=1.4,pu=1.12,mw=.062,mh=.0,mc=-.45,sy=.97,sx=1.02,roj=.35),
 grito=E(ci=.012,ce=-.016,ap=1.,mw=.118,mh=.112,mc=-.15,le=1,jaw=.15,pel=.9,sy=1.08,sx=.95,roj=.85,tem=.5),
 alivio=E(ci=.040,ce=.0,ex=1.0,ey=.95,ls=.58,la=-.7,pu=1.1,my=.2,mw=.078,mh=.0,mc=.85,mof=-.012,lag=1.,sud=1),
 helado=E(ci=.062,ce=-.004,cd=.0,ex=1.24,ey=1.62,od=1.04,pu=.24,mw=.070,mh=.0,mc=-.7,on=.75,pal=1.,pel=1.,sy=1.05,sx=.97,tem=1.2,sud=1),
 asombro=E(ci=.055,ce=.035,ex=1.14,ey=1.42,pu=.55,mw=.040,mh=.056,mc=-.1,jaw=.04,pel=.45,pal=.12,sy=1.05,sx=.96),
 galan=E(ci=.012,ce=.010,cd=.050,ex=1.0,ey=.98,od=1.04,ls=.36,la=.2,pu=1.12,mw=.072,mh=.0,mc=.95,ma=.030,mof=-.006),
 sonrie=E(ci=.030,ce=.026,cd=.020,ex=1.04,ey=1.10,pu=1.10,mw=.092,mh=.036,mc=.55,dt=1),
 duda=E(ci=.0,ce=.010,cd=.055,ex=1.02,ey=1.02,od=1.05,ls=.30,pu=.95,mw=.046,mh=.0,mc=-.7,ma=.02),
)
def mez(a,b,k):
    a=EX[a] if isinstance(a,str) else a; b=EX[b] if isinstance(b,str) else b; return {q:a[q]+(b[q]-a[q])*k for q in a}
PARP=.085
def pista(t,P,d=.16,parp=True):
    """P=[(t,expresión)...]: pasa de una a otra en d segundos, con un rebote pequeño"""
    e=EX[P[0][1]]
    for ti,n in P[1:]:
        if t<=ti: break
        u=(t-ti)/d; k=1-math.exp(-u*3.2)*math.cos(u*2.6) if u<3 else 1.; e=mez(e,n,k)
        if parp and u*d<PARP and n!='grito' and EX[n]['ap']<.5: e={**e,'bl':1.}
    return e
def mx3(a,b,k): a,b=lin(a) if isinstance(a,str) else a,lin(b); return [x+(y-x)*k for x,y in zip(a,b)]
def sol_(v,a,b): return max(a,min(b,v))
RX,RY=.265,.292
def bola(lon,y,yw):
    """un punto de la cara sobre una bola: x en el dibujo y cuánto se ve de frente"""
    a=math.radians(max(-89.9,min(89.9,lon+yw))); r=RX*math.sqrt(max(.02,1-(y/RY)**2)); c=math.cos(math.radians(lon+yw)); return r*math.sin(a)*(1 if c>0 else 1.35), c
def cara(e,yaw=0,t=0.):
    """Mateo: cabeza lisa que gira de verdad; pocos rasgos y grandes. yaw -1..1. El color sube y baja con el miedo."""
    d=Dib(.021); yw=yaw*58; J=max(0,e['jaw'])*.62; pe=max(0,e['pel']); tm=e['tem']; X=lambda l,y:bola(l,y,yw)
    P1=mx3(PIEL,'#e0563c',sol_(e['roj'],0,1)*.75); P2=mx3(PIELs,'#b03a2c',sol_(e['roj'],0,1)*.75); pal=sol_(e['pal'],0,1)
    cab=blob([(RX*math.cos(a)*(1.0 if math.sin(a)>-.2 else .97),(RY*math.sin(a) if math.sin(a)>0 else (RY+J)*math.sin(a))) for a in np.linspace(0,2*math.pi,18)[:-1]])
    # pelo: una gorra negra de puntas propias, se para con el susto
    n=7; pt=[]
    for k in range(n):
        a=math.radians(158-22.7*k-yaw*7); L=(.050+.020*(k%2))+pe*(.085+.020*math.sin(k*2.1+t*19)); w=math.radians(10.5); r=1.03
        pt+=[(math.cos(a+w)*RX*r,math.sin(a+w)*RY*r),(math.cos(a-.10*(1-pe))*(RX+L),math.sin(a-.10*(1-pe))*(RY+L))]
    a=math.radians(158-22.7*n+12-yaw*7); pt.append((math.cos(a)*RX*1.03,math.sin(a)*RY*1.03)); cas=Polygon(pt+[(RX*1.02,-.12),(RX*.80,-.185),(-RX*.80,-.185),(-RX*1.02,-.12)]).buffer(0).union(cab.buffer(.014).intersection(box(-1,-.185,1,1))); d.f(cas.buffer(.006),PELO)
    # orejas: la del lado que se aleja queda dentro de la cabeza
    def oreja(k,fr):
        x,c=X(k*96,-.02); 
        if (c>.12)!=fr or c<-.35: return
        x=k*RX*1.0 if not fr else RX*math.sin(math.radians(k*96+yw)); d.f(elip(x,-.035,.050,.066),P1,som=P2,d=.015); d.l([(x+k*.012,-.010),(x-k*.012,-.030),(x+k*.008,-.055)],.0065)
    for k in(-1,1): oreja(k,False)
    d.f(cab,P1,som=P2,d=.026)
    if pal>.01:  # se le va el color de arriba hacia abajo
        yy=RY-(2*RY+J)*min(1,pal*1.08)-.004; W_=box(-1,yy,1,1); d.f(cab.intersection(W_),'#e4e8ee',0); d.f(cab.intersection(W_).difference(A.translate(cab,.016,.013)),'#a9b6cf',0); up=RY-.23*pal; d.f(cab.intersection(box(-1,up,1,1)),'#9fb0d4',0)
    # línea del pelo sobre la cara
    al=.040*pe; F=[(-112,-.178),(-92,-.118),(-76,-.040),(-71,.060),(-58,.140),(-46,.108),(-30,.205),(-14,.146),(4,.215),(20,.152),(36,.210),(50,.114),(60,.138),(71,.060),(76,-.040),(92,-.118),(112,-.178)]
    L_=[((X(l,y+al*(y>0))[0] if X(l,y)[1]>.02 else (.6 if l>0 else -.6)),y+al*(y>0)) for l,y in F]; iz,de=L_[0][0],L_[-1][0]; lo=lambda x,k:x
    pos=Polygon([(lo(iz,-1),-.7)]+[(lo(x,1),y) for i,(x,y) in enumerate(L_)]+[(lo(de,1),-.7)]).buffer(0); cap=cab.buffer(.021).intersection(box(-1,-.185,1,1)).difference(pos.buffer(.0)); cap=cap.intersection(box(-1,-1,1,1)); d.f(cap,PELO,0)
    d.l([(q*RX*.62+yaw*.05,RY*.80+.03*(1-(q*1.3)**2)) for q in(-.62,-.2,.2)],.011,'#5a5272')
    for k in(-1,1): oreja(k,True)
    cl=cab.buffer(.004)
    def tr(P,w,c=N): d.f(LineString(curva(P,6,False) if len(P)>2 else P).buffer(w,8),c,0)
    # ojos grandes
    bl=sol_(e['bl'],0,1); ZE=-.018
    for k in(-1,1):
        f=e['od'] if k>0 else 1.; x,c=X(k*21.5,ZE); 
        if c<.10: continue
        c=.35+.65*c if c<.9 else c; a=min(.088,.070*e['ex']*f**.5)*c; b=.072*e['ey']*f; x=max(-RX+.4*a,min(RX-.4*a,x))
        if e['ap']>.5: # apretados
            w=.050*c; tr([(x+k*w,ZE+.046),(x-k*w,ZE+.002),(x+k*w,ZE-.042)],.0165); continue
        if bl>.6: tr([(x-a,ZE+.004),(x,ZE-.030),(x+a,ZE+.004)],.0165); continue
        g=elip(x,ZE,a,b).intersection(cl); d.f(g,'#fffdf6',.0125)
        r=max(.0085,.036*e['pu']); px=x+sol_(.040*e['mx']+.022*yaw,-(a-r*.6*c),a-r*.6*c)+.006*tm*math.sin(t*83+k); pz=ZE+sol_(.036*e['my'],-(b-r*.8),b-r*.8); d.f(elip(px,pz,r*c**.5,r*1.12).intersection(g),N,0)
        if r>.016: d.f(elip(px+r*.34,pz+r*.40,r*.33,r*.33).intersection(g),'#ffffff',0); d.f(elip(px-r*.36,pz-r*.42,r*.15,r*.15).intersection(g),'#ffffff',0)
        G=g.buffer(.004); ls=max(sol_(e['ls'],0,.9),bl*.7); li=sol_(e['li'],0,1); an=e['la']*.030
        zz=ZE+b-2*b*ls
        if ls>.02: T_=Polygon([(x-k*.12,zz-an),(x+k*.12,zz+an),(x+k*.12,ZE+.3),(x-k*.12,ZE+.3)]); d.f(G.intersection(T_),mx3(P1,'#cfd6e4',pal),0); d.f(LineString([(x-k*.12,zz-an),(x+k*.12,zz+an)]).buffer(.0125).intersection(g.buffer(.0125)),N,0)
        if li>.02: zi=ZE-b+2*b*li; d.f(G.intersection(box(x-.2,ZE-.3,x+.2,zi)),mx3(P1,'#e4e8ee',pal),0); d.f(LineString([(x-.12,zi),(x+.12,zi)]).buffer(.0085).intersection(g.buffer(.0125)),N,0)
        if e['lag']>.3: d.f(elip(x,ZE-b*.86,a*.60,.016).intersection(G),'#9fdcff',0)
    for k in(-1,1): # cejas gruesas, van encima del pelo
        f=e['od'] if k>0 else 1.; x,c=X(k*21.5,.10)
        if c<.10: continue
        c=.35+.65*c if c<.9 else c; b=(.072*e['ey']*f if e['ap']<.5 else .072)*(1 if bl<.6 else .8); q=e['cd'] if k>0 else 0; T0=ZE+b+.030; w=.066*c; x=max(-RX+w*.7,min(RX-w*.7,x))
        PJ=[(x-k*w,T0+e['ci']*1.0+q*.5),(x,T0+.014+(e['ci']+e['ce'])*.45+q*.8),(x+k*w,T0+e['ce']*.9+q*.7)]; TP=[(u_,min(z_,.232)) for u_,z_ in PJ]; d.f(LineString(curva(TP,6,False)).buffer(.031,8).intersection(cap),mx3(P1,'#9fb0d4',1. if pal>.2 else 0.),0); tr(TP,.0205,PELO)
    # nariz: un trazo
    x,c=X(3,-.09); e['mh']<.085 and tr([(x-.004,-.078),(x+.020*(1 if yaw>-.2 else -1),-.104),(x-.010,-.110)],.0085)
    # boca
    mw,mh,mc=min(.150,e['mw']*1.12),e['mh']*1.05,e['mc']; Y=-.178-J*.42+e['mof']; xm,c=X(e['ma']*190,-.17); c=.30+.70*max(.1,c); dt=e['dt']; mw*=c
    def borde(u,sg):
        z=mc*.040*(u*u)+e['on']*.012*math.sin(u*9+t*26)+e['ma']*.45*u; h=mh*(.85 if sg>0 else 1.15)*(1-abs(u)**2.6)**.55; return (xm+u*mw,Y+z+sg*h)
    U=np.linspace(-1,1,25); cb=cab.buffer(-.012)
    if mh<.010: d.f(LineString([borde(u,0) for u in U]).buffer(.0135,8).intersection(cl),N,0)
    else:
        M=Polygon([borde(u,1) for u in U]+[borde(u,-1) for u in U[::-1]]).buffer(0).intersection(cb); d.f(M,'#3d0d16',.0125)
        if dt>.5:
            d.f(M.buffer(-.001),'#fffaf0',0); d.f(LineString([(xm+u*mw,(borde(u,1)[1]+borde(u,-1)[1])/2) for u in U]).buffer(.0048).intersection(M),N,0); [d.f(LineString([(xm+q*mw,Y-.2),(xm+q*mw,Y+.2)]).buffer(.0036).intersection(M),N,0) for q in(-.5,0,.5)]
        else:
            if mh>.05: d.f(M.intersection(Polygon([(borde(u,1)[0],borde(u,1)[1]-min(.030,mh*.40)) for u in U]+[(xm+mw,Y+.4),(xm-mw,Y+.4)]).buffer(0)),'#fffaf0',0)
            if e['le']>.2: d.f(M.intersection(elip(xm,Y-mh*1.05,mw*.72,mh*.62)),'#e0555a',0)
    if e['sud']>=1: x,c=X(44,.06); z=.065-.05*((t*1.5)%1); r=.019; (d.f(blob([(x,z+r*2),(x+r,z-r*.3),(x,z-r),(x-r,z-r*.3)]).intersection(cab.buffer(.05)),'#a9e0ff',.008) if c>.1 else None)
    sx,sy=e['sx'],e['sy']; tx=.007*tm*math.sin(t*91); return d.mueve(lambda g:A.translate(A.scale(g,sx,sy,origin=(0,-.12)),tx,0))
# boca que habla: cada letra de la palabra que suena da una forma (abierta, ancha, redonda o cerrada)
FB=dict(a=(.086,.062),e=(.094,.042),i=(.096,.030),y=(.090,.026),o=(.056,.056),u=(.042,.042),m=(.070,.0),b=(.070,.0),p=(.070,.0),l=(.074,.030),r=(.074,.026)); FB.update({'á':FB['a'],'é':FB['e'],'í':FB['i'],'ó':FB['o'],'ú':FB['u']})
def habla(e,t,fuerza=1.):
    from tiempos_p import PAL
    def forma(t):
        for a,b,w in PAL:
            if a<=t<b:
                q=[c for c in w.lower() if c.isalpha() and c!='h']; j=(t-a)/(b-a)*len(q); return FB.get(q[min(len(q)-1,int(j))],(.076,.018)),1.
        return (.07,0.),0.
    S=[forma(t+x) for x in(-.045,-.015,.015,.045)]; k=sum(s for _,s in S)/4
    if k<=0: return e
    mw=sum(f[0] for f,_ in S)/4; mh=sum(f[1] for f,_ in S)/4*fuerza; g=max(1.,min(1.5,1+(e['mh']-.05)*8)); mw*=.75+.25*max(1.,g)
    return {**e,'mw':e['mw']*(1-k)+mw*k,'mh':e['mh']*(1-k)+mh*g*k,'dt':0. if k>.4 else e['dt'],'le':1. if mh*g>.035 else e['le'],'on':e['on']*(1-k),'jaw':e['jaw']*(1-k)+k*mh*.9}
def habla_v(e,t,PAL,fuerza=1.):
    def forma(t):
        for a,b,w in PAL:
            if a<=t<b:
                q=[c for c in w.lower() if c.isalpha() and c!='h']; j=(t-a)/(b-a)*len(q); return FB.get(q[min(len(q)-1,int(j))],(.076,.018)),1.
        return (.07,0.),0.
    S=[forma(t+x) for x in(-.045,-.015,.015,.045)]; k=sum(s for _,s in S)/4
    if k<=0: return e
    mw=sum(f[0] for f,_ in S)/4; mh=sum(f[1] for f,_ in S)/4*fuerza; g=max(1.,min(1.5,1+(e['mh']-.05)*8)); mw*=.75+.25*max(1.,g)
    return {**e,'mw':e['mw']*(1-k)+mw*k,'mh':max(.012,e['mh']*(1-k)+mh*g*k),'dt':0. if k>.4 else e['dt'],'le':1. if mh*g>.035 else e['le'],'jaw':e['jaw']*(1-k)+k*mh*.9,'_v':1}
