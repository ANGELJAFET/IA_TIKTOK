"""dibuja la parte i de n: python dibuja.py i n carpeta   (cuadros carpeta/TOMA/0000.jpg; salta los que ya están)"""
import sys,os,json,time; A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+'/com']; i,n,SAL=int(sys.argv[1]),int(sys.argv[2]),os.path.abspath(sys.argv[3]); J=json.load(open(A+'/render.json')); sys.argv=['x']
os.chdir(A); import motor_l as M,tomas_l; from motor_l import *
# partes seguidas del mismo largo, ordenadas por lugar para armar pocos escenarios
F=[(M.LUG[q],q,f) for q in sorted(J['tomas'],key=lambda q:(M.LUG[q],POR[q]['t'])) for f in range(round(POR[q]['D']*FPS))]; F=F[len(F)*i//n:len(F)*(i+1)//n]; t0=time.time(); lim=float(os.environ.get('LIMITE_MIN','335'))*60; w=None; lu=None; k=mal=0
for L,q,f in F:
    s=f'{SAL}/{q}/{f:04d}.jpg'
    if os.path.exists(s): continue
    if time.time()-t0>lim: print('SE ACABÓ EL TIEMPO',q,f,flush=True); break
    if L!=lu:
        if lu is not None:   # otro escenario: proceso limpio, sigue donde quedó
            os.environ['LIMITE_MIN']=str((lim-(time.time()-t0))/60); os.execv(sys.executable,[sys.executable,os.path.abspath(__file__),str(i),str(n),SAL])
        w=M.LG[L](); lu=L; ajusta(J['ancho'],J['alto'],J['muestras']); G.S.cycles.use_light_tree=False; G.S.render.image_settings.quality=96
    os.makedirs(os.path.dirname(s),exist_ok=True); p=s[:-4]+'_part.jpg'
    for v in(1,2):
        try: M.cuadro(w,POR[q],f/FPS+1e-4); saca(p); os.replace(p,s); break
        except Exception as e: print('FALLA',q,f,repr(e)[:300],flush=True)
    else: mal+=1
    k+=1
    if k%20==1: print(q,f,k,'de',len(F),round((time.time()-t0)/k,2),'s por cuadro',flush=True)
print('FIN',k,'mal',mal,round((time.time()-t0)/60,1),'min',flush=True); os._exit(1 if mal else 0)
