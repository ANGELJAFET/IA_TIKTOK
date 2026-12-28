from tomas_l import *
from tomas_l import _ as __
# ============================== 10. abajo de la carpa
def cocineros(c,F=(5,7,8),e=('harto','calma','pena'),y0=2.2,sx=1.35,hueco=0,b='plato',pl=True,num=True,x0=0,**o): c.gente(list(F),list(e) if not isinstance(e,str) else e,b,y0=y0,sy=1.5,sx=sx,hueco=hueco,dl=True,pl=pl,num=num,x0=x0,**o)
def gos(c): return dict(go=True)
@s_(K,'I01')
def _(c): c.w.luz(.22,.6); q=min(1,c.u/(c.D*.92)); X=-10.3+3.6*q; paso=(q*10)%1; kk=(X+10.6)/.42+.5; k0=math.floor(kk); f_=min(1,(kk-k0)/.45); z=3.79-.33*k0+.33*(1-f_*f_*(3-2*f_))+.10*math.sin(math.pi*f_); c.cam((-9.2,-8.0,3.4),(-9.6,-2.2,3.9),(-7.2,-8.0,2.0),(-7.4,-2.2,2.0),lens=44); c.m('mateo',X,-2.35,max(.0,z),e=[(0,'susto'),(c.l(),'reojo')],b='abraza',caja=1,som=0,**gos(c))
@s_(K,'I02')
def _(c):
    k=.22 if c.u<.35 else 1.; c.w.luz(k,.5+.5*(c.u>=.35)); c.cam((-1.5,-7.2,2.3),(-.5,6,1.5),(-1.2,-6.2,2.7),(0,7,1.6),lens=30); cocineros(c,(7,9,11,12),y0=2.2,sx=1.55); c.m('mateo',-2.6,-2.9,e=[(0,'reojo'),(.4,'asombro'),(c.l(0,.5),'duda')],b='caja',caja=1,**gos(c))
@s_(K,'I03')
def _(c): c.cam((-8.4,-1.1,1.7),(-8.5,4,1.35),(-8.2,-.3,1.6),(-8.4,4,1.35),lens=32); P=[(2,-9.6,2.9,.55),(3,-8.5,3.2,.95),(0,-7.4,2.9,.50),(6,-6.3,2.6,.0),(5,-10.7,2.4,.0)]; [c.m('rel%d'%n,x,y,z,['pena','harto','duda','calma','asombro'][k],[('lados','pecho'),'pecho','lados','plato','frente'][k],dl=k!=4,som=0 if z>.1 else 1,girar=(-4,3,5,0,-6)[k],pl=k==3) for k,(n,x,y,z) in enumerate(P)]
def cuarto(c,x=0,y=0): cocineros(c,(5,7,9),y0=y+2.4,sx=1.3,x0=x,hueco=.55)
@s_(K,'I04')
def _(c):
    u=c.u; q=c.s(.25,.75); c.pl(.35,0,1.4,2.1,.12); cuarto(c); c.m('mateo',-.55,.05,e=[(0,'duda'),(.7,'asombro')],b='caja',caja=1,mir=(1.2,.1),**gos(c))
    if u<.3: c.m('burrito',.8,0,ph=2,b=[(0,'lados'),(.02,'cara')])
    else: c.m('chepito',.8,0,e=[(0,'alivio'),(c.l()-.05,'pena')],b=[(0,'arriba'),(.85,('lados','abajo'))]); c.d(lambda:burrito(0,2),.8+.52*c.s(.55,.95),-.05,1.75+.5*math.sin(math.pi*min(1,(u-.3)/.6))*.6-1.0*c.s(.55,.95),.86,key='cbz',som=0)
@s_(K,'I04b')
def _(c):
    c.pl(.15,0,1.4,2.0,.1); cuarto(c); m=c.u<c.l(1)-.1; c.m('mateo',-.55,.05,e=[(0,'asombro'),(c.l(1),'duda'),(c.l(1,.7),'asombro')],b=('caja','senala') if m else 'caja',caja=1,caja_y=(-.08,1.) if m else None,mir=(1.1,0),**gos(c)); c.m('chepito',.85,0,e=[(0,'encoge_'),(c.l(1),'harto')],b=[(0,'lados'),(c.l(1),('lados','frente'))],mir=(-1.1,0))
@s_(K,'I05')
def _(c): c.pl(-11.0,1.6,1.5,3.4,-.12,44,dx=1.6); c.m('mateo',-9.6,.9,e=[(0,'asombro')],b='caja',caja=1,mir=(-1.1,.9),**gos(c))
@s_(K,'I06')
def _(c): c.pl(.85,0,1.5,1.4,.16); cuarto(c); n=min(9,int(c.u*9)); c.m('chepito',.85,0,e=[(0,'duda'),(c.l()-.15,'helado2_')],b=[(0,'frente'),(c.l(),('frente','piensa'))],mir=(.7*math.sin(c.u*9),-1.1) if c.u<c.l()-.1 else None)
@s_(K,'I07')
def _(c): c.pl(0,0,1.45,2.3,.12); cuarto(c); c.m('mateo',0,0,e=[(0,'duda'),(c.l(0,.3),'decidido')],b=[(0,'caja'),(c.l(0,.3),'ofrece')],caja=1,**gos(c))
@s_(K,'I08')
def _(c): q=c.u>.35; c.cam((0,-5.4,1.7),(0,5,1.35),(0,-6.8,2.2),(0,5,1.35),lens=48); cocineros(c,(8,9,11,12),'feliz' if q else 'asombro',y0=1.0,sx=1.12,b=UP if q else 'plato',pl=not q,hop=lambda i:.12*abs(math.sin(c.u*9+i)) if q else 0)
@s_(K,'I09')
def _(c): c.pl(.85,0,1.5,1.5,.16); cuarto(c); c.m('chepito',.85,0,e=[(0,'serio'),(c.l(0,.6),'pena')],b=[(0,'pecho'),(c.l(0,.5),('lados','frente'))])
@s_(K,'I10')
def _(c): c.pl(-.3,0,1.45,1.35,.12); cuarto(c,.0); c.m('mateo',-.4,0,e=[(0,'reojo'),(c.l(),'pena')],b='caja',caja=1,**gos(c))
CAS=['#e0463c','#39b6e8','#7bd34f','#ffc93c','#a56bff']
def cascos(c,X,Y,z=lambda k:0,b='saluda',e='sonrie',pl=False,bol=True):
    for k in range(5):
        def ex(d,br,hc,k=k): d.f(blob([(-.30,.02),(-.285,.24),(0,.40),(.285,.24),(.30,.02),(.22,.10),(0,.135),(-.22,.10)],5).buffer(.0) if 0 else A.translate(blob([(-.31,.02),(-.29,.25),(0,.40),(.29,.25),(.31,.02),(.20,.085),(0,.115),(-.20,.085)],5),*hc),CAS[k],som=mx3h(CAS[k]),d=.03)
        c.m('rel%d'%[1,11,5,9,7][k],X(k),Y(k),z(k),e,b,num=[101,102,103,104,105][k]%100+1 if bol else 0,dl=True,extra=ex,key=('cas',k,str(b),e,bol))
