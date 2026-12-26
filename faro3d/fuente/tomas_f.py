import sys,glob,importlib
from motor_f import *
for q in sorted(glob.glob('tomas[0-9]_f.py')): importlib.import_module(q[:-3])
if __name__=='__main__': base3.main()
