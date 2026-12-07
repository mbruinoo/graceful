import sys; sys.dont_write_bytecode=True
from blk import solve, show, legstr
# k=6m-1, outers forced [m+1,5m-2+e] u [7m+c, ...] (variants)
def O_of(m,var):
    if var==0: return set(range(m+1,5*m-1))|set(range(7*m,9*m+1))
    if var==1: return set(range(m+1,5*m+1))|set(range(7*m+1,9*m))   # X 4m, Y 2m-1
if __name__=='__main__':
    var=int(sys.argv[4])
    for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
        O=O_of(m,var); k=6*m-1
        assert len(O)==k
        Sall=sum(range(m+1,m+2*k+1)); X=Sall-3*sum(O)
        r=solve(m,k,allowO=O,forceO=O,T=float(sys.argv[3]),pieces=len(sys.argv)>5)
        print(m,k,'D=',-X/2,r[1],r[2],flush=True)
        if r[0]: print(legstr(r[0]),flush=True)
