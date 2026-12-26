"""Elenco de La sombra sin dueño: Teo, su papá Ismael, Vera, Bruno y compañeros. Miran a -Y."""
from personajes import *
import lib
class Joven(Humano):
    """cuerpo entero con pantalón y tenis (o descalzo). Cabeza más grande y ojos más expresivos."""
    def __init__(g,n,c):
        g.desc=c.get('descalzo',False); Persona.__init__(g,n,c); g.pe.scale=(1,1,1); g.k=c.get('cabezon',1.18); g.h.scale=(g.k,)*3; g.h.location=(0,-.015,g.cz*g.k*.98-c.get('baja',.030))
    def zapato(g,s):
        if g.desc:
            o=vac('Zap'); L=[loft('Pie',suaviza([(.012,.038,.092,-.040),(.034,.040,.092,-.036),(.056,.036,.062,-.012),(.085,.034,.041,.012),(.13,.0365,.0375,.014),(.185,.038,.040,.016)],22),g.piel,o,26)]
            for i,x in enumerate((-.030,-.013,.003,.017,.030)): xx=-x*s; L.append(esfera('ded',(xx,-.128+.010*i*(1 if i else 0)+(.0 if i else -.002),.026),(.0135 if i==0 else .0098,.021 if i==0 else .016,.013 if i==0 else .0105),g.piel,o,nu=16,nv=10))
            une(L,'PieM',g.piel,o,.0032,4); return o
        if g.c.get('bota'):
            o=vac('Zap'); m=mat('Bota'+g.n,g.c['bota'],.5,coat=.15,bump=.25,bumpe=60); loft('Z',suaviza([(.012,.056,.130,-.046),(.04,.060,.130,-.046),(.070,.057,.104,-.032),(.10,.054,.074,-.004),(.16,.060,.066,.012),(.25,.068,.072,.016),(.265,.070,.074,.016)],26),m,o,34); loft('Zs',[(-.018,.054,.128,-.048),(-.012,.062,.136,-.048),(.016,.062,.136,-.048),(.022,.058,.131,-.047)],mat('SuB','#0f0d0c',.8),o,36)
            for z in(.10,.20): toro('Cr',(0,.006 if z<.15 else .016,z),.062 if z<.15 else .066,.007,mat('CorB','#1a120e',.5),o,esc=(1,1.18,1.6))
            return o
        o=vac('Zap'); a,b=g.c.get('tenis',('#efe9da','#8c2f2a')); m=mat('Te'+g.n,a,.75,bump=.12,bumpe=160); m2=mat('Te2'+g.n,b,.7); go=mat('SueTe','#e9e2d2',.7)
        loft('Z',suaviza([(.010,.052,.128,-.046),(.035,.055,.126,-.046),(.060,.052,.104,-.034),(.085,.046,.070,-.006),(.120,.047,.054,.012),(.150,.048,.052,.014)],24),m,o,34); loft('Zs',[(-.014,.050,.128,-.048),(-.008,.057,.135,-.048),(.018,.058,.137,-.048),(.024,.054,.131,-.047)],go,o,36)
        esfera('Pun',(0,-.140,.030),(.044,.040,.030),go,o); toro('Bor',(0,.013,.150),.048,.009,m2,o,esc=(1,1.08,1))
        for i in range(4): z=.066+.018*i; y=-.118+.026*i; tubo('Cor',[(-.026,y+.012,z-.006),(0,y,z+.004),(.026,y+.012,z-.006)],.0050,go,o,nr=8,nu=6)
        for q in(-1,1): tubo('Ray',[(q*.053,-.040,.030),(q*.050,-.005,.075),(q*.049,.010,.120)],[.006,.007,.004],m2,o,nr=8,nu=6)
        return o
    def _pierna(g,s,q,M,e):
        T,z=g.pier[s]; (pie,pitch)=q[:2]; giro=q[2] if len(q)>2 else 6*s; f=g.MR@V(pie); M3=g.MR.to_3x3(); hip=M@V((s*.080,0,-.09)); r=Euler((R(pitch),0,0)).to_matrix(); to=f+M3@(r@V((0,.013,.125))); fr=(M3@V((s*.10,-1,0))).normalized(); a=g.c.get('pierna_r',(.086,.078,.064,.060,.064))
        k=ik(hip,to,.335*e,.335*e,fr); T.pon([hip,(hip+k)/2,k,(k+to)/2,to+(k-to).normalized()*(.0 if not g.desc else .05)*e],[x*e for x in a]); z.location=f; z.scale=(e,)*3; z.rotation_euler=(R(pitch),0,g.root.rotation_euler.z+R(giro))
