"""Juanchi colibrí esmeralda: mismos ojos dorados, estrella y pañoleta. Alas con aleteo real (desenfoque de movimiento)."""
from criatura import *; from real import G; import criatura, lib
def verde(n,a='#0b6b2c',b='#25c25a',c='#0aa38c',vientre=True):
    g=G(n); P=g.nd('ShaderNodeTexCoord').outputs['Object']; w=g.nd('ShaderNodeTexVoronoi',{'Vector':g.esc(P,(1,1,.62)),'Scale':62}); q=g.eje(w.outputs['Color'],0); col=g.mz(q,a,b); lw=g.nd('ShaderNodeLayerWeight',{0:.45}).outputs[1]; col=g.mz(g.rg(lw,.25,.85),col,c); me=.60
    if vientre:
        y=g.eje(P,1); z=g.eje(P,2); k=g.ma('MULTIPLY',g.rg(g.ma('ADD',y,g.ma('MULTIPLY',g.ma('SUBTRACT',q,.5),.03)),-.035,-.065),g.rg(z,.235,.17)); col=g.mz(k,col,g.mz(q,'#cfcabd','#f3efe4')); me=g.ma('MULTIPLY',g.ma('SUBTRACT',1.,k),.60)
    return g.fin(col,.34,g.bu(g.rg(w.outputs[0],.0,.75,1,0),.55,.006),me,Coat_Weight=.25).m