def mx3h(h): r=[int(h[i:i+2],16) for i in(1,3,5)]; return '#%02x%02x%02x'%tuple(int(v*.68) for v in r)
@s_(K,'I11')
def _(c): c.pl(3.2,4.2,1.35,3.4,.14,46); w_=('lados','saluda') if int(c.u*4)%2 else ('lados',UP); cascos(c,lambda k:1.5+.85*k,lambda k:4.4+.1*(k%2),b=w_); c.m('chepito',.95,1.6,e='pena',b=('lados','senala')) if c.u>.5 else None
@s_(K,'I12')
def _(c): c.pl(0,0,1.42,1.5,.12); cuarto(c); c.m('mateo',0,0,e=[(0,'abajo_'),(c.l(0,.2),'encoge_'),(c.l(0,.62),'decidido')],b=[(0,('caja','pecho')),(c.l(0,.6),('caja','frente'))],caja=1,caja_y=(-.08,1.0),**gos(c))
@s_(K,'I13')
def _(c): q=c.u>.45; c.cam((0,-6.4,2.1),(0,5,1.35),(0,-6.9,2.2),(0,5,1.35),lens=48); cocineros(c,(8,9,11,12),'encoge_' if q else 'feliz',y0=1.0,sx=1.12,b='lados' if q else UP,pl=False,mir=(1.3,.6) if q else None)
@s_(K,'I13b')
def _(c): c.pl(1.2,1.2,1.55,2.0,.12); cocineros(c,(4,6),y0=3.2,sx=1.4,x0=1.2,hueco=.8); c.m('rolo',1.2,1.2,0,e=[(0,'harto'),(c.l(),'furia')],b='plato',dl=True,esp=True,extra=lambda d,br,hc:(plato(d,0,1.18,.17),[manof(d,q[1],90,0,PR,1.35) for q in br]))
@s_(K,'I14')
def _(c):
    u=c.u; q=c.s(.1,.45); c.pl(-6.9,1.2,1.0,2.0,.12); X=-6.9; 
    cab=lambda:mueve(estrella(0,0),0,.02,180); z=-.75*(1-q); c.m('tencha',X,1.3,z,e='feliz',b=[(0,'lados'),(c.l()-.1,('lados','frente'))],cabp=cab(),dl=False,som=q,num=7 if False else 0,habla=False)
    for k,(x,s) in enumerate(((-7.5,1.),(-6.4,.9),(-7.0,.8),(-5.9,.8),(-8.0,.9))): c.d(lambda k=k:oso_p(*[('#ff4f78','#c22f56'),('#25a9e6','#1a7eb0'),('#ffc22e','#c98f1a'),('#6ccc42','#4c9a2c'),('#9a5cff','#6f3cc4')][k]),x+(.5*(1 if x>X else -1)*q),1.05-.1*k,.02,.36*s,key=('op',k),girar=(12*(1 if x<X else -1))*q)
@s_(K,'I15')
def _(c): c.pl(-6.6,1.2,1.15,2.0,.14); q=c.s(.0,.35); m=c.u<.55; c.m('mateo',-6.05,1.2,e=[(0,'feliz'),(c.l(1),'pena')],b=[(0,('mira','lados')),(.6,'pecho')],mir=(-1.1,-.4),extra=(lambda d,br,hc:[d.f(blob([(k*.13,1.55-.1*((c.t*1.5+k)%1)),(k*.13+.022,1.50-.1*((c.t*1.5+k)%1)),(k*.13,1.475-.1*((c.t*1.5+k)%1)),(k*.13-.022,1.50-.1*((c.t*1.5+k)%1))]),'#8fd6ff',.01) for k in(-1,1)]) if c.u>1.3 else None); c.m('tencha',-7.05,1.2,e=[(0,'feliz'),(c.l(1),'galan')],num=0,b=[(0,('lados','abraza')),(c.l(1),('lados','senala'))]); c.d(gotera(c.t),-6.62-.12*c.s(.4,.8),1.05,.86+.12*c.s(.4,.8),.60,som=0)
# ============================== 11. la puerta abierta
@s_(K,'J01')
def _(c): x=c.w.PX; c.w.puerta(1); c.cam((x-.3,5.2,1.6),(x,14,1.7),(x-.1,7.6,1.6),(x,14,1.6),lens=46); c.d(lambda:moto_f(0,None),x+.18,16.4,0,1.0,key='mt'); c.m('mateo',x-1.45,12.4,e=[(0,'asombro'),(c.l(0,.7),'sonrie')],b='caja',caja=1,mir=(1.1,0))
@s_(K,'J02')
def _(c):
    x=c.w.PX; u=c.u; c.pl(x,13,1.4,3.3,.06,44)
    if u<c.l()-.1: q=min(1,u/.7); c.w.puerta(1-c.s(.45,.6)); v=max(0,u-.62); c.m('rel4',x-1.6*(1-min(1,u/.6))*1.0-1.5*v,13.2-.3*v,0,e=[(0,'feliz'),(.6,'panico')],b=[(0,'lados'),(.6,UP)],num=56,dl=True,girar=14*min(1,v*5)); .6<u<.8 and c.d(lineas(9,.3,.6),x-.3,13.1,1.3)
    else: c.w.puerta(c.s(c.l()-.1,c.l()+.15)); c.d(lambda:moto_f(0,False),x+.25,16.4,0,1.0,key='mt'); c.m('mateo',x-.35,13.1,e=[(0,'asombro'),(c.l(0,.5),'encoge_')],b='caja',caja=1)
@s_(K,'J02b')
def _(c):
    x=c.w.PX; c.w.puerta(0); c.pl(x-.6,12.6,1.4,3.3,.04,44); 
    def X(k): v=c.u-.12-.24*k; return x-3.6+3.2*min(1,max(0,v/.38))-(1.2+.35*k)*max(0,min(1,(v-.38)/.25)) if v>0 else x-3.6-.9*k
    def Zz(k): v=c.u-.12-.24*k-.38; return .55*math.sin(math.pi*v/.25) if 0<v<.25 else .06*abs(math.sin(c.u*16+k))
    pas=[c.u-.12-.24*k-.38>0 for k in range(5)]
    for k in range(5):
        def ex(d,br,hc,k=k): d.f(A.translate(blob([(-.31,.02),(-.29,.25),(0,.40),(.29,.25),(.31,.02),(.20,.085),(0,.115),(-.20,.085)],5),*hc),CAS[k],som=mx3h(CAS[k]),d=.03)
        c.m('rel%d'%[1,11,5,9,7][k],X(k),12.8-.12*k,Zz(k),'panico' if pas[k] else 'feliz',UP if pas[k] else 'jarra',num=k+2,dl=True,extra=ex,key=('cb',k,pas[k]),girar=-12*pas[k])
        v=c.u-.12-.24*k-.36
        if 0<v<.15: c.d(lineas(9,.25,.55),x-.3,12.0,1.4)
