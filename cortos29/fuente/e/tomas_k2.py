"""Tomas B (cada noche, otra) y C (la última)."""
from motor_k import *
from tomas_k1 import relleno,sombra
def sentado(g,x,y,rz=14,t=TELAS[0],W=1.3,L=2.0,z=.03):
    """un vecino sentado en su cama, piernas debajo de la cobija"""
    e=g.root.scale[0]; c=Cama(x,y,rz,W,L,t,lambda X,Y:bulto_piernas(X/1.15,Y*1.75/L)*1.15,-.24,almo=((0,L/2-.12,.70),(W*.34,.075,.17)),z=z); g.root.parent=c.g; g.root.location=(0,L/2-.70*e,.285-.05*(e-1)); [setattr(o,'hide_render',True) for q in g.pi for o in(q[1].o,q[2])]; return c
@toma('B01')
def _(d):
    DIA((0,1)); K=Cam(); p=panadero(); c=sentado(p,-1.0,-4.9,18); horno(1.15,-3.3,-14); panes(1.15,-4.72,6,-10,.50); patas_(1.15,-4.72,.55); g_=vecino(3,-1.9,1.2,.045,-150)
    def an(t):
        u=ss(.2,.7,t)*(1-ss(1.3,1.8,t)); mir(p,t,3,cab=(-12*u+4,0,6+22*ss(1.3,1.7,t)),oj=(.6*ss(1.3,1.7,t),0),cej=(.8,-.6),bo=(-.2,.75*u+.1,.07)); manos(p,lerp((-.45,-.24,.22),(-.62,-.05,.62),u),lerp((.45,-.24,.22),(.62,-.05,.60),u)); vida(g_,t,2); K.va(t/d,((.25,-8.9,1.65),(.05,-4,1.0),46),((.2,-8.5,1.6),(.10,-4,1.0),47),(-.6,-5,1.2),5,t=t,mano=.004)
    return an
@toma('B02')
def _(d):
    DIA((0,1,4)); K=Cam(); T=tina(.05,-4.6,64,.03); g=chente(); q=vac('GorB',(0,.03,.0),g.cab); loft('GorBa',suaviza([(.50,.37,.335,0),(.52,.40,.365,0),(.56,.385,.35,0),(.70,.33,.30,0),(.80,.20,.18,0),(.84,.02,.02,0)],24),pinta('GorBa','#f2a7b8',.35),q,36); g.root.parent=T; g.root.location=(0,.20,-.06); [setattr(o,'hide_render',True) for a in g.pi for o in(a[1].o,a[2])]; cp=cepillo(None); v=vecino(3,1.9,-1.9,.045,-40); f=voz('B02'); es=mat('Espu','#ffffff',.55,sss=.2); [esfera('Esp',(x,y,z),r,es,g.cab,nu=12,nv=8) for x,y,z,r in((-.10,-.22,.86,.07),(.02,-.20,.90,.08),(.12,-.20,.86,.06))]
    def an(t):
        w=.05*sn(t*11); u=ss(f[0][0]+1.6,f[0][0]+1.9,t); mir(g,t,2,cab=(-6,0,6*sn(t*1.6)-30),oj=(.1,.1),cej=(.5,-.7),bo=(.9,.15,.07)); a=V((.56,-.12,.44+w)); g.mano(1,a,(1,-.1,.7)); g.mano(-1,(-.27,-.30,.20)); bpy.context.view_layer.update(); M=g.tor.matrix_world; cp.location=M@(a+V((.0,-.09,.02))); cp.rotation_euler=(R(4),R(-4),R(30)); vida(v,t,1); v.cab.rotation_euler=(R(6),0,0); v.boc(-.4,.3,.05); K.va(t/d,((-1.35,-8.6,1.55),(.10,-4.4,1.02),50),((-.95,-7.9,1.50),(.10,-4.5,1.06),54),(0,-4.8,1.2),4.5,t=t,mano=.004)
    return an
@toma('B03')
def _(d):
    DIA((0,1,4)); K=Cam(); T=tina(.05,-4.6,24,.03); g=chente(); q=vac('GorB',(0,.03,.0),g.cab); loft('GorBa',suaviza([(.50,.37,.335,0),(.52,.40,.365,0),(.56,.385,.35,0),(.70,.33,.30,0),(.80,.20,.18,0),(.84,.02,.02,0)],24),pinta('GorBa','#f2a7b8',.35),q,36); g.root.parent=T; g.root.location=(0,.20,-.06); [setattr(o,'hide_render',True) for a in g.pi for o in(a[1].o,a[2])]; cp=cepillo(None); f=voz('B03')[0]
    def an(t):
        k=hb('B03',t); w=sn(t*13)*pul(t,.05,1.0,.1); mir(g,t,2,cab=(4*ss(f[0],f[0]+.2,t),0,-18),oj=(0,.1),cej=(.7,-.6),bo=(.8,.1+k*.6,.07)); a=V((.58+.03*w,-.16,.56)); g.mano(1,a,(1,-.1,.7)); g.mano(-1,(-.27,-.30,.20)); bpy.context.view_layer.update(); M=g.tor.matrix_world; cp.location=M@(a+V((.02,-.09,.05))); cp.rotation_euler=(R(4),R(-4+7*w),R(6)); K.va(t/d,((-.30,-7.4,1.42),(.12,-4.5,1.22),60),((-.30,-7.3,1.42),(.12,-4.5,1.22),62),(.1,-5,1.3),4,t=t,mano=.003)
    return an