def base(**k):
    c=dict(piel='#bd7f56',piel2='#8a5233',pelo='#17100f',pelo_ro=.6,pelo_coat=.05,iris='#5a341a',iris2='#24120a',ancho=.180,fondo=.184,alto=.226,quijada=.09,menton=.034,cachete=.040,cuello=.056,nariz=(.024,.028,.022),rubor='#d9775f',ojo_r=.060,ojo_x=.076,ojo_z=.006,ojo_alto=1.14,pest='#120b0a',ceja_w=.046,ceja_g=.0105,ceja_z=.094,boca_z=-.122,boca_w=.048,labio='#a25a4c',labio_g=.0044,
        hombro=(.140,.0,.400),brazo=(.240,.230),brazo_r=(.054,.044,.034),mano_e=.96,manos=('suelta','abierta','puno','toma','punta'),torso=[(-.13,.138,.112,0),(-.11,.143,.117,-.002),(-.02,.138,.114,-.006),(.10,.136,.112,-.008),(.22,.144,.112,-.006),(.33,.152,.106,.004),(.405,.134,.092,.012),(.455,.090,.076,.012),(.485,.064,.062,.006)],
        ropa=lambda:mat('CamBl','#eef0ea',.85,bump=.10,bumpe=150),manga='corta',puno=lambda:mat('CamBl','#eef0ea',.85),pantalon=lambda:mat('PanAz','#1d2a4a',.85,bump=.15,bumpe=130),zapato=lambda:None)
    c.update(k); return c
def cuello_camisa(g,m,r=.062,b=.075):
    toro('Cue',(0,.006,.482),r,.013,m,g.pe,(R(8),0,0),esc=(1,1,1.2)); import elenco; [elenco.solapa(g,s,m,r-.004,b) for s in(-1,1)]
def superf(g,x,z,off=.004):
    T=suaviza(g.c['torso'],40); z_=[q[0] for q in T]; rx,ry,yc=[np.interp(z,z_,[k[j] for k in T]) for j in(1,2,3)]; return yc-ry*math.sqrt(max(0,1-min(.98,abs(x)/rx)**2.15))-off
def rizos(g,n,sem,r=.030,capa=((.0,.150,1.),),mat_=None,z0=.055,largo=1.,nuca=-.12):
    """pelo rizado: resortes gruesos fundidos en una masa"""
    rg=random.Random(sem); L=[g.casco('PelB',lambda x,y,z:max(sm(.085,.135,z+.18*y),sm(-.02,.05,y)*sm(nuca-.03,nuca+.02,z)),g.pelo,.024)]; W,F,A=g.c['ancho'],g.c['fondo'],g.c['alto']; k=0; i=0
    while k<n and i<9000:
        i+=1; u=rg.uniform(-1,1); a=rg.uniform(0,tau); d=V((math.sqrt(1-u*u)*cs(a),math.sqrt(1-u*u)*sn(a),u)); p=V((d.x*W,d.y*F,d.z*A))
        if not((p.z>z0+.045 and p.y<=-.02 and p.z+.25*p.y>.040) or (p.y>-.02 and p.z>nuca+.25*max(0,.05-p.y))): continue
        if any((p-q).length<r*1.05 for q in g.__dict__.setdefault('_rz',[])): continue
        g._rz.append(p); k+=1; nn=d; e1=nn.orthogonal().normalized(); e1=(Quaternion(nn,rg.uniform(0,6))@e1); e2=nn.cross(e1); ca=V((0,-.25,-1)) if p.z<.12 else V((d.x*.6,-.35,.15)); pts=[]
        for j in range(9): t=j/8; an=t*tau*1.15+rg.uniform(0,.3); rr=r*.62*(1-.35*t); pts.append(p+nn*(.008+.050*t*largo)+ca*.030*t*t*largo+(e1*cs(an)+e2*sn(an))*rr)
        L.append(tubo('Rz',pts,[r*.55]*3+[r*.52]*3+[r*.46,r*.34,r*.10],g.pelo,g.h,nr=22,nu=8))
    for o in L: o.data.materials.clear()
    q=une(L,'Rizos',g.pelo,g.h,.0048,3); return q
