# tablones, clavos y barridas sobre el cielo pintado
from PIL import Image, ImageDraw, ImageFilter
import random
for n,osc,cl in(('dia',(58,112,158),(225,242,248)),('noche',(16,18,52),(120,112,190))):
    im=Image.open(f'tex/cielo_{n}.png').convert('RGB').resize((6144,6144),Image.LANCZOS); k=6144/68; r=random.Random(7); s=Image.new('RGBA',im.size,osc+(0,)); d=ImageDraw.Draw(s); l=Image.new('RGBA',im.size,cl+(0,)); e=ImageDraw.Draw(l)
    x=-34; i=0
    while x<34:
        X=(x+34)*k; d.line((X,0,X,6144),fill=osc+(150,),width=5); e.line((X+5,0,X+5,6144),fill=cl+(90,),width=3); y=-34+(i%3)*1.9
        while y<34:
            Y=(34-y)*k; d.line((X,Y,X+1.5*k,Y),fill=osc+(140,),width=5)
            for a in(.16,1.34):
                for b in(-.14,.14): cx,cy=X+a*k,Y+b*k; d.ellipse((cx-5,cy-5,cx+5,cy+5),fill=osc+(190,)); e.ellipse((cx-4,cy-6,cx+1,cy-1),fill=cl+(170,))
            y+=5.7
        x+=1.5; i+=1
    im=im.convert('RGBA'); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(1.6))); im.alpha_composite(l.filter(ImageFilter.GaussianBlur(1.3))); im.convert('RGB').save(f'tex/cielo_{n}.png')
