"""Orilla de tierra y la ola"""
from motor_r import *
def orilla(z0=.0,y0=0.,sem=1,n=170):
    """tierra firme: sube hacia la cámara (-Y); el agua empieza en y0"""
    xs=np.linspace(-26,26,n); ys=np.linspace(-14,6,120); X,Y=np.meshgrid(xs,ys); d=y0-Y+.35*np.sin(X*.7+1)+.18*np.sin(X*1.9); Z=np.where(d>0,.20*np.minimum(d,3)+.03*np.maximum(d-3,0),.22*d)+.02*np.sin(X*3.1)*np.sin(Y*2.7)
    g=Gm('Tie'); P=g.P; a=g.ru(P,1.3,8,.66); f=g.ru(P,14,6,.7); z=g.eje(P,2); c=g.mz(g.rg(a,.35,.66),'#6a5640','#a08660'); c=g.mz(g.rg(z,.16,.02),c,'#3a3026'); c=g.mz(g.ma('MULTIPLY',g.rg(z,.42,.62),g.rg(a,.40,.56)),c,'#4f6a35'); g.fin(c,g.rg(z,.02,.18,.25,.95),g.bu(g.ma('ADD',f,a),.6,.04)); malla('Tierra',np.stack([X,Y,Z],2).reshape(-1,3),rejilla(n,120,False),g.m)
    r=np.random.default_rng(sem); k=70000; x=r.uniform(-9,9,k); y=r.uniform(-9,y0-1.2,k); al=r.uniform(.05,.15,k); dd=y0-y+.35*np.sin(x*.7+1)+.18*np.sin(x*1.9); ok=(dd>2.0+r.uniform(-.4,1.2,k))&(np.sin(x*2.1+1)*np.sin(y*1.7)+r.uniform(-.7,.7,k)>.05); x,y,al,dd=x[ok],y[ok],al[ok],dd[ok]; zz=np.where(dd>0,.20*np.minimum(dd,3)+.03*np.maximum(dd-3,0),0)+.02*np.sin(x*3.1)*np.sin(y*2.7); m=len(x); an=r.uniform(0,tau,m); b=np.stack([x,y,zz-.01],1); t=np.stack([np.cos(an),np.sin(an),0*an],1)*.0075; tp=b+np.stack([r.uniform(-.4,.4,m)*al,r.uniform(-.4,.4,m)*al,al],1); gp=Gm('Pas'); rn=gp.nd('ShaderNodeNewGeometry').outputs['Random Per Island']; gp.fin(gp.mz(rn,'#3f6a2f','#8fae4e'),.75); malla('Pasto',np.stack([b-t,b+t,tp],1).reshape(-1,3),np.arange(3*m).reshape(-1,3),gp.m,None,None,False)
def suelo_z(x,y,y0=0.): d=y0-y+.35*sn(x*.7+1)+.18*sn(x*1.9); return (.20*min(d,3)+.03*max(d-3,0) if d>0 else .22*d)+.02*sn(x*3.1)*sn(y*2.7)
def ola(y=26,H=15,an=130):
    """el lago se levanta: pared de agua que se enrosca arriba"""
    nx,nt=260,70; v=[];uv=[]
    for j in range(nt):
        u=j/(nt-1)
        for i in range(nx):
            x=-an/2+an*i/(nx-1); h=H*(.80+.14*sn(x*.13+1)+.07*sn(x*.31))*(1-.35*(abs(x)/(an/2))**2); a=u*1.28*math.pi/1.28
            # perfil: base larga hacia la orilla, pared, cresta que cae
            yy=np.interp(u,[0,.25,.6,.82,.92,1.],[-9,-3.2,.6,.2,-1.6,-3.0]); zz=np.interp(u,[0,.25,.6,.82,.92,1.],[-.3,.16,.72,.97,.985,.86]); k=.35*sn(x*.9+u*3)*u+.18*sn(x*2.3+u*7)*u
            v.append((x,y+yy*(h/12)+k,zz*h+.12*sn(x*1.7+u*9))); uv.append((x,u))
    g=Gm('Ola'); at=g.nd('ShaderNodeUVMap').outputs[0]; u=g.eje(at,1); q=g.nd('ShaderNodeCombineXYZ',{0:g.ma('MULTIPLY',g.eje(at,0),1.),1:g.ma('MULTIPLY',u,5.)}).outputs[0]; n=g.ru(g.esc(q,(1.1,.38,1)),1.,9,.66,.5); n2=g.ru(g.P,2.2,8,.7)
    c=g.mz(g.rg(u,.1,.95),'#14305e','#3f7fae'); c=g.mz(g.rg(n,.42,.7,0,.55),c,'#5fa9c4'); es=g.ma('MAXIMUM',g.ma('MULTIPLY',g.rg(u,.72,.93),g.rg(n2,.34,.55)),g.ma('MULTIPLY',g.rg(n,.55,.66),g.rg(u,.1,.7,.25,.9))); g.fin(g.mz(es,c,'#e6ebfb'),g.rg(es,0,1,.10,.8),g.bu(g.ma('ADD',n,g.ma('MULTIPLY',n2,.6)),.7,.35)); g.bruma(190,'#4a4684',.6); f=np.array(uv); f[:,0]*=.30; o=malla('Ola',v,rejilla(nx,nt,False),g.m,None,f); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.5; s.offset=-1
    r=random.Random(2); L=[]; m=mat('Gota','#eef2ff',.4,em=1.1)
    for i in range(900): x=r.uniform(-24,24); esfera('Go',(x,y-3.4*(H/12)+r.gauss(-.6,1.),H*(.80+.14*sn(x*.13+1)+.07*sn(x*.31))*r.uniform(.86,1.10)),r.uniform(.02,.075),m,nu=8,nv=6)
def enojado(v,s=1): v.cejas(-.3,1.3); v.boc(-.7,.75,.075)

def monte(noche=False):
    """lomas detrás de la orilla, para que el horizonte no quede vacío"""
    r=random.Random(6); c=['#46643a','#53733f','#3d5a3c'] 
    for i in range(13): x=-48+8*i+r.uniform(-2,2); esfera('Loma',(x,-46-r.uniform(0,16),-2.5),(r.uniform(9,14),7,r.uniform(5.,8.5)),mat('LomM%d'%(i%3),c[i%3],1.,bump=.9,bumpe=1.2,ruido=.35),nu=40,nv=20)
    malla('Llano',[(-90,-13.5,.72),(90,-13.5,.72),(90,-60,.5),(-90,-60,.5)],[(0,1,2,3)],mat('LlaM','#5d6b3c',1.,ruido=.3))
