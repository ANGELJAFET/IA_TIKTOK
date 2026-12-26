from lib import *
import lib
def sm(a,b,x): return ss(a,b,x)
def _hebras(g,n,L,m,p=None,r=.02):
    for pts,rr in L: tubo(n,pts,rr,m,p or g.h,nr=16,nu=8)
def sombrero(g,p,banda='#4a2a1c'):
    h=vac('Sombrero',(0,.012,.150),p); h.rotation_euler=(R(-5),0,0); pj=mat('Paja','#ffffff',.75,img='tex/paja.png',esc=(3.2,9)); pj2=mat('PajaAla','#ffffff',.75,img='tex/paja.png',esc=(7,2.2)); W=g.c['ancho']*1.10
    loft('Copa',suaviza([(-.02,W,W*1.03,0),(.05,W*.98,W*1.01,0),(.11,W*.86,W*.92,0),(.145,W*.66,W*.74,0),(.150,W*.36,W*.44,0),(.132,W*.12,W*.20,0)],26),pj,h,48,uvk=(1,1))
    NU,NV=64,10; v=[];uv=[]
    for cara in(0,1):
        for j in range(NV):
            q=j/(NV-1); rr=W*.93+q*.150
            for i in range(NU+1): b=tau*i/NU; v.append((rr*cs(b)*1.0,rr*sn(b)*1.05,.0+.052*q**2*abs(cs(b))**2.2-.018*q*abs(sn(b))**2-cara*.006)); uv.append((i/NU,q))
    w=NU+1; F=[]
    for cara in(0,1):
        for j in range(NV-1):
            for i in range(NU): a=(cara*NV+j)*w+i; f_=(a,a+1,a+1+w,a+w); F.append(f_[::-1] if not cara else f_)
    malla('Ala',v,F,pj2,h,uv); tubo('Orilla',[((W*.93+.150)*cs(b),(W*.93+.150)*sn(b)*1.05,.049*abs(cs(b))**2.2-.021*abs(sn(b))**2) for b in np.linspace(0,tau,40)],.005,mat('Orilla','#a97f45',.7),h,nr=80,nu=8)
    loft('Banda',[(.002,W*1.012,W*1.04,0),(.032,W*1.0,W*1.035,0)],mat('Banda',banda,.6),h,48,tapa=False); g.somb=h; return h