def teo(descalzo=False,chaq=True,n='Teo'):
    """15 años, ojos ámbar (como la sombra), pelo rizado, chumpa vino"""
    vi=lambda:mat('Chumpa','#7d1f2c',.62,bump=.22,bumpe=70,ruido=.18); cr=lambda:mat('ChuCr','#e6d5b4',.8,bump=.2,bumpe=140)
    c=base(iris='#ff9a14',iris2='#8a3c04',ojo_r=.062,descalzo=descalzo,tenis=('#d9cdb4','#7d1f2c'),pantalon=lambda:mat('JeanT','#2b3a56',.85,bump=.22,bumpe=120,ruido=.2))
    if chaq: c.update(ropa=vi,manga='larga',puno=cr,brazo_r=(.064,.054,.040),torso=[(-.13,.150,.122,0),(-.10,.166,.138,-.002),(-.02,.166,.140,-.006),(.10,.162,.136,-.008),(.22,.166,.132,-.006),(.33,.170,.120,.004),(.405,.146,.100,.012),(.455,.094,.080,.012),(.485,.066,.066,.006)])
    else: c.update(ropa=lambda:mat('CamGr','#7f8a92',.9,bump=.15,bumpe=120),puno=lambda:mat('CamGr','#7f8a92',.9))
    g=Joven(n,c); rizos(g,150,7,.031)
    if chaq:
        toro('Cue1',(0,.006,.476),.074,.024,vi(),g.pe,(R(10),0,0),esc=(1,1,1.25)); toro('Cue2',(0,-.002,.492),.058,.012,mat('CamBl','#eef0ea',.85),g.pe,(R(8),0,0)); loft('Elast',[(-.152,.146,.120,0),(-.146,.156,.130,0),(-.110,.160,.134,-.002),(-.104,.152,.128,-.002)],cr(),g.pe,40,tapa=False)
        tubo('Zip',[(0,superf(g,0,z,.003),z) for z in np.linspace(-.12,.445,16)],.0045,mat('ZipM','#c9ced2',.3,metal=.9),g.pe,nr=40,nu=6); caja('ZipT',(0,superf(g,0,.36,.012),.352),(.012,.006,.030),mat('ZipM'),g.pe,.002)
        for s in(-1,1): tubo('Bols',[(s*(.052+.035*q),superf(g,s*(.052+.035*q),-.06+.10*q,.001),-.06+.10*q) for q in np.linspace(0,1,6)],.0055,cr(),g.pe,nr=14,nu=6)
        P=[]                                        # franja crema del pecho
        for z in(.262,.300):
            for x in np.linspace(-.158,.158,30): P.append((x,superf(g,x,z,.0035),z))
        malla('Fran',P,rejilla(30,2,False),cr(),g.pe)
    else: toro('Cue1',(0,.006,.480),.062,.010,g.ropa,g.pe,(R(10),0,0))
    return g
def cicatriz(g,s=1):
    """corte recto en el talón derecho de Teo (descalzo)"""
    z=g.pier[s][1]; m=mat('Cica','#f0c4ae',.45,em=.0); P=[(.0385*sn(a),.012+.052*cs(a),.052) for a in np.linspace(-1.05,1.05,12)]; tubo('Cica',P,[.0006]+[.0034]*10+[.0006],m,z,nr=30,nu=6)
    for a in np.linspace(-.8,.8,6): tubo('Pun',[(.0395*sn(a),.012+.0535*cs(a),.044),(.0395*sn(a),.012+.0535*cs(a),.061)],.0016,m,z,nr=3,nu=5)
    return m
