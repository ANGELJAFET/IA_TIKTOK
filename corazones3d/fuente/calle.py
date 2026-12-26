"""Calle de Choluteca: comercios gastados, aceras, postes, cables, carros y el puente al fondo. Todo hecho por código."""
from real import *; import lib
XI,XD=-1.95,11.6          # fachadas izquierda y derecha
BI,BD=1.55,9.55           # bordillos
ZC=-.17                   # nivel de la calle
W_={}
def wm(n,f):
    if n not in W_: W_[n]=f()
    return W_[n]
def muro(n,a,b,zoc=None,hz=1.05,z0=0.,peso=1.):
    """repello pintado: dos tonos, escurridos de lluvia, pintura saltada, tierra abajo"""
    def f():
        g=G(n); P=g.P; z=g.ma('SUBTRACT',g.eje(P,2),z0); col=g.mz(g.rg(g.ru(P,.9,6,.6),.3,.7),a,b)
        if zoc: zz=g.ma('ADD',z,g.ma('MULTIPLY',g.ru(P,9,3),.012)); col=g.mz(g.rg(zz,hz+.012,hz),col,g.mz(g.rg(g.ru(P,1.4,6),.3,.7),zoc,g.mz(.25,zoc,'#8a8070')))
        esc=g.ru(g.esc(P,(5.5,5.5,.34)),1,6,.62); col=g.mz(g.ma('MULTIPLY',g.rg(esc,.50,.74,0,.62*peso),g.rg(z,.8,4.,.25,1.)),col,'#4b463c')
        zo=g.rg(g.ru(P,.75,4),.47,.62); k=g.ma('MULTIPLY',g.rg(g.ru(P,7,9,.64,.5),.575,.592),zo); k=g.ma('MULTIPLY',k,g.rg(z,3.4,.3,.25,1.)); col=g.mz(k,col,g.mz(g.rg(g.ru(P,22,6),.35,.65),'#8b8376','#b7ad9c'))
        tie=g.rg(g.ma('ADD',z,g.ma('MULTIPLY',g.ru(P,3.2,7,.65),.55)),.72,.18,0,.85*peso); col=g.mz(tie,col,'#6b5a45'); col=g.mz(g.rg(g.ru(P,55,5,.7),.5,.8,0,.35),col,'#5a5248')
        v=g.nd('ShaderNodeVectorMath',{0:P,1:g.esc(g.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':1.6,'Detail':6}).outputs[1],(.7,.7,.7))},operation='ADD').outputs[0]; gt=g.ma('MULTIPLY',g.rg(g.vo(v,.42,'DISTANCE_TO_EDGE'),.006,.0015),g.rg(g.ru(P,.4,2),.52,.60)); col=g.mz(gt,col,'#2c2721')
        h=g.ma('ADD',g.ma('MULTIPLY',g.ru(P,38,6,.65),.35),g.ma('ADD',g.ma('MULTIPLY',g.ru(P,3,4),1.2),g.ma('ADD',g.ma('MULTIPLY',k,-1.4),g.ma('MULTIPLY',gt,-1.5)))); return g.fin(col,.88,g.bu(h,.45,.008)).bruma(1600).m
    return wm(n,f)
def ladrillo(n='LadrR',a='#a8573a',b='#8a4128'):
    def f():
        g=G(n); P=g.P; v=g.nd('ShaderNodeCombineXYZ',{0:g.eje(P,1),1:g.eje(P,2)}).outputs[0]; t=g.nd('ShaderNodeTexBrick',{'Vector':v,'Color1':a,'Color2':b,'Mortar':'#a79c8b','Scale':1.,'Mortar Size':.010,'Brick Width':.245,'Row Height':.075,'Bias':-.1}); col=g.mz(g.rg(g.ru(P,1.1,6),.35,.7,0,.45),t.outputs[0],'#c08a68'); col=g.mz(g.rg(g.ru(g.esc(P,(5,5,.4)),1,6),.52,.76,0,.6),col,'#443a33'); col=g.mz(g.rg(g.ru(P,40,5,.7),.5,.8,0,.4),col,'#5b3a2c')
        return g.fin(col,.9,g.bu(g.ma('ADD',g.ma('MULTIPLY',t.outputs[1],-1.),g.ma('MULTIPLY',g.ru(P,45,5),.4)),.6,.008)).bruma(1600).m
    return wm(n,f)
def cortina(n,a,b='#6d6a62'):
    def f():
        g=G(n); P=g.P; z=g.eje(P,2); on=g.ma('SINE',g.ma('MULTIPLY',z,80.)); col=g.mz(g.rg(g.ru(P,1.3,6),.35,.7),a,g.mz(.35,a,b)); col=g.mz(g.rg(on,.1,-.9,0,.45),col,'#2b2723'); ox=g.ma('MULTIPLY',g.rg(g.ru(g.esc(P,(8,8,2)),1,7,.66),.55,.66),g.rg(z,1.6,.1,.15,1.)); col=g.mz(ox,col,g.mz(g.ru(P,40,5),'#4a2616','#92532a')); col=g.mz(g.rg(z,.55,.02,0,.55),col,'#6a5842')
        return g.fin(col,.55,g.bu(on,.8,.012),.25).bruma(1600).m
    return wm(n,f)
def vidrio(): 
    def f(): g=G('VidT'); P=g.P; po=g.rg(g.ru(P,2.4,6,.65),.4,.75); return g.fin(g.mz(po,'#0d1417','#39403d'),g.rg(po,0,1,.05,.30),None,0,Specular_IOR_Level=.8,Coat_Weight=.6).m
    return wm('VidT',f)
def lamina(n='LamR',a='#a9aba6',b='#8a8078',osc='#7a4a2a',k=1.):
    def f():
        g=G(n); P=g.P; col=g.mz(g.rg(g.ru(P,.8,6),.35,.65),a,b); ox=g.rg(g.ru(g.esc(P,(1.2,3.5,3)),1,8,.66),.50,.66,0,k); col=g.mz(ox,col,g.mz(g.ru(P,18,5),'#4d2816',osc)); return g.fin(col,g.rg(ox,0,1,.42,.85),None,.45).bruma(1600).m
    return wm(n,f)
def fe(): return wm('HierroN',lambda:simple('HierroN','#23211f','#4a3a2e',14,.6,None,.3,.002).m)
def alum(): return wm('AlumR',lambda:simple('AlumR','#9aa0a0','#c2c6c5',8,.35).m)
def conc(n='ConcR',a='#8d867a',b='#b4ab9c'): 
    def f(): g=G(n); P=g.P; c=g.mz(g.rg(g.ru(P,1.2,7,.62),.32,.68),a,b); c=g.mz(g.rg(g.ru(g.esc(P,(4,4,.5)),1,6),.5,.75,0,.7),c,'#3f3a33'); return g.fin(c,.93,g.bu(g.ru(P,30,7,.7),.5,.01)).bruma(1600).m
    return wm(n,f)
def teja():
    def f(): g=G('TejaR'); P=g.P; c=g.nd('ShaderNodeTexVoronoi',{'Vector':g.esc(P,(2.6,4.4,2.6)),'Scale':1.}); q=g.eje(c.outputs['Color'],0); col=g.mz(q,'#8e4327','#b8694172'[:7]); col=g.mz(g.rg(g.ru(P,1.6,7,.65),.45,.68,0,.8),col,'#4c4236'); col=g.mz(g.rg(g.ru(P,9,6,.7),.55,.72,0,.6),col,'#7d8154'); return g.fin(col,.92,g.bu(g.ru(P,30,6),.5,.01)).bruma(1600).m
    return wm('TejaR',f)
def pinta(n,c,ro=.45): return wm(n,lambda:simple(n,c,c,20,ro,None,.1,.002).m)
def rotulo(img,s,u,v,w,h,off=.06,inc=0,marco=True):
    """letrero; s: -1 fachada izquierda (mira a +X), 1 derecha"""
    x=XI+off if s<0 else XD-off; m=wm('Rot'+img,lambda:mat('Rot'+img,'#fff',.5,img=f'tex/{img}.png',bump=.08,bumpe=20)); d=w/2*(1 if s<0 else -1); o=malla('Rot',[(x,u-d,v-h/2),(x,u+d,v-h/2),(x,u+d,v+h/2),(x,u-d,v+h/2)],[(0,1,2,3)],m,None,[(0,0),(1,0),(1,1),(0,1)],False)
    if marco: L=Lote(); q=.03 if s<0 else -.03; L.caja((x-q,u,v),(.05,w+.05,h+.05)); L.sale('Marco',fe())
    return o
class Cuadra:
    """junta piezas por material y las saca al final en pocas mallas"""
    def __init__(g): g.L={}
    def l(g,m): return g.L.setdefault(m.name,(m,Lote()))[1]
    def caja(g,s,u,v,w,du,dv,dw,m): g.l(m).caja((XI+w if s<0 else XD-w,u,v),(dw,du,dv))      # u,v,w centro
    def barra(g,s,a,b,r,m,n=7): X=lambda q:V((XI+q[2] if s<0 else XD-q[2],q[0],q[1])); g.l(m).barra(X(a),X(b),r,n)
    def sale(g,bev=.012):
        for k,(m,l) in g.L.items(): l.sale('Cu_'+k,m,bev if k[:4] in('Conc','MuA_','MuB_','MuC_','MuD_','MuE_','MuF_','MuG_','MuH_','Cor_') else 0)
def ventana(q,s,u,v,w,h,prof=.10,reja=0,marco=None):
    a=marco or alum(); q.caja(s,u,v,.02-prof*.2,w,h,.04,vidrio())
    for du in(-w/2,0,w/2): q.caja(s,u+du,v,.03,.045,h+.04,.07,a)
    for dv in(-h/2,h/2): q.caja(s,u,v+dv,.03,w+.04,.045,.07,a)
    q.caja(s,u,v-h/2-.06,.06,w+.16,.07,.16,conc())
    if reja:
        n=int(w/.11)
        for i in range(n+1):
            x=u-w/2+w*i/n
            if reja==2: P=[(x,v+h/2,.06),(x,v,.10),(x,v-h*.30,.24),(x,v-h/2,.08)]; [q.barra(s,P[j],P[j+1],.008,fe(),5) for j in range(3)]
            else: q.barra(s,(x,v-h/2,.10),(x,v+h/2,.10),.008,fe(),5)
        for dv in(-h*.35,0,h*.35): q.barra(s,(u-w/2,v+dv,.10),(u+w/2,v+dv,.10),.008,fe(),5)
def comercio(q,s,y0,y1,H,mu,puertas,pisos=2,losa=1.0,cort=('CorA','#4f6f78'),r=None,parap=.7,varillas=True,vreja=1):
    """edificio de concreto: puertas metálicas abajo, ventanas arriba, losa que tapa la acera, varillas en el techo"""
    r=r or random.Random(int(y0*7)+s); L=y1-y0; q.caja(s,(y0+y1)/2,H/2+parap/2,-2.2,L-.02,H+parap,4.4,mu); q.caja(s,(y0+y1)/2,H+parap,-.02,L+.04,.09,.34,conc())
    hp=2.75; n=puertas; w=L/n
    for i in range(n):
        u=y0+w*(i+.5); ab=r.random(); co=cortina(*cort)
        q.caja(s,u,hp/2,.012,w*.80,hp,.10,pinta('Hueco','#0c0b0a',.95))
        if ab<.42: q.caja(s,u,hp/2,.05,w*.78,hp,.05,co)                                               # cerrada
        elif ab<.75:                                                                                      # vitrina
            q.caja(s,u,hp*.93,.07,w*.80,hp*.14,.12,co); q.caja(s,u,hp*.46,.045,w*.76,hp*.80,.03,vidrio()); [q.caja(s,u+k*w*.38,hp*.45,.06,.05,hp*.86,.07,alum()) for k in(-1,-.02,1)]; q.caja(s,u,.20,.05,w*.78,.40,.06,mu)
        else:                                                                                             # abierta con mercadería
            q.caja(s,u,hp*.93,.07,w*.80,hp*.14,.12,co)
            for k in range(7): c=r.choice(('#c0392b','#e6b422','#2471a3','#2e8b57','#e67e22','#f2f2ee')); q.caja(s,u+r.uniform(-.32,.32)*w,r.uniform(.25,1.9),.07,r.uniform(.15,.35),r.uniform(.2,.5),.10,pinta('Me'+c[1:],c,.5))
        for k in(-1,1): q.caja(s,u+k*w*.45,hp/2,.05,w*.10,hp,.14,conc('ConcP','#97907f','#bdb4a3'))
    if losa: q.caja(s,(y0+y1)/2,hp+.42,losa/2,L-.05,.15,losa+.1,conc()); q.caja(s,(y0+y1)/2,hp+.52,losa-.02,L-.05,.10,.08,mu)
    for p in range(1,pisos):
        z=hp+1.75+(p-1)*2.9; m=max(1,int(L/2.3))
        for i in range(m):
            u=y0+L*(i+.5)/m; ventana(q,s,u,z,1.25,1.15,reja=vreja if r.random()<.75 else 0)
            if r.random()<.35: q.caja(s,u+.95 if i<m-1 else u-.95,z-.45,.22,.62,.42,.42,pinta('AireA','#d9d8cf',.5)); q.barra(s,(u+.95 if i<m-1 else u-.95,z-.66,.1),(u+.9 if i<m-1 else u-.9,z-1.6,.04),.012,pinta('Mang','#2a2a2a',.7),5)
    if varillas:
        for u in(y0+.25,(y0+y1)/2,y1-.25):
            q.caja(s,u,H+parap+.22,-.2,.30,.45,.30,conc())
            for a in(-.09,.09):
                for b in(-.09,.09): h=r.uniform(.55,1.0); q.barra(s,(u+a,H+parap+.4,-.2+b),(u+a+r.uniform(-.06,.06),H+parap+.4+h,-.2+b+r.uniform(-.05,.05)),.009,wm('Varilla',lambda:simple('Varilla','#5a2f1c','#8a5030',20,.9).m),5)
    q.barra(s,(y0+.12,.2,.05),(y0+.12,H,.05),.035,pinta('TubPV','#cfccc2',.6),8)          # bajante
    if r.random()<.8: q.caja(s,y0+.42,1.75,.09,.24,.34,.16,pinta('Contador','#8c9290',.5)); q.barra(s,(y0+.42,1.92,.06),(y0+.42,H-.1,.05),.014,fe(),6)
def tinaco(s,u,z,w=-1.4,e=1.):
    x=XI+w if s<0 else XD-w; m=pinta('Tinaco','#17181a',.55); loft('Tin',[(0,.46,.46,0),(.05,.52,.52,0),(.30,.52,.52,0),(.33,.545,.545,0),(.40,.52,.52,0),(.75,.52,.52,0),(.78,.545,.545,0),(.86,.52,.52,0),(1.08,.42,.42,0),(1.14,.20,.20,0),(1.22,.20,.20,0)],m,None,24,loc=(x,u,z),esc=e)
def casa_teja(q,s,y0,y1,mu,puerta='#6b3a22',r=None):
    """casa vieja de adobe: pared gruesa, puertas altas de madera, ventanas con balaustres y alero de teja"""
    r=r or random.Random(int(y0*3)); L=y1-y0; H=3.5; q.caja(s,(y0+y1)/2,H/2,-1.5,L-.02,H,3.0,mu); q.caja(s,(y0+y1)/2,.22,.03,L,.44,.10,conc('ConcZ','#6f675a','#8f8676')); ma=wm('MadV'+puerta,lambda:mad('MadV'+puerta,puerta)); n=max(2,int(L/2.4))
    for i in range(n):
        u=y0+L*(i+.5)/n
        if i%2==0:
            q.caja(s,u,1.35,.03,1.34,2.70,.10,ma); q.caja(s,u,1.35,.085,.03,2.6,.03,fe())
            for a in(-.33,.33):
                for z in(.55,1.35,2.12): q.caja(s,u+a,z,.09,.44,.62,.035,ma)
        else:
            q.caja(s,u,1.72,.0,1.05,1.75,.08,pinta('Hueco','#0c0b0a',.95)); [q.barra(s,(u-.46+.115*k,.86,.10),(u-.46+.115*k,2.58,.10),.020,ma,8) for k in range(9)]; [q.caja(s,u,z,.10,1.2,.09,.20,ma) for z in(.84,2.60)]
    # techo: tejas en hileras
    P=1.95; hx=lambda t:(XI+1.05-4.0*t) if s<0 else (XD-1.05+4.0*t); nu=int(L/.024); nv=24; v=[]; rn=np.random.default_rng(int(y0)+9)
    des=rn.uniform(-.012,.012,(nv,int(L/.19)+2))
    for j in range(nv):
        t=j/(nv-1); f=(t*11)%1
        for i in range(nu): u=y0-.12+(L+.24)*i/(nu-1); a=u/.19; k=int(a-y0/.19) if a>y0/.19 else 0; v.append((hx(t),u,3.30+P*t+.052*abs(sn(math.pi*a))**.8+.028*(1-f)+des[j,min(k,des.shape[1]-1)]))
    malla('Tejas',v,rejilla(nu,nv,False),teja())
    for i in range(int(L/.7)+1): q.barra(s,(y0+i*.7,3.22,1.0),(y0+i*.7,3.62,.0),.045,ma,7)
def mad(n,c,k=(1,1,1)):
    w=G(n); P=w.P; v=w.ru(w.esc(P,(14,14,1.1)),1,6,.65); a=w.mz(w.rg(v,.3,.7),c,w.mz(.45,c,'#b59a78')); a=w.mz(w.rg(w.ru(P,2.2,5),.5,.75,0,.6),a,'#3c332a'); return w.fin(a,.85,w.bu(v,.6,.008)).bruma(1600).m
def toldo(s,y0,y1,c,c2=None,z=2.95,sal=1.25,baja=.75):
    """toldo de medio cañón como los del centro"""
    N=16; ny=int((y1-y0)/.10)+1; v=[];uv=[]
    for i in range(ny):
        y=y0+(y1-y0)*i/(ny-1)
        for j in range(N): a=R(90)*j/(N-1); w=sal*sn(a); zz=z-baja+baja*cs(a); v.append(((XI+w) if s<0 else (XD-w),y,zz+.008*sn(y*9)*sn(a))); uv.append((i/(ny-1),j/(N-1)))
    g=G('Lona'+c+str(int(y0))); u=g.nd('ShaderNodeUVMap').outputs[0]; col=c
    if c2: k=g.ma('SINE',g.ma('MULTIPLY',g.eje(u,0),(y1-y0)*10.)); col=g.mz(g.rg(k,-.05,.05),c,c2)
    col=g.mz(g.rg(g.ru(g.P,2.4,7,.65),.45,.75,0,.55),col,'#4a463e'); g.fin(col,.7,g.bu(g.ru(g.P,18,4),.3,.006)); t=g.nd('ShaderNodeBsdfTranslucent',{0:col}); mx=g.nd('ShaderNodeMixShader',{0:.35,1:g.b.outputs[0],2:t.outputs[0]}); g.t.links.new(mx.outputs[0],g.o.inputs[0]); malla('Toldo',v,rejilla(N,ny,False),g.m,None,uv)
    fl=[((XI+sal) if s<0 else (XD-sal),y0+(y1-y0)*i/60,z-baja-(.13+.05*abs(sn(i*math.pi/4))*1.)*k) for i in range(61) for k in(0,1)]; malla('Faldon',fl,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(60)],g.m,None,[(i/60,1) for i in range(61) for _ in(0,1)],False)
# ---- calle
def piso(y0=-16,y1=55):
    ac=concreto_acera(); caja('AcI',((XI-1+BI)/2,(y0+y1)/2,-.10),(BI-XI+1,y1-y0,.20),ac,None,0); caja('AcD',((BD+XD+1)/2,(y0+y1)/2,-.10),(XD+1-BD,y1-y0,.20),ac,None,0)
    bo=bordillo(); caja('BoI',(BI+.01,(y0+y1)/2,-.085),(.17,y1-y0,.21),bo,None,.025); caja('BoD',(BD-.01,(y0+y1)/2,-.085),(.17,y1-y0,.21),bo,None,.025)
    xs=np.linspace(BI,BD,46); ys=np.linspace(y0,y1,420); v=[(x,y,ZC+.055*(1-((x-(BI+BD)/2)/4)**2)+.018*MN.noise(V((x*.6,y*.35,4)))-.05*max(0,MN.noise(V((x*.55,y*.28,9)))-.34)/.3) for y in ys for x in xs]; malla('Asfalto',v,rejilla(46,420,False),asfalto_real())
def concreto_acera():
    def f():
        g=G('AceraR'); P=g.P; a=g.ru(P,.7,6,.6); col=g.mz(g.rg(a,.32,.70),'#847b6e','#b3a999'); b=g.ru(P,5,8,.7); col=g.mz(g.rg(b,.42,.74,0,.5),col,'#5b544a'); fi=g.ru(P,150,4,.7); col=g.mz(g.rg(fi,.5,.8,0,.45),col,'#4b463f'); gr=g.vo(P,190); col=g.mz(g.rg(gr,.15,.5,.4,0),col,'#d2cabb')
        man=g.rg(g.ru(P,1.6,6,.62,1.2),.58,.70,0,.6); col=g.mz(man,col,'#443d34'); chi=g.vo(P,3.4); col=g.mz(g.rg(chi,.065,.05,0,.75),col,'#2a2725')     # chicles y grasa
        x=g.eje(P,0); y=g.eje(P,1); jy=g.ma('ABSOLUTE',g.ma('SUBTRACT',g.ma('FRACT',g.ma('DIVIDE',g.ma('ADD',y,100.),1.16)),.5)); jx=g.ma('ABSOLUTE',g.ma('SUBTRACT',g.ma('FRACT',g.ma('DIVIDE',g.ma('ADD',x,50.62),1.16)),.5)); ju=g.ma('MAXIMUM',g.rg(jy,.489,.494),g.rg(jx,.489,.494))
        v=g.nd('ShaderNodeVectorMath',{0:g.esc(P,(1,1,0)),1:g.esc(g.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':2.4,'Detail':6}).outputs[1],(.5,.5,0))},operation='ADD').outputs[0]; gt=g.ma('MULTIPLY',g.rg(g.vo(v,.62,'DISTANCE_TO_EDGE'),.006,.0015),g.rg(g.ru(P,.5,2),.52,.58)); os_=g.ma('MAXIMUM',gt,ju); col=g.mz(os_,col,'#26211b')
        ti=g.rg(g.ma('ADD',x,g.ma('MULTIPLY',g.ru(P,2.5,6),.5)),BI-.05,BI+.28,0,.6); col=g.mz(ti,col,'#6d5c46'); h=g.ma('ADD',g.ma('MULTIPLY',b,.5),g.ma('ADD',g.ma('MULTIPLY',fi,.25),g.ma('MULTIPLY',os_,-1.7))); return g.fin(col,g.rg(b,.3,.7,.95,.70),g.bu(h,.55,.010)).bruma(1600).m
    return wm('AceraR',f)
def bordillo():
    def f():
        g=G('BordR'); P=g.P; y=g.eje(P,1); k=g.ma('SINE',g.ma('MULTIPLY',y,.62)); am=g.mz(g.rg(k,-.02,.02),'#c79a1f','#a59c8d'); de=g.rg(g.ru(P,8,8,.68),.42,.56); col=g.mz(de,am,'#8c8375'); col=g.mz(g.rg(g.ru(P,3,6),.5,.75,0,.7),col,'#4d453a'); return g.fin(col,.9,g.bu(g.ru(P,24,6,.7),.6,.012)).bruma(1600).m
    return wm('BordR',f)
def asfalto_real():
    def f():
        g=G('AsfT'); P=g.P; c=g.nd('ShaderNodeTexVoronoi',{'Vector':P,'Scale':110}); q=g.eje(c.outputs['Color'],0); col=g.mz(g.rg(q,.2,.95),'#454341','#84807a'); col=g.mz(g.rg(g.ru(P,.35,6,.62),.35,.68,0,.75),col,'#978c7c')
        pa=g.rg(g.vo(g.nd('ShaderNodeVectorMath',{0:g.esc(P,(1,.6,1)),1:g.esc(g.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':1.2,'Detail':4}).outputs[1],(.5,.5,0))},operation='ADD').outputs[0],.33),.34,.325); col=g.mz(g.ma('MULTIPLY',pa,.72),col,'#262524')                      # parches de asfalto nuevo
        x=g.eje(P,0); bd=g.ma('MAXIMUM',g.rg(x,BI+.95,BI+.05),g.rg(x,BD-.95,BD-.05)); bd=g.ma('MULTIPLY',bd,g.rg(g.ru(P,1.8,7,.65),.32,.6)); col=g.mz(g.ma('MULTIPLY',bd,.85),col,'#8b7657')                     # tierra en las orillas
        ac=g.rg(g.ru(P,1.1,6,.6,1.),.62,.72,0,.65); col=g.mz(ac,col,'#1f1e1d'); v=g.nd('ShaderNodeVectorMath',{0:P,1:g.esc(g.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':1.5,'Detail':6}).outputs[1],(.8,.8,0))},operation='ADD').outputs[0]; gt=g.ma('MULTIPLY',g.rg(g.vo(v,.55,'DISTANCE_TO_EDGE'),.012,.002),g.rg(g.ru(P,.4,2),.48,.54)); col=g.mz(gt,col,'#141312')
        l=g.rg(g.ma('ABSOLUTE',g.ma('SUBTRACT',x,(BI+BD)/2)),.062,.05); l=g.ma('MULTIPLY',l,g.rg(g.ru(P,10,7,.7),.44,.54,.05,.8)); col=g.mz(l,col,'#c9a03a'); return g.fin(col,g.rg(ac,0,1,.92,.55),g.bu(g.ma('SUBTRACT',c.outputs['Distance'],g.ma('ADD',gt,g.ma('MULTIPLY',pa,-.3))),.55,.007)).bruma(1600).m
    return wm('AsfT',f)
def monte(n,sem=1):   # zacate y monte que sale en las orillas
    import lugares_real as LR
    g=random.Random(sem); hm=LR.hierba_mat('MonteM','#4f7026','#86983a','#b8a660'); H=[LR.hierba('Mon%d'%i,60+i,.34,190,(.07,.24),hm) for i in range(3)]
    for i in range(n):
        y=g.uniform(-5,70)**1.0; s=g.random()
        if s<.55: x=BI+.12+g.uniform(0,.12); z=ZC
        elif s<.8: x=BD-.14-g.uniform(0,.12); z=ZC
        elif s<.92: x=XI+.05; z=0
        else: x=XD-.06; z=0
        LR.pone(g.choice(H),(x,y,z),(g.uniform(.35,.8),g.uniform(.5,1.3),g.uniform(.45,1.25)),(0,0,g.uniform(0,6)))
# ---- postes y cables
def postes(ys=(8.2,34,60,84),lado=1):
    ma=wm('PosteM',lambda:mad('PosteM','#5b4636')); L=Lote(); K=Lote(); T=Lote(); x=BI-.27 if lado>0 else BD+.27; r=random.Random(3); H=8.6
    ne=pinta('CableN','#161514',.6)
    for y in ys:
        L.barra((x,y,-.3),(x,y,H),.135,12,.10); [L.caja((x,y-.10,z),(1.9,.10,.12)) for z in(H-.35,)]; L.caja((x,y-.10,H-1.35),(1.3,.09,.11))
        for a in(-.85,-.35,.35,.85): K.barra((x+a,y-.10,H-.29),(x+a,y-.10,H-.12),.035,8,.028)
        for k in range(7): K.barra((x+.10,y-.11,1.9+.33*k),(x+.24,y-.11,1.9+.33*k),.012,5)
        K.barra((x+.13,y+.05,.1),(x+.13,y+.05,5.6),.03,7)
        for k in range(3): a=r.uniform(0,6); P=[(x+.17+.02*sn(b),y-.13-.13*cs(b+a)*.2,5.5+.23*cs(b)+.03*k) for b in np.linspace(0,tau,15)]; P=[(x+.22*cs(b)*.9,y-.17-.015*k,5.35+.24*sn(b)) for b in np.linspace(0,tau,17)]; [K.barra(P[i],P[i+1],.011,5) for i in range(16)]   # rollos de cable
        K.barra((x,y,H-1.9),(x+(1.55 if lado>0 else -1.55),y,H-1.35),.03,8); T.caja((x+(1.75 if lado>0 else -1.75),y,H-1.36),(.55,.22,.11))
    y=ys[0]
    for yy in ys[::2]:   # transformador
        cil('Trafo',(x-.36*lado*-1,yy+.02,H-1.95),.26,.72,wm('TrafoM',lambda:simple('TrafoM','#8f9694','#747a78',5,.5).m),nu=20); K.barra((x-.36*lado*-1,yy,H-1.6),(x-.2,yy-.1,H-.35),.012,5)
    def cable(a,b,fl,rr):
        a,b=V(a),V(b); q=[a+(b-a)*t+V((0,0,-fl*(1-(2*t-1)**2))) for t in np.linspace(0,1,15)]; [K.barra(q[i],q[i+1],rr,5) for i in range(14)]
    Y=[ys[0]-26]+list(ys)
    for i in range(len(Y)-1):
        for a in(-.85,-.35,.35,.85): cable((x+a,Y[i]-.1,H-.12),(x+a,Y[i+1]-.1,H-.12),.42,.010)
        for k in range(11): z=H-1.3-.10*k*.9+r.uniform(-.05,.05); cable((x+r.uniform(-.25,.25),Y[i],z),(x+r.uniform(-.25,.25),Y[i+1],z+r.uniform(-.06,.06)),r.uniform(.35,.95),r.choice((.009,.012,.016,.022)))
    for y in ys:
        for k in range(8):  # acometidas que cruzan a las casas
            otro=r.random()<.6; X=(XD-.05 if lado>0 else XI+.05) if otro else (XI+.05 if lado>0 else XD-.05); cable((x,y,H-1.2-.12*k),(X,y+r.uniform(-9,11),r.uniform(3.9,5.6)),r.uniform(.2,.7),r.choice((.007,.009,.012)))
    L.sale('PostesM',ma); K.sale('Cables',ne); T.sale('Lamp',pinta('LampA','#a8adab',.45))
# ---- carros
def rueda(L,Li,x,y,z,r=.33,an=.21,s=1):
    for a,b,rr in((-an/2,an/2,r),): L.barra((x+a,y,z),(x+b,y,z),rr,22)
    L.barra((x-an*.52,y,z),(x+an*.52,y,z),r*.90,22); Li.barra((x+s*an*.50,y,z),(x+s*(an*.50+.015),y,z),r*.60,16); Li.barra((x+s*an*.5,y,z),(x+s*(an*.5+.035),y,z),r*.16,10)
def carro(n,color,tipo='pickup'):
    """mira hacia -Y (el frente en -Y), piso en z=0"""
    p=vac(n); co=wm('Car'+color,lambda:pint_carro('Car'+color,color)); ne=pinta('Llanta','#191817',.85); gl=vidrio(); cr=alum(); Lr=Lote(); Li=Lote()
    if tipo=='pickup': S=[(-2.45,.50,.84,.84,.80,.80),(-2.38,.40,.92,.93,.84,.80),(-1.6,.36,.98,1.00,.86,.78),(-1.02,.36,1.02,1.06,.86,.74),(-.50,.36,1.04,1.66,.86,.64),(-.30,.36,1.04,1.72,.86,.64),(.30,.36,1.04,1.73,.86,.64),(.42,.36,1.04,1.66,.86,.64),(.55,.36,1.04,1.06,.86,.74)]; cab=(3,8); L_=2.45
    elif tipo=='turismo': S=[(-2.15,.46,.72,.73,.78,.74),(-2.08,.34,.80,.82,.84,.76),(-1.3,.30,.90,.92,.86,.74),(-.85,.30,.93,.97,.86,.70),(-.15,.30,.95,1.40,.86,.58),(.15,.30,.95,1.44,.86,.58),(.75,.30,.95,1.42,.86,.58),(1.35,.32,.95,1.00,.86,.68),(2.0,.36,.90,.92,.84,.74),(2.12,.46,.78,.80,.78,.72)]; cab=(3,7); L_=2.12
    v=[]; F=[]; M=11
    for y,zb,zc_,zt,w,wt in S:
        P=[(0,zb),(w*.86,zb),(w,zb+.12),(w*1.0,(zb+zc_)/2),(w*.965,zc_-.03),(w*.94,zc_)]; P+=[(w*.94+(wt-w*.94)*.5,zc_+(zt-zc_)*.55),(wt,zt-.05 if zt-zc_>.2 else zt),(wt*.86,zt),(wt*.4,zt+.012),(0,zt+.016)]
        v+=[(a,y,b) for a,b in P]+[(-a,y,b) for a,b in P]
    K=2*M; fm=[]
    for j in range(len(S)-1):
        for i in range(M-1):
            for lado in(0,1):
                a=j*K+i+lado*M; q=(a,a+1,a+1+K,a+K); F.append(q if lado else q[::-1]); vid=(i in(5,6) and cab[0]<=j<cab[1]) or (i in(7,8,9) and (j==cab[0] or j==cab[1]-1) and tipo=='turismo') or (i in(7,8,9) and j==cab[0]); fm.append(1 if vid else 0)
    for j,inv in((0,0),(len(S)-1,1)): b=j*K; poly=[b+i for i in range(M)]+[b+M+i for i in range(M-2,0,-1)]; F.append(poly[::-1] if inv else poly); fm.append(0)
    o=malla(n+'B',v,F,co,p); o.data.materials.append(gl); o.data.polygons.foreach_set('material_index',fm); q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=2
    for y in((-1.62,1.55) if tipo=='pickup' else (-1.38,1.30)):
        for s in(-1,1): rueda(Lr,Li,s*.74,y,.33,.345 if tipo=='pickup' else .31,.22,s); x=s*.865; toro('Arco',(s*.80,y,.35),.40,.05,pinta('Plast','#201f1e',.8),p,(0,R(90),0),24,6)
    if tipo=='pickup':   # palangana
        B=Lote(); 
        for s in(-1,1): B.caja((s*.83,1.52,.76),(.07,1.96,.58))
        B.caja((0,2.47,.76),(1.70,.07,.58)); B.caja((0,.57,.76),(1.66,.05,.58)); B.caja((0,1.52,.52),(1.66,1.9,.06)); o=B.sale(n+'P',co,.02); o.parent=p; caja('Def',(0,2.58,.46),(1.62,.12,.16),cr,p,.03)
        for s in(-1,1): caja('Luz',(s*.75,2.512,.80),(.13,.02,.30),pinta('Stop','#a5161a',.25),p,.01)
        placa(p,(0,2.65,.47),180)
    else:
        for s in(-1,1): caja('Luz',(s*.62,2.115,.70),(.26,.05,.13),pinta('Stop','#a5161a',.25),p,.02)
        caja('DefT',(0,2.12,.44),(1.5,.12,.20),co,p,.05); placa(p,(0,2.19,.47),180)
    y=S[0][0]
    for s in(-1,1): caja('Far',(s*.60,y+.01,S[0][2]-.14),(.32,.08,.16),mat('FaroV','#f3f1e6',.12,coat=1),p,.03); caja('Esp',(s*1.0,S[cab[0]][0]+.42,S[cab[0]][2]+.12),(.20,.09,.15),pinta('Plast','#201f1e',.8),p,.03)
    caja('Parr',(0,y-.0,S[0][2]-.15),(.80,.06,.15),pinta('Plast','#201f1e',.8),p,.015); caja('Def1',(0,y-.03,S[0][1]+.02),(1.56,.16,.20),cr if tipo=='pickup' else co,p,.05); placa(p,(0,y-.125,S[0][1]+.03),0)
    a=Lr.sale(n+'Ll',ne,0,True); a.parent=p; b=Li.sale(n+'Ri',cr,0); b.parent=p; return p
def placa(p,loc,rz): plano('Placa',loc,.32,.16,mat('PlacaM','#fff',.4,img='tex/placa.png'),p,(R(90),0,R(rz)))
def pint_carro(n,c):
    g=G(n); P=g.P; col=g.mz(g.rg(g.ru(P,1.5,6),.4,.75,0,.30),c,'#9a8f7c'); z=g.eje(P,2); col=g.mz(g.ma('MULTIPLY',g.rg(z,.75,.18,0,.8),g.rg(g.ru(P,3,6),.3,.65)),col,'#8a7758'); return g.fin(col,.32,None,.15,Coat_Weight=.6,Coat_Roughness=.12).m
def moto(n,color):
    p=vac(n); ne=pinta('Llanta','#191817',.85); co=pinta('Mot'+color,color,.3); cr=alum()
    for y in(-.62,.62): toro('Rm',(0,y,.29),.25,.05,ne,p,(0,R(90),0),26,8); cil('Rc',(0,y,.29),.05,.10,cr,p,rot=(0,R(90),0),nu=12); [tubo('Ry',[(0,y,.29),(0,y+.23*cs(a),.29+.23*sn(a))],.006,cr,p,nr=2,nu=5) for a in np.linspace(0,tau,8,False)]
    tubo('Hor',[(0,-.62,.29),(0,-.42,.80),(0,-.36,.95)],.030,cr,p); tubo('Man',[(-.32,-.30,.98),(-.12,-.38,.98),(.12,-.38,.98),(.32,-.30,.98)],.014,ne,p); loft('Tan',suaviza([(-.24,.05,.05,0),(-.15,.12,.10,0),(.05,.13,.11,0),(.20,.08,.07,0)],10),co,p,18,loc=(0,-.08,.78),rot=(R(-90),0,0)); loft('Asi',[(-.32,.09,.03,0),(-.25,.12,.045,0),(.25,.11,.045,0),(.34,.07,.03,0)],ne,p,16,loc=(0,.40,.78),rot=(R(-90),0,0)); caja('Mot',(0,0,.40),(.24,.36,.30),cr,p,.05); tubo('Esc',[(.13,-.05,.30),(.15,.30,.24),(.17,.75,.34)],[.025,.03,.045],cr,p); caja('Gua',(0,-.63,.58),(.11,.38,.03),co,p,.01); caja('GuaT',(0,.66,.66),(.14,.36,.04),co,p,.01); esfera('FarM',(0,-.50,.84),(.09,.08,.09),mat('FaroV','#f3f1e6',.12,coat=1),p); return p
def puente_lejos(dx,dy,rap=False):
    """el puente Carías completo, puesto al final de la calle"""
    import puente_real as PR; ant=set(lib.S.collection.objects); PR.puente_real(True); E=vac('PuenteLejos',(dx,dy,ZC+.02))
    for o in list(lib.S.collection.objects):
        if o in ant or o is E: continue
        if o.name.split('.')[0] in('Hoja','Piedritas'): D.objects.remove(o); continue
        if o.name.split('.')[0] in('Acera','Calz','Bord','AceraI'): o.scale.y=211/230; o.location.y=99.5
        if o.parent is None: o.parent=E
    return E
def bandera(x,y,z):
    tubo('AstaB',[(x,y,z),(x,y,z+3.2)],.03,alum(),nr=2); N=16; v=[(x+1.5*i/(N-1),y+.10*sn(i*.9+j*.4)*i/N,z+3.1-.85*j/9-.10*(i/N)**2) for j in range(10) for i in range(N)]; g=G('BandR'); uv=g.nd('ShaderNodeUVMap').outputs[0]; k=g.eje(uv,1); a=g.ma('MULTIPLY',g.rg(k,.325,.34),g.rg(k,.675,.66)); g.fin(g.mz(a,'#1a73c9','#f4f6f6'),.7); malla('Band',v,rejilla(N,10,False),g.m,None,[(i/(N-1),j/9) for j in range(10) for i in range(N)])
def calle(rap=False,puente=True,trafico=True):
    """devuelve los carros por nombre para moverlos"""
    W_.clear(); r=random.Random(5); q=Cuadra(); nf=.35 if rap else 1.
    A=lambda n,a,b,z=None,**k: muro('Mu'+n,a,b,z,**k)
    piso(); 
    # ---- lado izquierdo (donde están ellos)
    comercio(q,-1,-14,-4.2,6.2,A('A_','#d8c79a','#c4ad78','#8d3b2a'),4,2,1.0,('CorB','#7d8f86'))
    casa_teja(q,-1,-4.2,4.4,A('B_','#eee6d2','#d9cdb2','#3f7f8c',hz=.95),'#5a3a22')                       # casa vieja de teja
    comercio(q,-1,4.4,12.6,6.4,ladrillo(),3,2,0,('CorC','#3f6d63'),vreja=2); rotulo('r_farma',-1,8.5,3.62,4.4,.84,.10); toldo(-1,7.1,9.9,'#1f7a45',None,3.05,1.2,.70); q.caja(-1,8.5,3.28,.04,8.2,.12,.22,conc('ConcW','#c9c3b4','#e6e0d2')); q.caja(-1,8.5,6.2,.06,8.2,.26,.34,conc('ConcW'))
    comercio(q,-1,12.6,20.2,3.4,A('C_','#f0c23a','#dba524','#b3261e',hz=1.2),3,1,1.05,('CorD','#a8352a')); rotulo('r_comedor',-1,16.4,3.62,5.2,.92,.12)
    comercio(q,-1,20.2,30,6.6,A('D_','#5fa8a0','#4a8f88','#27514e'),4,2,1.05); rotulo('r_repu',-1,25,3.75,5.4,.95,.14)
    casa_teja(q,-1,30,39,A('E_','#e0a090','#c98472','#7a3a34',hz=.95),'#2f5a4c'); comercio(q,-1,39,50,9.2,A('F_','#d9d4c6','#c2bba9','#5c6a78'),4,3,1.0); rotulo('r_ferre',-1,44,3.8,6.2,1.0,.14)
    
    # ---- lado derecho
    comercio(q,1,-14,-2,3.3,A('G_','#7aa04c','#64883c','#38502a'),4,1,1.0,('CorE','#c9b89a')); 
    comercio(q,1,-2,7.5,3.5,A('H_','#2f8f8a','#257a76','#e8dcc0',hz=1.15),3,1,1.1,('CorF','#2b6f8f')); rotulo('r_pulp',1,2.75,3.75,4.6,1.0,.14)                                # pulpería de don Chepe
    casa_teja(q,1,7.5,16,A('I_','#f2ead8','#ded2b8','#3a6ea5',hz=.95),'#7a4526'); comercio(q,1,16,26,6.6,A('J_','#e58f4a','#cc7636','#7a3d20'),4,2,1.05); rotulo('r_varie',1,21,3.8,4.8,1.04,.14)
    comercio(q,1,26,35,6.2,A('K_','#cfd8d6','#b4bfbd','#2f6f9f'),4,2,1.05,('CorB','#7d8f86')); rotulo('r_zapa',1,30.5,3.75,5,.95,.14); comercio(q,1,35,46,9.4,A('L_','#e9d9a8','#d2bf88','#8a5a30'),4,3,1.0); rotulo('r_barber',1,40,3.75,3.2,.95,.14)
    casa_teja(q,1,46,53,A('E_','#e0a090','#c98472','#7a3a34'))
    # carteles pegados
    for i,(s,u,v) in enumerate(((-1,13.1,1.7),(-1,19.8,1.8),(1,-1.7,1.75),(1,7.15,1.8),(-1,4.7,1.6),(1,15.7,1.6),(1,25.7,1.7))): rotulo('k%d'%(i%6),s,u,v,.52,.37,.145,marco=False)
    rotulo('m_baleada',-1,13.0,2.35,.62,.62,.15,marco=False)
    for s,u,z in((-1,10.8,7.1),(-1,24,7.3),(-1,45,9.9),(1,22,7.3),(1,29,6.9),(1,41,10.1),(-1,-8,6.9),(1,4,4.2)): tinaco(s,u,z)
    for s,u,z in((-1,6.6,7.1),(1,18,7.3),(-1,41,9.9),(-1,28,7.3)): x=XI-.6 if s<0 else XD+.6; tubo('AntT',[(x,u,z),(x,u,z+2.4)],.018,alum(),nr=2); [tubo('Ant',[(x-.45+.06*k,u-.02,z+2.3-.16*k),(x+.45-.06*k,u+.02,z+2.3-.16*k)],.008,alum(),nr=2,nu=5) for k in range(5)]
    q.sale(); postes((2.6,27,50)); postes((21,43),-1); monte(150 if rap else 300)
    # basura mínima: hojas secas
    import lugares_real as LR; LR.hoja_seca(lambda g:(BI-.15-abs(g.gauss(0,.5)),g.uniform(-3,14),.0),40); LR.hoja_seca(lambda g:(BI+.2+abs(g.gauss(0,.25)),g.uniform(-3,16),ZC+.01),50,5)
    # árboles: un almendro en la acera y los guanacastes de la entrada del puente
    tr=simple('TroncoK','#5f5245','#877a69',6.,.95,1500,.7,.03); h1=hojas('HojaK1','#2f5218','#5d8a2c','#86a03a'); h2=hojas('HojaK2','#2a4a1c','#4d7630','#6b8a30'); T1=arbol_malla('KA',51,5.6,h1,tr,.17,int(26000*nf),1.25,.38); T2=arbol_malla('KB',52,15,h2,tr,.20,int(60000*nf),1.5,.26); T3=arbol_malla('KC',53,12,h1,tr,.19,int(42000*nf),1.3,.30)
    clon(T1,(BD+.75,12.8,0),1.0,1.2); clon(T1,(BD+.75,38,0),1.1,4.)
    for x,y,e,m in((-6.5,56,.95,T2),(18.,57,1.0,T2),(-13,60,1.0,T3),(25,60,1.0,T3),(-9,66,.8,T3),(21,67,.85,T3)): clon(m,(x,y,-.5),e,r.uniform(0,6))
    for i in range(26): s=r.choice((-1,1)); clon(r.choice((T1,T3)),(XI-r.uniform(9,40) if s<0 else XD+r.uniform(9,40),r.uniform(10,52),0),r.uniform(.6,1.1),r.uniform(0,6))
    su=simple('SueloK','#6f624a','#8a7d58',.25,1.,1600,.5,.05); [malla('SuK',[(a,-60,-.2),(b,-60,-.2),(b,60,-.2),(a,60,-.2)],[(0,1,2,3)],su.m) for a,b in((-120,XI-1),(XD+1,130))]; malla('Talud',[(-120,60,-.2),(130,60,-.2),(130,80,-9.4),(-120,80,-9.4)],[(0,1,2,3)],su.m)
    if puente: puente_lejos((BI+BD)/2+5.12,58,rap); bandera(5.55,82,14.2)
    C={}
    if trafico:
        C['p1']=carro('PickB','#e9e7df'); C['p1'].location=(BD-1.05,14.5,ZC+.02); C['p1'].rotation_euler=(0,0,0)
        C['p2']=carro('PickR','#8c1f1f'); C['p2'].location=(BI+1.05,24,ZC+.02); C['p2'].rotation_euler=(0,0,R(180))
        C['t1']=carro('TurA','#3d4a57','turismo'); C['t1'].location=(BD-1.0,31,ZC+.02); C['t2']=carro('TurB','#b9b3a4','turismo'); C['t2'].location=(BI+2.6,46,ZC+.04); C['t2'].rotation_euler=(0,0,R(180))
        C['m1']=moto('MotA','#c22a22'); C['m1'].location=(BI+.55,5.6,ZC+.02); C['m1'].rotation_euler=(R(0),R(9),R(168)); C['m2']=moto('MotB','#1f55a8'); C['m2'].location=(BI+.55,6.7,ZC+.02); C['m2'].rotation_euler=(0,R(9),R(172))
    return C

def mototaxi(n='Moto',color='#c8201c'):
    """mototaxi de tres ruedas; frente en -Y. Asiento de atrás en y=.62, manubrio en y=-.62"""
    p=vac(n); ne=pinta('Llanta','#191817',.85); co=wm('Car'+color,lambda:pint_carro('Car'+color,color)); cr=alum(); lo=pinta('LonaN','#1c1d22',.6); vi=pinta('VinilMt','#26262b',.45); am=pinta('AmMt','#f2b91d',.4); Lr=Lote(); Li=Lote()
    for s in(-1,1): rueda(Lr,Li,s*.60,.72,.245,.25,.13,s)
    rueda(Lr,Li,0,-1.22,.245,.25,.12,1); [setattr(o,'parent',p) for o in(Lr.sale(n+'Ll',ne,0,True),Li.sale(n+'Ri',cr))]
    B=Lote(); B.caja((0,.25,.30),(1.16,1.70,.07)); B.caja((0,1.16,.62),(1.18,.07,.66)); [B.caja((s*.57,.86,.58),(.06,.62,.50)) for s in(-1,1)]; o=B.sale(n+'C',co,.03); o.parent=p
    T=Lote(); T.caja((0,-.70,.62),(.98,.05,.66)); T.caja((0,-.92,.42),(.40,.42,.10)); o=T.sale(n+'F',co,.04); o.parent=p; caja('Raya',(0,-.732,.66),(.90,.012,.07),am,p,0); caja('RayaT',(0,1.20,.70),(1.10,.012,.08),am,p,0)
    caja('Guard',(0,-1.22,.52),(.17,.46,.04),co,p,.015); tubo('Horq',[(0,-1.22,.25),(0,-1.02,.70),(0,-.80,1.0)],.030,cr,p); tubo('Manu',[(-.36,-.62,1.02),(-.14,-.74,1.04),(.14,-.74,1.04),(.36,-.62,1.02)],.015,ne,p); [cil('Puno',(s*.33,-.635,1.022),.022,.12,ne,p,rot=(0,R(90),R(s*20)),nu=10) for s in(-1,1)]
    for s in(-1,1): esfera('FaroM',(s*.28,-.745,.80),(.085,.05,.085),mat('FaroV','#f3f1e6',.12,coat=1),p); esfera('Dir',(s*.43,-.74,.80),(.035,.03,.035),pinta('Dir','#e8861c',.2),p); tubo('Par1',[(s*.50,-.70,.32),(s*.50,-.68,1.0),(s*.52,-.44,1.72)],.017,cr,p); tubo('Par2',[(s*.57,.30,.32),(s*.57,.30,1.74)],.014,cr,p); tubo('Par3',[(s*.57,1.14,.90),(s*.57,1.12,1.70)],.017,cr,p); tubo('Bar',[(s*.57,.30,.86),(s*.57,1.12,.86)],.013,cr,p)
    tubo('ParT',[(-.52,-.44,1.72),(.52,-.44,1.72)],.017,cr,p)
    # techo de lona, flecos y asientos
    N=17; v=[(x*.60,y,1.70+.17*(1-abs(x)**2.6)+.012*sn(y*9)) for y in np.linspace(-.62,1.20,14) for x in np.linspace(-1,1,N)]; o=malla('TechoM',v,rejilla(N,14,False),co,p); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.02
    for s in(-1,1): fl=[(s*.605,-.62+1.82*i/80,1.70-(.02+.075*abs(sn(i*math.pi/5)))*k) for i in range(81) for k in(0,1)]; malla('FlecoM',fl,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(80)],am,p,None,False)
    fl=[(-.60+1.2*i/50,-.625,1.72+.12*(1-abs(-1+2*i/50)**2.6)-(.02+.07*abs(sn(i*math.pi/5)))*k) for i in range(51) for k in(0,1)]; malla('FlecoF',fl,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(50)],am,p,None,False)
    caja('Asi',(0,.70,.62),(1.06,.46,.15),vi,p,.05); caja('Res',(0,1.02,.98),(1.06,.12,.62),vi,p,.05,(R(-10),0,0)); caja('AsiC',(0,-.12,.60),(.40,.42,.14),vi,p,.05); caja('BasC',(0,-.12,.42),(.30,.34,.24),pinta('Plast','#201f1e',.8),p,.02)
    vid=mat('VidMt','#dfe9ea',.05,alfa=.12); malla('Parab',[(-.48,-.715,1.0),(.48,-.715,1.0),(.50,-.47,1.66),(-.50,-.47,1.66)],[(0,1,2,3)],vid,p,[(0,0),(1,0),(1,1),(0,1)],False).visible_shadow=False
    caja('RotTab',(0,1.200,1.46),(.99,.018,.25),ne,p,.003); r_=mat('RotMt','#fff',.45,img='tex/r_moto.png'); plano('RotM',(0,-.50,1.80),.86,.12,r_,p) if 0 else None; plano('RotM2',(0,1.215,1.46),.96,.22,r_,p,(R(90),0,R(180)))
    esfera('Dado',(.36,-.52,1.50),.03,pinta('Dado','#f7f4ee',.4),p); tubo('DadoH',[(.36,-.48,1.68),(.36,-.52,1.53)],.003,ne,p); return p
def surtido(y0=-2,y1=7.5,n=3,x=None,sem=3):
    """estantes llenos en las puertas de la pulpería: latas, cajas, botellas y tiras de churros"""
    x=x or XD-.05; r=random.Random(sem); C=['#c8322a','#e8b21f','#2369a8','#2e8b57','#e67e22','#f0ede2','#7d3c98','#d35f8d','#5a3a22']; L={c:Lote() for c in C}; M=Lote(); w=(y1-y0)/n
    for i in range(n):
        u=y0+w*(i+.5); a,b=u-w*.36,u+w*.36
        for z in(.42,.82,1.22,1.62,2.02): M.caja((x-.16,u,z-.015),(.30,w*.74,.03))
        for s in(-1,1): M.caja((x-.16,u+s*w*.37,1.2),(.30,.04,2.2))
        for z in(.42,.82,1.22,1.62,2.02):
            y=a
            while y<b-.05:
                t=r.random(); c=r.choice(C); k=r.randint(2,4)
                for j in range(k):
                    if y>b-.06: break
                    if t<.4: d=.085; h=.115; [L[c].barra((x-.24+.10*q,y+d/2,z),(x-.24+.10*q,y+d/2,z+h),.037,10) for q in(0,1)]; L['#f0ede2'].barra((x-.24,y+d/2,z+.035),(x-.24,y+d/2,z+.075),.0385,10)
                    elif t<.72: d=r.uniform(.10,.16); h=r.uniform(.16,.27); L[c].caja((x-.20,y+d/2,z+h/2),(.14,d-.01,h)); L['#f0ede2'].caja((x-.272,y+d/2,z+h*.55),(.006,d*.7,h*.28))
                    else: d=.095; L[c].barra((x-.22,y+d/2,z),(x-.22,y+d/2,z+.19),.038,10); L[c].barra((x-.22,y+d/2,z+.19),(x-.22,y+d/2,z+.27),.030,8,.013); L['#f0ede2'].barra((x-.22,y+d/2,z+.27),(x-.22,y+d/2,z+.29),.015,8)
                    y+=d
                y+=r.uniform(.0,.05)
        for s in(-1,1):   # tiras de churros a los lados
            for k in range(8): c=C[(k*2+i)%7]; L[c].caja((x-.36,u+s*w*.40,2.25-.20*k),(.035,.15,.175),Matrix.Rotation(R(r.uniform(-8,8)),3,'X')); L['#f0ede2'].caja((x-.380,u+s*w*.40,2.25-.20*k),(.004,.09,.06))
    for c in C: L[c].sale('Sur'+c,pinta('Me'+c[1:],c,.42),.006,True)
    M.sale('Estante',pinta('EstM','#8a6b45',.7))
    G_=Lote()
    for j,(yy,k) in enumerate(((.95,3),(4.35,4))):   # cajillas de refresco en la acera
        for q in range(k): G_.caja((x-.55,yy,.14+.27*q),(.36,.50,.25))
    G_.sale('Cajillas',pinta('CajR','#b3261e',.45),.02)
    for i in range(n): area((x-1.15,y0+w*(i+.5),2.62),(x-.1,y0+w*(i+.5),1.1),38,.5,'#ffdca8',1.8)
