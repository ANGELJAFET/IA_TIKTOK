"""Gestos y cosas chicas que comparten las tomas"""
from escen_s import *
upd=lambda: bpy.context.view_layer.update()
def toca(g,s,p,codo=None):
    """lleva la mano s al punto p del mundo"""
    upd(); g.mano(s,g.tor.matrix_world.inverted()@V(p),codo)
def cab(g,x=0,y=0,z=0): g.cab.rotation_euler=(R(x),R(y),R(z))
def pon(g,x,y,rz=0,z=0): g.root.location=(x,y,z); g.root.rotation_euler[2]=R(rz); return g
def dice(g,id_,t,k=1.,an=.075,s=.3):
    v=habla(id_,t); v=0 if v<.05 else v; g.boc(s,v*k*1.05,an*(1-.12*v))
def tirita(g,t,k=1.): g.tor.rotation_euler[1]=R(1.1*k*sn(t*47)); g.cab.rotation_euler[1]=R(1.3*k*sn(t*51+1))
def vaho(p,n=7,sem=1,de=(0,-1,.25)):
    """aliento en el frío; an(t, momentos)"""
    m=_nube('Vaho','#e9f0ff',.26); r=random.Random(sem); O=[(esfera('Vah',(0,0,-99),1,m,nu=14,nv=10),V((r.gauss(0,.05),r.gauss(0,.05),r.gauss(0,.04))),r.uniform(.7,1.2)) for _ in range(n)]
    for o,_,_ in O: o.visible_shadow=False
    def an(t,ts,q=None):
        q=V(q or p)
        for i,(o,d,e) in enumerate(O):
            u=-1
            for a in ts:
                w=(t-a-i*.03)/1.1
                if 0<=w<1: u=w
            if u<0: o.location=(0,0,-99); continue
            o.location=q+V(de)*(.10+.42*(1-(1-u)**2))+d*(1+3*u); k=(.022+.075*u)*e*(1 if u<.6 else (1-u)/.4); o.scale=(k,k,k)
    return an
def _nube(n,c,a):
    if n not in lib._M: 
        import nieve; lib._M[n]=nieve._nube_m(n,c,a)
    return lib._M[n]
def papel(n,w=.62,p=None,loc=(0,0,0),rot=(0,0,0)):
    """hoja de dibujo, mira a -Y"""
    h=w*1400/1100; g=vac('Papel',loc,p); g.rotation_euler=rot; m=mat('Dib%d'%n,'#fff',.9,img=T+'dib%d.png'%n); nx,ny=16,20; v=[];uv=[]
    for j in range(ny):
        for i in range(nx): a,b=i/(nx-1),j/(ny-1); v.append(((a-.5)*w,.010*sn(a*5+b*2)+.012*(b-.5)**2,(b-.5)*h)); uv.append((a,b))
    o=malla('Hoj',v,rejilla(nx,ny,False),m,g,uv); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.004; return g
def lapiz(p=None,c='#d6281e',l=.26,r=.013):
    g=vac('Lapiz',(0,0,0),p); cil('LpC',(0,0,l/2+.03),r,l,pinta('LpP'+c,c,.4),g,nu=6,bev=.001); loft('LpM',[(0,.0015,.0015,0),(.03,r,r,0)],madera('MadE','#c08548'),g,8); cil('LpF',(0,0,l+.04),r*1.05,.02,mat('Laton','#d9a441',.3,metal=.9),g,nu=12,bev=.001); return g
def pala(p=None):
    g=vac('PalaN',(0,0,0),p); cil('PnP',(0,0,.55),.020,.92,madera('MadE','#c08548'),g,nu=12); cil('PnA',(0,0,1.02),.022,.16,pinta('PnR','#c8352c',.5),g,rot=(0,R(90),0),nu=12); m=pinta('PnR','#c8352c',.5); v=[(x*.17*(1-.10*z),.05*(x*x)-.02,z*.34) for z in(0,.33,.66,1) for x in(-1,-.5,0,.5,1)]; o=malla('PnH',v,rejilla(5,4,False),m,g,None,True,(0,0,-.22)); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.014; return g