def pelo_lacio(g,n,sem,largo=.36,raya=.03):
    """pelo largo y lacio en mechones"""
    rg=random.Random(sem); L=[g.casco('PelB',lambda x,y,z:max(sm(.070,.120,z+.10*y),sm(-.03,.03,y)*sm(-.20,-.14,z)),g.pelo,.022)]; W,F,A=g.c['ancho'],g.c['fondo'],g.c['alto']
    for i in range(n):
        a=R(-30)+R(240)*i/(n-1); d=V((cs(a),sn(a),0)); kb=min(1,max(0,(d.y-.55)/.30)); kb=kb*kb*(3-2*kb); fr=max(0,-d.y); q=[V((raya*.6+.02*d.x,-.03+.05*d.y,A*1.02)),V((d.x*W*.72,d.y*F*.66-.01,A*.80)),V((d.x*W*1.10,d.y*F*1.10,A*.18)),V((d.x*W*(1.10-.14*kb),d.y*F*1.05+.03*fr,-A*.50)),V((d.x*W*(1.0-.30*kb),d.y*F*(.95+.10*kb)+.05*fr+.02,-A*.62-(.045+(largo-.045)*kb)*rg.uniform(.80,1.)))]   # largo solo atrás: a los lados llega arriba del hombro
        L.append(tubo('Mch',q,[.020,.034,.036,.034,.008],g.pelo,g.h,nr=26,nu=8))
    for i in range(9):
        x=-.13+.26*i/8; y=g.sup(x*1.05,.12)-.010; L.append(tubo('Fle',[(x*.45+raya*.6,-.05,A*1.0),(x*.92,y+.030,.178),(x*1.10,g.sup(min(.165,max(-.165,x*1.1)),.105)-.012,.112-.35*max(0,abs(x)-.09))],[.024,.028,.007],g.pelo,g.h,nr=16,nu=8))
    for o in L: o.data.materials.clear()
    return une(L,'Lacio',g.pelo,g.h,.0052,4)
def vera():
    c=base(piel='#c98d63',piel2='#94603f',pelo='#2a1712',iris='#3d6b4a',pestanas=1,ceja_g=.0085,labio='#b5584f',ropa=lambda:mat('CamBl'),tenis=('#222428','#222428'),pantalon=lambda:mat('MediaV','#f2efe6',.8),pierna_r=(.052,.050,.044,.042,.040)); g=Joven('Vera',c); pelo_lacio(g,24,3); cuello_camisa(g,mat('CamBl')); falda(g); lazo(g,'#1c7f86'); return g
def falda(g):
    m=mat('PanAz','#1d2a4a',.85,bump=.15,bumpe=130); N=72; v=[]
    for z,r1,r2 in((.03,.142,.118),(-.06,.160,.136),(-.20,.205,.200),(-.33,.248,.250)):
        for i in range(N): b=tau*i/N; k=1+.045*sn(b*18)*max(0,-z*3); v.append((r1*k*cs(b),r2*k*sn(b),z))
    g.aparta=.285; o=malla('Falda',v,rejilla(N,4),m,g.pe); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.006