@s_(K,'J03')
def _(c): x=c.w.PX; c.w.puerta(1); c.d(lambda:moto_f(0,None),x+.42,16.4,0,1.0,key='mt'); c.pl(x,13.4,1.45,1.9,.14); c.m('mateo',x-.15,13.6,e=[(0,'reojo'),(c.l(0,.35),'duda'),(c.l(0,.62),'decidido')],b='caja' if c.u<.35 else ('caja','baja'),caja=1,caja_y=(-.14,.90),mir=(1.1,.2) if c.u<.5 else (.3,-1.) if c.u<c.l(0,.6) else None,extra=lambda d,br,hc:(d.mete(A_mueve(papelito(w=.10,h=.13),br[1][1][0]+.02,br[1][1][1]+.10)),mano(d,br[1][1],90,True,0)) if c.u>.35 else None)
@s_(K,'J04')
def _(c):
    c.pl(.15,0,1.4,2.0,.12); cuarto(c); q=c.u>.45; c.m('chepito',.75,0,e=[(0,'duda'),(.45,'asombro')],bol=None if q else 13,mir=(-1,0)); c.m('mateo',-.55,.05,e=[(0,'decidido'),(c.l(0,.3),'duda'),(c.l(0,.7),'galan')],b=[(0,('caja','lados')),(.15,('caja','senala')),(.75,('caja','abajo')),(1.2,('caja','piensa'))],caja=1,caja_y=(-.08,1.),mir=(1,0) if c.u<1. else None)
    if q: v=c.u-.45; c.d(lambda:boleto(13,0,0),.10-.1*v,-.1,max(.06,1.25-1.9*v*v),1.1,key='b13',girar=240*v if v<.75 else 0,som=0)
@s_(K,'J05')
def _(c): c.pl(.6,0,1.45,1.9,.16); cocineros(c,(5,7,9),'duda' if c.u<.8 else 'asombro',y0=2.0,sx=1.2,x0=.6,b=('lados','pecho'),pl=False,hueco=.6,mir=(0,-1.2) if c.u<.8 else None); c.m('chepito',.6,0,e=[(0,'duda'),(.55,'alivio'),(c.l(),'sonrie')],b=[(0,'lados'),(c.l(),'frente')])
@s_(K,'J06')
def _(c):
    c.cam((0,-5.2,1.5),(0,4,1.6),(0,-6.2,2.0),(0,4,1.8),lens=44); cocineros(c,(8,9,11),'feliz',y0=1.2,sx=1.15,b=UP,pl=False,num=False,hop=lambda i:.15*abs(math.sin(c.u*8+i))); boletos(c,44)
def boletos(c,n,x0=0,y0=.4,y1=6,zt=4.2,an=7.,cl='boleto'):
    g=np.random.default_rng(5)
    for k in range(n): x,y,f=x0+g.uniform(-an/2,an/2),g.uniform(y0,y1),g.random(); q=(c.u*.35+f)%1; z=.3+zt*(1-q); c.d((lambda k=k:boleto(7+k*9%91,0,0)) if cl=='boleto' else (lambda k=k:papelito(w=.11,h=.07)),x+.25*math.sin(c.u*4+k),y,z,1.3,key=(cl,k%8),girar=60*math.sin(c.u*5+k*2),som=0)
@s_(K,'J07')
def _(c): c.pl(.1,0,1.45,2.2,.1); cocineros(c,(5,7),'feliz',y0=2.4,sx=1.3,b='lados',pl=False,num=False,hueco=.6); c.m('rolo',.6,.1,0,e=[(0,'furia'),(c.l(1,.4),'pena')],b=[(0,'pecho')],dl=False,esp=False); c.m('tencha',-.98,0,e=[(0,'duda'),(c.l(1)-.05,'galan')],num=0,b=[(0,'jarra'),(c.l(1),('jarra','senala'))],mir=(1.1,.4),go=True)
@s_(K,'J08')
def _(c): q=c.u>.75; c.pl(.6,0,1.5,1.7,.12); cocineros(c,(5,7),'calma',y0=2.4,sx=1.3,x0=.6,b='lados',pl=False,num=False,hueco=.8); c.m('rolo',.6,0,0,e=[(0,'abajo_'),(.7,'pena')],b=[(0,('plato','lados')),(.5,('plato','pecho')),(.85,('plato','abajo'))],num=0 if q else 1,extra=lambda d,br,hc:plato(d,br[0][1][0],br[0][1][1]+.05,.16)); q and c.d(lambda:boleto(1,0,0),1.15,-.1,max(.05,1.1-2.4*(c.u-.75)**2),1.15,key='b1',girar=200*(c.u-.75),som=0)
# ============================== 12. disfrazados
def enm(c,n,tipo,x,y,ph=0,b='lados',**o): c.m(tipo,x,y,ph=ph,b=b,**o)
def filota(c,x,y,n=14,dx=.0,dy=1.0,paso=0): [c.m(['gallo','estrella','burrito'][k%3],x+dx*k+.35*(-1)**k,y+dy*k,.05*abs(math.sin(c.u*7+k))*paso,ph=k,key=('fl',k%6),b='lados',lejos=True) for k in range(n)]
def disf(c,x,y,h='burrito',b='plato',an=0,e=None,q=1.,extra=None,num=0,z=0.):
    """Mateo de mesero: chaqueta roja, delantal y cabeza de piñata"""
    def h_():
        br=pz('mateo',b,c.u); q=Dib(); C=PO.cara_; PO.cara_=lambda e,yaw=0,t=0.,kc=1.:F_.burrito(0,1).mueve(lambda g:A.scale(g,1.05,1.05,origin=(0,0)))
        try: d=PO.frente_(EX['calma'],c.t,br=br,mochila=False)
        finally: PO.cara_=C
        delan_m(d); bandeja(d,(br[0][1][0]+br[1][1][0])/2,1.05); q=pizza2(); d.mete(q.mueve(lambda g:A.translate(A.scale(g,.62,.62,origin=(0,0)),0,1.10))); [mano(d,br[i][1],90,True,0) for i in(0,1)]; return d
    c.d(h_,x,y,z,girar=an,som=1.)
