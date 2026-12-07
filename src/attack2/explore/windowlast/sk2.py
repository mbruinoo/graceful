import sys; sys.dont_write_bytecode=True
from blk import solve, show, legstr
# k=6m-1, outers X=[m+1,5m-2], Y=[7m,9m]; b1=[m+1,3m+1] -> Y fixed rotation (sums [9m+1,11m+1]);
# b2=[3m+2,5m-2] outers take d in b1 (sum legs)
def run(m,T,pieces=True,seed=0):
    k=6*m-1
    X=set(range(m+1,5*m-1)); Y=set(range(7*m,9*m+1)); O=X|Y
    b1=set(range(m+1,3*m+2)); b2=X-b1
    fixed={}
    for x in range(m+1,2*m+1): fixed[x]=x+7*m     # d in [8m+1,9m]
    for x in range(2*m+1,3*m+2): fixed[x]=x+5*m-1 # d in [7m,8m]
    def extra(M,isO,legs):
        for (o,d,s),v in legs.items():
            if o in fixed and not (d==fixed[o] and s==1): M.Add(v==0)
            if o in b2 and not (d in b1): M.Add(v==0)
    return solve(m,k,allowO=O,forceO=O,T=T,pieces=pieces,extra=extra,seed=seed)
if __name__=='__main__':
    for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
        r=run(m,float(sys.argv[3]))
        print(m,6*m-1,r[1],r[2],flush=True)
        if r[0]: print(legstr(r[0]),flush=True)
