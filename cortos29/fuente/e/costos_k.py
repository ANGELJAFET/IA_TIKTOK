import re,glob,json,statistics as s
R={'A04':94,'C05':86,'D06':53,'E04':43}; D={}
for f in glob.glob('../out/b1/*.log'):
    v=[float(x) for x in re.findall(r'^CUADRO \S+ \d+ ([\d.]+)',open(f).read(),re.M)]
    if v: D[f.split('/')[-1][:-4]]=s.median(v)
print({k:(D.get(k),R[k]) for k in R}, len(D), s.mean(D.values()))
json.dump(D,open('/tmp/D.json','w'))
print({k:round(v,1) for k,v in sorted(D.items())})
