"""Las tomas del largo, una función por toma. c.u = segundos desde que empieza la toma."""
from motor_l import *
F,K,Z='feria','cocina','afuera'; UP='arriba'; MX,MY=0,-2; CJ=True
AL=['sonrie','asombro','sonrie','calma','feliz']
def fila_m(c,ys=(-1,2.6,6.2),x=7.2,e=None,b='lados',mir=None):
    for s in(-1,1):
        for k,y in enumerate(ys): c.m(['burrito','gallo','estrella'][(k+(s>0))%3],s*(x+.5*k),y,ph=k+(s>0),key=('fm',k,s,str(b)),b=b,lejos=True)
# ============================== 1. avance
@s_(F,'A01')
def _(c):
    c.pl(0,-2,1.05,3.7,.10,38,dz=.55); L=[(-1,-1,1.0,0),(1,-1,1.22,7),(-1,0,1.5,1),(1,0,1.35,5),(-2,-1,1.75,8),(2,-1,1.9,10),(-2,0,2.1,9),(2,0,2.0,6),(0,1,1.7,3)]; c.maq(); fila_m(c,(3,6,9))
    c.m('mateo',0,-2,e=[(0,'duda'),(1.05,'pero'),(c.l(0)+.1,'harto')],b='caja',caja=1,mir=(.9*math.sin(c.u*3),-.3) if 1.05<c.u<2.2 else None); return c.caen(L,'duda')
@s_(F,'A02')
def _(c):
    c.pl(0,-2,1.32,1.55,.14); c.gente([4,6,7],'duda',y0=0,sy=1.5,hueco=1.0); c.m('mateo',0,-2,e=[(0,'duda'),(.25,'abajo_'),(c.l(0,.55),'galan')],b=[(0,'caja'),(.15,('caja','pecho'))],caja=1,caja_y=(-.08,1.0))
EX['abajo_']=E(ci=.030,ce=.0,ex=1.04,ey=1.05,ls=.22,my=-1.3,pu=.9,mw=.05,mh=0.,mc=-.4)
@s_(F,'A03')
def _(c): c.pl(0,-2,1.42,1.25,.22,r0=-3,r1=2); c.maq(); c.m('mateo',0,-2,e=[(0,'galan'),(c.l(0,.5),'sonrie')],b=[(0,'caja'),(.05,('caja','saluda'))],caja=1,caja_y=(-.08,1.0))
@s_(F,'A04')
def _(c):
    q=c.s(.0,.35); c.w.luz(1-.62*q); c.pl(0,-2,1.25,4.2,-.05,38,dz=.5); c.foco(0,-2,f=1.3*(c.u>.35)); fila_m(c,(-.6,1.8,4.2),3.0); c.maq(foco='#ff6a5a' if c.u>.35 else '#ffe27a'); c.m('mateo',0,-2,e=[(0,'sonrie'),(.42,'helado')],b='caja',caja=1); c.w.luz(1-.62*q,1. if c.u>.35 else .5)
# ============================== 2. llega la pizza
@s_(Z,'B01')
def _(c):
    q=sal(min(1,c.u/1.1)); y=-2+0*q; x=6.5*(1-q); c.cam((0,-10.5,1.5),(0,4,3.1),(0,-9.2,1.7),(0,8,4.2),lens=36); c.m('mateo',x,-2.0,.22,e=[(0,'decidido'),(1.1,'asombro')],b='manub',extra=lambda d,br,hc:d.mete(moto_f(c.t)),girar=-9*(1-q)*(c.u<1.1))
@s_(Z,'B02')
def _(c):
    c.pl(0,-2,1.45,1.9,.12); nota=lambda d,br,hc:(d.mete(moto_f(c.t)),d.mete(A_mueve(papelito(None,w=.13,h=.17),.17,1.13)),[d.l([(.08,1.22-.055*i),(.25-.04*(i%2),1.22-.055*i)],.007,'#8f8a9c') for i in range(4)],mano(d,(.30,1.06),90,True,0)); c.m('mateo',0,-2,.22,e=[(0,'abajo_'),(c.l(0,.62),'sonrie')],b=('manub','mira'),extra=nota)
@s_(F,'B03')
def _(c):
    x,y=PTA; q=c.s(0,.4); c.w.abre(q*(1-c.s(1.5,1.62)),0); c.cam((x+.6,y-6.2,1.9),(x,y,1.75),(x+.3,y-5.2,1.6),(x,y,1.55),lens=52); yy=y+.25-1.9*c.s(.25,1.0); c.m('mateo',x,yy,abs(math.sin(c.u*9))*.05*(c.u<1.0),e=[(0,'sonrie'),(1.62,'susto'),(1.95,'duda')],b=[(0,'caja'),(c.l(0)-.1,('caja','saluda')),(c.fin()+.2,'caja')],caja=1,caja_y=(-.05,1.0),som=c.u>.3)
@s_(F,'B04')
def _(c):
    q=.16+.84*c.s(.55,1.0); c.w.luz(q,.12+.88*c.s(.55,1.0)); c.cam((0,-10.6,1.9),(0,8,3.5),(0,-10.0,2.6),(0,10,4.1),lens=29,ea=sal); c.maq(); fila_m(c); c.gente([6,8,8,9],AL,['lados','lados',UP],y0=1.5,sy=2.1,hop=lambda i:.12*abs(math.sin(c.u*6+i)) if c.u>1. and i%3==0 else 0); c.m('mateo',-1.5,-5.2,e=[(0,'duda'),(.7,'asombro')],b='caja',caja=1)
@s_(F,'B05')
def _(c): c.pl(0,17.5,3.7,9.4,.16,44,dz=-.6); c.maq(mira=(0,-.6)); c.gente([9],AL,[('frente','frente'),('boca','boca')],y0=13.2,sx=1.05,hueco=0,hop=lambda i:.05*abs(math.sin(c.u*12+i)))
@s_(F,'B05b')
def _(c):
    if c.u<1.45:
        c.pl(0,0,.95,3.0,.08,44,dz=.5); u=c.u-.35; f=max(0,u-.1); z=.75-5.5*f*f; q=Dib(.03); q.f(elip(0,.02,.30,.07),'#e6ecf2',som='#b9c2cf'); q.f(blob([(-.22,.08),(-.18,.27),(0,.33),(.18,.27),(.22,.08),(0,.03)]),'#c9702a',som='#8f4a1a',d=.04); [q.f(A.rotate(elip(k*.22,.20,.06,.13),-k*35),'#c9702a',som='#8f4a1a') for k in(-1,1)]; [q.f(elip(k*.30,.31,.04,.03),'#fff6e6') for k in(-1,1)]
        if u<.1: c.d(A_mueve(mesita(),0,0),0,.1,0,key='mesita')
        else: c.d(mesita,0,.1,z-.75,key='mesita',girar=8*f)
        if z>-3: c.d(q,0,.05,z,girar=-14*f)
        c.gente([6,8],'sonrie' if u<.15 else 'susto',('frente','frente'),y0=2.4); return {(0,0):c.s(.35,.5)}
    c.pl(0,-2,1.45,1.35,.12); c.gente([5,7],'susto','lados',y0=1,hueco=.8); c.m('mateo',0,-2,e=[(0,'reojo'),(c.l(0,.55),'duda')],b=[(0,'caja'),(1.5,('caja','boca'))],caja=1,caja_y=(-.08,1.0),mir=(0,0))
def mesita(): d=Dib(.03); d.f(box(-.42,.62,.42,.72),'#fff1d6',som='#dcc39c'); [d.f(box(x-.04,0,x+.04,.62),'#8a5a34') for x in(-.32,.32)]; return d
@s_(F,'B06')
def _(c): c.pl(0,-2,1.35,2.5,.12,dz=.2); c.maq(); c.gente([6,8,8],['calma','duda'],y0=.8,hueco=1.0); c.m('mateo',0,-2,e=[(0,'duda'),(c.l(0,.35),'sonrie')],b=[(0,'caja'),(.15,'ofrece')],caja=1)
@s_(F,'B07')
def _(c):
    a=c.k; c.cam((-.6,-8.4,1.5),(.0,3,1.3),(1.2,-6.4,1.5),(2.6,5,1.4),lens=48); c.gente([8,10],'serio',y0=1.,sx=1.05,hueco=0,mir=(0,0),quita=(7,)); z=.45*max(0,math.sin((c.u-1.2)*8)) if 1.2<c.u<1.6 else 0; c.m('burrito',2.55,3.4,z+.55,ph=2,b=[(0,'lados'),(1.2,UP),(1.75,'lados')],som=0)
