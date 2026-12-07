import sys; sys.dont_write_bytecode=True
from blk import solve, legstr
"""k=6m-1, outers X=[m+1,5m-2], Y=[7m,9m].  Fixed: F1 rotation b1->Y, F3 sum pieces
   y in [7m+2,8m] -> d=y-3m-2 ; y in [8m+2,9m-1] -> d=y-5m-1 ; diff 9m-(4m-1).
   Free: b2=[3m+2,5m-2] outers (F2) and y in {7m,7m+1,8m+1}."""
def fixed_legs(m):
    f={}
    for x in range(m+1,2*m+1): f[x]=(x+7*m,1)
    for x in range(2*m+1,3*m+2): f[x]=(x+5*m-1,1)
    for y in range(7*m+2,8*m+1): f[y]=(y-3*m-2,1)
    for y in range(8*m+2,9*m): f[y]=(y-5*m-1,1)
    f[9*m]=(4*m-1,-1)
    return f
def run(m,T,pieces=True,seed=0):
    k=6*m-1
    O=set(range(m+1,5*m-1))|set(range(7*m,9*m+1))
    f=fixed_legs(m)
    def extra(M,isO,legs):
        for (o,d,s),v in legs.items():
            if o in f and (d,s)!=f[o]: M.Add(v==0)
    return solve(m,k,allowO=O,forceO=O,T=T,pieces=pieces,extra=extra,seed=seed)
if __name__=='__main__':
    for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
        r=run(m,float(sys.argv[3]))
        print(m,6*m-1,r[1],None if r[2] is None else 6*m-1-int(r[2]),flush=True)
        if r[0]:
            free=[l for l in r[0] if 3*m+2<=l[1]<=5*m-2 or l[1] in (7*m,7*m+1,8*m+1)]
            print('  ',legstr(free),flush=True)
