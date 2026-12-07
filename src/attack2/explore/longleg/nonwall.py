import sys
from shape import blocks
m,j,b=map(int,sys.argv[1:4]); N=b+2*j; col=lambda r:N+1-r; cap=int(sys.argv[4]) if len(sys.argv)>4 else 5
for t,(A,S) in enumerate(blocks(m,j,b)):
    if t>=cap: break
    T=2
    while T<b and (A[T-2]-A[T-1])*(A[T]-A[T-1])>0: T+=1
    pre=set(A[:T]); late=[x for x in A[T:]]
    nw=sorted([(min(x,col(x)),'T' if x>N/2 else 'B', 'late' if x in late else 'hole') for x in range(1,N+1) if x not in pre])
    print(f'N={N} T={T} c1={col(A[0])} r1={A[1]} nonwall:',' '.join(f'{s}{p}{"*" if k=="late" else ""}' for p,s,k in nw if p<N/2-3), '| legs',[(min(p,col(p)),min(q,col(q))) for p,q in S])
