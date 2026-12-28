"""busca saltos: cambio entre cuadros muy por encima de sus vecinos"""
import sys,glob,os,numpy as np
from PIL import Image,ImageFilter
b=sys.argv[1]
for d in sorted(glob.glob(b+'/*/')):
    F=sorted(glob.glob(d+'*.jpg'))
    if len(F)<6: continue
    X=[np.asarray(Image.open(f).convert('L').filter(ImageFilter.GaussianBlur(1.2)),float) for f in F]
    D=np.array([np.abs(X[i+1]-X[i]).mean() for i in range(len(X)-1)]); P=np.array([np.percentile(np.abs(X[i+1]-X[i]),99.3) for i in range(len(X)-1)])
    for i in range(len(D)):
        v=np.r_[D[max(0,i-3):i],D[i+1:i+4]]; w=np.r_[P[max(0,i-3):i],P[i+1:i+4]]
        if D[i]>1.2 and D[i]>2.6*np.median(v)+.3 or P[i]>35 and P[i]>2.6*np.median(w)+8: print(os.path.basename(d[:-1]),os.path.basename(F[i])[:4],os.path.basename(F[i+1])[:4],round(D[i],2),round(np.median(v),2),round(P[i]),round(np.median(w)))
