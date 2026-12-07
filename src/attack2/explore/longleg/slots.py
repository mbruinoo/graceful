# For each block: A's depth sequence, the non-A depths in [2,N-m] (slots), and which short-leg edge fills each.
import sys
from shape import blocks
m,j,b=map(int,sys.argv[1:4]); cap=int(sys.argv[4]) if len(sys.argv)>4 else 3
N=b+2*j
col=lambda r:N+1-r
def dep(u,v): lo,hi=min(u,v),max(u,v); return lo+col(hi)
for t,(A,S) in enumerate(blocks(m,j,b)):
    if t>=cap: break
    dA=[dep(A[i],A[i+1]) for i in range(len(A)-1)]
    fill={}
    for p,q in S: fill[col(p)-m]=f'F{p}'; fill[dep(p,q)]=f'S({p},{q})'
    fill[col(A[0])-m]='A1'
    holes=sorted(set(range(1,N+1))-set(A))
    print('A ranks',A); print('A depths',dA)
    print('holes', [(h, 'c%d'%col(h) if h>N/2 else 'r%d'%h) for h in holes])
    slots=[d for d in range(2,N-m+1) if d not in dA]
    print('slots->fill',[(d,fill.get(d,'??')) for d in slots]); print()
