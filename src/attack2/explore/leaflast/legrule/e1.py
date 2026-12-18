# E1: greedy builds; at each insert minimise the number of blocks (gaps used). Print blocks per step.
import sys,time,random
from ins import *
K,N,C,TL=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4])
rng=random.Random(int(sys.argv[5]) if len(sys.argv)>5 else 1)
for _ in range(C):
    legs=randlegs(K,N,rng); f=zig(legs[0]); out=[]
    for L in legs[1:]:
        r,g,nn=insert(f,L,TL=TL,minimize=True)
        if g is None: out.append('FAIL(%s)'%r); break
        out.append('%s:%d%s'%(L,len(blocks(nn)),'' if r=='opt' else '?')); f=g
    print(legs,' '.join(out),flush=True)