def lazo(g,c): m=mat('Lazo'+c,c,.6,bump=.2,bumpe=120); y=superf(g,0,.40,.016); [tubo('Lz',[(0,y,.415),(s*.034,y-.006,.428),(s*.052,y,.405),(s*.02,y,.408)],[.008,.014,.010,.006],m,g.pe,nr=12,nu=8) for s in(-1,1)]; [tubo('Lz2',[(0,y,.41),(s*.022,superf(g,s*.022,.34,.010),.345),(s*.030,superf(g,s*.03,.29,.008),.295)],[.008,.012,.010],m,g.pe,nr=10,nu=8) for s in(-1,1)]; esfera('LzN',(0,y-.004,.413),.011,m,g.pe)
def bruno():
    c=base(piel='#a96c44',piel2='#74452a',pelo='#0f0b0b',pelo_ro=.35,pelo_coat=.4,iris='#38221a',ancho=.192,fondo=.190,alto=.232,quijada=-.02,menton=.046,cuello=.074,ojo_r=.052,ceja_g=.0155,ceja_w=.050,boca_w=.058,cabezon=1.12,hombro=(.184,0,.405),brazo=(.255,.245),brazo_r=(.066,.054,.042),mano_e=1.08,e=1.10,tenis=('#1b1c20','#d8262e'),
        torso=[(-.13,.160,.126,0),(-.11,.166,.132,-.002),(-.02,.166,.134,-.010),(.10,.172,.138,-.014),(.22,.182,.134,-.008),(.33,.192,.124,.004),(.41,.166,.102,.012),(.460,.104,.084,.012),(.487,.076,.072,.006)]); g=Joven('Bruno',c); pe=g.pelo
    L=[g.casco('PB',lambda x,y,z:max(sm(.090,.130,z+.16*y),sm(-.02,.04,y)*sm(-.10,-.05,z)),pe,.016)]
    rg=random.Random(8)
    for y1,z1,n_ in((-.12,.176,8),(-.06,.215,8),(.01,.226,7),(.08,.205,6)):
        for i in range(n_): x=(i/(n_-1)*2-1)*(.135-.3*max(0,y1))+rg.uniform(-.008,.008); h=max(0,1-(x/.19)**2)**.5; z=z1*(.5+.5*h); y=y1*(.7+.3*h); L.append(tubo('Cp',[(x*.95,y+.03,z-.03),(x,y,z+.012),(x*1.03,y-.022,z+.042*rg.uniform(.7,1.2)),(x*1.02,y-.046,z+.058)],[.024,.026,.019,.003],pe,g.h,nr=16,nu=8))
    for o in L: o.data.materials.clear()
    une(L,'PeloBr',pe,g.h,.005,3); cuello_camisa(g,mat('CamBl'),.074,.085); return g
PIELES=[('#8a5636','#5e3822'),('#c98a5e','#955f3e'),('#6f4329','#482a19'),('#d9a27a','#a8714e'),('#a86d47','#77482d'),('#b97a52','#865233')]
def companero(i):
    a,b=PIELES[i%6]; nina=i%2==0; c=base(piel=a,piel2=b,pelo=['#1a1110','#3a2016','#120d0d','#5a3018'][i%4],cabezon=1.16,e=[.96,1.02,.93,1.05][i%4],pestanas=nina,tenis=('#222428','#222428'),**(dict(pantalon=lambda:mat('MediaV','#f2efe6',.8),pierna_r=(.052,.050,.044,.042,.040)) if nina else {})); g=Joven('Comp%d'%i,c)
    if nina: pelo_lacio(g,18,20+i,.16+.12*(i%3)); falda(g)
    else: rizos(g,70,30+i,.036,largo=.7) if i%3 else g.casco('PB',lambda x,y,z:max(sm(.080,.125,z+.16*y),sm(-.03,.03,y)*sm(-.12,-.07,z)),g.pelo,.024)
    cuello_camisa(g,mat('CamBl')); return g
