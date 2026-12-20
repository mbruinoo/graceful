import sys
from run import *
# smallest (first in networkx order) tree failing with "some root" for each rule, searching n=4..N
N=int(sys.argv[1]); left=set(RULES)
for n in range(4,N+1):
    ts=trees(n); evaluate(ts,list(left)); t=tally(ts,list(left))
    for r in list(left):
        i=t[r][1]
        if i is not None:
            adj=ts[i]; print("%-20s smallest some-root failure n=%d edges=%s"%(r,n,[(u,v) for u in range(n) for v in adj[u] if u<v]),flush=True); left.discard(r)
print("no some-root failure up to n=%d for: %s"%(N," ".join(sorted(left))))
