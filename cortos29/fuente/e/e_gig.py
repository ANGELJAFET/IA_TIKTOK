from gigante import *; from render import *
q,sal,W,N=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); limpiar(); ex=0
if q=='mano':
    luz_dia(.55); calle(); m=ManoG(2.35); m.r.location=(.62,-.9,7.0); orienta(m,-6,-108,-6); p=pellizca(m); bpy.context.view_layer.update()
    g=lia(); g.root.location=(-.75,-3.9,.03); g.root.rotation_euler[2]=R(160); g.cab.rotation_euler=(R(-22),0,R(14)); 
    d=Domingo(); d.root.scale=(1.1,)*3; cuelga(d,m,p,-35,8,0); palas(d,65); d.mira(-.3,-.8); d.cab.rotation_euler=(R(12),0,0); pico(d,30)
    cam((.55,-7.6,.95),(.02,0,3.15),24,(-.3,-1.2,3.6),6)
if q=='cara':
    cuarto(); calle(vol=False,y1=30); mundo('#aebfd0',.35); g=lia_g(); g.tor.rotation_euler[0]=R(16); g.cab.rotation_euler=(R(22),0,R(5)); g.mira(0,-1); g.boc(.5,.25,.05); g.cejas(.8,-.6); [g.mano(k,(k*.33,-.36,.115)) for k in(-1,1)]
    l=lia(); l.root.location=(-.6,-4.6,.03); l.root.rotation_euler[2]=R(178); l.cab.rotation_euler=(R(-24),0,0); cam((.35,-8.6,.75),(.1,8,8.5),21,(-.6,-4.6,1.2),9)
if q=='cuarto':
    cuarto(False); calle(vol=False,y1=30); mundo('#aebfd0',.35); g=lia_g(); yeso(g); silla_g(g); [g.mano(k,(k*.33,-.36,.115)) for k in(-1,1)]; g.tor.rotation_euler[0]=R(10); g.cab.rotation_euler=(R(20),0,R(6)); g.mira(0,-.9); g.boc(.7,.0,.05); g.cejas(.5,-.5); cam((66,-52,56),(6,36,10),27); area((60,-60,90),(0,30,10),260000,50,'#ffe6c8')
if q=='berta':
    luz_dia(); calle(); b=berta(); b.root.location=(.35,8.2,.0); print('b')
    B=(.95,-3.3); b.root.location=(B[0],B[1],.03); b.root.rotation_euler[2]=R(-28); ne=mat('Marcador','#17151c',.55)
    for s in(-1,1): tubo('BigM',[(s*.012,-.318,.232),(s*.07,-.322,.246),(s*.14,-.300,.232),(s*.20,-.262,.262),(s*.215,-.250,.300)],[.006,.017,.014,.010,.004],ne,b.cab,nu=8,nr=24)
    b.mano(1,(.30,-.34,.42)); b.mano(-1,(-.36,-.10,.12)); g=lia(); g.root.location=(-.55,-4.5,.03); g.root.rotation_euler[2]=R(122); g.cab.rotation_euler=(R(-14),0,0); d=Domingo(); d.root.location=(-.95,-3.6,.05); d.root.rotation_euler[2]=R(70); d.cab.rotation_euler=(R(-18),0,0); w=V((3.9,.6,3.95)); pa=panadero(); pa.root.location=w; pa.root.rotation_euler[2]=R(-40); cam((-.95,-7.3,1.5),(.55,-3.0,1.75),27,(1.2,-3.6,1.6),5)
if q=='nota':
    luz_dia(); calle(); g=lia(); g.root.location=(-.12,-4.6,.03); g.cab.rotation_euler=(R(6),R(-5),R(-5)); g.mira(.1,.1); g.cejas(.9,-.8); g.boc(-.5,.2,.04); n=papelito('nota',g.tor,.60); n.location=(0,-.47,.13); n.rotation_euler=(R(-10),R(3),0); g.mano(-1,(-.335,-.45,-.02),(-1,.1,-.5)); g.mano(1,(.335,-.45,-.02),(1,.1,-.5))
    d=Domingo(); d.root.location=(.80,-4.2,.05); d.root.rotation_euler[2]=R(-35); d.root.scale=(1.1,)*3; d.cab.rotation_euler=(R(-6),0,R(-30)); d.mira(-.7,.1); cam((.10,-7.25,1.05),(.13,0,1.62),29,(-.12,-5.0,1.0),3.4)
listo(sal,W,W*16//9,N,ex)
