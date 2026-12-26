# Los tres corazones de Juanchi: base (personajes aprobados; nuevo: mar abierto, bajo el agua, corazones que alumbran)
import extra, elenco, mama as MM_, calle as KA; MM_.S=lib.S
from colibri import domingo
EXT=[0.]; TOM={}; PJ={}; EN=[]; pose=None; t0=0; du=1
def toma(*ids):
    def d(f): [TOM.__setitem__(i,f) for i in ids]; return f
    return d
def pon_toma(i):
    """arma la toma i: guarda a los que no salen y deja pose(f) lista"""
    global pose,t0,du,TID
    TID=i; a,b=next((a,b) for q,a,b in TI['tomas'] if q==i); t0=a/FPS; du=(b-a)/FPS; EN.clear(); EXT[0]=EXG
    for o in LUZ: o.hide_render=True
    for n,(o,fu) in PJ.items(): fu()
    S.render.use_motion_blur=False; g=TOM[i](); pose=lambda f: g(f/FPS,f/FPS-t0,f)
def pj(n,crea,fuera):
    if n not in PJ:
        an=set(S.collection.objects); o=crea(); PJ[n]=(o,lambda:fuera(o))
        for q in set(S.collection.objects)-an: q['de']=n
    return PJ[n][0]
LEJ=(0,0,-600,0)
from guion_t import LUG
LUGAR=lambda i: LUG.get(i) or ('playa' if i in('I1','I5','I6') else 'mar' if i in('I2','I3') else 'bajo')
GR=LUGAR(TOMA)
def _an():
    from personajes import angel; g=angel(flota=True); [setattr(q,'fijo',True) for q in g.short.values()]; g.pz=[g.flot]+list(g.flot.children_recursive); return g
def con_pato(g,si):
    for o in g.pz: o.hide_render=not si
def _ch():
    g=elenco.chepe(); g.llavec.hide_render=True; [setattr(o,'hide_render',True) for o in g.cordon+list(g.llavec.children_recursive)]; return g
