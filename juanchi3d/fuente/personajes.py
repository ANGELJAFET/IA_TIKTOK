from lib import *
import lib
def sm(a,b,x): return ss(a,b,x)
def une(obs,n,m,p,vox=.0035,suav=6):
    """junta varias mallas en una sola piel continua"""
    dg=None; v=[];f=[]
    for o in obs:
        k=len(v); M=Matrix.LocRotScale(o.location,o.rotation_euler,o.scale)
        v+=[tuple(M@q.co) for q in o.data.vertices]; f+=[tuple(i+k for i in q.vertices) for q in o.data.polygons]
    for o in obs: D.objects.remove(o,do_unlink=True)
    r=malla(n,v,f,m,p); q=r.modifiers.new('r','REMESH'); q.mode='VOXEL'; q.voxel_size=vox; q.use_smooth_shade=True; s=r.modifiers.new('s','SMOOTH'); s.factor=.5; s.iterations=suav; return r
# dedos: ángulos (nudillo, medio, punta) de índice a meñique y separación lateral
FORMAS={'suelta':([(14,22,14),(20,26,16),(26,30,18),(32,34,20)],(1.0),'suelto'),'abierta':([(2,8,6),(4,9,6),(7,12,8),(10,16,10)],(3.2),'abierto'),'punta':([(2,4,3),(74,88,50),(78,90,50),(80,90,50)],(.6),'dentro'),
        'puno':([(72,88,50),(76,90,50),(78,90,50),(80,90,50)],(.5),'dentro'),'toma':([(34,46,28),(38,48,28),(42,50,28),(46,50,28)],(1.0),'oposicion'),'dos':([(0,3,2),(2,4,2),(76,88,50),(80,90,50)],(2.6),'dentro'),'uno':([(0,3,2),(74,88,50),(78,90,50),(80,90,50)],(.6),'dentro')}
class Humano(Persona):
    def zapato(g,s):
        o=vac('Zap'); su=mat('Chan','#1f6fd0',.6); sb=mat('ChanB','#ffd23c',.5)
        L=[loft('Pie',suaviza([(.012,.038,.092,-.040),(.034,.040,.092,-.036),(.056,.036,.062,-.012),(.085,.034,.041,.012),(.13,.0365,.0375,.014)],20),g.piel,o,26)]
        for i,x in enumerate((-.030,-.013,.003,.017,.030)): xx=-x*s; L.append(esfera('ded',(xx,-.128+.010*i*(1 if i else 0)+(.0 if i else -.002),.026),(.0135 if i==0 else .0098,.021 if i==0 else .016,.013 if i==0 else .0105),g.piel,o,nu=16,nv=10))
        une(L,'PieM',g.piel,o,.0032,4); loft('Suela',[(-.012,.046,.118,-.046),(-.008,.051,.123,-.046),(.008,.051,.123,-.046),(.012,.046,.118,-.046)],su,o,34,exp=.9)
        for q in(-1,1): tubo('Tira',[(-.018*s,-.112,.036),(q*.018-.006*s,-.085,.060),(q*.036,-.045,.050),(q*.046,-.010,.012)],[.006,.0085,.0085,.006],sb,o,nr=20,nu=8)
        return o
    def _pierna(g,s,q,M,e):
        T,z=g.pier[s]; pie,pitch=q; d=q[1] if not hasattr(q[1],'__len__') else 0; f=g.MR@V(pie); hip=M@V((s*.080,0,-.10)); to=f+(g.MR.to_3x3()@V((0,.014,.105))); fr=(g.MR.to_3x3()@V((0,-1,0))).normalized()
        k=ik(hip,to,.31*e,.31*e,fr); T.pon([hip,(hip+k)/2,k,k+(to-k)*.35,to],[.074*e,.064*e,.050*e,.049*e,.036*e]); z.location=f; z.scale=(e,)*3; z.rotation_euler=(R(pitch),0,g.root.rotation_euler.z+R(s*8)); m=k-hip; g.short[s].pon([hip-m*.10,hip+m*.25,hip+m*.65,hip+m*.90],[.080*e,.090*e,.094*e,.100*e])
    def mano(g,p,s,k):
        o=vac('F_'+k,(0,0,0),p); F,sep,pul=FORMAS[k]; L=[]; r=.0125
        L.append(loft('Pal',suaviza([(-.030,.019,.019,0),(.0,.022,.018,0),(.025,.034,.019,0),(.055,.041,.018,0),(.080,.038,.015,0)],16),g.piel,o,24,rot=(0,R(90),0)))
        L[-1].matrix_local=Matrix(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1)))
        for i,q in enumerate((-1.5,-.5,.5,1.5)):
            y=-q*s*.0195; l=(.037,.041,.038,.030)[i]; P=[V((.070,y,.0)),V((.084-.003*abs(q),y,.002))]; a=0; lat=-q*s*R(sep)*1.1
            for j,(c,e) in enumerate(zip(F[i],(1,.72,.56))): a+=R(c); P.append(P[-1]+V((cs(a)*cs(lat),sn(lat)*cs(a),-sn(a)))*l*e)
            L.append(tubo('De',P,[r*1.05,r*1.05,r,r*.94,r*.80],g.piel,o,nr=22,nu=12))
        y=s; Pg={'suelto':[(.004,.020,-.004),(.028,.040,-.010),(.054,.048,-.018),(.074,.046,-.024)],'abierto':[(.004,.020,-.002),(.024,.046,-.006),(.044,.068,-.008),(.062,.082,-.006)],'dentro':[(.004,.020,-.006),(.032,.038,-.020),(.058,.032,-.036),(.072,.010,-.042)],'oposicion':[(.004,.020,-.008),(.028,.040,-.024),(.050,.042,-.044),(.066,.034,-.060)]}[pul]
        L.append(tubo('Pu',[V((a,b*y,c)) for a,b,c in Pg],[.019,.0165,.0135,.0105],g.piel,o,nr=20,nu=12))
        return [une(L,'Man',g.piel,o,.0032,5)]
