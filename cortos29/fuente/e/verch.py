import re
t=open('ch.log').read()
for b in sorted(re.split(r'(?=^CHOQUE)',t,flags=re.M)):
    L=b.strip().split('\n')
    if len(L)<2: continue
    print(L[0][7:], ' ; '.join(re.sub(r'\[(.*?)\]',lambda m:'n%d@%s'%(m[1].count(',')+1,m[1].split(',')[0]),x.strip()) for x in L[1:9])[:900])
