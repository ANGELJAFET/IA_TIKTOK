from lib import *
def palma(x,y,z,h,inc=(0,0),sem=0,e=1):
    g=random.Random(sem); cx,cy=x+inc[0],y+inc[1]; P=[(x+(cx-x)*q**1.6,y+(cy-y)*q**1.6,z+h*q) for q in np.linspace(0,1,8)]; tubo('Pal',P,[.17*e]+[.12*e]*5+[.10*e,.12*e],mat('TrPal','#8a6d52',.9,bump=.8,bumpe=16,ruido=.3),nr=60,nu=14)
    v=[];F=[]; top=V(P[-1])
    for i in range(17):
        a=i*2.4+g.random()*.4; el=R(g.uniform(-15,62)); L=(2.0+.5*g.random())*e; n=30; d=V((cs(a),sn(a),0)); lado=V((-sn(a),cs(a),0)); pr=None
        for k in range(n):
            q=k/(n-1); c=top+d*(L*q*cs(el)*(1-.10*q))+V((0,0,L*(q*sn(el)-.95*q*q))); w=.030*e*(1-q)+.006; l=.62*e*(sn(math.pi*min(1,.12+.86*q))**.7)
            if k:
                b=len(v); v+=[tuple(pr-lado*w),tuple(pr+lado*w),tuple(c+lado*w),tuple(c-lado*w)]; F.append((b,b+1,b+2,b+3))
                for s in(-1,1): b=len(v); m=(pr+c)/2; t=m+lado*(s*l*.80)+d*(l*.45)+V((0,0,-l*(.45+.25*g.random()))); md=(m*.5+t*.5)+V((0,0,l*.12)); an=d*.030*e; v+=[tuple(m-an),tuple(m+an),tuple(md+an*1.3),tuple(t),tuple(md-an*1.3)]; F.append((b,b+1,b+2,b+3,b+4) if s>0 else (b+4,b+3,b+2,b+1,b))
            pr=c
    malla('Frond',v,F,mat('Fro%d'%(sem%2),['#5f8f3a','#4f8038'][sem%2],.55,ruido=.25,bumpe=3),None,None,False)
    for i in range(5): a=i*1.3; esfera('Coco',(top.x+.16*e*cs(a),top.y+.16*e*sn(a),top.z-.14*e),.115*e,mat('CocoV','#7d8f3a',.6),nu=16,nv=12)