def angel(flota=True):
    c=dict(piel='#c4875f',piel2='#925a3a',pelo='#1c120f',pelo_ro=.62,pelo_coat=.0,iris='#5a341a',iris2='#24120a',ancho=.180,fondo=.186,alto=.232,quijada=.055,menton=.030,cachete=.045,cuello=.064,nariz=(.027,.031,.025),nariz_c='#c07f58',rubor='#d9775f',
        ojo_r=.054,ojo_x=.074,ojo_z=.014,ojo_alto=1.10,pest='#1a0f0c',ceja_w=.044,ceja_g=.0115,ceja_z=.090,ceja_max=.014,boca_z=-.116,boca_w=.052,labio='#a86052',labio_g=.0046,
        hombro=(.160,.0,.400),brazo=(.245,.235),brazo_r=(.060,.047,.036),mano_e=1.0,manos=tuple(FORMAS),
        torso=[(-.165,.186,.156,-.002),(-.13,.184,.154,-.003),(-.02,.166,.137,-.006),(.10,.153,.127,-.008),(.22,.160,.124,-.006),(.33,.170,.116,.004),(.405,.150,.100,.012),(.455,.100,.082,.012),(.485,.072,.070,.006)],
        ropa=lambda:mat('Camisa','#f0593a',.85,bump=.12,bumpe=170),manga='corta',puno=lambda:mat('CamisaB','#fff0d8',.85),pantalon=None,zapato=None)
    c['pantalon']=lambda:mat('PielAngel'); c['zapato']=lambda:mat('PielAngel'); g=Humano('Angel',c); pe=g.pelo; so=mat('CamisaB')
    g.casco('Lados',lambda x,y,z:max(sm(-.045,.015,y)*sm(-.115,-.045,z),sm(-.098,-.070,y)*sm(-.030,.015,z),sm(.098,.118,z+.45*min(0,y+.09))),mat('LadoP','#241814',.85,bump=.6,bumpe=90),.012)
    # copete: mechones fundidos en una sola masa
    rg=random.Random(5); L=[g.casco('PeloB',lambda x,y,z:sm(.100,.155,z+.24*y+.0),pe,.026)]
    for fila,(y0,z0,n,l) in enumerate(((-.150,.172,7,1.1),(-.115,.196,7,1.2),(-.060,.224,7,1.1),(.005,.232,6,1.0),(.065,.218,5,.9),(.115,.170,5,.8))):
        for i in range(n):
            x=((i+.5*(fila%2)*.8)/(n-1)*2-1)*(.135-.010*fila)+rg.uniform(-.010,.010); x=max(-.140,min(.140,x)); h=max(0,1-(x/.19)**2)**.5; z=z0*(.55+.45*h); y=y0*(.75+.25*h); d=l*(.036+.016*rg.random()); w=rg.uniform(.012,.034)
            L.append(tubo('Mech',[(x-.012,y+.050,z-.030),(x,y+.012,z+.006),(x+w*.6,y-.016,z+d*.7),(x+w*1.3,y-.020,z+d*1.05),(x+w*1.9,y-.006,z+d*1.12)],[.022,.030,.025,.015,.003],pe,g.h,nr=22,nu=12))
    for o in L: o.data.materials.clear()
    q=une(L,'Copete',pe,g.h,.0045,7); g.copete=q
    for s in(-1,1): tubo('Patilla',[(s*.166,-.056,.050),(s*.172,-.052,.005),(s*.170,-.054,-.034)],[.012,.012,.003],mat('LadoP'),g.h)
    toro('Cuell',(0,.006,.478),.070,.011,so,g.pe,(R(10),0,0),esc=(1.02,1,1)); loft('Orilla',[(-.176,.180,.150,-.002),(-.172,.190,.160,-.002),(-.150,.1905,.1605,-.002),(-.143,.186,.156,-.002)],so,g.pe,60,tapa=False,exp=.92)
    T=suaviza(c['torso'],40); z_=[q[0] for q in T]; P=[]   # franja blanca
    v=[];NU=60
    for z in(.215,.262):
        for i in range(NU): b=tau*i/NU; rx,ry,yc=[np.interp(z,z_,[k[j] for k in T]) for j in(1,2,3)]; S_=math.copysign(abs(sn(b))**.92,sn(b)); C_=math.copysign(abs(cs(b))**.92,cs(b)); v.append(((rx+.004)*S_,yc-(ry+.004)*C_,z))
    malla('Franja',v,rejilla(NU,2),so,g.pe)
    # calzoneta
    cz=g.cz_=mat('Calz','#ffffff',.85,img='tex/calzoneta.png',esc=(1,1),bump=.12,bumpe=120); loft('Cadera',suaviza([(-.215,.120,.100,0),(-.19,.160,.128,0),(-.14,.163,.131,0),(-.10,.150,.122,0)],14),cz,g.pe,44,uvk=(3,5)); g.short={s:Tubo('Short',cz,None,18,30,(1.5,1.6)) for s in(-1,1)}
    if flota: g.flot=pato(g.pe)
    return g
