# Corollary rule ZB ("interlaced block chain"), explicit: zigzag on l1 (interlaced at gap g=floor(l1/2));
# each next leg L is inserted as one block at the current gap g, labelled by an alpha-labelled path of P_L
# (low side = lowest floor(L/2) block labels) whose high-side END carries absolute label L; new gap g += floor(L/2).
# Needs g <= ceil(L/2)-1 at every step.  Alpha paths found by DFS (largest-length-first).
import sys
from ins import zig,check
sys.setrecursionlimit(10000)
def alpha_path(L,r):
    h=L//2; p=[r]; used={r}; ds=set()
    def rec():
        if len(p)==L: return True
        last=p[-1]
        for d in range(L-1,0,-1):
            if d in ds: continue
            for v in (last+d,last-d):
                if 0<=v<L and v not in used and (v<h)!=(last<h):
                    p.append(v); used.add(v); ds.add(d)
                    if rec(): return True
                    p.pop(); used.discard(v); ds.discard(d)
        return False
    return p if rec() else None
def build(legs):
    legs=sorted(legs); f=zig(legs[0]); g=legs[0]//2
    for L in legs[1:]:
        r=L-g-1
        if not (L//2<=r<=L-1): return None,'gap condition fails at leg %d (g=%d)'%(L,g)
        p=alpha_path(L,r)
        if p is None: return None,'no alpha path L=%d end %d'%(L,r)
        P=lambda v: v+(L if v>g else 0)
        f=[[P(v) for v in l] for l in f]+[[g+1+x for x in p]]; g=g+L//2
    check(f); return f,'ok'
if __name__=='__main__':
    for s in sys.argv[1:]:
        legs=[int(x) for x in s.split(',')]; f,msg=build(legs); print(legs,'n=%d'%(sum(legs)+1),msg)
