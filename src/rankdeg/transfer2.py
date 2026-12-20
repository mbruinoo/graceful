"""For every realised nonincreasing b, every sorted unit transfer b -> b' = b - e_i + e_j (i<j):
max over realisations t of b of (min L1 distance from t to a realisation of b').  Histogram.
Also the same for rod-moves restricted to: change at most two rods.   python3 transfer2.py M"""
import sys
from explore import realised
for M in range(4,int(sys.argv[1])+1):
    R=realised(M); hist={}; worst=None; rods={}
    for b in R:
        if not all(b[k]>=b[k+1] for k in range(M-1)): continue
        for i in range(M):
            for j in range(i+1,M):
                bp=list(b); bp[i]-=1; bp[j]+=1; bp=tuple(bp)
                if bp[i]<0 or not all(bp[k]>=bp[k+1] for k in range(M-1)): continue
                Tp=R[bp]
                for t in R[b]:
                    best=min(Tp,key=lambda tp:sum(abs(x-y) for x,y in zip(t,tp)))
                    dm=sum(abs(x-y) for x,y in zip(t,best))
                    nr=min(sum(1 for x,y in zip(t,tp) if x!=y) for tp in Tp)
                    hist[dm]=hist.get(dm,0)+1; rods[nr]=rods.get(nr,0)+1
                    if worst is None or dm>worst[0]: worst=(dm,b,bp,t,best)
    print(M,'L1 hist over (pair, realisation of b)',dict(sorted(hist.items())),'| rods changed',dict(sorted(rods.items())))
    print('   worst',worst)