def pato(p,z=-.055):
    """flotador de patito alrededor de la cintura"""
    f=vac('Pato',(0,-.0,z),p); am=mat('PatoA','#ffb400',.28,coat=.7); na=mat('PatoN','#f5792a',.3,coat=.6); ne=mat('PatoO','#16120f',.15,coat=1); bl=mat('PatoB','#ffffff',.3,em=.6)
    toro('Aro',(0,0,0),.262,.084,am,f,nu=72,nv=28,esc=(1,1,.98))
    for i in range(24): a=tau*i/24; tubo('Cost',[((.262+.0848*cs(b))*cs(a),(.262+.0848*cs(b))*sn(a),.0835*sn(b)) for b in np.linspace(-1.2,1.9,9)],[.0004]+[.0016]*7+[.0004],mat('PatoC','#e08e00',.4),f,nr=20,nu=6)
    h=vac('PatoH',(0,-.335,.150),f); h.rotation_euler=(R(4),0,0); L=[esfera('ca',(0,0,.030),(.088,.092,.084),am,h),tubo('cue',[(0,.050,-.16),(0,.030,-.09),(0,.012,-.02)],[.075,.066,.068],am,h)]; une(L,'PatoCab',am,h,.005,6)
    esfera('PicoA',(0,-.100,.022),(.046,.046,.016),na,h,(R(-8),0,0)); esfera('PicoB',(0,-.090,.004),(.036,.036,.012),na,h,(R(10),0,0))
    for s in(-1,1): esfera('Ojo',(s*.048,-.072,.060),(.015,.010,.020),ne,h,(0,0,R(s*30))); esfera('OjB',(s*.050,-.082,.068),(.0055,.004,.006),bl,h)
    c=vac('PatoT',(0,.335,.05),f); tubo('Cola',[(0,-.03,-.03),(0,.03,.03),(0,.055,.085)],[.055,.040,.008],am,c); return f
