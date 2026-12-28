import bpy
from mathutils import Euler,Matrix
"""Escenas de muestra de Alguien se robó mi casa. python escenas_c.py ESCENA salida.png ANCHO MUESTRAS (0 = solo revisar choques)"""
from cangrejo import *; from render import *
from sets import palmera; import base3; farolito=base3.farolito
def P(g,x,y,rz=0,z=0,cab=(0,0,0),oj=(0,0),cej=(0,0),bo=(.6,0),man=None):
    g.root.location=(x,y,z); g.root.rotation_euler[2]=R(rz); g.cab.rotation_euler=tuple(R(a) for a in cab); g.mira(*oj); g.cejas(*cej); g.boc(*bo)
    if man: g.mano(-1,man[0]); g.mano(1,man[1])
    return g
def gallo_(x,y,rz=0,e=.62,z=0): d=Domingo(); d.root.location=(x,y,z); d.root.rotation_euler[2]=R(rz); d.root.scale=(e,)*3; return d
# ---------- casas sueltas
def casa_suelta(L,H,col,sem=1,plan='vpv',e=1.,noche=False,flores=False,p=None):
    """la misma casa de la calle, completa y suelta; origen en el centro del frente, mira a -Y"""
    a=set(D.objects); AN_.ATRAS[0]=True; Casa(1,0,L,col,H,sem,noche,plan,flores); g=vac('CasaS',(0,0,0),p); q=vac('CasaSi',(0,0,0),g); [setattr(o,'parent',q) for o in set(D.objects)-a if o.parent is None and o not in(g,q)]
    q.rotation_euler[2]=R(90); q.location=(L/2,-(AN+AC),0); g.scale=(e,)*3; return g
# ---------- cama y durmientes
def telaC(n,c1,c2,k=5):
    def f():
        g=G(n); u=g.nd('ShaderNodeUVMap').outputs[0]; s=lambda i: g.rg(g.ma('SINE',g.ma('MULTIPLY',g.eje(u,i),tau*k)),-.15,.15); a=g.mz(s(0),c1,c2); b=g.mz(s(1),c1,c2); c=g.mz(.5,a,b); P_=g.nd('ShaderNodeTexCoord').outputs['Object']; g.fin(c,.95,g.bu(g.ru(P_,60,4),.5,.008)); return g.m
    return wm(n,f)
class Cama:
    """cabecera hacia +Y local. bulto: función (x,y)->alto extra de la cobija; hasta: y donde termina la cobija"""
    def __init__(s,x,y,rz=0,W=1.0,L=1.8,t=('#3f8f8a','#f3e6c8'),bulto=None,hasta=.12,p=None,z=0,almo=None):
        g=s.g=vac('CamaC',(x,y,z),p); g.rotation_euler[2]=R(rz); s.W,s.L=W,L; ma=AN_.mad('Cam','#6b4528','#9c6c42',.3)
        bl('CaC',(0,L/2,.56),(W+.10,.07,.90),ma,g,.03); poly('CaCo',[(-W/2-.05,0),(W/2+.05,0)]+[((W/2+.05)*cs(a),.20*sn(a)) for a in np.linspace(.12,math.pi-.12,12)],.07,ma,g,(0,L/2,1.0),b=.015); bl('CaP',(0,-L/2,.38),(W+.10,.07,.66),ma,g,.03); [bl('CaL',(q*(W/2+.01),0,.34),(.06,L,.16),ma,g,.02) for q in(-1,1)]; [bl('CaT',(q*(W/2+.02),k*L/2,.36 if k<0 else .5),(.10,.10,.76 if k<0 else 1.0),ma,g,.02) for q in(-1,1) for k in(-1,1)]
        bl('Colc',(0,0,.46),(W-.06,L-.10,.20),pinta('ColB','#efe6d2',.95),g,.08); esfera('Almo',*(almo or ((0,L/2-.30,.60),(W*.36,.21,.085))),pinta('AlmB','#fbf4e4',.95),g,nu=36,nv=20)
        s.v0=[];uv=[];K=70;J=46; y0=-L/2+.05
        for j in range(J):
            q=j/(J-1); Y=y0+(hasta-y0)*q
            for i in range(K):
                u=2*i/(K-1)-1; X=u*(W/2+.30); b=abs(X)-(W/2-.06); zz=.585+.010*sn(9*X+5*Y)+.008*sn(14*Y-3*X); xx=X
                if b>0: xx=math.copysign(W/2-.06+.115*min(1,b/.12),X); zz-=max(0,b-.03)*1.15; xx+=math.copysign(.014*sn(15*Y),X)
                elif bulto: zz=max(zz,.585+bulto(X,Y))
                s.v0.append((xx,Y,zz)); uv.append((u*W*.62,q*(hasta-y0)*.62))
        s.o=malla('Cobi',s.v0,rejilla(K,J,False),telaC('Tel'+t[0],*t),g,uv); k=s.o.modifiers.new('s','SOLIDIFY'); k.thickness=.03; k.offset=1
        # dobladillo claro
        s.fr=tubo('Dobl',[(s.v0[(J-1)*K+i][0],hasta,s.v0[(J-1)*K+i][2]+.018) for i in range(4,K-4,3)],.034,pinta('DobB','#fbf4e4',.95),g,nu=10)