@s_(F,'B08')
def _(c):
    x,y=PTA; q=c.u; pu=math.sin(q*16)*.05*(q<.95); c.pl(x,y-1.0,1.4,2.7,.14,dx=.3); c.m('mateo',x+pu,y-.75,e=[(0,'esfuerzo'),(.98,'harto'),(c.l(0,.5),'decidido')],b=[(0,('caja','senala')),(.98,'caja')],caja=1,caja_y=(-.08,1.0) if q<1 else None,girar=5*(q<.95))
@s_(F,'B09')
def _(c):
    x,y=PTA
    if c.u<1.35: c.w.abre(0,c.s(.35,.6)); c.pl(x+3.9,y,1.4,3.1,.1,dx=-.2); c.m('mateo',x+3.1,y-.7,e=[(0,'sonrie'),(.65,'duda')],b=('caja','senala'),caja=1,caja_y=(-.08,1.0))
    else:
        v=c.u-1.35; c.pl(x-4.2,y,1.5,2.7,.12); X=x-4.1; hit=max(0,1-abs(v-.45)/.12); c.m('mateo',X+.9-.25*hit*0,y-.8,e=[(0,'sonrie'),(1.85,'susto'),(2.4,'harto')],b=[(0,('senala','caja'))],caja=1,caja_y=(.08,1.0))
        if .40<v<.8: c.d(lineas(7,.10,.20,a0=20,a1=160),X+.28,y-.85,1.30)
@s_(F,'B10')
def _(c):
    q=c.s(.25,.7); c.pl(0,-2,1.3,2.9,.16,44); P=[(-2.5,-.6),(-1.55,-.2),(-.8,.3),(.8,.3),(1.55,-.2),(2.5,-.6)]
    for k,(x,y) in enumerate(P): c.m(['burrito','gallo','estrella'][k%3],x,y,ph=k,rueda=0,girar=(-14 if x<0 else 14)*q,b='lados',lejos=True)
    c.m('mateo',0,-2,e=[(0,'duda'),(.7,'reojo'),(c.l()-.1,'decidido')],b=[(0,'caja'),(.85,'abraza')],caja=1,mir=(1.2*math.sin(c.u*3.5),0) if c.u<c.l() else None)
# ============================== 3. costales
def brinca(c,v=2.6,a=.42,f=0.): return a*abs(math.sin(math.pi*(c.u*v+f)))
@s_(F,'C01')
def _(c):
    q=c.s(.1,.55); c.pl(0,-2,1.0,2.7,.1)
    def ex(d,br,hc): 
        s=Dib(); costal(s,.88,1); s.it=[(g.intersection(box(-2,-1,2,.05+.95*q)),a,b) for g,a,b in s.it]; s.it=[r for r in s.it if not r[0].is_empty]; d.mete(s)
    c.gente([5,7],['decidido','sonrie'],'sacu',y0=.8,cos=True,hueco=.9); c.m('mateo',0,-2,.10*max(0,math.sin((c.u-.1)*9))*(c.u<.6),e=[(0,'susto'),(.7,'harto')],b='caja',caja=1,caja_y=(0,1.08),extra=ex)
@s_(F,'C02')
def _(c): c.pl(-.2,-2,1.0,1.9,.12); c.gente([5,7],['decidido','sonrie'],'sacu',y0=1.2,cos=True,hueco=.9); c.m('tencha',-.35,-2,.03*abs(math.sin(c.u*14))*(c.u<.6),e=[(0,'decidido'),(c.l(),'sonrie')],b='sacu',cos=True); c.m('mateo',.75,-1.7,e='duda',b='caja',caja=1,cos=True,caja_y=(0,1.08),mir=(-1.2,-.6))
@s_(F,'C03')
def _(c): c.pl(0,-2,1.35,1.4,.12); c.gente([5,7],['decidido','sonrie'],'sacu',y0=1.2,cos=True,hueco=.9); c.m('mateo',0,-2,e=[(0,'abajo_'),(c.l(0,.3),'duda'),(c.l(0,.6),'sonrie')],b=[(0,('caja','pecho')),(c.l(0,.4),'caja')],caja=1,caja_y=(-.05,1.02),cos=True)
@s_(F,'C04')
def _(c):
    q=max(0,c.u-c.l()); c.cam((0,-4.2,1.1),(0,5,1.7),(0,-5.0,1.2),(0,4,1.35),lens=44); c.maq('grita' if c.u<1.2 else None); 
    for i in range(22): r=i//8; x=(i%8-3.5)*1.35+(.3 if r%2 else 0); y=6.5+1.5*r-q*(1.1+.25*((i*7)%5)); c.m('rel%d'%(i%12),x,y,brinca(c,2.4+.1*(i%4),.40,i*.37) if q>0 else 0,['esfuerzo','decidido','feliz'][i%3],'sacu',cos=True,num=i*4+2,key=('c4',i),lejos=True)
    c.m('tencha',.6-.2*q,5.8-3.6*q,brinca(c,3.6,.55) if q>0 else 0,e=[(0,'decidido'),(1.,'feliz')],b='sacu',cos=True)
@s_(F,'C05')
def _(c): z=brinca(c,1.5,.16); c.pl(0,-1,1.15,2.5,.1); c.w.cam; c.gente([4,6],['esfuerzo','feliz'],'sacu',y0=3+c.u*.5,cos=True,hop=lambda i:brinca(c,2.2,.3,i*.3),hueco=1.); c.m('mateo',.25*math.sin(c.u*1.4),-1,z,e=[(0,'esfuerzo'),(c.l(0,.5),'pena')],b='abraza',caja=1,caja_y=(0,1.12+.02*math.sin(c.u*9)),cos=True,girar=4*math.sin(c.u*4.7))
@s_(F,'C05b')
def _(c):
    q=c.s(.3,2.6); c.pl(0,-1,1.1,2.8,.05); c.m('mateo',-.65,-1,brinca(c,1.4,.12),e=[(0,'esfuerzo'),(1.5,'duda'),(c.l()-.05,'harto')],b='abraza',caja=1,caja_y=(0,1.12),cos=True,mir=(1.3,.1) if c.u>1.2 else None); c.m('rel2',1.0-.2*q,1.8-3.3*q,brinca(c,1.8,.30),e='dormido',b='sacu',cos=True,num=22); zz(c,1.0-.2*q+.35,1.75-3.3*q,1.9)
def zz(c,x,y,z,g=1):
    d=Dib(.012)
    for j in range(3): q=(c.t*.6+j/3)%1; s=.07+.07*q; X=g*(.25*q+.03*math.sin(q*8)); Y=.5*q; d.f(LineString([(X-s,Y+s),(X+s,Y+s),(X-s,Y-s),(X+s,Y-s)]).buffer(.016,join_style=2),'#cfeaff',.010)
    c.d(d,x,y,z)
@s_(F,'C06')
def _(c):
    q=c.u; c.pl(0,-1,1.2,3.0,.12); g=math.sin(q*11); c.m('rolo',0,-1,brinca(c,2.2,.25),e='furia',b=[(0,'jarra'),(.2,(('senala','abajo'))),(.55,('abajo','senala')),(.9,('senala','abajo')),(1.3,('abajo','senala'))],cos=True)
    for k,(s,ti) in enumerate(((-1,.25),(1,.6),(-1,.95),(1,1.35))): v=max(0,q-ti); x=s*(1.35+3.2*v); c.m('rel%d'%(k*3+1),x,-.8+.1*k,max(0,1.6*v-2.2*v*v)+(.0 if v else brinca(c,2.,.2)),'panico' if v else 'esfuerzo',UP if v else 'sacu',cos=True,girar=-s*200*v,num=20+k,key=('c6',k,v>0),som=0 if v else 1)