def delan_m(d): F=blob([(-.125,1.15),(.125,1.15),(.14,.98),(.215,.90),(.235,.58),(.10,.52),(-.10,.52),(-.235,.58),(-.215,.90),(-.14,.98)],5); d.f(F,'#fff1d6',som='#dcc39c',d=.05); [d.f(box(x-.020,0,x+.020,2).intersection(F.buffer(-.002)),'#e0463c',0) for x in(-.16,-.08,0,.08,.16)]; d.l([(-.205,.905),(0,.885),(.205,.905)],.017,'#a82c2c')
def tdisf(c,x,y,b='plato',**o): c.m('tencha',x,y,num=0,b=b,cabp=mueve(gallo(0,1),e=1.02),habla=False,extra=lambda d,br,hc:(d.mete(tdel()),bandeja(d,0,.84),plato(d,0,.92,.10)),**o)
def tdel(): d=Dib(.018); F=blob([(-.10,.93),(.10,.93),(.15,.72),(.18,.45),(0,.40),(-.18,.45),(-.15,.72)],5); d.f(F,'#fff1d6',som='#dcc39c',d=.04); [d.f(box(x-.015,0,x+.015,2).intersection(F.buffer(-.002)),'#e0463c',0) for x in(-.12,-.06,0,.06,.12)]; return d
@s_(F,'N01')
def _(c): q=c.k; y=2.2-2.6*q; h=.05*abs(math.sin(c.u*7)); c.pl(0,-1,1.35,3.6,.05,44,dz=.5); c.maq(); disf(c,-.5,y,z=h); tdisf(c,.75,y+.1,z=h,e='calma'); filota(c,.0,y+1.3,12,paso=1)
@s_(F,'N02')
def _(c): q=c.s(.1,.8); c.pl(0,17.5,4.6,7.6,.14,44); c.maq(mira=(1.2-1.6*q,-.9*q))
@s_(F,'N03')
def _(c): c.cam((-2.6,-5.6,1.5),(-.5,0,1.3),(1.0,-5.4,1.5),(1.4,0,1.3),lens=48); disf(c,-.6,0,b='caja'); tdisf(c,.45,.1,e='calma'); c.m('chepito',1.75,0,e=[(0,'susto'),(c.l()-.05,'encoge_')],b=[(0,'lados'),(c.l()-.4,('lados','carga'))],extra=lambda d,br,hc:bandeja(d,br[1][1][0],br[1][1][1]+.06)); [c.m(['gallo','estrella','burrito'][k%3],-3+1.2*k,2.0+.3*(k%2),ph=k,key=('n3',k),lejos=True) for k in range(7)]
@s_(F,'N04')
def _(c):
    q=c.k; c.w.luz(.55,1.); X=1.75+(-.6-1.75)*c.s(.2,1.5); c.foco(X,-.0,r=.8,f=1.2); c.pl(.4,0,1.2,3.2,.12,46,dz=.3); disf(c,-.6,0,b='caja',an=1.5*math.sin(c.u*30)*(c.u>1.2)); tdisf(c,.45,.1,e='calma',girar=1.2*math.sin(c.u*31)); c.m('burrito',1.75,0,ph=0)
@s_(F,'N05')
def _(c): c.foco(-.6,0,r=.8,f=.7); c.pl(-.1,0,1.25,2.0,.1); disf(c,-.6,0,b='caja',an=2*math.sin(c.u*28)); tdisf(c,.45,.1,e='calma'); (c.u<.75) and pio(c,.62,-.1,1.05)
def pio(c,x,y,z): c.d(lineas(4,.10,.20,'#ffe07a',a0=30,a1=150),x,y,z+.1)
@s_(F,'N06')
def _(c):
    if c.u<c.l(1)-.15: c.pl(0,17.5,4.8,6.4,.25,44); c.maq(mira=(0,-1.2),foco='#ffd05a')
    else: c.foco(-.6,0,r=.8,f=.8); c.pl(-.6,0,1.45,1.5,.1); disf(c,-.6,0,b='caja',an=2*math.sin(c.u*30)); pio(c,-.5,-.1,1.35)
@s_(F,'N07')
def _(c):
    u=c.u; v=max(0,u-.3); c.pl(-.1,0,1.2,2.9,.06,46,dz=.2); [c.m(['gallo','estrella','burrito'][k%3],1.2+.55*k+.9*max(0,u-.9)*(1+.1*k),1.2+.5*k,.05*abs(math.sin(u*9+k)),ph=k,key=('n7',k),lejos=True) for k in range(5)]
    x=-.6+1.1*v; z=max(.36,1.62+.6*v-4.9*v*v)+(.18*abs(math.sin((v-.65)*7))*math.exp(-(v-.65)*2) if v>.65 else 0); c.d(lambda:F_.burrito(0,1),x if v<1.5 else -.6+1.65,-.35,z,1.02,key='nb',girar=-300*min(v,1.5),som=.5); tdisf(c,.95 if False else .55,.3,e='calma'); 
    c.m('mateo',-.6,0,e=[(0,'panico'),(.9,'helado2_'),(c.l(),'encoge_')],b='caja',caja=1,extra=lambda d,br,hc:None)
# ============================== 13. el palo encebado
PX_,PY_=PALO; YF=PY_-1.02
def nuevos(c,e='feliz',y0=None,F=(6,8),x0=PX_,alg=True,hueco=2.2,**o): c.gente(list(F),e,'lados',y0=(y0 if y0 is not None else PY_+1.3),sx=1.35,x0=x0,hueco=hueco,**o)
def suelo_ok(c): return {}
@s_(F,'K01')
def _(c):
    q=c.k; c.cam((1.5,-8.4,1.7),(2.0,3,1.9),(2.2,-7.4,1.7),(2.6,3,1.9),lens=38); c.gente([6,8,8],['feliz','sonrie','asombro'],[('mira','lados'),'lados'],y0=1.8,x0=2.2,sx=1.5,hueco=1.4); h=.05*abs(math.sin(c.u*8)); c.m('mateo',1.4+.8*q,-2,h,e='decidido',b=('caja','senala') if c.u>c.l() else 'caja',caja=1,caja_y=(-.08,1.) if c.u>c.l() else None); c.m('tencha',3.1+.8*q,-1.9,h,e='decidido',num=0,b=('jarra','lados'),go=True)