def bulto_dormido(X,Y,a=.27,h=.42,y1=.35):   # cuerpo acostado: sube hacia el pecho
    k=max(0,1-(X/a)**2)**.5 if abs(X)<a else 0; return h*k*(.62+.38*ss(-.7,0,Y))*ss(-.86,-.62,Y)
def durmiente(x,y,rz,i,t,W=1.15,L=2.1,z=0,som=None):
    c=Cama(x,y,rz,W,L,t,lambda X,Y: bulto_dormido(X,Y,.49,.80),hasta=L/2-.80,z=z,almo=((0,L/2-.34,.585),(W*.38,.25,.045))); g=vecino(i,0,0,0,0,alto=1.0); g.root.parent=c.g; g.root.location=(0,L/2-1.68,1.01); g.root.rotation_euler=(R(-90),0,0); g.parp(1); g.boc(.5,.12,.05); [setattr(o,'hide_render',True) for q in g.br for o in(q[1].o,q[2],q[3])]; [setattr(o,'hide_render',True) for q in g.pi for o in(q[1].o,q[2])]; return c,g
def lia_cama(c,sienta=True):
    """Lía sentada en la cama, piernas debajo de la cobija (no existen)"""
    g=lia(); g.root.parent=c.g; g.root.location=(0,c.L/2-.60,.285); [setattr(o,'hide_render',True) for q in g.pi for o in(q[1].o,q[2])]; return g
def bulto_piernas(X,Y): return .20*(max(0,1-((abs(X)-.11)/.13)**2) if abs(abs(X)-.11)<.13 else (.55 if abs(X)<.11 else 0))**.6*ss(-.80,-.55,Y)
# ---------- muebles
def ropero(x,y,rz=0,p=None):
    g=vac('Ropero',(x,y,0),p); g.rotation_euler[2]=R(rz); m=pinta('RopV','#4d8c7c',.55,.2,3,.3); w,h,d=1.15,2.0,.55; bl('Rc',(0,0,h/2+.08),(w,d,h),m,g,.03); bl('Rt',(0,0,h+.12),(w+.12,d+.10,.09),madera('MadE','#c08548'),g,.03); poly('Rc2',[(-w*.42,0),(w*.42,0)]+[(w*.42*cs(a),.20*sn(a)) for a in np.linspace(.1,math.pi-.1,12)],.06,madera('MadE','#c08548'),g,(0,-d/2+.05,h+.16),b=.015)
    for s in(-1,1): bl('Rp',(s*w*.245,-d/2-.012,h/2+.12),(w*.45,.03,h-.24),pinta('RopV2','#6aa893',.55,.2,3,.3),g,.012); bl('Rp2',(s*w*.245,-d/2-.03,h*.66),(w*.30,.02,h*.40),m,g,.01); bl('Rp2',(s*w*.245,-d/2-.03,h*.26),(w*.30,.02,h*.26),m,g,.01); esfera('Rm',(s*.055,-d/2-.05,h*.52),.028,mat('Laton','#d9a441',.3,metal=.9),g,nu=12,nv=8); [bl('Rpa',(s*w*.42,t*d*.36,.05),(.09,.09,.12),madera('MadE','#c08548'),g,.01) for t in(-1,1)]
    return g
def repisa(x,y,rz=0,p=None,z=0,caracolito=False,patas=True,e=1.):
    """la repisa de Lía: una cosa de cada aventura (mundo-raro/repisa-de-lia.md)"""
    g=vac('Repisa',(x,y,z),p); g.rotation_euler[2]=R(rz); g.scale=(e,)*3; m=madera('MadR','#d3a066'); w=1.25; zt=.92
    for k in(.46,zt): bl('RpT',(0,0,k),(w,.30,.045),m,g,.012)
    for s in(-1,1): bl('RpL',(s*(w/2+.02),0,.58 if patas else .7),(.045,.32,1.16 if patas else .6),m,g,.012)
    q=zt+.025; la=pinta('EstD','#e8b437',.42,.12,4,.2)
    o=estrella((-.47,.0,q+.165),.165,la,g,(0,0,0)); o.name='RpE'
    mm=martillo(g,.62); mm.location=(-.17,.02,q+.0); mm.rotation_euler=(R(0),0,0); mm.rotation_euler=(R(180),0,0); mm.location=(-.17,.02,q+.222)
    b=boton((.13,.055,q+.165),.165,'#b5372c',(R(78),0,0),g)
    # medio cascarón dorado
    v=[];K=30;J=12;rr=random.Random(4); di=[.022*(1 if i%2 else -1)+rr.uniform(-.01,.01) for i in range(K)]
    for j in range(J):
        a=math.pi*(1-.56*j/(J-1))
        for i in range(K): f=tau*i/K; zz=cs(a)*.13+(di[i] if j==J-1 else 0); v.append((.115*sn(a)*cs(f),.115*sn(a)*sn(f),zz))
    ca=malla('RpC',v,rejilla(K,J),wm('CascD',lambda:(lambda h:(h.fin('#f5c04a',.3,h.bu(h.ru(h.P,30,4),.2,.004),Coat_Weight=.5),h.pon(h.b.inputs['Emission Color'],'#ff9a1f'),h.pon(h.b.inputs['Emission Strength'],.35),h.m)[-1])(G('CascD'))),g,None,True,(.40,-.02,q+.13)); s_=ca.modifiers.new('s','SOLIDIFY'); s_.thickness=.010
    if caracolito: caracol(g,(-.1,-.02,.62),.16)
    return g
