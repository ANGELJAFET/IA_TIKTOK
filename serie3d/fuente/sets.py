from lib import *
rng=random.Random(7)
def pr(i): return mat(f'Pr{i}','#fff',.45,coat=.2,img=f'tex/prod{i}.png')
def lata(i,x,y,z,r,h): 
    loft('Lata',[(0,r,r,0),(h,r,r,0)],pr(i),None,28,False,(1,1/h),loc=(x,y,z),rot=(0,0,R(90))); 
    for q in(0,1): cil('LataT',(x,y,z+h*q),r*1.02,.008,mat('Lam','#cfd3d8',.25,metal=.9),bev=.002)
def cajap(i,x,y,z,w,h,d=.09):
    c=['#60301c','#f0f0e8','#961e28','#face3c','#286eb4','#f8e296','#46aabe','#e66e32'][i]; caja('Cj',(x,y,z+h/2),(w,d,h),mat(f'CjM{i}',c,.5),None,.006)
    malla('CjF',[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],pr(i),None,[(0,0),(.5,0),(.5,1),(0,1)],False,(x,y-d/2-.0015,z+h/2))
def frasco(x,y,z,r,h,c,tapa='#d8433b'):
    cil('Dul',(x,y,z+h*.40),r*.90,h*.76,mat('D'+c,c,.35,coat=.5,bump=.9,bumpe=55)); cil('Fr',(x,y,z+h/2),r,h,mat('Vidrio','#eaf6f8',.05,coat=1,alfa=.16)); cil('Ft',(x,y,z+h+.012),r*.92,.035,mat('Tp'+tapa,tapa,.4,coat=.3))
def bolsa(i,x,y,z,e=1,rz=0):
    v=[];uv=[];N,Q=9,12; w,h=.15*e,.20*e
    for j in range(Q):
        for k in range(N): u,q=k/(N-1),j/(Q-1); b=.030*e*(sn(math.pi*u)*sn(math.pi*q))**.6 if 0<u<1 and 0<q<1 else 0; v.append(((u-.5)*w,-b,(q-.5)*h)); uv.append((u,q))
    malla('Bol',v,rejilla(N,Q,False),mat(f'Chu{i}','#fff',.28,coat=.6,img=f'tex/chu{i}.png'),None,uv,True,(x,y,z),(R(4),0,rz))
def botella(x,y,z,c,e=1):
    loft('Bot',suaviza([(0,.030*e,.030*e,0),(.02*e,.034*e,.034*e,0),(.12*e,.033*e,.033*e,0),(.17*e,.016*e,.016*e,0),(.225*e,.013*e,.013*e,0)],16),mat('B'+c,c,.1,coat=1),None,18,loc=(x,y,z)); cil('BotT',(x,y,z+.232*e),.015*e,.016*e,mat('Corch','#e8e2d0',.4,metal=.4),nu=14,bev=.002)
def repisa(x0,x1,y,z,sem,p=.24):
    caja('Rep',((x0+x1)/2,y,z-.015),(x1-x0,p,.03),mat('MadT','#fff',.6,img='tex/madera_o.png'),None,.005); g=random.Random(sem); x=x0+.05
    while x<x1-.08:
        i=g.randrange(8); k=g.random()
        if k<.45: r=.040+.012*g.random(); lata(i,x+r,y-.03,z,r,.11+.05*g.random()); x+=2*r+.014
        elif k<.8: w=.10+.04*g.random(); cajap(i,x+w/2,y-.03,z,w,.17+.07*g.random()); x+=w+.014
        else: botella(x+.035,y-.03,z,g.choice(['#c8392f','#e08a1e','#2f7d3a','#6b2f86']),.95); x+=.085
