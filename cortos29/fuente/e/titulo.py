import sys; from PIL import Image as I,ImageDraw as D,ImageFont as F,ImageFilter as L; from brillo import brillo
a,b=sys.argv[1:]; x=brillo(I.open(a).convert('RGB')); W,H=x.size; f=F.truetype('LilitaOne-Regular.ttf',int(W*.205)); s=I.new('RGBA',(W,H),(0,0,0,0)); d=D.Draw(s)
for k,(t,c) in enumerate((('SE TRAGÓ','#ffffff'),('EL SOL','#ffd23c'))): d.text((W/2,H*(.095+.115*k)),t,font=f,fill=c,anchor='mm',stroke_width=int(W*.018),stroke_fill='#1a1030')
al=s.split()[3]; so=I.new('RGBA',(W,H),(10,6,30,0)); so.putalpha(al.filter(L.GaussianBlur(W*.012)).point(lambda v:int(v*.7))); x=x.convert('RGBA'); x.alpha_composite(so,(0,int(W*.008))) ; x.alpha_composite(s); x.convert('RGB').save(b,quality=94)
