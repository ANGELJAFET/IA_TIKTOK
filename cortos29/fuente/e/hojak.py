import sys,os,glob
from PIL import Image as I,ImageDraw
O=sys.argv[1]; L=[(i,f) for i in sys.argv[2].split() for f in sorted(glob.glob(f'{O}/{i}/[0-9]*.png'))]; n=int(sys.argv[3])
if L:
    w,h=I.open(L[0][1]).size; F=I.new('RGB',(w*n,h*((len(L)+n-1)//n)))
    for k,(i,f) in enumerate(L): im=I.open(f).convert('RGB'); ImageDraw.Draw(im).text((6,4),i+' '+os.path.basename(f)[:4],fill=(255,255,0)); F.paste(im,(w*(k%n),h*(k//n)))
    F.save('../o3/hoja.jpg',quality=90); print(F.size)
