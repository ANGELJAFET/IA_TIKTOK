"""Mar de nubes, cerro con la ciudad y mirador: el mundo de Si mientes, flotas."""
from antigua import *
import antigua as A
def _bola(n,sem,sub=5,am=.22):
    import bmesh
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); s=V((sem*3.1,sem*1.7,sem))
    for v in bm.verts:
        d=v.co.normalized(); k=1+am*(RL.MN.turbulence(d*1.15+s,2,False,noise_basis='VORONOI_F1')*-1+.55)+.05*RL.MN.noise(d*6+s); v.co=d*k
    me=D.meshes.new(n); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); return me
def m_nube(c1='#c9d6ee',c2='#ffffff',em=.16,L=900,br='#cfdcf0',brf=.95,n='NubeM'):
    def f():
        g=G(n); P=g.P; h=g.ma('ADD',g.ru(P,.35,8,.62,.3),g.ma('MULTIPLY',g.ru(P,1.6,6,.6),.35)); g.fin(g.mz(g.rg(h,.4,.9),c1,c2),1.,g.bu(h,.28,.8),Emission_Color=c1,Emission_Strength=em); return (g.bruma(L,br,brf) if L else g).m
    return wm(n,f)
_BOL=[]
def bolas(m):
    if not _BOL: _BOL.extend(_bola('Bola%d'%i,i+1) for i in range(5))
    for b in _BOL: b.materials.clear(); b.materials.append(m)
    return _BOL
def cumulo(c,R_,sem=1,n=26,m=None,ach=(1,1,.62),p=None):
    """nube redonda hecha de bolas; c centro, R_ radio"""
    B=bolas(m or m_nube()); r=random.Random(sem); g=vac('Cum',c,p)
    for i in range(n):
        u=V((r.gauss(0,1),r.gauss(0,1),abs(r.gauss(0,.8)))).normalized(); k=r.uniform(.2,.95); q=V((u.x*ach[0],u.y*ach[1],u.z*ach[2]))*R_*k; o=D.objects.new('b',B[i%5]); lib.S.collection.objects.link(o); o.parent=g; o.location=q; e=R_*(.62-.36*k)*r.uniform(.8,1.25); o.scale=(e,e,e*.86); o.rotation_euler=(r.uniform(0,6),r.uniform(0,6),r.uniform(0,6))
    return g
def mar(z=-14,r0=9,r1=1500,cx=0,cy=0,sem=3,m=None,az=(0,360),dens=1.,hueco=None,det=260):
    """mar de nubes: miles de bolas; más grandes a lo lejos"""
    m=m or m_nube(); B=bolas(m); r=random.Random(sem); k=0; q=r0
    while q<r1:
        e=q*.105+1.5; na=int(math.radians(az[1]-az[0])*q/(e*.80)*dens)
        for i in range(max(3,na)):
            a=R(az[0]+(az[1]-az[0])*(i+r.uniform(-.4,.4))/max(3,na)); d=q+r.uniform(-.5,.5)*e; x,y=cx+d*sn(a),cy+d*cs(a)
            if hueco and hueco(x,y): continue
            s=e*r.uniform(.62,1.25); sub=.5*RL.MN.noise(V((x*.012,y*.012,sem)))+.35*RL.MN.noise(V((x*.04,y*.04,sem+4)))
            o=D.objects.new('n',B[r.randrange(5)]); lib.S.collection.objects.link(o); o.location=(x,y,z-s*.45+sub*e*1.5); o.scale=(s*1.15,s*1.15,s*.80); o.rotation_euler=(r.uniform(-.5,.5),r.uniform(-.5,.5),r.uniform(0,6)); k+=1
            if q<det:
                for _ in range(3): a2=r.uniform(0,6.28); u=r.uniform(.25,.95); e2=s*r.uniform(.24,.42); o2=D.objects.new('n',B[r.randrange(5)]); lib.S.collection.objects.link(o2); o2.location=(x+s*1.1*u*cs(a2),y+s*1.1*u*sn(a2),z-s*.45+sub*e*1.5+s*.80*(1-u*u)**.5-e2*.25); o2.scale=(e2,e2,e2*.85); o2.rotation_euler=(r.uniform(0,6),r.uniform(0,6),0)
        q+=e*.74
    malla('Fondo',[(cx-6000,cy-6000,z-2),(cx+6000,cy-6000,z-2),(cx+6000,cy+6000,z-2),(cx-6000,cy+6000,z-2)],[(0,1,2,3)],m,None,None,False); return k
