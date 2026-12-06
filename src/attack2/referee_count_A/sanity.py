import sys,time
from sat import build, solve
from core import hyp, tree_ok, updown
for (J,A,q,s,side) in [(4,3,2,4,None),(5,3,2,5,None),(5,3,2,3,None),(4,4,1,4,'same'),(5,4,1,5,'same'),(6,4,1,6,'same'),(8,3,1,8,'same'),(5,4,2,10,'same'),(5,6,2,10,'same')]:
    t=time.time(); m,st,d,info=build(J,A,q,s,fixed_sides=side); name,core=solve(m,st,d,tl=60)
    if core:
        h=hyp(J,A,q,core); ok=all(h[k] for k in "TBSKOP") and all(tree_ok(J,A,q,core,M) for M in (q,q+1,q+2))
        print(J,A,q,s,name,ok,updown(core),round(time.time()-t,1))
    else: print(J,A,q,s,name,round(time.time()-t,1))