# ---------------- Ismael
def ismael(sombrero_=False,guantes=True,n='Ismael'):
    """jefe de los cazadores: abrigo largo azul noche, barba canosa, guantes, broche de tijera"""
    ab=lambda:mat('Abrigo','#1b2436',.72,bump=.30,bumpe=60,ruido=.22); c=base(piel='#a9714b',piel2='#744428',pelo='#5c5856',pelo_ro=.8,iris='#6b4a2c',iris2='#2a180c',ancho=.186,fondo=.190,alto=.246,quijada=.0,menton=.044,cachete=.0,cuello=.076,nariz=(.031,.038,.030),ojo_r=.048,ojo_x=.072,ojo_z=.012,ojo_alto=1.02,ceja_w=.052,ceja_g=.0165,ceja_z=.086,boca_z=-.124,boca_w=.046,labio='#7c4638',cabezon=1.08,e=1.24,hombro=(.196,0,.402),brazo=(.262,.250),brazo_r=(.074,.062,.050),mano_e=1.12,rubor='#a9664c',
        torso=[(-.13,.168,.136,0),(-.11,.172,.140,-.002),(-.02,.170,.142,-.008),(.10,.174,.146,-.012),(.22,.186,.142,-.008),(.33,.202,.132,.004),(.41,.176,.108,.012),(.462,.110,.088,.012),(.49,.080,.076,.006)],ropa=ab,manga='larga',puno=lambda:mat('AbrigoP','#10151f',.6),pantalon=lambda:mat('PanNe','#17191f',.85,bump=.2,bumpe=100),bota='#2a1c15',pierna_r=(.080,.070,.060,.056,.054))
    g=Joven(n,c)
    if guantes:
        gu=mat('Guante','#2a1d17',.45,bump=.25,bumpe=90)
        for s in(-1,1):
            for L in g.br[s]['f'].values():
                for o in L: o.data.materials[0]=gu
    # falda del abrigo, abierta al frente
    N=60; v=[]
    for z,r1,r2 in((-.09,.178,.148),(-.16,.206,.196),(-.32,.244,.250),(-.54,.280,.278)):
        for i in range(N+1): b=R(-90+37)+R(286)*i/N; k=1+.03*sn(b*7+z*4)*max(0,-z*2); v.append((r1*k*cs(b),r2*k*sn(b),z))
    o=malla('Fald',v,rejilla(N+1,4,False),ab(),g.pe); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.012; g.faldon=o; g.aparta=.31
    loft('Cint',[(-.105,.180,.150,0),(-.060,.184,.154,-.002)],mat('Cinto','#33221a',.5),g.pe,40); pl=mat('Plata','#dfe6ef',.18,metal=1.); caja('Heb',(0,-.158,-.082),(.050,.012,.042),pl,g.pe,.006)
    for s in(-1,1):                                  # solapas anchas y cuello alto
        import elenco; elenco.solapa(g,s,mat('AbrigoP'),.086,.150)
        for z in(.28,.17,.06): esfera('Bot',(s*.052,superf(g,s*.052,z,.004),z),(.013,.006,.013),pl,g.pe,nu=14,nv=8)
    toro('CueA',(0,.016,.478),.088,.026,ab(),g.pe,(R(14),0,0),esc=(1,1,1.7)); 
    broche=vac('Broche',(-.098,superf(g,-.098,.345,.012),.345),g.pe); broche.rotation_euler=(R(6),0,R(24)); tijeras(broche,.115)
    # pelo canoso, barba y bigote
    ca=mat('Canas','#4a4543',.75,bump=.4,bumpe=60); L=[g.casco('PeI',lambda x,y,z:max(sm(-.05,.0,y)*sm(-.13,-.07,z),sm(.090,.130,z+.20*y)),ca,.016)]; rg=random.Random(3)
    for i in range(10):                              # peinado hacia atrás
        x=-.130+.26*i/9; k=.012*(i%2)+.010*sn(i*2.1); y0=g.sup(x*.9,.128)+.008; L.append(tubo('At',[(x*.94,y0,.128+k-.25*max(0,abs(x)-.10)),(x*.97+.006,y0+.018,.205+k-.9*x*x),(x*1.03+.010,y0+.13,.262+k-1.7*x*x),(x*1.0,.12,.215-1.4*x*x),(x*.8,.185,.05)],[.012,.0195,.0215,.021,.008],ca,g.h,nr=30,nu=8))
    for o in L: o.data.materials.clear()
    une(L,'PelI',ca,g.h,.0040,1)
    ar=mat('Arnes','#3a2419',.5,bump=.3,bumpe=80)     # correa cruzada de las tijeras
    tubo('Corr',[(x,superf(g,x,z,.010),z) for x,z in zip(np.linspace(.150,-.140,14),np.linspace(.440,-.060,14))],.0165,ar,g.pe,nr=40,nu=10); caja('HebC',(.020,superf(g,.02,.215,.022),.215),(.046,.014,.052),pl,g.pe,.006,(0,R(-30),0))
    g.casco('Barba',lambda x,y,z:sm(-.050,-.095,z+.35*max(0,-y-.10)*0+.10*(1-min(1,abs(x)/.12)))*(1-sm(.02,.07,y))*(1 if not(abs(x)<.052 and -.150<z<-.100 and y<-.12) else .25),mat('BarbaI','#7c7570',.95,bump=.9,bumpe=48),.010)
    for s in(-1,1):
        for x1,z1,rr in((.036,-.010,.0130),(.062,-.026,.0135),(.088,-.054,.0130)): zb=-.092; P=[(s*.004,g.sup(0,zb)-.008,zb),(s*x1*.6,g.sup(s*x1*.6,zb-.004)-.012,zb-.004),(s*x1,g.sup(s*x1,zb+z1)-.007,zb+z1)]; tubo('Big',P,[rr*.8,rr,rr*.25],mat('BarbaI'),g.h,nr=14,nu=8)
        g.arruga([(s*.044,-.036),(s*.066,-.046),(s*.090,-.034)],.0024); g.arruga([(s*.042,-.048),(s*.070,-.062),(s*.096,-.048)],.0018); [g.arruga([(s*.120,.012+q*.008),(s*.134,.014+q*.018),(s*.144,.018+q*.026)],.0016) for q in(-1,0,1)]
    for z,w in((.122,.060),(.140,.052)): g.arruga([(-w,z-.002),(-w*.4,z+.003),(w*.4,z+.003),(w,z-.002)],.0024)
    if sombrero_:                                    # sombrero de ala, fieltro
        h=vac('Som',(0,.010,.128),g.h); h.rotation_euler=(R(-9),0,0); f=mat('Fieltro','#141821',.9,bump=.2,bumpe=120); W=.200
        loft('Copa',suaviza([(-.02,W,W*1.03,0),(.05,W*.97,W*1.0,0),(.12,W*.86,W*.94,0),(.158,W*.62,W*.72,0),(.156,W*.30,W*.46,0),(.138,W*.08,W*.26,0)],24),f,h,44); v=[]
        for ca_ in(0,1):
            for j in range(8):
                q=j/7; rr=W*.93+q*.125
                for i in range(56): b=tau*i/56; v.append((rr*cs(b),rr*sn(b)*1.04,.040*q**2*abs(cs(b))**2-.006*q-.007*ca_))
        F=[]; [F.extend([tuple(a+ca_*448 for a in (x if ca_ else x[::-1])) for x in rejilla(56,8)]) for ca_ in(0,1)]; malla('Ala',v,F,f,h); loft('Ban',[(.0,W*1.012,W*1.04,0),(.034,W*1.0,W*1.03,0)],mat('BandaI','#3a2b22',.5),h,44,tapa=False); g.som=h
    return g
