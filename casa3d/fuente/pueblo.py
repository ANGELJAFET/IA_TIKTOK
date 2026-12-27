from render import *
def pueblo(noche=False):
    plaza(noche); cielo(noche,.55 if noche else .55)
    C=['#e9a37e','#f0d49a','#a9cdbb','#e8c0b4','#8fb9cc','#f3e3c4','#d98a78']; Po=['#2f7f7a','#c8553f','#3c6ea5','#d99a2f','#5f8a4f']; r=random.Random(11)
    cat=catedral(1.0,7.2,noche)
    k=0
    # hileras a los lados de la plaza y calles de atras
    for (x,y,rz) in [(-10.2,3.5,90),(-10.4,-1.8,90),(-10.2,-7,90),(11,3.5,-90),(11.2,-1.6,-90),(11,-7,-90),(-9.5,9.5,20),(11.5,9.5,-18),(-15,14,10),(-9,17,0),(-3,19,0),(3,19.5,0),(9,17.5,0),(15.5,14.5,-10),(-17,6,80),(17.5,6,-80),(-17,-2,90),(18,-2,-90),(-20,18,20),(20,19,-20),(-12,23,0),(-5,24.5,0),(2,25,0),(9,24,0),(-4,-13,180),(2,-13.4,180),(8,-13,180),(-10,-14,160)]:
        casa(x,y,R(rz),r.uniform(4.1,5.0),r.uniform(3,3.7),r.uniform(2.5,3.5),C[k%7],Po[k%5],k,noche); k+=1
    for i,(x,y,e) in enumerate([(-6.6,3.2,1.0),(7.2,3.6,1.1),(-6.9,-3.5,.95),(7.4,-3.6,1.05),(13.5,12,1.5),(-12.5,12.5,1.5)]): arbol(x,y,e,i)
    return cat
def gente(n,x,y,z=0,rz=0,**k): g=Muneco(n,**k); g.root.location=(x,y,z); g.root.rotation_euler[2]=R(rz); return g
def globo(x,y,c,p=None,largo=2):
    z=zc(x,y)-.42; m=mat('Glo'+c,c,.25,coat=.7,sss=.2); loft('Globo',[(-.43,.035,.035,0),(-.39,.018,.018,0)]+[(-.385+.775*u,max(.012,.335*sn(math.pi*u**.78)**.62),max(.012,.335*sn(math.pi*u**.78)**.62),0) for u in np.linspace(.004,.998,26)],m,None,28,loc=(x,y,z)); tubo('Pita',[(x,y,z-.4),(x+.05,y,z-.4-largo*.5),(x-.04,y,z-.4-largo)],.009,mat('Hilo','#c9a46a',.8),nu=6)
def ropa(a,b,p=None,seed=1):
    a,b=V(a),V(b); tubo('Cord',[a,(a+b)/2-V((0,0,.18)),b],.014,mat('Hilo','#c9a46a',.8),p,nu=6); r=random.Random(seed); n=5
    ms=[tela('T_f','flores.png',(2,2)),tela('T_r','rayas2.png',(1,2)),pinta('T_b','#fbf3e2',.9),tela('T_p','puntos.png',(2,2)),tela('T_c','cuadros.png',(1.5,1.5))]
    for i in range(n):
        u=(i+.6)/(n+.2); c=a.lerp(b,u)-V((0,0,.18*4*u*(1-u))); w=.2; h=r.uniform(.42,.62); v=[];K=9;J=8
        for j in range(J):
            for q in range(K): X=-1+2*q/(K-1); t=j/(J-1); v.append((X*w*(1+.12*t*(i%2)),.05*sn(X*5+i+t*2)*t+.03,-h*t))
        d=(b-a); o=malla('Tela',v,rejilla(K,J,False),ms[i%5],p,[(q[0]*2+.5,q[2]*2) for q in v],True,c,(0,0,math.atan2(d.y,d.x))); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.014
