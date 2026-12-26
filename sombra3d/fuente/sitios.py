"""Lugares de San Lucero (ciudad inventada): calle, bajo el puente, cuarto, comedor, colegio, callejón, casas sin techo."""
import calle as K, lib
from real import *
from lib import *
MAD=lambda n,c='#5a3a26':K.wm(n,lambda:K.mad(n,c)); PIN=K.pinta
VIGA=lambda n,c='#3c2717':K.wm(n,lambda:K.mad(n,c,'x'))
def L_(n,m,cajas,bev=0,p=None):
    l=Lote(); [l.caja(*c) for c in cajas]; o=l.sale(n,m,bev); o.parent=p; return o
def spot(loc,al,e,c,ang=50,r=.3,mezcla=.6):
    l=D.lights.new('Sp','SPOT'); l.energy=e; l.color=lin(c)[:3]; l.spot_size=R(ang); l.spot_blend=mezcla; l.shadow_soft_size=r; o=D.objects.new('Sp',l); lib.S.collection.objects.link(o); o.location=loc; o.rotation_euler=(V(al)-V(loc)).to_track_quat('-Z','Y').to_euler(); return o
def punto(loc,e,c,r=.1,p=None):
    l=D.lights.new('Pt','POINT'); l.energy=e; l.color=lin(c)[:3]; l.shadow_soft_size=r; o=D.objects.new('Pt',l); lib.S.collection.objects.link(o); o.location=loc; o.parent=p; return o
def noche(h='#1c2c5c',z='#040817',k=1.,estr=1.,rot=0.,luna=None,neb='#33508f'):
    """cielo de noche con degradado, estrellas y nubes finas"""
    w=D.worlds.new('WN'); lib.S.world=w; w.use_nodes=True; t=w.node_tree; g=G.__new__(G); g.t=t; bg=next(x for x in t.nodes if x.type=='BACKGROUND'); d=g.nd('ShaderNodeTexCoord').outputs['Generated']; zz=g.eje(d,2); col=g.mz(g.rg(zz,-.02,.55),h,z); nu=g.ma('MULTIPLY',g.rg(g.ru(g.esc(d,(1.6,1.6,5.)),1.7,7,.6,.4),.48,.72),g.rg(zz,.0,.12,0,.55)); col=g.mz(nu,col,neb)
    s=g.nd('ShaderNodeTexVoronoi',{'Vector':d,'Scale':150.}); q=g.ma('MULTIPLY',g.rg(s.outputs['Distance'],.075,.02),g.rg(g.eje(s.outputs['Color'],0),.80,.98)); e=g.nd('ShaderNodeVectorMath',{0:lin('#dfe8ff')[:3],3:g.ma('MULTIPLY',q,1.6*estr)},operation='SCALE').outputs[0]; col=g.nd('ShaderNodeVectorMath',{0:col,1:e},operation='ADD').outputs[0]; t.links.new(col,bg.inputs[0]); bg.inputs[1].default_value=k
def luna(loc,r=3.,c='#fff3d8',e=5.):
    g=G('LunaM'); P=g.nd('ShaderNodeTexCoord').outputs['Object']; m=g.ma('ADD',g.ma('MULTIPLY',g.rg(g.ru(P,1.6,5,.6),.42,.62),.45),.55); em=g.nd('ShaderNodeEmission',{0:c,1:g.ma('MULTIPLY',m,e)}); g.t.links.new(em.outputs[0],g.o.inputs[0]); o=esfera('Luna',loc,r,g.m); o.visible_diffuse=False; return o
def vid_noche(pr=.55,cal='#ffb45a'):
    """vidrio de noche: unas ventanas prendidas"""
    def f():
        g=G('VidT'); P=g.P; v=g.nd('ShaderNodeTexVoronoi',{'Vector':g.esc(P,(.30,.36,.34)),'Scale':1.}); q=g.eje(v.outputs['Color'],0); on=g.rg(q,1-pr,1-pr+.01); cu=g.rg(g.ru(g.esc(P,(1,1,.1)),6,3),.3,.7,.55,1.); g.fin('#0a0f16',.12,None,0,Specular_IOR_Level=.7); g.pon(g.b.inputs['Emission Color'],g.mz(g.eje(v.outputs['Color'],1),cal,'#ffd9a0')); g.pon(g.b.inputs['Emission Strength'],g.ma('MULTIPLY',g.ma('MULTIPLY',on,cu),2.6)); return g.m
    return K.wm('VidT',f)
VID0=K.vidrio
def iglesia(x,y,z,noche_=False,e=1.):
    """iglesia colonial blanca con dos campanarios, al final de la calle"""
    p=vac('Igl',(x,y,z)); p.scale=(e,)*3; K.W_.pop('MuIg',None); mu=K.muro('MuIg','#e9dfc8','#cfc2a6','#b9a27a',hz=1.2); no=PIN('HuecoIg','#0c0b0a',.95); C=[((0,2.,5.0),(8.4,6,10.0)),((0,-1.05,10.4),(5.6,.5,1.6)),((0,-1.05,11.6),(3.4,.5,1.2)),((0,-1.05,12.4),(1.4,.5,.8))]
    for s in(-1,1): C+=[((s*6.0,.6,6.5),(3.6,3.6,13.0)),((s*6.0,.6,13.2),(4.0,4.0,.4)),((s*6.0,.6,15.0),(2.9,2.9,3.6)),((s*6.0,.6,16.9),(3.3,3.3,.3))]
    for zz in(3.9,7.6,9.9): C.append(((0,-1.15,zz),(8.4,.35,.26)))
    for xx in(-3.7,-1.9,1.9,3.7): C.append(((xx,-1.2,3.7),(.42,.42,7.4)))
    L_('IglC',mu,C,.03,p); H=[((0,-1.10,1.7),(2.0,.2,3.4)),((0,-1.10,5.8),(1.3,.2,1.9))]
    for s in(-1,1): H+=[((s*6.,-1.22,15.),(1.1,.2,2.3)),((s*6.-s*1.46,.6,15.),(.1,1.1,2.3)),((s*6.,-1.22,8.),(.7,.1,1.4))]
    L_('IglH',no,H,0,p); [cil('IgA',(q[0],q[1],q[2]),q[3],.2,no,p,rot=(R(90),0,0),nu=24,bev=0) for q in((0,-1.10,3.4,1.0),(6,-1.22,16.1,.55),(-6,-1.22,16.1,.55),(0,-1.1,6.75,.65))]
    te=K.teja(); [loft('Cup',[(0,1.7,1.7,0),(.6,1.62,1.62,0),(1.3,1.25,1.25,0),(1.8,.6,.6,0),(2.0,.12,.12,0),(2.6,.10,.10,0)],te,p,20,loc=(s*6,.6,17.05)) for s in(-1,1)]
    for xx,zz in((0,12.8),(-6,19.6),(6,19.6)): L_('Cz',mu,[((xx,-1.05 if xx==0 else .6,zz+.6),(.14,.14,1.2)),((xx,-1.05 if xx==0 else .6,zz+.8),(.7,.14,.14))],0,p)
    if noche_: spot((x,y-9,z+.4),(x,y,z+8),2600,'#ffb868',70,.5); punto((x,y-1.8,z+2.8),260,'#ffb050',.3)
    return p
