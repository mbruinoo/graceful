import sys; sys.dont_write_bytecode=True
from blk import solve, show, legstr
for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
    K=2*m+1; k=6*m+1
    A=set()
    for j in (1,2,4): A|=set(range(j*K-m,j*K+m+1))
    r=solve(m,k,allowO=A,T=float(sys.argv[3]),pieces=True)
    print(m,k,r[1],r[2],flush=True)
    if r[0]: print(show(m,k,r[0])); print(legstr(r[0]),flush=True)
