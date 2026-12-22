# gapmap.py CONES PATTERN N : leaf numbers of the inner spine nodes (all but 1st, 2nd, last) for which NO choice of K2, K6 (K1 = 0) in 0..12 / 0..3 is served; and the least K2 needed
import sys,itertools
from cert import load,conds,inside,indep
p=tuple(map(int,sys.argv[2].split(',')));N=int(sys.argv[3]);D=load(sys.argv[1]);R=len(p);C=[]
for r in range(1,R+1):
    for st,vs,l in D.get(p[:r],[]):
        for G in indep(vs):
            C.append((conds(st,G),r))
from collections import Counter
cnt=Counter();bad=[]
for m in itertools.product(range(N+1),repeat=R-3):
    miss=[(a,b) for b in range(4) for a in range(13) if not any(inside(c,((0,a)+m+(b,))[:r]) for c,r in C)]
    big=[x for x in miss if x[0]>=11]
    if miss:cnt[(max(x[0] for x in miss))]+=1
    if big:bad.append((m,len(miss)))
print(p,'cones',len(C),'middle triples',(N+1)**(R-3),'with a hole at large K2:',len(bad));print(bad[:40]);print('largest K2 with a hole:',sorted(cnt.items()))
