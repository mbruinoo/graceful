import sys
from shape import blocks
from collections import Counter
m,j,b=map(int,sys.argv[1:4]); N=b+2*j; col=lambda r:N+1-r
C=Counter(); n=0; mx=Counter()
for A,S in blocks(m,j,b):
    n+=1
    for p,q in S:
        sp='T' if p>(N+1)/2 else 'B'; sq='T' if q>(N+1)/2 else 'B'
        pp=min(p,col(p)); pq=min(q,col(q))
        C[(sp,sq,'up' if q>p else 'dn')]+=1
        mx[(sp,sq)]=max(mx[(sp,sq)],pp)
print(n,'blocks',dict(C),'max P pos by type',dict(mx))
