# Interval model of Lemma 21.11: a skew shape = multiset of intervals [l,r) of cells with
# no strict nesting (l1<l2, r2<r1).  Coverage of each cell = column height (P), lengths = rows (N).
# Solver: cells left to right.  Options: unimodal heights.
import sys
from functools import lru_cache
from collections import Counter

def solve(P, N, unimodal=False):
    P=Counter(P); N=Counter(N)
    Pv=sorted(P); Nv=sorted(N)
    alpha=sum(P.values())
    sys.setrecursionlimit(10000)
    @lru_cache(None)
    def go(j, pend, pc, nc, phase, last):
        # pend: sorted tuple of ends (absolute) of open intervals with end > j
        if j==alpha:
            return () if (not pend and sum(pc)==0 and sum(nc)==0) else None
        cover=len(pend)
        mx=max(pend) if pend else j
        # choose a multiset of new interval lengths starting at j; heights = cover+k
        res=None
        def rec(idx, nc_l, new_ends):
            nonlocal res
            h=cover+len(new_ends)
            if h>=1 and h in Pv:
                pi=Pv.index(h)
                ok_uni=True; ph=phase
                if unimodal:
                    if phase==0 and h<last: ph=1
                    if phase==1 and h>last: ok_uni=False
                if pc[pi]>0 and ok_uni:
                    pc2=list(pc); pc2[pi]-=1
                    np_=tuple(sorted([e for e in pend if e>j+1]+[e for e in new_ends if e>j+1]))
                    r=go(j+1,np_,tuple(pc2),tuple(nc_l),ph,h)
                    if r is not None:
                        res=((h,tuple(e-j for e in new_ends)),)+r; return True
            for t in range(idx,len(Nv)):
                if nc_l[t]>0:
                    e=j+Nv[t]
                    if e<mx or e>alpha: continue
                    nc2=list(nc_l); nc2[t]-=1
                    if rec(t,nc2,new_ends+[e]): return True
            return False
        rec(0,list(nc),[])
        return res
    return go(0,(),tuple(P[v] for v in Pv),tuple(N[v] for v in Nv),0,0)

if __name__=="__main__":
    uni='uni' in sys.argv
    for l in sys.stdin:
        x=list(map(int,l.split()))[1:]
        P=[v for v in x if v>0]; N=[-v for v in x if v<0]
        r=solve(P,N,uni)
        print('YES' if r else 'NO', l.strip(), r if r else '')
