"""platos con pescado frito y sombrilla de palma"""
from lib import *; import lib
def pescado(p=None,e=1.,esqueleto=False):
    r=vac('Pez',(0,0,0),p); r.scale=(e,)*3; ma=mat('PezF','#a4561d',.42,coat=.25,bump=.9,bumpe=46,ruido=.45); hu=mat('Hueso','#f3ead6',.6)
    def cola(m): malla('PezC',[(.085,-.004,0),(.150,0,.045),(.138,0,0),(.150,0,-.040),(.085,.004,0)],[(0,1,2),(0,2,3)],m,r,None,False).modifiers.new('s','SOLIDIFY').thickness=.008
    if not esqueleto:
        loft('PezCu',suaviza([(-.115,.004,.004,0),(-.100,.012,.026,0),(-.060,.022,.046,0),(-.005,.024,.052,0),(.050,.015,.034,0),(.092,.006,.013,0),(.100,.004,.008,0)],24),ma,r,26,rot=(R(90),0,R(90))); cola(ma)
        malla('PezA',[(-.040,0,.045),(.0,0,.078),(.030,0,.062),(.045,0,.034)],[(0,1,2,3)],ma,r,None,False).modifiers.new('s','SOLIDIFY').thickness=.007; esfera('PezO',(-.080,-.020,.010),(.009,.004,.009),mat('PezOj','#f7f1e2',.3),r)
        for k in range(3): tubo('PezR',[(-.030+.030*k,-.0245+.003*k,.026),(-.018+.030*k,-.0265+.004*k,-.020)],.003,mat('PezQ','#5c2a0d',.7),r,nr=8,nu=6)
    else:
        esfera('PezK',(-.085,0,0),(.030,.012,.030),hu,r); tubo('Esp',[(-.07,0,0),(.09,0,0)],.005,hu,r); cola(hu); esfera('PezO',(-.092,-.011,.008),(.007,.003,.007),mat('PezNe','#1a1412',.4),r)
        for k in range(6): h=.040*(1-.11*k); tubo('Cos',[(-.045+.022*k,0,h),(-.052+.022*k,0,0),(-.045+.022*k,0,-h)],.0032,hu,r,nr=10,nu=6)
    return r
def plato(con=True):
    p=vac('PlatoR'); bl=mat('PlatoL','#f7f5ee',.18,coat=.8); loft('PlatoB',[(0,.060,.060,0),(.006,.072,.072,0),(.012,.105,.105,0),(.018,.135,.135,0),(.021,.136,.136,0),(.016,.105,.105,0),(.011,.070,.070,0)],bl,p,44); q=pescado(p,.95); q.location=(-.012,.012,.066); q.rotation_euler=(R(-14),0,0); q.name='PezEnt'; h=pescado(p,.95,True); h.location=(-.012,.012,.066); h.rotation_euler=(R(-14),0,0)
    ta=mat('Tajada','#d99a2b',.45,ruido=.35,bump=.4,bumpe=60); [cil('Taj',(x,y,.024+.004*k),.028,.007,ta,p,rot=(R(8),R(10*k-10),0),nu=20) for k,(x,y) in enumerate(((.060,-.052),(.022,-.072),(-.028,-.074)))]; esfera('Lim',(.090,.022,.030),(.020,.020,.017),mat('Limon','#7fb52c',.4,coat=.3),p)
    p['entero']=q.name; p['hueso']=h.name; return p
def lleno(p,si):
    for n,v in((p['entero'],si),(p['hueso'],not si)):
        for o in D.objects[n].children_recursive: o.hide_render=not v
def sombrilla():
    p=vac('Sombri'); tubo('SoP',[(0,0,-.62),(0,0,.0),(0,0,.36)],.011,mat('SoMa','#c9a26a',.6),p); N=48; v=[];F=[]; L=[]
    ro=mat('SoR','#e2473a',.7); bl=mat('SoB','#fbf3df',.7)
    for g in range(8):
        v=[]
        for j in range(9):
            q=j/8; r=.40*q; z=.36-.15*q**1.7
            for i in range(7): a=tau*(g+i/6)/8; k=1-.05*math.sin(math.pi*i/6)*q; v.append((r*k*cs(a),r*k*sn(a),z-.012*math.sin(math.pi*i/6)*q))
        o=malla('SoT',v,rejilla(7,9,False),ro if g%2 else bl,p); o.modifiers.new('s','SOLIDIFY').thickness=.004
    esfera('SoPu',(0,0,.372),.016,ro,p); return p