def desayuno(x,y,rz=0,s=0):
    m=mesita(x,y,rz,['#d98a3a','#4aa39a'][s%2],(1.35,.85,.86)); [taza(m,(a,b,.874),c) for a,b,c in((-.44,-.33,'#e8564c'),(.42,-.33,'#3c6ea5'),(-.02,-.34,'#f2b63c'))]; panes(0,.13,3,0,.916,m); return m
@toma('B03b')
def _(d):
    DIA((0,1,2,4,5)); K=Cam(); desayuno(-.35,-2.6,8); desayuno(.6,3.4,-6,1); Q=[]
    for g,x,y,rz in((panadero(),-1.52,-2.30,64),(chente(),.80,-2.55,-66),(vecino(2,0,0),-.15,-1.72,8),(vecino(3,0,0),-.66,3.80,60),(vecino(4,0,0),1.65,3.5,-70),(berta(),1.2,8.6,-10)): Q.append((pon(g,x,y,rz),rz))
    for i,(g,_) in enumerate(Q): manos(g,(-.33*g.w,-.12,.10),(.30*g.w,-.30,.44) if i in(0,3) else (.33*g.w,-.12,.10))
    ta=taza(None,(0,0,0),'#e8564c')
    def an(t):
        for i,(g,rz) in enumerate(Q): mir(g,t,i*1.1,cab=(8+3*sn(t*2+i),0,8*sn(t*1.1+i*2)),oj=(0,-.4),cej=(.4,-.4),bo=(.6,.12*max(0,sn(t*7+i*2)),.06))
        g=Q[0][0]; bpy.context.view_layer.update(); ta.location=g.tor.matrix_world@V((.30*g.w-.02,-.405,.42)); ta.rotation_euler=(0,0,R(150)); K.va(t/d,((2.2,-9.9,2.3),(-.6,-1,.9),44),((-1.3,-8.6,2.6),(.2,1,.8),42),(-.3,-2.8,1),7,t=t,mano=.004)
    return an
def capa(g,c='#d99a2f',c2='#f7ecd0',alto=.40):
    """envuelta en una cobija, con los brazos adentro"""
    m=telaC('Capa'+c,c,c2,3); o=loft('CapaM',suaviza([(-.36,.40,.36,0),(-.34,.415,.375,0),(-.05,.375,.335,0),(.20,.335,.295,0),(.38,.265,.235,0),(.46,.205,.195,0),(.485,.190,.185,0)],28),m,g.tor,48,tapa=False,uvk=(3,2)); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.022; toro('CapaB',(0,0,.475),.185,.032,pinta('DobB','#fbf4e4',.95),g.tor,(R(4),0,0),nu=36,nv=10)
    for q in g.br: [setattr(x,'hide_render',True) for x in(q[1].o,q[2],q[3])]
    for x in g.tor.children:
        if x.name.split('.')[0] in('BufC','Buf'): x.hide_render=True
    return o
def en_guardia(): return L_(.35,-4.6,14)
@toma('B04')
def _(d):
    NOCHE((0,1,2,4,5),1.0); K=Cam(); relleno(1.2); g=en_guardia(); silla_=None; ta=taza(None); farola_suelo(-.75,-4.5,120); V_=mat('Vaho','#ffffff',.9,alfa=.18); va=[esfera('Vaho',(0,0,-9),.03,V_,None,nu=10,nv=7) for _ in range(5)]
    def an(t):
        s=ss(1.0,1.2,t); mir(g,t,9,cab=(-2,0,-30+66*ss(.7,1.0,t)),oj=(-.9+1.8*ss(.65,.85,t),.1),cej=(1.1,.3),bo=(-.5,0,.045)); g.parp(0); g.mano(1,(.17,-.36,.24),(1,-.1,-.6)); g.mano(-1,(-.12,-.37,.22),(-1,-.1,-.6)); bpy.context.view_layer.update(); p=g.tor.matrix_world@V((.03,-.47,.17)); ta.location=p; ta.rotation_euler=(0,0,R(190))
        for i,o in enumerate(va): q=(t*.6+i/5)%1; o.location=p+V((.03*sn(q*9+i),0,.16+.30*q)); o.scale=(.03+.04*q,)*3
        K.va(t/d,((.05,-7.35,1.35),(.30,-4.6,1.12),50),((.08,-7.1,1.35),(.30,-4.6,1.14),52),(.3,-5,1.2),4,t=t,mano=.003)
    return an
@toma('B05')
def _(d):
    DIA((0,1,2,3,4,5),.38,rot=120); K=Cam(); g=en_guardia(); capa(g); ta=taza(None,(-.42,-5.0,.055)); se=malla('Serv2',[((i/14-.5)*.26,(j/14-.5)*.26,.150-1.9*max(0,math.hypot((i/14-.5)*.26,(j/14-.5)*.26)-.078)) for j in range(15) for i in range(15)],rejilla(15,15,False),telaC('TelServ','#d9463b','#fbf4e4',4),ta,[(i/8,j/8) for j in range(15) for i in range(15)]); so=se.modifiers.new('s','SOLIDIFY'); so.thickness=.006
    def an(t):
        w=sn(t*2.2); mir(g,t,0,cab=(14+4*w,4*w,6),cej=(.2,-.5),bo=(.3,.12+.10*w,.045)); g.parp(1); g.tor.rotation_euler=(R(2),R(3*w),0); [setattr(tr,'rotation_euler',(R(-6),R(-q*18),0)) for q,tr in g.trenzas]; K.va(t/d,((-.05,-7.6,1.25),(.12,-4.6,1.0),48),((-.05,-7.35,1.25),(.12,-4.6,1.02),50),(.3,-5,1.2),4,t=t,mano=.003)
    an.fijas=[g]; return an
