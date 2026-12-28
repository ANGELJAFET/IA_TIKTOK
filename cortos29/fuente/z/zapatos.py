"""zapatos por pisos: cada uno es una pila de contornos de pie; lado=-1 derecho, +1 izquierdo (el personaje mira a -Y). Punta hacia -Y, largo 1 (talla en metros)."""
from motor_k import *
import bmesh
CUR_=.20         # cuánto se tuerce la punta hacia adentro
def _cx(y,lado,c=1.): u=max(0,min(1,(.5-y))); return -lado*-1*CUR_*c*(u**2.0)*-1*1.   # el derecho dobla la punta hacia -X (hacia el otro pie)
def contorno(F,w,B=0.,n=40,lado=1,c=1.,pu=1.,yb=.5,ta=.80,cv=2.6):
    """F: hasta dónde llega adelante (0 talón, 1 punta); B: cuánto entra atrás; w medio ancho; ta: ancho del talón"""
    y0=yb-B; y1=yb-F; P=[]
    for i in range(n):
        a=tau*i/n; ca,sa=cs(a),sn(a); q=(abs(ca)**cv+abs(sa)**cv)**(-1/cv); yy=(y0+y1)/2-(y0-y1)/2*sa*q; u=(yb-yy); an=w*(ta+(1-ta)*ss(.15,.62,u)); x=ca*q*an; med=(x*lado<0)
        # la punta: el lado de adentro es más largo
        yy-= .045*pu*ss(.70,1.0,u)*(-x*lado/max(w,1e-6)); P.append((x+_cx(yy,lado,c),yy))
    return P
def pila(n,cap,m,p,lado,c=1.,nn=40,tapa=(True,False),cv=2.6,pu=1.):
    """cap: [(z,F,B,w[,zfrente])]"""
    v=[]
    for q in cap:
        z,F,B,w=q[:4]; zf=q[4] if len(q)>4 else 0; C=contorno(F,w,B,nn,lado,c,pu,cv=cv); ys=[y for _,y in C]; a,b=min(ys),max(ys)
        for x,y in C: v.append((x,y,z+zf*((b-y)/(b-a+1e-9))**2))
    f=[q[::-1] for q in rejilla(nn,len(cap))]; f=[q[::-1] for q in f]
    if tapa[0]: f.append(tuple(range(nn))[::-1])
    if tapa[1]: k=(len(cap)-1)*nn; f.append(tuple(range(k,k+nn)))
    return malla(n,v,f,m,p)
def cuero(c,br=.42): return wm('Cue'+c+str(br),lambda:(lambda g:g.fin(g.mz(g.rg(g.ru(g.P,3,5),.35,.7,0,.35),c,'#2a1a12'),br,g.bu(g.ma('ADD',g.vo(g.P,55),g.ru(g.P,8,5)),.12,.004),0,Coat_Weight=.15).m)(G('Cue'+c)))
def liso(c,br=.6): return pinta('Zl'+c,c,br,.10,3,.15)
def lazo(p,pos,m,e=1.,inc=0,r=.013):
    """moño bien hecho: dos orejas, dos puntas y el nudo"""
    g=vac('LazV',pos,p); g.rotation_euler=(R(inc),0,0); g.scale=(e,)*3
    for s in(-1,1):
        tubo('LzO',[(0,0,0),(s*.07,-.02,.05),(s*.15,-.03,.05),(s*.17,-.035,.005),(s*.12,-.045,-.015),(s*.05,-.03,.0),(0,0,0)],r,m,g,nu=8); tubo('LzP',[(0,-.01,0),(s*.045,-.06,-.005),(s*.09,-.12,-.035)],r*.9,m,g,nu=8); esfera('LzC',(s*.092,-.123,-.037),(.015,.018,.014),m,g,nu=10,nv=6)
    esfera('LzN',(0,-.012,.006),(.030,.026,.024),m,g,nu=14,nv=9); return g
def frente(cap,z,lado,c):
    """punto del empeine a la altura z"""
    for a,b in zip(cap,cap[1:]):
        if a[0]<=z<=b[0]: u=(z-a[0])/(b[0]-a[0]+1e-9); F=a[1]+(b[1]-a[1])*u; w=a[3]+(b[3]-a[3])*u; y=.5-F; return y,_cx(y,lado,c),w
    q=cap[-1]; y=.5-q[1]; return y,_cx(y,lado,c),q[3]
