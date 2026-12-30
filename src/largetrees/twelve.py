"""The twelve three-leg spiders without an alpha-labelling with 0 on the centre: each has a graceful labelling with 0 on the centre.
So the six-leg result does not need Panpa, Imnang and Wasuanankul. python3 twelve.py (seconds); every labelling is tested from the definition."""
import sys
T=[(1,2,2),(2,2,2),(2,2,3),(2,2,4),(2,2,6),(2,3,3),(2,4,4),(3,3,3),(3,4,4),(4,4,4),(4,4,5),(4,4,6)]
def solve(legs):
    par=[-1]
    for L in legs:
        p=0
        for _ in range(L): par.append(p); p=len(par)-1
    n=len(par); lab=[0]*n
    def rec(v,U,D):
        if v==n: return True
        for d in range(n-1,0,-1):
            if D>>d&1: continue
            for x in (lab[par[v]]+d,lab[par[v]]-d):
                if 0<=x<n and not U>>x&1:
                    lab[v]=x
                    if rec(v+1,U|1<<x,D|1<<d): return True
        return False
    if not rec(1,1,0): return None
    assert sorted(lab)==list(range(n)) and lab[0]==0 and sorted(abs(lab[v]-lab[par[v]]) for v in range(1,n))==list(range(1,n))
    return lab
bad=0
for t in T:
    r=solve(t); bad+=r is None; print(t,'centre 0:',r)
print('ALL PASSED' if not bad else 'MISSING %d'%bad)
