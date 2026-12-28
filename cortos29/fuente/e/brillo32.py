import sys; from PIL import Image as I, ImageFilter as F; import numpy as np
def brillo(x):
    """color: los tonos cálidos y claros recuperan el dorado que el AgX lava; luego resplandor"""
    v=np.asarray(x.convert('RGB')).astype(np.float32)/255; w=v.shape[1]; r,g,b=v[...,0],v[...,1],v[...,2]; cal=np.clip((r-b)*3.2-.35,0,1)*np.clip((v.max(2)-.45)/.35,0,1)*np.clip(1-abs(g-(r+b)/2)*0,0,1); v=v.copy(); v[...,2]=np.clip(b-cal*(g-b).clip(0)*.95,0,1); v[...,1]=np.clip(g-cal*(r-g).clip(0)*.10,0,1)
    m=np.clip((v.max(2)-.72)/.28,0,1)**1.5; s=v.max(2)-v.min(2); m*=np.clip(s*2.2+.15,0,1); g_=I.fromarray((v*m[...,None]*255).astype('uint8')); o=np.zeros_like(v)
    for q,k in((.012,.35),(.035,.35),(.09,.45)): o+=np.asarray(g_.filter(F.GaussianBlur(w*q))).astype(np.float32)/255*k
    o*=(np.array([1.1,.82,.45])*.8).astype(np.float32); y=1-(1-v)*(1-np.clip(o,0,1)); return I.fromarray((np.clip(y,0,1)*255).astype('uint8'))
if __name__=='__main__':
    for a,b in zip(sys.argv[1::2],sys.argv[2::2]): brillo(I.open(a)).save(b,quality=93)