FR=.098
def chepe(joven=False,n='Chepe'):
    c=dict(piel='#b97a52' if not joven else '#bd7f56',piel2='#87502f',pelo='#e8e4dc' if not joven else '#1d1412',pelo_ro=.75,iris='#5b3518',ancho=.172,fondo=.185,alto=.235,quijada=.07,menton=.026,cachete=.03,cuello=.062,nariz=(.036,.042,.034),nariz_c='#b06a45' if not joven else '#b5754d',rubor='#c8664a',
        ojo_r=.045,ojo_x=.070,ojo_z=.018,ojo_alto=1.08,ceja_w=.046,ceja_g=.016 if not joven else .012,ceja_z=.090,ceja_max=.013,boca_z=-.122,boca_w=.048,labio='#8a4a38',mano_e=.98,brazo_r=(.052,.044,.034),hombro=(.160,.0,.395),brazo=(.245,.235),
        torso=[(-.10,.140,.112,0),(-.02,.150,.125,-.008),(.08,.158,.138,-.016),(.20,.160,.132,-.008),(.32,.166,.120,.006),(.40,.150,.102,.014),(.455,.098,.082,.014),(.49,.066,.066,.006)],
        ropa=lambda:mat('Cuadros' if not joven else 'CamJ','#ffffff',.85,img='tex/cuadros.png' if not joven else 'tex/cuadros2.png',esc=(1,1),bump=.15,bumpe=120),puno=lambda:mat('PunoCh','#7a4a34',.8) if not joven else mat('PunoJ','#d8c8a4',.8),manga='larga',pantalon=lambda:mat('PantCh','#4d4437',.85,bump=.2,bumpe=90),zapato=lambda:mat('BotaCh','#4a3122',.6))
    g=Persona(n,c); ca=mat('Cana'+n,c['pelo'],.8,bump=.5,bumpe=70)
    # pelo a los lados y atrás
    g.casco('PeloL',lambda x,y,z:sm(-.055,-.02,y+.01*(z>0))*sm(-.12,-.075,z)*(1-sm(.12,.16,z)) if y<.10 else sm(-.15,-.10,z),ca,.014)
    for s in(-1,1): tubo('Patilla',[(s*.168,-.052,.05),(s*.166,-.058,-.0),(s*.158,-.062,-.045)],[.012,.013,.004],ca,g.h)
    # bigote de mechones
    zb=-.092
    for s in(-1,1):
        for k,(x1,z1,rr) in enumerate(((.030,-.016,.0135),(.047,-.021,.0125),(.062,-.030,.010))):
            P=[(s*.004,g.sup(0,zb)-.010,zb-.002*k),(s*x1*.6,g.sup(s*x1*.6,zb-.004)-.014,zb-.004-.003*k),(s*x1,g.sup(s*x1,zb+z1)-.009,zb+z1)]; tubo('Bigote',P,[rr*.75,rr,rr*.25],ca,g.h,nr=14,nu=10)
    if not joven:
        for s in(-1,1):
            g.arruga([(s*.046,-.050),(s*.066,-.078),(s*.076,-.108),(s*.074,-.134)],.0030); g.arruga([(s*.036,-.036),(s*.062,-.045),(s*.092,-.036)],.0024); g.arruga([(s*.044,-.047),(s*.068,-.057),(s*.092,-.049)],.0016)
            for q in(-1,0,1): g.arruga([(s*.122,.016+q*.008),(s*.134,.018+q*.018),(s*.143,.022+q*.026)],.0017)
        for z,w in((.126,.055),(.142,.05)): g.arruga([(-w,z-.002),(-w*.4,z+.003),(w*.4,z+.003),(w,z-.002)],.0022)
    sombrero(g,g.h)
    # cuello de la camisa, botones, cinturón, remiendo
    cu=mat('CuelloCh','#a88a66' if not joven else '#e6d8b8',.85); toro('CuelloC',(0,.004,.485),.070,.016,cu,g.pe,(R(8),0,0),esc=(1,1,1.2))
    for s in(-1,1): solapa(g,s,cu,.062,.080)
    for z,y in((.39,-.093),(.29,-.118),(.19,-.1385),(.09,-.153)): esfera('Boton',(0,y,z),(.009,.005,.009),mat('Boton','#efe6d2',.4),g.pe,nu=14,nv=8)
    if not joven: caja('Remiendo',(.088,-.126,.205),(.060,.014,.056),mat('Remi','#5d7f96',.9,bump=.3),g.pe,.003,(R(4),R(-6),R(30)))
    loft('Cinto',[(-.115,.145,.119,0),(-.082,.150,.124,0)],mat('Cinto','#2e1d14',.5),g.pe,36)
    # llave en cordón
    co=mat('Cordon','#3a2a20',.8); g.cordon=[tubo('Cord',[(s*.060,-.045,.478),(s*.040,-.108,.40),(s*.008,-.140,.275)],.0032,co,g.pe,nr=16,nu=6) for s in(-1,1)]; g.llavec=llave(g.pe,(0,-.160,.225),.75); g.llavec.rotation_euler=(R(-6),R(90),0)
    return g
def solapa(g,s,m,r,largo):
    """punta de cuello doblada hacia abajo, pegada al pecho"""
    v=[]; T=suaviza(g.c['torso'],40); z_=[q[0] for q in T]; N=16
    for j in range(N):
        q=j/(N-1); z=.492-largo*q; rx=np.interp(z,z_,[k[1] for k in T]); ry=np.interp(z,z_,[k[2] for k in T]); yc=np.interp(z,z_,[k[3] for k in T]); a0=R(4+26*q); a1=R(78-40*q)
        for i in range(N): b=(a0+(a1-a0)*i/(N-1))*s; o=.012+.006*sn(math.pi*q); v.append(((max(rx,r*.95)+o)*sn(b),yc-(max(ry,r*.95)+o)*cs(b),z))
    o=malla('Solapa',v,rejilla(N,N,False),m,g.pe); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.007; q.offset=0; return o
