"""final_f.py i n carpeta [ancho,alto,muestras]: la parte i de n del dibujo final. Se puede cortar y seguir. Reparte por costo."""
import json,sys,subprocess,time,os
i,n=int(sys.argv[1]),int(sys.argv[2]); out=sys.argv[3]; res=sys.argv[4] if len(sys.argv)>4 else '1080,1920,8'; T=json.load(open('tiempos.json'))['tomas']; C=json.load(open('costos.json')) if os.path.exists('costos.json') else {}
Q=[]; SOLO=[q for q in os.environ.get('SOLO','').split(',') if q]
for t,a,b in T:
    if SOLO and t not in SOLO: continue
    N=b-a; c=C.get(t,70.); k=max(1,round(N*c/(1800 if not SOLO else 700))); [Q.append((t,N*j//k,N*(j+1)//k,c*(N*(j+1)//k-N*j//k)+90)) for j in range(k)]
P=[[0,[]] for _ in range(n)]
for q in sorted(Q,key=lambda q:-q[3]): p=min(P,key=lambda p:p[0]); p[0]+=q[3]; p[1].append(q)
if i<0: print([round(p[0]/3600,2) for p in P]); sys.exit()
t0=time.time(); lim=float(os.environ.get('LIMITE','19800'))
for v in(1,2):
    for t,a,b,_ in P[i][1]:
        falta=[f for f in range(a,b) if not os.path.exists(f'{out}/{t}/{f:04d}.jpg')]
        if not falta: continue
        r=lim-(time.time()-t0)
        if r<120: print('SIN TIEMPO',t,a,b,flush=True); continue
        try: subprocess.run([sys.executable,'tomas_m.py',t,f'{out}/{t}','--res',res,'--rango',f'{a},{b}'],timeout=r,stdout=open(f'/tmp/{t}_{a}.log','w'),stderr=subprocess.STDOUT)
        except subprocess.TimeoutExpired: pass
        n_=sum(not os.path.exists(f'{out}/{t}/{f:04d}.jpg') for f in range(a,b))
        if n_==b-a: print(open(f'/tmp/{t}_{a}.log').read()[-900:],flush=True); v==1 and sys.exit('NO DIBUJA')
        print(t,a,b,'faltan',sum(not os.path.exists(f'{out}/{t}/{f:04d}.jpg') for f in range(a,b)),round((time.time()-t0)/60,1),'min',flush=True)