def servilleta(d,e=.62):
    """servilleta de cuadros sobre el lomo del gallo: no toca plumas (queda a 1 cm)"""
    v=[];uv=[];N=22
    for j in range(N):
        for i in range(N):
            x=(i/(N-1)-.5)*.62; y=(j/(N-1)-.5)*.40; r=min(1,abs(x)/.31); v.append((x*(1-.18*r*r),y+.03,.275-.34*r**2.2-.02*sn(18*y)*r)); uv.append((x*1.6,y*1.6))
    o=malla('Serv',v,rejilla(N,N,False),telaC('TelServ','#d9463b','#fbf4e4',4),d.cu,uv); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.010; return o
# ---------- calle que baja al mar
LOTES=[(-1,-10,-4.4,'ocre',3.3,'vpv',1),(-1,-4.4,-1.2,'rosa',2.6,'pv',2),(-1,-1.2,4.4,'azul',3.4,'vpv',3),(-1,4.4,11.4,'crema',3.5,'vpvv',4),(1,-10,-4.0,'verde',3.3,'vpv',5),(1,-4.0,1.8,'mel',3.3,'vpv',6),(1,1.8,11.4,'rojo',3.7,'vvpvv',8)]
def suelo_lote(s,y0,y1):
    X=s*(AN+AC); g=wm('LoteT',lambda:RL.simple('LoteT','#a5875f','#c9ab7c',1.6,.97,None,.7,.03).m); o=bl('LoteS',(X+s*2.35,(y0+y1)/2,HA-.06),(4.7,y1-y0-.02,.14),g,None,.02); w=wm('LoteM',lambda:RL.simple('LoteM','#5e4a36','#7a6248',2.2,.6,None,.6,.02).m); bl('LoteH',(X+s*2.0,(y0+y1)/2,HA+.012),(3.7,y1-y0-.5,.012),w,None,.0)
def calle3(faltan=(),noche=False,torre=True,flores=(2,5)):
    empedrado(-11,13.5); [lajas(s,-11,13.5) for s in(-1,1)]; C={}
    for i,(s,a,b,c,h,p,se) in enumerate(LOTES):
        if i in faltan: suelo_lote(s,a,b)
        else: AN_.ATRAS[0]=True; C[i]=Casa(s,a,b,c,h,se,noche and i==6,p,flores=i in flores)
    if 2 not in faltan and 0 not in faltan: pass
    # tierra, monte y mar al fondo
    t=wm('TieM',lambda:RL.simple('TieM','#7d7a48','#a99a62',.35,.97,None,.6,.04).m)
    malla('SueloM',[(-90,-30,-.05),(90,-30,-.05),(90,19,-.05),(-90,19,-.05)],[(0,1,2,3)],t,None,None,False); mar_fondo(19,noche)
    me=RL.arbol_malla('ArbA',5,5.2,RL.hojas('HArb','#2f5a22','#5c8234','#7a8f3c',1500),RL.simple('TArb','#5b4a38','#7d6a52',5),.20,7000)
    for x,y,e in((-13,-4,1.1),(-15,1,1.3),(-12.5,7,1.),(-17,-9,1.4),(-20,6,1.5),(13.5,-5,1.2),(15,2,1.3),(18,9,1.5),(-23,-2,1.6),(12.6,8,1.)): RL.clon(me,(x,y,-.05),e,x)
    for x,y,e,k in((-7.5,15.5,1.25,2),(6.5,16.5,1.4,3),(-12,17.5,1.1,4),(15,15,1.2,5),(5.0,17.8,.80,7)): palmera(None,(x,y,-.05),e*1.15,k)
    if torre: C['torre'],C['camp']=campanario(None,(-1.2,19.5,-.05)); C['torre'].scale=(1.2,)*3
    return C