@s_(F,'C07')
def _(c): c.pl(0,1,1.4,4.6,.25,44,dz=.3); q=c.k; meta(c,3.2); c.m('mateo',0,2.6-2.0*q,.03*abs(math.sin(c.u*5)),e=[(0,'harto'),(c.l(0,.5),'pena')],b='caja',caja=1,cos=True,caja_y=(0,1.08),girar=2*math.sin(c.u*5)); c.gente([0]) if 0 else None
def meta(c,y):
    def h():
        d=Dib(.04); [d.f(box(k*2.0-.09,0,k*2.0+.09,3.0),'#8a5a34',som='#5b3a24') for k in(-1,1)]; d.f(box(-2.3,2.55,2.3,3.15),'#5a5560',som='#3c3843'); X=-1.05
        for q,P in dict(M=[[(0,0),(0,1),(.4,.45),(.8,1),(.8,0)]],E=[[(.65,1),(0,1),(0,0),(.65,0)],[(0,.5),(.5,.5)]],T=[[(0,1),(.8,1)],[(.4,1),(.4,0)]],A=[[(0,0),(.4,1),(.8,0)],[(.17,.38),(.63,.38)]]).items(): [d.f(LineString([(X+a*.42,2.68+b*.34) for a,b in L]).buffer(.032),'#8f8a9c',0) for L in P]; X+=.56
        return d
    c.d(h,0,y,0,key='meta')
def perdedores(c,e='pena',b='lados',n=6,y=-2,ti=None,mat=True,em='duda',**o):
    """fila sobre las casillas j=-1; Mateo en el centro"""
    L=[(i,-1,(ti or 99)+.32*k,[0,2,3,5,6,9,8,10][k]) for k,i in enumerate((-3,-2,-1,1,2,3))]; return c.caen(L,e,b)
@s_(F,'C08')
def _(c): r=perdedores(c); c.cam((-3.4,-7.6,1.6),(-2.2,-2,1.05),(2.2,-7.6,1.6),(1.2,-2,1.05),lens=46); c.maq(); c.m('mateo',0,-2,e='reojo',b='caja',caja=1); return r
@s_(F,'C09')
def _(c): r=perdedores(c,'susto',ti=.25); c.pl(0,-2,1.0,4.3,.35,44,dz=.55); c.maq(); c.m('mateo',0,-2,e=[(0,'susto'),(.8,'grito'),(c.l(0,.4),'panico')],b=[(0,'caja'),(.8,'abraza')],caja=1); return r
@s_(F,'C10')
def _(c): c.w.luz(.45,.5); c.foco(0,-2,f=1.2*(c.u>.25)); c.w.luz(.45,1.); c.pl(0,-2,1.15,2.6,.2,dz=.3); c.m('mateo',0,-2,e=[(0,'panico'),(.4,'grito')],b='abraza',caja=1,girar=1.2*math.sin(c.u*40)); return {(i,-1):1 for i in(-3,-2,-1,1,2,3)}
@s_(F,'C11')
def _(c): p=1. if int(c.u*7)%3==0 else 0.; c.pl(0,17.5,4.6,7.4,.14,44); c.maq(mira=(1.2*math.sin(c.u*4),-.7),parp=p,foco='#ffe27a')
@s_(F,'C12')
def _(c):
    q=c.s(.0,.4); c.pl(0,17.5,2.6,5.0,.08,44); c.maq(mira=(0,-1)); c.d(lambda:papelito(w=.42,h=.55),0,17.4,.55-.35*q,1.,key='pp',girar=3*math.sin(c.u*3))
@s_(F,'C13')
def _(c): c.foco(0,-2,f=.8); c.pl(0,-2,1.45,1.25,.15); e={**EX['panico'],'ap':0.,'bl':1.} if c.u<.12 else None; c.m('mateo',0,-2,e=[(0,'unojo_'),(.75,'asombro'),(1.5,'duda')],b='abraza',caja=1)
EX['unojo_']=E(ci=.030,ce=.010,cd=.05,ex=.62,ey=.15,od=7.,pu=.9,mx=1.2,mw=.052,mh=.0,mc=-.7)
@s_(F,'C14')
def _(c): c.pl(.1,-2,1.1,1.9,.12); q=.05*math.sin(c.u*13)*(c.u<.6); c.m('mateo',.45+q,-2,e=[(0,'susto'),(1.1,'duda'),(c.l(0,.7),'galan')],b='caja',caja=1,mir=(-1.2,-.7),girar=-5*(c.u<.6)); c.m('tencha',-.55,-2.15,e=[(0,'furia'),(c.l(0,.35),'galan')],b=[(0,('lados','senala')),(1.0,('lados','piensa'))])
# ============================== 4. cuchara y huevo
@s_(F,'D01')
def _(c):
    c.cam((0,-7.6,1.75),(0,-1,.95),(0,-6.4,1.6),(0,-1,1.0),lens=46); c.d(mesa_huevos,0,-2.4,0,key='mesa',som=2.4); [c.d(lambda:huevo(0),-2.25+.5*k,-2.45,.74,.55,key='huevo',girar=3*math.sin(c.u*8+k*2) if (int(c.u*3)+k)%4==0 else 0) for k in range(10) if abs(k-4.5)>0]
    c.gente([8,7],['reojo','susto','decidido'],'jarra',y0=.4,sx=.95,hueco=.55,hu=False); c.m('mateo',0,-1.6,e='duda',b='caja',caja=1,caja_y=(0,1.05))
@s_(F,'D02')
def _(c):
    c.pl(0,-2.4,1.05,1.25,.25); c.d(mesa_huevos,0,-2.4,0,key='mesa'); 
    for k in range(5): h=(int(c.u*4.2)+k)%3==0; c.d(lambda:huevo(0,r=-1 if c.u>.9 else 1),-.92+.46*k,-2.45,.74,.72,key=('h2',c.u>.9),girar=(9*math.sin(c.u*40+k) if h else 0)); h and c.d(lineas(3,.26,.36,a0=60,a1=120),-.92+.46*k,-2.46,1.02,key=None)
@s_(F,'D03')
def _(c):
    u=c.u; q=c.s(.5,.62); c.pl(0,-2,1.35,1.9,.1); c.gente([4,6],'susto','jarra',y0=.6,hueco=.9,hu=True); c.m('rel6',0,-2,e=[(0,'reojo'),(.55,'panico'),(1.0,'grito')],b=[(0,'jarra'),(.62,UP)],num=88,hu=True if u<.55 else False,girar=5*math.sin(u*24)*(u>.7))
    if u<.55: c.d(lambda:huevo(0,abre=min(1,u/.45)),.10,-2.02,1.235,.215,girar=8*math.sin(u*45))
    else: v=u-.55; pk=abs(math.sin(v*17)); z=1.30+min(.42,2.2*v)-.0; c.d(gotera(u),.10+.10*math.sin(v*9),-2.05,z+.06*pk,.62,girar=16*math.sin(v*17)); c.d(lineas(6,.18,.30,'#fff6ea'),0,-2.06,1.62) if pk>.7 and v>.3 else None
@s_(F,'D04')
def _(c):
    q=c.k; c.pl(0,-2,1.0,2.3,.0); x=1.5-3.0*q
    def ex(d,br,hc): [cuchara(d,k*.13,hc[1]-.205,True) for k in(-1,1)]
    c.gente([5,7],['reojo','susto'],'jarra',y0=.6,hueco=0,hu=True); c.m('tencha',x,-2,.05*abs(math.sin(c.u*8)),e='galan',b='jarra',extra=ex,habla=False); nota(c,x+.3,-2.02,1.35)
def nota(c,x,y,z):
    d=Dib(.012)
    for j in range(2): q=(c.t*.8+j/2)%1; X,Y=.3*q,.45*q; d.f(elip(X,Y,.035,.026),N,.0); d.l([(X+.03,Y),(X+.03,Y+.12),(X+.08,Y+.10)],.010)
    c.d(d,x,y,z)
