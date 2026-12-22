"""Reads out/s<m>: for each size, how many rooted trees (B,w) miss a slot t, by degree of w and by t (t and m-1-t are mirror images)."""
import sys
from collections import Counter,defaultdict
A=int(sys.argv[1]);Z=int(sys.argv[2])
for m in range(A,Z+1):
    R=[l.split() for l in open(f'out/s{m}')];tot=Counter();miss=defaultdict(Counter);full=0;emp=0
    for s,d,k in R:
        d=int(d);k=int(k);tot[d]+=1;h=[t for t in range((m+1)//2) if not k>>t&1];full+=not h
        for t in h: miss[d][t]+=1
    print(f'm={m}: {len(R)} rooted trees, {full} take every t')
    for d in sorted(tot): print(f'   deg {d}: {tot[d]:6}  missing t=0..:',' '.join(str(miss[d][t]) for t in range((m+1)//2)))
