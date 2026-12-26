from PIL import Image,ImageDraw,ImageFont,ImageFilter
import random,sys
def nota(sal,lin,c=(38,44,96),tam=150,W=900,H=1000,sem=1,t0=None):
    r=random.Random(sem); im=Image.new('RGB',(W,H),(246,239,216)); d=ImageDraw.Draw(im)
    for y in range(120,H,92): d.line((0,y,W,y),fill=(160,190,214),width=4)
    d.line((92,0,92,H),fill=(222,130,130),width=5)
    f=ImageFont.truetype('PatrickHand-Regular.ttf',tam); y=(H-len(lin)*tam*1.12)/2
    for t in lin:
        w=sum(d.textlength(q,font=f) for q in t); x=(W+60-w)/2
        for q in t:
            g=Image.new('RGBA',(tam*2,tam*2),(0,0,0,0)); ImageDraw.Draw(g).text((tam//2,tam//4),q,font=f,fill=c+(255,)); g=g.rotate(r.uniform(-5,5),resample=3,center=(tam,tam)); im.paste(g,(int(x-tam//2),int(y-tam//4+r.uniform(-7,7))),g); x+=d.textlength(q,font=f)
        y+=tam*1.12
    im.save(sal)
if __name__=='__main__':
    T='tex/'
    nota(T+'nota.png',['NO CIERRES','LOS OJOS','A LAS TRES'],tam=166)
    nota(T+'nota12.png',['DÍA 12','se te volvió','a olvidar'],tam=172,sem=2); nota(T+'nota90.png',['DÍA 90','ya casi'],tam=235,sem=3); nota(T+'notaA.png',['NO MIRES','HACIA','ARRIBA'],c=(170,34,30),tam=225,sem=4)
