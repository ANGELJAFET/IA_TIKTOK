from real import *; import lib, bmesh
try: from PIL import Image
except ImportError: Image=None
import lugares as LG
def ruido2(n,m,beta,sem,lo=0.):
    r=np.random.default_rng(sem); f=np.fft.rfft2(r.normal(size=(n,m))); a=np.fft.fftfreq(n)[:,None]*n; b=np.fft.rfftfreq(m)[None,:]*m*(n/m if 0 else 1); k=np.hypot(a,b); k[0,0]=1; g=k**(-beta/2)*(k>lo); q=np.fft.irfft2(f*g,(n,m)); return (q-q.mean())/q.std()
def piedra(n,claro='#b3a283',osc='#7f735c',negro=.75,musgo=.5,talla=0.,rel_=1.):
    g=G(n); P=g.P; ob=g.nd('ShaderNodeObjectInfo').outputs['Random']; ge=g.nd('ShaderNodeNewGeometry'); a=g.ru(P,1.7,6,.62); col=g.mz(g.rg(a,.30,.70),osc,claro); col=g.mz(g.rg(ob,0,1,0,.55),col,'#8d8a80'); col=g.mz(g.rg(g.ma('FRACT',g.ma('MULTIPLY',ob,7.3)),.55,1,0,.45),col,'#c0a67c')
    f=g.ru(P,38,7,.7); col=g.mz(g.rg(f,.42,.75,0,.5),col,'#5a5143'); po=g.vo(P,70); col=g.mz(g.rg(po,.22,.08,0,.5),col,'#4d4538')
    li=g.ma('MULTIPLY',g.rg(g.ru(P,2.6,9,.68,.4),.50,.62),negro); col=g.mz(li,col,'#2c2a25'); lc=g.ma('MULTIPLY',g.rg(g.ru(P,14,5,.6),.60,.66),g.rg(g.ru(P,.9,3),.45,.62)); col=g.mz(g.ma('MULTIPLY',lc,.75),col,'#c9c8b4')
    arr=g.rg(g.eje(ge.outputs['Normal'],2),.25,.95); mu=g.ma('MULTIPLY',g.ma('MULTIPLY',g.rg(g.ru(P,1.3,8,.66),.42,.60),g.ma('ADD',g.ma('MULTIPLY',arr,.75),.25)),musgo); col=g.mz(mu,col,g.mz(f,'#3f4a22','#77803c'))
    pt=ge.outputs['Pointiness']; col=g.mz(g.rg(pt,.50,.40,0,.85),col,'#2a241b'); col=g.mz(g.rg(pt,.52,.62,0,.35),col,'#d3c6a8')
    h=g.ma('ADD',g.ma('MULTIPLY',f,.6),g.ma('ADD',g.ma('MULTIPLY',g.ru(P,9,7,.65),1.6),g.ma('MULTIPLY',g.rg(po,.25,.05),-.35)))
    if talla:
        w=g.nd('ShaderNodeTexVoronoi',{'Vector':g.nd('ShaderNodeVectorMath',{0:P,1:g.esc(g.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':5,'Detail':2}).outputs[1],(.16,.16,.16))},operation='ADD').outputs[0],'Scale':6.5}); an=g.ma('SINE',g.ma('MULTIPLY',w.outputs[0],34.)); h=g.ma('ADD',h,g.ma('MULTIPLY',g.rg(an,-.4,.5),talla)); col=g.mz(g.rg(an,-.2,-.8,0,.35),col,'#4a4030')
    return g.fin(col,.93,g.bu(h,.75*rel_,.022))
def sillares(n,m,k,glifo=None,cu=16,ru=.035,exp_=9):  # k piedras distintas, talladas o lisas
    L=[]; H=None
    if glifo: im=Image.open(glifo).convert('L'); H=np.asarray(im,float)/255
    r=np.random.default_rng(len(n)*7+k)
    for i in range(k):
        b=bmesh.new(); bmesh.ops.create_cube(b,size=1); bmesh.ops.subdivide_edges(b,edges=b.edges[:],cuts=cu,use_grid_fill=True); me=D.meshes.new(n+str(i)); b.to_mesh(me); b.free(); v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); fr=(v[:,1]<-.499)
        q=np.abs(v)*2; s=(q**exp_).sum(1)**(1/exp_); w=v/np.maximum(s,.001)[:,None]*1.0; o=r.uniform(0,50,3)
        if H is not None:
            hh,ww=H.shape; c=hh/4; x0=r.integers(0,int(ww/c*1))*c; y0=r.integers(0,4)*c; xi=((x0+(v[:,0]+.5)*c*.98)%ww).astype(int); yi=np.clip(y0+(.5-v[:,2])*c*.98,0,hh-1).astype(int); e=np.clip((.5-np.abs(v[:,0]))*7,0,1)*np.clip((.5-np.abs(v[:,2]))*7,0,1); w[:,1]-=fr*e*(H[yi,xi]-.5)*.30*r.uniform(.6,1.)
        d=np.array([[MN.fractal(V(p*2.2+o),1.,2.,4),MN.fractal(V(p*2.2+o+9),1.,2.,4),MN.fractal(V(p*2.2+o+21),1.,2.,4)] for p in v]); w+=d*ru
        if r.random()<.45:  # esquina quebrada
            c=np.array([r.choice((-.5,.5)),-.5,r.choice((-.5,.5))]); t=np.linalg.norm(w-c,axis=1); w+=(np.clip(.34-t,0,1)[:,None])*(-c)*1.1
        me.vertices.foreach_set('co',w.ravel()); me.materials.append(m.m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.update(); L.append(me)
    return L
def pone(me,loc,dim,rot=(0,0,0)): o=D.objects.new('s',me); lib.S.collection.objects.link(o); o.location=loc; o.scale=dim; o.rotation_euler=rot; return o
def hierba(n,sem,lado=1.,nb=2600,alto=(.025,.07),m=None):
    r=np.random.default_rng(sem); p=r.uniform(-lado/2,lado/2,(nb,2)); h=r.uniform(*alto,nb)*(.6+.8*r.random(nb)); a=r.uniform(0,tau,nb); inc=r.uniform(.1,.9,nb)*h; w=.0022+.0018*r.random(nb); c,s=np.cos(a),np.sin(a); b=np.stack([p[:,0],p[:,1],np.zeros(nb)-.004],1); la=np.stack([-s,c,0*c],1)*w[:,None]; d=np.stack([c,s,0*c],1)
    v=np.stack([b-la,b+la,b+la*.8+d*(inc*.35)[:,None]+np.stack([0*h,0*h,h*.6],1),b-la*.8+d*(inc*.35)[:,None]+np.stack([0*h,0*h,h*.6],1),b+d*inc[:,None]+np.stack([0*h,0*h,h],1)],1).reshape(-1,3)
    i=np.arange(nb)*5; F=[(x,x+1,x+2,x+3) for x in i]+[(x+3,x+2,x+4) for x in i]; u=np.stack([r.random(nb),np.zeros(nb)],1).repeat(5,0); u[:,1]=np.tile([.0,.0,.6,.6,1.],nb); o=malla(n,v,F,m.m,None,u,False); o.hide_render=True; return o.data
def hierba_mat(n,a,b,c):
    g=G(n); uv=g.nd('ShaderNodeUVMap').outputs[0]; r=g.eje(uv,0); z=g.eje(uv,1); col=g.mz(g.rg(r,0,.8),a,b); col=g.mz(g.rg(r,.72,.95,0,.9),col,c); col=g.mz(g.rg(g.ru(g.P,.55,4),.42,.66,0,.75),col,c); col=g.mz(g.rg(z,0,.55,.7,0),col,'#1a1c0c'); g.fin(col,.55); tr=g.nd('ShaderNodeBsdfTranslucent',{0:col}); m=g.nd('ShaderNodeMixShader',{0:.35,1:g.b.outputs[0],2:tr.outputs[0]}); g.t.links.new(m.outputs[0],g.o.inputs[0]); return g
def hoja_seca(zona,n,sem=3):
    g=random.Random(sem); hs=[simple('SecaL%d'%i,a,b,30,.8).m for i,(a,b) in enumerate((('#7b5327','#a3763a'),('#5e4a26','#83703a'),('#8a6a34','#b08a4a')))]
    for i in range(n):
        x,y,z=zona(g); r=g.uniform(.025,.055); k=9; v=[(0,0,.004)]+[(r*cs(a),r*.45*sn(a)*(1-.35*cs(a)),.004+.018*abs(sn(a))+.01*g.random()) for a in np.linspace(0,tau,k,False)]; malla('Hoja',v,[(0,1+j,1+(j+1)%k) for j in range(k)],g.choice(hs),None,None,True,(x,y,z),(g.uniform(-.4,.4),g.uniform(-.4,.4),g.uniform(0,6.28)))
# ================= COPÁN
def copan_real(rap=False):
    g=random.Random(2); pg=piedra('PiGrada','#b8a47c','#857555',.45,.45); ps=piedra('PiMuro','#aaa391','#77705f',.95,.55); pe=piedra('PiEstela','#b9b088','#8b8562',.25,.45,.30,.7)
    Gl=sillares('Gl',pg,16,'tex/glifos_h.png',22); Li=sillares('Li',ps,10,None,14,.05); Lg=sillares('Lg',pg,8,None,14,.05)
    Y0,N,h,d,W,x0=8.8,33,.262,.305,7.0,-.10
    for i in range(N):
        x=x0-W/2; y=Y0+i*d; z=i*h
        while x<x0+W/2-.06:
            w=min(g.uniform(.34,.66),x0+W/2-x); w=x0+W/2-x if x0+W/2-x-w<.2 else w
            if not(i>5 and g.random()<.008): pone(g.choice(Gl if g.random()<.93 else Lg),(x+w/2,y+.24+g.uniform(-.018,.018),z+h/2+g.uniform(-.006,.006)),(w*1.01,.50,h*g.uniform(.95,1.02)),(g.uniform(-.02,.02),g.uniform(-.015,.015),g.uniform(-.02,.02)))
            x+=w
    for s in(-1,1):   # alfardas
        for i in range(0,N+1):
            cx=x0+s*(W/2+.42); pone(g.choice(Lg),(cx,Y0-.10+i*d+.3,i*h+.30),(.86,.72,h*1.12),(math.atan2(h,d)-R(40)+g.uniform(-.03,.03),0,g.uniform(-.03,.03)))
        for i in range(5):  # remates tallados en la alfarda
            q=(i+.5)/5; o=pone(g.choice(Gl),(x0+s*(W/2+.42),Y0+N*d*q-.02,N*h*q+.80),(.62,.55,.58),(g.uniform(-.1,.1),0,g.uniform(-.1,.1)))
        # terrazas de sillares a los lados
        hb,db=.40,.46; xa=x0+s*(W/2+.90)
        for i in range(20):
            x=0; y=Y0+.5+i*db; z=i*hb
            while x<12.5:
                w=g.uniform(.42,1.0)
                if g.random()>.035+.004*i: pone(g.choice(Li),(xa+s*(x+w/2),y+.3+g.uniform(-.05,.05),z+hb/2+g.uniform(-.015,.015)),(w*1.0,.72,hb*g.uniform(.9,1.03)),(g.uniform(-.03,.03),g.uniform(-.03,.03),g.uniform(-.05,.05)))
                x+=w
    re=simple('Relleno','#4a4030','#6a5b42',3.,1.,None,1.,.04); caja('Rell',(0,0,0),(1,1,1),re.m,None,0).hide_render=True
    for a,b,e in(((x0-W/2,x0+W/2),d,h),((x0-W/2-1,x0-W/2+.1),d,h),((x0+W/2-.1,x0+W/2+1),d,h),((x0-W/2-13.5,x0-W/2-.8),.46,.40),((x0+W/2+.8,x0+W/2+13.5),.46,.40)):
        n_=N if e==h else 20; malla('Rl',[(a[0],Y0+.30,-.1),(a[1],Y0+.30,-.1),(a[1],Y0+.30+n_*b,n_*e-.10),(a[0],Y0+.30+n_*b,n_*e-.10)],[(0,1,2,3)],re.m)
    # figura sentada en el eje de la escalinata y Estela M
    for q in(9,20): 
        y=Y0+q*d-.05; z=q*h; p=vac('Fig',(x0,y,z)); m=pe.m; L=[esfera('a',(0,0,.45),(.36,.30,.42),m,p),esfera('b',(0,-.10,1.0),(.23,.22,.27),m,p),caja('c',(0,-.02,1.36),(.62,.36,.26),m,p,0),caja('c2',(0,-.0,1.60),(.44,.32,.22),m,p,0),esfera('n',(0,-.31,.98),(.05,.06,.08),m,p),tubo('br',[(-.40,-.05,.75),(-.36,-.30,.45),(0,-.36,.50),(.36,-.30,.45),(.40,-.05,.75)],.11,m,p),esfera('p1',(-.26,-.28,.12),(.24,.26,.16),m,p),esfera('p2',(.26,-.28,.12),(.24,.26,.16),m,p),toro('t1',(-.33,-.05,1.02),.10,.05,m,p,(R(90),0,0),20,8),toro('t2',(.33,-.05,1.02),.10,.05,m,p,(R(90),0,0),20,8)]; LG.desgasta(LG.une(L,'FigM',m,p,.022,2),.09,.10)
    lib._M['PieE']=pe.m; lib._M['PieB']=pg.m; LG.estela(2.25,5.9,.12,1.15,-10)
    # suelo y zacate
    su=simple('SueloC','#4c4a22','#7d7138',1.3,1.,None,.8,.03); malla('Suelo',[(-70,-14,-.006),(70,-14,-.006),(70,90,-.006),(-70,90,-.006)],[(0,1,2,3)],su.m)
    hm=hierba_mat('ZacM','#648a28','#8fae3c','#b9ae5c'); Hs=[hierba('Zac%d'%i,i+1,1.06,900 if rap else 5200,(.022,.052),hm) for i in range(4)]; Ht=[hierba('ZacA%d'%i,i+9,.30,220,(.08,.22),hm) for i in range(3)]
    for j in range(-4,11):
        for i in range(-5,6):
            if abs(i)<=1.5+(j+5)*.42: pone(Hs[g.randrange(4)],(i+g.uniform(-.03,.03),j+.2,0),(1,1,g.uniform(.8,1.25)),(0,0,g.randrange(4)*R(90)))
    for k in range(230): x=g.uniform(-9,9); pone(Ht[g.randrange(3)],(x,Y0+.02+g.uniform(-.18,.05),0),(1,1,g.uniform(.6,1.2)),(0,0,g.uniform(0,6)))
    for k in range(170): s=g.choice((-1,1)); i=g.randrange(1,20); pone(Ht[g.randrange(3)],(x0+s*(W/2+1+g.uniform(0,11)),Y0+.45+i*.46,i*.40-.01),(.8,.8,g.uniform(.5,1.5)),(0,0,g.uniform(0,6)))
    for k in range(26): i=g.randrange(2,N); pone(Ht[g.randrange(3)],(x0+g.uniform(-W/2,W/2),Y0+.08+i*d,i*h),(.45,.45,g.uniform(.3,.8)),(0,0,g.uniform(0,6)))
    hoja_seca(lambda q:(q.uniform(-2.2,2.6),q.uniform(-3,8),.03),60)
    # árboles
    nf=.3 if rap else 1; tr=simple('TroncoC','#6a5f52','#8f8574',5.,.95,None,.8,.03); h1=hojas('HojaC1','#3a5c20','#648a34','#8aa040',1000); h2=hojas('HojaC2','#44682a','#739638','#9aac48',1000); T=[arbol_malla('Ca',21,13,h1,tr,.17,int(42000*nf),1.0,.34),arbol_malla('Cb',22,15,h2,tr,.18,int(46000*nf),1.25,.36),arbol_malla('Cc',23,12,h1,tr,.16,int(40000*nf),1.1,.30)]
    for x,y,e,z in((-7.5,22,1.0,3),(-3,25,1.05,4),(2.2,24,.95,4),(7,23,1.1,3),(11,27,1.2,3),(-12,26,1.2,3),(-.5,33,1.25,4),(5,34,1.2,4),(-7,35,1.3,4)): clon(T[g.randrange(3)],(x,y,z),e,g.uniform(0,6.28))
    for i in range(30): clon(T[g.randrange(3)],(g.uniform(-45,45),g.uniform(42,80),2),g.uniform(.9,1.4),g.uniform(0,6.28))
    for s in(-1,1): clon(T[1],(s*13.5,13,0),1.1,1.+s)
    # lona que protege la escalinata
    g2=G('LonaR'); c=g2.mz(g2.rg(g2.ru(g2.P,.7,6),.35,.7),'#a89a7c','#d2c6a8'); c=g2.mz(g2.rg(g2.ru(g2.esc(g2.P,(1,.3,1)),3,6),.55,.72,0,.5),c,'#6b5c40'); g2.fin(c,.8,g2.bu(g2.ru(g2.P,6,4),.3,.02)); t_=g2.nd('ShaderNodeBsdfTranslucent',{0:'#cbb890'}); mx=g2.nd('ShaderNodeMixShader',{0:.4,1:g2.b.outputs[0],2:t_.outputs[0]}); g2.t.links.new(mx.outputs[0],g2.o.inputs[0])
    nu,nv=90,30; ya,yb=13.4,19.6; f=lambda u,q:(x0-8.2+16.4*u,ya+(yb-ya)*q,9.9+3.0*q-.42*abs(sn(u*math.pi*4))**.8*1.0+.10*sn(u*31+q*5)*.4-.25*sn(math.pi*q))
    malla('Lona',[f(i/(nu-1),j/(nv-1)) for j in range(nv) for i in range(nu)],rejilla(nu,nv,False),g2.m).visible_shadow=False; al=simple('Tubos','#8b8f8e','#6e7271',4,.45); 
    for k in range(5): u=k/4; tubo('Cab',[tuple(V(f(u,q))+V((0,0,.05))) for q in np.linspace(0,1,8)],.045,al.m,nr=30,nu=8)
    for s in(-1,1): tubo('Poste',[(x0+s*8.2,ya,0),(x0+s*8.2,ya,10.0)],.075,al.m,nr=2,nu=12); tubo('Poste',[(x0+s*8.2,18.5,4),(x0+s*8.2,18.5,12.3)],.075,al.m,nr=2,nu=12)

# ================= CEDEÑO
def orilla(y): return -1.55-.10*np.maximum(0,y-3)+.32*np.sin(y*.42+.6)+.14*np.sin(y*1.13)-.0045*np.maximum(0,y-20)**1.5
def cedeno_real(rap=False):
    lib.PALMAS=[]
    g=random.Random(4); r=np.random.default_rng(4)
    # arena con pisadas, lomitas y zona mojada
    def arena_malla(x0,x1,y0,y1,p,huellas,rf):
        xs=np.arange(x0,x1,p); ys=np.arange(y0,y1,p); X,Y=np.meshgrid(xs,ys); n,m=X.shape; f1=ruido2(n,m,2.6,1,2); f2=ruido2(n,m,1.3,2,8); dq=X-orilla(Y); sec=np.clip((dq-1.0)/.9,0,1); Z=-.02+np.clip(dq,-3,0)*.10+np.clip(dq,0,3)*.055+np.clip(dq-3,0,60)*.02
        Z+=sec*(f1*.012+f2*.0045)+(1-sec)*f1*.0025
        for i in range(huellas):
            if i%2==0: cx,cy,an=r.uniform(x0,x1),r.uniform(y0,y1),r.uniform(-.5,.5)+(math.pi if r.random()<.5 else 0)
            else: cx,cy=cx+.16*cs(an)+.34*sn(an)*-1,cy+.16*sn(an)+.34*cs(an)
            if cx-orilla(cy)<.35: continue
            a=(X-cx)*cs(an)+(Y-cy)*sn(an); b=-(X-cx)*sn(an)+(Y-cy)*cs(an); e=np.sqrt((a/(.040+.010*np.clip(b*8,-1,1)))**2+(b/.110)**2); Z+=-.020*np.clip(1.25-e,0,1)**.6*(e<1.25)+.010*np.exp(-((e-1.35)/.22)**2)
        moj=np.clip((dq-.25)/1.05,0,1); uv=np.stack([moj.ravel(),np.clip(dq.ravel()/20,0,1)],1); return malla('Arena',np.stack([X,Y,Z],2).reshape(-1,3),rejilla(m,n,False),ar.m,None,uv)
    ar=G('ArenaR'); P=ar.P; uv=ar.nd('ShaderNodeUVMap').outputs[0]; mo=ar.eje(uv,0); mo=ar.rg(ar.ma('ADD',mo,ar.rg(ar.ru(P,1.6,6),.3,.7,-.16,.16)),.12,.80); a=ar.ru(P,.9,6,.6); col=ar.mz(ar.rg(a,.3,.7),'#6f5b49','#8f7860'); gr=ar.nd('ShaderNodeTexVoronoi',{'Vector':P,'Scale':420}); q=ar.eje(gr.outputs['Color'],0); col=ar.mz(ar.rg(q,.0,1,0,.55),col,'#b9a183'); col=ar.mz(ar.rg(q,.82,.95,0,.75),col,'#2a221d'); col=ar.mz(ar.rg(ar.ru(P,6,7,.7),.52,.72,0,.45),col,'#4a3c32'); col=ar.mz(mo,'#3a2d25',col)
    ar.fin(col,ar.rg(mo,0,.8,.10,.95),ar.bu(ar.ma('ADD',ar.ru(P,130,5,.7),ar.ma('MULTIPLY',ar.ru(P,24,4),.8)),ar.rg(mo,0,1,.06,.55),.006),Specular_IOR_Level=.5); ar.bruma(2500,'#e3b190')
    p=.05 if rap else .022
    arena_malla(-4.2,5.2,-4.3,9.0,p,90,1); arena_malla(-8.5,30,8.9,60,.16,0,1)
    xs=np.linspace(-90,140,120); ys=np.linspace(59,420,60); far=np.array([(x,y,-.02+min(max(x-orilla(y),-3),0)*.1+min(max(x-orilla(y),0),3)*.055+min(max(x-orilla(y)-3,0),60)*.02-.03) for y in ys for x in xs]); malla('ArenaL',far,rejilla(120,60,False),ar.m,None,np.array([(min(1,max(0,(x-orilla(y)-.25)/1.05)),0) for y in ys for x in xs]))
    # mar: distancia a la orilla en UV para espuma y transparencia
    yy=np.concatenate([np.arange(-6,14,.05 if not rap else .1),14*np.exp(np.linspace(0,math.log(60),260))[1:]]); dd=np.concatenate([np.arange(0,5,.05 if not rap else .1),5*np.exp(np.linspace(0,math.log(260),170))[1:]]); DD,YY=np.meshgrid(dd,yy); XX=orilla(YY)+.42+.10*np.sin(YY*2.3)+.05*np.sin(YY*6.1)-DD
    am=np.clip((DD-.3)/3,0,1)*np.clip(1.5-DD/300,.25,1)
    def olas(t):
        vaiven=.24*np.sin(t*1.05+YY*.22)*np.exp(-DD/3.5); fase=DD*2.0+.7*np.sin(YY*.35)+.3*np.sin(YY*1.1)+2.1*t; cre=np.maximum(0,np.sin(fase))**4; ZZ=-.012+.055*vaiven*np.clip(1-DD/2.5,0,1)+am*(.060*cre+.018*np.sin(DD*5.2+YY*1.7+3.1*t)+.014*np.sin(YY*4.1-DD*2.7-2.6*t)); return np.stack([XX+vaiven,YY,ZZ],2).reshape(-1,3),np.stack([DD.ravel(),cre.ravel()*am.ravel()],1)
    v0,uv0=olas(0); ma=G('MarR').mueve(); mar=malla('Mar',v0,rejilla(len(dd),len(yy),False),ma.m,None,uv0); vi_=np.empty(len(mar.data.loops),int); mar.data.loops.foreach_get('vertex_index',vi_)
    def mueve_mar(t):
        v,u=olas(t); mar.data.vertices.foreach_set('co',v.ravel()); mar.data.uv_layers[0].data.foreach_set('uv',u[vi_].ravel()); mar.data.update()
    lib.MAR=mueve_mar
    P=ma.P; uv=ma.nd('ShaderNodeUVMap').outputs[0]; d_=ma.eje(uv,0); cr=ma.eje(uv,1); col=ma.mz(ma.rg(d_,.2,7.),'#6b5747','#3f5a62'); col=ma.mz(ma.rg(d_,12,70),col,'#2f5266'); h=ma.ma('ADD',ma.ru(ma.esc(P,(2.6,1.3,1)),1,7,.6,.5),ma.ma('MULTIPLY',ma.ru(ma.esc(P,(.5,.22,1)),1,4),2.2))
    v2=ma.nd('ShaderNodeVectorMath',{0:P,1:ma.esc(ma.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':2.5,'Detail':5}).outputs[1],(.5,.5,0))},operation='ADD').outputs[0]; red=ma.rg(ma.vo(v2,5.5,'DISTANCE_TO_EDGE'),.075,.015); red=ma.ma('MAXIMUM',red,ma.rg(ma.vo(v2,13,'DISTANCE_TO_EDGE'),.06,.01,0,.7)); orl=ma.rg(d_,.10,.0); man=ma.rg(ma.ru(P,1.3,6,.62),.42,.60); esp=ma.ma('MULTIPLY',red,ma.ma('MULTIPLY',ma.rg(d_,2.6,.2),man)); esp=ma.ma('MAXIMUM',esp,ma.ma('MULTIPLY',ma.rg(cr,.45,.95),ma.rg(ma.ru(P,3.5,8,.7),.45,.58))); esp=ma.ma('MAXIMUM',esp,ma.ma('MULTIPLY',orl,.9)); esp=ma.ma('MULTIPLY',esp,ma.rg(d_,120,20))
    ma.fin(ma.mz(esp,col,'#f4e8dc'),ma.rg(esp,0,1,.045,.7),ma.bu(ma.ma('ADD',h,ma.ma('MULTIPLY',esp,.35)),.42,.10),Specular_IOR_Level=.6); al=ma.ma('MAXIMUM',ma.rg(d_,.0,1.5,.18,1),esp); tr=ma.nd('ShaderNodeBsdfTransparent'); mx=ma.nd('ShaderNodeMixShader',{0:al,1:tr.outputs[0],2:ma.b.outputs[0]}); ma.t.links.new(mx.outputs[0],ma.o.inputs[0]); ma.bruma(5200,'#e8a985')
    # ramadas de palma, casas en pilotes, palmeras
    def madera(n,a,b,k=(1,1,1)):
        w=G(n); q=w.P; v=w.ru(w.esc(q,(14*k[0],14*k[1],1.2*k[2])),1,6,.65); c=w.mz(w.rg(v,.3,.7),a,b); c=w.mz(w.rg(w.ru(q,2.2,5),.5,.75,0,.6),c,'#4a4038'); return w.fin(c,.88,w.bu(v,.6,.01))
    pal=madera('PaloR','#6b5744','#9a866c'); tab=madera('TablaR','#5b4938','#8c755b',(.2,.2,12)); am_=madera('AmariR','#b98a1e','#d9ab35'); zi=G('ZincR'); qz=zi.P; c=zi.mz(zi.rg(zi.ru(qz,.9,6),.4,.62),'#a7aaa6','#7d6450'); c=zi.mz(zi.rg(zi.ru(zi.esc(qz,(5,1,1)),1,6),.55,.7,0,.8),c,'#6e4128'); zi.fin(c,.5,None,.35)
    paj=G('PajaR'); c=paj.mz(paj.rg(paj.nd('ShaderNodeUVMap').outputs[0] if 0 else paj.ru(paj.P,9,5),.3,.7),'#6d5334','#b3905c'); c=paj.mz(paj.rg(paj.ru(paj.P,1.2,4),.45,.7,0,.6),c,'#4c3c2a'); paj.fin(c,.9)
    def ramada(x,y,w,l,h,rz=0,sem=0):
        q=random.Random(sem); p=vac('Ram',(x,y,.10+.02*max(0,x-1.5))); p.rotation_euler=(0,0,rz); n=max(2,int(l/1.7)); L=Lote()
        for i in range(n+1):
            for j in range(3):
                a=V((-w/2+w*j/2+q.uniform(-.08,.08),-l/2+l*i/n+q.uniform(-.1,.1),-.4)); b=a+V((q.uniform(-.10,.10),q.uniform(-.10,.10),h+.4+q.uniform(-.05,.12))); m=(a+b)/2+V((q.uniform(-.05,.05),q.uniform(-.05,.05),0)); R0=q.uniform(.034,.055); L.barra(a,m,R0*1.1,8,R0); L.barra(m,b,R0,8,R0*.85)
        for j in range(3): L.barra((-w/2+w*j/2,-l/2-.4,h),(-w/2+w*j/2+.05,l/2+.4,h+.05),.042,8)
        for i in range(int(l/.55)+1): L.barra((-w/2-.35,-l/2+i*.55,h+.08),(w/2+.35,-l/2+i*.55+q.uniform(-.1,.1),h+.10),.024,6)
        o=L.sale('Palos',pal.m); o.parent=p; v=[];F=[]
        for i in range(int((500 if rap else 1500)*w*l/8)):   # hojas de palma secas tiradas sobre el techo
            c=V((q.uniform(-w/2-.45,w/2+.45),q.uniform(-l/2-.5,l/2+.5),h+.12+q.uniform(0,.16))); a=q.choice((0,math.pi))+q.gauss(0,.45); e=V((cs(a),sn(a),0)); s=V((-e.y,e.x,0)); L_=q.uniform(.35,.85); wd=q.uniform(.006,.016); fu=max(0,abs(c.x)+abs(e.x)*L_/2-w/2-.30)+max(0,abs(c.y)-l/2-.25); k=len(v); f=c+e*L_; f.z-=.05+.55*max(0,(abs(f.x)-w/2-.15))+.5*max(0,(abs(f.y)-l/2-.15)); m=(c+f)/2+V((0,0,.05)); v+=[tuple(c-s*wd),tuple(c+s*wd),tuple(m+s*wd),tuple(m-s*wd),tuple(f)]; F+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
        malla('Paja',v,F,paj.m,p,None,False); return p
    ramada(3.1,9.2,2.9,3.6,2.3,.10,1); ramada(3.7,15.6,3.4,5.0,2.3,.12,2); ramada(3.6,33,4.4,7,2.3,.12,3); ramada(2.4,46,5,8,2.3,.10,4)
    def casa(x,y,w,l,h0,col_b,sem):
        q=random.Random(sem); p=vac('Casa',(x,y,0)); L=Lote(); T_=Lote(); B=Lote(); z0=h0
        for i in range(6):
            for j in range(4): a=(-w/2+w*j/3,-l/2+l*i/5,-.4); L.barra(a,(a[0]+q.uniform(-.08,.08),a[1],z0),.075,9,.065)
        for i in range(int(l/.16)): T_.caja((0,-l/2+i*.16,z0+.03),(w+.2,.15,.045))
        for i in range(int(l*.6/.17)): T_.caja((-w/2+1.5,l/2-i*.17,z0+1.25+q.uniform(-.02,.02)),(.03,.160,2.4))
        for i in range(int((w-1.5)/.17)): T_.caja((-w/2+1.5+i*.17,l/2-l*.6,z0+1.25+q.uniform(-.02,.02)),(.160,.03,2.4))
        for i in range(int(l/.17)): B.caja((-w/2,-l/2+i*.17,z0+.52),(.03,.075,.86))
        for i in range(int(w/.17)): B.caja((-w/2+i*.17,-l/2,z0+.52),(.075,.03,.86))
        for zz in(.16,.92): B.caja((-w/2,0,z0+zz),(.05,l,.08)); B.caja((0,-l/2,z0+zz),(w,.05,.08))
        for i in range(5): B.barra((-w/2,-l/2+l*i/4,z0),(-w/2,-l/2+l*i/4,z0+2.6),.06,8)
        for o in(L.sale('Pil',pal.m),T_.sale('Tab',tab.m),B.sale('Bar',(am_ if col_b else pal).m)): o.parent=p
        nu=int((l+1.4)/.05); v=[]
        for xx,zz in((-w/2-.9,2.45),(0,3.55),(w/2+.9,2.45)): v+=[(xx,-l/2-.7+k*.05,z0+zz+.022*sn(k*.05*tau/.15)) for k in range(nu)]
        malla('Zinc',v,rejilla(nu,3,False),zi.m,p,None,False); return p
    casa(6.4,24,5.0,6.5,1.35,1,1); casa(8.6,36,5.5,8,1.2,0,2); casa(8,52,7,9,1.0,0,3)
    lib._M['TrPal']=madera('CocoTr','#6f5f4e','#a3937d',(.15,.15,10)).m
    for i,(a,b,c) in enumerate((('#3d5a1e','#6f8a2f','#a08a3c'),('#34501c','#5f7d2b','#8b8a3a'))):
        f=G('FroR%d'%i); q=f.ru(f.P,3,4); cc=f.mz(f.rg(q,.3,.7),a,b); cc=f.mz(f.rg(f.ru(f.P,1.1,3),.55,.75,0,.6),cc,c); f.fin(cc,.42); t=f.nd('ShaderNodeBsdfTranslucent',{0:f.mz(.4,cc,'#c0a030')}); m=f.nd('ShaderNodeMixShader',{0:.38,1:f.b.outputs[0],2:t.outputs[0]}); f.t.links.new(m.outputs[0],f.o.inputs[0]); lib._M['Fro%d'%i]=f.m
    for i,(x,y,h,dx,e) in enumerate(((3.2,5.6,7.2,-1.1,1.2),(5.6,12.6,8.6,-1.3,1.3),(6.4,18.5,9.4,-1.0,1.35),(7.2,23,9,-1.4,1.35),(9.5,27,10,.8,1.35),(7.5,36,9.5,-1.2,1.4),(12,40,10,.6,1.4),(8,50,10,-1,1.4),(11,58,11,-1,1.5),(3,70,10,-1.2,1.5),(8,78,11,.6,1.5),(0,96,10,-1,1.5),(5,105,11,1,1.5))): (LG.palma(x,y,.05,h,(dx,.3),i,e),lib.PALMAS.append((LG.S_obj('Frond'),V((x+dx,y+.3,.05+h)),i)))
    nf=.35 if rap else 1; tr=simple('TroncoP2','#5a4a3a','#7d6c58',6.,.95,1500); h1=hojas('HojaP1','#2f4a1a','#54722c','#6d7f35',1300); T=[arbol_malla('Pa',31,6,h1,tr,.17,int(16000*nf),1.3,.22),arbol_malla('Pb',32,7,h1,tr,.17,int(16000*nf),1.2,.25)]
    for i in range(110): y=g.uniform(16,60) if i<40 else 60+320*g.random()**1.3; x=orilla(y)+ (11 if y<60 else 6)+g.uniform(0,30 if y<60 else 90); clon(T[g.randrange(2)],(x,y,0),g.uniform(.6,1.1),g.uniform(0,6.28))
    # lancha varada, golfo y volcanes, conchas, hojas y sargazo
    for c_ in('#1f8f8a','#f6c33a','#d8442e'):
        w=G('LanR'+c_); q=w.ru(w.P,9,7,.65); k=w.mz(w.rg(w.ru(w.P,2,5),.35,.7,0,.35),c_,'#c9b79c'); k=w.mz(w.rg(q,.57,.60),k,'#6d5743'); w.fin(k,.6,w.bu(q,.3,.004)); lib._M['Lan'+c_]=w.m
    LG.lancha(-1.15,9.6,.03,-14,1.0)
    vo=simple('VolcR','#4a4238','#5d5344',.004,1.,None); vo.bruma(11000,'#d99a80')
    def volcan(x,y,w,h,sem):
        v=[]; n=110; m_=34
        for j in range(m_):
            for i in range(n): a=tau*i/n; q=j/(m_-1); rr=w*(1-q)+.02*w; hh=h*q**1.5*(1+.10*MN.fractal(V((3*cs(a)*(1-q)+sem,3*sn(a)*(1-q),sem)),1.,2.,5)); rr*=1+.12*MN.fractal(V((2*cs(a)+sem,2*sn(a),q*2)),1.,2.,4); v.append((x+rr*cs(a),y+rr*sn(a),hh-4))
        malla('Volcan',v,rejilla(n,m_),vo.m)
    volcan(-1900,9000,1500,560,1); volcan(-4300,11500,2300,640,4); volcan(900,14000,3600,520,7)
    hs=[simple('Conc%d'%i,a,b,60,.5).m for i,(a,b) in enumerate((('#e9dccb','#cbb39b'),('#c9a68c','#a98268'),('#8f8378','#5e554d')))]
    for i in range(70): x,y=g.uniform(-1.0,3.2),g.uniform(-3.2,7); esfera('Concha',(x,y,.004+max(0,x-orilla(y))*.055-.02+.012),(.012+.014*g.random(),.012,.007),g.choice(hs),None,(0,0,g.random()*180),10,7)
    hoja_seca(lambda q:(lambda x,y:(x,y,max(0,min(3,x-orilla(y)))*.055+.0))(q.uniform(-.6,3.2),q.uniform(-2.5,8)),26,5)
    PI=Lote()
    for i in range(140): y=g.uniform(-3,12); x=orilla(y)+1.35+g.gauss(0,.10)+.1*sn(y*2); a=g.uniform(0,6.28); l=g.uniform(.02,.12); z=.055*(x-orilla(y))-.005; PI.barra((x,y,z),(x+l*cs(a),y+l*sn(a),z+g.uniform(0,.01)),g.uniform(.001,.0035),5)
    PI.sale('Ramitas',simple('RamM','#3a2c20','#6b5540',20).m)

# ================= BUS
def bus_real(rap=False):
    M_=lib._M; g=random.Random(6)
    def vinil(n,a,b,c):
        w=G(n); P=w.P; col=w.mz(w.rg(w.ru(P,3,5),.3,.7),a,b); ar=w.ma('ABSOLUTE',w.ma('SUBTRACT',w.ru(P,4.2,5,.55,1.1),.5)); arr=w.rg(ar,.030,.0); col=w.mz(w.ma('MULTIPLY',arr,.22),col,c); uso=w.rg(w.ru(P,2.0,8,.7),.52,.74); col=w.mz(w.ma('MULTIPLY',uso,.32),col,c); mg=w.rg(w.ru(P,9,7,.7),.55,.75,0,.55); col=w.mz(mg,col,'#241f1c'); raj=w.ma('MULTIPLY',w.rg(w.vo(w.nd('ShaderNodeVectorMath',{0:P,1:w.esc(w.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':6}).outputs[1],(.2,.2,.2))},operation='ADD').outputs[0],5,'DISTANCE_TO_EDGE'),.016,.006),w.rg(w.ru(P,1.5,3),.60,.66)); col=w.mz(raj,col,'#c9a866')
        h=w.ma('ADD',w.ma('MULTIPLY',arr,-1.),w.ma('ADD',w.ma('MULTIPLY',w.vo(P,240),.10),w.ma('ADD',w.ma('MULTIPLY',w.ru(P,7,3),1.6),w.ma('MULTIPLY',raj,-1.)))); return w.fin(col,w.rg(uso,0,1,.36,.62),w.bu(h,.6,.010),Specular_IOR_Level=.5)
    def pintura(n,a,b,piso=0.,bajo='#5a6a52'):
        w=G(n); P=w.P; col=w.mz(w.rg(w.ru(P,1.6,6),.3,.7),a,b); col=w.mz(w.rg(w.ru(w.esc(P,(5,5,.7)),1,6),.5,.8,0,.5),col,'#7b6c50'); ch=w.ma('MULTIPLY',w.rg(w.ru(P,20,8,.66),.625,.645),w.rg(w.ru(P,1.1,3),.54,.68)); col=w.mz(ch,col,w.mz(w.ru(P,60,4),'#4a3626',bajo)); ra=w.rg(w.ru(w.esc(P,(3,3,120)),1,3),.70,.74,0,.35); col=w.mz(ra,col,'#6d6a62'); mg=w.rg(w.ma('ADD',w.eje(P,2),w.ma('MULTIPLY',w.ru(P,5,6),.35)),.55,.12,0,.75); col=w.mz(mg,col,'#4d4234'); return w.fin(col,w.rg(w.ru(P,12,6),.3,.75,.32,.6),w.bu(w.ma('ADD',w.ma('MULTIPLY',ch,-1.),w.ma('MULTIPLY',w.ru(P,2.2,3),2.)),.35,.006))
    M_['Vinil']=vinil('VinilR','#173f78','#245a9c','#7b93ae').m; M_['VinilB']=vinil('VinilBR','#cfc3a6','#e2d8bf','#9b8d72').m; M_['VinC']=simple('CosturaR','#0f2850','#1a3b6c',30,.6).m
    M_['LamB']=pintura('LaminaR','#d8cda9','#e8dfc3').m; M_['LamB2']=pintura('CostillaR','#c6b88f','#d8cba6').m; M_['LamR']=pintura('FranjaR','#a92f20','#c5402c',0,'#d8cda9').m
    t=G('TuboR'); c=t.mz(t.rg(t.ru(t.P,14,7),.66,.76),'#b9bcbc','#6b5a49'); t.fin(c,t.rg(t.ru(t.P,30,5),.3,.7,.18,.42),None,.92); M_['Tubo']=t.m
    co=G('CortinaR'); q=co.P; te=co.ma('MULTIPLY',co.ma('SINE',co.ma('MULTIPLY',co.eje(q,1),1500.)),co.ma('SINE',co.ma('MULTIPLY',co.eje(q,2),1500.))); c=co.mz(co.rg(co.ru(q,4,5),.35,.7),'#8f1622','#b9293a'); co.fin(c,.9,co.bu(te,.25,.002)); tr=co.nd('ShaderNodeBsdfTranslucent',{0:'#d8283a'}); mx=co.nd('ShaderNodeMixShader',{0:.45,1:co.b.outputs[0],2:tr.outputs[0]}); co.t.links.new(mx.outputs[0],co.o.inputs[0]); M_['Cort']=co.m; M_['Borla']=simple('BorlaR','#a8842e','#d8b152',90,.8).m
    p=G('PisoR'); q=p.P; on=p.ma('SINE',p.ma('MULTIPLY',p.eje(q,0),260.)); po=p.rg(p.ru(q,2.2,8,.68),.40,.68); c=p.mz(p.ma('MULTIPLY',po,.75),'#1c1b1b','#7d6b54'); c=p.mz(p.rg(p.ru(q,40,5,.7),.58,.7,0,.6),c,'#9a876b'); p.fin(c,p.rg(po,0,1,.45,.9),p.bu(p.ma('ADD',on,p.ma('MULTIPLY',p.ru(q,60,4),.6)),.5,.004)); M_['PisoB']=p.m
    ant=set(lib.S.collection.objects); LG.bus()
    for o in list(lib.S.collection.objects):
        if o not in ant and o.name.split('.')[0] in('Loma','Pin','TrP','Cielo'): D.objects.remove(o)
    W=1.62; R_=Lote(); al=M_['LamB']
    for y in np.arange(-1.5,6,.95):   # remaches del techo y uniones de lámina
        for a in np.linspace(.12,math.pi-.12,34):
            x=-W*.985*math.copysign(abs(cs(a))**.55,cs(a)); z=1.945+.41*sn(a)**.8; n_=V((-x*.35,0,-1)); 
            for dy in(-.055,.055): R_.domo((x*.998,y+dy,z-.002),n_,.0065,6)
    for s in(-1,1):
        for y in np.arange(-2,6,.12): R_.domo((s*(W-.03),y,.86),(-s,0,0),.007,6); R_.domo((s*(W-.0),y,.18),(-s,0,0),.007,6)
    R_.sale('Remaches',al,0,True)
    # pasamanos en el techo, vidrios con polvo, cinta en un asiento, volante de papel
    for x in(-.62,.70): 
        tubo('Pasam',[(x,y,2.10) for y in np.linspace(-2,6,6)],.016,M_['Tubo'],nr=12,nu=12); [tubo('PasS',[(x,y,2.10),(x,y,2.36)],.012,M_['Tubo'],nr=2,nu=10) for y in(-.6,1.3,3.2,5.)]
    vi=G('VidrioR'); q=vi.P; po=vi.rg(vi.ma('ADD',vi.ru(q,3,7,.65),vi.ma('MULTIPLY',vi.eje(q,2),-.10)),.32,.62,.015,.11); tp=vi.nd('ShaderNodeBsdfTransparent'); gl=vi.nd('ShaderNodeBsdfGlossy',{0:'#ffffff','Roughness':.03}); df=vi.nd('ShaderNodeBsdfDiffuse',{0:'#cbbfa6'}); m1=vi.nd('ShaderNodeMixShader',{0:.05,1:tp.outputs[0],2:gl.outputs[0]}); m2=vi.nd('ShaderNodeMixShader',{0:po,1:m1.outputs[0],2:df.outputs[0]}); vi.t.links.new(m2.outputs[0],vi.o.inputs[0])
    for s in(-1,1): o=malla('Vid',[(s*(W+.02),-2.4,.86),(s*(W+.02),6,.86),(s*(W+.02),6,1.36),(s*(W+.02),-2.4,1.36)],[(0,1,2,3)],vi.m,None,None,False); o.visible_shadow=False
    ci=simple('CintaR','#8f9496','#a9adae',12,.38,None,.25,.002).m
    for x,z,rz in((-1.02,.98,8),(-.93,1.06,-28)): pass
    c=caja('Cinta',(-.80,.283,.70),(.24,.006,.055),ci,None,.002); c.rotation_euler=(R(-7),R(24),0)
    # afuera: carretera de montaña
    su=simple('ZacateF','#4f5a24','#8a8542',.5,1.,1600,1.,.1,True); ti=simple('TierraF','#8f6f4c','#a98a62',.8,1.,1600,1.,.05,True); FU=vac('FUERA'); lib.FUERA=FU; nf=.4 if rap else 1
    v=[(x,y,-1.35-(.0 if abs(x)<4 else .30*(abs(x)-4) if x<0 else -.22*(x-4))) for y in(-30,140) for x in(-60,-20,-7,-4,4,7,20,60)]; malla('Cuneta',v,rejilla(8,2,False),su.m); malla('Hombro',[(-4.6,-30,-1.33),(4.6,-30,-1.33),(4.6,140,-1.33),(-4.6,140,-1.33)],[(0,1,2,3)],ti.m)
    tr=simple('TroncoB','#54463a','#7d6e5e',6.,.95,1500); h1=hojas('HojaB1','#2d4a1a','#4f7228','#6f8736',1300); h2=hojas('HojaB2','#36561e','#5f8230','#8a9a3c',1300); T=[arbol_malla('Ba',41,8,h1,tr,.16,int(22000*nf),1.1,.28),arbol_malla('Bb',42,9,h2,tr,.17,int(22000*nf),1.2,.30),arbol_malla('Bc',43,7,h1,tr,.15,int(20000*nf),1.3,.24)]
    al_=lambda x:-1.35-(.30*(abs(x)-4) if x<0 else -.22*(x-4))
    for i in range(130): s=g.choice((-1,-1,1)); x=s*(g.uniform(13,44) if s<0 else g.uniform(8,34)); y=g.uniform(-70,75); clon(T[g.randrange(3)],(x,y,al_(x)-.2),g.uniform(.55,1.05),g.uniform(0,6.28)).parent=FU
    for i in range(420): x=g.choice((-1,1))*g.uniform(5.2,9); y=g.uniform(-60,45); clon(T[2],(x,y,al_(x)-.25),g.uniform(.10,.20),g.uniform(0,6.28)).parent=FU
    ce=simple('CerroB','#3c5228','#6d7446',.02,1.,7000,1.,10.); cerros('CerB1',420,900,190,2.2,ce,(-200,-20),420,60,-60); cerros('CerB2',1700,2200,520,6.4,ce,(-200,160),420,60,-120)
