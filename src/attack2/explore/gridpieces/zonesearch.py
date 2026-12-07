"""Search tops configurations for (L,2^k): k legs 0 -> m-t -> c (t=0..k-1), holes c chosen from
windows around zone points z*m (z from a list), at one large m in each residue class mod d.
Shadows by the Spiral Lemma's facing rule in O(k^2). Hits are then re-verified from the definition
over a range of L as affine families (holes c = z*m + offset, offsets fixed)."""
import sys, itertools
from fractions import Fraction as F
from spiral import spiral
from check import check_deal
def shadows(M, C):
    # X = [0..M] minus C (tops are above M and face 0: balanced, ignored here)
    Cs=sorted(C); n=M+1-len(Cs); N=n-1; nlo=(N+2)//2
    def kth_small(i):     # i-th smallest (0-based) element of X
        y=i
        for c in Cs:
            if c<=y: y+=1
        return y
    def kth_large(j):     # j-th largest (1-based)
        y=M-(j-1)
        for c in reversed(Cs):
            if c>=y: y-=1
        return y
    maxLo=kth_small(nlo-1); minHi=kth_small(nlo)
    out=[]
    for h in Cs:
        if h<maxLo:
            j=h-sum(1 for c in Cs if c<h); f=kth_large(j)
        elif h>minHi:
            j=(M-h)-sum(1 for c in Cs if c>h); f=kth_small(j)
        else: f=maxLo
        out.append(abs(f-h))
    return out
def matchable(m,C,sh):
    # need bijections hole i -> top t_i and hole i -> shadow value with m - t_i - C[i] = that shadow
    k=len(C); S=set(sh)
    opts=[[t for t in range(k) if (m-t-C[i]) in S] for i in range(k)]
    if any(not o for o in opts): return None
    # assignment must also use each shadow once: shadow value determines t given i, and t's distinct
    # and values m-t-C[i] distinct (shadows distinct) -> DFS
    best=[None]
    def dfs(i,usedt,usedv,acc):
        if i==k: best[0]=tuple(acc); return True
        for t in opts[i]:
            v=m-t-C[i]
            if t in usedt or v in usedv: continue
            usedt.add(t); usedv.add(v); acc.append(t)
            if dfs(i+1,usedt,usedv,acc): return True
            usedt.discard(t); usedv.discard(v); acc.pop()
        return False
    return best[0] if dfs(0,set(),set(),[]) else None
def search(k,d,zones,W,s,P=400):
    m=d*P+s; M=m-k; hits=[]
    cands=sorted({int(z*m)+o for z in zones for o in range(-W,W+1)})
    for C in itertools.combinations(cands,k):
        C=list(C); sh=shadows(M,C)
        if len(set(sh))<k: continue
        perm=matchable(m,C,sh)
        if perm: hits.append((C,perm))
    return m,hits
def verify(k,d,s,C,perm,m0,Lmax=1500):
    p0=(m0-s)//d; offs=[c-(c*1)//1 for c in C]
    # express c = a*p + b with a = round(c/p0)... use zone slope: c ~ z*m -> a = z*d
    fam=[]
    for c in C:
        z=F(round(F(c,m0)*d),d); a=z*d; b=c-a*p0; fam.append((a,b))
    good=[]
    for p in range(1,(Lmax+k*2)//d):
        m=d*p+s; L=m-2*k
        if L<1: continue
        short=[[m-perm[i], int(a*p+b)] for i,(a,b) in enumerate(fam)]
        H={v for l in short for v in l}
        if len(H)!=2*k or min(H)<1: continue
        dl=[spiral(m,H)[1:]]+short
        if check_deal(dl,[L]+[2]*k)[0]: good.append(L)
    return fam,good
if __name__=="__main__":
    k=int(sys.argv[1]); d=int(sys.argv[2]); W=int(sys.argv[3])
    zones=[F(x) for x in sys.argv[4].split(',')]
    for s in range(d):
        m,hits=search(k,d,zones,W,s)
        best=None
        for C,perm in hits:
            fam,good=verify(k,d,s,C,perm,m)
            if good and (best is None or min(good)<best[2]):
                best=(fam,perm,min(good),len(good))
        print(f"k={k} m={d}p+{s} (L={d}p+{s}-{2*k}): {len(hits)} hits; best family:", best)