@s_(F,'D05')
def _(c): c.pl(0,-2,1.35,1.8,.15); c.gente([5,7],['reojo','susto'],'jarra',y0=.8,hueco=.9,hu=True); c.m('mateo',.05*math.sin(c.u*3),-1.6-.4*c.k,.02*abs(math.sin(c.u*3)),e=[(0,'decidido'),(c.l(0,.5),'creido')],b='caja',caja=1,caja_y=(0,1.0),hu=True)
@s_(F,'D06')
def _(c): c.pl(.17,-2,1.5,1.62,.1); q=c.s(0,.5); c.m('rolo',1.24-.32*q,-1.85,-.12,e=[(0,'creido'),(c.l()-.05,'asombro')],b='jarra'); c.m('mateo',-.28,-2,e=[(0,'creido'),(c.l()+.1,'panico')],b='caja',caja=1,caja_y=(0,1.0),hu=True,girar=6*c.s(c.l(),c.l()+.2)); c.ha('Rolo') and c.d(lineas(3,.05,.20,a0=165,a1=195),.42,-2.05,1.62)
@s_(F,'D07')
def _(c):
    q=c.k; c.pl(0,-2,1.5,2.9,.1,dz=-.2); X=.9*q-.2; hz=1.35+2.4*q-2.35*q*q; mz=.9*math.sin(math.pi*min(1,q*1.05)); at=q>.86; c.gente([5,7],'asombro',UP,y0=.8,hueco=.6,hu=False)
    if not at: c.d(lambda:huevo(0),X+.35,-2.1,hz+.35,.30,key='hv',girar=-400*q)
    c.m('mateo',X-.0,-2,max(0,mz),e=[(0,'panico'),(.86*c.D,'esfuerzo')],b=[(0,'frente'),(.25,'ofrece')],caja=dict(ab=1-c.s(.86*c.D,.93*c.D),reb=1),girar=-26*math.sin(math.pi*min(1,q*1.05)),som=.7)
@s_(F,'D08')
def _(c): v=c.u; j=.03*math.sin(v*50)*(int(v*3)%2==0); c.pl(0,-2,1.25,1.4,.2); c.m('mateo',0,-2,e=[(0,'alivio'),(.45,'asombro'),(c.l(0,.5),'duda')],b='caja',caja=dict(ab=.35*max(0,math.sin((v-.5)*6)),reb=1,pio=1.) if .5<v<1.1 else 1,caja_y=(j,1.04),mir=(0,-1.2) if v<c.l() else None)
@s_(F,'D09')
def _(c):
    if c.u<c.fin()-.95: c.w.luz(.5,1.); c.foco(0,-2,f=1.2); c.pl(0,-2,1.2,2.6,.1,dz=.3); c.maq(); c.m('mateo',0,-2,e=[(0,'reojo'),(1.2,'encoge_')],b='caja',caja=1)
    else: c.pl(0,17.5,4.5,7.4,.1,44); c.maq(mira=(0,-1),foco='#ff9a6a',girar=1.5*math.sin(c.u*30))
EX['encoge_']=E(ci=.040,ce=.0,cd=.03,ex=1.02,ey=1.04,ls=.36,la=-.4,pu=1.05,mw=.080,mh=.0,mc=.55,ma=.02)
RING=[(-1,-1),(-1,0),(0,0),(1,0),(1,-1),(1,-2),(0,-2),(-1,-2),(-2,-1),(2,-1),(-2,0),(2,0),(-2,-2),(2,-2)]
@s_(F,'D10')
def _(c): L=[(i,j,.15+.13*k,[0,1,3,5,None,6,None,8,9,2,10,11,None,None][k]) for k,(i,j) in enumerate(RING)]; r=c.caen(L,'susto'); c.cam((0,-7.4,3.6),(0,-1.9,.9),(0,-8.2,4.8),(0,-1.9,.7),lens=44); c.m('mateo',0,-2,e=[(0,'panico'),(2.2,'reojo'),(c.l(0,.6),'encoge_')],b=[(0,'abraza'),(c.l(0,.6),'caja')],caja=1); return r
@s_(F,'D11')
def _(c):
    c.pl(0,-2,1.15,2.3,.12)
    def silla(): d=Dib(.03); [d.f(box(k*.24-.03,0,k*.24+.03,.46),'#8a5a34') for k in(-1,1)]; d.f(box(-.32,.44,.32,.53),'#e0463c',som='#a52c2a'); d.f(box(-.30,.53,.30,1.12),'#e0463c',som='#a52c2a',d=.05); return d
    c.d(silla,-.25,-1.7,0,key='silla',som=1); s=.5*math.sin(c.u*11); q=c.s(.1,.4)
    c.m('mateo',-.25,-2,.27*q,e=[(0,'susto'),(.6,'duda'),(c.l(0,.6),'reojo')],b='caja',caja=1,som=1,sent=c.u>.2); 
    def ab(d,br,hc): m=br[0][1]; [d.f(A.rotate(blob([(m[0]-.02,m[1]),(m[0]-.09,m[1]+.26),(m[0],m[1]+.34),(m[0]+.09,m[1]+.26),(m[0]+.02,m[1])],5),a_,origin=m),c_,.010) for a_,c_ in((30,'#ff5a7a'),(10,'#ffc93c'),(-10,'#39b6e8'),(-30,'#7bd34f'))]
    c.m('burrito',.90,-1.95,ph=2,b=('senala','lados'),extra=ab,girar=3*math.sin(c.u*11))
@s_(F,'D12')
def _(c):
    c.pl(.16,-2,1.35,1.72,.16); c.m('mateo',-.47,-2,e=[(0,'duda'),(c.l(),'reojo')],b='abraza' if c.u>1.2 else 'caja',caja=1,mir=(1.2,0) if c.u<c.l() else None); q=c.s(.2,.7); z=c.u
    def ex(d,br,hc): v=max(0,z-1.); v and d.f(blob([(.09,1.50-.25*min(1,v)),(.115,1.45-.25*min(1,v)),(.09,1.42-.25*min(1,v)),(.065,1.45-.25*min(1,v))]),'#8fd6ff',.012)
    c.m('estrella',.74,-1.9,.015*math.sin(z*7),ph=0,b='pecho',extra=ex,girar=8*q)
# ============================== 5. las gradas
def gradas(c,y=1.0):
    def h():
        d=Dib(.03); [d.f(box(-4,.45*k,4,.45*k+.45),['#c5472f','#fff1d6','#c5472f'][k],som=['#8f2a22','#d8bd8c','#8f2a22'][k],d=.03) for k in(2,1,0)]; return d
    def f(): d=Dib(.03); d.f(box(-4,0,4,.60),'#c5472f',som='#8f2a22',d=.03); return d
    c.d(h,0,y,0,key='gradas',som=0); c.d(f,0,.5,0,key='gradas2',som=0)
def par(c,em,et,cj=1,bm='caja',bt='lados',**o):
    gradas(c); c.m('mateo',.62,.7,.10,e=em,b=bm,caja=cj,mir=o.get('mm'),caja_y=o.get('cy')); c.m('tencha',-.62,.7,.22,e=et,b=bt,mir=o.get('mt'),pollo=o.get('pollo',False))
@s_(F,'E01')
def _(c): c.pl(0,.7,1.15,2.7,.14,dz=.2); par(c,[(0,'calma'),(c.l(0,.6),'pena')],[(0,'calma'),(c.l(0,.6),'pena')],mm=(-1.,-.4)); [c.m('rel%d'%k,x,2.4,.9,'pena','lados',num=k*5+3,key=('e1',k),som=0,lejos=True) for k,x in((1,-2.6),(4,2.4),(6,-1.7),(9,3.3))]
@s_(Z,'E02')
def _(c):
    x=120; c.pl(x,.6,1.35,2.9,.12,dz=.2); q=(c.u*1.8)%1; d=Dib(.012); d.f(blob([(0,.10),(.035,.02),(0,-.03),(-.035,.02)]),'#8fd6ff'); z=3.4-1.35*q*q*1.0; c.d(d,x-.1,.35,z); q<.25 and c.d(lineas(5,.06,.18,'#cfeaff',a0=20,a1=160),x-.1,.34,2.10)
    def cam_(): 
        d=Dib(.03); d.f(blob([(-1.3,0),(-1.25,.34),(-.4,.44),(.5,.40),(1.3,.28),(1.35,0)]),'#d93a86',som='#a02063',d=.05); [d.f(elip(-1.0+.4*i,.18,.05,.05),'#ffb03a',0) for i in range(6)]; return d
    c.m('tencha',x-.1,.75,.42,e={**EX['alivio'],'bl':1.} if not c.ha('Tencha') else {**EX['alivio'],'bl':1.},b=('lados','cuelga'),som=0,extra=lambda d,br,hc:None); c.d(cam_,x+.05,.45,.66,key='cobija',som=0)
    def pa_(): d=Dib(.022); d.l([(0,0),(0,.62)],.013,'#5b3a24'); d.f(blob([(-.72,.42),(-.5,.75),(0,.95),(.5,.75),(.72,.42),(.36,.50),(0,.42),(-.36,.50)],6),'#f6c33c',som='#c98f22',d=.05); [d.l([(k*.24,.46),(k*.17,.72),(0,.94)],.007,'#a87418') for k in(-1,1)]; d.f(box(-.09,.56,.07,.70),'#4f86c9',.008); return d
    c.d(pa_,x-.05,.5,1.32,.95,key='para',som=0)
