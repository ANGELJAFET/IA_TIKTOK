from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import sys,glob
im=Image.open(sys.argv[1]).convert('RGB'); im=ImageEnhance.Brightness(im).enhance(1.12); im=ImageEnhance.Color(im).enhance(1.12); im=ImageEnhance.Contrast(im).enhance(1.05)
F=ImageFont.truetype(glob.glob('*ilita*.ttf')[0],206)
def tx(xy,s,c,ang=-3):
    b=F.getbbox(s,stroke_width=18); W,H=b[2]-b[0]+80,b[3]-b[1]+80; L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); d.text((40-b[0],40-b[1]),s,font=F,fill=c,stroke_width=18,stroke_fill='#1a0d10'); L=L.rotate(-ang,expand=True,resample=Image.BICUBIC)
    so=Image.new('RGBA',L.size,(0,0,0,0)); so.putalpha(L.getchannel('A').filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.7))); im.paste(so,(xy[0]+8,xy[1]+16),so); im.paste(L,xy,L); print(s,L.size)
tx((20,545),'NO ABRAS','#ffffff'); tx((20,775),'LOS OJOS','#ffd23c')
im.save(sys.argv[2],quality=93)