def roca(n='RocaC'):
    def f():
        g=G(n); P=g.P; e=g.ru(g.esc(P,(.05,.05,.55)),1,8,.65,.6); c=g.mz(g.rg(e,.32,.68),'#6d5a48','#b39a7a'); c=g.mz(g.rg(g.ru(P,.25,7,.65),.45,.7,0,.7),c,'#7d7468'); no=g.nd('ShaderNodeNewGeometry').outputs['Normal']; c=g.mz(g.ma('MULTIPLY',g.rg(g.eje(no,2),.55,.8),g.rg(g.ru(P,.4,5),.3,.55)),c,'#5f7038'); return g.fin(c,.95,g.bu(g.ma('ADD',e,g.ma('MULTIPLY',g.ru(P,1.4,8,.7),.6)),.9,.7)).bruma(1600,'#cfdcf0',.95).m
    return wm(n,f)
CER=dict(x=0,y=0,h=46,ra=44,z=0)
def alt(x,y,c=CER):
    """perfil del cerro en terrazas: cima ancha, faldas con gradas, y pared al vacío"""
    dx,dy=x-c['x'],y-c['y']; a=math.atan2(dy,dx); d=math.hypot(dx,dy)/(c['ra']*(1+.13*sn(a*3+1)+.07*sn(a*7+2))); 
    if d>1: return c['z']+c['h']*.18-(d-1)*c['ra']*5.2
    h=c['h']*(.18+.82*(1-d**1.25)); t=3.0; k=h/t; f=k-math.floor(k); return c['z']+t*(math.floor(k)+ss(.62,1,f))
def cerro(c=CER):
    v=[];NA=260;NR=130
    for j in range(NR):
        d=c['ra']*1.42*(j/(NR-1))
        for i in range(NA): a=tau*i/NA; x,y=c['x']+d*cs(a),c['y']+d*sn(a); h=alt(x,y,c); q=max(0,d/c['ra']-.9); n=RL.MN.fractal(V((x*.11,y*.11,h*.05)),.8,2.1,6)*2.6*min(1,q*4); v.append((x+n*cs(a),y+n*sn(a),max(h,-60)))
    malla('Cerro',v,rejilla(NA,NR),roca(),None,None,True)