def tijeras(p=None,e=1.,abre=8,loc=(0,0,0)):
    """tijeras de plata; punta hacia +Z, mide 1 de largo por escala"""
    t=vac('Tijeras',loc,p); t.scale=(e,)*3; pl=mat('Plata','#dfe6ef',.18,metal=1.); pl2=mat('PlataG','#aeb8c6',.30,metal=1.); t['h']=[]
    H=[]
    for s in(-1,1):
        h=vac('Hoja',(0,s*.008,0),t); h.rotation_euler=(0,R(s*abre),0); v=[(-.030*s,0,-.02),(.030*s,0,.0),(.034*s,0,.20),(.024*s,0,.42),(.0,0,.60),(-.006*s,0,.30)]; o=malla('Hj',v,[(0,1,2,5),(5,2,3,4)],pl,h,None,False); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.014; q.offset=0; b=o.modifiers.new('b','BEVEL'); b.width=.004; b.segments=2
        tubo('Br',[(0,0,.0),(-s*.030,0,-.10),(-s*.060,0,-.19)],[.022,.018,.016],pl2,h,nr=12,nu=10); toro('An',(-s*.085,0,-.275),.078,.016,pl2,h,(R(90),0,0),esc=(.82,1.15,1)); H.append(h)
    cil('Per',(0,0,0),.020,.040,pl2,t,rot=(R(90),0,0),nu=16); t_=t; TIJ[t.name]=H; return t
