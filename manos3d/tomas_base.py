from mundo_s import *
def negro_(k=.74):
    n='neg%.2f'%k
    if n not in G.m:
        m=D.materials.new('Neg'); G.m[n]=m; m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); a=N.new('ShaderNodeBsdfTransparent'); b=N.new('ShaderNodeEmission'); b.inputs[0].default_value=(.004,.006,.02,1); x=N.new('ShaderNodeMixShader'); x.inputs[0].default_value=k; K.new(a.outputs[0],x.inputs[1]); K.new(b.outputs[0],x.inputs[2]); K.new(x.outputs[0],o.inputs[0])
    return G.m[n]
def paso(t,v=2.6,al=1.,la=.34):
    """piernas de quien corre: pies y rodillas"""
    P=[];Q=[]
    for i,k in enumerate((-1,1)): h=t*v*tau+(0 if i==0 else math.pi); u=max(0,math.sin(h)); P.append((k*.13,-.06-la*math.cos(h)*(1 if math.cos(h)>0 else .8),.40*al*u)); Q.append((k*.14,-.14-.28*al*u,.44+.30*al*u))
    return dict(pies=tuple(P),rod=tuple(Q)),.07*abs(math.cos(t*v*tau))
def polvo(p,q,d=.5,g=2.4,a=0.):
    """nubecita que se abre y se encoge"""
    if not 0<q<d: p.scale=(0,0,0); return
    e=1+g*sal(0,d*.8,q); h=(1-sua(d*.2,d,q)); p.scale=(e,e,1+.4*q/d)
    for o in p.children:
        if 'e0' not in o: o['e0']=list(o.scale)
        o.scale=[x*h/k+1e-4 for x,k in zip(o['e0'],(e,e,1+.4*q/d))]
