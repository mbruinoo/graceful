# For every placement of K legs of 3 reachable leg by leg from the zigzag: which next leg lengths 1..LMAX does it accept?
#   python3 accept.py K LMAX
import sys
K,LM=int(sys.argv[1]),int(sys.argv[2]); sys.argv=['x','3','0']
src=open('stuck.py').read().split("zig=tuple")[0]
from collections import Counter
def ins_for(Lx):
    g={}; exec(src.replace("L=int(sys.argv[1])","L=%d"%Lx),g); return g['inserts']
I={l:ins_for(l) for l in range(1,LM+1)}
lev=[((3,1,2),)]
for k in range(2,K+1): lev=sorted(set(g for f in lev for g in I[3](f)))
c=Counter()
for f in lev:
    acc=tuple(l for l in range(1,LM+1) if I[l](f)); c[acc]+=1
for a,n in sorted(c.items()): print(n,'placements accept lengths',a)
