"""El salar que refleja: el agua manda la mirada a OTRO mundo (portal), igual en todo menos en quién está."""
from base3 import *
import real as RL, lib
G=RL.G; OFF=V((0,-1500.,0))        # el mundo del reflejo vive a 1.5 km, derecho y sin voltear
AG={}
def cielo(elev=34,rot=205,fz=.15,nubes=.55,sem=2.,sol_e=4.6,sol_c='#ffe6c2',col_nube=('#8fa0ba','#fffaf2'),tinte=None,cerro=('#7f97bd','#587099','#f2f5fa'),expn=1.,ho=None,est=(1,1,0),estre=0):
    """cielo simétrico: abajo del horizonte es el mismo cielo, con cerros nevados lejanos"""
    w=D.worlds.new('W'); lib.S.world=w; w.use_nodes=True; t=w.node_tree; N=t.nodes; g=G.__new__(G); g.t=t; bg=next(x for x in N if x.type=='BACKGROUND')
    d0=g.nd('ShaderNodeTexCoord').outputs['Generated']; se=g.nd('ShaderNodeSeparateXYZ',{0:d0}); z=g.ma('ABSOLUTE',se.outputs[2]); d=g.nd('ShaderNodeCombineXYZ',{0:se.outputs[0],1:se.outputs[1],2:z}).outputs[0]
    sk=g.nd('ShaderNodeTexSky',sky_type='MULTIPLE_SCATTERING'); sk.sun_disc=False; sk.sun_elevation=R(elev); sk.sun_rotation=R(rot); sk.altitude=3600; sk.aerosol_density=.4; g.pon(sk.inputs[0],d)
    zz=g.ma('ADD',z,.16); p=g.nd('ShaderNodeVectorMath',{0:g.esc(d,est),3:g.ma('DIVIDE',1.,zz)},operation='SCALE').outputs[0]; mv=g.nd('ShaderNodeVectorMath',{0:p,1:(sem,sem*.7,sem)},operation='ADD',name='NUB'); AG['nub']=(mv,V((sem,sem*.7,sem))); p=mv.outputs[0]
    sd=V((sn(R(rot)),cs(R(rot)),0))*.10; p2=g.nd('ShaderNodeVectorMath',{0:p,1:tuple(sd)},operation='ADD').outputs[0]
    q=lambda v: g.ma('ADD',g.ru(v,.85,9,.58,.25),g.ma('MULTIPLY',g.ru(v,.33,2),.45)); a,b=q(p),q(p2); u=.86-.22*nubes; den=g.ma('MULTIPLY',g.rg(a,u,u+.12),g.rg(z,.02,.09)); luz=g.rg(g.ma('SUBTRACT',a,b),-.10,.10)
    gru=g.rg(a,u+.05,u+.36,1.,.80); nu=g.mz(luz,*col_nube); nu=g.mz(1.,nu,g.nd('ShaderNodeCombineColor',{0:gru,1:gru,2:gru}).outputs[0],'MULTIPLY'); X=lambda c: g.nd('ShaderNodeVectorMath',{0:c,3:expn/fz},operation='SCALE').outputs[0]
    base=g.mz(g.rg(z,.75,.0,.15,.85),sk.outputs[0],tinte,'MULTIPLY') if tinte else sk.outputs[0]
    if ho: base=g.mz(g.rg(z,.42,.0,0.,ho[2]),base,X(g.mz(g.rg(z,.0,.16),ho[0],ho[1])))
    if estre: s=g.vo(d,95.); base=g.nd('ShaderNodeVectorMath',{0:base,1:g.nd('ShaderNodeCombineXYZ',{i:g.ma('MULTIPLY',g.ma('MULTIPLY',g.rg(s,.075,.02),g.rg(z,.05,.3)),estre/fz) for i in(0,1,2)}).outputs[0]},operation='ADD').outputs[0]
    fc=g.mz(g.ma('MULTIPLY',den,.93),base,X(nu))
    # cerros: perfil según el rumbo
    pl=g.nd('ShaderNodeVectorMath',{0:g.nd('ShaderNodeCombineXYZ',{0:se.outputs[0],1:se.outputs[1],2:0.}).outputs[0]},operation='NORMALIZE').outputs[0]; r_=g.nd('ShaderNodeVectorMath',{0:g.nd('ShaderNodeCombineXYZ',{0:se.outputs[0],1:se.outputs[1],2:0.}).outputs[0]},operation='LENGTH').outputs['Value']; sl=g.ma('DIVIDE',z,g.ma('MAXIMUM',r_,.001))
    for c,ba,am,fr,nie in((cerro[0],-.050,.165,2.6,1),(cerro[1],-.040,.100,5.2,0)):
        h=g.ma('ADD',ba,g.ma('MULTIPLY',g.ru(g.esc(pl,(fr,fr,1)),1.,9,.52),am)); m=g.rg(g.ma('SUBTRACT',h,sl),-.0006,.0006); co=c
        if nie: co=g.mz(g.ma('MULTIPLY',g.rg(g.ma('ADD',sl,g.ma('MULTIPLY',g.ru(g.nd('ShaderNodeCombineXYZ',{0:g.esc(pl,(60,60,1)),1:0.,2:0.}).outputs[0] if False else g.esc(d,(34,34,70)),1.,6,.6),.022)),.034,.042),.9),c,cerro[2])
        co=g.mz(g.rg(sl,.022,.0,0,.55),co,ho[0] if ho else '#c9d8ea'); fc=g.mz(m,fc,X(co))
    fl=g.nd('ShaderNodeVectorMath',{0:fc,3:1.},operation='SCALE',name='FLASH'); AG['flash']=fl.inputs[3]
    g.t.links.new(fl.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=fz
    v=V((sn(R(rot))*cs(R(elev)),cs(R(rot))*cs(R(elev)),sn(R(elev)))); AG['sol']=sol(tuple(-v),sol_e,sol_c,1.2); return v
def _sal(g,P,seca=1.):
    """costra de sal con sus hexágonos; devuelve (color, altura, borde)"""
    w=g.nd('ShaderNodeVectorMath',{0:P,1:g.esc(g.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':1.3,'Detail':5}).outputs[1],(.34,.34,0))},operation='ADD').outputs[0]
    e=g.vo(g.esc(w,(1,1,0)),.95,'DISTANCE_TO_EDGE'); bo=g.rg(e,.060,.004); c=g.mz(g.rg(g.ru(P,1.1,7,.62),.35,.68),'#d9dde2','#f6f4ef'); c=g.mz(g.rg(g.ru(P,9,6,.7),.45,.75,0,.35),c,'#c5ccd6'); c=g.mz(g.ma('MULTIPLY',bo,.55),c,'#ffffff')
    h=g.ma('ADD',g.ma('MULTIPLY',bo,1.3),g.ma('ADD',g.ma('MULTIPLY',g.ru(P,46,7,.75),.34),g.ma('MULTIPLY',g.ru(P,6,6,.65),.5))); return c,h,bo
def agua(cen=(0,0),radio=None,sem=0.,onda=.010,nitidez=.90,tono='#e9f1f6',lado=3200,ani=2,fondo=.10):
    """radio None: todo el salar con agua; si no, un charco de ese radio y sal seca alrededor. AG['anillos']: ondas de los pasos"""
    g=G('Espejo'); P=g.P; ge=g.nd('ShaderNodeNewGeometry'); I=ge.outputs['Incoming']; sc,sh,bo=_sal(g,P); dist=g.nd('ShaderNodeCameraData').outputs['View Distance']
    t=g.nd('ShaderNodeValue',name='T'); AG['t']=t.outputs[0]; Pt=g.nd('ShaderNodeCombineXYZ',{0:g.ma('ADD',g.eje(P,0),g.ma('MULTIPLY',t.outputs[0],.10)),1:g.ma('ADD',g.eje(P,1),g.ma('MULTIPLY',t.outputs[0],.06)),2:g.ma('MULTIPLY',t.outputs[0],.22)}).outputs[0]
    ce=lambda f: g.nd('ShaderNodeVectorMath',{0:g.nd('ShaderNodeTexNoise',{'Vector':g.esc(Pt,(1,1,1)),'Scale':f,'Detail':3,'Roughness':.5}).outputs[1],1:(.5,.5,.5)},operation='SUBTRACT').outputs[0]
    am=g.nd('ShaderNodeValue',name='ONDA'); am.outputs[0].default_value=onda; AG['onda']=am.outputs[0]; at=g.ma('DIVIDE',am.outputs[0],g.ma('ADD',1.,g.ma('MULTIPLY',dist,.10))); sX=lambda v,k:g.nd('ShaderNodeVectorMath',{0:v,3:k},operation='SCALE').outputs[0]
    su=g.nd('ShaderNodeVectorMath',{0:sX(ce(1.6),at),1:sX(ce(7.),g.ma('MULTIPLY',at,.55))},operation='ADD').outputs[0]; AG['an']=[]
    for i in range(ani):  # anillos: centro, frente, fuerza
        c=g.nd('ShaderNodeCombineXYZ',name='AN%d'%i); k=g.nd('ShaderNodeValue',name='AK%d'%i); f=g.nd('ShaderNodeValue',name='AF%d'%i); k.outputs[0].default_value=0; f.outputs[0].default_value=0; dv=g.nd('ShaderNodeVectorMath',{0:P,1:c.outputs[0]},operation='SUBTRACT').outputs[0]; r=g.nd('ShaderNodeVectorMath',{0:dv},operation='LENGTH').outputs['Value']; x=g.ma('SUBTRACT',r,k.outputs[0]); en=g.ma('POWER',2.718,g.ma('MULTIPLY',g.ma('MULTIPLY',x,x),-22.)); wv=g.ma('MULTIPLY',g.ma('MULTIPLY',g.ma('SINE',g.ma('MULTIPLY',x,34.)),en),f.outputs[0]); su=g.nd('ShaderNodeVectorMath',{0:su,1:sX(g.nd('ShaderNodeVectorMath',{0:dv},operation='NORMALIZE').outputs[0],wv)},operation='ADD').outputs[0]; AG['an'].append((c,k.outputs[0],f.outputs[0]))
    nn=g.nd('ShaderNodeVectorMath',{0:g.nd('ShaderNodeVectorMath',{0:g.esc(su,(1,1,0)),1:(0,0,1)},operation='ADD').outputs[0]},operation='NORMALIZE').outputs[0]
    ref=g.nd('ShaderNodeVectorMath',{0:sX(I,-1.),1:nn},operation='REFLECT').outputs[0]; s=g.nd('ShaderNodeSeparateXYZ',{0:ref}); ref=g.nd('ShaderNodeCombineXYZ',{0:s.outputs[0],1:s.outputs[1],2:g.ma('MAXIMUM',s.outputs[2],.0008)}).outputs[0]
    po=g.nd('ShaderNodeBsdfRayPortal',{0:tono,1:g.nd('ShaderNodeVectorMath',{0:P,1:tuple(OFF+V((0,0,.0006)))},operation='ADD').outputs[0],2:ref}); AG['tono']=po.inputs[0]
    # sal que se ve debajo del agua cuando se mira de cerca hacia abajo
    ca=g.ma('ABSOLUTE',g.eje(I,2)); df=g.nd('ShaderNodeBsdfDiffuse',{0:g.mz(.55,sc,'#9fb6c8')}); ver=g.ma('ADD',g.ma('MULTIPLY',g.rg(ca,.18,.95),fondo),g.ma('MULTIPLY',g.ma('MULTIPLY',bo,g.rg(ca,.05,.6)),fondo*1.6)); m1=g.nd('ShaderNodeMixShader',{0:ver,1:po.outputs[0],2:df.outputs[0]}).outputs[0]
    if radio is not None:
        dv=g.nd('ShaderNodeVectorMath',{0:P,1:(cen[0],cen[1],0)},operation='SUBTRACT').outputs[0]; rr=g.nd('ShaderNodeVectorMath',{0:dv},operation='LENGTH').outputs['Value']; ra=g.nd('ShaderNodeValue',name='RADIO'); ra.outputs[0].default_value=radio; AG['radio']=ra.outputs[0]
        x=g.ma('SUBTRACT',g.ma('ADD',rr,g.ma('MULTIPLY',g.ma('SUBTRACT',g.ru(g.nd('ShaderNodeVectorMath',{0:P,1:(sem,sem,0)},operation='ADD').outputs[0],1.25,5,.5),.5),1.15)),ra.outputs[0]); seco=g.rg(x,-.015,.02); hum=g.rg(x,.55,.0)
        g.fin(g.mz(g.ma('MULTIPLY',hum,.40),sc,'#93a3b4'),g.rg(x,.0,.4,.35,.9),g.bu(g.ma('ADD',sh,g.ma('MULTIPLY',g.rg(x,.0,.18),1.6)),.55,.030)); m1=g.nd('ShaderNodeMixShader',{0:seco,1:m1,2:g.b.outputs[0]}).outputs[0]
    lp=g.nd('ShaderNodeLightPath'); 
    if radio is None: m1=g.nd('ShaderNodeMixShader',{0:lp.outputs['Is Camera Ray'],1:g.nd('ShaderNodeBsdfTransparent',{0:'#dfe8ee'}).outputs[0],2:m1}).outputs[0]
    g.t.links.new(m1,g.o.inputs[0]); o=malla('Agua',[(-lado,-lado,0),(lado,-lado,0),(lado,lado,0),(-lado,lado,0)],[(0,1,2,3)],g.m,None,None,False); return o
def charco_dentro(x,y): return None
def anillo(i,cen,t,t0,f=.16):
    c,k,a=AG['an'][i]; u=t-t0; c.inputs[0].default_value=cen[0]; c.inputs[1].default_value=cen[1]; k.default_value=.12+.75*max(0,u); a.default_value=0 if u<=0 else f*math.exp(-1.6*u)*min(1,u*12)
def otro(g): g.root.location=V(g.root.location)+OFF+V((0,0,.007)); return g     # manda un personaje al mundo del reflejo
# ================= personajes
def trenzas(g,ro,ro2,x=.32,y=.13,z=.19,n=6,lar=.074):
    Pe=g.Pe; g.trenzas=[]
    for s in(-1,1):
        q=vac('Tre',(s*x,y,z),g.cab)
        for i in range(n): r=.080-.0055*i; esfera('Tz',(s*(.040+.012*i)+(.018 if i%2 else -.018),+.010*i,-lar*i),(r,r*.9,.060),Pe,q,(0,R(24 if i%2 else -24),0),nu=18,nv=12)
        zz=-lar*n+.015; xx=s*(.040+.012*n); toro('Laz',(xx,.010*n,zz),.034,.018,ro,q,nu=20,nv=8)
        for k in range(5): a=tau*k/5; esfera('Bor',(xx+.030*cs(a),.010*n+.030*sn(a),zz-.055),(.020,.020,.042),ro2 if k%2 else ro,q,nu=12,nv=8)
        g.trenzas.append((s,q))
def pelo_sami(g):
    Pe=g.Pe; superel('Cas',(0,.035,.375),(.372,.325,.325),Pe,g.cab,2.5,f=lambda q:np.array([q[0],q[1] if q[1]>-.25 else -.25+(q[1]+.25)*.25*(1 if q[2]<.45 else 1),max(q[2],-.62)])); superel('Nuca',(0,.055,.30),(.352,.300,.29),Pe,g.cab,2.5,f=lambda q:np.array([q[0],max(q[1],-.18),q[2]]))
    superel('Coro',(0,.012,.345),(.362,.326,.338),Pe,g.cab,2.5,f=lambda q:np.array([q[0],q[1],max(q[2],.55)]))
    for s in(-1,1):   # flequillo partido
        for i,(x,z,r,a) in enumerate([(.07,.585,.095,18),(.17,.560,.105,34),(.265,.500,.095,52),(.325,.415,.070,70)]): esfera('Fle',(s*x,-.262+.75*x*x,z),(r,.070,.066),Pe,g.cab,(R(-20),R(s*a),R(-s*x*70)),nu=20,nv=12)
    trenzas(g,pinta('Tulma','#f7b733',.7),pinta('Tulma2','#ee4f7a',.7))
    # vincha tejida
    v=mat('Vincha','#fff',.9,img=T+'aguayo.png',esc=(1,1),bump=.4,bumpe=60); b=loft('Vin',[(-.034,.368,.322,0),(-.028,.383,.336,0),(.028,.383,.336,0),(.034,.368,.322,0)],v,g.cab,60,tapa=False,uvk=(3,4.),exp=.8,loc=(0,.045,.47),rot=(R(-24),0,0))
def chullo(g):
    superel('Pc',(0,.05,.36),(.362,.312,.30),g.Pe,g.cab,2.5,f=lambda q:np.array([q[0],max(q[1],-.25),max(q[2],-.80)])); m=mat('Gorro','#fff',.95,img=T+'gorro.png',esc=(1,1),bump=.5,bumpe=60); q=vac('Chu',(0,.03,.50),g.cab); q.rotation_euler[0]=R(-9); g.chu=q
    loft('Gor',suaviza([(-.02,.372,.338,0),(.03,.384,.350,0),(.12,.372,.340,0),(.22,.310,.285,0),(.30,.215,.195,0),(.36,.110,.100,0),(.385,.030,.030,0)],34),m,q,56,uvk=(3,2.6),exp=.82); toro('Gob',(0,0,-.01),1.,.03,pinta('GorB','#2a56a0',.95,.1,9,.5),q,nu=56,nv=10,esc=(.366,.334,1)); lib.D.objects
    bo=pinta('Pompon','#f7c242',1.,.18,14,1.); esfera('Pom',(0,0,.43),.078,bo,q,nu=20,nv=14)
    for i in range(46): a,b=random.Random(i).uniform(0,tau),random.Random(i+99).uniform(0,math.pi); d=V((sn(b)*cs(a),sn(b)*sn(a),cs(b))); esfera('Pe_',V((0,0,.43))+d*.070,(.016,.016,.030),bo,q,d.to_track_quat('Z','Y').to_euler(),nu=7,nv=5)
    for s in(-1,1):   # orejeras y cordones
        esfera('Orj',(s*.372,.015,.33),(.034,.125,.175),m,g.cab,(0,R(s*5),0),nu=24,nv=16); tubo('Cor',[(s*.372,.01,.17),(s*.385,-.005,.08),(s*.392,-.02,.0)],[.015,.013,.013],bo,g.cab,nu=8); esfera('Pom2',(s*.394,-.022,-.03),.040,bo,g.cab,nu=14,nv=10)
    for x,r in((-.16,.075),(0,.08),(.15,.075)): esfera('Fl',(x,-.272+.5*x*x,.50),(r,.045,.05),g.Pe,g.cab,(R(-15),R(x*70),0),nu=16,nv=10)
def _cuello(g,c): bu=pinta('Bufa'+c,c,.95,.12,9,.5); toro('Buf',(0,0,.455),.128,.040,bu,g.tor,nu=32,nv=12)
PIEL='#bd7a52'
def sami():
    g=Muneco('Sami',PIEL,'#1f1718',mat('ChomS','#fff',.95,img=T+'sami.png',esc=(1,1),bump=.4,bumpe=60),mat('MangS','#fff',.95,img=T+'manga_s.png',esc=(1,1.3),bump=.4,bumpe=60),'#f2b32e',1,1,pelo_sami,pinta('PolS','#6b2f86',.9,.14,6,.35)); _cuello(g,'#f2b32e')
    for z,c in((-.19,'#f7b733'),(-.125,'#ee4f7a')): k=(z+.22)/.22; loft('CinS',[(z-.012,.37-.10*k+.006,.33-.10*k+.006,0),(z+.012,.37-.10*(k+.11)+.006,.33-.10*(k+.11)+.006,0)],pinta('Cin'+c,c,.8),g.tor,40,tapa=False,exp=.85)
    loft('Faja',[(.03,.232,.195,0),(.035,.262,.220,0),(.115,.256,.214,0),(.12,.225,.19,0)],mat('FajaS','#fff',.95,img=T+'aguayo.png',esc=(1,1),bump=.4,bumpe=60),g.tor,44,tapa=False,uvk=(4,6),exp=.85); return g
def nino():
    g=Muneco('Nino',PIEL,'#1f1718',mat('ChomN','#fff',.95,img=T+'nino.png',esc=(1,1),bump=.4,bumpe=60),mat('MangN','#fff',.95,img=T+'manga_n.png',esc=(1,1.3),bump=.4,bumpe=60),'#d8453a',1,1,chullo,None); _cuello(g,'#2a56a0'); pa=pinta('PantN','#3d4a63',.9,.12,5,.3)
    for s,t,b in g.pi: t.o.data.materials[0]=pa
    loft('PanN',[(-.11,.24,.195,0),(-.05,.272,.222,0),(.02,.268,.218,0),(.05,.25,.20,0)],pa,g.tor,36,exp=.85); return g
def pelo_mama(g):
    Pe=g.Pe; superel('Cas',(0,.04,.37),(.368,.322,.318),Pe,g.cab,2.5,f=lambda q:np.array([q[0],max(q[1],-.52),max(q[2],-.62)])); superel('Nuca',(0,.055,.30),(.352,.300,.29),Pe,g.cab,2.5,f=lambda q:np.array([q[0],max(q[1],-.18),q[2]]))
    superel('Coro',(0,.012,.345),(.360,.322,.335),Pe,g.cab,2.5,f=lambda q:np.array([q[0],q[1],max(q[2],.50)]))
    for s in(-1,1): 
        for x,z,r,a in((.08,.590,.10,20),(.19,.550,.11,40),(.29,.465,.09,62)): esfera('Fle',(s*x,-.250+.7*x*x,z),(r,.062,.066),Pe,g.cab,(R(-20),R(s*a),R(-s*x*70)),nu=20,nv=12)
    trenzas(g,pinta('TulmaN','#2b2226',.8),pinta('TulmaN2','#8a3f6a',.8),.31,.15,.16,7,.072)
    q=vac('Bom',(0,.03,.665),g.cab); q.rotation_euler=(R(-5),R(4),0); m=pinta('Fieltro','#5a4034',.95,.10,7,.35); loft('Ala',suaviza([(.012,.335,.315,0),(-.008,.375,.350,0),(.030,.392,.366,0),(.036,.380,.354,0),(.010,.300,.280,0),(.05,.262,.245,0),(.16,.255,.238,0),(.235,.215,.20,0),(.27,.12,.11,0),(.278,.01,.01,0)],44),m,q,52); loft('CinB',[(.022,.272,.255,0),(.03,.276,.258,0),(.075,.272,.254,0),(.08,.266,.25,0)],pinta('CinB','#2c1d1a',.6),q,48,tapa=False); toro('Lzo',(.27,-.03,.05),.022,.010,pinta('CinB','#2c1d1a',.6),q,(0,R(90),0),nu=16,nv=7)
def mama():
    g=Muneco('Mama',PIEL,'#1f1718',pinta('CharM','#2f8f86',.95,.12,8,.5),None,'#3b2a26',1.42,1.12,pelo_mama,pinta('PolM','#b03a5b',.9,.12,6,.4),None,None,.95)
    for z,c in((-.20,'#f2c14e'),(-.13,'#7a2744'),(-.075,'#f2c14e')): k=(z+.22)/.22; e=lambda q:1.12*(.37-.10*q)+.007; f=lambda q:1.12*(.33-.10*q)+.007; loft('CinM',[(z-.010,e(k),f(k),0),(z+.010,e(k+.09),f(k+.09),0)],pinta('CinM'+c,c,.8),g.tor,44,tapa=False,exp=.85)
    esfera('Cue',(0,.01,.475),(.115,.105,.105),g.P,g.tor,nu=28,nv=16)   # cuello, para que la cabeza no quede separada al levantarse
    # aguayo a la espalda, anudado al pecho
    a=mat('Aguayo','#fff',.95,img=T+'aguayo.png',esc=(1,1),bump=.4,bumpe=60); n=40; v=[];uv=[]
    P_=[(.165,-.115,.40),(.10,-.195,.33),(.0,-.232,.265),(-.12,-.225,.18),(-.225,-.14,.10),(-.262,.02,.07),(-.20,.19,.12),(-.05,.26,.24),(.09,.215,.36),(.175,.08,.435),(.19,-.03,.435),(.165,-.115,.40)]
    t=Tubo('Agu',a,g.tor,60,16,(1,3),.34); t.pon(P_,[.052]*len(P_)); b=bola_uv('AguB',(-.03,.30,.21),(.225,.150,.185),a,g.tor,(R(-8),R(-18),0),(2,2.2)); esfera('AguN',(.0,-.252,.262),(.050,.034,.044),a,g.tor,nu=18,nv=12)
    for s in(-1,1): poly('AguP',[(0,0),(.055,-.02),(.075,-.13),(.01,-.10)][::1],.018,a,g.tor,(.0,-.262,.255),(R(-6),R(-s*30+10),0),.006)
    for s in(-1,1): tubo('AreM',[(s*.372,-.02,.215),(s*.374,-.02,.165)],[.008,.014],mat('Laton','#d9a441',.3,metal=.9),g.cab,nu=8)
    return g
def bola_uv(n,loc,r,m,p=None,rot=(0,0,0),k=(2,2),nu=40,nv=24):
    v=[];uv=[]; F=[]
    for j in range(nv):
        a=math.pi*j/(nv-1)
        for i in range(nu+1): b=tau*i/nu; v.append((sn(a)*cs(b),sn(a)*sn(b),cs(a))); uv.append((i/nu*k[0],j/(nv-1)*k[1]))
    w=nu+1
    for j in range(nv-1):
        for i in range(nu): q=j*w+i; F.append((q+w,q+w+1,q+1,q))
    return malla(n,v,F,m,p,uv,True,loc,rot,r)
def llora(g,k=1.,t=0):
    """ojos húmedos y dos lágrimas"""
    if not hasattr(g,'lag'):
        m=mat('Lagr','#bfe2f5',.03,coat=1,em=.05,alfa=.55); g.lag=[(s,i,loft('Lag',suaviza([(-1,.05,.05,0),(-.85,.62,.62,0),(-.35,1,1,0),(.15,.80,.80,0),(.65,.32,.32,0),(1.15,.03,.03,0)],18),m,g.cab,18)) for s in(-1,1) for i in(0,1)]
    for s,i,o in g.lag: u=((t*.55+i*.5+(.23 if s>0 else 0))%1); z=.262-.17*u; x=s*(.150+.030*sn(u*2.2)); y=-.305*(1-min(.97,abs((x)/.345))**2.5)**.4*(1-.09*u); o.location=(x,y-.004,z); e=k*min(1,u*6)*min(1,(1-u)*6); o.scale=(.024*e+1e-4,.013*e+1e-4,.030*e+1e-4)

# ================= la casa a la orilla
import antigua as AN_
def pinta_ob(o,m): o.data.materials[0]=m
def adobe(n='Adobe',a='#b98a5c',b='#d3aa78'):
    def f():
        g=G(n); P=g.P; t=g.nd('ShaderNodeTexBrick',{'Vector':g.nd('ShaderNodeCombineXYZ',{0:g.ma('ADD',g.eje(P,0),g.eje(P,1)),1:g.eje(P,2),2:0.}).outputs[0],'Color1':a,'Color2':b,'Mortar':'#8d6947','Scale':1.,'Mortar Size':.012,'Mortar Smooth':.4,'Brick Width':.46,'Row Height':.19}); re=g.rg(g.ru(P,1.1,6,.6),.44,.52); c=g.mz(re,t.outputs[0],g.mz(g.rg(g.ru(P,.8,5),.3,.7),'#e6d8bd','#f4ead4')); c=g.mz(g.rg(g.ru(P,5,7,.65),.45,.8,0,.4),c,'#9d7a54'); c=g.mz(g.rg(g.eje(P,2),.35,.0,0,.6),c,'#8a6a4c'); h=g.ma('ADD',g.ma('MULTIPLY',t.outputs[1],g.ma('MULTIPLY',g.ma('SUBTRACT',1.,re),-1.2)),g.ma('ADD',g.ma('MULTIPLY',re,.9),g.ma('MULTIPLY',g.ru(P,22,6,.65),.4))); return g.fin(c,.95,g.bu(h,.6,.02)).m
    return AN_.wm(n,f)
def paja_(w,l,g,loc,rot,sem=1):
    r=np.random.default_rng(sem); n=int(w*l*420); x=r.uniform(-w/2,w/2,n); y=r.uniform(0,l,n); L=r.uniform(.28,.55,n); a=r.normal(0,.10,n); z=.05+.03*r.random(n); e=.010*r.uniform(.6,1.5,n); v=np.stack([np.stack([x-e,-y,z],1),np.stack([x+e,-y,z],1),np.stack([x+a*L+e*.5,-y-L,z-.03],1),np.stack([x+a*L-e*.5,-y-L,z-.03],1)],1).reshape(-1,3); m=AN_.wm('PajaT',lambda:(lambda q:q.fin(q.mz(q.nd('ShaderNodeNewGeometry').outputs['Random Per Island'],'#8f6f3c','#dcbb74'),.95).m)(G('PajaT'))); malla('PajaT',v,np.arange(4*n).reshape(-1,4),m,g,None,False,loc,rot); bl('PajB',V(loc),(w-.04,.01,.01),m,g,0); o=malla('PajB',[(-w/2,0,0),(w/2,0,0),(w/2,-l-.05,0),(-w/2,-l-.05,0),(-w/2,0,.05),(w/2,0,.05),(w/2,-l-.05,.05),(-w/2,-l-.05,.05)],[(0,1,2,3),(4,7,6,5),(3,2,6,7),(0,3,7,4),(1,5,6,2)],m,g,None,False,loc,rot)
def casita(x,y,rz=0,w=3.6,d=2.8,h=2.05,pue='#2c6f9a',sem=1,flor=True,p=None,noche=False):
    """casa de adobe con techo de paja; la puerta mira a -Y"""
    g=vac('Casita',(x,y,0),p); g.rotation_euler[2]=R(rz); ad=adobe(); ma=AN_.mad('Casi','#6b4a30','#9a7148',.5); pm=AN_.mad('Pue'+pue,pue,'#5f9fc4' if pue=='#2c6f9a' else pue,.5); al=.95
    bl('CMur',(0,0,h/2),(w,d,h),ad,g,.06,seg=3); poly('CHas',[(-d/2,0),(d/2,0),(0,al)],w,ad,g,(0,0,h-.02),(0,0,R(90)),.02); an=math.atan2(al,d/2); L=math.hypot(al,d/2)+.42
    paja_(w+.55,L,g,(0,.02,h+al+.02),(an,0,0),sem); paja_(w+.55,L,g,(0,-.02,h+al+.02),(-an,0,math.pi),sem+5) if False else None
    q=vac('Agu2',(0,0,0),g); q.rotation_euler[2]=math.pi; paja_(w+.55,L,q,(0,.02,h+al+.02),(an,0,0),sem+5); tubo('Cumb',[(-w/2-.3,0,h+al+.05),(0,0,h+al+.04),(w/2+.3,0,h+al+.05)],.10,AN_.wm('PajaT',lambda:None),g,nr=8,nu=10)
    y0=-d/2; bl('CPue',(-w*.18,y0-.005,.86),(.86,.08,1.72),pm,g,.015); [bl('CPt',(-w*.18-.29+.29*k,y0-.05,.86),(.25,.03,1.62),pm,g,.01) for k in range(3)]; bl('CDin',(-w*.18,y0-.03,1.80),(1.16,.16,.15),ma,g,.02); [bl('CJam',(-w*.18+s*.48,y0-.02,.88),(.10,.12,1.76),ma,g,.015) for s in(-1,1)]; esfera('CPer',(-w*.18+.32,y0-.085,.88),.03,mat('Laton','#d9a441',.3,metal=.9),g); bl('CUmb',(-w*.18,y0-.17,.05),(1.1,.36,.10),AN_.piedra('PiedR','#968c7a','#b9ad94'),g,.03)
    vx=w*.27; bl('CVen',(vx,y0-.0,1.22),(.62,.05,.60),mat('LuzN','#ffc46b',.5,em=5) if noche else AN_.vid(),g,.0); [bl('CVm',(vx+s*.33,y0-.03,1.22),(.07,.12,.74),pm,g,.01) for s in(-1,1)]; [bl('CVm',(vx,y0-.03,1.22+s*.33),(.732,.108,.07),pm,g,.01) for s in(-1,1)]; bl('CVm',(vx,y0-.03,1.22),(.04,.06,.62),pm,g,.005); bl('CVr',(vx,y0-.10,.86),(.84,.24,.06),ma,g,.012)
    return g
def tierra_orilla(y0=3.2,x=60,prof=26):
    """la orilla: tierra seca que entra al agua con una pendiente"""
    m=AN_.wm('TierO',lambda:(lambda g:g.fin(g.mz(g.rg(g.ru(g.P,.8,7,.62),.35,.65),'#a68661','#cbb08a'),.97,g.bu(g.ma('ADD',g.ru(g.P,7,7,.7),g.ma('MULTIPLY',g.vo(g.P,3.2),.5)),.6,.03)).m)(G('TierO'))); v=[]; nx,ny=160,26
    for j in range(ny):
        for i in range(nx): X=-x+2*x*i/(nx-1); q=j/(ny-1); Y=y0+.9*sn(X*.31)+.5*sn(X*.83+2)+prof*q**1.6; v.append((X,Y,-.06+.075*min(1,q*12)+.02*sn(X*1.7+Y)*min(1,q*4)+.25*q))
    o=malla('Orilla',v,rejilla(nx,ny,False),m); r=random.Random(6); pj=AN_.wm('PajaT',lambda:(lambda q:q.fin(q.mz(q.nd('ShaderNodeNewGeometry').outputs['Random Per Island'],'#8f6f3c','#dcbb74'),.95).m)(G('PajaT')))
    for k in range(70):   # paja brava
        X=r.uniform(-22,22); Y=y0+.9*sn(X*.31)+.5*sn(X*.83+2)+r.uniform(1.6,14)
        if abs(X)<5.5 and Y<10: continue
        e=r.uniform(.6,1.2); n=46; q=np.random.default_rng(k); a=q.uniform(0,tau,n); le=e*q.uniform(.22,.42,n); inc=q.uniform(.1,.75,n); d=np.stack([np.cos(a)*np.sin(inc),np.sin(a)*np.sin(inc),np.cos(inc)],1); b=np.stack([np.cos(a),np.sin(a),0*a],1)*.05*e; t=np.stack([-np.sin(a),np.cos(a),0*a],1)*.007; V_=np.stack([b-t,b+t,b+d*le[:,None]],1).reshape(-1,3); malla('PajB',V_,np.arange(3*n).reshape(-1,3),pj,None,None,False,(X,Y,.05))
    return o
def doble(f,*a,**k):
    """construye algo y lo repite igual en el mundo del reflejo"""
    ant=set(lib.S.collection.objects); r=f(*a,**k); nu=[o for o in lib.S.collection.objects if o not in ant]; mp={}
    for o in nu: c=o.copy(); lib.S.collection.objects.link(c); mp[o]=c
    for o,c in mp.items():
        if o.parent in mp: c.parent=mp[o.parent]; c.matrix_parent_inverse=o.matrix_parent_inverse.copy()
        else: c.location=V(o.location)+OFF
    return r
def monton(x,y,e=1.,p=None):
    """montoncito de sal recién raspada"""
    m=AN_.wm('SalM',lambda:(lambda g:g.fin(g.mz(g.rg(g.ru(g.P,5,6),.35,.7),'#dfe3e8','#fbfaf6'),.85,g.bu(g.ru(g.P,24,7,.75),.7,.03)).m)(G('SalM'))); v=[];K=40;J=16;r=random.Random(int(x*9+y)); f=[r.uniform(0,tau) for _ in range(4)]
    for j in range(J):
        u=j/(J-1)
        for i in range(K): a=tau*i/K; k=1+.06*sum(sn((n+2)*a+q+u*4) for n,q in enumerate(f)); v.append((e*.95*(1-u)**.9*k*cs(a),e*.95*(1-u)**.9*k*sn(a),e*(.95*u**1.05)-.03))
    return malla('Monton',v,rejilla(K,J),m,p,None,True,(x,y,0))
# ================= el cuarto de las dos camas
def cama(x,y,c,uso=True,lado=1,p=None):
    """cabecera hacia +Y; c: 'sami' o 'nino'"""
    g=vac('Cama',(x,y,0),p); ma=AN_.mad('Cam','#6b4528','#9c6c42',.3); W,L=.98,1.75
    bl('CaC',(0,L/2,.52),(W+.10,.07,1.0),ma,g,.03); bl('CaP',(0,-L/2,.38),(W+.10,.07,.70),ma,g,.03); [bl('CaL',(s*(W/2+.01),0,.34),(.06,L,.16),ma,g,.02) for s in(-1,1)]; [bl('CaT',(s*W/2,t*L/2,.36),(.10,.10,.72 if t<0 else 1.14),ma,g,.02) for s in(-1,1) for t in(-1,1)]
    bl('Colc',(0,0,.46),(W-.06,L-.10,.20),pinta('ColB','#efe6d2',.95),g,.08); t=mat('Cob'+c,'#fff',.95,img=T+c+'.png',esc=(1,1),bump=.5,bumpe=50)
    v=[];uv=[];K=44;J=40; r=random.Random(5)
    for j in range(J):
        q=j/(J-1); Y=-L/2+.05+(L*.66)*q
        for i in range(K):
            u=2*i/(K-1)-1; X=u*(W/2+.20); b=abs(X)-(W/2-.045); z=.585+(.012*sn(9*X+5*Y)+.010*sn(14*Y-3*X) if uso else 0); xx=X
            if b>0: xx=math.copysign(W/2-.045+.085*min(1,b/.10),X) ; z-=max(0,b-.02)*1.25; xx+=math.copysign(.012*sn(16*Y),X)
            v.append((xx,Y,z)); uv.append((u*.9,q*1.5))
    o=malla('Cobi',v,rejilla(K,J,False),t,g,uv); k=o.modifiers.new('s','SOLIDIFY'); k.thickness=.035
    bola_uv('Almo',(0,L/2-.27,.625),(.34,.19,.085),pinta('AlmB','#fbf4e4',.95),g,(R(8),0,0)); 
    if not uso: bl('Dobl',(0,-.02+.12,.655),(.36,.28,.07),mat('Dob'+c,'#fff',.95,img=T+c+'.png',esc=(1.5,1.5),bump=.5,bumpe=50),g,.03)
    return g
def taza(loc,c,p=None,vapor=False):
    g=vac('Taza',loc,p); m=mat('Pelt','#f6f1e4',.25,coat=.6); o=mat('PelO'+c,c,.3,coat=.6); loft('Taz',[(0,.050,.050,0),(.006,.058,.058,0),(.11,.063,.063,0),(.114,.061,.061,0),(.11,.057,.057,0),(.095,.055,.055,0),(.094,.001,.001,0)],m,g,30); toro('TaO',(0,0,.112),.0605,.005,o,g,nu=30,nv=8); toro('TaA',(.075,0,.058),.032,.009,m,g,(R(90),0,0),nu=22,nv=8); cil('TaL',(0,0,.092),.0545,.004,mat('Mate','#8a5a2c',.2,coat=.6),g); return g
def cuarto(noche=False,espejo=False,mesa=True):
    """x -2.1..2.1, fondo y=1.9. Cama de Sami a la derecha y la otra a la izquierda (al revés en el otro lado)"""
    O={}; ad=adobe('AdobeI','#c69a6c','#dab483'); g=vac('Cuarto'); X,Y0,Y1,H=2.1,-3.6,1.9,2.95; vz0,vz1,vw=1.02,1.92,.52
    bl('PaF',(-(X+vw)/2,Y1+.1,H/2),(X-vw,.2,H),ad,g,0); bl('PaF',((X+vw)/2,Y1+.1,H/2),(X-vw,.2,H),ad,g,0); bl('PaF',(0,Y1+.1,vz0/2),(2*vw,.2,vz0),ad,g,0); bl('PaF',(0,Y1+.1,(H+vz1)/2),(2*vw,.2,H-vz1),ad,g,0); [bl('PaL',(s*(X+.1),(Y0+Y1)/2,H/2),(.2,Y1-Y0+.4,H),ad,g,0) for s in(-1,1)]
    bl('Piso',(0,(Y0+Y1)/2,-.05),(2*X+.4,Y1-Y0+.4,.1),RL.simple('PisoC','#7d5a3e','#a07a55',2.2,.9,None,.5,.015).m,g,0); ma=AN_.mad('Cam','#6b4528','#9c6c42',.3)
    for i in range(6): cil('Viga',(0,Y0+.5+i*1.0,H-.06),.075,2*X,ma,g,rot=(0,R(90),0))
    bl('TecP',(0,(Y0+Y1)/2,H+.06),(2*X+.4,Y1-Y0+.4,.06),AN_.wm('PajaI',lambda:RL.simple('PajaI','#8f6f3c','#c9a65f',18,.95,None,.8,.03).m),g,0)
    pm=AN_.mad('Pue#2c6f9a','#2c6f9a','#5f9fc4',.5); [bl('VeM',(s*vw,Y1-.02,(vz0+vz1)/2),(.08,.28,vz1-vz0+.16),pm,g,.012) for s in(-1,1)]; [bl('VeM',(0,Y1-.02,z),(2*vw+.152,.268 if z>1.5 else .36,.08),pm,g,.012) for z in(vz0,vz1)]; bl('VeM',(0,Y1+.04,(vz0+vz1)/2),(.05,.06,vz1-vz0),pm,g,.006); bl('VeM',(0,Y1+.04,(vz0+vz1)/2+.08),(2*vw,.050,.045),pm,g,.006)
    s=-1 if espejo else 1; O['mia']=cama(s*1.38,.72,'sami',not espejo,p=g); O['suya']=cama(-s*1.38,.72,'nino',espejo,p=g)
    bl('Alf',(0,-.35,.012),(1.35,1.9,.024),mat('AlfT','#fff',.98,img=T+'aguayo.png',esc=(1.1,1.1),bump=.6,bumpe=50),g,.008)
    if mesa:
        q=vac('Mesi',(0,1.28,0),g); bl('MeT',(0,0,.70),(.86,.58,.05),ma,q,.015); [bl('MeP',(a*.36,b*.22,.34),(.06,.06,.68),ma,q,.01) for a in(-1,1) for b in(-1,1)]; O['t1']=taza((s*.20,-.08,.726),'#ce2a68',q); O['t2']=taza((-s*.20,-.08,.726),'#26a0a4',q); O['mesa']=q
    return O

def _parp(g,c):
    if not hasattr(g,'cerr'):
        g.cerr=[]
        for s in(-1,1):
            q=vac('Cerr',(s*.125,-.300,.345),g.cab); q.rotation_euler[2]=s*R(14); g.cerr.append(tubo('CerrT',[(-.058,.006,.012),(-.03,-.006,-.010),(0,-.010,-.018),(.03,-.006,-.010),(.058,.006,.012)],[.005,.009,.011,.009,.005],mat('Pestana','#1c1214',.5),q,nu=8,nr=20))
    for (s,o,pu),ce in zip(g.ojos,g.cerr):
        k=c[0 if s<0 else 1] if hasattr(c,'__len__') else c; o.scale=(1+.15*k,1,max(.08,1-k)); f=k>.88
        for q in [o]+list(o.children_recursive): q.hide_render=f
        ce.hide_render=not f
Muneco.parp=_parp
# ---- las manos nunca entran al cuerpo ni a la falda
_mano0=Muneco.mano
_CU=((-.24,.0,.0),(-.10,.235,.19),(-.04,.268,.218),(.02,.272,.222),(.1,.256,.212),(.3,.208,.174),(.42,.17,.145),(.47,.10,.10)); _FA=((-.27,.37,.33),(-.20,.375,.335),(.0,.275,.235),(.1,.256,.215),(.3,.208,.174),(.42,.17,.145),(.47,.10,.10))
def _mano(g,s,p,codo=None,rot=(0,0,0)):
    p=V(p); per=np.array(_FA if any(q.name.startswith('Falda') for q in g.tor.children) else _CU); w=g.w; mg=.092
    for _ in range(6):
        a=V((s*.185*w,0,.355)); d=p-a; k=max(0,.44**2-d.length_squared)**.5*.5; c=V(codo) if codo else V((s*.6,.35,-.7)); n=c-d*(c.dot(d)/max(1e-6,d.length_squared)); n=n.normalized() if n.length>1e-5 else V((0,0,-1)); m=(a+p)/2+n*k; h=p+(p-m).normalized()*.04
        if not -.30<h.z<.50: break
        A,B=[max(np.interp(h.z+q,per[:,0],per[:,i]) for q in(-.05,0,.05))*w+mg for i in(1,2)]; e=(h.x/A)**2+(h.y/B)**2
        if e>=1: break
        q=e**.5+1e-6; p=p+V((h.x*(1/q-1),h.y*(1/q-1),0))
    _mano0(g,s,p,codo,rot)
Muneco.mano=_mano
_camina0=camina
def camina(g,t,*a,**k):
    _camina0(g,t,*a,**k); p=t*(a[0] if a else k.get('f',2.6))*math.pi
    for q,tr in getattr(g,'trenzas',[]): tr.rotation_euler=(R(16+5*sn(2*p+.5)),R(-q*(13+3*abs(sn(p)))),0)