def mar_fondo(y0,noche=False):
    g=G('MarF'); P_=g.P; r=g.ru(g.esc(P_,(.35,1.3,1)),.9,8,.62); y=g.eje(P_,1); c=g.mz(g.rg(y,y0+2,y0+60),*(('#1d4a5e','#0b2338') if noche else ('#58b9b4','#1f7fa0'))); e=g.ma('MULTIPLY',g.rg(r,.60,.68),g.rg(y,y0+90,y0+6)); e=g.ma('MAXIMUM',e,g.rg(g.ma('ADD',y,g.ma('MULTIPLY',g.ru(P_,.5,4),2.4)),y0+2.9,y0+2.3)); g.fin(g.mz(e,c,'#f4f8f4' if not noche else '#8fa9bb'),g.rg(e,0,1,.10,.8),g.bu(r,.5,.12)); g.bruma(1800,'#c3d6e2' if not noche else '#1b2a50'); malla('MarF',[(-1500,y0,-.12),(1500,y0,-.12),(1500,2600,-.12),(-1500,2600,-.12)],[(0,1,2,3)],g.m,None,None,False)
# ---------- playa de noche
def zp(x,y): return .10*sn(x*.31+1)*cs(y*.27)+.05*sn(x*.9+y*.6)+.03*sn(y*1.7-x*.4)-.0*y
def playa(noche=True,y_mar=22.,hue=()):
    X=np.linspace(-46,46,260); Y=np.linspace(-14,40,190); v=[]; r=np.random.default_rng(3)
    for y in Y:
        for x in X:
            z=zp(x,y)-.10*max(0,y-(y_mar-5)); v.append((x,y,z))
    g=G('Arena'); P_=g.P; f=g.ru(P_,34,7,.7); on=g.ru(g.esc(P_,(1.,2.2,1)),1.5,6,.6,.8); c=g.mz(g.rg(g.ru(P_,.5,6),.35,.65),'#d9bf90','#ecd8ae'); c=g.mz(g.rg(f,.5,.72,0,.45),c,'#b3946a'); hm=g.rg(g.eje(P_,1),y_mar-4.2,y_mar-2.2); c=g.mz(hm,c,'#8c7350'); g.fin(c,g.ma('SUBTRACT',.95,g.ma('MULTIPLY',hm,.5)),g.bu(g.ma('ADD',g.ma('MULTIPLY',f,.35),on),.75,.05)); malla('ArenaP',v,rejilla(260,190,False),g.m); mar_fondo(y_mar-2.4,noche)
def huellas(P_):
    """puntitos: huella de patas de cangrejo, dos hileras"""
    m=mat('HueC','#6f583b',1); 
    for (x,y),(dx,dy) in P_:
        for s in(-1,1): esfera('Hue',(x-dy*s*.55+0,y+dx*s*.55,zp(x,y)-.018),(.075,.11,.03),m,None,(0,0,math.atan2(dy,dx)),nu=14,nv=8)
def cielo_noche(luna=(.30,1,.22),k=1.,r=70,ama=0.):
    w=D.worlds.new('WNo'); lib.S.world=w; w.use_nodes=True; t=w.node_tree; g=G.__new__(G); g.t=t; bg=next(x for x in t.nodes if x.type=='BACKGROUND'); d=g.nd('ShaderNodeTexCoord').outputs['Generated']; z=g.eje(d,2); c=g.mz(g.rg(z,-.02,.55),'#3f58a0','#0d1538'); L=V(luna).normalized(); dp=g.ma('MAXIMUM',g.nd('ShaderNodeVectorMath',{0:d,1:tuple(L)},operation='DOT_PRODUCT').outputs['Value'],0.); c=g.nd('ShaderNodeVectorMath',{0:c,1:g.nd('ShaderNodeVectorMath',{0:lin('#a9bdf0')[:3],3:g.ma('ADD',g.ma('MULTIPLY',g.ma('POWER',dp,60.),.40),g.ma('MULTIPLY',g.ma('POWER',dp,600.),.8))},operation='SCALE').outputs[0]},operation='ADD').outputs[0]
    e=g.rg(g.vo(d,170),.055,.02); e=g.ma('MULTIPLY',e,g.rg(g.ru(d,60,2),.52,.60)); c=g.mz(g.ma('MULTIPLY',e,g.rg(z,.10,.3)),c,(14,13.4,12,1))
    if ama: c=g.mz(ama,c,g.mz(g.rg(z,.0,.35),'#ffb27a','#7f9fd0'))
    t.links.new(c,bg.inputs[0]); bg.inputs[1].default_value=.62*k; q=esfera('LunaD',tuple(L*1500),r,mat('LunaD','#fff3d2',.5,em=5),nu=40,nv=24); q.visible_shadow=False; q.visible_diffuse=False; sol(tuple(-L),2.1*k,'#9fb4f5',2)
