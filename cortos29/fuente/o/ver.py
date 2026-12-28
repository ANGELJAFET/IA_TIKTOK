import sys,os; A_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A_]
from mundo_o import *
t=time.time(); w=Mundo(); print('mundo',time.time()-t); ajusta(300,533,8); c=w.cam
V_=dict(a=((0,3.2,.9),(0,-6,3.6),20,20,0),b=((62,-9,4.5),(0,3,11),24,20,0),c=((6.5,-1.8,1.2),(0,-1.0,1.0),30,20,0),d=((0,-14,2.4),(0,0,8.),20,10,0),e=((0,-34,4.2),(0,-10,10.),20,1.5,.9),f=((-3.0,-.6,1.4),(-1.5,-2.3,.7),32,20,0),g=((40,-40,16),(0,-14,8),24,10,.0),h=((0,-22,2.9),(0,-40,4.5),24,20,0))
for k,(a,b,l,y,ex) in V_.items():
    if len(sys.argv)>1 and k not in sys.argv[1]: continue
    w.ola.pon(y,ex); apunta(c,a,b,l); print(k,saca(f'{sys.argv[2] if len(sys.argv)>2 else "."}/m_{k}.jpg'),flush=True)
