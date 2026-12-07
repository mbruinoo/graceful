"""Search 'rotation designs' for a top block with E legs of length 2, O of length 3 at offset m (ranks).
Layout: T3 = [t0+1, t0+O] (odd tips, an interval), F = [R+1, R+k] (first labels, top).
Sources Src = [1,R] minus T3 are cut into up to 3 intervals, each mapped onto an F-interval by the doubling
rotation (odd sizes): consecutive differences centred at (centre of image - centre of source).
R1: valleys V (in [1,t0]) -> T3 with differences an interval J of size O, V = (t0-j0-O) + S where S is
the sum set of a permutation of [1,O] with distinct sums (compact: rotation / CP(h,1)).
Prints designs whose difference intervals tile [m+1, m+R]."""
import sys
from itertools import permutations
def compactS(O):
    return ((O+3)//2, (3*O+1)//2) if O % 2 else (O//2+1, 3*O//2+1)
def scan(m, E, O, maxpieces=3, first=False):
    k=E+O; R=E+2*O; out=[]
    smin,smax=compactS(O)
    for t0 in range(O, k+1):
        src=[(1,t0)] if t0>0 else []
        if t0+O<R: src.append((t0+O+1,R))
        # cut each source interval into odd pieces; total pieces <= maxpieces
        def cuts(a,b,np):
            L=b-a+1
            if np==1:
                if L%2==1: yield [(a,b)]
                return
            for s in range(1,L,2):
                for rest in cuts(a+s,b,np-1): yield [(a,a+s-1)]+rest
        allpieces=[]
        def gen(i,acc):
            if i==len(src):
                allpieces.append(acc); return
            a,b=src[i]
            for np in range(1,maxpieces+1):
                for c in cuts(a,b,np): gen(i+1,acc+c)
        gen(0,[])
        for pcs in allpieces:
            if len(pcs)>maxpieces: continue
            sizes=[b-a+1 for a,b in pcs]
            for perm in permutations(range(len(pcs))):
                # F blocks in order perm: F gets pieces in that order
                pos=R+1; ivs=[]
                for q in perm:
                    a,b=pcs[q]; s=sizes[q]
                    cs=(a+b)/2; cf=pos+(s-1)/2
                    d=cf-cs; ivs.append((d-(s-1)/2, d+(s-1)/2)); pos+=s
                ivs.sort()
                # find gap of size O for J
                full=[iv for iv in ivs]
                lo=m+1; ok=True; J=None
                for (x,y) in full:
                    if x==lo: lo=y+1; continue
                    if J is None and x==lo+O: J=(lo,lo+O-1); lo=y+1; continue
                    ok=False; break
                if not ok: continue
                if J is None:
                    if lo+O-1==m+R: J=(lo,m+R)
                    else: continue
                elif lo!=m+R+1: continue
                j0=J[0]
                vlo=t0-j0-O+smin; vhi=t0-j0-O+smax
                if vlo>=1 and vhi<=t0:
                    # V must avoid nothing else: V subset [1,t0] subset Src OK
                    out.append((t0,[pcs[q] for q in perm],J))
                    if first: return out
    return out
if __name__=="__main__":
    m,E,O=map(int,sys.argv[1:4]); mp=int(sys.argv[4]) if len(sys.argv)>4 else 3
    res=scan(m,E,O,mp)
    print(len(res))
    for r in res[:20]: print(r)