@s_(F,'E03')
def _(c): c.pl(-.3,.7,1.15,1.9,.14); par(c,'calma',[(0,'duda'),(.5,'sonrie')],mm=(-1.1,-.3),mt=(1.3,-.2))
@s_(F,'E04')
def _(c): c.pl(.62,.7,1.35,1.6,.14); gradas(c); c.m('mateo',.62,.7,.10,e=[(0,'decidido'),(c.l(0,.6),'galan')],b=('caja','saluda'),caja=1,caja_y=(-.08,1.0),extra=lambda d,br,hc:(d.mete(A_mueve(papelito(w=.12,h=.17),br[1][1][0],br[1][1][1]+.17)),mano(d,br[1][1],90,True,0)))
@s_(F,'E05')
def _(c): c.pl(-.1,.7,1.05,1.7,.1); gradas(c); c.m('mateo',.62,.7,.10,e='duda',b='lados',mir=(-1.2,-.6)); c.m('tencha',-.45,.7,.22,e=[(0,'asombro'),(c.l(),'duda')],b='sacu',mir=(0,-1.2) if c.u<c.l() else None); c.d(lambda:pizza2(1.,1,1.),-.45,.48,.70,.95,key='pzo',som=0)
@s_(F,'E06')
def _(c): c.pl(.62,.7,1.42,1.3,.18); gradas(c); c.m('mateo',.62,.7,.10,e=[(0,'asombro'),(c.l()-.05,'furia'),(c.l(0,.8),'harto')],b=[(0,'pecho'),(c.l(0,.5),'frente')])
@s_(F,'E07')
def _(c): c.pl(0,.7,1.15,2.1,.12); reb=lambda d,br,hc:d.f(Polygon([(br[1][1][0]-.10,br[1][1][1]+.02),(br[1][1][0]+.10,br[1][1][1]+.02),(br[1][1][0],br[1][1][1]+.17)]).buffer(.012),'#ffd45c',som='#e79f1e',d=.012); gradas(c); c.m('mateo',.62,.7,.10,e=[(0,'sonrie'),(c.l(0,.5),'encoge_')],b=('lados','mira'),extra=reb); c.m('tencha',-.62,.7,.22,e=[(0,'feliz'),(.8,'alivio')],b=('lados','mira'),extra=reb,pollo=True); zz(c,-.62-.50,.6,1.12,-1)
@s_(F,'E08')
def _(c):
    x,y=PALO
    if c.u<c.l(1)-.15: c.cam((x-1.5,y-8,1.3),(x-.4,y,2.2),(x-1.0,y-7.0,1.6),(x+.1,y,7.3),lens=32)
    else: c.pl(-.2,.7,1.2,1.9,.12); par(c,[(0,'asombro')],[(0,'serio'),(c.l(1,.5),'susto')],bt=('lados','piensa'),pollo=True,mm=(-1,0))
@s_(F,'E09')
def _(c):
    x,y=PALO
    if c.u<.8: c.cam((x-.3,y-4.4,8.2),(x+.3,y,8.7),(x-.1,y-3.6,8.4),(x+.4,y,8.7),lens=46); telarana(c,x+.72,y-.75,8.9)
    else: c.pl(.4,.7,1.3,1.8,.15); par(c,[(0,'duda'),(c.l(0,.3),'reojo'),(c.l(0,.7),'asombro')],'serio',pollo=True,bt=('lados','senala'))
def telarana(c,x,y,z):
    def h():
        d=Dib(); R_=.62
        for a in range(0,360,45): d.l([(0,0),(R_*math.cos(rad(a)),R_*math.sin(rad(a)))],.007,'#fffdf6')
        for r in(.18,.34,.50): d.f(LineString([(r*(1 if k%2==0 else .84)*math.cos(rad(22.5*k)),r*(1 if k%2==0 else .84)*math.sin(rad(22.5*k))) for k in range(17)]).buffer(.006),'#fffdf6',0)
        return d
    c.d(h,x-.25,y,z+.15,key='tela',som=0)
@s_(F,'E10')
def _(c):
    if c.u<.75: c.pl(0,.7,1.25,1.7,.05); par(c,'reojo','reojo',mm=(-1.3,0),mt=(1.3,0),pollo=True)
    else: c.pl(0,17.5,4.6,7.6,.18,44); c.maq(mira=(0,-1))
# ============================== 6. teléfono descompuesto
FT=[('rel7',3),('rel1',30),('rel6',88),('rel10',18)]
def filas_t(c,act=None,ea='asombro'):
    P=[-2.9,-2.15,-1.4,-.65]
    for k,(n,nu) in enumerate(FT): on=act==k; c.m(n,P[k],-2,.02*(on),e=ea if on else 'serio',b=('lados','boca') if on else 'lados',num=nu,girar=-5 if on else 0,mir=(1.2,0) if act is not None and act>=k else None)
    [c.m('rel%d'%(k%12),-3.6+.95*k,1.2,0,'duda','lados',num=k+40,key=('ft',k),lejos=True) for k in range(9)]
@s_(F,'T01')
def _(c): c.cam((-3.6,-7.4,1.6),(-2.4,-2,1.1),(1.2,-7.0,1.6),(.9,-2,1.15),lens=46); filas_t(c); c.m('tencha',.15,-2,e='sonrie',pollo=True); c.m('mateo',1.0,-2,e='duda',b='caja',caja=1); c.m('rolo',2.1,.9,e='creido',b='jarra')
@s_(F,'T02')
def _(c): q=c.s(.0,.6); c.pl(-.3,16.6,2.6,5.6,.06,44); c.maq(mira=(-.4,-1)); pq=lambda d,br,hc:(d.mete(A_mueve(papelito(w=.13,h=.10),br[1][1][0]+.02,br[1][1][1]+.10)),); c.m('burrito',-1.4,15.4,ph=2,b=('lados','saluda'),extra=pq,esc=1.15)
@s_(F,'T03')
def _(c):
    u=c.u; q=c.s(.55,1.0); c.pl(-3.0,-2,1.25,2.3,.14); c.m('burrito',-3.75+.12*q,-2.05,0,ph=2,b=[(0,('lados','frente')),(.45,('lados','lados')),(.9,('lados','boca'))],girar=-10*q); c.m('rel7',-2.75,-2,e=[(0,'calma'),(.95,'duda'),(1.4,'asombro')],num=3,mir=(-1.2,0)); c.m('rel1',-1.95,-2,e='serio',num=30)
    if u>.35: v=u-.35; c.d(lambda:papelito(w=.13,h=.10),-3.3+.1*math.sin(v*6),-2.1,max(.05,1.0-1.1*v),key='pq',girar=200*v if v<.85 else 0,som=0)
@s_(F,'T04')
def _(c): k=min(3,int(max(0,c.u-.1)/(c.D-.1)*4)); c.cam((-2.8,-5.0,1.45),(-2.7,-2,1.3),(-.9,-5.0,1.45),(-.7,-2,1.3),lens=50); filas_t(c,k,['duda','asombro','reojo','asombro'][k])
@s_(F,'T05')
def _(c): c.pl(.55,-2,1.2,1.8,.12); c.m('rel10',-.65,-2,e='encoge_',num=18); c.m('tencha',.15,-2,e=[(0,'duda'),(.75,'encoge_')],b=[(0,'lados'),(.4,('lados','boca')),(c.l(),('lados','frente'))],pollo=True,girar=-5*c.s(.4,.7)*(1-c.s(.9,1.1))); c.m('mateo',1.12,-2,e=[(0,'calma'),(.7,'duda'),(1.2,'asombro')],b='caja',caja=1,mir=(-1.2,-.4))
@s_(F,'T06')
def _(c): c.w.luz(.5,1.); c.foco(0,-2,f=1.2); c.pl(0,-2,1.45,1.8,.30); c.gente([6,7],'susto',y0=.8,hueco=.9,mir=(0,0)); c.m('mateo',0,-2,e=[(0,'reojo'),(.8,'helado'),(c.l(),'encoge_')],b='caja',caja=1,mir=(1.2*math.sin(c.u*4),0) if c.u<.8 else None)
@s_(F,'T07')
def _(c):
    if c.u<.85: c.pl(-2.2,1,1.4,1.5,.1); c.m('burrito',-2.2,1,ph=2,b=[(0,'lados'),(.15,'tapa')],girar=4*math.sin(c.u*8))
    else: c.pl(0,17.5,4.6,7.4,.12,44); c.maq(mira=(0,-1),foco='#ff9a6a')