def foto(loc,img,e=1,p=None):
    f=vac('Foto',loc,p); f.scale=(e,)*3; m=mat('Marco','#7a4a22',.4,coat=.4,bump=.3,bumpe=60)
    for q in(-1,1): caja('Mv',(q*.185,0,0),(.05,.035,.51),m,f,.012); caja('Mh',(0,.001,q*.23),(.33,.031,.048),m,f,.010)
    plano('Im',(0,-.004,0),.33,.42,mat('ImF','#fff',.55,img=img),f); caja('Atras',(0,.012,0),(.36,.01,.46),mat('MdO','#3a2417',.8),f,0); return f
def guineos(x,y,z):
    m=mat('Gui','#f0c53a',.5)
    for i in range(9): a=R(-70+i*17); tubo('G',[(x,y,z),(x+.05*sn(a),y-.05*cs(a),z-.05),(x+.075*sn(a),y-.075*cs(a),z-.13),(x+.055*sn(a),y-.055*cs(a),z-.19)],[.010,.021,.021,.007],m,nr=12,nu=8)
    tubo('Gt',[(x,y,z+.16),(x,y,z)],.008,mat('GuiT','#7a6a2a',.7))
def interior(frente=False,atras=True):
    """mostrador en y 0..0.5; empleados detrás (y=.9) miran a -Y; el cliente en y=-.6. frente: pared con la puerta de la calle"""
    piso=mat('Piso','#fff',.35,coat=.3,img='tex/piso.png'); malla('PisoI',[(-2.6,-3,0),(2.6,-3,0),(2.6,2.2,0),(-2.6,2.2,0)],[(0,1,2,3)],piso,None,[(0,0),(4,0),(4,4),(0,4)],False)
    mv=mat('ParedV','#5fae9f',.85,ruido=.12,bumpe=6); mc=mat('ParedC','#f4e6c4',.9,ruido=.08,bumpe=5); mz=mat('Zoc','#2f7d74',.7)
    def pared(p0,p1,n):
        d=V(p1)-V(p0); L=d.length; a=math.atan2(d.y,d.x); c=(V(p0)+V(p1))/2; caja(n,(c.x,c.y,.60),(L,.08,1.2),mv,None,0,(0,0,a)); caja(n,(c.x,c.y,2.05),(L,.08,1.7),mc,None,0,(0,0,a)); caja(n,(c.x,c.y,1.21),(L,.10,.05),mz,None,.008,(0,0,a))
    if atras: pared((-2.6,1.75),(2.6,1.75),'PA')
    pared((-2.6,1.75),(-2.6,-3),'PI'); pared((2.6,-3),(2.6,1.75),'PD')
    # techo de lámina y vigas
    if True:
        caja('Techo',(0,-.6,2.93),(5.4,5.2,.04),mat('Lamina','#b9a98f',.6,metal=.1),None,0)
        for y in np.arange(-2.4,1.7,.8): caja('Viga',(0,y,2.84),(5.3,.09,.13),mat('MadO','#fff',.7,img='tex/madera_o.png'),None,.01)
    # mostrador
    mt=mat('Mad','#fff',.55,coat=.15,img='tex/madera.png',esc=(1.1,1.1)); caja('Mos',(0,.25,.45),(3.3,.46,.90),mat('MosA','#2f7f9c',.6,ruido=.15,bumpe=7),None,.01); caja('MosT',(0,.24,.925),(3.42,.60,.05),mt,None,.014)
    for x in np.arange(-1.5,1.6,.5): caja('Lis',(x,.012,.45),(.05,.03,.84),mat('MosB','#236a85',.6),None,.006)
    if atras:
        for z,s in((1.30,1),(1.66,2),(2.02,3),(2.38,4)): repisa(-2.3,-.34,1.58,z,s); repisa(.34,2.3,1.58,z,s+10)
        for x in(-2.32,-.33,.33,2.32): caja('Par',(x,1.60,1.75),(.04,.22,1.45),mat('MadT'),None,.004)
        for i in range(7): bolsa(i%4,-1.95+i*.0+i*.17 if i<4 else .62+(i-4)*.17,1.42,2.53,.8,R(4*(i%3-1)))
        plano('Fio',(0,1.695,1.46),.56,.37,mat('Fio','#fff',.7,img='tex/fio.png')); caja('FioC',(0,1.705,1.46),(.585,.015,.395),mat('Carton','#c9a26a',.9),None,.002)
    # sobre el mostrador
    for i,(x,c) in enumerate(((-1.42,'#e8453c'),(-1.20,'#f5b62e'),(-.98,'#58b05c'))): frasco(x,.30,.95,.085,.20-.02*(i%2),c,['#2f7f9c','#d8433b','#f2c230'][i])
    # balanza
    bz=mat('Bal','#d8433b',.35,coat=.5); caja('Bz',(1.22,.30,1.02),(.24,.20,.14),bz,None,.02); cil('BzP',(1.22,.30,1.115),.13,.015,mat('Lam','#cfd3d8',.25,metal=.9)); cil('BzE',(1.22,.196,1.025),.05,.01,mat('Blan','#fdfdf8',.4),rot=(R(90),0,0))
    if frente:
        w=mat('ParedV'); c=mat('ParedC'); x0,x1=-.45,.65   # hueco de la puerta
        for a,b in((-2.6,x0),(x1,2.6)): pared((a,-3),(b,-3),'PF')
        caja('Dint',((x0+x1)/2,-3,2.55),(x1-x0,.08,.75),c,None,0); mp=mat('MadP','#fff',.6,img='tex/madera_t.png')
        for x in(x0,x1): caja('Jam',(x,-2.97,1.09),(.09,.16,2.2),mp,None,.01)
        caja('Dn',((x0+x1)/2,-2.97,2.2),(x1-x0+.18,.16,.10),mp,None,.01); caja('Hoja',(x0-.42,-2.88,1.07),(.95,.04,2.1),mp,None,.01,(0,0,R(4)))
        plano('Cer',(0,-10,2.6),16,8,mat('CerE','#fff',.9,img='tex/cerros.png',em=1.0),None,(R(90),0,R(180))); malla('Calle',[(-8,-3.05,-.02),(8,-3.05,-.02),(8,-10,-.02),(-8,-10,-.02)],[(3,2,1,0)],mat('Tierra','#c79b6b',.95,ruido=.2,bumpe=3))
        for x,i in((1.45,0),(1.75,1),(-1.95,2)): bolsa(i,x,-2.86,1.9,1.2,math.pi)
        for z,s in((1.45,21),(1.85,22)): 
            caja('RepF',(1.65,-2.84,z-.015),(1.5,.20,.03),mat('MadT','#fff',.6,img='tex/madera_o.png'),None,.005)
            for k in range(9): lata((k*3+s)%8,1.0+k*.155,-2.82,z,.045,.13)
        saco(-1.55,-2.55,0,'#d9c29a'); saco(-2.05,-2.5,0,'#cdb48a')
    guineos(-1.75,.35,2.0); bombillo(.0,-.35,2.45)