def llave(p,loc,e=1):
    m=mat('Llave','#e0a53a',.25,metal=.9); k=vac('Llave',loc,p); k.scale=(e,)*3; toro('LlA',(-.052,0,0),.022,.0062,m,k,(R(90),0,0)); toro('LlB',(-.026,0,0),.0065,.004,m,k,(0,R(90),0)); tubo('LlC',[(-.028,0,0),(.05,0,0)],.0062,m,k); [caja('LlD',(x,0,-.013),(.010,.007,h),m,k,.001) for x,h in((.028,.022),(.044,.028))]; return k
def maynor():
    c=dict(piel='#c98b62',piel2='#955a3a',pelo='#15100f',pelo_ro=.28,pelo_coat=.7,iris='#3a2314',ancho=.176,fondo=.185,alto=.238,quijada=-.03,menton=.034,cachete=.0,cuello=.082,nariz=(.029,.034,.027),rubor='#cf7a5a',ojo_r=.044,ojo_x=.071,ojo_z=.020,ojo_alto=1.0,ceja_w=.048,ceja_g=.0125,ceja_z=.088,boca_z=-.112,boca_w=.054,labio='#9c5a48',
        hombro=(.200,.0,.405),brazo=(.255,.245),brazo_r=(.066,.054,.040),torso=[(-.10,.155,.122,0),(-.01,.172,.142,-.014),(.10,.180,.152,-.020),(.22,.190,.142,-.008),(.33,.204,.132,.004),(.41,.178,.108,.012),(.462,.110,.086,.012),(.49,.078,.074,.006)],
        ropa=lambda:mat('Polo','#c2255c',.7,bump=.12,bumpe=150),manga='corta',puno=lambda:mat('PoloB','#fbe9ef',.7),pantalon=lambda:mat('Jean','#27324f',.8,bump=.2,bumpe=120),zapato=lambda:mat('Tenis','#f0efe9',.5))
    g=Persona('Maynor',c)
    # fade + copete engominado
    g.casco('Fade',lambda x,y,z:max(sm(-.035,.02,y)*sm(-.10,-.03,z),sm(.075,.105,z-.25*max(0,-y-.10))),mat('FadeM','#3a2a22',.8),.004)
    g.casco('Pelo',lambda x,y,z:sm(.095,.150,z+.25*y),g.pelo,.026)
    for i,x in enumerate(np.linspace(-.105,.105,9)):
        y0=g.sup(x*.95,.128)+.012; tubo('Copete',[(x*.95,y0,.135),(x*.92+.006,y0-.012,.185+.012*cs(x*14)),(x*.86+.012,y0+.045,.235+.016*cs(x*12)),(x*.8+.016,y0+.14,.232),(x*.7+.01,y0+.23,.17)],[.016,.025,.027,.024,.008],g.pelo,g.h,nr=26,nu=12)
    for s in(-1,1): tubo('Pat',[(s*.170,-.040,.05),(s*.170,-.050,.0),(s*.166,-.058,-.030)],[.008,.009,.003],mat('FadeM'),g.h)
    # barbita de candado fina
    b=mat('Barba','#2a1c17',.8); 
    P=[(q*.034,g.sup(q*.034,-.168-.010*(1-q*q))-.002,-.168-.010*(1-q*q)) for q in np.linspace(-1,1,7)]; tubo('Barb',P,[.002,.007,.009,.010,.009,.007,.002],b,g.h,nr=20,nu=8)
    # cuello polo, cadena, botones, gafete
    cu=mat('PoloB'); toro('CuelloP',(0,.006,.478),.086,.017,cu,g.pe,(R(10),0,0),esc=(1,.98,1.3))
    for s in(-1,1): solapa(g,s,cu,.078,.090)
    or_=mat('OroM','#eab13c',.2,metal=.95); T=suaviza(c['torso'],40); z_=[q[0] for q in T]
    cad=[]
    for q in np.linspace(-1,1,13): z=.352+.085*q*q; an=.62*q; cad.append((np.interp(z,z_,[k[1] for k in T])*sn(an)*.99,np.interp(z,z_,[k[3] for k in T])-np.interp(z,z_,[k[2] for k in T])*cs(an)-.004,z))
    tubo('Cadena',cad,.0042,or_,g.pe,nr=50,nu=8); esfera('Dije',(0,cad[6][1]-.004,.336),(.016,.007,.020),or_,g.pe)
    caja('Gafete',(.098,-.136,.262),(.082,.006,.040),mat('Gaf','#fdfdf8',.4),g.pe,.003,(R(4),0,R(24))); texto('GafT','ENCARGADO',(.0995,-.1405,.262),.0135,mat('GafT','#8a1538',.5),g.pe,.0003,(R(94),0,R(24)))
    loft('CintoM',[(-.118,.160,.128,0),(-.082,.166,.133,0)],mat('CintoM','#1b1b20',.4),g.pe,36); return g