def guacamaya(alas=0,n='G'):
    """guacamaya roja (Ara macao): roja, franja amarilla y azul en el ala, cara blanca. alas 0 cerradas, 1 abiertas"""
    g=vac('Guaca'); ro=mat('GRojo','#d8261f',.55,bump=.35,bumpe=60); am=mat('GAma','#f6bd22',.55,bump=.3,bumpe=60); az=mat('GAzul','#1c5fc4',.5,bump=.3,bumpe=60); bl=mat('GBla','#f7efe4',.6); pi=mat('GPico','#efe3cc',.3,coat=.5); ne=mat('GNeg','#1b1a1c',.3,coat=.5); pa=mat('GPata','#4a4446',.7)
    cu=vac('GCu',(0,0,.03),g); cu.rotation_euler=(R(-14),0,0); L=[loft('b',suaviza([(-.02,.018,.020,.030),(.03,.048,.050,.012),(.10,.062,.064,0),(.17,.052,.055,-.002),(.22,.040,.043,-.006)],24),ro,cu,30),esfera('c',(0,-.012,.245),(.052,.058,.054),ro,cu)]; une(L,'GCuerpo',ro,cu,.0035,4)
    cab=vac('GCab',(0,-.012,.245),cu)
    for s in(-1,1): esfera('Cara',(s*.026,-.026,-.002),(.023,.028,.026),bl,cab,(0,0,R(s*18))); esfera('Ojo',(s*.0495,-.034,.010),(.007,.009,.010),mat('GIris','#f3e27a',.2,coat=1),cab); esfera('Pup',(s*.0545,-.037,.010),(.0035,.0055,.006),ne,cab)
    tubo('PicoA',[(0,-.040,.016),(0,-.074,.012),(0,-.092,-.014),(0,-.084,-.040)],[.022,.021,.014,.002],pi,cab,nr=20,nu=14); tubo('PicoB',[(0,-.044,-.012),(0,-.066,-.020),(0,-.074,-.030)],[.016,.012,.003],ne,cab,nr=12,nu=12)
    for s in(-1,1):
        a=vac('Ala',(s*.052,.004,.165),cu); a.rotation_euler=(R(8),R(s*(6-0*alas)),0)
        for fi,(m,l0,w,nn,off) in enumerate(((az,.235,.022,6,.0),(am,.150,.022,5,.006),(ro,.095,.024,5,.012))):
            for i in range(nn):
                q=i/(nn-1); l=l0*(1-.30*q); y=-.020+.050*q; P=[(s*off,y,.0),(s*(off+.006),y+.006,-l*.5),(s*(off-.004),y+.020*(1-q)+.010,-l)]
                if alas: an=R(20+75*q*alas); P=[(s*off,y*.4,0),(s*l*.55*cs(an-.5),y*.4+.004,l*.55*sn(1.25-an)),(s*l*1.15*cs(an-.6),y*.4+.012,l*1.15*sn(1.1-an))]
                tubo('Plu',P,[w*.6,w*.62,w*.12],m,a,nr=16,nu=8)
        for k in(-1,1): tubo('Pata',[(s*.022,-.004,.045),(s*.024,-.012,.012),(s*.024+k*.009,-.034*(1 if k>0 else 1),-.002)],[.010,.007,.004],pa,g,nr=10,nu=8)
    for i,(m,l,x) in enumerate(((ro,.36,-.012),(ro,.38,.0),(ro,.35,.012),(az,.27,-.020),(az,.27,.020))): tubo('Cola',[(x*.5,.034,.05),(x,.070,-.08),(x*1.4,.090,-l*.75)],[.014,.013,.004],m,cu,nr=20,nu=8)
    return g
