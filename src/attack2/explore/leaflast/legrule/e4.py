# E4: greedy builds where every old gap receives at most CAP new labels ("sprinkled" inserts).
#   python3 e4.py CAP K N CNT TL [rngseed]
import sys,time,random
from ins import *
CAP,K,N,C,TL=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])
rng=random.Random(int(sys.argv[6]) if len(sys.argv)>6 else 1); tally={}
def cap(md,n,y,pos,M):
    for x in n: md.Add(x<=CAP)
for _ in range(C):
    legs=randlegs(K,N,rng); t=time.time(); res=None
    for seed in range(2):
        f=zig(legs[0]); ok=True
        for L in legs[1:]:
            r,g,nn=insert(f,L,TL=TL,seed=seed,extra=cap)
            if g is None: ok=False; why='%s at leg %d (m=%d)'%(r,L,sum(map(len,f))); break
            f=g
        if ok: res='yes (seed %d)'%seed; break
    if res is None: res='FAIL: '+why
    k=res.split()[0]; tally[k]=tally.get(k,0)+1
    print(legs,res,'%.0fs'%(time.time()-t),flush=True)
print('CAP=%d K=%d N=%d:'%(CAP,K,N),tally)
