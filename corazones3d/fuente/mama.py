"""La mamá de Ángel y Juanchi en versión lora."""
from criatura import *
import criatura, personajes
class Senora(Humano):
    def zapato(g,s):
        o=vac('ZapM'); su=mat('ChanM','#ef5f8f',.6); sb=mat('ChanMB','#fff0d8',.5); L=[loft('Pie',suaviza([(.012,.036,.086,-.038),(.034,.038,.086,-.034),(.056,.034,.058,-.012),(.085,.032,.039,.012),(.13,.035,.036,.014)],20),g.piel,o,26)]
        for i,x in enumerate((-.028,-.012,.003,.016,.028)): L.append(esfera('ded',(-x*s,-.120+.010*i-(.002 if i else 0),.026),(.0125 if i==0 else .0092,.020 if i==0 else .015,.012 if i==0 else .010),g.piel,o,nu=16,nv=10)); esfera('Una',(-x*s,-.136+.010*i,.033),(.0075 if i==0 else .005,.006,.004),mat('Una','#d8304f',.25,coat=.8),o,(R(35),0,0),12,8)
        une(L,'PieM',g.piel,o,.0032,4); loft('Suela',[(-.012,.044,.112,-.044),(-.008,.049,.117,-.044),(.008,.049,.117,-.044),(.012,.044,.112,-.044)],su,o,34,exp=.9)
        for q in(-1,1): tubo('Tira',[(-.017*s,-.106,.036),(q*.017-.006*s,-.080,.058),(q*.034,-.042,.048),(q*.044,-.010,.012)],[.006,.0095,.0095,.006],sb,o,nr=20,nu=8)
        esfera('FlorCh',(-.010*s,-.088,.066),(.016,.014,.010),mat('FlorCh','#ffd23c',.5),o); return o
    def _pierna(g,s,q,M,e):
        T,z=g.pier[s]; pie,pitch=q; f=g.MR@V(pie); hip=M@V((s*.088,0,-.10)); to=f+(g.MR.to_3x3()@V((0,.014,.105))); fr=(g.MR.to_3x3()@V((0,-1,0))).normalized()
        k=ik(hip,to,.31*e,.31*e,fr); d=to-k; T.pon([k+d*.25,k+d*.5,to],[.047*e,.045*e,.034*e]); z.location=f; z.scale=(e,)*3; z.rotation_euler=(R(pitch),0,g.root.rotation_euler.z+R(s*8)); m=k-hip; g.short[s].pon([hip-m*.10,hip+m*.35,hip+m*.75,k,k+d*.25,k+d*.46],[.092*e,.100*e,.090*e,.078*e,.074*e,.076*e])
