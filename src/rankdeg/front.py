"""Front-vertex recursion.  In a shift-closed graph, N(0) = Diff(G) = {d : t_d >= 1}.  Deleting vertex 0 and
shifting gives a shift-closed graph on 1..M-1 using only differences in N(0).  F(b) = set of N(0) over
realisations of b.  Compare F(b) with the D of size b_0 for which the residual b''(D) (b_v - [v in D], v>=1)
is (a) graphical in any order, (b) nonincreasing and graphical.   python3 front.py M"""
import sys, itertools
from explore import realised, eg
for M in range(3,int(sys.argv[1])+1):
    R=realised(M); c=dict(eq_b=0,F_sub_b=0,F_sup_b=0,F_has_sorted=0,F_has_maxlex=0,tot=0); ex=None
    for b in R:
        if not all(b[k]>=b[k+1] for k in range(M-1)): continue
        c['tot']+=1
        F={tuple(d for d in range(1,M) if t[d-1]>=1) for t in R[b]}
        cand={}
        for D in itertools.combinations(range(1,M),b[0]):
            r=tuple(b[v]-(v in D) for v in range(1,M))
            cand[D]=(min(r)>=0 and eg(r), min(r)>=0 and eg(r) and all(r[k]>=r[k+1] for k in range(len(r)-1)))
        Bs={D for D in cand if cand[D][1]}
        if F==Bs: c['eq_b']+=1
        if F<=Bs: c['F_sub_b']+=1
        if F>=Bs: c['F_sup_b']+=1
        if F&Bs: c['F_has_sorted']+=1
        elif ex is None: ex=(b,F,Bs)
    print(M,c,'example F has no sorted-residual D:',ex)
