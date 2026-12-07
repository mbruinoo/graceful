import sys; sys.dont_write_bytecode=True
from blk import solve, show, legstr
# outers restricted to R3 bands 1,2,4 (K=2m+1); k=6m+1 or other
for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
    K=2*m+1
    k=6*m+1
    A=set()
    for j in (1,2,4): A|=set(range(j*K-m,j*K+m+1))
    r=solve(m,k,allowO=A,T=float(sys.argv[3]))
    print(m,k,r[1],flush=True)
    if r[0]: print(show(m,k,r[0])); print(legstr(r[0]))
