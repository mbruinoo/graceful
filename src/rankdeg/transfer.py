"""Robin Hood route.  For every nonincreasing graphical b on M vertices and every unit transfer
b' = b - e_i + e_j (i < j, b' still nonincreasing), the least L1 distance between a shift-closed realisation
t of b and one t' of b'.  Also: is distance 2 (one rod shorter by one, one rod longer by one) always enough,
and is it enough from EVERY realisation of b (not just some)?   python3 transfer.py M"""
import sys, itertools
from explore import realised, eg
for M in range(3,int(sys.argv[1])+1):
    R=realised(M); hist={}; worst=None; every_fail=0; pairs=0
    seqs=[b for b in R if all(b[k]>=b[k+1] for k in range(M-1))]
    for b in seqs:
        for i in range(M):
            for j in range(i+1,M):
                bp=list(b); bp[i]-=1; bp[j]+=1; bp=tuple(bp)
                if bp[i]<0 or not all(bp[k]>=bp[k+1] for k in range(M-1)): continue
                if bp not in R: print('NOT REALISED',b,bp); continue
                pairs+=1
                dmin=min(sum(abs(x-y) for x,y in zip(t,tp)) for t in R[b] for tp in R[bp])
                hist[dmin]=hist.get(dmin,0)+1
                if worst is None or dmin>worst[0]: worst=(dmin,b,bp,R[b],R[bp])
                if not all(any(sum(abs(x-y) for x,y in zip(t,tp))<=2 for tp in R[bp]) for t in R[b]): every_fail+=1
    print(M,'transfer pairs',pairs,'min-distance histogram',dict(sorted(hist.items())),'| pairs where some realisation of b has no distance-2 neighbour',every_fail)
    if worst: print('   worst',worst[:3])