gente=lambda o:o.pon(0,LEJ)
ANGEL=lambda:pj('A',_an,gente); CHEPE=lambda:pj('C',_ch,gente)
# ---- los tres corazones: alumbran a través de la piel de la cabeza (ahí los lleva un pulpo de verdad)
COR=((0,.945,.060,.80),(-.150,.905,.044,.86),(.150,.905,.044,.86))
def pon_corazones(g):
    piel=g.cab.data.materials[0].copy(); piel.name='PielCor'; g.cab.data.materials[0]=piel; g.vc=[]; g.vf=[]
    def mete(m):
        q=G.__new__(G); q.m=m; q.t=m.node_tree; q.b=q.t.nodes['Principled BSDF']; tc=q.nd('ShaderNodeTexCoord'); tc.object=g.cu; P=tc.outputs['Object']; x,y,z=[q.eje(P,k) for k in range(3)]; fr=q.rg(y,.02,-.06); em=None; ap=None
        for i,(cx,cz,r,ez) in enumerate(COR):
            on=q.nd('ShaderNodeValue',name=f'ON{i}'); of=q.nd('ShaderNodeValue',name=f'OF{i}'); on.outputs[0].default_value=0; of.outputs[0].default_value=0; g.vc.append((i,on,of))
            u=q.ma('DIVIDE',q.ma('SUBTRACT',x,cx),r); v=q.ma('DIVIDE',q.ma('SUBTRACT',z,cz-.006),r*ez); u2=q.ma('MULTIPLY',u,u); v2=q.ma('MULTIPLY',v,v); a=q.ma('SUBTRACT',q.ma('ADD',u2,v2),1.); s=q.ma('SUBTRACT',q.ma('MULTIPLY',a,q.ma('MULTIPLY',a,a)),q.ma('MULTIPLY',u2,q.ma('MULTIPLY',v2,v)))
            k=q.ma('MULTIPLY',q.rg(s,.05,-.05),fr); hal=q.ma('MULTIPLY',q.rg(q.ma('ADD',u2,v2),5.5,.4,0,.30),fr); e=q.ma('MULTIPLY',q.ma('MAXIMUM',k,hal),on.outputs[0]); em=e if em is None else q.ma('ADD',em,e); o_=q.ma('MULTIPLY',k,of.outputs[0]); ap=o_ if ap is None else q.ma('ADD',ap,o_)
        I=q.b.inputs['Base Color']; src=I.links[0].from_socket if I.is_linked else tuple(I.default_value); c=q.nd('ShaderNodeMix',{0:ap,6:src,7:lin('#2b2238')},data_type='RGBA').outputs[2]; q.t.links.new(c,I); azul(q,P,em)
    def azul(q,P,em=None):
        d=q.nd('ShaderNodeVectorMath',{0:P,1:(0,.05,.92)},operation='DISTANCE').outputs['Value']; fr_=q.nd('ShaderNodeValue',name='FRE'); g.vf.append(fr_); fr_.outputs[0].default_value=-2; k=q.ma('MULTIPLY',q.rg(d,0,.01),q.ma('SUBTRACT',1.,q.rg(q.ma('ABSOLUTE',q.ma('SUBTRACT',d,fr_.outputs[0])),.03,.26))); ve=q.rg(q.vo(q.nd('ShaderNodeVectorMath',{0:P,1:q.esc(q.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':7.,'Detail':3}).outputs[1],(.10,.10,.10))},operation='ADD').outputs[0],8.5,'DISTANCE_TO_EDGE'),.10,.01,.22,1.); az=q.nd('ShaderNodeVectorMath',{0:lin('#1590ff')[:3],3:q.ma('MULTIPLY',q.ma('MULTIPLY',k,ve),2.6)},operation='SCALE').outputs[0]
        if em is not None: az=q.nd('ShaderNodeVectorMath',{0:az,1:q.nd('ShaderNodeVectorMath',{0:lin('#ff2a20')[:3],3:q.ma('MULTIPLY',em,1.6)},operation='SCALE').outputs[0]},operation='ADD').outputs[0]
        q.pon(q.b.inputs['Emission Color'],az); q.pon(q.b.inputs['Emission Strength'],1.)
    mete(piel); tp=g.piel; q=G.__new__(G); q.m=tp; q.t=tp.node_tree; q.b=q.t.nodes['Principled BSDF']; tc=q.nd('ShaderNodeTexCoord'); tc.object=g.cu; azul(q,tc.outputs['Object']); l=D.materials['Luna'].copy(); mete(l)
    for o in g.cu.children:
        if o.name.split('.')[0]=='Man': o.data.materials[0]=l
def corazones(g,*v):
    """v: por corazón, >0 alumbra, <0 apagado, 0 no se ve"""
    for i,on,of in g.vc: on.outputs[0].default_value=max(0,v[i]); of.outputs[0].default_value=max(0,-v[i])
def azules(g,x=-2):
    for n in g.vf: n.outputs[0].default_value=x
def _pu(): g=Pulpo(.70); pon_corazones(g); return g
PULPO=lambda:pj('P',_pu,lambda o:(setattr(o,'plano',False),o.pon(LEJ),corazones(o,0,0,0),azules(o)))
def pulpo_nada(g,q=0,abre_=.5,cola=1.,sueltos=(),curva=(0,0)):
    """ocho tentáculos que siguen al cuerpo; q fase del empuje, abre_ 0 cerrado .. 1 abierto; coordenadas del cuerpo, hacia -z"""
    for k in range(8):
        if k in sueltos: continue
        az=R(22.5+45*k); d=V((cs(az),sn(az),0)); l=V((-sn(az),cs(az),0)); fr=.80 if sn(az)<-.5 else 1; P=[d*.075+V((0,0,.30)),d*(.125+.02*abre_)*fr+V((0,0,.20))]; r=[.070,.064]; n=7; L=cola*(1.0+.10*sn(k*2.3))
        for j in range(1,n+1):
            u=j/n; rad=.135+.02*abre_+(.05+.24*abre_)*math.sin(math.pi*min(1,u*1.05)*.62)*(1-.25*u); w=.045*u*sn(q-u*4.2+k*1.7); z=.20-L*.80*u*(1-.22*abre_); P.append(d*rad*(fr+(1-fr)*min(1,max(0,j-2)/3))+l*(w+.05*u*sn(k*1.9))+V((curva[0]*u*u,curva[1]*u*u,z+.02*sn(q*1.3+k-u*3)*u))); r.append(.064-.052*u**.85)
        g.tentaculo(P,r,tuple(d*-1),n=52)
def cosa(n,crea):
    return pj(n,crea,lambda o:setattr(o,'location',(0,0,-600)))
LUZ=[]
def luces(c,az=-35,e=26,col='#ffe6c8',rel=.22,con=.9,d=1.9,alt=1.0,s=1.1,ccon='#ffd9a0'):
    global LUZ
    if not LUZ: LUZ+= [area((0,0,-500),(0,0,0),1,1,'#ffffff') for _ in range(3)]
    c=V(c)
    for o,a,dd,h,en,cc,sz in zip(LUZ,(az,-az*1.1+8,180+az*.6),(d,d*1.15,d*.95),(alt,alt*.35,alt*1.35),(e,e*rel,e*con),(col,'#cfe0ff',ccon),(s,s*1.8,s*.7)):
        o.hide_render=False; o.location=c+V((dd*sn(R(a)),-dd*cs(R(a)),h)); o.rotation_euler=(c-o.location).to_track_quat('-Z','Y').to_euler(); o.data.energy=en; o.data.color=lin(cc)[:3]; o.data.size=sz
def CK(t,*k,mano=1.4,sh=0,rol=0,T=0):
    """cámara por claves: (inicio,dura,lugar,mira,lente,f,foco)"""
    v=[np.array(k[0][2],float),np.array(k[0][3],float),k[0][4],k[0][5],np.array(k[0][6] if len(k[0])>6 and k[0][6] else k[0][3],float)]
    for q in k[1:]:
        u=ss(q[0],q[0]+q[1],t); w=[np.array(q[2],float),np.array(q[3],float),q[4],q[5],np.array(q[6] if len(q)>6 and q[6] else q[3],float)]; v=[a+(b-a)*u for a,b in zip(v,w)]
    s=sh*np.array([sn(t*61),sn(t*53+1),sn(t*71+2)])*.012; r=rol+sh*.6*sn(t*47)
    camara(tuple(v[0]+s),tuple(v[1]+s*.4),v[2],v[3],tuple(v[4]),T or t+t0,mano,r)
def orden(k): return k
ATRAS=lambda s:P_((s*.09,.215,.02),(-s*.9,.1,-.25),(0,1,0),'suelta',(s,.55,.1))
CAE=lambda s:P_((s*.300,-.05,-.040),(s*.04,-.25,-1),(-s,0,0),'suelta',(s*.7,.7,-.4))
SECRETO=lambda s:P_((s*.165,-.215,.455),(-s*.10,-.10,1),(-s*1,.10,0),'abierta',(s,.1,-.7))
SUPL=lambda s:P_((s*.035,-.27,.33),(-s*.12,-.30,1),(-s,.05,.05),'suelta',(s,.35,-.6))
hab=lambda q,f,k=1,s=0,r=.35: bo(q,f,k,s,r*(1-min(1,abre(q,f)*2)))
def cab_h(q,f,T,k=3,s=0): return mas(vivo(T,s,.7),(3-k*abre(q,f)*1.6,0,0))
def corre(q,l=.30,h=.20,ab=.075,incl=1):
    P={}
    for s in(-1,1): a=q+(0 if s>0 else math.pi); z=h*max(0,-sn(a)); P[s]=((s*ab,-l*cs(a),z),(38*max(0,-sn(a-.5)) if incl else 0)-14*max(0,cs(a))*(1 if h>.1 else .6))
    return P
def braceo(q,s,amp=1): a=q+(math.pi if s>0 else 0); k=cs(a)*amp; return P_((s*.255,-.13-.17*k,.13+.13*max(0,k)),(-s*.25,-.75,.45+.5*k),(-s,0,-.1),'puno',(s*.8,.7,-.5))
def lat(t,per=1.0,fase=0):
    """latido doble: 0.55 en reposo, 1.5 en el golpe"""
    p=((t+fase)/per)%1; g_=lambda c,w:math.exp(-(min(abs(p-c),1-abs(p-c))/w)**2); return .55+.95*g_(.12,.07)+.6*g_(.34,.08)
def latidos(P,t,c=1,i=1,d=1): corazones(P,c*lat(t),i*lat(t,1.0,.12),d*lat(t,1.0,-.10))
def JU(T,t,f,root,**k):
    """Juanchi sentado, con vida propia"""
    P=PULPO(); d=dict(lean=mas(vivo(T,3,.9),(-2,0,0)),par=parp(T,12),lid=(0,0,-2),suelo=tent(T,SUE)); d.update(k); P.plano=True; P.pon(root,**d); P.plano=False; return P
B_CAE=lambda t,s=1: ruta([(s*.24,-.14,.20),(s*.34,-.20,.11),(s*.44,-.24,.055),(s*.54,-.25+.01*sn(t*1.4),.050),(s*.60,-.22,.075),(s*.60,-.17,.105)])
exec(open('esc_'+GR+'_t.py').read())
