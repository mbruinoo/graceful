import sys
from run import *
n=int(sys.argv[1]); ts=trees(n); evaluate(ts,RULES,cap=3000000); t=tally(ts,RULES)
for r in RULES:
    x=t[r]; print("n=%d trees=%d %-16s some-fail=%d every-fail=%d needD(some)=%d capped=%d"%(n,len(ts),r,x[0],x[2],x[4],x[5]))
