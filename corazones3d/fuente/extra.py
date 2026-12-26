from mama import *
def celu(img,e=1.4):
    c=vac('Celu'); c.scale=(e,)*3; caja('Ce',(0,0,0),(.080,.010,.160),mat('CelM','#15161c',.25,coat=.8),c,.008); p=plano('CeP',(0,-.0058,0),.072,.149,mat('CelP'+img,'#fff',.35,img=f'tex/{img}.png',em=.75),c,(R(90),0,0)); c['p']=1; [caja('CeC',(-.022,.007,.055-.022*k),(.016,.006,.016),mat('CelL','#2a2c35',.1,coat=1),c,.004) for k in(0,1)]; return c
def chancla():
    o=vac('Chancla'); su=mat('ChanM','#ef5f8f',.6); sb=mat('ChanMB','#fff0d8',.5); v=vac('ChV',(0,0,0),o); loft('SuelaC',[(-.014,.046,.118,0),(-.009,.052,.124,0),(.009,.052,.124,0),(.014,.046,.118,0)],su,v,36,exp=.9)
    for q in(-1,1): tubo('TiraC',[(0,-.072,.014),(q*.020,-.045,.050),(q*.044,.0,.046),(q*.048,.034,.010)],[.007,.011,.011,.007],sb,v,nr=22,nu=8)
    esfera('FlC',(0,-.058,.042),(.018,.015,.012),mat('FlorCh','#ffd23c',.5),v); return o
def cuelga(P,x,t,fase=0,largo=1.,y=-.215):
    """tentáculo que cae por delante del respaldo y riza la punta"""
    s=1 if x>0 else -1; w=.018*sn(t*1.3+fase); pts=[(x*.45,-.06,.27),(x*.85,-.150,.185),(x*1.05,y-.01,.045),(x*1.12+w*.5,y+.005,-.12*largo),(x*1.12+w,y,-.26*largo)]; c=(x*1.12+w+s*.055,y-.004,-.27*largo)
    for k in range(1,8): a=math.pi+s*0+k*.80; r=.055*(1-k*.09); pts.append((c[0]+(r*cs(a))*s*1.0,c[1]-.006*k,c[2]+r*sn(a)))
    P.tentaculo([V(q) for q in pts],[.070,.066,.058,.050,.043]+[.038-.0040*k for k in range(1,8)],(0,.6,-1) if 0 else (0,1,0))
