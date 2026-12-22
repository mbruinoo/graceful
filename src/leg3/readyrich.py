# READY WITH ENOUGH LEAVES.  p a child of v, at least floor(b/2) of its b children are leaves, everything else arbitrary.  python3 readyrich.py seed count k
import sys, random
from build import build, randtree, brackets, graceful
from swapcheck import sorted_gaps
seed,cnt,K=map(int,sys.argv[1:4]); rng=random.Random(seed); bad=tot=big=0
for _ in range(cnt):
    h=randtree(rng,rng.randint(1,K)); b=rng.randint(0,6); low=[]                 # the low children of p: any branches (a single node is a leaf)
    for _ in range((b+1)//2):
        t=randtree(rng,rng.randint(1,max(1,K//3)),'any'); off=len(h); t[1]=t[1]+[c for c in t[0] if c!=1]
        for i in t:
            if i: h[i-1+off]=[c-1+off for c in t[i]]
        low.append(off); h[0]=h[0]+[off]
    odd=b%2; mid=low.pop() if odd else None
    pos=build(h,last=mid); top=max(pos.values())
    g=top+1; x=2*top if odd else 2*g-1                         # odd: the child without a partner is on x/2 = g-1
    p=len(h); h[p]=[]; pos[p]=x
    if odd: h[0]=[c for c in h[0] if c!=mid]; h[p].append(mid)
    for r in low:                                              # r stays on its slot a, a new leaf goes to x-a
        h[0]=[c for c in h[0] if c!=r]; z=len(h); h[z]=[]; pos[z]=x-pos[r]; h[p]+=[r,z]
    h[0]=h[0]+[p]; N=max(pos.values()); E=brackets(h,pos,N); G=sorted_gaps(E); tot+=1; big=max(big,len(h))
    bad+= not graceful(E,N) or g not in G or g+G[g]!=x
print('trees %d (up to %d nodes besides leaves of v), not graceful or not ready at p: %d'%(tot,big,bad))