def zapato(x,y,rz,s,z=0,p=None):
    """el mismo zapato rojo de Lía, vacío"""
    g=vac('ZapL',(x,y,z),p); g.rotation_euler[2]=R(rz); b=pinta('Bota#d9552f','#d9552f',.45,.12); loft('ZpB',suaviza([(.012,.070,.115,-.035),(.03,.086,.133,-.036),(.07,.088,.132,-.034),(.105,.080,.108,-.014),(.135,.070,.078,.012),(.165,.068,.070,.020),(.185,.071,.073,.020)],26),b,g,34,tapa=False,exp=.86); loft('ZpI',[(.185,.071,.073,.020),(.190,.066,.068,.020),(.185,.060,.062,.020),(.13,.056,.058,.018),(.10,.054,.06,.01),(.10,.002,.002,.01)],mat('ZapD','#7a3a26',.9),g,34,tapa=False); loft('ZpS',[(.0,.080,.126,-.035),(.004,.090,.138,-.036),(.022,.090,.138,-.036),(.026,.082,.128,-.036)],pinta('SueZ','#f3e3c3',.8),g,34,exp=.86); tubo('ZpL',[(-.050,-.085,.122),(0,-.098,.138),(.050,-.085,.122)],.009,pinta('CorZ','#fbf4e4',.8),g,nu=7); return g
def descalza(g):
    for s,t,b in g.pi:
        b.data=b.data.copy(); b.data.materials[0]=g.P; b.scale=(.070,.110,.055)
        for i in range(4): esfera('Dedo_',(-.72+.46*i,-.92+.10*abs(i-1.2),-.10),(.30-.03*abs(i-(1.0)),.24,.42),g.P,b,nu=12,nv=8)
def carga_casa(c,h,z=.0,inc=0):
    """casa apoyada en el lomo del cangrejo c"""
    h.parent=c.cu; k=1/c.e; h.scale=tuple(k*q for q in h.scale); h.location=(0,.05,z+.325); h.rotation_euler=(R(inc),0,0); return h
# ================= escenas
def dia3(): luz_dia(1.05,40,168,.42,2.)
def e_lunes():
    """A02-A04: la cama en media calle, el lote vacío, las cosas en fila"""
    dia3(); C=calle3((1,)); t=('#3f8f8a','#f3e6c8')
    c=Cama(-1.12,-4.95,14,1.05,1.75,t,bulto_piernas,-.03,almo=((0,.755,.70),(.36,.075,.17))); g=lia_cama(c); g.cab.rotation_euler=(R(-2),0,R(8)); g.mira(.25,.1); g.cejas(1.2,-.7); g.boc(-.3,.45,.055); g.mano(-1,(-.32,-.24,.24),(-1,.3,-.4)); g.mano(1,(.32,-.24,.24),(1,.3,-.4))
    y=-3.0; ropero(-1.95,y+.75,14); mesa('#d98a3a',None,(-.28,y+.25,.02),(0,0,R(6)),(.95,.7,.74)); repisa(.98,y-.25,0,e=.92); silla('#3c6ea5',None,(1.90,y-.60,.02),(0,0,R(-8)),.95); olla(None,(2.30,y-1.08,.03),.44); maceta(2.42,y-1.55,.03,1.0,1)
    d=gallo_(1.52,-4.95,-16); servilleta(d); d.mira(-.5,.2); d.cab.rotation_euler=(R(-4),0,R(-10)); lata(None,(2.16,-5.15,.27),.225,.46,(R(-90),0,R(158)))
    cam((1.35,-10.9,1.75),(-.02,-2.2,1.42),44,(-.9,-4.8,1.1),7.1); return .42
def e_fila():
    """A04-A05: la repisa, Domingo tapado y la lata"""
    dia3(); calle3((1,)); y=-3.3
    ropero(-2.05,y+1.7,24); mesa('#d98a3a',None,(-1.12,y+1.0,.02),(0,0,R(14)),(.95,.7,.74)); repisa(-.22,y+.10,8); silla('#3c6ea5',None,(.82,y+.05,.02),(0,0,R(4)),.95); olla(None,(1.40,y-.25,.03),.56); maceta(1.86,y-.45,.03,1.05,1)
    d=gallo_(1.12,-4.75,-20,.62); servilleta(d); d.mira(-.7,0); d.cab.rotation_euler=(R(4),0,R(-30)); lata(None,(1.72,-4.85,.27),.225,.46,(R(-90),0,R(152)))
    g=P(lia(),-1.55,-4.35,52,cab=(10,0,10),oj=(.7,-.5),cej=(.8,-.6),bo=(.2,.12,.05),man=((-.34,-.06,.05),(.20,-.34,.28)))
    cam((.45,-8.2,1.30),(.02,-3.6,1.02),44,(.3,-4.2,.8),6.3); return .42
