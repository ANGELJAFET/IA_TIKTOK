"""final_f.py i n carpeta [ancho,alto,muestras]: la parte i de n del dibujo final. Se puede cortar y seguir. Reparte por costo."""
import json,sys,subprocess,time,os
i,n=int(sys.argv[1]),int(sys.argv[2]); out=sys.argv[3]; res=sys.argv[4] if len(sys.argv)>4 else '1920,1080,12'; SO=os.environ.get('SOLO','').split(); T=[q for q in json.load(open('tiempos.json'))['tomas'] if not SO or q[0] in SO]; C=json.load(open('costos.json')) if os.path.exists('costos.json') else {}
Q=[]
for t,a,b in T:
    N=b-a; c=C.get(t,40.); k=max(1,round(N*c/(500 if SO else 1500))); [Q.append((t,N*j//k,N*(j+1)//k,c*(N*(j+1)//k-N*j//k)+60)) for j in range(k)]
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
        try: subprocess.run([sys.executable,'tomas_p.py',t,f'{out}/{t}','--res',res,'--rango',f'{a},{b}','--jpg'],timeout=r,stdout=open(f'/tmp/{t}_{a}.log','w'),stderr=subprocess.STDOUT)
        except subprocess.TimeoutExpired: pass
        print(t,a,b,'faltan',sum(not os.path.exists(f'{out}/{t}/{f:04d}.jpg') for f in range(a,b)),round((time.time()-t0)/60,1),'min',flush=True)
