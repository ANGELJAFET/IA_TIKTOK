import sys,os; A_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A_,A_+'/../com']
from mundo_t import *; import time
t=time.time(); w=Mundo(); print('mundo',time.time()-t); ajusta(360,640,8); c=w.cam
V_=dict(a=(('vagon','afuera'),(.0,.5,1.5),(0,9,1.2),24),b=(('vagon',),(0,9.6,1.6),(-.05,13,1.0),24),c=(('vagon','afuera'),(7.5,5.5,1.6),(0,6.5,.7),24),d=(('vagon','afuera'),(3.6,20,1.2),(0,8,.6),24),e=(('afuera',),(0,130,2.2),(0,172,-4),24),f=(('afuera',),(3.4,40,1.4),(2.0,60,.4),24),g=(('monte',),(600,-52,38),(600,0,8.5),23),h=(('vagon','afuera'),(-.55,4.6,1.45),(1.4,4.6,1.35),24))
for k,(g,a,b,l) in V_.items():
    if len(sys.argv)>1 and k not in sys.argv[1]: continue
    w.ver(*g)
    if k=='g': w.pontren(1.2)
    w.v.fl.data.energy=2500; apunta(c,a,b,l); print(k,saca(f'/root/q/o1/m_{k}.jpg'),flush=True)