def frasco(p,loc,n=1,r=.13,h=.30):
    g=vac('Frasco',loc,p); v=mat('VidJ','#dcefff',.03,coat=.8,alfa=.16); loft('FrV',[(0,r*.9,r*.9,0),(.015,r,r,0),(h*.74,r,r,0),(h*.86,r*.80,r*.80,0),(h,r*.80,r*.80,0)],v,g,34,tapa=False); cil('FrB',(0,0,.012),r*.92,.02,v,g); toro('FrA',(0,0,h),r*.80,.012,mat('VidA2','#e8f4ff',.05,coat=.8,alfa=.5),g,nu=34,nv=8); cil('FrE',(0,0,h*.42),r*1.012,h*.30,pinta('EtiJ','#fff6e0',.9),g,nu=34,bev=.001,tapa=False) if False else None
    M=[]
    for i in range(n): m=moneda(g,.075); m.location=(.012*(i%2*2-1),0,.050+.031*i); m.rotation_euler=(R(90),0,R(20*i)); M.append(m)
    return g
def baston(p=None):
    g=vac('Baston',(0,0,0),p); m=madera('MadB','#7a4a2c'); tubo('BaP',[(0,0,.0),(0,0,.45),(0,0,.72),(0,-.05,.80),(0,-.13,.80),(0,-.17,.73)],[.018,.018,.018,.018,.018,.016],m,g,nr=26,nu=10); g.scale=(1,1,.78); return g
def sillon(x,y,rz=0,z=0):
    """sillón bajito de madera con cojín; ella se sienta a la orilla"""
    g=vac('Sillon',(x,y,z)); g.rotation_euler[2]=R(rz); m=madera('MadS','#9a6238'); c=pinta('CojS','#c8443a',.95,.08,8,.5); W=.52
    [bl('SiP',(a*W,-.12 if b<0 else .46,.10 if b<0 else .42),(.07,.07,.20 if b<0 else .86),m,g,.015) for a in(-1,1) for b in(-1,1)]; bl('SiA',(0,.17,.13),(1.04,.56,.06),m,g,.015); bl('SiC',(0,.16,.185),(.94,.54,.06),c,g,.028)
    [bl('SiR',(0,.47,z_),(1.04,.045,.10),m,g,.015) for z_ in(.42,.60,.78)]; return g
def sentada(g,x,y,rz=0,z=0,za=.215):
    """abuela en el sillón: falda apoyada en el cojín, pies al frente"""
    pon(g,x,y,rz,z); zc=za/g.alto+.245; g.cad.location[2]=zc
    for s in(-1,1):
        g.pie(s,(s*.13,-.35,0)); T_=[q for q in g.pi if q[0]==s][0][1]; T_.pon([(s*.13,-.17,zc-.06),(s*.13,-.29,zc-.14),(s*.13,-.345,.22),(s*.13,-.35,.13)],[.085,.090,.088,.085])
def soga(a,b,m='#c9a46a',r=.02): return tubo('Sog',[a,b],r,mat('Soga'+m,m,.9),nr=5,nu=7)
def calcetin(p=None,c='#c8443a',c2='#fff3dc'):
    g=vac('Calc',(0,0,0),p); m=mat('CalR','#fff',.95,img=T+'rayas.png',esc=(1,2.2),bump=.6,bumpe=60); tubo('ClT',[(0,0,0),(0,0,-.15),(.01,0,-.27),(.07,0,-.345),(.17,0,-.355)],[.060,.058,.062,.066,.048],m,g,nr=30,nu=18); toro('ClB',(0,0,.0),.058,.016,pinta('CalB',c,.95),g,nu=26,nv=9); esfera('ClP',(.175,0,-.355),(.056,.056,.052),pinta('CalB',c,.95),g,nu=18,nv=12); return g
def nevada(n=90,c=(0,-1.5,3),L=(9,9,6.5),sem=3,evita=None):
    """copos suaves; no caen dentro del círculo de sol"""
    r=random.Random(sem); m=mat('Copo','#ffffff',.8,em=.45); G=[(esfera('Copo',(0,0,-99),r.uniform(.010,.026),m,nu=7,nv=5),[r.random() for _ in range(3)],r.uniform(.7,1.2)) for _ in range(n)]; c=V(c)
    for o,_,_ in G: o.visible_shadow=False
    def an(t):
        cm=lib.S.camera.location if lib.S.camera else V((0,-9,9))
        for o,p,k in G:
            q=c+V([((p[i]+(.03,.0,-.105)[i]*k*t)%1-.5)*L[i]+(.12*sn(t*1.6+p[0]*9) if i<2 else 0) for i in range(3)]); o.location=q if (q-cm).length>1.3 else (0,0,-99)
    return an
def bota(t,t0,d=.28,a=.12):
    """aparición con rebote: escala"""
    if t<t0: return .001
    u=(t-t0)/d; return 1+a*math.exp(-4*u)*sn(9*u)-math.exp(-9*u)
