# De noche: la torre de sillas hasta la luna
from pueblo import *
W=int(sys.argv[2]); N=int(sys.argv[3])
limpiar(); mundo('#5a60a8',.55); pueblo(True)
sol((.35,.6,-.75),.55,'#8f9be0',8)
B=(.1,-1.2); H=zc(*B)
M=V((B[0]-1.6,B[1]+.3,H-1.22)); lu=luna(M,1.16,(R(6),0,R(60)),.33)
# torre
r=random.Random(9); C=['#c8553f','#2f7f7a','#d99a2f','#3c6ea5','#8a5a9a','#5f8a4f']; z=0; x,y=B
def pon(dz): 
    global z,x,y; z+=dz; x+=r.uniform(-.06,.06); y+=r.uniform(-.05,.05)
for i in range(4): mesa(C[i%6],None,(x+(-.62 if i%2 else .62)*(i<2),y+(0 if i<2 else .1),0 if i<2 else .73*(i-1)),(0,0,R(r.uniform(-9,9))),(1.25,.9,.73))
z=2.19; k=0
while z<H-2.55:
    if k==2: marimba(None,(x-.05,y,z),(R(1),R(-3),R(24))); z+=.74
    elif k==5: mesa('#e2c08a',None,(x,y,z),(R(1),R(-2),R(14)),(1.1,.8,.6)); pon(.6)
    else:
        dos=k in(0,3); 
        for s in((-.33,.33) if dos else (0,)): silla(C[(k+(s>0))%6],None,(x+s,y,z),(R(r.uniform(-2,2)),R(r.uniform(-3,3)),R(r.uniform(-40,40)+(180 if k%3==1 else 0))),1.05,k)
        pon(.49)
    k+=1
print('alto',z,H)
for i in range(5): toro('Soga',(B[0]+r.uniform(-.05,.05),B[1],z-.75-1.25*i),.40,.022,pinta('Soga','#d8b06a',.9),None,(R(r.uniform(-14,14)),R(r.uniform(-14,14)),0),nu=40,nv=8)
# hamaca colgada como contrapeso
hm=mat('Hamaca','#fff',.9,img=T+'rayas2.png',esc=(1,3)); v=[];K=20;J=9; a,b=V((x+.3,y-.1,6.6)),V((x+2.7,y+2.6,5.2))
for i in range(K):
    u=i/(K-1); c=a.lerp(b,u)-V((0,0,.8*4*u*(1-u))); w=.42*sn(math.pi*u)**.5
    for j in range(J): q=-1+2*j/(J-1); v.append(c+V((-.6*q*w,.75*q*w,.22*q*q*w*2)))
malla('Ham',v,rejilla(J,K,False),hm,None,[(j/(J-1),i/(K-1)) for i in range(K) for j in range(J)])
g=lia(); g.root.location=(x-.02,y-.02,z); g.root.rotation_euler=(0,0,R(-66)); g.cab.rotation_euler=(R(-6),0,R(46)); g.tor.rotation_euler=(R(4),0,R(-10)); g.mira(-.15,.2); g.cejas(.8,-.35); g.boc(.1,.8,.05)
bpy.context.view_layer.update(); iv=g.tor.matrix_world.inverted(); g.mano(1,(.12,-.40,.40)); g.mano(-1,(-.34,-.24,.10)); g.pie(-1,(-.12,-.03,0)); g.pie(1,(.12,.05,0))
g.buf.pon([(.08,.13,.45),(.14,.24,.42),(.2,.36,.36),(.3,.46,.3)],[.045,.055,.06,.062])
# farol en la otra mano
fa=vac('Farol',(-.38,-.24,-.12),g.tor); la=mat('Laton','#d9a441',.3,metal=.9); cil('b',(0,0,-.13),.075,.04,la,fa); cil('t',(0,0,.05),.075,.04,la,fa,r2=.03); esfera('lz',(0,0,-.04),(.055,.055,.075),mat('Llama','#ffb445',.5,em=14),fa); toro('as',(0,0,.13),.06,.008,la,fa,(R(90),0,0)); punto((0,0,-.04),16,'#ffa040',.06,fa)
for i in range(6): a=tau*i/6; cil('v',(.066*cs(a),.066*sn(a),-.04),.006,.16,la,fa,nu=6)
do=Domingo(); do.root.location=(x+.62,y-.12,z-.02); do.root.scale=(1.1,)*3; do.root.rotation_euler[2]=R(-50); do.cab.rotation_euler=(R(4),0,R(-10)); do.mira(-.3,-.9); mesa('#c8553f',None,(x+.62,y-.10,z-.66),(0,0,R(-8)),(.62,.5,.64))
for s,q in do.alas: q.rotation_euler=(0,R(-s*42),0)
es=mat('Candil','#ffd98a',.5,em=9)
for i,(X,Y) in enumerate([(1.5,.6),(-3.4,3.6),(-.9,5.2),(3.5,1.6),(5.2,5.6),(2.2,8.5),(-6.2,8.5),(7.5,11),(-1.8,12)]): estrella((X,Y,zc(X,Y)-.42),.17,es,None,(0,R(8*i),0)); tubo('Hi',[(X,Y,zc(X,Y)-.25),(X,Y,zc(X,Y))],.01,mat('Hilo','#c9a46a',.8),nu=5); punto((X,Y-.25,zc(X,Y)-.5),14,'#ffcf7a',.12)
mn=mat('AlgN','#b9b6dc',1,bump=.6,bumpe=9)
for i,(X,Y,q,e) in enumerate([(-2.9,1.6,1.5,.95),(4.0,3.6,1.7,1.1),(-4.8,8,1.6,1.3)]): nube((X,Y,zc(X,Y)-q),e,i+1,mn)
punto(tuple(M+V((1.1,-1.5,-.9))),110,'#ffe6b0',.5); spot((x+3,y-5,H-2.2),(x,y,H-3.4),420,'#9fb0ff',40,.5)
cam((4.3,-6.3,H-1.0),(x-.55,y+1.2,H-2.75),26,(x,y,H-1.4),4)
listo(sys.argv[1],W,W*16//9,N,.35)
