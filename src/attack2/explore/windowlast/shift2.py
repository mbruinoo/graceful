import sys; sys.dont_write_bytecode=True
from blk import solve, show, legstr
# outers forced = [m+1,5m] u [7m+2,9m+2]  (bands of width 2m+1 shifted by -2)
for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
    k=6*m+1
    O=set(range(m+1,5*m+1))|set(range(7*m+2,9*m+3))
    r=solve(m,k,allowO=O,forceO=O,T=float(sys.argv[3]),pieces=len(sys.argv)>4)
    print(m,k,r[1],r[2],flush=True)
    if r[0]: print(show(m,k,r[0])); print(legstr(r[0]),flush=True)
