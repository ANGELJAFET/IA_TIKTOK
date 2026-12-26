from PIL import Image,ImageDraw
import random,math
def flores(sal,fondo,pet,cen,hoja,n,semilla):
    W=1024; im=Image.new('RGB',(W*2,W*2),fondo); d=ImageDraw.Draw(im); g=random.Random(semilla); P=[]
    t=0
    while len(P)<n and t<20000:
        t+=1; x,y=g.uniform(0,W*2),g.uniform(0,W*2); r=g.choice((62,74,92))
        if all(min(abs(x-a),2*W-abs(x-a))**2+min(abs(y-b),2*W-abs(y-b))**2>(1.32*(r+c))**2 for a,b,c in P): P.append((x,y,r))
    for x,y,r in P:
        c=g.choice(pet); a0=g.random()*6.28
        for ox in(-2*W,0,2*W):
            for oy in(-2*W,0,2*W):
                X,Y=x+ox,y+oy
                if not(-200<X<2*W+200 and -200<Y<2*W+200): continue
                for k in(0,2.4):
                    a=a0+k; hx,hy=X+math.cos(a)*r*1.05,Y+math.sin(a)*r*1.05; q=[(hx+math.cos(a)*r*.62*math.cos(b)-math.sin(a)*r*.24*math.sin(b),hy+math.sin(a)*r*.62*math.cos(b)+math.cos(a)*r*.24*math.sin(b)) for b in [i*6.283/24 for i in range(24)]]; d.polygon(q,hoja)
                for i in range(5): a=a0+i*6.283/5; px,py=X+math.cos(a)*r*.52,Y+math.sin(a)*r*.52; d.ellipse((px-r*.44,py-r*.44,px+r*.44,py+r*.44),c)
                d.ellipse((X-r*.26,Y-r*.26,X+r*.26,Y+r*.26),cen)
    im.resize((W,W),Image.LANCZOS).save(sal)
flores('tex/flores.png','#1f7f86',('#ffd9c2','#ff8f6b','#fff3df'),'#f6b73c','#4fb39a',46,3)
