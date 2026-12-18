# Free doubling: even points 0,2,..,2k carry a graceful tree H with labels doubled.  Each odd point 2i+1 (i=0..k-1) is a
# new leaf hung from an even point 2j.  The construction is graceful iff the odd lengths |2i+1-2j| are 1,3,..,2k-1 once each.
# This condition does not involve H at all.  Count the hanging patterns and describe them.
import sys
from itertools import permutations
def patterns(k):
    out=[]
    def rec(i,used,cur):
        if i==k: out.append(tuple(cur)); return
        for j in range(k+1):
            L=abs(2*i+1-2*j)
            if L not in used:
                used.add(L); cur.append(j); rec(i+1,used,cur); cur.pop(); used.discard(L)
    rec(0,set(),[]); return out
for k in range(1,int(sys.argv[1])+1):
    P=patterns(k)
    alltop=sum(1 for p in P if all(j==k for j in p)); allzero=sum(1 for p in P if all(j==0 for j in p))
    spike=sum(1 for p in P if len(set(p))==k)       # at most one leaf per even point
    print('k=%d: %d hanging patterns; all from the top: %d; all from 0: %d; at most one leaf per point: %d'%(k,len(P),alltop,allzero,spike),flush=True)
    if k<=3:
        for p in P: print('     ',' '.join('%d<-%d'%(2*i+1,2*j) for i,j in enumerate(p)))