@s_(F,'K01b')
def _(c): q=c.s(c.l(0,.3),c.l(0,.5)); c.pl(0,17.5,3.9,7.6,.16,44); c.maq(mira=(0,-1),foco='#ffb0d0'); q>0 and c.d(lambda:papelito('101',oro=True,w=.62,h=.36),0,17.35,3.05-1.0*q,1.0,key='oro',som=0,girar=4*math.sin(c.u*4)); q>.5 and c.d(lineas(12,.80,1.1,'#ffe07a',w=.02),0,17.38,2.05,girar=20*c.u)
@s_(F,'K01c')
def _(c): c.pl(0,-2,1.42,1.6,.14); c.gente([4,6],'pena',y0=.6,hueco=.8,dl=True,num=False); c.m('mateo',0,-2,e=[(0,'asombro'),(c.l()-.1,'feliz')],b=('caja','piensa') if 0 else ('caja','mira'),caja=1,caja_y=(-.10,.92),mir=(.3,-.9),extra=lambda d,br,hc:(d.mete(A_mueve(papelito('101',oro=True,w=.19,h=.11),br[1][1][0]-.02,br[1][1][1]+.02)),mano(d,(br[1][1][0]+.18,br[1][1][1]-.04),90,True,0)))
@s_(F,'K01d')
def _(c):
    if c.u<c.l(1)-.1: c.pl(0,-2,1.45,1.35,.1); c.m('mateo',0,-2,e=[(0,'duda'),(c.l(),'reojo')],b=('caja','mira'),caja=1,caja_y=(-.10,.92),extra=lambda d,br,hc:(d.mete(A_mueve(papelito('101',oro=True,w=.19,h=.11),br[1][1][0]-.02,br[1][1][1]-.08)),mano(d,(br[1][1][0]+.18,br[1][1][1]-.12),90,True,0)))
    else: c.pl(0,17.5,4.6,7.0,.1,44); c.maq(mira=(0,-1),parp=.4)
@s_(F,'K01e')
def _(c):
    q=c.s(.3,.55); c.pl(0,-2,1.35,1.8,.12); L=np.array((-.09-.22*q,1.12+.02*q)); 
    def ex(d,br,hc):
        for s in(-1,1): h=papelito('101',oro=True,w=.19,h=.11); h.it=[(g.intersection(box(-1,-1,0,1) if s<0 else box(0,-1,1,1)),a,b) for g,a,b in h.it]; h.it=[r for r in h.it if not r[0].is_empty]; v=max(0,c.u-.45); (d.mete(mueve(h,s*(.02+.34*min(1,v*3.2)),1.14+.5*v-2.6*v*v,-s*150*v)),c.u<.45 and mano(d,(s*.205,1.10),90,True,0)) if 1.14+.5*v-2.6*v*v>-.2 else 0
    c.m('mateo',0,-2,e=[(0,'duda'),(.25,'decidido'),(c.l(0,.5),'galan')],b=[(0,'pecho'),(.42,'frente')],extra=ex); c.d(gotera(c.t),.62,-2.05,1.02 if 0 else .95+.03*abs(math.sin(c.u*14)),.62,som=0) if 0 else c.m('tencha',.95,-1.8,e='feliz',num=0,go=True)
@s_(F,'K02')
def _(c):
    if c.u<c.l(1)-.1: c.pl(0,17.5,4.6,7.2,.1,44); c.maq(mira=(1.1-1.5*c.s(0,.5),-1),foco='#ff8a5a',girar=2*math.sin(c.u*30))
    else: c.pl(0,-2,1.45,1.3,.08); c.gente([4,6],'pena',y0=.6,hueco=.8,num=False,dl=True); c.m('mateo',0,-2,e='galan',b='jarra')
@s_(F,'K02b')
def _(c):
    c.pl(2.2,1.0,1.3,3.4,.1,46); u=c.u
    for k,(n,x,y) in enumerate(((1,.4,1.0),(4,1.4,1.3),(6,2.6,1.0),(9,3.6,1.3),(0,4.4,1.1))):
        ti=.25+.12*k; v=max(0,u-ti); al=lambda d,br,hc,k=k:(d.l([(br[1][1][0],br[1][1][1]-.05),(br[1][1][0],br[1][1][1]+.20)],.010,'#fff1d6'),d.f(blob([(br[1][1][0]+.12*math.cos(a),br[1][1][1]+.30+.11*math.sin(a)) for a in np.linspace(0,tau_,9)[:-1]]),['#ff9fc8','#9fdcff','#fff0a8'][k%3],.014))
        c.m('rel%d'%n,x,y,e='feliz' if v<=0 else 'susto',b=('lados','mira') if v<=0 else ('lados','lados'),num=k*9+4,extra=al if v<=0 else None,key=('kb',k,v>0),mir=(0,0)); v>0 and c.d((lambda k=k:algd(k)),x+.3,y-.2,max(.16,1.2-4*v*v),1.,key=('ag',k%3),girar=min(90,300*v))
    c.m('mateo',-.7,-.2,e='panico',b='frente' if int(u*6)%2 else UP)
def algd(k): d=Dib(.014); d.l([(0,-.25),(0,.0)],.010,'#fff1d6'); d.f(blob([(.12*math.cos(a),.10+.11*math.sin(a)) for a in np.linspace(0,tau_,9)[:-1]]),['#ff9fc8','#9fdcff','#fff0a8'][k%3]); return d
@s_(F,'K03')
def _(c):
    if c.u<c.l(1)-.1: c.pl(0,17.5,4.6,7.2,.1,44); c.maq(mira=(.8,-1),foco='#ff8a5a')
    else: c.pl(.5,-2,1.05,1.5,.12); c.m('tencha',.5,-2,e=[(0,'galan'),(c.l(1,.6),'feliz')],num=0,b=('jarra','pecho'),go=True)
@s_(F,'K04')
def _(c):
    if c.u<c.l(0,.55): c.pl(0,17.5,4.4,7.6,.12,44); c.maq(mira=(0,-1),foco='#ff5a4a',girar=3*math.sin(c.u*28))
    else: q=.08*abs(math.sin(c.u*13)); c.pl(.4,-2,1.0,2.9,.1,dz=.6); c.m('mateo',0,-2,.05*abs(math.sin(c.u*13)),e='reojo',b='lados',mir=(0,-1.3)); c.m('tencha',.95,-2,e='galan',num=0,b='jarra',go=True); return {(0,-1):q}
@s_(F,'K05')
def _(c): u=c.u; c.pl(PX_,YF,1.6,3.6,.05,44); z=1.35*sal(u/.5) if u<.55 else 1.35*(1-min(1,((u-.55)/.55))**2); palo_m(c,'mateo',max(0,z),[(0,'esfuerzo'),(.55,'panico'),(1.2,'encoge_')],b=[(0,'cuelga'),(1.12,'lados')],sent=u>1.1); nuevos(c,'duda',F=(6,8))
def torre2(c,z,em,et,bt=('cuelga','alza'),bm='cuelga',xm=PX_,go=True,dy=0): c.m('mateo',xm,YF+dy,z,e=em,b=bm,som=1 if z<.1 else 0); c.m('tencha',xm,YF-.08+dy,z+1.32,e=et,num=0,b=bt,som=0,go=go)
@s_(F,'K06')
def _(c): c.pl(PX_,YF,1.75,2.7,.1); j=.012*math.sin(c.u*44); torre2(c,0,'esfuerzo','decidido',xm=PX_+j); nuevos(c,'asombro')
@s_(F,'K07')
def _(c): c.cam((PX_-1.2,YF-6.5,1.5),(PX_-.2,PY_,2.2),(PX_-1.6,YF-11.5,2.0),(PX_-.3,PY_,4.9),lens=42); torre2(c,.35*c.s(.2,.8),'esfuerzo','susto'); nuevos(c,'asombro')
@s_(F,'K07b')
def _(c):
    u=c.u; q=1-min(1,u/.7); c.pl(PX_,YF,1.3,2.2,.1); w=EX['asombro']
    def ex(d,br,hc): d.it=[(g,harina(cc),k) for g,cc,k in d.it]
    c.m('mateo',PX_,YF,1.5*q**1.5,e=[(0,'panico'),(.75,'harto')],b=[(0,'cuelga'),(.7,'lados')],extra=ex,som=1); c.d(lambda:humo_d(c.t,5,'#fffdf6'),PX_+.42,YF-.1,.1,.5,som=0); c.d(lambda:humo_d(c.t+.4,4,'#fffdf6'),PX_-.45,YF-.1,.05,.5,som=0); nuevos(c,'duda')
