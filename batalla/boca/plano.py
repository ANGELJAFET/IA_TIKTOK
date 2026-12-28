def lin(h): h=h.lstrip('#'); return [((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2],16)/255 for i in(0,2,4))]
class Dib: CU=[0,0]
