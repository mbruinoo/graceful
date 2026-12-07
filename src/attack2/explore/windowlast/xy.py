import sys; sys.dont_write_bytecode=True
from blk import solve, show, legstr
# k=6m+1, outers forced X=[m+1,5m] u Y=[7m+3,9m+3]
def O_of(m): return set(range(m+1,5*m+1))|set(range(7*m+3,9*m+4))
if __name__=='__main__':
    for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
        O=O_of(m)
        r=solve(m,6*m+1,allowO=O,forceO=O,T=float(sys.argv[3]),pieces=len(sys.argv)>4)
        print(m,6*m+1,r[1],r[2],flush=True)
        if r[0]: print(legstr(r[0]),flush=True)