@s_(F,'T08')
def _(c):
    L=[(-4,-1,.15,9),(-3,-1,.34,7),(-2,-1,.53,1),(-1,-1,.72,6),(1,-1,.95,None)]; r=c.caen(L,'susto'); u=c.u; c.pl(-1.2,-2,1.2,5.2,.12,40,dz=.7,mx=1.6); c.maq(); q=c.s(.80,1.35); x=2-1.5*0; tx=2.0+1.2*q; tz=.0+1.25*q+1.1*math.sin(math.pi*q); c.m('rolo',3.2,.4,e=[(0,'creido'),(1.3,'asombro')],b='jarra'); c.m('tencha',tx,-2+2.3*q,tz,e=[(0,'susto'),(1.35,'feliz')],b=[(0,'lados'),(.8,UP)],pollo=True,som=1 if q<.05 else 0); c.m('mateo',0,-2,e=[(0,'susto'),(1.5,'encoge_')],b='caja',caja=1); return r
@s_(F,'T09')
def _(c):
    r={(i,-1):1 for i in(-4,-3,-2,-1,1)}
    if c.u<c.l(1)-.1: c.w.luz(.6,1.); c.foco(0,-2); c.pl(0,-2,1.2,2.5,.06,dz=.2); c.m('mateo',0,-2,e='harto',b='caja',caja=1); return r
    if c.u<c.l(2)-.15: c.foco(0,-2,f=.8); c.pl(0,-2,1.45,1.2,.1); c.m('mateo',0,-2,e='creido',b='caja',caja=1); return r
    c.pl(0,17.5,4.6,7.2,.12,44); c.maq(mira=(0,-1),foco='#ff8a5a',girar=2*math.sin(c.u*34)); return r
@s_(F,'T10')
def _(c):
    u=c.u
    if u<1.7: x,y=-6.0,24.; c.pl(x+.0,y,1.5,2.9,.1); c.m('burrito',x+.7,y,ph=2,b=[(0,('senala','lados')),(.55,('lados','abajo')),(1.1,('senala','lados'))],girar=4*math.sin(u*9))
    else: c.pl(0,-2,1.4,1.5,.12); c.gente([4,6],'duda',y0=1,hueco=.9); c.m('mateo',0,-2,e=[(0,'sonrie'),(c.l(0,.6),'duda')],b=('caja','saluda') if u<3 else 'caja',caja=1,caja_y=(-.08,1.) if u<3 else None)
# ============================== 7. la piñata
def pin(c,x=0,y=-.2,z=5.4,palo=0,ang=0,g=0): c.d(lambda:pinata(c.t,palo,ang),x,y,z,1.25,girar=g,key=('pin',palo>0,round(ang/6)),som=0)
@s_(F,'F01')
def _(c): q=sal(min(1,c.u/.8)); c.pl(0,-.2,2.6,5.8,.1,40,dz=-.6); pin(c,z=9.5-4.0*q,g=5*math.sin(c.u*3)*(1-.5*c.k)); [c.m('rel%d'%(k*2+1),x,.8,0,'asombro','lados',num=k+50,key=('f1',k),lejos=True) for k,x in enumerate((-3.2,-2.3,2.3,3.2))]; c.m('mateo',-1.6,-2.6,e='asombro',b='caja',caja=1,mir=(.8,1.3)); c.m('tencha',1.75,-2.6,e='asombro',mir=(-.8,1.2),pollo=True)
@s_(F,'F02')
def _(c): c.pl(.7,-.2,3.4,4.6,.12,44); pin(c,z=5.5,palo=1 if c.u>.2 else 0,ang=-50+75*c.s(.25,.8)+10*math.sin(c.u*4),g=3*math.sin(c.u*3))
@s_(F,'F03')
def _(c):
    q=c.u*1.05%1; c.pl(0,-2,1.35,3.0,.05); [c.m('rel%d'%n,x,-1.2,0,'susto','frente',num=n+20,ven=True,key=('f3',n)) for n,x in((1,-2.0),(3,-1.25),(9,1.3),(11,2.05))]; c.m('tencha',.65,-1.9,e='serio',ven=True,b='frente',pollo=True); c.m('mateo',-.4,-2,e=[(0,'susto'),(c.l(),'encoge_')],b='caja',caja=1,ven=True); d=Dib(.03); d.f(LineString([(-1.4,0),(1.4,.12)]).buffer(.085),'#a86b38',som='#7a4a22',d=.03); c.d(d,-4.5+9*q,-2.6,2.05,som=0); [c.d(lambda:raya_v(),-4.5+9*q-1.9,-2.58,1.95+.14*i,key='ry',som=0) for i in range(3)]
def raya_v(): d=Dib(); d.f(LineString([(-.9,0),(.5,0)]).buffer(.018),'#fff6ea',.0); return d
@s_(F,'F04')
def _(c):
    c.pl(0,-.2,1.9,6.2,.05,40,dz=.8); hits=[(.25,-1,0,-3,-1),(1.30,1,1,3,-1),(2.35,-1,3,-2,-2),(2.6,1,9,2,-2),(2.85,0,8,0,-2),(3.05,-1,5,-4,-1),(3.25,1,6,4,-1)]; ap={}; A_=0
    for k,(ti,s,r,i,j) in enumerate(hits):
        v=c.u-ti-c.l()+.25; x0,y0=-1.8+.6*k,-1.0; T_=.62
        if v<0: c.m('rel%d'%r,x0,y0,0,'susto','frente',num=[12,30,45,71,94,63,88][k],ven=True,key=('f4',k)); continue
        q=min(1,v/T_); X=x0+(2*i-x0)*q; Y=y0+(2*j-y0)*q; z=2.6*math.sin(math.pi*q)*(1-q*.2) if q<1 else -7*(v-T_)**2-2*(v-T_); ap[(i,j)]=c.s(ti+c.l()-.25+.35,ti+c.l()-.25+.5)
        if z>-3: c.gm('rel%d'%r,X,Y,z,720*q*(1 if s<=0 else -1),e='panico',b=UP,num=[12,30,45,71,94,63,88][k],key=('f4b',k),som=0)
        if v<.16: A_=1
    pin(c,z=5.2,palo=1,ang=40*math.sin(c.u*7),g=8*math.sin(c.u*7)); return ap
@s_(F,'F05')
def _(c): q=(c.u*1.25)%1; c.pl(0,-2,1.05,2.0,.1); c.m('tencha',0,-2,e=[(0,'calma'),(c.l()-.05,'galan')],b='jarra',ven=c.u<c.l(),pollo=True); d=Dib(.03); d.f(LineString([(-1.2,0),(1.2,.05)]).buffer(.085),'#a86b38',som='#7a4a22',d=.03); c.d(d,-3.2+6.4*q,-2.2,1.66,som=0); [c.m('rel%d'%n,x,.6,0,'panico',UP,num=n+9,key=('f5',n),lejos=True) for n,x in((1,-1.6),(6,1.6))]
@s_(F,'F06')
def _(c): q=c.s(.75,.95); c.pl(0,-2,1.35,2.7,.08); X=-.75+1.5*q; c.m('rolo',X+.42*(1-2*q)*-1,-1.6,0,e='panico',b=('jarra','senala')); c.m('rel3',-.75,-2,e=[(0,'susto'),(.9,'duda')],num=40,b='lados',ven=c.u<.6); c.m('rel11',.85,-2,e=[(0,'duda'),(.95,'panico')],num=45,b='lados')
@s_(F,'F07')
def _(c):
    u=c.u; d=Dib(.03); d.f(LineString([(-1.4,0),(1.4,.05)]).buffer(.085),'#a86b38',som='#7a4a22',d=.03); v=u-.35
    if v<0: c.pl(0,-2,1.3,2.6,.05); c.m('mateo',0,-2,e='susto',b='caja',caja=1,ven=True); c.d(d,-4.0+4.0*min(1,u/.35)-1.0,-2.3,1.55,som=0)
    else:
        q=min(1,v/.75); c.pl(.9*q,-2,1.15,2.6,.05); z=.9*math.sin(math.pi*q); se=q>=1; c.gm('mateo',.9*q,-2,z if not se else 0,-720*q,e=[(0,'grito'),(1.15,'mareo_'),(c.l(0,.5),'harto')],b='abraza',caja=1,ven=u<1.12,som=.8,sent=se); se and c.d(estr(c),.9,-2.1,1.48); v<.18 and c.d(lineas(10,.25,.6),-.2,-2.3,1.55)
    return {}
