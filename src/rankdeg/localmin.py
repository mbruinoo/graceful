"""Local search in rod space.  f(t) = sum_v |deg_t(v) - b_v|.  For a target nonincreasing graphical b, a
'stuck' t has f(t) > 0 and no move lowering f.  Moves: SINGLE = one rod +-1; PAIR = two rods each +-1.
Counts (b, t) stuck pairs over all t, for every nonincreasing graphical b.   python3 localmin.py M"""
import sys, itertools
from explore import realised, eg, deg
def f(t,b,M):
    return sum(abs(x-y) for x,y in zip(deg(t,M),b))
for M in range(3,int(sys.argv[1])+1):
    R=realised(M); T=[t for v in R.values() for t in v]
    B=[b for b in itertools.product(range(M),repeat=M) if all(b[k]>=b[k+1] for k in range(M-1)) and eg(b)]
    D={t:deg(t,M) for t in T}
    def nb1(t):
        for d in range(M-1):
            for s in (-1,1):
                x=t[d]+s
                if 0<=x<=M-1-d: yield t[:d]+(x,)+t[d+1:]
    s1=s2=0; ex1=ex2=None
    for b in B:
        F={t:sum(abs(x-y) for x,y in zip(D[t],b)) for t in T}
        for t in T:
            if F[t]==0: continue
            if any(F[u]<F[t] for u in nb1(t)): continue
            s1+=1; ex1=ex1 or (b,t,F[t])
            if any(F[w]<F[t] for u in nb1(t) for w in nb1(u)): continue
            s2+=1; ex2=ex2 or (b,t,F[t])
    print(M,'stuck for single moves',s1,ex1,'| stuck for up to two moves',s2,ex2)