def mama():
    c=dict(piel='#bd7f58',piel2='#8b5336',pelo='#2a1a15',pelo_ro=.45,pelo_coat=.25,iris='#4d2c17',iris2='#1f0f08',ancho=.182,fondo=.184,alto=.224,quijada=.06,menton=.020,cachete=.115,cuello=.060,nariz=(.027,.029,.024),nariz_c='#b87750',rubor='#dd6f5c',
        ojo_r=.049,ojo_x=.071,ojo_z=.012,ojo_alto=1.10,pest='#140b09',pestanas=1,ceja_w=.043,ceja_g=.0082,ceja_z=.092,boca_z=-.112,boca_w=.049,labio='#b8433f',labio_coat=.35,labio_g=.0062,
        hombro=(.168,.0,.392),brazo=(.232,.222),brazo_r=(.064,.050,.036),mano_e=.92,manos=tuple(FORMAS),
        torso=[(-.13,.190,.158,0),(-.10,.200,.166,-.002),(-.02,.196,.164,-.010),(.08,.176,.152,-.014),(.17,.174,.150,-.018),(.27,.186,.158,-.026),(.35,.180,.134,-.008),(.41,.146,.102,.010),(.455,.096,.080,.012),(.485,.070,.068,.006)],
        ropa=lambda:mat('BlusaM','#ffffff',.82,img='tex/flores.png',esc=(1,1),bump=.12,bumpe=150),manga='corta',puno=lambda:mat('BlusaMB','#fff0d8',.8),uvk=(2,1.7),piernas=True)
    c['pantalon']=lambda:mat('PielMama'); c['zapato']=lambda:mat('PielMama'); g=Senora('Mama',c); pe=g.pelo; ca=mat('CanasM','#8d8078',.5,coat=.2,bump=.2,bumpe=30)
    f=lambda x,y,z:max(sm(-.055,-.005,y)*sm(-.12,-.05,z),sm(.092,.128,z+.30*abs(x)))
    g.casco('PeloM',f,pe,.021)
    [D.objects.remove(o,do_unlink=True) for o in list(g.h.children) if o.name.startswith('Tabique')]
    # peinado hacia atrás con raya al lado, canas en las sienes y moño
    for s,x0,L_ in((-1,.030,((.0,.172,.185),(.07,.150,.170),(.125,.108,.120),(.165,.050,.030),(.170,.0,-.045))),(1,.030,((.0,.172,.185),(.045,.158,.172),(.105,.116,.130),(.158,.055,.045),(.168,.005,-.040)))):
        for k in range(4):
            q=k*.018; P=[]
            for j,(x,zf,z) in enumerate(L_):
                X=x0*(1-j/4)+s*x; Z=zf-.0+q*.9*(1-j/6); yy=g.sup(min(.165,abs(X))*(1 if X>0 else -1)*.98,min(.205,Z)*.96); P.append((X*(1+.02*k),(yy if j<3 else -.055+.035*k+.03*(j-3))-.006+q*.55,Z))
            tubo('Mech',P,[.012,.024,.027,.022,.008],ca if (k==1 or (k==2 and s<0)) else pe,g.h,nr=26,nu=12)
    mo=vac('MonoV',(0,.055,.262),g.h); mo.rotation_euler=(R(-22),0,0); g.mono=mo; esfera('Mono',(0,0,0),(.092,.086,.070),pe,mo); toro('MonoL',(0,0,-.052),.060,.014,mat('LigaM','#ef5f8f',.5),mo)
    for k in range(5): a0=tau*k/5; tubo('MonoM',[(.080*cs(a0+q*2.2)*(1-.45*q),.076*sn(a0+q*2.2)*(1-.45*q),-.020+.088*q) for q in np.linspace(0,1,7)],[.010,.020,.024,.024,.022,.016,.006],ca if k==1 else pe,mo,nr=30,nu=12)
    for s in(-1,1):
        toro('Arg',(s*.186,-.004,-.098),.021,.0040,mat('OroM','#eab13c',.2,metal=.95),g.h,(0,R(90),R(18*s)),nu=28,nv=8); esfera('ArB',(s*.187,-.004,-.074),.0065,mat('OroM'),g.h)
        g.arruga([(s*.064,-.070),(s*.078,-.092),(s*.080,-.114)],.0016); g.arruga([(s*.126,.020),(s*.140,.026)],.0016); g.arruga([(s*.127,.006),(s*.142,.004)],.0016)
    toro('CuM',(0,.004,.470),.072,.012,mat('BlusaMB'),g.pe,(R(10),0,0)); toro('Cadena',(0,-.030,.424),.088,.0032,mat('OroM'),g.pe,(R(38),0,0),nu=60,nv=8); esfera('Dije',(0,-.128,.374),(.010,.006,.013),mat('OroM'),g.pe)
    pa=mat('PantM','#2c3f63',.85,bump=.2,bumpe=130); loft('CaderaM',suaviza([(-.215,.150,.125,0),(-.19,.188,.160,0),(-.14,.196,.165,0),(-.10,.180,.150,0)],14),pa,g.pe,44); g.short={s:Tubo('Capri',pa,None,26,28,(1.5,1.6)) for s in(-1,1)}
    loft('OrillaM',[(-.142,.194,.162,0),(-.134,.203,.169,-.001),(-.116,.204,.170,-.002),(-.108,.200,.167,-.002)],mat('BlusaMB'),g.pe,40,tapa=False); return g
def mango(p=None,e=1):
    """mango maduro con una mordida y servilleta"""
    o=vac('Mango',(0,0,0),p); o.scale=(1.35*e,)*3; m=mat('MangoC','#ffb31f',.40,coat=.2); nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); r=nt.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=-.5; r.inputs[2].default_value=.9; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=lin('#ffb31f'); mx.inputs[7].default_value=lin('#e2542a'); nt.links.new(tc.outputs['Object'],s.inputs[0]); nt.links.new(s.outputs['X'],r.inputs[0]); nt.links.new(r.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[2],b.inputs['Base Color'])
    esfera('Man',(0,0,0),(.058,.046,.044),m,o,(0,R(-8),0)); esfera('Pulpa',(-.012,-.020,.020),(.040,.032,.030),mat('Pulpa','#ffc93a',.25,coat=.8,bump=.7,bumpe=55),o); tubo('Rab',[(.055,0,.010),(.070,0,.018)],[.006,.004],mat('Rab','#5a4326',.8),o); return o
def lora(e=1):
    """Juanchi vuelto lora: verde, frente amarilla, nuca dorada, puntas azules y rojas; misma pañoleta, estrella y ojos"""
    for n,c in(('GRojo','#2f9e3a'),('GAma','#d6382c'),('GAzul','#1d8a3c'),('GRojoO','#1c5f26'),('GBla','#ffd23c'),('GPico','#e9d2a4')): mat(n,c,.52,bump=.2,bumpe=55,ruido=.10 if n=='GRojo' else 0)
    G_=Guacamaya(e)
    return G_
