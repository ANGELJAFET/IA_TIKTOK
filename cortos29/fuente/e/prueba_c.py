from cangrejo import *; from render import *
q,sal,W,N=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); limpiar(); random.seed(1); ex=0
mundo('#cfe0f0',.8); sol((-.5,.7,-.8),3.2,'#ffe6c0',3)
bl('Piso',(0,0,-.05),(60,60,.1),pinta('Pi','#d9c49a',.95),None,0)
if q=='uno': c=Cangrejo(1); con_lata(c); c.root.rotation_euler[2]=R(-22); cam((0,-4.2,1.5),(0,0,.5),40)
if q=='todos':
    for i,(f,e) in enumerate(((con_lata,.5),(con_olla,.7),(con_barril,.95),(con_tinaco,1.25),(con_tubo,1.6))): c=f(Cangrejo(e,**(dict(rod=-.05) if f is con_bote else {}))); c.root.location=(3.6-2.0*i-.10*i*i,.3*i,0); c.root.rotation_euler[2]=R(-26)
    caracol(None,(-5.5,4.4,1.5),2.6); c=Cangrejo(1.2,desnudo=True); c.root.location=(4.2,3.6,0); c.root.rotation_euler[2]=R(-70)
    cam((0,-9.5,3.2),(-.3,.8,.7),33)
if q=='torre':
    g,ca=campanario(loc=(0,0,0)); g2,_=campanario(loc=(7.5,1,1.15)); c=Cangrejo(3.0,rod=.1); c.root.location=(7.5,1-2.1,0); cam((2.2,-24,3.6),(3.6,0,5.6),32)
listo(sal,W,W*9//16,N,ex)