TIJ={}
def abre_tij(t,a):
    for s,h in zip((-1,1),TIJ[t.name]): h.rotation_euler=(0,R(s*a),0)
def farol(p=None,e=1.,luz=14,c='#dfeaff'):
    """farol de plata de los cazadores; cuelga del origen"""
    f=vac('Farol',(0,0,0),p); f.scale=(e,)*3; pl=mat('PlataG','#aeb8c6',.30,metal=1.); vi=mat('LuzF','#eef4ff',.4,em=9); cil('B',(0,0,-.30),.075,.03,pl,f,nu=8); cil('T',(0,0,-.115),.070,.03,pl,f,r2=.03,nu=8); toro('A',(0,0,-.05),.045,.007,pl,f,(R(90),0,0)); loft('V',[(-.285,.050,.050,0),(-.20,.060,.060,0),(-.13,.050,.050,0)],vi,f,8); [cil('v',(.066*cs(a),.066*sn(a),-.205),.006,.17,pl,f,nu=6) for a in np.linspace(0,tau,6,False)]
    l=D.lights.new('LF','POINT'); l.energy=luz; l.color=lin(c)[:3]; l.shadow_soft_size=.06; o=D.objects.new('LF',l); lib.S.collection.objects.link(o); o.parent=f; o.location=(0,0,-.20); f['l']=o.name; [setattr(q,'visible_shadow',False) for q in f.children if q.type=='MESH']; return f
def sin_sombra(g,si=True):
    """Teo no hace sombra (pista)"""
    L=[g.root,g.pe]+[d['m'] for d in g.br.values()]+[z for _,z in g.pier.values()]
    for r in L:
        for o in r.children_recursive: o.visible_shadow=not si
    for d in g.br.values():
        for k in('manga','ante','puno'):
            if d[k]: d[k].o.visible_shadow=not si
    for T,_ in g.pier.values(): T.o.visible_shadow=not si
def contacto(gs,suelo=None):
    """mancha tenue bajo cada pie para que nadie flote (no es sombra)"""
    if 'ContM' not in D.materials:
        g=G_('ContM'); P=g.nd('ShaderNodeTexCoord').outputs['Object']; d=g.nd('ShaderNodeVectorMath',{0:P},operation='LENGTH').outputs['Value']; g.fin('#000000',1.); tr=g.nd('ShaderNodeBsdfTransparent'); m=g.nd('ShaderNodeMixShader',{0:g.rg(d,.15,1.,.62,0),1:tr.outputs[0],2:g.b.outputs[0]}); g.t.links.new(m.outputs[0],g.o.inputs[0])
    L=[]
    for g in gs:
        for s in(-1,1): o=malla('Cont',[(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[(0,1,2,3)],D.materials['ContM'],None,None,False); o.visible_shadow=False; L.append((g,s,o))
    def f():
        for g,s,o in L:
            z=g.pier[s][1]; e=g.root.scale[0]; p=z.location; y=suelo(p.x,p.y) if callable(suelo) else (suelo if suelo is not None else g.root.location.z); h=max(0,p.z-y); o.location=(p.x-math.sin(-z.rotation_euler.z)*0,p.y,y+.006); d=Euler((0,0,z.rotation_euler.z)).to_matrix()@V((0,-.045*e,0)); o.location=(p.x+d.x,p.y+d.y,y+.006); o.rotation_euler=(0,0,z.rotation_euler.z); k=1+h*3; o.scale=(.105*e*k,.185*e*k,1); o.hide_render=h>.25
    return f
from real import G as G_
