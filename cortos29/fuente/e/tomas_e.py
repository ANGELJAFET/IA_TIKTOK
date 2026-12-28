"""Alguien se robó mi casa: las 93 tomas. python tomas_k.py ID carpeta --res W,H,MUESTRAS [--en .5] [--parte i/n]"""
import sys,os
import motor_e, motor_k
from motor_e import *
for _f in ('tomas_e1','tomas_e2'):
    if os.path.exists(_f+'.py'): __import__(_f)
def main():
    """ID carpeta --res W,H,MUESTRAS [--en .5,.8 | --rango a,b | --parte i/n | --cada n] [--jpg]"""
    import json,time; n,out=sys.argv[1:3]; A=sys.argv[3:]; g=lambda k,d: A[A.index(k)+1] if k in A else d; w,h,sp=map(int,g('--res','480,270,6').split(',')); D_={a:c-b for a,b,c in json.load(open('tiempos.json'))['tomas']}; NF=D_[n]; ext='jpg' if '--jpg' in A else 'png'
    fr=[int(float(q)*(NF-1)) for q in g('--en','').split(',') if q]
    if '--rango' in A: a,b=map(int,g('--rango','').split(',')); fr=[f for f in range(a,b) if f%int(g('--paso','1'))==0]
    if '--cada' in A: fr=list(range(0,NF,int(g('--cada','1'))))
    if not fr: i,k=map(int,g('--parte','0/1').split('/')); fr=[f for f in range(NF) if f%k==i]
    os.makedirs(out,exist_ok=True); fr=[f for f in fr if not os.path.exists(f'{out}/{f:04d}.{ext}')]
    if not fr: return
    limpiar(); random.seed(1); lib.FALDA=True; an=REG[n](NF/24); B3.fino(); lib.S.render.use_persistent_data=True
    for f in fr:
        t0=time.time(); an(f/24); bpy.context.view_layer.update(); tmp=f'{out}/tmp{f:04d}.png'; B3.listo(tmp,w,h,sp,0)
        if ext=='jpg': from PIL import Image; Image.open(tmp).convert('RGB').save(f'{out}/t{f:04d}.jpg',quality=95,subsampling=0); os.replace(f'{out}/t{f:04d}.jpg',f'{out}/{f:04d}.jpg'); os.remove(tmp)
        else: os.replace(tmp,f'{out}/{f:04d}.png')
        print('CUADRO',n,f,round(time.time()-t0,1),flush=True)
if __name__=='__main__': main()