EX['mareo_']=E(ci=.030,ce=.0,cd=.04,ex=1.1,ey=1.1,ls=.2,pu=.5,mx=1.0,my=.8,mw=.07,mh=.03,mc=-.4,on=.8)
def estr(c):
    d=Dib(.012)
    for j in range(4): a=c.t*4+j*math.pi/2; X,Y=.36*math.cos(a),.09*math.sin(a); d.f(Polygon([(X+(.075 if i%2==0 else .032)*math.cos(rad(90+36*i)),Y+(.075 if i%2==0 else .032)*math.sin(rad(90+36*i))) for i in range(10)]),'#ffd23f')
    return d
TODO=[(i,j) for i in range(-4,5) for j in range(-3,4) if (i,j) not in((0,-1),(-2,0),(2,0))]
@s_(F,'F08')
def _(c): r={q:1 for q in RING[:10] if q!=(0,-1)}; c.w.luz(.6,1.); c.foco(0,-2,f=1.1); c.pl(0,-2,1.05,3.6,.15,40,dz=.6); c.maq(); c.m('mateo',0,-2,e=[(0,'mareo_'),(.6,'harto')],b='caja',caja=1,ven=False); return r
@s_(F,'F09')
def _(c): r={q:1 for q in RING[:10]}; c.foco(0,-2,f=.8); c.pl(0,-2,1.42,1.35,.12); c.m('mateo',0,-2,e='harto',b='caja',caja=1,habla=c.u<c.l(1,.45) or None and False or c.ha('Mateo') or c.ha('Máquina')); return r
@s_(F,'F10')
def _(c): c.cam((0,-9.0,4.2),(0,-1,.7),(0,-11.0,6.6),(0,0,.4),lens=36); c.maq(); c.m('mateo',0,-2,e='asombro',b='caja',caja=1); c.m('tencha',-4,0,e='susto',pollo=True); c.m('rolo',4,0,e='creido',b='jarra'); return {q:1 for q in TODO}
# ============================== 8. el saludo
H8={q:1 for q in TODO}
@s_(F,'G01')
def _(c): c.pl(0,-2,1.45,1.35,.15,r0=2,r1=-2); c.m('mateo',0,-2,e=[(0,'duda'),(.3,'creido')],b=('caja','piensa') if c.u<.3 else [(0,('caja','piensa')),(.35,('caja','saluda'))],caja=1,caja_y=(-.08,1.0)); return H8
@s_(F,'G02')
def _(c): b=c.u*2.3; s=math.sin(b*math.pi); c.pl(0,-2,1.1,2.9,.08,44,dz=.3); c.m('mateo',.35*s,-2,.14*abs(math.sin(b*math.pi*2)),e=[(0,'creido'),(c.l(),'feliz')],b=(UP,'jarra') if int(b)%2 else ('jarra',UP),girar=-9*s); c.d(lambda:pizza2(),.0,-1.3,.05,key='pzs'); c.m('tencha',-4,0,e='pena',pollo=True); return H8
@s_(F,'G03')
def _(c): c.pl(-4,0,1.05,1.7,.1); s=math.sin(c.u*11); c.m('tencha',-4,0,e=[(0,'susto'),(c.l(0,.5),'pena')],b=[(0,'frente'),(.8,('lados','piensa')),(1.3,'frente')],pollo=True,girar=3*s); return H8
@s_(F,'G04')
def _(c):
    if c.u<.55: c.pl(0,17.5,6.3,2.6,.25,44); c.maq()
    else: w=math.sin(c.u*13); c.pl(0,-2,1.4,1.8,.1,dz=.35); c.m('mateo',0,-2,e=[(0,'sonrie'),(.6,'feliz')],b=UP,girar=3*w,mir=(0,.8)); return H8
    return H8
@s_(F,'G05')
def _(c):
    i=0 if c.u<c.l()+.05 else 1 if c.u<c.l(0,.62) else 2; P=[(-4,0),(4,0),(0,-2)][i]; c.w.luz(.45,.45); c.w.luz(.45,.75); c.foco(*P,f=1.3); c.pl(P[0],P[1],1.2,2.6,0.05,dz=.3); 
    [c.m('tencha',-4,0,e='susto',pollo=True),c.m('rolo',4,0,e='susto',b='jarra'),c.m('mateo',0,-2,e='sonrie',b=UP)][0]; return H8
@s_(F,'G06')
def _(c):
    if c.u<c.l(0,.35): c.w.luz(.45,1.); c.foco(0,-2,f=1.4,col='#ff4a3a' if c.u>.5 else '#fff0b0'); c.pl(0,-2,1.2,2.4,.1,dz=.3); c.m('mateo',0,-2,e=[(0,'sonrie'),(.5,'susto')],b=UP)
    else: c.pl(0,17.5,4.6,7.2,.2,44); c.maq(mira=(0,-1),foco='#ff5a4a')
    return H8
@s_(F,'G07')
def _(c): c.w.luz(.5,1.); c.foco(0,-2,f=1.2,col='#ff4a3a'); c.pl(0,-2,1.45,1.4,.15); c.m('mateo',0,-2,e=[(0,'susto'),(.3,'helado'),(c.l()-.05,'panico')],b=[(0,UP),(.3,'lados'),(c.l(0,.4),'pecho')]); return H8
@s_(F,'G08')
def _(c):
    if c.u<c.l(0,.55): c.pl(0,17.5,4.6,7.4,.1,44); c.maq(mira=(1.2*math.sin(c.u*6),-.8),foco='#ff5a4a',parp=1. if int(c.u*8)%4==0 else 0)
    else: q=c.s(c.l(0,.65),c.fin()+.1); c.w.luz(.5,1.); c.foco(-4*(q>.5),-2+2*(q>.5),f=1.2*max(0,min(1,abs(2*q-1)*2.2-.5)),col='#ff4a3a'); c.pl(-2,-1,1.2,4.2,.05,44,dz=.5); c.m('mateo',0,-2,e='asombro',b='pecho',mir=(-1.2*q,0)); c.m('tencha',-4,0,e='susto',pollo=True)
    return H8
@s_(F,'G09')
def _(c): c.w.luz(.45,1.); c.foco(-4,0,f=1.3,col='#ff4a3a'); c.pl(-4,0,1.1,1.9,.2,dz=.2); c.m('tencha',-4,0,e=[(0,'susto'),(c.l(0,.6),'pena')],pollo=True); return H8
@s_(F,'G10')
def _(c): c.w.luz(.6,1.); c.foco(-4,0,f=1.1,col='#ff4a3a'); c.pl(-3.7,-.1,1.1,2.0,.12); q=c.s(0,.35); c.m('mateo',-3.2+1.2*(1-q),-.12,e='pena',b=[(0,'lados'),(.4,('mira','lados'))],mir=(-1.2,-.5)); c.m('tencha',-4.05,0,e=[(0,'pena'),(c.l(0,.5),'alivio')],b=('lados','senala')); c.d(gotera(c.t),-3.62,-.2,1.02,.62,som=0); r=dict(H8); r[(-1,0)]=0; return r
@s_(F,'G11')
def _(c):
    u=c.u; f=max(0,u-.28); z=-5.5*f*f; r=dict(H8); r[(-1,0)]=0; r[(-2,0)]=c.s(.15,.3)*(1-c.s(1.35,1.5)); c.pl(-3.2,-.2,1.0,3.0,.1,44,dz=.7)
    if z>-3: c.m('tencha',-4,.12,z,e='susto',b=[(0,'lados'),(.2,UP)],num=7 if u<.38 else 0,som=0 if u>.2 else 1)
    q=c.s(.15,.5); c.m('mateo',-2.7-.15*q,-.35,0,e=[(0,'panico'),(.9,'grito'),(1.6,'panico')],b=[(0,'lados'),(.2,('senala','abraza'))],girar=11*q*(1-.5*c.s(1.5,1.9)),extra=(lambda d,br,hc:(d.mete(mueve(boleto(7,0,0),*(br[0][1])))) if u>.38 else None),go=True); return r
