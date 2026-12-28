"""tira.py carpeta salida.jpg "IDS" [col ancho]: todos los cuadros de cada toma, seguidos"""
import sys,glob,os
from PIL import Image as I,ImageDraw
O,S,IDS=sys.argv[1:4]; col=int(sys.argv[4]) if len(sys.argv)>4 else 10; W=int(sys.argv[5]) if len(sys.argv)>5 else 240; H=W*9//16
L=[(i,f) for i in IDS.split() for f in sorted(glob.glob(f'{O}/{i}/[0-9]*.jpg'))]; F=I.new('RGB',(W*col,H*((len(L)+col-1)//col)))
for k,(i,f) in enumerate(L): im=I.open(f).convert('RGB').resize((W,H)); ImageDraw.Draw(im).text((4,2),i+' '+os.path.basename(f)[:4],fill=(255,255,0)); F.paste(im,(W*(k%col),H*(k//col)))
F.save(S,quality=88); print(F.size)
