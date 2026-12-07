import sys; sys.dont_write_bytecode=True
from blk import solve, legstr
"""k=6m-1, frame X=[m+1,5m-2], Y=[7m+2,9m+2] (Q's frame moved one more step).
   Fixed: F1 rotation b1=[m+1,3m+1] -> Y (sums [9m+3,11m+3]).  b2=[3m+2,5m-2] outers: d in b1.
   Y outers: d in X.  Maximise continuations."""
def run(m,T,seed=0,f1=True):
    k=6*m-1
    X=set(range(m+1,5*m-1)); Y=set(range(7*m+2,9*m+3)); O=X|Y
    b1=set(range(m+1,3*m+2)); b2=X-b1
    fx={}
    for x in range(m+1,2*m+1): fx[x]=x+7*m+2        # d in [8m+3,9m+2]
    for x in range(2*m+1,3*m+2): fx[x]=x+5*m+1      # d in [7m+2,8m+2]
    def extra(M,isO,legs):
        for (o,d,s),v in legs.items():
            if f1 and o in fx and not (d==fx[o] and s==1): M.Add(v==0)
            if o in b2 and d not in b1: M.Add(v==0)
            if o in Y and d not in X: M.Add(v==0)
    return solve(m,k,allowO=O,forceO=O,T=T,pieces=True,extra=extra,seed=seed)
if __name__=='__main__':
    for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
        r=run(m,float(sys.argv[3]))
        print(m,6*m-1,r[1],None if r[2] is None else 6*m-1-int(r[2]),flush=True)
        if r[0]:
            print('  ',legstr([l for l in r[0] if l[1]>3*m+1]),flush=True)