def karla():
    c=dict(piel='#c58a63',piel2='#94593b',pelo='#2a1612',pelo_ro=.38,pelo_coat=.4,iris='#6b3f1c',iris2='#2c170c',ancho=.166,fondo=.176,alto=.226,quijada=.14,menton=.018,cachete=.08,cuello=.050,nariz=(.021,.024,.019),rubor='#dd7763',ojo_r=.050,ojo_x=.069,ojo_z=.010,ojo_alto=1.14,pest='#120a0a',pestanas=1,ceja_w=.040,ceja_g=.0068,ceja_z=.094,boca_z=-.112,boca_w=.042,labio='#b2504c',labio_coat=.4,labio_g=.0056,
        hombro=(.142,.0,.392),brazo=(.235,.225),brazo_r=(.043,.036,.027),mano_e=.86,torso=[(-.12,.160,.130,0),(-.04,.150,.122,0),(.08,.120,.100,0),(.18,.122,.106,-.006),(.28,.136,.118,-.012),(.37,.140,.098,.004),(.435,.088,.070,.010),(.49,.050,.050,.004)],
        ropa=lambda:mat('Blusa','#f3b73a',.8,bump=.12,bumpe=120),manga='corta',pantalon=lambda:mat('JeanK','#3f5f8c',.8,bump=.2,bumpe=120),zapato=lambda:mat('ZapK','#e9e4da',.5))
    g=Persona('Karla',c); pe=g.pelo
    g.casco('PeloK',lambda x,y,z:max(sm(-.05,-.012,y)*sm(-.13,-.07,z),sm(FR,FR+.037,z+.30*abs(x)-.0*y)),pe,.020)
    _hebras(g,'Fleco',[([(.02,g.sup(.02,.150)-.004,.178),(-.045,g.sup(-.045,.135)-.016,.150),(-.105,g.sup(-.105,.10)-.014,.105),(-.150,-.050,.045),(-.158,-.045,-.03)],[.016,.026,.026,.018,.004]),([(.015,g.sup(.02,.150)-.004,.180),(.065,g.sup(.065,.135)-.014,.152),(.118,g.sup(.118,.10)-.012,.108),(.155,-.045,.045),(.160,-.040,-.045)],[.016,.025,.024,.016,.004]),([(-.01,g.sup(0,.150)+.01,.192),(-.07,-.10,.180),(-.135,-.05,.125),(-.165,-.01,.05)],[.014,.024,.024,.008])],pe)
    g.cola=vac('Cola',(0,.165,.085),g.h); esfera('Liga',(0,.018,0),(.034,.024,.034),mat('Liga','#e2483d',.5),g.cola); tubo('ColaT',[(0,.02,0),(0,.085,.030),(.004,.125,-.055),(.0,.105,-.170),(.01,.075,-.265)],[.022,.046,.056,.044,.006],pe,g.cola,nr=26,nu=16)
    for s in(-1,1): esfera('Arete',(s*.170,-.0,-.088),(.010,.010,.013),mat('OroM','#eab13c',.2,metal=.95),g.h)
    # delantal
    de=mat('Delantal','#1f8f86',.75,bump=.12,bumpe=120); NU,NV=16,14; v=[]
    T=suaviza(c['torso'],30); z_=[q[0] for q in T]
    for j in range(NV):
        z=-.12+.43*j/(NV-1); rx=np.interp(z,z_,[q[1] for q in T]); ry=np.interp(z,z_,[q[2] for q in T]); yc=np.interp(z,z_,[q[3] for q in T]); an=1.12 if z<.10 else 1.12-.62*ss(.10,.17,z)
        for i in range(NU): b=(i/(NU-1)*2-1)*an; v.append(((rx+.007)*sn(b),yc-(ry+.007)*cs(b),z))
    o=malla('Del',v,rejilla(NU,NV,False),de,g.pe); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.006
    for s in(-1,1): tubo('Tir',[(s*.060,-.118,.300),(s*.066,-.085,.385),(s*.056,-.030,.448),(s*.045,.03,.468)],.0075,de,g.pe)
    tubo('Lazo',[(-.128,-.03,.085),(-.075,-.092,.082),(0,-.112,.082),(.075,-.092,.082),(.128,-.03,.085)],.007,de,g.pe); caja('Bols',(0,-.127,-.01),(.10,.012,.07),mat('Bols','#17726b',.75),g.pe,.006,(R(-6),0,0))
    toro('CuK',(0,.0,.474),.054,.010,mat('BlusaC','#fff3d6',.8),g.pe,(R(8),0,0)); return g
