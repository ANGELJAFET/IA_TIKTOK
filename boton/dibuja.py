"""python dibuja.py i N salida : dibuja la parte i de N de lo que pide render.json (solo cuadros que falten)"""
import json,sys,os,subprocess
i,N,S=int(sys.argv[1]),int(sys.argv[2]),os.path.abspath(sys.argv[3]); A=os.path.dirname(os.path.abspath(__file__)); C=json.load(open(A+'/render.json')); F=A+'/fuente/'
def falta(d,f): return not os.path.exists(f'{S}/{d}/{f:04d}.jpg')
U=[]                    # (costo, carpeta, orden, cuadros)
for p in C['proyectos']:
    q=C['proyectos'][p]; W,H,n=q['res']; T=json.load(open(F+q['fuente']+'/tiempos.json')); solo=set(q.get('solo',[]))
    if q['tipo']=='plano':
        NF=round(T['dur']*24); L=q.get('cuadros') or list(range(NF)); L=[f for f in L if falta(p,f)]
        U.append((p,q,None,L[i::N]))
    else:
        B=[]
        for id_,a,b in T['tomas']:
            if solo and id_ not in solo: continue
            k=q.get('trozo',18); B+=[(id_,s,min(b-a,s+k)) for s in range(0,b-a,k)]
        for id_,s,e in B[i::N]:
            if any(falta(f'{p}_{id_}',f) for f in range(s,e)): U.append((p,q,id_,(s,e)))
for p,q,id_,L in U:
    W,H,n=q['res']; d=F+q['fuente']
    if id_ is None:
        if L: c=[sys.executable,f"{d}/{q['guion']}",f'{S}/{p}',str(W),str(H),str(n),','.join(map(str,L))+',99999']; print(p,len(L),flush=True); subprocess.run(c,cwd=F)
    else: c=[sys.executable,q['guion'],id_,f'{S}/{p}_{id_}','--res',f'{W},{H},{n}','--rango',f'{L[0]},{L[1]}','--jpg']; print(p,id_,L,flush=True); subprocess.run(c,cwd=d)