class Colibri:
    A,B,C_=.128,.122,.120
    def __init__(g,e=1):
        g.e=e; g.n='Colib'; g.root=vac('RCol'); g.root.scale=(e,)*3; g.cu=vac('CoCu',(0,0,.075),g.root); g.ve=ve=verde('ColV'); g.vc=vc=verde('ColVC',vientre=False); g.osc=mat('ColO','#0b4a22',.5); g.vio=mat('GVio','#7a45c4',.45,coat=.2); g.al1=mat('AlaC1','#3a3a4a',.45,coat=.3); g.al2=mat('AlaC2','#1f7a44',.4,coat=.3); ne=mat('PicoN','#1e1a1c',.25,coat=.7); ro=mat('PicoR','#e8584a',.3,coat=.6); g.pa=mat('ColPa','#2a2526',.6)
        T=g.T=suaviza([(-.035,.034,.036,.050),(.01,.070,.074,.026),(.075,.096,.098,.004),(.145,.098,.096,-.004),(.215,.086,.082,0),(.265,.076,.072,0),(.31,.074,.070,0)],36); une([loft('Ct',T,ve,g.cu,44)],'CoT',ve,g.cu,.0055,4)
        g.ca=vac('CoCa',(0,-.004,.27),g.cu); g.h=vac('CoH',(0,0,.095),g.ca); esfera('CoCb',(0,0,0),(g.A,g.B,g.C_),vc,g.h,nu=56,nv=36)
        go=G('Gorg'); P=go.nd('ShaderNodeTexCoord').outputs['Object']; w=go.nd('ShaderNodeTexVoronoi',{'Vector':P,'Scale':70}); q=go.eje(w.outputs['Color'],0); go.fin(go.mz(q,'#0aa6b4','#3cf0d0'),.22,go.bu(go.rg(w.outputs[0],0,.75,1,0),.7,.006),.75,Coat_Weight=.5)
        co=[(.082*cs(a),.044*sn(a)-.012*cs(a)**2) for a in np.linspace(0,tau,48,endpoint=False)]; g.parche('Gorg',co,(0,-.074),.004,go.m)
        g.oj=Ojos(g.h,[(s,s*.060,g.sf(s*.060,.018)+.020,.018) for s in(-1,1)],.050,vc,g.osc); g.cejas=[]
        for s in(-1,1): o=vac('CejC',(s*.062,g.sf(s*.062,.084)-.005,.084),g.h); tubo('Cj',[(q*.036,.010*q*q,.008*(1-q*q)) for q in np.linspace(-1,1,7)],[.003,.007,.0095,.010,.0095,.007,.003],g.osc,o,nr=24,nu=10); g.cejas.append((s,o,V(o.location)))
        tubo('PicA',[(0,-.095,-.020),(0,-.135,-.021),(0,-.24,-.026),(0,-.345,-.040)],[.022,.0155,.0105,.0035],ne,g.h,nr=40,nu=16); g.pb=vac('PicV',(0,-.100,-.030),g.h); tubo('PicB',[(0,.006,-.002),(0,-.035,-.003),(0,-.13,-.008),(0,-.225,-.019)],[.018,.0125,.0085,.003],ro,g.pb,nr=36,nu=14)
        for s in(-1,1): esfera('RubC',(s*.098,g.sf(s*.098,-.030)+.006,-.030),(.020,.009,.013),rubor('RubPu','#ff7fb0'),g.h,(0,0,R(s*50)))
        estrella(.023,mat('Lucero','#ffc21f',.3,coat=.6),g.h,(0,g.sf(0,.080)-.002,.080),(R(28),0,0),.006)
        for i,(an,L,at) in enumerate(((-26,.066,-14),(-8,.092,-6),(12,.086,-8),(30,.060,-16))): f=vac('CopC',(.008*an/20,.010,.110),g.h); f.rotation_euler=(R(at-6),R(an),0); pluma((0,0,0),(0,0,1),(0,-1,0),L,.014,g.vio,f,-.25,.45)
        def sup(x,z): z=max(z,.02); rx=np.interp(z,[q[0] for q in T],[q[1] for q in T]); ry=np.interp(z,[q[0] for q in T],[q[2] for q in T]); return -ry*math.sqrt(max(0,1-min(1,(x/rx))**2))-.004
        panoleta(g.cu,.245,.086,.082,.100,sup,0,1.05); g.v=[]
        # alas de vuelo: giran sobre el hombro
        g.AL={}
        for s in(-1,1):
            p=vac('AlaP',(s*.074,.018,.205),g.cu); g.AL[s]=p
            for k in range(9): q=k/8; an=R(4+62*q); L=.36-.155*q; pluma((s*(.02+.055*(1-q)),.004*k,0),(s*cs(an),sn(an)*.95,-.02*q),(0,-.25,1),L,.021,g.al1,p,.10,.6)
            for k in range(6): q=k/5; an=R(16+58*q); pluma((s*.015,.006*k-.006,.010),(s*cs(an),sn(an),0),(0,-.2,1),.150-.03*q,.022,g.al2,p,.08)
            for k in range(4): q=k/3; an=R(18+50*q); pluma((s*.008,.004*k-.008,.018),(s*cs(an),sn(an),0),(0,-.2,1),.085,.020,vc,p,.08)
            tubo('HuC',[(-s*.012,0,.004),(s*.05,-.004,.010),(s*.105,.0,.006)],[.026,.018,.008],vc,p)
        # alas plegadas
        g.PL=vac('AlasPl',(0,0,0),g.cu)
        for s in(-1,1):
            for k in range(5): pluma((s*(.088+.003*k),.010+.012*k,.205-.012*k),(-s*.16,.52,-1),(s,.25,.1),.275-.022*k,.020,g.al1,g.PL,.05,.6)
            for k in range(5): pluma((s*(.096+.002*k),-.012+.014*k,.215-.006*k),(-s*.05,.35,-1),(s,.1,.1),.130,.022,g.al2,g.PL,.05)
            for k in range(3): pluma((s*.100,-.012+.016*k,.222),(-s*.02,.25,-1),(s,0,.1),.075,.022,vc,g.PL,.05)
        for i,(x,L) in enumerate(((-.030,.17),(-.016,.15),(0,.135),(.016,.15),(.030,.17))): pluma((x,.055,.0),(x*4,.62,-1),(0,-1,-.6),L,.017,mat('ColaC','#7a4a24',.35,coat=.5) if i%2 else g.al2,g.cu,.05)
        for s in(-1,1): g.PT=getattr(g,'PT',[])+[tubo('PaC',[(s*.030,-.006,.020),(s*.032,-.012,-.040),(s*.032,-.016,-.070)],[.012,.008,.008],g.pa,g.cu,nr=10,nu=8)]+[tubo('DeC',[(s*.032,-.016,-.068),(s*.032+.018*sn(a),-.016-.026*cs(a),-.069),(s*.032+.024*sn(a),-.016-.036*cs(a),-.076)],[.0075,.0065,.002],g.pa,g.cu,nr=8,nu=6) for a in(-.6,0,.6,math.pi)]
        for p in g.AL.values(): p.rotation_mode='XYZ'
    def sf(g,x,z): return -g.B*math.sqrt(max(0,1-(x/g.A)**2-(z/g.C_)**2))
    parche=Robot.parche
    def pon(g,root=(0,0,0,0),lean=(0,0,0),cab=(0,0,0),mira=(0,0),par=0,lid=(0,0,0),ceja=(0,0),pico=0,vuela=0,t=0,f=None,amp=44,hz=9.7):
        g.root.location=root[:3]; g.root.rotation_euler=(0,0,R(root[3])); g.cu.rotation_euler=[R(q) for q in lean]; g.ca.rotation_euler=[R(q) for q in cab]; g.oj.pon(mira,par,lid); g.pb.rotation_euler=(R(1+15*pico),0,0)
        for s,o,l in g.cejas: o.location=l+V((0,0,ceja[0])); o.rotation_euler=(0,R(-(ceja[1]-14)*s),R(s*22))
        for o in g.PL.children: o.hide_render=bool(vuela)
        for s,p in g.AL.items():
            for o in p.children: o.hide_render=not vuela
            if vuela:
                fr_=lambda T: (R(-10),R(-s*(-12+amp*sn(tau*hz*T+.4))),R(s*10*cs(tau*hz*T+.4)))
                if f is None: p.rotation_euler=fr_(t)
                else:
                    if p.animation_data: p.animation_data_clear()
                    for d in(-1,-.5,0,.5,1): p.rotation_euler=fr_(t+d/24); p.keyframe_insert('rotation_euler',frame=f+d)
