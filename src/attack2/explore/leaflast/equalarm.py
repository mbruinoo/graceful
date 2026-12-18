# Equal-arm labelling of S(L^r) with the hub at 0 (K. Rhys, preprint 2026, Theorem 3.1 with offset s): leg i, distance j:
# L(i-1)+rho_j (j odd), L(r-i)+rho_j (j even), plus s; rho a graceful permutation of 1..L with rho_1 = L-s.
# Question: can it be taken apart one whole leg at a time (remove a leg, close the gaps, still graceful), down to one leg?
#   python3 equalarm.py L r
import sys
from itertools import permutations
L,r=int(sys.argv[1]),int(sys.argv[2])
def graceful(f):
    lab=sorted(v for l in f for v in l); m=len(lab)
    if lab!=list(range(1,m+1)): return False
    ds=[]
    for l in f:
        prev=0
        for v in l: ds.append(abs(v-prev)); prev=v
    return sorted(ds)==list(range(1,m+1))
def close(f,i):
    rest=[l for k,l in enumerate(f) if k!=i]; rank={v:t+1 for t,v in enumerate(sorted(v for l in rest for v in l))}
    return tuple(tuple(rank[v] for v in l) for l in rest)
def peel(f,memo={}):
    if len(f)==1: return [f]
    if f in memo: return memo[f]
    res=None
    for i in range(len(f)):
        g=close(f,i)
        if graceful(g):
            c=peel(g)
            if c: res=[f]+c; break
    memo[f]=res; return res
tot=ok=0; first=None
for s in [0]:
    for rho in permutations(range(1,L+1)):
        if rho[0]!=L-s or sorted(abs(a-b) for a,b in zip(rho,rho[1:]))!=list(range(1,L)): continue
        f=tuple(tuple((L*(i-1) if j%2==1 else L*(r-i))+rho[j-1]+s for j in range(1,L+1)) for i in range(1,r+1))
        assert graceful(f); tot+=1; c=peel(f)
        if c:
            ok+=1
            if not first: first=(s,rho,c)
print('S(%d^%d): %d equal-arm labellings (offset 0, all graceful paths ending at L); %d come apart leg by leg'%(L,r,tot,ok))
if first:
    print(' example: offset',first[0],'rho',first[1])
    for f in first[2]: print('   ',[list(l) for l in f])