def cordones(p,cap,zs,m,lado,c,an=.075,moño=True,eoj=None):
    for i,z in enumerate(zs):
        y,x,w=frente(cap,z,lado,c); y2,x2,_=frente(cap,z+.03,lado,c)
        for s in(-1,1): tubo('Cdn',[(x-s*an,y+.020,z-.004),(x,y-.006,z+.016),(x2+s*an,y2+.020,z+.030)],.0115,m,p,nu=7)
        if eoj is not None: [esfera('Ojal',(x+s*an*1.12,y+.022,z),(.016,.012,.016),eoj,p,nu=10,nv=6) for s in(-1,1)]
    if moño: z=zs[-1]+.045; y,x,_=frente(cap,z,lado,c); lazo(p,(x,y-.012,z+.012),m,1.,-20)
# ---- receta de cada forma: devuelve capas del empeine
def tipo(n,p,lado,c1='#c23a2e',c2='#f4ead6',c3='#ffffff'):
    A,B_,L3=liso(c1),liso(c2),liso(c3,.8); la=mat('Laton','#d9a441',.3,metal=.9); S=lado
    def suela(m,h=.09,w=.185,F=1.,c=1.,z=0): pila('Sue',[(z,F-.03,.02,w-.015),(z+.012,F,.0,w),(z+h-.01,F,.0,w),(z+h,F-.012,.01,w-.008)],m,p,S,c,tapa=(True,True))
    def cuello(cap,m,c=1.,gr=.022):
        z,F,B,w=cap[-1][:4]; inn=[(z+gr*.4,F-.012,B+.012,w-.012),(z+gr*.3,F-.035,B+.035,w-.034),(z-.03,F-.045,B+.045,w-.042),(max(.11,cap[0][0]+.02),F-.03,B+.06,w-.05)]; pila('Emp',cap,m,p,S,c,tapa=(False,False)); pila('Den',[cap[-1][:4]]+inn,liso('#3a2a22',.9),p,S,c,tapa=(False,True))
    if n=='tenis':
        suela(B_,.115,.195); C=[(.10,.985,.012,.182),(.20,.97,.012,.180),(.27,.90,.012,.168),(.33,.78,.015,.150),(.39,.66,.02,.130),(.44,.58,.022,.118),(.48,.54,.02,.112)]; cuello(C,A); pila('Pun',[(.105,.995,.60,.187),(.20,.982,.62,.184),(.262,.915,.64,.150),(.278,.86,.68,.10)],B_,p,S,1.,tapa=(False,True)); cordones(p,C,(.30,.355,.41),L3,S,1.)
    elif n=='rojo':   # los que hizo la mamá
        suela(cuero('#8a4a28'),.06,.180); pila('Tac',[(0,.26,.0,.165),(.10,.26,.0,.165)],cuero('#6a3418'),p,S,1.,tapa=(True,True)); pila('Vir',[(.058,1.005,-.004,.188),(.082,1.005,-.004,.188)],cuero('#e2b06a'),p,S,1.,tapa=(True,True)); C=[(.08,.98,.012,.172),(.17,.965,.012,.172),(.24,.90,.012,.160),(.30,.78,.015,.140),(.36,.67,.02,.122),(.41,.60,.022,.112),(.45,.56,.02,.108)]; cuello(C,cuero('#c4201c',.28)); cordones(p,C,(.275,.325,.375),liso('#fff3dc',.8),S,1.,eoj=la)
        y=-.36; h=[(.0,-.03),(.032,.004),(.030,.024),(.014,.030),(0,.016),(-.014,.030),(-.030,.024),(-.032,.004)]; poly('Cor',[(a*1.15,b*1.15) for a,b in h],.012,liso('#ffd36a',.4),p,(S*.163*1-.0+_cx(.25,S),.28,.27),(0,0,R(90)),.003)
    elif n=='bota':
        suela(liso('#5a3a26',.8),.11,.200); C=[(.10,.985,.0,.188),(.20,.97,.0,.186),(.28,.86,.0,.170),(.36,.68,.0,.152),(.46,.585,.0,.142),(.62,.56,.0,.144),(.80,.57,-.01,.152),(.92,.58,-.02,.160),(.95,.585,-.022,.164)]; cuello(C,A); pila('Ban',[(.80,.585,-.02,.162),(.86,.592,-.026,.168)],B_,p,S,1.,tapa=(False,False)); lazo(p,(_cx(.5-.60,S),-.105,.84),L3,1.15,0)
    elif n=='botin':
        suela(liso('#e0c08a',.8),.11,.195); C=[(.10,.98,.0,.184),(.20,.96,.0,.182),(.28,.87,.0,.168),(.35,.72,.0,.150),(.44,.61,.0,.134),(.54,.575,.0,.130),(.62,.575,.0,.134),(.65,.58,-.005,.140)]; cuello(C,A); cordones(p,C,(.31,.37,.43,.49,.55),B_,S,1.,eoj=la)
    elif n=='chancleta':
        pila('Sue',[(0,.98,.02,.175),(.012,1.,.0,.190),(.05,1.,.0,.190),(.06,.99,.01,.182)],A,p,S,1.,tapa=(True,True)); pila('Plt',[(.060,.97,.03,.172),(.072,.965,.035,.168)],B_,p,S,1.,tapa=(False,True)); y=.5-.80; x=_cx(y,S)-S*.035
        for s in(-1,1): tubo('Tir_',[(x,y,.07),(x+s*.03,y+.05,.145),(x+s*.12,y+.20,.17),(_cx(.08,S)+s*.165,.10,.065)],[.022,.030,.034,.028],A,p,nu=10)
        lazo(p,(x,y+.035,.165),L3,.95,-12)
    elif n=='payaso':
        suela(liso('#f7c632',.5),.10,.23,1.,.8); C=[(.09,.99,.02,.215),(.17,1.0,.02,.232),(.27,.985,.02,.226),(.35,.92,.02,.196),(.385,.80,.02,.160),(.395,.66,.022,.130),(.43,.55,.022,.115),(.50,.50,.02,.108)]; cuello(C,A,.8); 
        for i,(xx,yy,zz) in enumerate(((.10,-.30,.335),(-.10,-.33,.325),(.0,-.18,.375),(.17,-.16,.26),(-.17,-.18,.26))): esfera('Lun',(xx+_cx(yy,S,.8),yy,zz),(.034,.034,.014),B_,p,(R(0 if abs(xx)<.15 else 0),R(50*(xx/.17)) if abs(xx)>.15 else R(xx*150),0),nu=16,nv=8)
        lazo(p,(_cx(-.06,S,.8),-.055,.425),liso('#3f7fc4',.7),1.6,-14,.018)
    elif n=='tacon':
        v=[]; ny=34; nx=9
        def zz(y): u=(.5-y); return .30*(1-ss(.10,.62,u))+.02
        def cuerpo(nm,m,dz0,dz1,w0,top=False):
            V_=[];
            for j in range(ny):
                y=.5-j/(ny-1); u=.5-y; w=w0*(.62+.38*ss(.15,.66,u))*(1-max(0,(u-.72)/.28)**2.6)**.5*(min(1,u/.06+.2))**.5
                for i in range(nx): s=-1+2*i/(nx-1); V_.append((s*w+_cx(y,S),y,zz(y)+dz0))
                for i in range(nx): s=1-2*i/(nx-1); V_.append((s*w+_cx(y,S),y,zz(y)+dz1))
            malla(nm,V_,[q for q in rejilla(nx*2,ny)]+[tuple(range(nx*2))[::-1],tuple(range((ny-1)*nx*2,ny*nx*2))],m,p)
        cuerpo('Sue',liso('#3a2018'),0,.035,.165); tubo('Tac_',[(0,.42,.32),(0,.43,.16),(0,.435,.0)],[.075,.034,.030],A,p,nu=14)
        cap=[]; K=26
        for j in range(12):
            y=-.10-.40*j/11; u=.5-y; w=.165*(.62+.38*ss(.15,.66,u))*(1-max(0,(u-.72)/.28)**2.6)**.5+.004; h=.155*(1-(max(0,(u-.60)/.41))**2.2)
            for i in range(K): a=math.pi*i/(K-1); cap.append((w*cs(a)+_cx(y,S),y,zz(y)+.03+max(.0,h)*sn(a)**.75))
        o=malla('Emp',cap,rejilla(K,12,False),A,p); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.014
        tl=[]
        for j in range(12):
            a=math.pi*j/11; 
            for z_ in(0,.17): tl.append((.112*cs(a)*(1+.03*(z_>0)),.36+.125*sn(a),.335+z_*(.55+.45*sn(a))))
        o=malla('Tal',tl,[(2*j,2*j+2,2*j+3,2*j+1) for j in range(11)],A,p); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.014; lazo(p,(_cx(-.12,S),-.115,zz(-.10)+.185),B_,1.0,-6)
    elif n=='mocasin':
        suela(cuero('#3a2218'),.07,.185); C=[(.065,.985,.01,.176),(.15,.975,.01,.180),(.22,.93,.012,.168),(.27,.80,.015,.146),(.305,.64,.02,.126),(.335,.54,.02,.114)]; cuello(C,cuero(c1)); y=.5-.72; tubo('Bnd',[(_cx(y,S)-.150,y+.03,.20),(_cx(y,S)-.09,y+.01,.275),(_cx(y,S),y,.302),(_cx(y,S)+.09,y+.01,.275),(_cx(y,S)+.150,y+.03,.20)],.022,cuero(c1),p,nu=10); lazo(p,(_cx(y,S),y-.012,.322),cuero('#e2b06a'),.9,-16)
    elif n=='bailarina':
        suela(cuero('#d9b58a'),.035,.165); C=[(.03,.985,.01,.158),(.10,.975,.01,.162),(.17,.93,.012,.146),(.195,.86,.015,.128),(.20,.80,.018,.120)]; cuello(C,A); y=.5-.88; lazo(p,(_cx(y,S),y+.02,.222),B_,1.0,-4)
    elif n=='conejo':
        suela(liso('#e6d8c4'),.06,.215); C=[(.05,.985,.0,.208),(.15,.99,.0,.224),(.25,.95,.0,.206),(.32,.82,.01,.17),(.35,.66,.015,.145),(.38,.58,.015,.135)]; pe=mat('Peluche'+c1,c1,.95,bump=.8,bumpe=60); cuello(C,pe); y=-.33
        for s in(-1,1): esfera('OrC',(_cx(-.16,S)+s*.075,-.15,.46),(.045,.030,.135),pe,p,(R(20),R(s*14),0),nu=20,nv=12); esfera('OrI',(_cx(-.16,S)+s*.078,-.178,.455),(.025,.012,.095),liso('#f2a0ac',.8),p,(R(20),R(s*14),0),nu=16,nv=10); esfera('OjC',(_cx(-.36,S)+s*.080,-.395,.245),(.020,.014,.026),mat('OjoN','#1c1214',.12,coat=1),p,nu=14,nv=9)
        esfera('NaC',(_cx(-.44,S),-.468,.205),(.026,.018,.020),liso('#e8697a',.4),p,nu=14,nv=9); lazo(p,(_cx(-.12,S),-.165,.352),liso('#5fa8d3',.7),1.0,-20)
    elif n=='vaquera':
        suela(cuero('#4a2a18'),.05,.172,1.02,1.1); pila('Tac',[(0,.24,.02,.135),(.05,.26,.0,.15),(.12,.27,.0,.155)],cuero('#4a2a18'),p,S,1.,tapa=(True,True)); C=[(.05,1.01,.0,.160),(.15,.985,.0,.164),(.23,.87,.0,.154),(.32,.68,.0,.140),(.44,.58,.0,.132),(.62,.56,-.005,.138),(.80,.57,-.015,.150),(.86,.575,-.02,.155)]; cuello(C,cuero(c1)); 
        for s in(-1,1):
            for k in range(3): z0=.46+.11*k; tubo('Bor',[(s*(.145+.004*k),.34,z0),(s*(.150+.004*k),.22,z0+.07),(s*(.145+.004*k),.10,z0)],.008,B_,p,nu=6)
        lazo(p,(_cx(-.08,S),-.095,.70),L3,1.05,0)
    elif n=='bebe':
        suela(B_,.09,.235,1.,.8); C=[(.08,.985,.0,.222),(.20,.985,.0,.232),(.32,.93,.0,.214),(.40,.78,.0,.184),(.46,.66,.0,.166),(.58,.64,.0,.166),(.62,.645,-.004,.172)]; cuello(C,A,.8); lazo(p,(_cx(-.18,S,.8),-.175,.475),L3,1.5,-10,.017)
    elif n=='taquetes':
        for i,(a,b) in enumerate(((.08,.36),(-.08,.36),(.08,.20),(-.08,.20),(.11,-.08),(-.11,-.08),(.10,-.24),(-.10,-.24),(.05,-.38),(-.07,-.38))): cil('Taq',(a+_cx(b,S),b,.025),.026,.05,B_,p,r2=.034,nu=12)
        pila('Sue',[(.045,.98,.02,.165),(.055,1.,.0,.176),(.09,1.,.0,.176)],liso('#22252b',.4),p,S,1.,tapa=(True,True)); C=[(.085,.99,.005,.170),(.17,.975,.005,.172),(.24,.89,.01,.156),(.30,.77,.012,.138),(.36,.65,.015,.122),(.42,.57,.015,.114),(.46,.55,.012,.112)]; cuello(C,A); [tubo('Ray',[(s*(.166-.012*k)+_cx(.02-.09*k,S),.07-.09*k,.105),(s*(.150-.012*k)+_cx(.02-.09*k,S),.01-.09*k,.21),(s*.112+_cx(-.02-.09*k,S),-.03-.06*k,.300-.02*k)],.013,B_,p,nu=6) for s in(-1,1) for k in range(3)]; cordones(p,C,(.27,.325,.38),L3,S,1.)
    elif n=='alpargata':
        g=vac('Yut',(0,0,0),p); [pila('Yu',[(.022*k,1.,.0,.186),(.022*k+.011,1.008,-.006,.193),(.022*k+.022,1.,.0,.186)],liso('#d9b77c',.95),g,S,1.,tapa=(k==0,k==3)) for k in range(4)]; C=[(.085,.98,.01,.176),(.15,.97,.01,.176),(.215,.90,.012,.160),(.255,.76,.015,.140),(.285,.62,.02,.120),(.305,.55,.02,.112)]; cuello(C,A); lazo(p,(_cx(-.13,S),-.135,.298),B_,1.1,-14)
    elif n=='zueco':
        ma=madera('MadZu','#d8a25a'); pila('Sue',[(0,.90,.04,.165),(.04,.97,.0,.185),(.10,1.0,.0,.196)],ma,p,S,1.,tapa=(True,False)); C=[(.10,1.,.0,.196),(.20,1.01,.0,.198,.02),(.28,.95,.0,.182,.06),(.33,.80,.01,.160,.03),(.35,.66,.02,.138),(.36,.60,.025,.128)]; cuello(C,ma); [esfera('Flo',(_cx(-.30,S)+.055*cs(tau*k/6),-.33+.05*sn(tau*k/6),.342-.02*sn(tau*k/6)*-1),(.026,.026,.012),A,p,(R(18),0,0),nu=14,nv=8) for k in range(6)]; esfera('Flo',(_cx(-.30,S),-.33,.352),(.022,.022,.014),liso('#f7c632'),p,nu=14,nv=8); lazo(p,(_cx(-.10,S),-.13,.368),L3,.9,-8)
    elif n=='sandalia':
        suela(cuero('#a8703c'),.06,.186); 
        for y,h in((-.20,.17),(.03,.215),(.26,.20)):
            w=.168 if y<.2 else .140; tubo('Cor_',[(_cx(y,S)-w,y,.05),(_cx(y,S)-w*.86,y,.05+h*.62),(_cx(y,S),y,.05+h),(_cx(y,S)+w*.86,y,.05+h*.62),(_cx(y,S)+w,y,.05)],[.034]*5,A,p,nu=10)
        lazo(p,(_cx(-.20,S),-.235,.235),B_,1.,-10)
    elif n=='patin':
        C=[(.20,.98,.0,.170),(.29,.965,.0,.172),(.37,.87,.0,.158),(.44,.72,.0,.142),(.53,.60,.0,.130),(.65,.565,.0,.128),(.76,.57,.0,.134),(.79,.575,-.004,.140)]; cuello(C,A); pila('Sue',[(.165,.985,.0,.168),(.205,.99,.0,.174)],liso('#e9e2d2',.5),p,S,1.,tapa=(True,True)); ac=mat('Acero','#aab4bd',.3,metal=.9); bl('Eje',(0,.0,.150),(.07,.72,.03),ac,p,.008)
        for y in(-.28,.28): cil('EjeT',(_cx(y,S),y,.075),.016,.34,ac,p,rot=(0,R(90),0),nu=10); [cil('Rue',(_cx(y,S)+s*.125,y,.075),.075,.070,B_,p,rot=(0,R(90),0),nu=22,bev=.014) for s in(-1,1)]; bl('Sop',(_cx(y,S)*.6,y,.115),(.05,.06,.08),ac,p,.008)
        cordones(p,C,(.40,.47,.54,.61),L3,S,1.)
    elif n=='escolar':
        suela(liso('#1a1716',.5),.08,.184); C=[(.075,.985,.01,.176),(.17,.97,.01,.176),(.24,.90,.012,.160),(.30,.76,.015,.138),(.35,.65,.02,.120),(.40,.58,.02,.112)]; cuello(C,cuero(c1,.2)); cordones(p,C,(.27,.32),liso('#2b2623',.7) if c3=='#ffffff' else L3,S,1.)
    elif n=='montana':
        [bl('Tco',(s*.115+_cx(y,S),y,.02),(.10,.07,.05),liso('#2a2624',.8),p,.01) for s in(-1,1) for y in(-.36,-.24,-.12,.0,.20,.32,.43)]; suela(liso('#2a2624',.8),.10,.200,z=.03); C=[(.125,.985,.0,.190),(.24,.965,.0,.190),(.32,.86,.0,.172),(.39,.70,.0,.152),(.48,.60,.0,.138),(.60,.58,.0,.138),(.68,.59,-.01,.148),(.72,.595,-.015,.154)]; cuello(C,cuero(c1)); cordones(p,C,(.35,.41,.48,.55),liso('#e8564c',.8),S,1.,eoj=la)
