import re,glob,sys
IG={'Cont','Pis','Orilla','PisR','Zs','Som','Charco','Ch','ChJ','ChV'}
P={'Pis','Orilla','PisR','Cont','PisM','Mosa','Calle','Aceras','Tapete','TapA','Alf','PisC','ContM'}
for f in sorted(glob.glob('/tmp/ch/*.txt')):
    t=f.split('/')[-1][:-4]; L=[]; tx=open(f).read()
    if 'Error' in tx and 'Traceback' in tx: print(t,'ERROR',tx.strip().splitlines()[-1]); continue
    for l in tx.splitlines():
        m=re.match(r'CHOQUE\s+(\w+) (\S+) x (\S+) (\d+) en \[(.*?)\] cuadros (\d+) - (\d+) \((\d)/',l)
        if not m: continue
        a,b,n,p,_,_,k=m.group(2),m.group(3),int(m.group(4)),[round(float(x),2) for x in m.group(5).split(',')],0,0,m.group(8)
        if b.split(':')[1] in P or b.split(':')[1].startswith(('Pis','Cont')): continue
        if n<25: continue
        L.append(f'{a}x{b.replace("lugar:","")}={n}@{p[0]},{p[1]},{p[2]}({k})')
    print(t,'; '.join(L[:9]) if L else 'bien')
