# E3: greedy builds (zigzag on shortest leg, legs inserted in increasing order), each insert restricted to at most B
# blocks of new labels (any walk).  Up to 3 seeds per spider.   python3 e3.py B K N CNT TL [rngseed]
import sys,time,random
from ins import *
B,K,N,C,TL=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])
rng=random.Random(int(sys.argv[6]) if len(sys.argv)>6 else 1); tally={}
for _ in range(C):
    legs=randlegs(K,N,rng); t=time.time(); res=None
    for seed in range(3):
        f=zig(legs[0]); ok=True
        for L in legs[1:]:
            r,g,nn=insert(f,L,TL=TL,seed=seed,maxblocks=B)
            if g is None: ok=False; why='%s at leg %d'%(r,L); break
            f=g
        if ok: res='yes (seed %d)'%seed; break
    if res is None: res='FAIL: '+why
    k=res.split()[0]; tally[k]=tally.get(k,0)+1
    print(legs,res,'%.0fs'%(time.time()-t),flush=True)
print('B=%d K=%d N=%d:'%(B,K,N),tally)
