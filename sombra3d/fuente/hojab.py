import sys,glob
from PIL import Image,ImageDraw
F=[(t,f) for t in sys.argv[3:] for f in sorted(glob.glob(f'/root/s/bor/{t}/[0-9][0-9][0-9][0-9].png'))[::int(sys.argv[2])]]
w,h=162,288; c=12; o=Image.new('RGB',(c*w,-(-len(F)//c)*h))
for i,(t,f) in enumerate(F): m=Image.open(f).convert('RGB').resize((w,h)); ImageDraw.Draw(m).text((4,4),t+' '+f[-8:-4],fill=(255,255,0)); o.paste(m,((i%c)*w,(i//c)*h))
o.save(sys.argv[1],quality=88)
