import re,glob,sys
tot={}
for f in sorted(glob.glob('/tmp/pr/*.txt')):
    t=f.split('/')[-1][:-4]; L=[]; tx=open(f).read()
    if 'Traceback' in tx: print(t,'ERROR',tx.strip().splitlines()[-1]); continue
    for l in tx.splitlines():
        m=re.match(r'CHOQUE\s+(\w+) (\S+?):(\S+) x (\S+?):(\S+) (\d+) en \[(.*?)\].*\((\d+)/',l)
        if not m or m[2]!=m[4] or int(m[6])<15: continue
        L.append(f"{m[2]}:{m[3]}x{m[5]}={m[6]}({m[8]})"); k=m[2]+' '+re.sub(r'\d+$','',m[3])+'x'+re.sub(r'\d+$','',m[5]); tot.setdefault(k,[]).append(t+'='+m[6])
    if '-t' not in sys.argv: print(t,'; '.join(L[:12]) if L else 'bien')
if '-t' in sys.argv:
    for k,v in sorted(tot.items()): print(k,len(v),*v[:14])