def harina(c): 
    if c==N or c=='#0b0b0f': return c
    return mx3(c,'#fbf6ee',.82) if sum(lin(c) if isinstance(c,str) else c)>.08 else c
@s_(F,'K07c')
def _(c):
    u=c.u; c.pl(PX_,YF,1.75,3.4,.05,46); nuevos(c,'asombro')
    def chi(): d=Dib(.012); [d.l([(k*.12,0),(k*.13+.02*math.sin(5*u),.55)],.022,'#ff8ab8') for k in(-1,1)]; [d.f(blob([(k*.13-.10,.50),(k*.13+.10,.50),(k*.13+.09,.64),(k*.13-.08,.66)]),'#5a3b28',som='#3a2417') for k in(-1,1)]; return d
    if u<1.1: z=.55*c.s(.1,.8); palo_m(c,'mateo',z,'esfuerzo',b='cuelga')
    else: s=5*math.sin(u*4)*math.exp(-(u-1.1)*.5); c.d(chi,PX_,YF+.05,2.05,1.1,som=0); c.m('mateo',PX_,YF,2.12,e=[(0,'panico'),(1.7,'harto')],b='arriba',girar=180+s,som=.6)
@s_(F,'K07d')
def _(c):
    if c.u<1.2: c.pl(-4.4,16.5,6.4,3.3,.2,44); rel_c(c,1,-4.4,16.4,6.4,1.2,c.u*1.); c.maq(an='cerrada')
    else: c.pl(0,17.5,4.6,7.4,.1,44); c.maq(mira=(.8*math.sin(c.u*4),0),parp=.4,girar=4*math.sin(c.u*5))
def pila(i):
    """torre de platos y peluches por donde salen; el tope en z=0"""
    d=Dib(.03); g=np.random.default_rng(i%4)
    for k in range(12):
        z=-.09-.17*(11-k); x=g.uniform(-.05,.05)
        if (k+i)%5==2: C_=['#ff6fa3','#39b6e8','#ffc93c','#7bd34f'][(i+k)%4]; d.f(elip(x,z,.36,.12),C_,som='#00000000' if 0 else None) if 0 else d.f(elip(x,z,.36,.12),C_); [d.f(elip(x+s*.05,z+.02,.014,.014),'#17131d',0) for s in(-1,1)]
        else: d.f(elip(x,z,.40,.075),'#fbf7ec',som='#cfd3de',d=.03)
    return d
@s_(F,'K08')
def _(c):
    r={q:c.s(.1+.02*((q[0]*3+q[1]*5)%7),.35) for q in TODO if q!=(2,0)}; u=c.u; c.cam((1,-9.6,3.2),(1,0,1.2),(1,-10.2,3.6),(1,1,1.4),lens=36); i=0; c.maq(foco='#ff8a5a')
    for (a,b) in sorted(r,key=lambda q:-q[1]):
        if (a+b)%2==0: continue
        i+=1; v=u-.35-.05*(i%8); z=-1.9+2.3*sal(v/.6) if v>0 else -3
        if z>-2: c.d(lambda i=i:pila(i),2*a,2*b+.16,min(.22+.10*math.sin(u*7+i),z),key='pil%d'%(i%4),som=0,lejos=True); c.m('rel%d'%(i%12) if i%7 else 'chepito',2*a,2*b+.1,min(.22+.10*math.sin(u*7+i),z),'feliz','alza' if i%2 else UP,num=0,dl=True,som=0,key=('k8',i%12,i%2),lejos=True)
    return r
def torre(c,niv=4,alt=0.,e='esfuerzo',wob=1.,arriba=True):
    n=[9,7,6,5]; j=0
    for L in range(niv):
        for k in range(n[L]):
            j+=1; x=PX_-.35+(k-(n[L]-1)/2)*.66+wob*.05*L*math.sin(c.u*3.2+.3); z=1.30*L; y=YF-.10*L-.02*(k%2)
            if L==0 and k==4: c.m('rolo',x,y-.12,0,esc=.80,e='furia',b='alza',num=0,som=1); continue
            c.m('rel%d'%((j*5)%12),x,y,z,['esfuerzo','susto','decidido','sonrie'][j%4],'alza',num=0,dl=j%3!=0,som=1 if L==0 else 0,key=('to',j),lejos=False)
    return PX_-.35+wob*.25*math.sin(c.u*3.2+.3)
@s_(F,'K09')
def _(c): c.cam((PX_-1.4,YF-7.0,1.5),(PX_-.3,PY_,1.6),(PX_-1.8,YF-11.0,3.4),(PX_-.3,PY_,3.9),lens=42); torre(c,1+min(3,int(c.u/c.D*4.4)))
@s_(F,'K10')
def _(c):
    c.pl(0,17.5,4.0,8.2,.1,44); c.maq(mira=(0,0),loco=c.u*9,foco='#ff5a4a',girar=3*math.sin(c.u*26)); [c.d(lambda k=k:humo_d(c.t+k,5,'#cfc6d6'),s*1.6,17.3,7.4,1.9,som=0) for k,s in enumerate((-1,1))]
    for k in range(9): q=(c.u*1.3+k/9)%1; c.d(lambda:papelito(w=.30,h=.20),(-1.3+.33*k)*q*2.0,17.2-1.0*q,1.0+1.3*math.sin(math.pi*q)-.9*q,1.,key='ppb',girar=200*q+40*k,som=0)