def farola_suelo(x,y,e=60): s=esfera('Fo',(x,y,.28),.07,mat('Llama','#ffb445',.5,em=14),None,nu=16,nv=10); punto((x,y,.42),e,'#ffa552',.12); toro('FoA',(x,y,.10),.10,.02,mat('Hierro','#57606e',.4,.1),None,nu=24,nv=8); cil('FoB',(x,y,.05),.11,.08,mat('Hierro','#57606e',.4,.1)); toro('FoT',(x,y,.44),.09,.02,mat('Hierro','#57606e',.4,.1),None,nu=24,nv=8); [tubo('FoV',[(x+.095*cs(a),y+.095*sn(a),.09),(x+.095*cs(a),y+.095*sn(a),.44)],.008,mat('Hierro','#57606e',.4,.1),nu=6) for a in(0,1.57,3.14,4.71)]; return s
def e_ladron():
    """D06-D08: el cangrejo con la casita de Lía en la espalda y la cobija todavía en la pinza"""
    cielo_noche((-.50,1,.42),1.5,62); calle3((0,1,2,3,4,5),True,True)
    t=('#3f8f8a','#f3e6c8'); c=Cama(-1.75,-5.6,46,1.05,1.75,t,bulto_piernas,-.03,almo=((0,.755,.70),(.36,.075,.17))); g=lia_cama(c); g.cab.rotation_euler=(R(-14),0,R(30)); g.mira(.9,.7); g.cejas(1.3,-.9); g.boc(-.5,.9,.06); g.mano(-1,(-.36,-.26,.40),(-1,.3,-.4)); g.mano(1,(.36,-.26,.40),(1,.3,-.4))
    durmiente(-4.55,-2.9,40,2,('#b5503c','#f0d9a8')); durmiente(-6.2,-.2,34,4,('#4a6fa0','#e6e0cf'))
    k=Cangrejo(3.7,rod=.12); k.root.location=(.95,1.4,.03); k.root.rotation_euler[2]=R(-14); k.mira(-.45,-.6); k.parp(-.02,.35); k.boc(-.7,.10); k.pinza(-1,(-.72,-.52,.18),(-.45,-.25,.86),30); k.pinza(1,(.60,-.62,-.12),(.30,-.75,.35),30)
    h=casa_suelta(3.4,2.6,'rosa',2,'pv',1.0); carga_casa(k,h,.0,-4)
    d=gallo_(.02,-6.0,24,.62,.03); d.cab.rotation_euler=(R(-22),0,R(26)); d.mira(.4,.7); pico(d,26); palas(d,32)
    for x,y,rz,e_ in((.75,-4.9,20,.55),(1.75,-5.6,-50,.62),(2.45,-4.6,80,.5),(1.5,-3.7,130,.45)): o=olla(None,(x,y,.03+.36*e_),e_); o.rotation_euler=(R(84),0,R(rz))
    farola_suelo(-.20,-3.6,170); farola_suelo(2.6,-3.1,150); spot((-1.0,-10.5,3.4),(-1.4,-5,1.0),760,'#ffd2a0',34,.4); spot((.5,-10,3.0),(1.0,1.2,3.4),1250,'#ffc68c',40,.6); spot((6,-5,8),(1.2,2.2,5),420,'#9fb8ff',46,.8); spot((-8,-4,6),(-3.6,2.6,.8),900,'#a9bcff',60,.8)
    area((3,-12,7),(1,-2,1),420,7,'#8fa6ee'); cam((.25,-12.4,1.25),(-.25,1.0,3.10),37,(-1.4,-5.4,1.1),7.1); return .85
def concha_rota(p,loc,e,rot=(R(62),0,0)): return caracol(p,loc,e,rot,True)
def e_playa():
    """E02-E05: las casas en fila y, enfrente, los cangrejos en fila"""
    cielo_noche((.16,1,.20),1.25,78); playa(True)
    xs=[(-13.6,5.6,3.5,'crema',4,'vpvv'),(-6.6,5.2,3.4,'azul',3,'vpv'),(-.4,4.6,3.3,'mel',6,'vpv'),(5.1,4.2,3.1,'verde',5,'pv'),(10.0,3.6,2.9,'ocre',1,'pv')]
    for i,(x,L,H,c,s,pl) in enumerate(xs): h=casa_suelta(L,H,c,s,pl,1.); y=12.4-.12*i; h.location=(x,y,zp(x,y)-.10)
    F=[(-8.0,3.3,None),(-3.45,2.15,con_tubo),(-.22,1.62,con_tinaco),(2.05,1.22,con_barril),(3.86,.90,con_olla),(5.10,.55,con_lata)]; K=[]
    for i,(x,e,f) in enumerate(F):
        y=3.6-.42*i; k=Cangrejo(e); f and f(k); k.root.location=(x,y,zp(x,y)-.02*e); k.root.rotation_euler[2]=R(8+2*i); k.mira(.25,-.25); k.parp(.0,.25 if i==0 else 0); K.append(k)
    k=K[0]; k.boc(-.8,.10); k.parp(.12,.5); k.mira(.5,-.7); k.pinza(-1,(-.44,-.62,-.20),(.45,-.75,.1),14); k.pinza(1,(.42,-.62,-.20),(-.45,-.75,.1),14); concha_rota(k.cu,(.17,.20,.66),.50)
    g=P(lia(),6.35,-1.1,152,cab=(-4,0,10),man=((-.34,-.10,.02),(.36,-.24,.30))); g.root.location[2]=zp(6.35,-1.1); b=P(berta(),8.05,.0,130,cab=(-4,0,10),man=((-.56,-.10,.05),(.56,-.10,.05))); b.root.location[2]=zp(8.05,.0); d=gallo_(5.25,-.75,160,.62); d.root.location[2]=zp(5.25,-.75)
    fa=farolito(g,1,(.36,-.27,.02),48); area((1,-9,8),(-1,4,1),1700,8,'#a9bcf6'); [punto((x-.2,9.6,1.6),46,'#ffb46a',.4) for x in(-13.6,-6.6,-.4,5.1,10.0)]
    cam((1.4,-10.2,2.3),(.18,5.5,3.05),34,(2,1.5,1),8); return .95