def harina_mat():
    f='tex/harina.png'
    if not os.path.exists(f):
        from PIL import Image as I,ImageDraw,ImageFilter
        n=1024; r=np.random.default_rng(4); a=np.zeros((n,n))
        for k in(4,8,16,32,64,128): b=np.array(I.fromarray(r.random((k,k)).astype(np.float32)).resize((n,n),I.BICUBIC)); a+=b/k**.55
        a=(a-a.min())/(a.max()-a.min()); y,x=np.mgrid[0:n,0:n]/n-.5; bo=1-np.clip((np.hypot(x*1.6,y*1.02)*2-.62)/.36,0,1); m=((a*.55+bo*.9)>.80).astype(np.uint8)*255; im=I.fromarray(m); d=ImageDraw.Draw(im)
        for i in range(9):
            Y=60+i*108
            for s in(-1,1): X=512+s*110+18*math.sin(i*1.3)+(10 if i%2 else -10); d.ellipse((X-26,Y-34+(s>0)*46,X+26,Y+34+(s>0)*46),fill=0)
        im=im.filter(ImageFilter.GaussianBlur(3)); im.save(f)
    g=G('Harina'); u=g.nd('ShaderNodeUVMap').outputs[0]; t=g.nd('ShaderNodeTexImage',{0:u}); t.image=D.images.load(os.path.abspath(f)); t.image.colorspace_settings.name='Non-Color'; P=g.P; g.fin(g.mz(g.rg(g.ru(P,40,4),.3,.7),'#efe8da','#fffdf6'),.95,g.bu(g.ru(P,60,4),.5,.004)); tr=g.nd('ShaderNodeBsdfTransparent'); mx=g.nd('ShaderNodeMixShader'); L=g.t.links; L.new(t.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(g.b.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],g.o.inputs[0]); return g.m
def harina(x,y,w,l,z=.062):
    N=40; v=[];uv=[]
    for j in range(N):
        for i in range(N): X=(i/(N-1)-.5)*w; Y=(j/(N-1)-.5)*l; v.append((x+X,y+Y,z+.035*(cs((x+X)/AN*1.4)-1)+.02*sn((y+Y)*.7)+.006*sn(X*9)*sn(Y*8))); uv.append((i/(N-1),j/(N-1)))
    return malla('HarinaP',v,rejilla(N,N,False),harina_mat(),None,uv)
def saco(p,loc,rot=(0,0,0)):
    g=vac('Saco',loc,p); g.rotation_euler=rot; loft('SacM',suaviza([(-.24,.02,.02,0),(-.235,.13,.10,0),(-.12,.17,.13,0),(.06,.16,.12,0),(.16,.12,.09,0),(.24,.13,.10,0),(.235,.115,.085,0),(.10,.10,.08,0)],26),pinta('SacM','#e9dcc0',.95,.12,6,.4),g,30,tapa=False); bl('SacE',(0,-.135,-.03),(.15,.012,.10),pinta('SacE','#c8553f',.8),g,.01); return g
@toma('B06')
def _(d):
    NOCHE((0,1,2,3,4,5),1.0); K=Cam(); relleno(1.2); g=L_(.35,-4.3,-12); farola_suelo(-1.35,-3.9,150); farola_suelo(1.65,-2.9,130); S=saco(g.tor,(-.62,-.20,-.22),(0,0,0)); harina(.3,-6.0,2.7,2.2); m=mat('HarP','#fffaf0',.95); r=random.Random(2); GR=[(esfera('HarG',(0,0,-9),r.uniform(.006,.016),m,None,nu=7,nv=5),r.uniform(0,.85),r.gauss(0,.10),r.uniform(.6,1.3),r.uniform(.2,.9)) for _ in range(110)]
    def an(t):
        c=(t*1.05)%1; u=ss(.05,.45,c)*(1-ss(.7,1.,c)); mir(g,t,2,cab=(8,0,14-26*u),oj=(.3,-.5),cej=(.4,.3),bo=(.5,.1,.05)); a=lerp((.12,-.34,.26),(.52,-.34,.30),u); g.mano(1,a,(1,.1,-.4)); g.mano(-1,(-.60,-.20,.09),(-1,.2,.1)); bpy.context.view_layer.update(); M=g.tor.matrix_world
        for o,t0,s,v,h in GR:
            q=(t*1.05-t0)%1; k=int(t*1.05-t0)
            p=M@V((.12+.40*ss(.05,.45,min(.45,.12+t0*.35)),-.44,.28)); q2=q*.95; z=p.z+.35*h*q2-2.2*q2*q2; o.location=(p.x+(s+.45*(t0-.3))*q2*2.2,p.y-v*q2*1.1,z) if t*1.05-t0>0 and z>.07 else (0,0,-9)
        K.va(t/d,((.15,-8.6,1.55),(.25,-4.6,.98),48),((.15,-8.2,1.5),(.25,-4.7,.98),49),(.3,-4.8,1.),4.5,t=t,mano=.004)
    return an