def _pierna_fina(g,s,q,M,e):
    T,z=g.pier[s]; (pie,pitch)=q; f=g.MR@V(pie); hip=M@V((s*.070,0,-.06)); to=f+(g.MR.to_3x3()@V((0,.012,.10))); fr=(g.MR.to_3x3()@V((0,-1,0))).normalized(); k=ik(hip,to,.35*e,.34*e,fr); T.pon([hip,(hip+k)/2,k,(k+to)/2,to],[.056*e,.054*e,.047*e,.045*e,.038*e]); z.location=f; z.scale=(e*.9,)*3; z.rotation_euler=(R(pitch),0,g.root.rotation_euler.z)
def novia():
    """la novia: sale del molde de Karla, con otro pelo y otra ropa"""
    import elenco; elenco.FR=.124; g=elenco.karla()
    for o in list(lib.S.collection.objects):
        if o.name.split('.')[0] in('Del','Tir','Lazo','Bols','ColaT','Liga','Oreja','OrejaD'): D.objects.remove(o,do_unlink=True)
    b=D.materials['Blusa'].node_tree; I=b.nodes['Principled BSDF'].inputs['Base Color']; [b.links.remove(l) for l in list(I.links)]; I.default_value=lin('#f6f1e4'); D.materials['JeanK'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=lin('#d8433f'); D.materials['BlusaC'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=lin('#d8433f'); pe=g.pelo
    L=[]
    for i in range(15):
        a=R(-8+196*i/14); x=.158*cs(a); y=.035+.150*sn(a); k=.5+.5*sn(i*2.3); L.append(tubo('Suelto',[(x*.82,y*.86,.10),(x*1.06,y*1.08,.0),(x*1.12+.010*sn(i),y*1.12+.010,-.14),(x*1.10+.018*sn(i*1.7),y*1.10+.018,-.26),(x*.98,y*1.02,-.345-.03*k)],[.030,.040,.040,.033,.006],pe,g.h,nr=30,nu=12))
    une(L,'PeloSuelto',pe,g.h,.0055,4)
    for s,o,l in g.cejas: l.y+=g.sup(l.x,l.z-.010)-g.sup(l.x,l.z); l.z-=.010
    g.c['ceja_max']=.008
    fa=mat('FaldaN','#d8433f',.8,bump=.12,bumpe=110); loft('FaldaN',suaviza([(-.44,.262,.242,0),(-.40,.264,.244,0),(-.28,.232,.212,0),(-.16,.196,.172,0),(-.08,.170,.144,0),(-.01,.152,.128,0),(.01,.146,.122,0)],20),fa,g.pe,48,tapa=False); D.materials['JeanK'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=lin('#c58a63')
    g._pierna=lambda s,q,M,e:_pierna_fina(g,s,q,M,e)
    esfera('FlorN',(.120,-.075,.125),(.030,.020,.030),mat('FlorN','#ffd23c',.5),g.h); [esfera('FlorNp',(.120+.030*cs(a),-.086,.125+.030*sn(a)),(.018,.010,.018),mat('FlorNp','#ffffff',.6),g.h) for a in np.linspace(0,tau,5,False)]
    return g
def domingo(g):  # don Chepe con guayabera blanca
    b=D.materials['Cuadros'].node_tree; I=b.nodes['Principled BSDF'].inputs['Base Color']; [b.links.remove(l) for l in list(I.links)]; I.default_value=lin('#f3f0e6'); D.materials['CuelloCh'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=lin('#fbf8ef'); D.materials['PunoCh'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=lin('#fbf8ef')
    for o in list(lib.S.collection.objects):
        if o.name.split('.')[0]=='Remiendo': D.objects.remove(o,do_unlink=True)
def ramo(e=1):
    p=vac('Ramo'); p.scale=(e,)*3; pa=mat('PapelR','#e9d8b4',.8,bump=.3,bumpe=40); loft('Pap',[(-.17,.018,.018,0),(-.05,.045,.04,0),(.05,.095,.085,0),(.085,.115,.10,0)],pa,p,22,tapa=False); ve=mat('HojR','#3f7a2c',.6); g=random.Random(4); toro('LazR',(0,0,-.06),.044,.010,mat('LazR','#d8433f',.5),p)
    for i in range(13):
        a=i*2.4; r=.028*math.sqrt(i); c=V((r*cs(a),r*sn(a),.13-.25*r+g.uniform(-.012,.012))); m=mat('Fl%d'%(i%4),('#e23b4e','#ffc531','#f7f3ea','#e86aa6')[i%4],.55); tubo('Tal',[(0,0,-.10),c],.005,ve,p)
        for k in range(7): b=tau*k/7; esfera('Pe',c+V((.024*cs(b),.024*sn(b),.004)),(.018,.018,.009),m,p,(R(20*sn(b)),R(-20*cs(b)),0),nu=10,nv=7)
        esfera('Ce',c+V((0,0,.010)),.013,mat('FlC','#a8641c',.7),p,nu=10,nv=7)
    for i in range(9): a=tau*i/9; tubo('HoR',[(.05*cs(a),.05*sn(a),.02),(.12*cs(a),.12*sn(a),.10),(.16*cs(a),.16*sn(a),.12)],[.012,.022,.002],ve,p,nr=8,nu=6)
    return p
