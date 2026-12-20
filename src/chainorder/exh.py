import sys
from run import *
n=int(sys.argv[1]); ts=trees(n); evaluate(ts,RULES,cap=2000000); t=tally(ts,RULES)
for r in RULES:
    x=t[r]; print("n=%d trees=%d %-16s some-fail=%d first=%s every-fail=%d needD(some)=%d capped=%d"%(n,len(ts),r,x[0],[(u,v) for u in range(n) for v in ts[x[1]][u] if u<v] if x[1] is not None else None,x[2],x[4],x[5]),flush=True)