def e_zapatos():
    """F07-F09: Lía descalza, los zapatos en la arena, el grande mirándolos"""
    cielo_noche((-1.6,1,.16),1.0,60,.72); playa(True); k=Cangrejo(3.2); k.root.location=(.95,2.05,zp(.95,2.05)-.05); k.root.rotation_euler[2]=R(-14); k.mira(-.30,-.75); k.parp(.04,.35); k.boc(.25,.09); k.pinza(-1,(-.56,-.50,-.18),(-.25,-.8,.45),16); k.pinza(1,(.50,-.52,-.20),(-.1,-.8,.4),18); concha_rota(k.cu,(.17,.17,.68),.52,(R(20),0,R(14)))
    g=P(lia(),-1.10,-2.35,36,z=-.255,cab=(4,0,18),oj=(.55,.25),cej=(.6,-.7),bo=(.75,0),man=((-.36,.06,-.06),(.34,-.18,-.02))); g.root.location[2]+=zp(-1.1,-2.35); g.pie(-1,(-.17,-.50,.25),R(-10),R(-62)); g.pie(1,(.17,-.52,.25),R(10),R(-62)); descalza(g)
    zapato(.10,-3.55,30,-1,zp(.10,-3.55)+.012); zapato(.35,-3.46,24,1,zp(.35,-3.46)+.012)
    d=gallo_(-1.95,-1.75,48,.62); d.root.location[2]=zp(-1.95,-1.75); d.cab.rotation_euler=(R(-10),0,R(12))
    area((-4,-7,5),(0,-1,.6),330,4,'#ffc79a'); area((5,-3,6),(1,2,1),200,5,'#9fb4ff')
    cam((-.10,-6.9,1.0),(.10,.2,1.30),44,(-.6,-2.4,.8),5.6); return .9
def e_campana():
    """I06: el campanario sale a pasear al amanecer, con la fila detrás"""
    RL.cielo(7,20,.17,.55,1.05,2.,3.4,'#ffb066',col_nube=('#c98f96','#ffdcae'),tinte='#ffd9b8'); playa(False)
    k=Cangrejo(3.1,rod=.10); k.root.location=(-3.0,6.2,zp(-3,6.2)-.05); k.root.rotation_euler[2]=R(20); k.mira(.3,.1); k.parp(-.05,-.2); k.boc(1.0,.13); k.pinza(-1,(-.56,-.55,-.02),(-.35,-.55,.75),34); k.pinza(1,(.52,-.52,-.12),(.1,-.8,.5),24)
    t,ca=campanario(k.cu,(0,.86,-.30)); t.scale=(1/3.1,)*3; ca.rotation_euler[1]=R(14)
    f=[(3.2,2.05,'caracol'),(6.1,1.55,con_tubo),(8.35,1.15,con_tinaco),(10.1,.86,con_barril),(11.5,.62,con_olla)]
    for i,(x,e,q) in enumerate(f):
        y=6.9+.55*i; c=Cangrejo(e); c.root.location=(x,y,zp(x,y)-.02); c.root.rotation_euler[2]=R(20); c.mira(.2,.1); c.boc(1.,.13)
        caracol(c.cu,(.0,.10,.02),.98) if q=='caracol' else q(c)
    g=P(lia(),1.35,-2.6,166,cab=(-14,0,-4),man=((-.34,-.05,.04),(.44,-.12,.70))); g.root.location[2]=zp(1.35,-2.6); d=gallo_(-.05,-2.5,168,.62); q=lata(None,(-.05,-2.5,zp(-.05,-2.5)+.32),.33,.34,(R(180),0,0)); d.root.location[2]=zp(-.05,-2.5)+.12; [setattr(o,'hide_render',True) for _,p_ in d.pat for o in p_.children]
    area((3,-8,7),(0,2,2),420,7,'#ffd9b8')
    cam((2.1,-9.6,1.6),(.55,5,4.75),32,(-2,4,2),8); return .40
