# uniq.py NMAX : (1) v with a leaves, a bare node u, a hub h with b leaves: exactly one labelling with v on 0 whenever b > a (twohub.py), against the rule in WRITEUP.md;  (2) that rule for all a, b.
import sys
from math import comb
from twohub import count
def rule(a,b): # h on slot h, u on slot k*h (k >= 2, or the mirror case never), k-2 leaves of h on 2h..(k-1)h, the other j below h in pairs z, h-z (and h/2)
    N=a+b+2;t=0
    for h in range(1,N+1):
        for k in range(2,N//h+1):
            j=b-(k-2)
            if j<0 or j>h-1: continue
            if h%2: t+=comb((h-1)//2,j//2) if j%2==0 else 0
            else: t+=comb(h//2-1,j//2)
    return t
M=int(sys.argv[1])
bad=[(a,b) for a in range(1,M) for b in range(1,M) if a+b+3<=M and count(a,b)!=rule(a,b)]
print("rule = count for all a,b with at most",M,"nodes:",not bad,bad[:5])
print("rule gives 1 whenever b > a, a+b <= 300:",all(rule(a,b)==1 for a in range(2,150) for b in range(a+1,301-a)))