ZT=1.30*4
def cima(c,em='esfuerzo',et='esfuerzo',caja_boca=False,sobre=False,dedo=0.,H=3.0,h=None,push=.1,wob=1.,et2=None,baja=0.,**k):
    ZT=1.30*4-baja
    x=torre(c,4,wob=wob); x=PX_-.55+wob*.30*math.sin(c.u*3.2+.3); y=YF-.55
    c.m('mateo',x,y,ZT,e=em,b='alza' if sobre else 'cuelga' if not caja_boca else ('cuelga','cuelga'),som=0,extra=(lambda d,br,hc:d.mete(pizza2().mueve(lambda g:A.translate(A.scale(g,.75,.75,origin=(0,0)),0,hc[1]-.21)))) if caja_boca else None,habla=False if caja_boca else None)
    zt=ZT+1.30
    if sobre: c.d(lambda:pizza2(),x,y-.04,ZT+1.90,1.,key='pzs',som=0); zt=ZT+1.98
    c.m('tencha',x,y-.10,zt,e=et,num=0,b=('alza','lados') if not k.get('bt') else k['bt'],som=0,go=k.get('go',True)); return x,y,zt
@s_(F,'K11')
def _(c): c.pl(PX_-.4,YF,ZT+1.7,3.6,.12,46,dz=-.3); cima(c,caja_boca=True,et=[(0,'esfuerzo'),(c.l()-.05,'panico')],wob=.4)
@s_(F,'K12')
def _(c):
    if c.u<.9: c.pl(-4.4,16.5,6.4,3.2,.2,44); rel_c(c,.17,-4.4,16.4,6.4,1.2,50+c.u); c.maq()
    else: w=2.6; c.cam((PX_-1.6,YF-11,3.6),(PX_-.4,PY_,4.6),(PX_-1.4,YF-10.4,3.8),(PX_-.4,PY_,4.8),lens=44,r0=-3,r1=4); cima(c,em='panico',et='panico',wob=w)
@s_(F,'K13')
def _(c): c.pl(PX_-.4,YF,ZT+1.9,3.6,.05,46,dz=-.3); u=c.u; cima(c,em='decidido',et=[(0,'susto'),(.8,'decidido')],sobre=u>.45,wob=.3)
@s_(F,'K13b')
def _(c): c.pl(PX_-.35,YF-.2,1.3,2.0,.12); torre(c,2,wob=.3)
@s_(F,'K14')
def _(c): cima(c,sobre=True,em='esfuerzo',et=[(0,'esfuerzo'),(c.l()-.1,'panico')],wob=.15,baja=.40); c.pl(PX_-.55,YF-.5,ZT+2.92,2.05,.15,50,dz=-.1)
@s_(F,'K15')
def _(c):
    u=c.u; x,y,zt=cima(c,sobre=True,em='asombro',et=[(0,'asombro'),(1.0,'feliz')],wob=.1,baja=.40,go=u<.35); bx,by,bz=PX_-.9,PY_-.1,ALTO-1.35
    c.pl(PX_-.7,YF-.5,bz+.1,2.1 if u<1.05 else 2.6,.12,50,dz=-.1)
    if u>=.35: q=min(1,(u-.35)/.5); gx=x+.2+(bx+.05-x-.2)*q; gz=zt+1.0+(bz+.25-zt-1.0)*q+.55*math.sin(math.pi*q); c.d(gotera(c.t),gx,YF-.75,gz-.15*max(0,math.sin((u-.85)*26))*(u>.85),.62,girar=-15*(u>.85)*max(0,math.sin((u-.85)*26)),som=0)
    if u>.9: v=(u-.9); c.d(lineas(12,.55+.25*(v*3%1),.85+.4*(v*3%1),'#ffe07a',w=.018),bx,by-.6,bz+.05,girar=10*v)
# ============================== 14. ganador: nadie
@s_(F,'L01')
def _(c):
    if c.u<.85: c.cam((PX_-1.4,YF-10,3.8),(PX_-.4,PY_,5.0),(PX_-1.4,YF-9.6,3.8),(PX_-.4,PY_,5.0),lens=40); cima(c,sobre=True,em='helado2_',et='asombro',wob=0,go=False)
    else: c.pl(0,17.5,4.6,7.6,.16,44); c.maq(mira=(1.2*math.sin(c.u*5),.6))
@s_(F,'L02')
def _(c): c.pl(0,17.5,4.0,8.0,.1,44); lo=c.u*7 if c.u>.7 else None; c.maq(mira=(0,-1),loco=lo,girar=3*math.sin(c.u*22)*(c.u>.7)); c.d(lambda:papelito(w=.42,h=.55),0,17.4,.55-.35*c.s(0,.4),1.,key='pp')
@s_(F,'L03')
def _(c): c.pl(PX_-.55,YF-.5,ZT+1.3,2.0,.1,50); cima(c,em=[(0,'asombro'),(c.l()-.1,'creido')],et='feliz',sobre=False,wob=.1,bt=UP); c.m('mateo',PX_-.55,YF-.72,ZT,e=[(0,'asombro'),(c.l()-.1,'creido')],b=('jarra','saluda'),som=0)
@s_(F,'L04')
def _(c):
    u=c.u; f=1. if (int(u*9)%2 and u<1.2) else (.55 if u>=1.2 else .3); c.w.luz(f,max(.7,f)); c.cam((0,-10.4,2.2),(0,8,2.8),(0,-9.6,2.0),(0,8,2.5),lens=34); c.maq(an='triste',loco=u*5,foco='#8d93a6',girar=8*c.s(.6,1.2)); c.d(lambda:humo_d(c.t,6,'#cfc6d6'),.6,17.2,7.0,2.2,som=0)
    g=np.random.default_rng(9)
    for k in range(30): x0=g.uniform(-6,6); y0=g.uniform(2,11); v=max(0,u-.3-.02*k); s=1 if x0>0 else -1; c.m('rel%d'%(k%12),x0+s*2.6*v,y0-4.2*v if y0-4.2*v>-9 else -99,.12*abs(math.sin(u*10+k)),'feliz' if v else 'asombro',UP if v else 'lados',num=0,dl=k%2==0,key=('l4',k%12,v>0,k%2),lejos=True)
    for k in range(16): v=max(0,u-.1-.06*k); x=-6+.8*k; v and v<.25 and c.d(lineas(8,.1,.25+v,'#fff2b8'),x,6+(k%3)*2,6.4+.4*(k%4),som=0)
@s_(F,'L05')
def _(c):
    c.pl(0,-2,1.35,3.0,.1,46); [c.d(lambda k=k:papelito(w=.11,h=.07),(-1.9+.13*((k*37)%30)),(lambda x_,y_:-1.45-.02*(k%5) if min(abs(x_+.85),abs(x_-.45))<.50 else y_)(-1.9+.13*((k*37)%30),-2.25+.16*(k%9)),3.2-((c.u*1.1+k*.173)%1)*3.1,1.1,key='pl5',girar=60*math.sin(c.u*5+k),som=0) for k in range(34)]
    def pa(): d=Dib(.022); d.l([(0,-.55),(0,.10)],.013,'#5b3a24'); F_u=blob([(-.62,.42),(-.45,.12),(0,-.02),(.45,.12),(.62,.42),(.30,.34),(0,.42),(-.30,.34)],6); d.f(F_u,'#f6c33c',som='#c98f22',d=.05); [d.l([(k*.22,.36),(k*.15,.12),(0,0)],.007,'#a87418') for k in(-1,1)]; return d
    c.m('tencha',.45,-2,e=[(0,'feliz')],num=0,b=('lados','alza'),go=False); c.d(pa,.64,-2.08,1.75,1.,key='pau',som=0); c.d(gotera(c.t),-.05,-1.95,0,.9); c.m('mateo',-.85,-1.9,e='feliz',b=UP)
