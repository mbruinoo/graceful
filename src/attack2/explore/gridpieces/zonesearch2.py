"""Like zonesearch.py but with a fixed number of holes per zone: e.g. 2/3:3,2/5:1,4/5:1 (d=15)."""
import sys, itertools
from fractions import Fraction as F
from zonesearch import shadows, matchable, verify
k=int(sys.argv[1]); d=int(sys.argv[2]); W=int(sys.argv[3])
spec=[(F(a.split(':')[0]),int(a.split(':')[1])) for a in sys.argv[4].split(',')]
res=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else range(d)
for s in res:
    m=d*60+s; M=m-k; hits=[]
    pools=[itertools.combinations([int(z*m)+o for o in range(-W,W+1)],n) for z,n in spec]
    for parts in itertools.product(*[list(p) for p in pools]):
        C=sorted(c for part in parts for c in part)
        if len(set(C))<k: continue
        sh=shadows(M,C)
        if len(set(sh))<k: continue
        perm=matchable(m,C,sh)
        if perm: hits.append((C,perm))
    best=None
    for C,perm in hits[:40]:
        fam,good=verify(k,d,s,C,perm,m,Lmax=1200)
        if good and len(good)>=(1200//d)-5 and (best is None or min(good)<best[2]): best=(fam,perm,min(good),len(good))
    print(f"k={k} m={d}p+{s}: {len(hits)} hits; best", best and ([(str(a),str(b)) for a,b in best[0]],best[1],'valid from L=',best[2],'count',best[3]), flush=True)