@toma('B07')
def _(d):
    DIA((0,1,2,3,4,5),.36,rot=130); K=Cam(); [harina(.1+.2*sn(i*2),-5.4+2.35*i,2.9,2.5,.062) for i in range(3)]; H_=mat('HueP','#6e5a42',1.); [esfera('Hue',(-.05+q*.40+.10*sn(i),.2+3*.8+i*.62+(.25 if q>0 else 0),.045),(.09,.13,.012),H_,None,nu=14,nv=7) for i in range(17) for q in(-1,1)]; g=L_(-1.35,-3.6,150)
    def an(t): u=ss(1.35,2.0,t); mir(g,t,2,cab=(30-26*u,0,-30+8*u),oj=(0,-.6+.6*u),cej=(1,-.4),bo=(-.3,.25,.05)); manos(g,(-.30,-.14,.06),(.30,-.14,.06)); K.va(ss(0,d,t),((.45,-7.6,1.15),(.05,-4.6,.05),50),((.35,-8.3,1.9),(.0,4,.9),42),(.1,-4.5,.2),7,t=t,mano=.003)
    return an
def maiz_en(d_): return grano(d_.pico,(0,-.12,-.01))
@toma('B08')
def _(d):
    DIA((0,1,2,3,4,5)); K=Cam(); D=D_(.10,-4.75,58); l=lata_calle(.92,-4.70,96+180); plato_=[grano(None,(.52+.05*sn(i*3),-4.86+.045*(i%4),.066)) for i in range(4)]; m=maiz_en(D); cae=grano(None,(0,0,-9)); T=1.25
    def an(t):
        a=ss(.55,T-.05,t)*(1-ss(T+.10,T+.45,t)); b=ss(1.9,2.2,t); dv(D,t,.7,(10+38*a-6*b,0,-6*b),(.3,-.5+.3*b),pi=16*pul(t,T-.08,T+.06,.06)); m.hide_render=t>T-.02; bpy.context.view_layer.update(); p=D.pico.matrix_world@V((0,-.12,-.02)); 
        if t<=T-.02: cae.location=(0,0,-9); cae['p']=tuple(p)
        else: q=t-T+.02; p0=V((.56,-4.76,.26)); cae.location=(p0.x+.02*min(1,q*6),p0.y,max(.068,p0.z-4.*q*q))
        K.va(t/d,((.42,-7.0,.72),(.50,-4.7,.34),58),((.46,-6.7,.66),(.52,-4.7,.33),60),(.4,-4.9,.35),3.6,t=t,mano=.003)
    return an
@toma('B09')
def _(d):
    DIA((0,1,2,3,4,5)); K=Cam(); D=D_(.02,-4.62,64); l=lata_calle(.95,-4.70,276); M=[grano(None,(.60+.055*i,-4.80+.05*(i%3),.068)) for i in range(4)]; f=voz('B09'); T=[1.05,1.75,2.25]
    def an(t):
        for i,o in enumerate(M[1:]):
            u=ss(T[i]-.0,T[i]+.22,t); o.location=(.655+.055*i+.34*u,-4.80+.05*((i+1)%3)+(.06-.03*i)*u,.068+.035*abs(sn(u*9))*(1-u)+.03*u); o.hide_render=u>.98
        w=sum(pul(t,q+.2,q+.3,.05,.12) for q in T); l.rotation_euler[1]=R(3*w*sn(t*50)); c=pul(t,2.35,3.05,.1); dv(D,t,.7,(16-26*c+8*c*sn(t*22),0,-8),(.3,-.6+.6*c),al=26*c*abs(sn(t*18)),pi=26*c*max(0,sn(t*22))); K.va(t/d,((.62,-6.3,.46),(.60,-4.7,.24),62),((.62,-6.15,.44),(.58,-4.7,.25),62),(.7,-4.85,.2),3.2,t=t,mano=.003)
    return an
def casita_tiza(x,y,e,z,alto=1.):
    """contorno de casa con tiza: lista de trazos, para dibujarla poco a poco"""
    w=.42*e; h=.34*e; return [(x-w/2,y,z),(x-w/2,y+h,z),(x-w/2-.05*e,y+h,z),(x,y+h+.24*e,z),(x+w/2+.05*e,y+h,z),(x+w/2,y+h,z),(x+w/2,y,z),(x-w/2,y,z)],[(x-.05*e,y,z),(x-.05*e,y+.18*e,z),(x+.07*e,y+.18*e,z),(x+.07*e,y,z)]
class Tiza:
    def __init__(s,pts,r=.010): s.p=[V(p) for p in pts]; s.L=[(b-a).length for a,b in zip(s.p,s.p[1:])]; s.t=sum(s.L); m=mat('Tiza','#f7f4ec',1.); s.o=[tubo('TizaL',[a,(a+b)/2,b],r,m,None,nr=4,nu=6) for a,b in zip(s.p,s.p[1:])]; s.pon(0)
    def pon(s,u):
        q=u*s.t; fin=s.p[0]
        for a,b,l,o in zip(s.p,s.p[1:],s.L,s.o):
            k=max(0,min(1,q/l)); o.hide_render=k<=.02; q-=l; o.location=a*(1-k); o.scale=(k,)*3
            if k>0: fin=a.lerp(b,k)
        return fin