@s_(F,'L06')
def _(c): c.pl(0,-2,1.4,1.4,.16); [c.d(lambda k=k:papelito(w=.11,h=.07),(-1.5+.13*((k*37)%24)),-1.4,2.6-((c.u*.7+k*.173)%1)*2.6,1.1,key='pl5',girar=60*math.sin(c.u*5+k),som=0) for k in range(16)]; c.m('mateo',0,-2,e=[(0,'feliz'),(.6,'abajo_'),(c.l(0,.6),'harto')],b=('lados','baja'),extra=lambda d,br,hc:(d.mete(vale(br[1][1][0]+.02,br[1][1][1]+.02)),mano(d,(br[1][1][0]+.17,br[1][1][1]-.04),90,True,0)))
def vale(x,y):
    d=Dib(.014); d.f(box(-.18,-.11,.18,.11),'#fffdf4',som='#d8d2c0',d=.02); q=oso_p(); d.mete(q.mueve(lambda g:A.translate(A.scale(g,.11,.11,origin=(0,0)),-.08,-.09))); [d.l([(.02,z),(.14,z)],.007,'#a01c1c') for z in(.04,0,-.04)]; return mueve(d,x,y,-4)
@s_(F,'L07')
def _(c):
    if c.u<.9: c.pl(0,-2,1.05,1.6,.1); c.m('tencha',0,-2,e=[(0,'pena'),(.55,'duda')],num=0,b=('lados','baja'),go=True,mir=(.3,-1) if c.u<.5 else (0,1.3),extra=lambda d,br,hc:d.mete(vale(br[1][1][0]+.05,br[1][1][1]+.02)))
    elif c.u<c.l(0,.55): c.cam((0,-6,1.2),(0,4,6.6),(0,-6,1.2),(0,6,9.0),lens=30)
    else: c.pl(0,-2,1.05,1.4,.12); c.m('tencha',0,-2,e='galan',num=0,b=('jarra','piensa'),go=True)
@s_(Z,'L08')
def _(c): x=60; c.cam((x-1.0,-3.6,1.7),(x,6,2.2),(x,-6.2,2.4),(x,6,3.5),lens=38); c.m('tencha',x-.05,7.0,.52,e=[(0,'alivio'),(1.2,'feliz')],num=0,b=('lados','saluda'),go=True,som=0,lejos=False)
def moto_oso(c,e,b='manub',H=None,**o): c.m('mateo',0,-2,.22+.015*math.sin(c.u*22),e=e,b=b,extra=lambda d,br,hc:d.mete(moto_f(c.t)),**o)
def oso_g(c,a=0): 
    def h(): d=oso_p(); [d.l([(-.62,.55+.16*k),(0,.50+.16*k),(.62,.55+.16*k)],.022,'#c9a14a') for k in(0,1)]; return d
    c.d(h,0,-1.6,.45+.02*math.sin(c.u*22+1),2.3,key='osog',girar=2.5*math.sin(c.u*3)+a,som=0)
@s_(Z,'L09')
def _(c): c.w.rueda_camino(c.t*9); c.pl(0,-2,1.95,4.5,.08,44,dz=-.2); oso_g(c); moto_oso(c,[(0,'sonrie'),(c.l(0,.5),'harto')],girar=1.5*math.sin(c.u*3))
def tel(d,br,on=True): x,y=br[1][1]; d.f(box(x-.075,y-.02,x+.075,y+.25).buffer(.012),'#2b2433',.012); d.f(box(x-.06,y+.01,x+.06,y+.23),'#9fdcff' if on else '#5b6076',0); mano(d,(x+.03,y+.0),90,True,0)
@s_(Z,'L10')
def _(c): c.pl(0,-2,1.6,2.1,.14); oso_g(c); j=.02*math.sin(c.u*50)*(c.u<.6); moto_oso(c,[(0,'asombro'),(.6,'abajo_'),(c.l(0,.55),'reojo')],b=('manub','mira'),mir=(.4,-1) if .5<c.u<c.l(0,.6) else None); c.d(lambda:tl_(c),.13+j,-2.1,.22+1.12,som=0,key='tl')
def tl_(c): d=Dib(.014); tel(d,[None,(0,(0,0),0)]); return d
@s_(Z,'L11')
def _(c):
    def ex(d): q=blob([(-.75,.62),(.75,.62),(.95,.10),(0,0),(-.95,.10)],5); d.f(q,'#fff1d6',som='#dcc39c',d=.05); [d.f(box(x-.05,-1,x+.05,1).intersection(q.buffer(-.003)),'#e0463c',0) for x in(-.7,-.42,-.14,.14,.42,.7)]; d.f(elip(1.15,1.0,.30,.29),'#fbf7ec',som='#cfd3de',d=.03); d.f(elip(1.15,1.0,.18,.17),'#e6ecf2',0); espuma(d,[(.95,.80,.09),(1.3,.78,.08),(1.12,.72,.10)]); d.l([(-.9,3.3),(-.75,3.1),(-.85,2.95)],.02,N)
    if c.u<1.3: c.cam((3.6,-6.4,1.7),(4.5,2,1.75),(3.9,-5.8,1.7),(4.5,2,1.65),lens=56); c.maq(an='triste' if c.u<.4 else 'habla',mira=(-.6,.0),parp=.3,x=4.6,y=2.0,esc=.72,extra=ex,girar=5+2*math.sin(c.u*8)); 0.4<c.u<1.2 and c.d(lineas(5,.2,.4,a0=20,a1=160),3.4,1.9,3.1); [c.d(lambda k=k:plp(5+3*k),3.35+2.5*k,1.8,0,1.2,key=('plp',k)) for k in range(2)]
    else: c.pl(0,-2,1.65,2.0,.1); oso_g(c); moto_oso(c,[(0,'asombro'),(c.l()-.1,'galan')],mir=(1.1,0) if c.u<c.l()+.4 else None)
def plp(n): 
    d=Dib(.015); [d.f(elip(.02*((k*7)%3-1),.05+.055*k,.22,.045),'#fbf7ec',som='#cfd3de',d=.015) for k in range(n)]; return d
@s_(Z,'L12')
def _(c): c.pl(0,-2,1.95,4.3,.10,44,dz=-.1); oso_g(c); moto_oso(c,[(0,'sonrie'),(1.6,'galan'),(2.4,'sonrie')],b=[(0,'manub'),(.4,('manub','saluda'))])