def barrio(x0,x1,y0,y1,n,z0,z1,sem=1,noche_=False):
    """casitas de colores en la ladera"""
    r=random.Random(sem); C={}; T=[];V_=[]
    for i in range(n):
        u=r.random(); y=y0+(y1-y0)*u; x=r.uniform(x0,x1); z=z0+(z1-z0)*u+r.uniform(-.8,.8); w,d,h=r.uniform(4,7),r.uniform(4,7),r.uniform(3,6.5); c=r.choice(('#d9c79a','#e0a090','#5fa8a0','#f2ead8','#e6b04a','#7aa04c','#cfd8d6','#c86f4a','#6f8fb5')); C.setdefault(c,[]).append(((x,y,z+h/2-2),(w,d,h+4))); T.append(((x,y,z+h+.08),(w+.5,d+.5,.16)))
        for k in range(r.randint(1,3)): V_.append(((x+r.uniform(-.35,.35)*w,y-d/2-.02,z+r.uniform(.3,.75)*h),(r.uniform(.6,1.),.08,r.uniform(.8,1.2))))
    for c,l in C.items(): L_('Ba'+c,K.wm('MuBa'+c,lambda c=c:simple('MuBa'+c,c,'#8d8272',.7,.95,1500 if not noche_ else None).m),l)
    L_('BaT',K.wm('LamBa',lambda:simple('LamBa','#a59c90','#7d4a30',.6,.6,1500 if not noche_ else None).m),T); L_('BaV',K.vidrio(),V_)
def volcan(y=900,alto=330,noche_=False,x=-60,c=('#5f7a4e','#8c8f78')):
    v=[];n=90;m=26
    for j in range(m):
        q=j/(m-1)
        for i in range(n): a=tau*i/n; rr=(1-q)**1.55*620+46; h=alto*q*(1+.0)+(-14*(q>.98)); v.append((x+rr*cs(a)*(1+.05*MN.noise(V((cs(a)*3,sn(a)*3,q*3)))),y+rr*sn(a),-10+h+16*MN.noise(V((cs(a)*4+q*3,sn(a)*4,q*5)))*(1-q)))
    g=simple('VolcM',c[0],c[1],.012,1.,900 if not noche_ else None,.6,3.) if not noche_ else simple('VolcM','#141d38','#1d2a4c',.012,1.); malla('Volc',v,rejilla(n,m),g.m)
def calle_sl(rap=False,no=False,trafico=True,focos=(1,1,1)):
    """la calle principal; no: de noche"""
    K.vidrio=vid_noche if no else VID0; C=K.calle(rap,False,trafico); K.vidrio=VID0; xc=(K.BI+K.BD)/2; L_('Plz',K.concreto_acera(),[((xc,72,-.28),(60,28,.30))]); iglesia(xc-.6,72,-.15,no); barrio(-60,70,95,190,95,2,34,3,no); volcan(900,330,no)
    if no:
        noche(); luna((-46,300,150),13.)
        for y,x in((8.2,K.BI-.27+1.75),(21,K.BD+.27-1.75),(30,K.BI-.27+1.75),(43,K.BD+.27-1.75)): spot((x,y,7.1),(x,y,0),1500,'#ffb765',128,.12,.8); setattr(esfera('Bomb',(x,y,7.12),.13,mat('BombM','#ffd9a0',.4,em=22)),'visible_shadow',False)
        sol((.35,-.5,-.75),.32,'#8fb0ff',3)
    else: cielo(47,238,.13,.55,1.0,5.2,5.4,'#ffdcae')
    return C
