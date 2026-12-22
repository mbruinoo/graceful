# arms.py NMAX [D [NMIN]]: v with D arms (default 3); arm(k) = path of k nodes with one leaf on each, two on the last; arm(0) = a leaf.  All multisets, NMIN to NMAX nodes
import sys
from itertools import combinations_with_replacement as C
M=int(sys.argv[1]);D=int(sys.argv[2]) if len(sys.argv)>2 else 3;L=int(sys.argv[3]) if len(sys.argv)>3 else 1
def arm(k): return '()' if k==0 else '('+'()'+arm(k-1)+')'
for n in range(L,M+1):
    s=n-1-D
    if s<0 or s%2: continue
    for q in C(range(s//2+1),D):
        if sum(q)==s//2: print('('+''.join(sorted(map(arm,q),reverse=True))+')',','.join(map(str,q)))
