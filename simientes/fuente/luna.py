def luna(loc,r=3.,c='#fff3d8',e=5.):
    g=G('LunaM'); P=g.nd('ShaderNodeTexCoord').outputs['Object']; m=g.ma('ADD',g.ma('MULTIPLY',g.rg(g.ru(P,1.6,5,.6),.42,.62),.45),.55); em=g.nd('ShaderNodeEmission',{0:c,1:g.ma('MULTIPLY',m,e)}); g.t.links.new(em.outputs[0],g.o.inputs[0]); o=esfera('Luna',loc,r,g.m); o.visible_diffuse=False; return o