def choques_int():
    """dentro de cada cangrejo (pinzas, patas, ojos, concha) y dentro de cada cama (Lía o vecino contra cobija, almohada y madera)"""
    dg=bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update(); G_={}
    def arr(o):
        L=[]
        while o: L.append(o.name.split('.')[0]); o=o.parent
        return L
    for o in lib.S.collection.objects:
        if o.type!='MESH' or o.hide_render: continue
        L=arr(o); n=L[0]; ra=o
        while ra.parent: ra=ra.parent
        k=None
        if L[-1]=='Cang':
            if any(q in L for q in('CasaS','Campanario','Caracol','Lata','Barril','Tinaco','TuboC','Olla')): k='concha'
            elif any(q in L for q in('CPi','CFi','CMo')): k='pinza'
            elif 'COj' in L and n!='Ped': k='ojo'
            elif n=='CPa': k='pata'
            elif n in('Capa','Panz'): k='cuerpo'
            elif n=='CBr': k='brazo'
            elif n=='Ante_': k='antena'
        elif L[-1]=='CamaC': k='gente' if any(q in L for q in('Lia','Lialia')) or any(q.startswith('Vec') or q=='Lia' for q in L) else ('tela' if n in('Cobi','Dobl') else ('almohada' if n=='Almo' else 'madera'))
        if not k: continue
        e_=o.evaluated_get(dg); me=e_.to_mesh(); M=o.matrix_world; G_.setdefault((ra.name,k),[]).append((o.name,BVHTree.FromPolygons([M@v.co for v in me.vertices],[tuple(p.vertices) for p in me.polygons]))); e_.to_mesh_clear()
    ok={('cuerpo','pata'),('brazo','cuerpo'),('brazo','pinza'),('madera','tela'),('almohada','tela'),('almohada','madera'),('cuerpo','ojo'),('antena','cuerpo')}; K=list(G_)
    for i,a in enumerate(K):
        for b in K[i+1:]:
            if a[0]!=b[0] or tuple(sorted((a[1],b[1]))) in ok: continue
            h=[(n,m) for n,A in G_[a] for m,B in G_[b] if A.overlap(B)]
            if h: print('DENTRO',a[0],a[1],b[1],len(h),h[:5],flush=True)
def trenzas_libres(sep=.012):
    """gira cada trenza lo mínimo hasta que no toque brazos, manos, ropa, cama ni cobija; avisa si no puede"""
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); I=np.eye(4)
    def geo(o,M=None):
        e=o.evaluated_get(dg); me=e.to_mesh(); M=M or o.matrix_world; r=([M@v.co for v in me.vertices],[tuple(p.vertices) for p in me.polygons]); e.to_mesh_clear(); return r
    for g in lib.LIAS:
        ra=g.root
        while ra.parent: ra=ra.parent
        B=[]; e_=g.root.matrix_world.to_scale()[0]; ce=g.cab.matrix_world.translation
        for o in lib.S.collection.objects:
            if o.type!='MESH' or o.hide_render: continue
            L=[];q=o
            while q: L.append(q); q=q.parent
            if any(q.name.startswith('Tre') for q in L): continue
            n=o.name.split('.')[0]
            if g.cab in L and n!='Cab': continue
            v,c=geo(o)
            if L[-1] is not ra and min((a-ce).length for a in v[::max(1,len(v)//400)])>1.6*e_: continue
            B.append((n,BVHTree.FromPolygons(v,c)))
        for s,t in g.trenzas:
            H=[o for o in t.children if o.type=='MESH']; loc=[geo(o,o.matrix_basis) for o in H]; T0=t.rotation_euler.copy(); Pm=t.matrix_world@t.matrix_basis.inverted(); best=None
            alto=[sum(a.z for a in v)/len(v)<-.11 for v,_ in loc]
            for d,dx,dy in sorted((abs(x)+1.15*abs(y),x,y) for x in range(-64,65,6) for y in range(-12,61,6)):
                M=Pm@Matrix.Translation(t.location)@Euler((T0[0]+R(dx),T0[1]-s*R(dy),T0[2])).to_matrix().to_4x4(); k=0
                for (v,c),b in zip(loc,alto):
                    m=sum(v,V((0,0,0)))/len(v); x=BVHTree.FromPolygons([M@(m+(a-m)*(1+sep*12)) for a in v],c)
                    for n,y in B:
                        if n=='Cab' and not b: continue
                        k+=len(x.overlap(y))
                    if best and k>=best[0]: break
                if best is None or k<best[0]: best=(k,dx,dy)
                if k==0: break
            t.rotation_euler=(T0[0]+R(best[1]),T0[1]-s*R(best[2]),T0[2]); print('TRENZA',s,best,flush=True)
    bpy.context.view_layer.update()
if __name__=='__main__':
    q,sal,W,N=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); limpiar(); random.seed(1); lib.FALDA=True; ex=globals()['e_'+q](); trenzas_libres(); lib.S.world.cycles.sampling_method='MANUAL'; lib.S.world.cycles.sample_map_resolution=256
    (choques(),choques_int()) if N==0 else listo(sal,W,W*9//16,N,ex,'AgX - Punchy')