def mapa(p=None,e=1):
    """mapa doblado en acordeón"""
    o=vac('Mapa',(0,0,0),p); o.scale=(e,)*3; N=7; v=[];uv=[];F=[]
    for i in range(N):
        for z in(-.13,.13): v.append((-.20+.40*i/(N-1),.016*(i%2),z)); uv.append((i/(N-1),(z+.13)/.26))
    m=malla('MapaM',v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(N-1)],mat('MapaI','#fff',.8,img='tex/mapa.png'),o,uv,False); k=mat('MapaA','#e9dcb8',.85); q=malla('MapaR',[(a,b+.003,c) for a,b,c in v],[(2*i+1,2*i+3,2*i+2,2*i) for i in range(N-1)],k,o,uv,False); return o
# ================= ROBOT =================
class Robot:
    A,B,C_,N=.262,.215,.196,2.7
    def __init__(g,e=1):
        g.e=e; g.n='Robot'; g.root=vac('RRob'); g.root.scale=(e,)*3
        cr=g.cr=mat('Peltre','#f4ead2',.22,coat=.9); nt=cr.node_tree; 
        vo=nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=34; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],vo.inputs['Vector']); rr=nt.nodes.new('ShaderNodeMapRange'); [setattr(rr.inputs[i],'default_value',x) for i,x in((1,.10),(2,.16),(3,1),(4,0))]
        mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=lin('#f4ead2'); mx.inputs[7].default_value=lin('#5b86b8'); nt.links.new(vo.outputs['Distance'],rr.inputs[0]); nt.links.new(rr.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[2],nt.nodes['Principled BSDF'].inputs['Base Color'])
        az=g.az=mat('PelAz','#1d57a8',.2,coat=.9); go=g.go=mat('Goma','#2b3038',.7); me=mat('MetR','#c9ced2',.28,metal=.9)
        # cuerpo de pocillo
        g.cu=vac('Cu',(0,0,.27),g.root); loft('Poc',suaviza([(0,.105,.100,0),(.012,.150,.140,0),(.06,.186,.170,0),(.16,.208,.188,0),(.28,.200,.180,0),(.365,.176,.160,0),(.395,.150,.138,0)],36),cr,g.cu,56)
        toro('Or1',(0,0,.030),.160,.013,az,g.cu,esc=(1,.93,1)); toro('Or2',(0,0,.385),.163,.015,az,g.cu,esc=(1,.92,1))
        tubo('Asa',[(0,.165,.30),(0,.235,.325),(0,.270,.23),(0,.245,.13),(0,.175,.10)],[.018,.017,.017,.017,.018],az,g.cu,nr=30,nu=14)
        # cinco estrellas en el pecho
        def sup(x,z): zz=[0,.06,.16,.28,.365]; rx=np.interp(z,zz,[.15,.186,.208,.200,.176]); ry=np.interp(z,zz,[.14,.170,.188,.180,.160]); return -ry*math.sqrt(max(0,1-(x/rx)**2))
        for x,z in((0,.235),(-.055,.275),(.055,.275),(-.055,.195),(.055,.195)):
            P=[(x,sup(x,z)-.004,z)]
            for i in range(10): r=.021 if i%2==0 else .0088; a=tau*i/10; X=x+r*sn(a); Z=z+r*cs(a); P.append((X,sup(X,Z)-.004,Z))
            o=malla('Est',P,[(0,1+(i+1)%10,1+i) for i in range(10)],az,g.cu,None,False); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.005
        # cabeza
        for i in range(3): toro('Fue',(0,0,.415+.017*i),.062-.003*i,.011,go,g.cu)
        g.ca=vac('RCa',(0,0,.455),g.cu); g.h=vac('RH',(0,0,.185),g.ca); a,b,c,n=g.A,g.B,g.C_,g.N; v=[]; NU,NV=72,44
        for j in range(NV):
            t=math.pi*j/(NV-1)
            for i in range(NU): u=tau*i/NU; d=V((sn(t)*cs(u),sn(t)*sn(u),cs(t))); k=(abs(d.x/a)**n+abs(d.y/b)**n+abs(d.z/c)**n)**(-1/n); v.append(tuple(d*k))
        malla('Cabz',v,[q[::-1] for q in rejilla(NU,NV)],cr,g.h)
        pa=mat('Pant','#0c1626',.10,coat=1); co=[(.212*math.copysign(abs(cs(q))**.62,cs(q)),.138*math.copysign(abs(sn(q))**.62,sn(q))) for q in np.linspace(0,tau,72,endpoint=False)]
        g.parche('Panta',co,(0,-.004),.004,pa); P=[(x,g.sf(x,z-.004)-.006,z-.004) for x,z in co]; tubo('Marco',P+P[:1],.0115,az,g.h,nr=150,nu=12)
        for s in(-1,1):
            cil('Ore',(s*.262,.01,0),.062,.040,az,g.h,rot=(0,R(90),0),bev=.012); cil('Ore2',(s*.286,.01,0),.036,.018,cr,g.h,rot=(0,R(90),0),bev=.006); cil('Ore3',(s*.297,.01,0),.012,.012,me,g.h,rot=(0,R(90),0),bev=.003)
        # copete de plumas de guacamaya
        for i,(cx,an,L,ang) in enumerate((('#d62f2b',-24,.150,16),('#f3b41e',0,.185,8),('#1e6fd0',24,.150,16),('#d62f2b',-10,.120,-14),('#1e6fd0',12,.115,-14))):
            f=vac('Plu',(.014*sn(R(an))*2,.03,.185),g.h); f.rotation_euler=(R(-ang-14),R(an),0); v=[];NA,NB=22,9
            for j in range(NA):
                q=j/(NA-1); w=.031*(sn(math.pi*min(1,q*.93+.05))**.75)*(1-.25*q)
                for k in range(NB): u=k/(NB-1)*2-1; v.append((w*u,.060*q*q*(1 if ang>0 else 1.5)-.010*(1-u*u),L*q-.012*abs(u)*1.0))
            o=malla('Plum',v,rejilla(NB,NA,False),mat('Plu'+cx,cx,.55,coat=.15),f); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.006; tubo('Raq',[(0,.0605*q*q*(1 if ang>0 else 1.5)-.014,L*q) for q in np.linspace(0,.9,6)],[.0042,.004,.0034,.003,.002,.001],mat('Raq','#fff3d6',.6),f,nr=16,nu=8)
        cil('BaseP',(0,.028,.192),.036,.022,az,g.h,bev=.008)
        # cara (se rehace en cada pose)
        g.cara=[]; g.luz=mat('OjoR','#eafcff',.4,em=1.5); g.pup=mat('PupR','#10253f',.25,coat=1); g.bri=mat('BriR','#ffffff',.3,em=3); g.bo=mat('BocaR','#ff7d5c',.4,em=.9); g.boL=mat('BocaL','#eafcff',.4,em=1.5); g.ru=mat('RubR','#ff7d8c',.5,em=.55)
        # brazos y piernas
        g.br={s:(Tubo('BrR',go,None,30,16),vac('ManoR')) for s in(-1,1)}; g.manos={}
        for s in(-1,1):
            m=g.br[s][1]; m.rotation_mode='QUATERNION'; g.manos[s]={}
            for k in('abierta','punta','toma','puno','pulgar'): g.manos[s][k]=g.garra(m,s,k)
            esfera('HomR',(s*.196,0,.315),(.034,.040,.040),az,g.cu)
        g.pi={}
        for s in(-1,1):
            z=vac('PieR'); loft('Bota',suaviza([(0,.066,.098,-.022),(.018,.074,.106,-.024),(.050,.070,.094,-.016),(.080,.054,.064,.0),(.100,.046,.050,.004)],22),az,z,36); loft('Suel',[(-.010,.066,.100,-.022),(-.006,.075,.108,-.024),(.010,.075,.108,-.024),(.013,.070,.102,-.023)],go,z,36); toro('BotO',(0,.004,.100),.044,.010,cr,z); g.pi[s]=(Tubo('PiR',go,None,16,14),z)
    def sf(g,x,z): return -g.B*max(0,1-abs(x/g.A)**g.N-abs(z/g.C_)**g.N)**(1/g.N)
    def parche(g,n,co,ce,off,m):
        K=8; v=[(ce[0],g.sf(*ce)-off,ce[1])]; L=len(co); F=[]
        for k in range(1,K+1):
            for x,z in co: X=ce[0]+x*k/K; Z=ce[1]+z*k/K; v.append((X,g.sf(X,Z)-off,Z))
        for i in range(L): F.append((0,1+i,1+(i+1)%L))
        for k in range(K-1):
            for i in range(L): a=1+k*L+i; b=1+k*L+(i+1)%L; F.append((a,b,b+L,a+L))
        return malla(n,v,[q[::-1] if len(q)==4 else q for q in F],m,g.h)
    def garra(g,p,s,k):
        o=vac('G_'+k,(0,0,0),p); L=[cil('Pun',(.008,0,0),.036,.030,g.cr,o,rot=(0,R(90),0),bev=.008),toro('PunO',(.024,0,0),.034,.008,g.az,o,(0,R(90),0))]
        cu={'abierta':((4,10),)*3,'punta':((2,4),(80,95),(84,95)),'toma':((36,46),)*3,'puno':((80,95),)*3,'pulgar':((82,95),)*3}[k]; M=[esfera('Pal',(.058,0,0),(.044,.044,.027),g.az,o)]
        for i,q in enumerate((-1,0,1)):
            y=-q*s*.027; a=R(cu[i][0]); b=R(sum(cu[i])); la=-q*s*(.20 if k=='abierta' else .03); P0=V((.080,y,0)); P1=P0+V((cs(a),la,-sn(a)))*.040; P2=P1+V((cs(b),la,-sn(b)))*.034; M.append(tubo('DeR',[P0,P1,P2],[.0175,.0175,.0150],g.az,o,nr=16,nu=12))
        T={'pulgar':[(.040,.030,.0),(.052,.062,.004),(.056,.098,.006)],'abierta':[(.036,.028,0),(.056,.060,-.004),(.080,.080,-.004)],'toma':[(.036,.028,-.004),(.056,.050,-.026),(.078,.044,-.052)]}.get(k,[(.036,.028,-.004),(.062,.040,-.026),(.088,.018,-.036)]); M.append(tubo('PuR',[V((a,b*s,c)) for a,b,c in T],[.019,.018,.0155],g.az,o,nr=16,nu=12))
        return L+[une(M,'GaM',g.az,o,.0038,5)]
    def pon(g,root=(0,0,0,0),lean=(0,0,0),cab=(0,0,0),mira=(0,0),ojo=(1,1),lid=(0,0),feliz=0,ceja=(0,0),boca=(0,.6),R_=None,L_=None,pies=None,sube=0,guino=0):
        """ojo: escala (ancho,alto). lid: recorte de arriba (0..1) e inclinación. feliz: ojo en arco. ceja: (alto, enojo). boca: (abre 0..1, sonrisa -1..1)"""
        e=g.e; g.root.location=root[:3]; g.root.rotation_euler=(0,0,R(root[3])); g.cu.location=(0,0,.27+sube); g.cu.rotation_euler=[R(q) for q in lean]; g.ca.rotation_euler=[R(q) for q in cab]
        for o in g.cara: D.objects.remove(o,do_unlink=True)
        g.cara=[]; W=np.linspace(0,tau,48,endpoint=False)
        for s in(-1,1):
            ex,ez=s*.088,.022; rx,rz=.050*ojo[0],.062*ojo[1]; F=max(feliz,guino if s>0 else 0)
            def cont(kx,kz):
                P=[]
                for a in W:
                    x=kx*cs(a); z=kz*sn(a); top=kz*(1-2*lid[0]+lid[1]*s*(x/kx)); z=min(z,top)
                    if F: z=max(z,-kz+F*kz*1.75*(1-(x/kx)**2)**.8) if F<1 else z
                    P.append((x,z))
                return P
            if F>.5:
                A=np.linspace(-1,1,16); g.cara.append(tubo('OjF',[(ex+q*rx*1.0,g.sf(ex+q*rx,ez-.02+.050*(1-q*q))-.008,ez-.022+.050*(1-q*q)) for q in A],[.006]+[.0115]*14+[.006],g.luz,g.h,nr=40,nu=10))
            else:
                C=cont(rx,rz); g.cara.append(g.parche('OjR',C,(ex,ez),.0075,g.luz)); mx,mz=mira[0]*.0011,mira[1]*.0011; pr=.027*min(ojo); top=lambda x:rz*(1-2*lid[0]+lid[1]*s*(x/rx))
                Pp=[]
                for a in W: x=pr*cs(a)+mx; z=pr*1.18*sn(a)+mz; Pp.append((x-mx,min(z,top(x)-.002)-mz))
                g.cara.append(g.parche('PuR',Pp,(ex+mx,ez+mz),.0100,g.pup)); g.cara.append(g.parche('BrR',[(.0085*cs(a),.0095*sn(a)) for a in W],(ex+mx-.009,ez+min(mz+.012,top(mx)-.016)),.0125,g.bri))
            cz=ez+rz+.020+ceja[0]; Q=[(ex+q*.034,cz+.010*(1-q*q)-s*q*ceja[1]*.012) for q in np.linspace(-1,1,9)]; Q=[(x,min(z,.118)) for x,z in Q]; g.cara.append(tubo('CeR',[(x,g.sf(x,z)-.008,z) for x,z in Q],[.003]+[.0062]*7+[.003],g.luz,g.h,nr=24,nu=8))
            g.cara.append(g.parche('RuR',[(.019*cs(a),.010*sn(a)) for a in W],(s*.150,-.052),.0075,g.ru))
        o,sr=boca; zb=-.074; w=.040+.012*max(0,sr)
        if o<.08:
            g.cara.append(tubo('BoR',[(q*w,g.sf(q*w,zb+sr*.018*(q*q-.5))-.008,zb+sr*.018*(q*q-.5)) for q in np.linspace(-1,1,11)],[.004]+[.0062]*9+[.004],g.boL,g.h,nr=30,nu=8))
        else:
            h=.012+.036*o; up=[(q*w*(1-.12*o),sr*.014*(q*q)+.006) for q in np.linspace(-1,1,20)]; lo=[(q*w*(1-.12*o),sr*.014*(q*q)+.006-h*(1-abs(q)**2.4)**.6) for q in np.linspace(1,-1,20)[1:-1]]; C=[(x,z) for x,z in up+lo]; cz=float(np.mean([z for _,z in C])); C=[(x,z-cz) for x,z in C][::-1]; g.cara.append(g.parche('BoR',[(x*1.0,z) for x,z in C],(0,zb+cz),.0075,g.boL)); g.cara.append(g.parche('BoI',[(x*.80,z*.68-.001) for x,z in C],(0,zb+cz),.0095,g.bo))
        M=Matrix.Translation(V(root[:3]))@Matrix.Rotation(R(root[3]),4,'Z')@Matrix.Scale(e,4); MC=M@Matrix.Translation(V((0,0,.27+sube)))@Euler([R(q) for q in lean]).to_matrix().to_4x4(); g.M=MC; M3=MC.to_3x3().normalized(); g.mw={}
        for s,h in((-1,R_),(1,L_)):
            h=h or {}; S0=MC@V((s*.200,0,.315)); w=h.get('w'); T=V(h['pos']) if w else MC@V(h.get('pos',(s*.285,-.04,.10))); de=V(h.get('dedos',(s*.10,-.25,-1))); pa=V(h.get('palma',(-s,0,0))); 
            if not w: de=M3@de; pa=M3@pa
            de=de.normalized(); pa=(pa-de*pa.dot(de)).normalized(); po=M3@V(h.get('polo',(s*.8,.4,-.5))); L=.200*e; k=ik(S0,T,L,L,po); d=(T-S0); 
            if d.length>L*2: T=S0+d.normalized()*L*1.999
            g.br[s][0].pon([S0,S0+(k-S0)*.5+(k-(S0+T)/2)*.10,k*.92+(S0+T)*.04,T+(k-T)*.5+(k-(S0+T)/2)*.10,T],[.021*e]*5); m=g.br[s][1]; m.location=T; m.scale=(e,)*3; m.rotation_quaternion=Matrix((de,(-pa).cross(de),-pa)).transposed().to_quaternion(); g.mw[s]=(T,de,pa); fo=h.get('forma','abierta')
            for n,l in g.manos[s].items():
                for o_ in l: o_.hide_render=n!=fo
        for s in(-1,1):
            p,giro=(pies or {}).get(s,((s*.095,0,0),s*8)); T,z=g.pi[s]; f=M@V(p); z.location=f; z.scale=(e,)*3; z.rotation_euler=(0,0,g.root.rotation_euler.z+R(giro)); a=MC@V((s*.085,0,.02)); b=f+V((0,0,.095*e)); T.pon([a,(a+b)/2+M3@V((s*.008,-.012,0)),b],[.030*e]*3)
