"""Design scan 3: T3 = [k+1,R] top, F top.  Sources [1,k] cut into <= P odd intervals, each rotated (doubling) onto an
F-interval.  The F-differences form intervals; the gaps (<= 2) between them, total size O, are the odd-leg
differences J.  Each gap g is served by a sub-interval T of T3 (|T| = |g|) and valleys V_g = shift + S
(S = compact sum set of a permutation of [1,|g|]); the V_g must lie in [1,k] and be disjoint."""
import sys
from itertools import permutations
def compactS(O):
    if O == 0: return (0, -1)
    return ((O+3)//2, (3*O+1)//2) if O % 2 else (O//2+1, 3*O//2+1)
def cuts(a,b,np):
    L=b-a+1
    if np==1:
        if L%2: yield [(a,b)]
        return
    for s in range(1,L,2):
        for rest in cuts(a+s,b,np-1): yield [(a,a+s-1)]+rest
def scan(m,E,O,P=3,limit=5,G=3):
    k=E+O; R=E+2*O; out=[]
    for np in range(1,P+1):
        for pcs in cuts(1,k,np):
            for perm in permutations(range(np)):
                pos=R+1; ivs=[]
                for q in perm:
                    a,b=pcs[q]; s=b-a+1
                    d=(pos+(s-1)/2)-(a+b)/2
                    ivs.append((d-(s-1)/2,d+(s-1)/2)); pos+=s
                ivs.sort()
                gaps=[]; lo=m+1; ok=True
                for x,y in ivs:
                    if x<lo: ok=False; break
                    if x>lo: gaps.append((lo,x-1))
                    lo=y+1
                if not ok or lo>m+R+1: continue
                if lo<=m+R: gaps.append((lo,m+R))
                if len(gaps)>G or sum(g[1]-g[0]+1 for g in gaps)!=O: continue
                for order in permutations(range(len(gaps))):
                    t=k; Vr=[]; good=True
                    for gi in order:
                        g0,g1=gaps[gi]; sz=g1-g0+1
                        # tips t+1..t+sz, diffs g0..g1: v = (t - g0 - sz + 1) + i + pi~(i) ... shift so that S in [2,2sz]
                        smin,smax=compactS(sz)
                        sh=t+sz-g1-sz   # v_i = t + i - d ; d = g0-1+pi(i) ; v = t+i-g0+1-pi(i) = (t-g0+1-sz-1) + i + (sz+1-pi(i))
                        sh=t-g0-sz
                        vlo,vhi=sh+smin,sh+smax
                        if vlo<1 or vhi>k: good=False; break
                        Vr.append((vlo,vhi)); t+=sz
                    if good and all(x[1]<y[0] or y[1]<x[0] for i,x in enumerate(Vr) for y in Vr[i+1:]):
                        out.append(([pcs[q] for q in perm],gaps,order,Vr))
                        if len(out)>=limit: return out
    return out
if __name__=="__main__":
    m,E,O=map(int,sys.argv[1:4]); P=int(sys.argv[4]) if len(sys.argv)>4 else 3
    for r in scan(m,E,O,P): print(r)
