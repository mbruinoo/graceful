# For each block: n(X) = #non-wall positions <= X (prefix walls), X=1..N/3; print the minimum over blocks.
import sys
from shape import blocks
m,j,b=map(int,sys.argv[1:4]); N=b+2*j; col=lambda r:N+1-r; pos=lambda x:min(x,col(x))
best=None; nb=0
for A,S in blocks(m,j,b):
    nb+=1; T=2
    while T<b and (A[T-2]-A[T-1])*(A[T]-A[T-1])>0: T+=1
    pre=set(A[:T]); nw=sorted(pos(x) for x in range(1,N+1) if x not in pre)
    prof=[sum(1 for p in nw if p<=X) for X in range(1,N//3+1)]
    best=prof if best is None else [min(a,c) for a,c in zip(best,prof)]
print(m,j,b,N,nb,'min n(X), X=1..:',best)
