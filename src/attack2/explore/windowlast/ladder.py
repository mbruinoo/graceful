import sys; sys.dont_write_bytecode=True
from blk import solve, legstr
"""Ladder step t: k=6m+3-2t, X=[m+1,5m+2-2t], Y=[7m+4-t,9m+4-t]; F1 rotation b1->Y fixed;
   b2 outers take d in b1, Y outers take d in X.  Maximise continuations; report diff legs."""
t=int(sys.argv[1]); ms=list(map(int,sys.argv[2].split(','))); T=float(sys.argv[3])
for m in ms:
    k=6*m+3-2*t
    X=set(range(m+1,5*m+3-2*t)); Y=set(range(7*m+4-t,9*m+5-t)); O=X|Y
    b1=set(range(m+1,3*m+2)); b2=X-b1
    fx={x:x+7*m+4-t for x in range(m+1,2*m+1)}; fx.update({x:x+5*m+3-t for x in range(2*m+1,3*m+2)})
    def extra(M,isO,legs):
        for (o,d,s),v in legs.items():
            if o in fx and not (d==fx[o] and s==1): M.Add(v==0)
            if o in b2 and d not in b1: M.Add(v==0)
            if o in Y and d not in X: M.Add(v==0)
    r=solve(m,k,allowO=O,forceO=O,T=T,pieces=True,extra=extra)
    print(t,m,k,r[1],None if r[2] is None else k-int(r[2]),flush=True)
    if r[0]: print('  ',legstr([l for l in r[0] if l[1]>3*m+1]),flush=True)