def pizarra(): return bl('LoteT2',(-.2,-5.0,.03),(5.0,3.4,.09),wm('TizS',lambda:RL.simple('TizS','#6b5a47','#83705a',1.8,.95,None,.4,.004).m),None,.02)
XC=(-1.55,-1.02,-.38,.40,1.34); EC=(.62,.85,1.10,1.38,1.75)
@toma('B10')
def _(d):
    DIA((0,1,2,3,4,5)); K=Cam(); pizarra(); C=[casita_tiza(x,-5.5,e,.082) for x,e in zip(XC,EC)]; T=[(Tiza(a),Tiza(b)) for a,b in C[:4]]; g=L_(.10,-4.42,0,.075); ti=cil('TizaP',(0,0,0),.014,.09,mat('Tiza','#f7f4ec',1.),None,nu=10); D=D_(1.55,-4.55,-46,.075); f=voz('B10')
    def P(t):
        fin=None
        for i,(a,b) in enumerate(T):
            t0=-1.2+.95*i; p=a.pon(ss(t0,t0+.55,t)); q=b.pon(ss(t0+.55,t0+.80,t)) if t>t0+.55 else b.pon(0)
            if t>t0: fin=q if t>t0+.55 else p
        return V(fin) if fin is not None else V((-1.5,-5.5,.1))
    def F(t):   # punta de la tiza: entre casa y casa la mano viaja en arco, sin saltar
        i=int((t+1.2)//.95); t0=-1.2+.95*i
        if t>t0+.79 and i+1<len(T): u=(t-t0-.79)/.16; a,b=P(t0+.79),P(t0+.952); return a.lerp(b,ss(0,1,u))+V((0,0,.10*sn(math.pi*u)))
        return P(t)
    def an(t):
        x=sum(F(t+.05*n)[0] for n in range(-3,4))/7-.30; fin=F(t); P(t); mir(g,t,2,x,-4.38,0,.075,cab=(30,0,10),oj=(.3,-.9),cej=(.3,.2),bo=(.1,.05,.05)); agacha(g,.20,.16,-.02); g.tor.rotation_euler=(R(26),0,0); p=mundo_a_tor(g,V(fin)+V((.02,.05,.10))); g.mano(1,p,(1,.0,-.1)); g.mano(-1,(-.32,-.16,-.02)); ti.location=V(fin)+V((.005,.02,.045)); ti.rotation_euler=(R(-28),R(8),0); dv(D,t,.8,(14,0,14),(-.4,-.6)); K.va(t/d,((-.75,-7.7,2.35),(-.55,-5.0,.42),50),((-.35,-7.8,2.35),(-.25,-5.0,.42),49),(-.2,-5.2,.3),5,t=t,mano=.003)
    return an
@toma('B11')
def _(d):
    DIA((0,1,2,3,4,5)); K=Cam(); pizarra(); C=[casita_tiza(x,-5.5,e,.082) for x,e in zip(XC,EC)]; T=[(Tiza(a),Tiza(b)) for a,b in C]; [(a.pon(1),b.pon(1)) for a,b in T[:4]]; g=L_(.95,-4.10,0,.075); ti=cil('TizaP',(0,0,0),.014,.09,mat('Tiza','#f7f4ec',1.),None,nu=10); a,b=T[4]
    def an(t):
        p=a.pon(ss(.0,.95,t)); q=b.pon(ss(.95,1.25,t)); fin=q if t>.95 else p; mir(g,t,2,fin.x-.30,-4.08,0,.075,cab=(32,0,0),oj=(0,-.9)); agacha(g,.20,.16,-.02); g.tor.rotation_euler=(R(30),0,0); g.mano(1,mundo_a_tor(g,V(fin)+V((.02,.05,.10))),(1,.0,-.1)); g.mano(-1,(-.32,-.16,-.02)); ti.location=V(fin)+V((.005,.02,.045)); ti.rotation_euler=(R(-28),R(8),0); K.va(t/d,((.9,-6.9,2.2),(.75,-5.15,.12),54),((.3,-7.3,2.5),(.25,-5.15,.10),50),(1.2,-5.3,.1),5,t=t,mano=.003)
    return an
@toma('B12')
def _(d):
    DIA((0,1,2,3,4,5)); K=Cam(); g=L_(-.55,-5.0,24); b=berta(); b.root.location=(2.0,1.55,.045); E=escoba_()
    def an(t): u=ss(.1,.5,t); mir(b,t,1,2.0,1.55,-20,cab=(14,0,0),oj=(0,-.5),cej=(0,.6),bo=(-.7,0,.06)); barre(b,E,(1.69,.69,.075),-20,t,1.10,.78,.14); g.root.rotation_euler[2]=R(150); vida(g,t,2); g.cab.rotation_euler=(R(24-30*u),0,R(10)); manos(g,(-.31,-.08,.05),(.31,-.08,.05)); K.va(t/d,((-.95,-8.9,1.65),(.65,0,1.35),50),((-.95,-8.7,1.7),(.95,0,1.4),54),(lerp((-.55,-5,1.2),(2,1.5,1),ss(.4,.8,t))),5,t=t,mano=.004)
    return an
# ---------------- 4. la última
XB=2.05
def frente_berta(noche=False,ex=None):
    """frente a la casa de doña Berta: la fachada roja queda a la derecha"""
    if noche: NOCHE(ex=ex or 1.0)
    else: DIA((0,1,2,3,4,5),ex or .42,rot=150)
def tropa(quien='pcvwu'):
    Q={}
    if 'p' in quien: Q['p']=panadero()
    if 'c' in quien: Q['c']=gorrito(chente(),'#4a6fa0')
    if 'v' in quien: Q['v']=gorrito(vecino(2,0,0),'#b5503c')
    if 'w' in quien: Q['w']=vecino(3,0,0)
    if 'u' in quien: Q['u']=gorrito(vecino(4,0,0),'#5f8a4f','#efe6cc',-1)
    return Q
LT={'p':(-.75,3.9,62),'c':(-1.35,4.9,70),'v':(-1.0,2.7,50),'w':(-1.75,3.5,64),'u':(-2.05,2.2,52)}
@toma('C01')
def _(d):
    frente_berta(); K=Cam(); Q=tropa(); [pon(Q[k],*LT[k]) for k in Q]; g=L_(-.05,2.35,40); b=berta(); b.root.location=(1.75,4.6,.045); E=escoba_(); f=voz('C01')[0]
    def an(t):
        k=hb('C01',t); mir(b,t,1,1.75,4.6,38,cab=(16,0,0),cej=(0,.8)); barre(b,E,(2.32,3.88,.085),38,t,1.10,.78,.13)
        for i,(n,q) in enumerate(Q.items()): mir(q,t,i,cab=(-2,0,4*sn(t+i)),oj=(.2,.1),cej=(-.2,.8),bo=(-.7,(k*.9 if n=='p' else 0),.06))
        q=Q['p']; u=ss(.1,.4,t); q.mano(1,lerp((.45,-.10,.08),(.34,-.60,.36),u),(1,-.2,-.4)); q.mano(-1,(-.46,-.08,.06)); mir(g,t,2,cab=(-4,0,0),oj=(.2,.2),cej=(-.1,.5),bo=(-.6,0,.05)); manos(g,(-.35,-.06,.05),(.35,-.06,.05)); K.va(t/d,((-.35,-1.7,1.75),(-.1,4.2,1.10),46),((-.15,-1.4,1.7),(0,4.2,1.12),48),(-.4,3.4,1.2),5,t=t,mano=.004)
    return an
@toma('C02')
def _(d):
    frente_berta(); K=Cam(); b=berta(); b.root.location=(1.35,4.5,.045); E=escoba_(); f=voz('C02')[0]
    def an(t):
        k=hb('C02',t); u=ss(.05,f[0]+.25,t); rz=40-62*u; mir(b,t,1.4,1.35,4.5,rz,cab=(16-14*u,0,-22*u*(1-ss(f[0]+.2,f[0]+.5,t))),oj=(-.4,.1),cej=(-.2,1.3),bo=(-.9,.05+k*.85,.065)); c,s=cs(R(rz)),sn(R(rz)); barre(b,E,(1.35+s*.92,4.5-c*.92,.075),rz,t,1.10,.78,.10*(1-u)); K.va(t/d,((.55,1.35,1.55),(1.28,4.4,1.22),52),((.62,1.75,1.50),(1.28,4.4,1.28),56),(1.3,4.1,1.3),4,t=t,mano=.003)
    return an
@toma('C03')
def _(d):
    frente_berta(); K=Cam(); Q=tropa('pwv'); pon(Q['p'],-1.15,4.7,24); pon(Q['w'],.95,4.9,-20); pon(Q['v'],-2.25,3.8,34); g=L_(-.25,3.0,14); f=voz('C03')
    def an(t):
        u=ss(f[0][0]+1.35,f[0][0]+1.8,t); [mir(q,t,i,cab=(0,0,0),oj=(.3,.1),cej=(-.3,1.),bo=(-.9,0,.06)) for i,q in enumerate(Q.values())]; mir(g,t,2,cab=(2+18*u,0,4-10*u),oj=(.2*(1-u),.1-.9*u),cej=(-.2+.9*u,.9-1.8*u),bo=(-.7,0,.05)); manos(g,(-.27,-.16,.02),(.27,-.16,.02)); K.va(t/d,((.0,-.6,1.45),(-.25,3.2,1.15),54),((-.05,.0,1.35),(-.25,3.1,1.18),60),(-.25,2.7,1.2),4,t=t,mano=.003)
    return an
def portal(abre=True,noche=False,luz=60):
    """puerta grande de doña Berta, en la fachada roja, que se abre de verdad (hojas en MA)"""
    bpy.context.view_layer.update(); X=AN+AC; y=6.6; w,h=1.5,2.35; fo=mat('Aden','#3a2116',.95); bl('PoF',(X-.03,y,h/2+HA),(.10,w,h),fo,None,0); MA['ho']=[]
    m=mad('PoH','#2f5a4a','#4a8a72'); cal=AN_._mur('MuCal','#e9dfca','#f5eddc',None,peso=.7)
    for q in(-1,1): e=vac('PoHo',(X-.10,y+q*w/2,HA)); bl('PoHm',(0,-q*w/4,h/2),(.07,w/2-.01,h-.02),m,e,.012); [bl('PoHt',(-.045,-q*w/4,zz),(.03,w/2-.20,hh),m,e,.012) for zz,hh in((.60,.80),(1.62,.92))]; esfera('PoHk',(-.08,-q*(w/2-.10),1.08),.035,mat('Laton','#d9a441',.3,metal=.9),e,nu=12,nv=8); MA['ho'].append((q,e))
    [setattr(o,'hide_render',True) for o in lib.S.collection.objects if o.name.split('.')[0] in('Hoja','Tablero','VanoP','Cerco','Aldaba') and abs(np.mean([(o.matrix_world@V(c)).y for c in o.bound_box])-y)<.5 and np.mean([(o.matrix_world@V(c)).x for c in o.bound_box])>2]
    [bl('PoC',(X-.09,y+q*(w/2+.13),h/2+HA),(.18,.24,h),cal,None,.015) for q in(-1,1)]; bl('PoC',(X-.10,y,h+HA+.12),(.20,w+.55,.24),cal,None,.015); punto((X-.55,y,1.6),0,'#ffb765',.3); MA['luz']=[o for o in lib.S.collection.objects if o.name.startswith('Pt')][-1]
    li=mat('AdenL','#ffb765',.5,em=0); return X,y
def abre_(u): [setattr(e,'rotation_euler',(0,0,q*R(-105*u))) for q,e in MA['ho']]
@toma('C04')
def _(d):
    frente_berta(); K=Cam(); X,y=portal(); b=berta(); b.root.location=(1.62,5.35,.045); f=voz('C04'); Q=tropa('pv'); pon(Q['p'],-1.05,4.4,100); pon(Q['v'],-1.5,5.6,86)
    def an(t):
        k=hb('C04',t); u=ss(.10,.75,t); abre_(u); MA['luz'].data.energy=60*u; a=pul(t,.0,2.0,.15,.4); mir(b,t,1,1.62,5.35,-64,cab=(-2-3*k,0,-14),oj=(-.3,.1),cej=(.3,1.),bo=(-.5,.08+k*.9,.07)); b.mano(1,lerp((.50,-.05,.10),(.70,.10,.42),a),(1,.2,-.2)); b.mano(-1,lerp((-.50,-.10,.06),(-.46,-.24,.12),k),(-1,.2,-.4)); [mir(q,t,i,cab=(-4,0,0),oj=(0,.2),cej=(1,-.5),bo=(-.3,.3,.05)) for i,q in enumerate(Q.values())]
        K.va(t/d,((-2.3,1.8,1.75),(1.6,6.0,1.25),52),((-1.9,2.2,1.7),(1.6,5.9,1.3),56),(1.5,5.2,1.3),5,t=t,mano=.004)
    return an
@toma('C05')
def _(d):
    frente_berta(ex=.44); K=Cam(); b=sin_llaves(berta()); b.root.location=(.75,4.5,.045); g=L_(-.62,3.85,54); l=llavero(None,(0,0,0),1.15); f=voz('C05'); T=f[1][0]
    def an(t):
        k=hq('C05','berta',t); k2=hq('C05','lia',t); w=sn(t*2.6)*3; mir(b,t,1,.75,4.5,-38,cab=(12-4*k,0,-6),oj=(-.3,-.5),cej=(.5,.2),bo=(-.1,.06+k*.8,.065)); h=V((-.18,-.62,.30)); b.mano(-1,h,(-1,-.3,-.3)); b.mano(1,(.50,-.10,.06)); bpy.context.view_layer.update(); p=b.tor.matrix_world@(h+V((-.02,-.13,-.05))); l.location=p; l.rotation_euler=(R(w),R(2*sn(t*2.1)),R(-20)); MA['gr'].rotation_euler=(0,R(w*1.2),0)
        mir(g,t,2.2,cab=(-6,0,8),oj=(.4,.0),cej=(1.,-.5),bo=(-.1,k2*.8,.055)); manos(g,(-.35,-.08,.05),(.35,-.08,.05)); u=ss(T-.4,T+.3,t)
        q=V((.30,3.75,.86)); K.va(u,((.02,1.65,1.12),(.22,3.9,.80),62),((-.10,.95,1.35),(.12,4.2,1.18),56),lerp(q,(.5,4.1,1.2),u),3.4,t=t,mano=.003)
    return an
def dong(ca,t,ts,a=24): ca.rotation_euler=(0,R(sum(a*sn((t-q)*5.6)*math.exp(-(t-q)*.9) for q in ts if t>=q)),0)
@toma('C06')
def _(d):
    C=DIA((0,1,2,3,4,5),.36,rot=200); K=Cam()
    def an(t): dong(C['camp'],t,(.12,)); K.va(t/d,((1.2,2.5,1.6),(-1.0,19,7.2),52),((1.0,3.5,1.7),(-1.1,19,7.6),56),(-1.2,19,7),9,t=t,mano=.003)
    return an
@toma('C07')
def _(d):
    EXA[0]=.9; cielo_noche((-.5,.6,.5),1.2,40); K=Cam(); mu=AN_._mur('Murojo',*MUR['rojo']); cal=AN_._mur('MuCal','#e9dfca','#f5eddc',None,peso=.7); W,H,z0=5.9,2.5,.80
    bl('VeA',(0,0,z0/2-.3),(11,.4,z0+.6),mu,None,0); bl('VeA',(0,0,z0+H+1.),(11,.4,2.),mu,None,0); [bl('VeA',(q*(W/2+1.5),0,z0+H/2),(3.,.4,H+.01),mu,None,0) for q in(-1,1)]; [bl('VeC',(0,-.06,zz),(W+.5,.52,.18),cal,None,.02) for zz in(z0-.07,z0+H+.08)]; [bl('VeC',(q*(W/2+.13),-.06,z0+H/2),(.26,.52,H),cal,None,.02) for q in(-1,1)]
    bl('Cua',(0,3.75,1.8),(9,.2,4.4),AN_._mur('MuNo2','#e2b98a','#eecb9e',None,peso=.4),None,0); bl('Cua',(0,2.0,-.02),(9,3.8,.1),mad('Osc','#4a2f1e','#6d4830',.2),None,0); bl('Cua',(0,1.8,3.8),(9,3.6,.1),mad('Osc','#4a2f1e','#6d4830',.2),None,0); [punto((x,.8,3.2),90,'#ffbf73',.2) for x in(-1.6,1.6)]
    QQ=[Durm(berta(),-2.15,1.86,0,.05,1.5,None,TELAS[2],.36,34,rul=.06),Durm(panadero(),-.46,1.88,0,.05,1.30,None,TELAS[0],.33,30,rul=.10),Durm(gorrito(chente(),'#4a6fa0'),1.02,1.86,0,.05,1.10,None,TELAS[1],.25,34),Durm(vecino(3,0,0,alto=1.02),2.34,1.86,0,.05,1.0,None,TELAS[3],.25,34)]
    D=D_(2.48,-.02,30,z0+.03); r=AN_.Lote(); [r.barra((x,-.20,z0+.02),(x,-.20,z0+H),.016,6) for x in np.linspace(-W/2+.12,W/2-.12,2)]; r.sale('Reja',hierro()); maceta(-2.75,-.10,z0+.02,.8,0)
    def an(t):
        for i,q in enumerate(QQ): q.pon(t,i*1.4,1,(6,-6,8,-8)[i],(.5,.10+.12*max(0,sn(t*1.9+i*1.4)),.05),sub=.78)
        dv(D,t,.7,(6,0,20*sn(t)),(0,0)); ojd(D,1); K.va(t/d,((.95,-4.7,4.3),(.22,1.35,1.30),50),((-.7,-4.6,4.2),(-.12,1.35,1.32),52),(0,1.,1.3),6,t=t,mano=.003)
    return an
@toma('C08')
def _(d):
    NOCHE(ex=1.0); K=Cam(); relleno(1.2); g=L_(-.55,-4.75,34); farola_suelo(-1.55,-4.2,150); farola_suelo(1.9,-4.6,130); O=[]; XS=[(.14,-4.95,.50),(.72,-4.55,.44),(1.32,-4.15,.56),(1.95,-3.6,.40),(1.75,-2.9,.52),(1.1,-2.3,.46),(.45,-1.9,.5)]
    for x,y,e in XS: O.append(olla(None,(x,y,.045),e))
    A=[V((x,y-.43*e*0,.045+.36*e))+V((-.45*e,0,0)) for x,y,e in XS]; pts=[]
    for i,(x,y,e) in enumerate(XS): z=.045+.35*e; pts+=[(x+.462*e*cs(R(b)),y+.462*e*sn(R(b)),z+.02-.07*e*sn(R(b-180))) for b in (range(180,361,30) if i<4 else range(360,179,-30))]
    c0=cuerda(pts,.013,260); c=Tubo('Cuerda',mat('Soga','#c9a46a',.9),None,30,8,(1,16))
    def an(t):
        u=.5+.5*sn(t*3.4); mir(g,t,2,cab=(22,0,10),oj=(.3,-.7),cej=(.1,.8),bo=(.2,.04,.045)); agacha(g,.10,.10,-.04); g.tor.rotation_euler=(R(14),0,0); a=V((.05+.10*u,-.42,.10)); b_=V((.20-.05*u,-.46,.12+.10*u)); g.mano(-1,a+V((-.10,0,0)),(-1,0,-.4)); g.mano(1,b_,(1,.1,-.3)); bpy.context.view_layer.update(); M=g.tor.matrix_world; p=M@(a+V((-.08,-.06,0))); q=M@(b_+V((0,-.06,0))); s=V(pts[0]); c.pon([p+V((-.06,-.10,-.28)),p,(p+q)/2+V((0,-.02,.02)),q,(q+s)/2-V((0,0,.05)),s],[.013]*6)
        K.va(t/d,((-.9,-8.0,1.65),(.15,-4.4,.66),50),((.55,-7.9,1.95),(.65,-3.7,.60),47),(.0,-4.8,.8),5,t=t,mano=.004)
    return an
@toma('C09')
def _(d):
    NOCHE(ex=1.05); K=Cam(); relleno(); farola_suelo(3.0,-4.9,100); Q=fila_camas('wl'); L=Q['l']; g=L.g; T_=Tubo('Cuerda',mat('Soga','#c9a46a',.9),None,40,8,(1,18))
    def an(t):
        a=1-ss(1.2,1.5,t); L.pon(t,0,1-a,4-14*a*ss(.3,.6,t),(.6,.0,.05),oj=(.5*a,.1),cej=(.4*a,-.2-.5*a)); Q['w'].pon(t,2,1,8); M=L.c.g; bpy.context.view_layer.update(); w=.02*sn(t*3); pts=[M.matrix_world@V(p) for p in((.30,-.10,1.22),(.40,-.16,1.15),(.52,-.22,.98),(.60,-.26,.70),(.66,-.30,.30))]+[V((2.9,-4.75,.07)),V((3.4,-5.6,.17)),V((3.9,-7.2,.16))]; pts[5].z+=w; T_.pon(pts,[.014]*8); K.va(t/d,((3.25,-6.7,1.95),(2.10,-3.95,1.02),58),((3.05,-6.3,2.0),(2.05,-3.8,1.12),64),(2.0,-4.0,1.2),3.6,t=t,mano=.003)
    an.fijas=[g]; return an