@s_(F,'G12')
def _(c): r=dict(H8); r[(-1,0)]=0; c.w.luz(.55,1.); c.pl(-2.8,-.3,1.25,2.2,-.25); c.m('mateo',-2.8,-.3,e=[(0,'helado2_'),(.8,'pena')],b=('baja','lados'),mir=(-.4,-1.2),extra=lambda d,br,hc:(d.mete(mueve(boleto(7,0,0,0,1.2),br[0][1][0],br[0][1][1]+.05)),mano(d,br[0][1],90,True,0)),hund=.3); return r
EX['helado2_']=E(ci=.055,ce=-.008,ex=1.12,ey=1.35,pu=.5,mw=.05,mh=0.,mc=-.8)
@s_(F,'G13')
def _(c): r=dict(H8); r[(-1,0)]=0; c.pl(-4,-.1,1.25,2.2,.12); u=c.u; c.m('mateo',-4,0,.10*abs(math.sin(u*8))*(u>.9),e=[(0,'decidido'),(.85,'furia')],b=[(0,('lados','pecho')),(.85,'frente'),(c.l(0,.6),'pecho')],extra=lambda d,br,hc:d.mete(boleto(7,0,1.06,-6,1.1)) if u>.25 else None); return r
@s_(F,'G14')
def _(c): c.pl(0,17.5,4.6,7.6,.1,44); c.maq(mira=(-.8,-1),parp=.5); return H8
@s_(F,'G15')
def _(c): r=dict(H8); r[(-1,0)]=0; u=c.u; z=.55*abs(math.sin(math.pi*u*1.6)) if u<1.9 else 0; c.pl(-4,-.1,1.15,2.8,.12,dz=.3); c.m('mateo',-4,0,z,e=[(0,'esfuerzo'),(1.9,'pena')],b=[(0,'jarra'),(1.95,('lados','pecho'))],extra=lambda d,br,hc:d.mete(boleto(7,0,1.06,-6,1.1))); (z<.08 and u<1.9) and c.d(lineas(6,.35,.6,a0=0,a1=180),-4,-.2,.02); return r
# ============================== 9. la trampa de la Máquina
@s_(F,'H01')
def _(c): c.pl(4,0,1.5,2.8,.14,dz=-.2); c.m('rolo',4,0,.10*abs(math.sin(c.u*7)),e='feliz',b=UP); return H8
@s_(F,'H02')
def _(c): x,y=PALO; c.w.luz(.55,1.); c.foco(x,y,ALTO-1,1.0,f=1.2,desde=(x-4,y-7,3)); c.cam((x-2.5,y-10,1.4),(x-.3,y,2.8),(x-2.2,y-9.4,2.2),(x-.1,y,6.2),lens=32); return H8
def palo_m(c,n,z,e,**o): x,y=PALO; c.m(n,x-.0,y-1.02,z,e=e,som=1 if z<.1 else 0,**o)
@s_(F,'H03')
def _(c): x,y=PALO; q=(c.u%.72)/.72; z=1.5*(sal(q/.45) if q<.45 else 1-((q-.45)/.55)**2); c.pl(x,y-1.02,1.7,3.9,.05,44); palo_m(c,'rolo',max(0,z),'esfuerzo' if q<.45 else 'panico',b='cuelga'); return H8
@s_(F,'H04')
def _(c):
    x,y=PALO
    if c.u<1.1: c.cam((x-.6,y-4.2,2.4),(x-.2,y-.7,.15),(x-.2,y-3.4,2.2),(x,y-.7,.15),lens=44); marcas(c)
    else: c.pl(x-2.4,y-2,1.4,1.4,.15); c.m('mateo',x-2.4,y-2,e=[(0,'duda'),(c.l(0,.5),'asombro')],b=('caja','piensa'),caja=1,caja_y=(-.08,1.)); 
    return H8
def marcas(c):
    x,y=PALO; me=[obj('Mk',[(0,0,0),(.05,0,0),(.05,-.55,0),(0,-.55,0)],[(0,1,2,3)],mat('MarcaM','#5a2a1c',amb=.1),loc=(x+math.cos(a)*.75,y+math.sin(a)*.75,.014+.0003*k),rot=(0,0,a+math.pi/2+.2*math.sin(k*7))) for k,a in enumerate(np.linspace(-math.pi*.98,-.02,38))] if not hasattr(c.w,'marc') else None
    if me: c.w.marc=me
@s_(F,'H05')
def _(c): x,y=PALO; c.cam((x-1.5,y-17,2.0),(x-.6,y,5.0),(x-1.5,y-19,2.6),(x-.6,y,5.0),lens=52); palo_m(c,'rolo',.25+.06*math.sin(c.u*9),'esfuerzo',b='cuelga'); return H8
@s_(F,'H06')
def _(c):
    x,y=2*2,0
    if c.u<c.l(1)-.15: c.pl(4,0,1.35,2.2,.12); man=lambda d,br,hc:[d.f(blob([(a,b),(a+.05,b-.02),(a+.04,b-.13-.05*(k%2)),(a+.0,b-.10)]),'#f7d77a',som='#d9a83a') for k,(a,b) in enumerate(((-.18,1.98),(.10,1.90),(-.24,1.30),(.20,1.22),(0,.98),(-.12,.80)))]; c.m('rolo',4,0,0,e=[(0,'pena'),(c.l(0)-.1,'furia')],b='frente',extra=man)
    else: c.pl(0,17.5,4.6,7.4,.1,44); c.maq(mira=(.8,-1),foco='#ff8a5a')
    return H8
@s_(F,'H07')
def _(c):
    r=dict(H8)
    if c.u<.75: f=max(0,c.u-.22); r[(2,0)]=c.s(.05,.2); c.pl(4,0,1.2,3.4,.05,44,dz=.6); z=-5.5*f*f; z>-3 and c.m('rolo',4,.1,z,e='panico',b=UP,som=0)
    else: c.pl(0,17.5,4.4,8.4,.12,44); c.maq(mira=(0,-.4),girar=2.5*math.sin(c.u*9)); r[(2,0)]=1
    return r
def rel_c(c,m,x,y,z,esc=1.,s=None): c.d(lambda:reloj(m,s),x,y,z,esc,som=0)
@s_(F,'H08')
def _(c):
    if c.u<1.35: c.pl(-4.4,16.5,6.4,3.4,.2,44); rel_c(c,10,-4.4,16.4,6.4,1.2,c.u*1.); c.maq()
    else: c.w.luz(.7,1.); c.pl(-2.8,-.3,1.35,1.6,.12); c.m('mateo',-2.8,-.3,e=[(0,'susto'),(c.l(0,.5),'pena')],b='caja',caja=1); r=dict(H8); r[(-1,0)]=0; return r
    return H8
@s_(F,'H09')
def _(c):
    u=c.u; r=dict(H8); r[(-1,0)]=0; x,y=PTA
    if u<.9: c.pl(x+.9,24,1.5,2.7,.1); c.m('burrito',x+.9,24,ph=2,b=[(0,('senala','lados')),(.4,('lados','abajo')),(.75,('senala','lados'))],girar=5*math.sin(u*11)); return r
    p=c.l(0,.62)
    if u<p: c.pl(-2.8,-.3,1.45,1.5,.35); c.m('mateo',-2.8,-.3,e=[(0,'duda'),(2.0,'reojo'),(p-.6,'asombro')],b=('caja','piensa'),caja=1,caja_y=(-.08,1.0),girar=2*math.sin(u*5)); return r
    if u<p+1.0 and u>p+.35: c.pl(x,y,2.95,1.5,.12); return r
    c.pl(-2.8,-.3,1.45,1.25,.1,r0=-3); c.m('mateo',-2.8,-.3,e='feliz' if u>p+.9 else 'asombro',b=('caja','saluda'),caja=1,caja_y=(-.08,1.0)); return r
import tomas_l2
