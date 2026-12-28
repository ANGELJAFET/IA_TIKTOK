import sys,glob;from PIL import Image as I,ImageDraw as Dr
from brillo import brillo;O=sys.argv[1];F=[(i,sorted(glob.glob(f'{O}/{i}/0*.png'))) for i in sys.argv[2:]];F=[f for f in F if f[1]];w,h=I.open(F[0][1][0]).size;n=max(len(f[1]) for f in F);co=max(1,int(1950//(n*w+6)));ro=-(-len(F)//co);s=I.new('RGB',(co*(n*w+6),ro*(h+4)))
for k,(i,L) in enumerate(F):
    for j,p in enumerate(L): s.paste(brillo(I.open(p)),((k%co)*(n*w+6)+j*w,(k//co)*(h+4)))
    Dr.Draw(s).text(((k%co)*(n*w+6)+4,(k//co)*(h+4)+4),i,fill='white')
s.save('../out/hoja_g.jpg',quality=88);print(s.size,O)