def mercedes():
    c=dict(piel='#c08760',piel2='#8d5638',pelo='#22130f',pelo_ro=.4,pelo_coat=.4,iris='#5b3518',ancho=.168,fondo=.176,alto=.226,quijada=.20,menton=.014,cachete=.10,cuello=.052,nariz=(.023,.026,.021),rubor='#dd7763',ojo_r=.045,ojo_x=.068,ojo_z=.010,pest='#120a0a',pestanas=1,ceja_w=.040,ceja_g=.007,ceja_z=.088,boca_z=-.112,boca_w=.046,labio='#a83f42',labio_g=.0056,hombro=(.148,.0,.392),brazo=(.235,.225),brazo_r=(.046,.038,.028),mano_e=.86,
        torso=[(-.12,.175,.140,0),(-.04,.160,.128,0),(.08,.128,.106,0),(.18,.130,.112,-.006),(.28,.144,.124,-.012),(.37,.146,.100,.004),(.435,.090,.072,.010),(.49,.052,.052,.004)],ropa=lambda:mat('VestM','#e9e2d0',.8),manga='corta',piernas=False)
    g=Persona('Mercedes',c); g.casco('PeloM',lambda x,y,z:max(sm(-.05,-.012,y)*sm(-.13,-.07,z),sm(.098,.135,z+.32*abs(x))),g.pelo,.020); esfera('Mono',(0,.10,.215),(.075,.07,.062),g.pelo,g.h)
    for s in(-1,1): tubo('On',[(s*.01,g.sup(0,.150),.176),(s*.07,g.sup(.07,.13)-.012,.145),(s*.125,g.sup(.12,.09)-.004,.09),(s*.160,-.03,.02)],[.014,.026,.024,.006],g.pelo,g.h); esfera('Ar',(s*.172,0,-.085),.013,mat('Perla','#fff',.2,coat=1),g.h)
    esfera('Flor',(.13,-.05,.15),(.03,.02,.03),mat('Flor','#d94a4a',.6),g.h); toro('CuM',(0,0,.47),.060,.012,mat('EncM','#ffffff',.8),g.pe,(R(8),0,0)); toro('Collar',(0,-.02,.435),.075,.006,mat('Perla'),g.pe,(R(35),0,0)); return g
