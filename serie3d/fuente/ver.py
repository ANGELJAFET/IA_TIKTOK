import sys
from PIL import Image
fs=sys.argv[2:]; ims=[Image.open(f).convert('RGB') for f in fs]; h=int(1000 if len(ims)<4 else 760); ims=[i.resize((int(i.width*h/i.height),h)) for i in ims]
w=sum(i.width for i in ims); o=Image.new('RGB',(w,h)); x=0
for i in ims: o.paste(i,(x,0)); x+=i.width
o.save(sys.argv[1],quality=88)
