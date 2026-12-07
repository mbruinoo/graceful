"""Extract affine families from enumerated deals of (L, 2^k) and test them.
A family: each short leg (a, c) with a = al_a*m + be_a, c = al_c*m + be_c (m = L+2k),
long leg = spiral over [0..m] minus the short labels."""
import sys, collections
from fractions import Fraction as F
from spiral import spiral
from check import check_deal
ALPHAS=[F(0),F(1,3),F(1,2),F(2,3),F(1)]
def rep(v,m):
    best=min(ALPHAS,key=lambda a: abs(v-a*m))
    return (best, v-best*m)
def build(fam,k,L):
    m=L+2*k; legs=[]
    for (aa,ba),(ac,bc) in fam:
        a=aa*m+ba; c=ac*m+bc
        if a.denominator!=1 or c.denominator!=1: return None
        legs.append([int(a),int(c)])
    H={v for l in legs for v in l}
    if len(H)!=2*k or min(H)<1 or max(H)>m: return None
    s=spiral(m,H)
    deal=[s[1:]]+legs
    if len(s)-1!=L: return None
    ok,_=check_deal(deal)
    return deal if ok else None
def load(fn,k):
    fams=collections.Counter()
    for line in open(fn):
        if '|' not in line: continue
        L=int(line.split()[0]); legs=[list(map(int,p.split())) for p in line.split('|')[1:]]
        if sorted(map(len,legs))!=sorted([L]+[2]*k): continue
        m=L+2*k
        fam=tuple(sorted((rep(a,m),rep(c,m)) for a,c in [l for l in legs if len(l)==2]))
        fams[fam]+=1
    return fams
if __name__=="__main__":
    fn=sys.argv[1]; k=int(sys.argv[2]); L1,L2=int(sys.argv[3]),int(sys.argv[4])
    fams=load(fn,k)
    good=[]
    for fam,cnt in fams.items():
        if cnt<2: continue
        ok=[L for L in range(L1,L2+1) if build(fam,k,L)]
        if len(ok)>=(L2-L1)//12: good.append((fam,ok))
    print(len(fams),"families seen,",len(good),"recurring")
    cover=collections.defaultdict(list)
    for fam,ok in good:
        for L in ok: cover[L].append(fam)
    miss=[L for L in range(L1,L2+1) if not cover[L]]
    print("uncovered L:",miss[:60], len(miss))
    import pickle; pickle.dump(good,open(f"fam{k}.pkl","wb"))