# ---------------- bajo el puente
def piedra(n='PiedraP',a='#6d675d',b='#9a9182'):
    def f():
        g=G(n); P=g.P; v=g.nd('ShaderNodeVectorMath',{0:g.esc(P,(1.,1.,1.9)),1:g.esc(g.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':1.1,'Detail':3}).outputs[1],(.35,.35,.35))},operation='ADD').outputs[0]; e=g.vo(v,2.5,'DISTANCE_TO_EDGE'); c=g.nd('ShaderNodeTexVoronoi',{'Vector':v,'Scale':2.5}); q=g.eje(c.outputs['Color'],0); col=g.mz(q,a,b); col=g.mz(g.rg(g.ru(P,5,7,.68),.45,.72,0,.6),col,'#3f3a33'); z=g.eje(P,2); mu=g.ma('MULTIPLY',g.rg(g.ru(P,1.4,6,.65),.45,.62),g.rg(z,2.2,.0,.1,1.)); col=g.mz(g.ma('MULTIPLY',mu,.75),col,'#4a5a2c'); j=g.rg(e,.05,.015); col=g.mz(j,col,'#2b2722'); mo=g.rg(z,.75,.2,0,.7); col=g.mz(mo,col,'#25231f'); return g.fin(col,g.rg(z,.2,1.,.45,.92),g.bu(g.ma('ADD',g.ma('MULTIPLY',g.rg(e,.0,.16),1.),g.ma('MULTIPLY',g.ru(P,16,6,.7),.25)),.9,.05)).m
    return K.wm(n,f)
def bajo_puente(rap=False):
    """arco de piedra sobre el río, visto desde la orilla; ciudad con luces al otro lado. Agua en z=-.35; orilla seca z=0 (x<1.2)"""
    K.W_.clear(); r=random.Random(3); st=piedra(); H=3.0; W=4.6; YA,YB=-1.0,7.0; xc=2.6   # arco: eje a lo largo de Y
    N=36; v=[]; pts=[(-20,9.),(-20,-1)]
    A=[(xc-W*cs(math.pi*i/N),H*0+.6+W*.82*sn(math.pi*i/N)) for i in range(N+1)]; perf=[(xc-W,-1.2)]+A+[(xc+W,-1.2)]
    v=[(x,y,z) for y in(YA,YB) for x,z in perf]; M=len(perf); F=[(i,i+1,M+i+1,M+i) for i in range(M-1)]; malla('ArcoI',v,F,st,None,None,False)
    for y,sg in((YA,1),(YB,-1)):                      # frentes
        v=[];F=[]
        for x,z in perf: v+=[(x,y,z),(x if abs(x-xc)<W*.999 else x,y,7.2)]
        F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(M-1)]; a=len(v); v+=[(-22,y,-1.2),(xc-W,y,-1.2),(xc-W,y,7.2),(-22,y,7.2),(xc+W,y,-1.2),(26,y,-1.2),(26,y,7.2),(xc+W,y,7.2)]; F+=[(a,a+1,a+2,a+3),(a+4,a+5,a+6,a+7)]; malla('Frente',v,F,st,None,None,False)
        l=Lote()
        for i in range(25): an=math.pi*(i+.5)/25; c=V((xc-(W+.22)*cs(an),y-sg*.06,.6+(W*.82+.22)*sn(an))); l.caja(c,(.515,.22,.62),Matrix.Rotation(-(math.pi/2-an)*-1 if False else (an-math.pi/2),3,'Y'))
        l.sale('Dov',K.conc('ConcD','#8a8172','#aaa08e'),.03); L_('Corn',K.conc('ConcD'),[((2,y,7.2),(48,.5,.35)),((2,y,8.1),(48,.22,.16))]); 
        l=Lote(); [l.caja((-20+.6*i,y,7.7),(.16,.16,.7)) for i in range(76)]; l.sale('Bal',K.conc('ConcD'),0)
    # río y orillas
    g=G('RioN').mueve(); P=g.P; g.fin('#0a1420',.06,g.bu(g.ma('ADD',g.ru(g.esc(P,(1.4,.5,1)),1.8,5,.6,.5),g.ma('MULTIPLY',g.ru(g.esc(P,(.3,.12,1)),1.,3),1.5)),.35,.10),0,Specular_IOR_Level=.8); malla('Rio',[(-30,-30,-.35),(40,-30,-.35),(40,120,-.35),(-30,120,-.35)],[(0,1,2,3)],g.m,None,None,False)
    ti=K.wm('OrillaM',lambda:(lambda w:w.fin(w.mz(w.rg(w.ru(w.P,1.6,7,.65),.35,.65),'#2e2a24','#5d5446'),w.rg(w.ru(w.P,1.1,5),.42,.58,.18,.95),w.bu(w.ru(w.P,14,7,.7),.7,.03)).m)(G('OrillaM'))); nx,ny=70,110; v=[]
    def ho(x,y): b=1.05+.35*sn(y*.8)+.15*sn(y*2.3); return .10*MN.noise(V((x*.7,y*.7,2)))-(ss(b-.5,b+.7,x))*.75
    global ORI; ORI=ho
    for j in range(ny):
        for i in range(nx): x=-8+11*i/(nx-1); y=-9+32*j/(ny-1); v.append((x,y,ho(x,y)))
    malla('Orilla',v,rejilla(nx,ny,False),ti); m=K.wm('RocaM',lambda:simple('RocaM','#4c4942','#7d776b',6.,.85,None,.6,.02).m); base=[]
    for k in range(6):
        o=esfera('Ro%d'%k,(0,0,0),1,m,nu=18,nv=12); [setattr(q,'co',q.co*(1+.28*MN.noise(q.co*1.4+V((k*7,0,0))))) for q in o.data.vertices]; o.hide_render=True; base.append(o.data)
    for i in range(170 if not rap else 90):
        x=r.gauss(1.15,.55) if r.random()<.75 else r.uniform(-3.,1.); y=r.uniform(-6,16); s=abs(r.gauss(0,.10))+.03; 
        if -2.6<x<.80 and -3.5<y<4.8 and s>.035: continue
        o=clon(r.choice(base),(x,y,ho(x,y)+s*.2),s,r.uniform(0,6),s*r.uniform(.5,.8))
    K.vidrio=vid_noche; barrio(-40,46,34,120,80,1.5,26,8,True); K.vidrio=VID0; volcan(900,330,True,40); noche('#22386e','#050a1c',1.1); 
    a=arbol_malla('KP',51,6.5,hojas('HojaN','#132414','#24401f','#2c4a26',9e9),simple('TrN','#2f2a24','#4a4238',6.),.20,9000 if rap else 18000,1.4,.3); [clon(a,(x,y,-.4),e,q) for x,y,e,q in((-9,17,1.1,0),(12,20,1.2,2),(9.5,15,.8,4),(-14,24,1.4,1))]
    return ho
def luz_puente():
    luna((9,150,44),6.5); sol((-.10,-.80,-.42),1.5,'#a9c4ff',1.5); area((6.5,13,5),(0,0,.6),900,5,'#7fa6ff'); area((-3.5,-5.5,3.6),(0,.5,.5),60,2.5,'#6f8ed8'); spot((-1.6,-3.6,6.6),(-.6,-.3,0),900,'#ffa850',62,.15,.9)
# ---------------- interiores
def tablas(n,c,an=.14,eje=0):
    def f():
        g=G(n); P=g.P; x=g.eje(P,eje); k=g.ma('DIVIDE',g.ma('ADD',x,50.),an); id_=g.ma('FLOOR',k); fr=g.ma('ABSOLUTE',g.ma('SUBTRACT',g.ma('FRACT',k),.5)); e=(1.2,14,14) if eje!=0 else (14,1.2,14); pv=g.nd('ShaderNodeVectorMath',{0:g.esc(P,e),1:g.nd('ShaderNodeCombineXYZ',{0:g.ma('MULTIPLY',id_,3.7),1:g.ma('MULTIPLY',id_,1.9),2:0.}).outputs[0]},operation='ADD').outputs[0]; ve=g.ru(pv,1,6,.65); rnd=g.nd('ShaderNodeTexWhiteNoise',{'W':id_},noise_dimensions='1D').outputs[0]; col=g.mz(g.rg(ve,.3,.7),c,g.mz(.40,c,'#caa374')); col=g.mz(g.ma('MULTIPLY',rnd,.35),col,'#2a1a10'); col=g.mz(g.rg(g.ru(P,2.,6),.5,.75,0,.5),col,'#2f241a'); j=g.rg(fr,.475,.490); col=g.mz(j,col,'#0f0a07'); return g.fin(col,g.rg(ve,.3,.7,.42,.70),g.bu(g.ma('SUBTRACT',g.ma('MULTIPLY',ve,.4),g.ma('MULTIPLY',j,1.5)),.6,.006)).m
    return K.wm(n,f)
def tela_(n,c,c2=None,e=26):
    def f(): g=G(n); P=g.nd('ShaderNodeTexCoord').outputs['Object']; k=c; 
    def f():
        g=G(n); P=g.nd('ShaderNodeTexCoord').outputs['Object']; k=c
        if c2: a=g.ma('SINE',g.ma('MULTIPLY',g.eje(P,0),e)); b=g.ma('SINE',g.ma('MULTIPLY',g.eje(P,1),e)); k=g.mz(g.rg(a,.55,.62),c,c2); k=g.mz(g.rg(b,.55,.62,0,.8),k,c2)
        return g.fin(k,.92,g.bu(g.ru(P,120,3),.35,.004)).m
    return K.wm(n,f)
def colcha(x,y,w,l,z,m,p=None,sem=1,bulto=0):
    """cobija con arrugas que cuelga a los lados"""
    nx,ny=60,70; v=[]
    for j in range(ny):
        for i in range(nx):
            u=-1+2*i/(nx-1); q=j/(ny-1); X=u*(w/2+.16); d=max(0,abs(X)-w/2); zz=z-min(.30,d*2.2)+.018*MN.noise(V((X*4,q*l*3.4,sem)))+.010*MN.noise(V((X*11,q*l*9,sem)))+bulto*math.exp(-((X/.22)**2+((q-.45)/.33)**2)); X2=math.copysign(min(abs(X),w/2+.035+.02*sn(q*40)*(d>.02)),X); v.append((x+X2,y+q*l,zz))
    return malla('Colcha',v,rejilla(nx,ny,False),m,p)
def puerta(x,y,rz,abre=0,c='#5b3420',h=2.15,w=.92):
    """puerta de tablero; bisagra en el origen, mide w hacia +X local"""
    p=vac('Pta',(x,y,0)); p.rotation_euler=(0,0,R(rz)); q=vac('PtaH',(0,0,0),p); q.rotation_euler=(0,0,R(abre)); m=MAD('MadP'+c,c); C=[((w/2,0,h/2),(w,.045,h))]; L_('Pt',m,C,.004,q); L_('Pt2',MAD('MadP2'+c,'#4a2a19'),[((w/2,s*.028,zz),(w*.62,.02,hh)) for s in(-1,1) for zz,hh in((.55,.70),(1.50,.95))],.008,q); esfera('Per',(w-.08,-.055,1.02),.032,mat('LatonP','#b98a3a',.3,metal=.9),q); esfera('Per',(w-.08,.055,1.02),.032,mat('LatonP','#b98a3a',.3,metal=.9),q); return q
def cuarto(ruina=False,cuna=False):
    """cuarto de Teo: x -2..2, y -2.4 (cámara)..1.9 (fondo), z 0..2.8. Cama a la izquierda del fondo, ventana al centro, puerta a la derecha (x=2)"""
    K.W_.clear(); mu=K.muro('MuCu','#4f7f86' if not cuna else '#b98a62','#3f6a72' if not cuna else '#9c6f4b','#e2d8c0',hz=1.0,peso=.5); X0,X1,Y0,Y1,H=-2.,2.,-3.2,1.9,2.8; O={}
    L_('Piso',tablas('PisoT','#6b4428'),[((0,-.65,-.05),(4.4,5.6,.10))]); vx0,vx1,vz0,vz1=-.10,1.0,1.00,2.15
    L_('ParF',mu,[(((X0+vx0)/2,Y1+.10,H/2),(vx0-X0,.20,H)),(((X1+vx1)/2,Y1+.10,H/2),(X1-vx1,.20,H)),(((vx0+vx1)/2,Y1+.10,vz0/2),(vx1-vx0,.20,vz0)),(((vx0+vx1)/2,Y1+.10,(H+vz1)/2),(vx1-vx0,.20,H-vz1))])
    py0,py1=-.35,.60; O['parI']=L_('ParI',mu,[((X0-.10,-.65,H/2),(.20,5.6,H))]); O['parD']=L_('ParD',mu,[((X1+.10,(Y0-.3+py0)/2,H/2),(.20,py0-Y0+.3,H)),((X1+.10,(py1+Y1+.2)/2,H/2),(.20,Y1+.2-py1,H)),((X1+.10,(py0+py1)/2,(H+2.2)/2),(.20,py1-py0,H-2.2))])
    if not ruina: L_('Techo',tablas('TechT','#4d3422',.22,1),[((0,-.65,H+.05),(4.4,5.6,.10))]); L_('Vig',VIGA('MadVx','#3c2717'),[((0,y,H-.07),(4.0,.14,.16)) for y in(-1.8,-.6,.6)],.01)
    L_('Zoc',MAD('MadZ','#e3dac6'),[((0,Y1-.012,.07),(4,.025,.14)),((X0+.012,-.65,.07),(.025,5.6,.14)),((X1-.012,(Y0+py0)/2,.07),(.025,py0-Y0,.14)),((X1-.012,(py1+Y1)/2,.07),(.025,Y1-py1,.14))])
    ma=MAD('MadM','#7a5333'); L_('MarV',ma,[((vx0,Y1-.02,(vz0+vz1)/2),(.08,.26,vz1-vz0+.16)),((vx1,Y1-.02,(vz0+vz1)/2),(.08,.26,vz1-vz0+.16)),(((vx0+vx1)/2,Y1-.02,vz1),(1.2,.26,.08)),(((vx0+vx1)/2,Y1-.05,vz0),(1.3,.34,.06)),(((vx0+vx1)/2,Y1+.06,(vz0+vz1)/2),(.045,.05,vz1-vz0)),(((vx0+vx1)/2,Y1+.06,1.62),(1.1,.05,.04))],.005)
    L_('MarP',ma,[((X1-.01,py0,1.1),(.24,.08,2.24)),((X1-.01,py1,1.1),(.24,.08,2.24)),((X1-.01,(py0+py1)/2,2.2),(.24,py1-py0+.1,.08))],.005); O['pta']=puerta(X1-.03,py1-.03,-90,0); L_('Pas',K.conc('ConcPas','#544638','#6b5a48'),[((X1+1.3,.1,-.05),(2.2,5,.1)),((X1+2.4,.1,1.4),(.1,5,2.9))])
    if cuna: return O
    # cama
    b=O['cama']=vac('Cama',(-1.28,.62,0)); mc=MAD('MadC','#6a4024'); L_('CamM',mc,[((0,0,.40),(1.12,2.24,.10)),((0,1.12,.62),(1.16,.07,1.05)),((0,-1.12,.56),(1.16,.07,.36))]+[((s*.53,t*1.12,.32 if t<0 else .56),(.09,.09,.80 if t<0 else 1.24)) for s in(-1,1) for t in(-1,1)],.012,b); L_('Colch',tela_('Colchon','#e8e2d2'),[((0,0,.52),(1.02,2.10,.17))],.05,b)
    O['colcha']=colcha(0,-1.06,1.02,1.62,.615,tela_('ColchaT','#a63a35','#e8c98a',21),b,2,0); al=esfera('Almo',(0,.80,.66),(.36,.20,.085),tela_('Almoh','#f1ece0'),b,nu=36,nv=20); 
    # mesa de noche, lámpara, dibujos
    q=O['mesita']=vac('Mesit',(-.42,1.55,0)); L_('Mes',mc,[((0,0,.52),(.46,.42,.04)),((0,0,.36),(.40,.36,.22))]+[((s*.18,t*.15,.25),(.04,.04,.50)) for s in(-1,1) for t in(-1,1)],.005,q); lampara(q,(0,0,.54),O)
    pa=mat('PapelD','#efe6cf',.9); ne=mat('TintaD','#15151c',.9); rg=random.Random(4)
    for i,(y,z) in enumerate(((-1.3,1.55),(-.75,1.72),(-.98,1.18),(-.35,1.38),(-1.75,1.80),(-1.62,1.25))): pp=vac('Dib',(X0+.012,y,z)); pp.rotation_euler=(R(rg.uniform(-5,5)),0,0); caja('DibP',(0,0,0),(.006,.34,.42),pa,pp,0); dibujo(pp,i,ne)
    L_('Alf',tela_('Alfo','#2f5d6b','#d9b36a',15),[((.55,-.55,.008),(1.7,1.5,.016))],.004)
    O['silla']=vac('SillaC',(1.35,1.45,0)); L_('SiM',mc,[((0,0,.45),(.42,.42,.04)),((0,.19,.75),(.42,.03,.10)),((0,.19,.93),(.42,.03,.10))]+[((s*.18,.18,.50),(.04,.04,1.0)) for s in(-1,1)]+[((s*.18,-.18,.22),(.04,.04,.44)) for s in(-1,1)],.006,O['silla'])
    return O
def dibujo(p,i,m):
    """dibujos de Teo: el animal que quisiera tener"""
    v=[(-.10,-.10),(-.10,.02),(-.13,.10),(-.09,.07),(-.05,.12),(-.04,.05),(.06,.03),(.12,.09),(.11,.0),(.10,-.10),(.06,-.10),(.05,-.03),(-.04,-.03),(-.06,-.10)]; e=.9+.12*(i%3); s=-1 if i%2 else 1; o=malla('Dbj',[(.005,s*a*e,b*e*1.15-.02) for a,b in v],[tuple(range(len(v)))[::s]],m,p,None,False); [tubo('Dl',[(.005,-.12,-.13-.012*k),(.005,.12,-.13-.012*k)],.0018,m,p,nr=2,nu=5) for k in range(2)]
def lampara(p,loc,O=None,on=True,c='#ffb861',e=13):
    b=vac('Lamp',loc,p); la=mat('LatonP','#b98a3a',.3,metal=.9); loft('LaB',suaviza([(0,.075,.075,0),(.02,.075,.075,0),(.04,.03,.03,0),(.13,.045,.045,0),(.20,.016,.016,0),(.26,.014,.014,0)],16),la,b,24); pm=mat('PantL'+str(id(b)),'#ffdca8',.8,em=2.4 if on else 0); loft('LaP',[(.22,.145,.145,0),(.40,.085,.085,0)],pm,b,30,tapa=False).visible_shadow=False; l=punto((0,0,.30),e if on else 0,c,.06,b)
    if O is not None: O['lamp']=(l,pm)
    return l,pm
def mira_cuarto(luna_=1.,lam=1.,O=None):
    """noche por la ventana"""
    noche('#2b4685','#0a1230',1.0); K.vidrio=vid_noche; barrio(-26,30,18,70,46,-4,12,5,True); K.vidrio=VID0; luna((10,120,46),6.); l=area((.45,2.5,2.3),(.2,-.8,0),95*luna_,1.0,'#8fb2ff',1.1); area((0,-3.0,2.3),(0,.5,1.0),13,2.4,'#6d86c8')
    if O and 'lamp' in O: O['lamp'][0].data.energy=13*lam; O['lamp'][1].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.4*lam
# ---------------- comedor
def comedor():
    """x -2.3..2.3, y -3..2, mesa en el origen. En la pared del fondo: tijeras de plata y placas"""
    K.W_.clear(); O={}; mu=K.muro('MuCo','#7d8a72','#66735e','#4a3a30',hz=1.05,peso=.5); L_('Piso',ladr_piso(),[((0,-.5,-.05),(4.8,5.4,.1))]); L_('ParF',mu,[((0,2.1,1.45),(4.8,.2,2.9))]); L_('ParI',mu,[((-2.4,-.5,1.45),(.2,5.4,2.9))]); L_('ParD',mu,[((2.4,-.5,1.45),(.2,5.4,2.9))]); L_('Techo',tablas('TechT','#4d3422',.22,1),[((0,-.5,2.95),(4.8,5.4,.1))]); L_('Vig',VIGA('MadVx','#3c2717'),[((0,y,2.80),(4.6,.16,.18)) for y in(-1.6,-.2,1.2)],.01)
    m=K.wm('MadMe',lambda:K.mad('MadMe','#7a4a2a','x')); L_('Mesa',m,[((0,0,.76),(1.9,1.0,.05)),((0,0,.70),(1.7,.82,.07))]+[((s*.84,t*.40,.36),(.08,.08,.70)) for s in(-1,1) for t in(-1,1)],.010)
    for x,rz in((-1.42,-90),(1.42,90)):
        p=vac('Sil',(x,0,0)); p.rotation_euler=(0,0,R(rz+180)); L_('SiM',m,[((0,0,.45),(.44,.44,.045)),((0,.20,.70),(.44,.03,.09)),((0,.20,.90),(.44,.03,.09)),((0,.20,1.07),(.46,.035,.08))]+[((s*.19,.20,.55),(.045,.045,1.1)) for s in(-1,1)]+[((s*.19,-.19,.22),(.045,.045,.44)) for s in(-1,1)],.006,p)
    ce=mat('Losa','#efe8d6',.25,coat=.5); az=mat('LosaA','#2d5f8a',.3,coat=.5)
    for s in(-1,1):
        x=s*.62; loft('Pla',[(.785,.06,.06,0),(.790,.105,.105,0),(.808,.135,.135,0),(.802,.120,.120,0),(.796,.09,.09,0),(.795,.0,.0,0)],ce,None,36,loc=(x,0,0),tapa=False); toro('PlaO',(x,0,.807),.130,.004,az); esfera('Arr',(x+.03,.03,.805),(.055,.045,.022),mat('ArrozM','#f6f0e0',.8,bump=.9,bumpe=220)); esfera('Fri',(x-.045,.0,.804),(.045,.040,.018),mat('FrijM','#3a1c16',.35)); tubo('Taj',[(x+.0,-.075,.803),(x+.04,-.065,.812),(x+.075,-.045,.803)],[.014,.018,.010],mat('TajM','#d9962f',.5)); loft('Vas',[(.785,.030,.030,0),(.88,.036,.036,0),(.882,.033,.033,0)],mat('VasoM','#a8d0d4',.05,alfa=.35),None,24,loc=(x-s*.16,.24,0))
    esfera('Can',(0,.02,.815),(.16,.11,.035),mat('Canasta','#b98a4e',.8,bump=.8,bumpe=60)); [esfera('Tor',(.02*k-.03,.01*k,.845+.006*k),(.085,.075,.008),mat('TortM','#e8d09a',.8,ruido=.3,bumpe=30),rot=(R(8*k-8),R(6),0)) for k in range(4)]
    # lámpara colgante
    la=mat('LamN','#23302f',.5,metal=.3); loft('Col',[(0,.20,.20,0),(.10,.12,.12,0),(.16,.04,.04,0),(.18,.02,.02,0)],la,None,36,loc=(0,0,1.86),tapa=False); esfera('Bmb',(0,0,1.88),.045,mat('BombC','#ffdf9f',.4,em=14)).visible_shadow=False; tubo('Cbl',[(0,0,2.04),(0,0,2.9)],.006,mat('CblN','#15120f',.7)); O['foco']=spot((0,0,1.93),(0,0,0),210,'#ffbe78',138,.06,.5); O['bmb']=mat('BombC')
    # aparador y lámpara de atrás (la que el papá apaga), del lado de Teo
    q=vac('Apa',(-2.02,.95,0)); L_('ApM',m,[((0,0,.45),(.50,1.3,.86)),((0,0,.90),(.54,1.36,.04))]+[((.252,t*.32,.48),(.02,.56,.66)) for t in(-1,1)],.008,q); lampara(q,(0,-.30,.92),O,True,'#ffb861',11)
    # trofeos: placas con siluetas y las tijeras
    pl=mat('Plata','#dfe6ef',.18,metal=1.); ng=mat('FelN','#15161c',.95); 
    for i,(x,z) in enumerate(((-1.25,1.95),(-.72,1.55),(.72,1.55),(1.25,1.95),(-1.30,1.35),(1.30,1.35))): L_('Pc',MAD('MadPl','#4a2c1a'),[((x,1.975,z),(.36,.04,.42))],.02); caja('PcI',(x,1.95,z+.03),(.28,.012,.28),ng,None,.004); caja('PcP',(x,1.95,z-.155),(.16,.012,.045),pl,None,.004); zz=(z+.03); silueta(x,1.940,zz,.12,i)
    L_('TiB',MAD('MadPl'),[((0,1.975,1.72),(.62,.04,1.05))],.03); caja('TiF',(0,1.95,1.72),(.52,.012,.94),mat('FelR','#5a1a22',.95),None,.01)
    return O
def silueta(x,y,z,e,i):
    fo=[[(-.8,-.8),(-.7,.2),(-1.,.7),(-.6,.55),(-.3,.9),(-.2,.3),(.6,.25),(1.,.8),(.8,-.8),(.5,-.8),(.4,-.2),(-.3,-.2),(-.5,-.8)],[(-.9,-.3),(-.3,.0),(0,.9),(.3,.1),(1.,.4),(.5,-.2),(.3,-.8),(0,-.4),(-.3,-.8),(-.3,-.35)],[(-.7,-.8),(-.8,.1),(-.4,.5),(-.5,1.),(-.1,.6),(.3,1.),(.3,.45),(.8,.1),(.8,-.8),(.5,-.8),(.3,-.1),(-.2,-.1),(-.4,-.8)]][i%3]; malla('Sil',[(x+a*e,y,z+b*e) for a,b in fo],[tuple(range(len(fo)))[::-1]],mat('Plata','#dfe6ef',.18,metal=1.),None,None,False)
def ladr_piso():
    def f():
        g=G('LadrP'); P=g.P; t=g.nd('ShaderNodeTexBrick',{'Vector':P,'Color1':'#7a4030','Color2':'#8f5540','Mortar':'#5d5046','Scale':1.,'Mortar Size':.006,'Brick Width':.26,'Row Height':.26,'Bias':0.},offset=0.); col=g.mz(g.rg(g.ru(P,3,6),.4,.75,0,.5),t.outputs[0],'#4a261a'); return g.fin(col,g.rg(g.ru(P,2,5),.35,.65,.22,.55),g.bu(g.ma('ADD',g.ma('MULTIPLY',t.outputs[1],-1.),g.ma('MULTIPLY',g.ru(P,20,4),.2)),.4,.006)).m
    return K.wm('LadrP',f)
# ---------------- colegio
def mosaico():
    """mosaico de cemento, rojo y crema con flor"""
    def f():
        g=G('Mosai'); P=g.P; e=.40; ax=lambda k:g.ma('SUBTRACT',g.ma('FRACT',g.ma('DIVIDE',g.ma('ADD',g.eje(P,k),80.),e)),.5); x,y=ax(0),ax(1); r=g.ma('SQRT',g.ma('ADD',g.ma('MULTIPLY',x,x),g.ma('MULTIPLY',y,y))); an=g.ma('ARCTAN2',y,x); pe=g.ma('ADD',.27,g.ma('MULTIPLY',g.ma('COSINE',g.ma('MULTIPLY',an,4.)),.12)); fl=g.rg(g.ma('SUBTRACT',r,pe),.012,-.012); ce=g.rg(r,.085,.07); mx=g.ma('MAXIMUM',g.ma('ABSOLUTE',x),g.ma('ABSOLUTE',y)); es=g.rg(g.ma('SUBTRACT',g.ma('ADD',g.ma('ABSOLUTE',x),g.ma('ABSOLUTE',y)),.80),-.01,.01); col=g.mz(fl,'#e6d8b8','#a13d2c'); col=g.mz(ce,col,'#d9a441'); col=g.mz(es,col,'#2f5f5a'); j=g.rg(mx,.488,.494); col=g.mz(j,col,'#6d6253'); col=g.mz(g.rg(g.ru(P,1.3,7,.65),.42,.72,0,.45),col,'#7a6a55'); return g.fin(col,g.rg(g.ru(P,2.4,6),.35,.65,.16,.5),g.bu(g.ma('ADD',g.ma('MULTIPLY',j,-1.),g.ma('MULTIPLY',g.ru(P,30,4),.15)),.3,.004)).m
    return K.wm('Mosai',f)
def colegio(rap=False):
    """corredor con arcos hacia el patio (x>1.6) y puertas de aulas (x=-1.8). Corre en Y"""
    K.W_.clear(); Y0,Y1=-5,22; mu=K.muro('MuEs','#f1e6cc','#ddcfac','#2f6f6a',hz=1.25,peso=.6); L_('Piso',mosaico(),[((-.1,(Y0+Y1)/2,-.05),(4.0,Y1-Y0,.1))]); pue=[(1.2,2.3),(5.4,6.5),(9.6,10.7),(13.8,14.9)]; C=[]; y=Y0
    for a,b in pue: C.append(((-1.9,(y+a)/2,1.75),(.2,a-y,3.5))); C.append(((-1.9,(a+b)/2,2.95),(.2,b-a,1.1))); y=b
    C.append(((-1.9,(y+Y1)/2,1.75),(.2,Y1-y,3.5))); C.append(((-.1,Y1+.1,1.75),(4.,.2,3.5))); L_('ParE',mu,C); ma=MAD('MadE','#2f5a52'); L_('PtE',ma,[((-1.86,(a+b)/2,1.2),(.05,b-a,2.4)) for a,b in pue]+[((-1.82,a+(b-a)*q,z),(.03,(b-a)*.36,h)) for a,b in pue for q in(.27,.73) for z,h in((.6,.8),(1.7,1.1))],.006)
    # arcada
    paso=3.0; W=1.18; N=20; st=K.muro('MuAr','#e9dcbd','#d2c39c','#b08a58',hz=.5,peso=.6); v=[];F=[]; xa,xb=1.62,1.98
    for k in range(9):
        yc=Y0+1.2+paso*k; per=[(yc-W,0)]+[(yc-W*cs(math.pi*i/N),1.95+W*.78*sn(math.pi*i/N)) for i in range(N+1)]+[(yc+W,0)]; a=len(v); M=len(per)
        for x in(xa,xb): v+=[(x,y,z) for y,z in per]
        F+=[(a+i,a+i+1,a+M+i+1,a+M+i) for i in range(M-1)]
        for x in(xa,xb):
            a=len(v); v+=[(x,y,z) for y,z in per]+[(x,max(yc-paso/2,min(yc+paso/2,y)) ,3.5) for y,z in per]; F+=[(a+i,a+i+1,a+M+i+1,a+M+i) for i in range(M-1)]; b=len(v); v+=[(x,yc-paso/2,0),(x,yc-W,0),(x,yc-W,3.5),(x,yc-paso/2,3.5),(x,yc+W,0),(x,yc+paso/2,0),(x,yc+paso/2,3.5),(x,yc+W,3.5)]; F+=[(b,b+1,b+2,b+3),(b+4,b+5,b+6,b+7)]
    malla('Arcad',v,F,st,None,None,False); L_('ArBa',K.conc('ConcD','#a89b84','#c4b79e'),[((1.8,Y0+1.2+paso*k-paso/2,z),(.50,.76,h)) for k in range(10) for z,h in((.10,.20),(1.95,.14))],.02); L_('Muret',st,[((1.8,Y0+1.2+paso*k,.30),(.30,2*W,.60)) for k in range(9) if k not in(1,)]); L_('MurT',K.conc('ConcD'),[((1.8,Y0+1.2+paso*k,.63),(.42,2*W,.07)) for k in range(9) if k not in(1,)],.01)
    L_('TechE',tablas('TechT','#5a3d28',.22,1),[((-.1,(Y0+Y1)/2,3.55),(4.4,Y1-Y0,.1))]); L_('VigE',VIGA('MadVx','#4a301d'),[((-.1,Y0+.7+1.5*k,3.42),(3.9,.15,.18)) for k in range(18)],.01)
    # letrero y carteles
    rot=mat('RotCo','#fff',.6,img='tex/r_colegio.png'); 
    plano('Banda',(-.1,3.2,2.78),2.6,.50,rot); tubo('Cb',[(-1.4,3.2,3.05),(-1.4,3.2,3.4)],.006,K.fe(),nr=2); tubo('Cb',[(1.2,3.2,3.05),(1.2,3.2,3.4)],.006,K.fe(),nr=2)
    for i,(y,z) in enumerate(((-.6,1.75),(3.8,1.7),(8.1,1.72),(12.2,1.7))): malla('Afi',[(-1.79,y-.32,z-.45),(-1.79,y+.32,z-.45),(-1.79,y+.32,z+.45),(-1.79,y-.32,z+.45)],[(0,1,2,3)],mat('Af%d'%(i%2),'#fff',.7,img='tex/af%d.png'%(i%2)),None,[(0,0),(1,0),(1,1),(0,1)],False)
    # patio
    pa=K.wm('PatioM',lambda:simple('PatioM','#a89878','#c9b996',.8,.95,None,.4,.02).m); L_('Pat',pa,[((14,8,-.14),(24.,46,.12))]); h1=hojas('HojaE','#2f5218','#5d8a2c','#86a03a'); T=arbol_malla('AE',51,6.0,h1,simple('TrE','#5f5245','#877a69',6.),.18,int(22000*(.4 if rap else 1)),1.3,.36); [clon(T,(x,y,-.1),e,q) for x,y,e,q in((7,4,1.,0),(9,13,1.2,2),(6.5,20,.9,4),(13,0,1.1,1))]
    L_('EdF',mu,[((25,8,3.2),(2,50,6.6))]); L_('EdV',K.vidrio(),[((23.98,-12+3.2*k,z),(.06,1.3,1.3)) for k in range(13) for z in(1.8,4.8)]); cielo(38,70,.13,.5,1.,2.2,5.6,'#ffe0b0')
    area((-.1,-3.4,3.1),(0,1.5,1.0),70,2.4,'#fff1dc')
# ---------------- callejón
def callejon():
    """angosto, x -1.25..1.25, corre en Y; tres focos en y=1.2, 4.2, 7.2; gradas al fondo"""
    K.W_.clear(); O={}; m1=K.muro('MuCa','#b5673f','#94502f','#3f3a36',hz=.9); m2=K.muro('MuCb','#4f8a86','#3f716e','#e0d6bf',hz=1.1); Y0,Y1=-6,11.5
    L_('PI',m1,[((-1.75,(Y0+Y1)/2,2.7),(1.,Y1-Y0,5.6))]); L_('PD',m2,[((1.75,(Y0+Y1)/2,2.3),(1.,Y1-Y0,4.8))]); g=K.wm('AdoqM',lambda:adoquin()); L_('Pis',g,[((0,(Y0+Y1)/2,-.05),(2.6,Y1-Y0,.1))]); co=K.conc('ConcG','#7d7466','#a0968a'); L_('Gra',co,[((0,Y1+.15+.32*k,.09+.18*k),(2.6,.36,.18+.0)) for k in range(12)]+[((0,Y1+.15+.32*k+.3,.0+.18*k),(2.6,.4,.18)) for k in range(12)],.01)
    K.vidrio=vid_noche; barrio(-14,14,17,45,16,2.5,9,2,True); K.vidrio=VID0; ma=MAD('MadCa','#40566b'); L_('PtC',ma,[((-1.235,2.4,1.05),(.05,.95,2.1)),((1.235,5.4,1.05),(.05,.95,2.1)),((-1.235,8.4,1.05),(.05,.95,2.1))],.01); L_('VeC',vid_noche(.3),[((-1.24,5.4,2.9),(.04,.9,1.0)),((1.24,2.4,2.8),(.04,.9,1.0)),((1.24,8.2,2.8),(.04,.9,1.0))]); L_('VeM',MAD('MadM','#7a5333'),[((s*1.22,y+dy,z+dz),(.08,a,b)) for s,y,z in((-1,5.4,2.9),(1,2.4,2.8),(1,8.2,2.8)) for dy,dz,a,b in((-.46,0,.06,1.1),(.46,0,.06,1.1),(0,.52,1.,.06),(0,-.52,1.05,.08),(0,0,.03,1.))],.004)
    l=Lote(); r=random.Random(5)
    for k in range(5): z=3.6+.25*k; a=V((-1.25,r.uniform(-3,9),z)); b=V((1.25,r.uniform(-3,9),z-.3)); q=[a+(b-a)*t+V((0,0,-.25*(1-(2*t-1)**2))) for t in np.linspace(0,1,9)]; [l.barra(q[i],q[i+1],.010,5) for i in range(8)]
    l.sale('CbC',PIN('CableN','#161514',.6)); O['f']=[]
    for i,y in enumerate((1.2,4.2,7.2)):
        s=-1 if i%2==0 else 1; tubo('Brz',[(s*1.24,y,2.72),(s*.95,y,2.85),(s*.80,y,2.74)],.014,K.fe(),nr=12); loft('Pan',[(0,.15,.15,0),(.07,.09,.09,0),(.11,.02,.02,0)],mat('PanC','#2c4a44',.5),None,24,loc=(s*.80,y,2.62),tapa=False); m=mat('BoC%d'%i,'#ffdf9f',.4,em=18); esfera('Bo',(s*.80,y,2.62),.05,m).visible_shadow=False; O['f'].append((spot((s*.80,y,2.66),(s*.35,y,0),330,'#ffa648',140,.05,.6),m))
    L_('Caj',MAD('MadK','#8a6238'),[((.92,3.6,.22),(.5,.6,.44)),((.95,3.55,.62),(.42,.45,.36)),((-.98,6.8,.25),(.42,.5,.5))],.01); loft('Bote',[(0,.24,.24,0),(.03,.26,.26,0),(.75,.29,.29,0),(.78,.31,.31,0),(.80,.29,.29,0),(.88,.05,.05,0)],K.lamina('LamB','#8f9a98','#6f7876'),None,26,loc=(.88,-.2,0)); noche('#24407c','#070d22',1.05); luna((-14,130,62),6.); area((.3,12.5,5.5),(0,2,.5),230,2.2,'#7fa4ff'); area((0,-5.4,3.2),(0,.4,1.),26,2.,'#6f8ed8'); return O
def adoquin():
    g=G('AdoqM'); P=g.P; t=g.nd('ShaderNodeTexBrick',{'Vector':P,'Color1':'#56524b','Color2':'#746d62','Mortar':'#24211d','Scale':1.,'Mortar Size':.010,'Brick Width':.22,'Row Height':.13,'Bias':0.}); col=g.mz(g.rg(g.ru(P,2.4,7,.65),.42,.72,0,.6),t.outputs[0],'#2b2822'); ch=g.rg(g.ru(P,.75,4),.52,.60); col=g.mz(g.ma('MULTIPLY',ch,.6),col,'#101317'); return g.fin(col,g.rg(ch,0,1,.75,.05),g.bu(g.ma('MULTIPLY',g.ma('SUBTRACT',g.ma('MULTIPLY',g.ru(P,22,5),.4),t.outputs[1]),g.ma('SUBTRACT',1.,g.ma('MULTIPLY',ch,.85))),.8,.012)).m
# ---------------- casas sin techo
def ruinas(rap=False):
    """cuadra destrozada, de noche: paredes en pie, techos arrancados, tejas en la calle. La casa del centro (x -2..2, y 0..4) tiene una camita adentro"""
    K.W_.clear(); r=random.Random(9); noche('#3a2f55','#0a0a1c',1.0); cols=[('MuR0','#d9a66a','#b5834c'),('MuR1','#6fa39c','#54857f'),('MuR2','#e6d8ba','#c7b793'),('MuR3','#c4705a','#a05542')]; ti=K.wm('CalleR',lambda:adoquin()); L_('PisR',ti,[((0,-10,-.05),(60,20,.1)),((0,14,-.06),(60,28,.1))]); T=[];Vg=[]
    def roto(x0,x1,y,h,m,eje=0,n=26):
        """pared con el borde de arriba quebrado"""
        v=[];F=[]; g_=.11; k=r.uniform(0,9)
        for i in range(n+1): u=x0+(x1-x0)*i/n; z=h+.55*MN.noise(V((u*.9+k,y,3)))+.22*MN.noise(V((u*3.1+k,y,7)))+(.10 if i%2 else 0); 
        P=[(x0+(x1-x0)*i/n,h+.55*MN.noise(V(((x0+(x1-x0)*i/n)*.9+k,y,3)))+.22*MN.noise(V(((x0+(x1-x0)*i/n)*3.1+k,y,7)))+(.08 if i%2 else 0)) for i in range(n+1)]
        for u,z in P:
            for q in(-g_,g_):
                for zz in(0,z): v.append((u,y+q,zz) if eje==0 else (y+q,u,zz))
        for i in range(n): a=4*i; F+=[(a,a+4,a+5,a+1),(a+2,a+3,a+7,a+6),(a+1,a+5,a+7,a+3)]
        F+=[(0,1,3,2),(4*n,4*n+2,4*n+3,4*n+1)]; malla('Rot',v,F,m,None,None,False)
    xs=[-14.5,-9.2,-4.6,4.6,9.4,14.8]
    mm=[K.muro(*c,zoc='#5c4a3a',hz=.8) for c in cols]
    for i,(a,b) in enumerate(((-14.5,-9.4),(-9.1,-4.4),(4.4,9.1),(9.4,14.5))):
        m=mm[i%4]; c=(a+b)/2; roto(a,c-.55,0,2.7,m); roto(c+.55,b,0,2.7,m); roto(a,b,4.2,2.9,m); roto(0,4.2,a,2.8,m,1); roto(0,4.2,b,2.8,m,1); Vg.append((a,b))
    m=mm[1]; roto(-2.2,.3,0,1.15,m); roto(1.3,2.2,0,2.2,m); roto(-2.2,2.2,4.2,2.8,m); roto(0,4.2,-2.2,2.5,m,1); roto(0,4.2,2.2,2.6,m,1)
    ma=VIGA('MadVx','#3c2717'); l=Lote()
    for k in range(34):
        x=r.uniform(-13,13); y=r.uniform(-3.6,-.4); 
        if abs(x)<2.6: continue
        a=r.uniform(0,3); l.barra((x-cs(a)*1.1,y-sn(a)*.5,.08),(x+cs(a)*1.1,y+sn(a)*.5,.08+r.uniform(0,.9)),.055,6)
    for a,b in Vg: [l.barra((a+(b-a)*q,.0,2.6),(a+(b-a)*q+r.uniform(-.7,.7),r.uniform(1.4,3.9),r.uniform(1.6,3.6)),.06,6) for q in(.2,.45,.7,.9)]
    l.sale('VigR',ma); te=K.teja(); v=[];F=[]
    for k in range(900 if not rap else 450):
        x=r.uniform(-14,14); y=-abs(r.gauss(0,1.5))-.15; 
        if abs(x)<1.9 and y>-1.4: continue
        a=len(v); M=Euler((r.uniform(-.5,.5),r.uniform(-.5,.5),r.uniform(0,6))).to_matrix(); c=V((x,y,.05+max(0,.25-abs(y)*.15)*r.random()))
        for i in range(5):
            for s in(0,1): an=math.pi*i/4; v.append(c+M@V((.075*cs(an),.16*(2*s-1),.055*sn(an))))
        F+=[(a+2*i,a+2*i+2,a+2*i+3,a+2*i+1) for i in range(4)]
    o=malla('TejR',v,F,te,None,None,False); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.014
    # camita adentro
    b=vac('CamR',(-.6,2.6,0)); L_('CRm',MAD('MadC','#6a4024'),[((0,0,.34),(.92,1.7,.08)),((0,.85,.55),(.96,.06,.85)),((0,-.85,.35),(.96,.06,.50))],.01,b); L_('CRc',tela_('Colchon','#e8e2d2'),[((0,0,.44),(.84,1.6,.14))],.04,b); colcha(0,-.8,.84,1.2,.52,tela_('ColR','#3f6f9a','#e8d9a8',24),b,5); esfera('Alm',(0,.62,.56),(.28,.16,.07),tela_('Almoh','#f1ece0'),b)
    K.vidrio=vid_noche; barrio(-46,46,22,80,60,.5,16,6,True); K.vidrio=VID0; volcan(900,330,True,20); luna((-30,190,84),9.,'#ffd9b0'); return b
