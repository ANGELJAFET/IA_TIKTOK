import sys; from motor_e import *
Q=sys.argv[1]; limpiar(); random.seed(1); lib.FALDA=True
if Q in 'ab': C=TARDE()
if Q=='c': C=TARDE(); fondo_sur()
if Q=='a': L=Letras(['¡BERTA!','¡YA VINE!'],.80); L.pon(.3,0,3.2,1.75); g=L_(-1.2,-1.5,150); cam((0,-6.5,1.35),(0,2,1.85),26)
if Q=='b': cam((.6,6.5,1.3),(0,12.7,6.3),34)
if Q=='c':
    b=berta(); b.root.location=(.2,-2.2,.03); b.root.rotation_euler[2]=R(180); o=olla_en(b); manos_olla(b,o); cam((-.4,1.6,1.15),(.15,-2.2,1.25),32)
    for x,y,i,rz in((-1.7,-3.4,1,150),(1.9,-4.0,3,200)): v=vecino(i,x,y,.03,rz); oidos(v)
if Q=='d': mundo('#8fa0c0',.8); sol((.4,.6,-.7),3,'#fff0d0'); t=tapita(None,(-.5,0,1.),2.); t.rotation_euler=(R(70),0,0); s=sarten(None,(.4,0,.6),1); b=balde(None,(.0,0,.2)); cam((0,-2.6,1.4),(0,0,.8),40)
fino(); from motor_k import _listo; _listo('../o3/%s.png'%Q,300,533,8)
