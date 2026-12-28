"""poses de Mateo sobre fondo liso, para verlas"""
import sys,os; A_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A_,A_+'/../com']
from poses import *
from PIL import Image, ImageDraw
def pinta(d,w=360,h=480,esc=210,ox=.5,oy=.88,bg='#51678c'):
    im=Image.new('RGB',(w*2,h*2),bg); D=ImageDraw.Draw(im); 
    for g,c,k in sorted(d.it,key=lambda q:q[2]):
        if not isinstance(c,str): c='#%02x%02x%02x'%tuple(int(255*(12.92*x if x<=.0031308 else 1.055*x**(1/2.4)-.055)) for x in c)
        for p in (g.geoms if hasattr(g,'geoms') else [g]):
            if p.geom_type!='Polygon' or p.is_empty: continue
            f=lambda q:(q[0]*esc*2+w*2*ox,h*2*oy-q[1]*esc*2)
            m=Image.new('L',im.size,0); M=ImageDraw.Draw(m); M.polygon([f(q) for q in p.exterior.coords],fill=255); [M.polygon([f(q) for q in r.coords],fill=0) for r in p.interiors]; im.paste(c,mask=m)
    return im.resize((w,h),Image.LANCZOS)
if __name__=='__main__':
    P=[]; t=.3
    def st(m,l): ST['media'],ST['lodo']=m,l
    st(1,1); P.append(pinta(corre(.1,EX['grito'],t,grita=1))); P.append(pinta(corre(.45,EX['grito'],t,grita=1))); P.append(pinta(frente_(EX['panico'],t)))
    st(0,0); P.append(pinta(corre(.3,EX['panico'],t))); P.append(pinta(frente_(EX['galan'],t))); P.append(pinta(vuela_(.1,EX['grito'],t),oy=.8)); P.append(pinta(vuela_(.5,EX['panico'],t),oy=.8)); 
    st(1,0); P.append(pinta(vuela_(.95,EX['panico'],t),oy=.8)); P.append(pinta(frente_(EX['helado'],t))); P.append(pinta(zapato_solo(),esc=600,oy=.6))
    W=Image.new('RGB',(360*5,960)); [W.paste(p,(360*(i%5),480*(i//5))) for i,p in enumerate(P)]; W.save(sys.argv[1])
