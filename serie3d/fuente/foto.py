from PIL import Image,ImageFilter,ImageEnhance,ImageOps
import numpy as np
im=Image.open('../foto/foto.png').convert('RGB'); a=np.array(im).astype(float); g=a.mean(2,keepdims=True); s=g*np.array([1.06,.93,.72])/1; a=a*.30+s*.70; a=a*.86+26; h,w=a.shape[:2]; y,x=np.mgrid[0:h,0:w]; v=1-.42*np.clip((((x/w-.5)*1.7)**2+((y/h-.5)*1.7)**2)-.35,0,1); a*=v[...,None]; a+=np.random.default_rng(1).normal(0,4,(h,w,1)); im=Image.fromarray(np.clip(a,0,255).astype('uint8')); o=Image.new('RGB',(w+44,h+44),(238,226,198)); o.paste(im,(22,22)); o.save('tex/foto.png')
