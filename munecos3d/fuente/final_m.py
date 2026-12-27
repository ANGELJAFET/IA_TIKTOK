"""final_m.py i n carpeta ancho,alto,muestras: la parte i de n de los cuadros que FALTAN en carpeta (todas las partes ven lo mismo al empezar)"""
import json,sys,subprocess,time,os
i,n=int(sys.argv[1]),int(sys.argv[2]); out=sys.argv[3]; res=sys.argv[4] if len(sys.argv)>4 else '1080,1920,8'; T=json.load(open('tiempos.json'))['tomas']; mx=int(os.environ.get('TROZO','22'))
esta=lambda t,f: os.path.exists(f'{out}/{t}/{f:04d}.jpg') and os.path.getsize(f'{out}/{t}/{f:04d}.jpg')>1000
BO={}
for q in [q for q in os.environ.get('BORRAR','').split(',') if q]: t_,a_,b_=q.split(':'); BO.setdefault(t_,set()).update(range(int(a_),int(b_)))
REH=set(q for q in os.environ.get('REHACER','').replace(',',' ').split()); Q=[]
for t,a,b in T:
    r=[]; L=[]
    for f in [f for f in range(b-a) if t in REH or f in BO.get(t,()) or not esta(t,f)]:
        if r and f==r[-1]+1: r.append(f)
        else:
            if r: L.append(r)
            r=[f]
    if r: L.append(r)
    for r in L: k=max(1,-(-len(r)//mx)); Q+=[(t,r[0]+len(r)*j//k,r[0]+len(r)*(j+1)//k) for j in range(k)]
P=[[0,[]] for _ in range(n)]
for t,a,b in sorted(Q,key=lambda q:q[1]-q[2]): p=min(P,key=lambda p:p[0]); p[0]+=(b-a)*60+60; p[1].append((t,a,b))
print('faltan',sum(b-a for _,a,b in Q),'aquí',P[i][1],flush=True)
if i<0: sys.exit()
t0=time.time(); lim=float(os.environ.get('LIMITE','19800')); mal=0
for t in REH|set(BO):
    for q in [q for q in P[i][1] if q[0]==t]: [os.remove(f'{out}/{t}/{f:04d}.jpg') for f in range(q[1],q[2]) if os.path.exists(f'{out}/{t}/{f:04d}.jpg')]
for t,a,b in P[i][1]:
    for v in(1,2):
        if all(esta(t,f) for f in range(a,b)): break
        r=lim-(time.time()-t0)
        if r<120: print('SIN TIEMPO',t,a,b,flush=True); break
        try: subprocess.run([sys.executable,'tomas_m.py',t,f'{out}/{t}','--res',res,'--rango',f'{a},{b}'],timeout=r,stdout=open(f'/tmp/{t}_{a}.log','w'),stderr=subprocess.STDOUT)
        except subprocess.TimeoutExpired: pass
        k=sum(not esta(t,f) for f in range(a,b)); print(t,a,b,'faltan',k,round((time.time()-t0)/60,1),'min',flush=True)
        if k: mal=1; print(open(f'/tmp/{t}_{a}.log').read()[-900:],flush=True)
sys.exit(mal)