TIPOS=[('tenis','#2f8f8a','#f4ead6'),('bota','#f2b632','#d9552f'),('chancleta','#3f7fc4','#f7d26a'),('payaso','#e0402e','#ffd23f'),('botin','#8a4a28','#f0dcb0'),('mocasin','#7a3f24','#e2b06a'),('bailarina','#ef8fa8','#fff3f0'),('conejo','#f6efe6','#f2a0ac'),('vaquera','#a85a2a','#f4e2b8'),('bebe','#8fd0e8','#ffffff'),('taquetes','#5cc23f','#ffffff'),('alpargata','#26508a','#f4ead6'),('zueco','#e0402e','#f4ead6'),('tacon','#c2417a','#ffe6ef'),('sandalia','#d98a3a','#fff3dc'),('patin','#f4f1ea','#ff7a45'),('escolar','#231d1b','#3a302c'),('montana','#6f5a34','#d9b56a')]
TIPOS2=[('tenis','#e8564c','#ffffff'),('bota','#3f8f4a','#f4e2b8'),('chancleta','#ef6f8f','#fff3dc'),('botin','#3a2c28','#e8b04a'),('bailarina','#7a6bb5','#fff3f0'),('alpargata','#e8a83a','#fff3dc'),('tacon','#2f6f86','#f4ead6'),('tenis','#f2b632','#2f2a28'),('mocasin','#2f4a5a','#e2b06a'),('bebe','#f7a8b8','#ffffff'),('vaquera','#4a2a20','#f2b632'),('sandalia','#4aa39a','#fff3dc')]
TODOS=TIPOS+TIPOS2
_MZ={}
def molde(i,lado):
    """malla única (varios materiales) del zapato i de TODOS, o de un nombre+colores"""
    k=(i,lado)
    if k in _MZ:
        try: _MZ[k].name; return _MZ[k]
        except ReferenceError: pass
    q=(i if isinstance(i,tuple) else TODOS[i]) ; g=vac('Mol',(0,0,0)); tipo(q[0],g,lado,*q[1:]); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); L=[]
    def baja_(o):
        for c in o.children: L.append(c); baja_(c)
    baja_(g); v=[];f=[];mi=[];ms=[]
    for o in L:
        if o.type!='MESH': continue
        e=o.evaluated_get(dg); m=e.to_mesh(); M=o.matrix_world; b=len(v); mt=o.data.materials[0]
        if mt not in ms: ms.append(mt)
        neg=M.determinant()<0; v+=[tuple(M@x.co) for x in m.vertices]
        for p_ in m.polygons: f.append(tuple(b+j for j in (p_.vertices if not neg else reversed(p_.vertices)))); mi.append(ms.index(mt))
        e.to_mesh_clear()
    me=D.meshes.new('ZapM'); me.from_pydata(v,[],f); [me.materials.append(m) for m in ms]; me.polygons.foreach_set('material_index',mi); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=R(42)); me.update()
    for o in L+[g]: D.objects.remove(o)
    _MZ[k]=me; return me
def zap(i,lado,loc=(0,0,0),rz=0,L=.36,p=None,rot=None,n='Zapato'):
    """un zapato puesto en el mundo; L largo en metros; rz=0 punta hacia -Y"""
    o=D.objects.new(n,molde(i,lado)); lib.S.collection.objects.link(o); o.parent=p; o.location=loc; o.scale=(L,)*3; o.rotation_euler=rot or (0,0,R(rz)); return o
ROJO=('rojo','#c4201c')
DER,IZQ=-1,1
