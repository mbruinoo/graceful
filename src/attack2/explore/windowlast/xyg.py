import sys; sys.dont_write_bytecode=True
from blk import solve, legstr
# generic two-interval frame: k = 6m+e, X=[m+1,5m+a], Y=[7m+c, 7m+c+2m+l-1]
e,a,c,l=map(int,sys.argv[1:5]); ms=list(map(int,sys.argv[5].split(','))); T=float(sys.argv[6]); pieces=len(sys.argv)>7
for m in ms:
    k=6*m+e
    O=set(range(m+1,5*m+a+1))|set(range(7*m+c,7*m+c+2*m+l))
    assert len(O)==k,(len(O),k)
    r=solve(m,k,allowO=O,forceO=O,T=T,pieces=pieces)
    print(m,k,r[1],r[2],flush=True)
    if r[0]: print(legstr(r[0]),flush=True)