def bombillo(x,y,z):
    tubo('Cb',[(x,y,2.9),(x,y,z+.08)],.006,mat('Negro','#1a1a1a',.6)); cil('Cas',(x,y,z+.06),.022,.06,mat('Negro')); esfera('Bom',(x,y,z),(.045,.045,.055),mat('Bomb','#ffe2a6',.3,em=6))
def saco(x,y,z,c,e=1):
    loft('Saco',suaviza([(0,.20*e,.16*e,0),(.10*e,.25*e,.20*e,0),(.34*e,.23*e,.18*e,0),(.50*e,.17*e,.13*e,0),(.56*e,.09*e,.07*e,0),(.64*e,.13*e,.10*e,0)],20),mat('Sac'+c,c,.95,bump=.6,bumpe=70),None,26,loc=(x,y,z))
def maceta(x,y,z,e=1,fl='#e2483d'):
    cil('Mct',(x,y,z+.12*e),.10*e,.24*e,mat('Barro','#c46a42',.8),None,.14*e); h=mat('Hoja','#3f8f4a',.6); g=random.Random(int(x*100))
    for i in range(16): a=i*2.4; l=.20+.16*g.random(); tubo('Hj',[(x,y,z+.22*e),(x+.10*e*cs(a),y+.10*e*sn(a),z+(.22+l*.8)*e),(x+.22*e*cs(a),y+.22*e*sn(a),z+(.20+l)*e)],[.006,.020*e,.003],h,nr=9,nu=6)
    for i in range(6): a=i*1.9; esfera('Fl',(x+.17*e*cs(a),y+.17*e*sn(a),z+(.44+.05*(i%3))*e),.030*e,mat('Fl'+fl,fl,.6),nu=12,nv=8)
