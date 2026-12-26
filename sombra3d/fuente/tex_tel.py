from PIL import Image,ImageDraw,ImageFont
import textwrap
F=lambda f,s: ImageFont.truetype({'p':'Poppins-ExtraBold.ttf','l':'LilitaOne-Regular.ttf','c':'Lobster-Regular.ttf'}[f],s)
def corazon(d,x,y,r,c): d.ellipse((x-r,y-r*.9,x,y+r*.1),fill=c); d.ellipse((x,y-r*.9,x+r,y+r*.1),fill=c); d.polygon([(x-r*.96,y-r*.22),(x+r*.96,y-r*.22),(x,y+r*.95)],fill=c)
def tel(n,tit,burb,cab='#c2355a',fondo='#fbeff2',av='N',cor=True,pie=None):
    W,H=720,1490; im=Image.new('RGB',(W,H),fondo); d=ImageDraw.Draw(im); d.rectangle((0,0,W,230),fill=cab); d.text((40,22),'5:47',font=F('p',34),fill='#fff'); d.rounded_rectangle((600,30,670,62),8,outline='#fff',width=4); d.rectangle((606,36,650,56),fill='#fff')
    d.ellipse((40,92,150,202),fill='#ffe1b8'); d.text((95,147),av,font=F('l',66),fill=cab,anchor='mm'); d.text((180,147),tit,font=F('p',54),fill='#fff',anchor='lm')
    if cor: corazon(d,190+int(d.textlength(tit,font=F('p',54)))+35,142,28,'#ffd0dc')
    y=330
    for lado,t,c,ct in burb:
        L=textwrap.wrap(t,16); h=70*len(L)+60; w=max(int(d.textlength(q,font=F('p',50))) for q in L)+80; x=W-40-w if lado=='d' else 40; d.rounded_rectangle((x,y,x+w,y+h),42,fill=c); d.polygon([(x+w-60,y+h-4),(x+w-4,y+h+34),(x+w-6,y+h-50)] if lado=='d' else [(x+60,y+h-4),(x+4,y+h+34),(x+6,y+h-50)],fill=c)
        for i,q in enumerate(L): d.text((x+40,y+30+70*i),q,font=F('p',50),fill=ct)
        y+=h+70
    d.rounded_rectangle((30,1340,570,1440),50,fill='#ffffff'); d.text((70,1390),pie or 'Mensaje',font=F('p',38),fill='#9a9aa4',anchor='lm'); d.ellipse((590,1335,700,1445),fill=cab); d.polygon([(626,1362),(626,1418),(676,1390)],fill='#fff'); im.save(f'tex/{n}.png')
tel('t_ella','Para ella',[('d','Sus ojos son de miel. No dejo de pensar en usted.','#c2355a','#fff')],av='E')
tel('t_chepe','Don Chepe',[('d','Le pago el viernes. Ya no me busque.','#1c7a5a','#fff')],'#1c7a5a','#eef6f1','C',False)
tel('t_resp','Mi amor',[('i','Perfecto. No lo busco.','#ffffff','#2a2030')],av='A')
im=Image.new('RGB',(700,900),'#f6eed8'); d=ImageDraw.Draw(im); [d.line((0,y,700,y),fill='#9dbcd4',width=3) for y in range(150,900,75)]; d.line((90,0,90,900),fill='#d98a8a',width=4)
for i,(a,b) in enumerate((('FIADO',''),('Ángel','L 120'),('Ángel','L 85'),('Ángel','L 175'),('Ángel','L 100'),('TOTAL','L 480'))): d.text((120,85+i*150-(20 if i else 0)),a,font=F('c' if i not in(0,5) else 'l',88),fill='#1f3f7a' if i!=5 else '#b51d1d',anchor='lm'); d.text((660,85+i*150-20),b,font=F('c' if i!=5 else 'l',80),fill='#1f3f7a' if i!=5 else '#b51d1d',anchor='rm')
im.save('tex/fiado.png')
