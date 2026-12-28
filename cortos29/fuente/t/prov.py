import sys,json,re
sys.path.insert(0,'/mnt/project-files/mundo-raro/cortos-29-dic/fuente'); from gen import V
k,out=sys.argv[1],sys.argv[2]; d=V[k]; t=.1; P=[];F=[]
for v,p,i,m in d['L']:
    a=t
    for w in v.split():
        x=len(re.sub(r'\W','',w)); du=.09+.055*x; P.append((round(t,3),round(t+du,3),w)); t+=du+(.22 if '…' in w else .12 if w[-1] in '.!?»' else .05 if w[-1]==',' else 0)
    F.append((round(a,3),round(P[-1][1],3),v)); t=P[-1][1]+.10+p
dur=round((t+.6)*24)/24; json.dump({'dur':dur,'palabras':P,'frases':F},open(out,'w'),ensure_ascii=False); print(dur); [print(i,f) for i,f in enumerate(F)]