def exterior():
    """fachada en y=0 mirando a -Y; puerta en x 0"""
    az=mat('Fach','#2fa3a0',.85,ruido=.14,bumpe=4,bump=.1); zo=mat('FachZ','#e0663f',.85,ruido=.15,bumpe=5); mp=mat('MadE','#fff',.6,img='tex/madera.png',esc=(1.2,1.2))
    for a,b in((-3.4,-.52),(.52,3.4)): caja('FA',((a+b)/2,.06,1.86),(b-a,.12,2.72),az,None,0); caja('FZ',((a+b)/2,.045,.27),(b-a,.15,.55),zo,None,.006)
    caja('FD',(0,.06,2.73),(1.06,.12,.98),az,None,0)
    for x in(-.52,.52): caja('J',(x,-.0,1.12),(.10,.20,2.25),mp,None,.012)
    caja('Dt',(0,-.0,2.28),(1.14,.20,.12),mp,None,.012); caja('Osc',(0,1.8,1.3),(2.6,.05,3),mat('Oscu','#6b4a30',.9),None,0); caja('PisoO',(0,.9,-.01),(2.6,1.9,.02),mat('PisoOs','#8a5a40',.8),None,0)
    # adentro se adivina el mostrador
    caja('Mo2',(0,1.25,.48),(2.2,.4,.95),mat('MosA','#2f7f9c',.6),None,.01); [lata(i%8,-.42+i*.14,1.66,1.35,.05,.14) for i in range(7)]; caja('R2',(0,1.66,1.33),(1.2,.2,.03),mat('MadT','#fff',.6,img='tex/madera_o.png'),None,0)
    # rótulo
    caja('Rot',(0,-.05,2.72),(2.75,.05,.82),mat('RotM','#7a4a22',.6),None,.012); plano('RotI',(0,-.078,2.72),2.65,.766,mat('Rotulo','#fff',.7,img='tex/rotulo.png'))
    # ventana con reja y repisa
    for s,x in((1,1.55),):
        caja('Vn',(x,-.0,1.52),(1.15,.10,.98),mp,None,.012); caja('Vi',(x,-.052,1.52),(.98,.02,.82),mat('Adent','#4a3324',.9),None,0); [lata((i*3)%8,x-.36+i*.145,-.085,1.16,.05,.15) for i in range(6)]; [bolsa(i%4,x-.33+i*.22,-.075,1.74,.95) for i in range(4)]; [cil('Rj',(x-.45+i*.15,-.15,1.52),.008,.9,mat('Hierro','#e9e4d6',.5),nu=8) for i in range(7)]
    plano('Ab',(-.98,-.012,1.72),.52,.229,mat('Abi','#fff',.6,img='tex/abierto.png')); caja('AbC',(-.98,.0,1.72),(.55,.02,.26),mat('RotM'),None,.004)
    # alero de lámina
    v=[];N=120
    for q in range(2):
        for i in range(N+1): v.append((-3.6+7.2*i/N,.25-1.15*q,3.68-.34*q+.018*sn(i*math.pi/2.0)))
    malla('Alero',v,[(i,i+1,N+1+i+1,N+1+i) for i in range(N)],mat('Lam2','#c0562f',.5,metal=.25,ruido=.25,bumpe=5)).modifiers.new('s','SOLIDIFY').thickness=.012
    for x in(-3.1,-1.55,1.55,3.1): caja('Can',(x,-.40,3.44),(.06,1.1,.08),mp,None,.006,(R(16.5),0,0))
    # banderines azul y blanco
    for i in range(17): x=-2.0+i*.25; z=3.27-.07*(1-((x)/2.0)**2); malla('Bd',[(x-.085,-.86,z),(x+.085,-.86,z),(x,-.86,z-.15)],[(2,1,0)],mat('Bz%d'%(i%2),['#2a7fd0','#fbfbfb'][i%2],.8),None,None,False)
    tubo('Hi',[(-2.1,-.86,3.28),(-1,-.86,3.218),(0,-.86,3.20),(1,-.86,3.218),(2.1,-.86,3.28)],.004,mat('Blan','#fdfdf8',.4))
    saco(-1.55,-.32,0,'#d9c29a'); saco(-2.05,-.35,0,'#cdb48a',.9); maceta(.92,-.28,0,1.1); maceta(-.92,-.26,0,.9,'#f2b23a'); maceta(2.55,-.3,0,1.2,'#e06aa0')
    cj=mat('Jaba','#d8433b',.5,coat=.2)
    for z in(0,.24): 
        caja('Jb',(1.75,-.36,z+.12),(.52,.36,.21),cj,None,.015)
    for i in range(5): botella(1.55+i*.10,-.42,.40,'#c8392f' if i%2 else '#e08a1e',.95)
    # escoba, banca
    caja('Banca',(-2.75,-.35,.42),(.9,.32,.05),mp,None,.01); [caja('Bp',(-2.75+q*.36,-.35,.2),(.06,.26,.4),mp,None,.006) for q in(-1,1)]
    malla('Acera',[(-9,.1,0),(9,.1,0),(9,-1.35,0),(-9,-1.35,0)],[(3,2,1,0)],mat('Cem','#c9bca4',.9,ruido=.18,bumpe=4)); caja('Bord',(0,-1.38,-.06),(18,.08,.13),mat('Cem2','#b5a88f',.9),None,.01); malla('Tier',[(-9,-1.4,-.10),(9,-1.4,-.10),(9,-14,-.10),(-9,-14,-.10)],[(3,2,1,0)],mat('Tierra','#c79b6b',.95,ruido=.2,bumpe=3,bump=.3))
    malla('TierL',[(-30,.2,-.02),(-3.4,.2,-.02),(-3.4,9,-.02),(-30,9,-.02),(3.4,.2,-.02),(30,.2,-.02),(30,9,-.02),(3.4,9,-.02)],[(0,1,2,3),(4,5,6,7)],mat('Zacate','#7aa353',.95,ruido=.25,bumpe=3)); plano('Fondo',(0,9,4.2),30,15,mat('CerE','#fff',.9,img='tex/cerros.png',em=1.0))
def baston(): 
    b=vac('Baston'); tubo('Bas',[(0,0,-.86),(0,0,-.4),(0,0,0),(0,-.0,.05),(0,-.05,.085),(0,-.10,.06)],[.012,.013,.014,.014,.014,.012],mat('Bast','#6b4026',.45,coat=.3),b,nr=30,nu=12); return b
def vaso(p=None,loc=(0,0,0)):
    v=vac('Vaso',loc,p); m=mat('VasoP','#2f86d6',.3,coat=.5); loft('Vs',[(0,.030,.030,0),(.004,.032,.032,0),(.105,.041,.041,0),(.105,.037,.037,0),(.020,.029,.029,0)],m,v,28,tapa=True); cil('Agua',(0,0,.088),.036,.006,mat('Agua','#dff3ff',.05,coat=1),v,bev=0); return v
def celular():
    c=vac('Cel'); caja('Ce',(0,0,0),(.078,.010,.155),mat('CelM','#15161c',.25,coat=.8),c,.008); plano('CeP',(0,.0062,0),.070,.145,mat('CelP','#fff',.3,img='tex/cel.png',em=1.6),c,(R(90),0,R(180))); return c