def ciudad(c=CER,n=330,sem=5,noche=False,frente=None):
    """casas de colores pegadas a las terrazas"""
    r=random.Random(sem); CO=['#d98a5e','#e6b358','#cf7f86','#6d9fbd','#eee2c6','#8bb092','#c9604a','#e8d3a0','#7f9fc0','#e0a0a0']; Lm={q:Lote() for q in CO}; Lt=Lote(); Lv=Lote(); Ll=Lote(); Lm2=Lote(); P=[]; k=0; te=[]
    while len(P)<n and k<40000:
        k+=1; a=r.uniform(0,tau); d=c['ra']*r.random()**.6*.985; x,y=c['x']+d*cs(a),c['y']+d*sn(a); w,dd,h=r.uniform(3.2,5.2),r.uniform(3.2,4.6),r.choice([3.2,3.6,5.8,6.2,8.4])
        if any((x-p)**2+(y-q)**2<(.5*(w+u)*.92)**2 for p,q,u in P): continue
        if frente and frente(x,y): continue
        P.append((x,y,w)); z=min(alt(x+u*w*.5,y+o*w*.5,c) for u in(-1,0,1) for o in(-1,0,1)); z=max(z,c['z']+c['h']*.10); hh=h+max(0,alt(x,y,c)-z)*.6; rz=a+math.pi/2+r.choice([0,0,0,math.pi/2])+r.uniform(-.12,.12); M=Matrix.Rotation(rz,3,'Z'); q=r.choice(CO); C0=V((x,y,z-2)); Lm[q].caja(C0+V((0,0,(hh+2)/2)),(w,dd,hh+2),M)
        # techo a dos aguas
        t=.36*dd; b=len(Lt.v); 
        for sx in(-1,1):
            for yy,zz in((-dd/2-.3,-.12),(dd/2+.3,-.12),(0,t)): Lt.v.append(C0+V((0,0,hh+2))+M@V((sx*(w/2+.3),yy,zz)))
        Lt.f+=[(b,b+3,b+5,b+2),(b+1,b+2,b+5,b+4),(b,b+1,b+4,b+3)]; Lm[q].v+= [C0+V((0,0,hh+2))+M@V((sx*w/2,yy,zz)) for sx in(-1,1) for yy,zz in((-dd/2,-.02),(dd/2,-.02),(0,t-.06))]; b=len(Lm[q].v)-6; Lm[q].f+=[(b,b+2,b+1),(b+3,b+4,b+5)]
        for lado in range(4):
            Q=M@Matrix.Rotation(lado*math.pi/2,3,'Z'); L_,F_=(w,dd) if lado%2==0 else (dd,w)
            for pi in range(int(hh//2.7)+0 or 1):
                for i in range(int(L_//1.5)):
                    if r.random()<.18: continue
                    u=(i+.5)*L_/int(L_//1.5)-L_/2; po=C0+V((0,0,2+1.5+pi*2.7))+Q@V((u,-F_/2-.01,0)); (Ll if (r.random()<(.55 if noche else 0)) else Lv).caja(po,(.72,.10,1.05),Q); Lm2.caja(po+V((0,0,-.62)),(.95,.24,.12),Q); 
                    if r.random()<.5: [Lm2.caja(po+Q@V((s*.56,-.04,0)),(.36,.07,1.1),Q) for s in(-1,1)]
        if r.random()<.25: Lm[q].caja(C0+V((0,0,hh+2+t*.7))+M@V((w*.25,dd*.1,0)),(.5,.5,1.3),M)
    for i,(q,L) in enumerate(Lm.items()):
        if L.v: L.sale('CasasC',A._mur('CC'+q,q,tuple(min(1,z*1.15) for z in lin(q)[:3]),None,peso=.6) if 0 else mur_lejos(q))
    Lt.sale('TechosC',techo_lejos()); Lv.sale('VentC',mat('VentC','#2a3238',.25)); Lm2.sale('MarcoC',mat('MarcoC','#efe6d2',.8))
    if Ll.v: Ll.sale('LuzC',mat('LuzC','#ffc46b',.5,em=6))
    return P
def mur_lejos(q):
    def f(): g=G('ML'+q); P=g.P; c=g.mz(g.rg(g.ru(P,.5,6,.65),.35,.7),q,tuple(min(1,z*1.12+.01) for z in lin(q)[:3])+(1,)); c=g.mz(g.rg(g.ru(g.esc(P,(1,1,.12)),1.2,6,.65),.52,.75,0,.4),c,'#6b5d4a'); r=g.nd('ShaderNodeNewGeometry').outputs['Random Per Island']; c=g.mz(g.rg(r,0,1,.0,.28),c,'#5a4030'); return g.fin(c,.9,g.bu(g.ru(P,6,5),.25,.03)).bruma(2200,'#cfdcf0',.95).m
    return wm('ML'+q,f)
def techo_lejos():
    def f(): g=G('TeL'); P=g.P; r=g.nd('ShaderNodeNewGeometry').outputs['Random Per Island']; c=g.mz(g.rg(g.ru(P,1.3,6,.65),.3,.7),'#a34c2c','#cf7d50'); h=g.nd('ShaderNodeTexWave',{'Vector':P,'Scale':2.6,'Distortion':1.},wave_type='BANDS',bands_direction='DIAGONAL').outputs[0]; return g.fin(c,.9,g.bu(h,.8,.08)).bruma(2200,'#cfdcf0',.95).m
    return wm('TeL',f)
def luces_ciudad(P,n=9,c=CER,e=900):
    r=random.Random(3); [punto((x,y,alt(x,y,c)+7),e,'#ffb060',1.) for x,y,_ in r.sample(P,n)]
def torre_iglesia(x,y,z,e=1.):
    g=vac('Igl',(x,y,z)); g.scale=(e,)*3; m=mur_lejos('#f2ead8'); te=mur_lejos('#4f86a8'); bl('n',(0,3,3),(7,12,14),m,g,.1); poly('fr',[(-3.5,10),(3.5,10),(0,13.4)],.5,m,g,(0,-3.1,0)); 
    for s in(-1,1): bl('t',(s*3.2,-3,7),(2.6,2.6,18),m,g,.1); bl('c',(s*3.2,-3,16),(3.,3.,.4),m,g,.05); loft('d',[(16.2+2.0*sn(a),1.5*cs(a)+.01,1.5*cs(a)+.01,0) for a in np.linspace(0,1.5,10)],te,g,24,loc=(s*3.2,-3,0)); [bl('h',(s*3.2+q[0],-3+q[1],13.6),(1.0,1.0,2.2),mat('VentC','#2a3238',.25),g,0) for q in((0,-.86),(0,.86),(.86,0),(-.86,0))]
    loft('D',[(10+3.6*sn(a),3.4*cs(a)+.01,3.4*cs(a)+.01,0) for a in np.linspace(0,1.5,14)],te,g,32,loc=(0,5,0)); bl('p',(0,-3.2,3.5),(1.8,.4,3.4),mat('PuI','#5a3420',.7),g,.05); return g
def arboles_cerro(n=70,sem=9,c=CER,P=()):
    me=RL.arbol_malla('ArbC',4,5.4,RL.hojas('HArbC','#35601f','#668a35','#8a963e',1500),RL.simple('TArbC','#5b4a38','#7d6a52',5),.24,5000); r=random.Random(sem); k=0
    for _ in range(3000):
        a=r.uniform(0,tau); d=c['ra']*r.random()**.5*.99; x,y=d*cs(a)+c['x'],d*sn(a)+c['y']
        if any((x-p)**2+(y-q)**2<(u*.62)**2 for p,q,u in P): continue
        RL.clon(me,(x,y,alt(x,y,c)-.3),r.uniform(.6,1.15),r.uniform(0,6)); k+=1
        if k>=n: break
