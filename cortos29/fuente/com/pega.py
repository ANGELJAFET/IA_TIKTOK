import sys; from PIL import Image,ImageDraw
"""salida columnas ancho archivos..."""
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); F=sys.argv[4:]; I=[Image.open(f).convert('RGB') for f in F]; I=[i.resize((w,int(i.height*w/i.width)),Image.LANCZOS) for i in I]; h=max(i.height for i in I); n=len(I); S=Image.new('RGB',(c*w,-(-n//c)*h))
for k,i in enumerate(I): S.paste(i,(k%c*w,k//c*h)); ImageDraw.Draw(S).text((k%c*w+4,k//c*h+3),F[k].split('/')[-1][:-4],fill='yellow')
S.save(o,quality=88)
