# Rule CZ ("cut the zigzag"): write the zigzag path z_0=0, z_1=m, z_2=1, z_3=m-1, ... on labels 0..m
# (edge z_{i-1}z_i has length m-i+1).  Cut it into k segments; the first segment starts at 0 and is a leg;
# every other segment is hung from the centre 0 by one of its two ends.  Graceful iff the set of attaching
# labels equals the set of removed (cut) lengths.  Search over orders and orientations.
import sys,itertools
from functools import lru_cache
def z(i,m): return m-(i-1)//2 if i%2 else i//2
def solve(legs):
    legs=sorted(legs); m=sum(legs); k=len(legs)
    from collections import Counter
    for first in sorted(set(legs)):
        rest=list(legs); rest.remove(first)
        # DFS over remaining multiset, position pointer, multiset difference (cuts - attaches) as a Counter
        res=dfs(first+1,tuple(sorted(rest)),(),m)
        if res is not None: return [first]+list(res)
    return None
def dfs(pos,rest,bal,m):
    # bal: sorted tuple of (value,+1 cut / -1 attach) unmatched multiset represented as dict items
    if not rest:
        return () if not bal else None
    seen=set()
    for idx,L in enumerate(rest):
        if L in seen: continue
        seen.add(L)
        nr=rest[:idx]+rest[idx+1:]
        cut=m-pos+1
        for end in (0,1):
            att=z(pos,m) if end==0 else z(pos+L-1,m)
            d=dict(bal); 
            for v,s in ((cut,1),(att,-1)):
                d[v]=d.get(v,0)+s
                if d[v]==0: del d[v]
            # prune: an unmatched cut value c needs a later attach label; attach labels later are z at positions>pos+L-1..
            nb=tuple(sorted(d.items()))
            if len(nb)>2*len(nr): continue
            r=dfs(pos+L,nr,nb,m)
            if r is not None: return ((L,'first' if end==0 else 'last'),)+r
    return None
def labelling(sol,m):
    legs=[]; pos=sol[0]+1; legs.append([z(i,m) for i in range(1,pos)])
    for L,end in sol[1:]:
        seg=[z(i,m) for i in range(pos,pos+L)]; legs.append(seg if end=='first' else seg[::-1]); pos+=L
    return legs
if __name__=='__main__':
    from ins import check
    def parts(tot,k,mn=1):
        if k==1:
            if tot>=mn: yield (tot,)
            return
        for x in range(mn,tot//k+1):
            for r in parts(tot-x,k-1,x): yield (x,)+r
    K,N=int(sys.argv[1]),int(sys.argv[2]); tot=0; bad=[]
    for n in range(K+1,N+1):
        for legs in parts(n-1,K):
            tot+=1; s=solve(legs)
            if s is None: bad.append(legs)
            else: check(labelling(s,n-1))
    print('K=%d n<=%d: %d spiders, %d not cut-zigzag; first: %s'%(K,N,tot,len(bad),bad[:12]))
