# Test the exact statements used in the proof (see report) on every enumerated block of (2^j, b) at offset m.
# (a) delta_i <= i+s;  (b) x2<x1 if N>4j-m+1;  (c) x_i turning for 2<=i<=2*k0, k0=floor((N-2s)/3);
# (d) walls c_k, r_k in [k,k+s];  (e) Doubling Lemma: for every X with X>=X0'=max(c1,r1,m+1) and 2X+s<=N/2-m
#     (and N>=16j-14m+8): #holes with position <= 2X+s+m  >=  #nonwall positions <= X  + m.
# Prints counts of checks and the minimum slack seen in (e).
import sys
from shape import blocks
m,j,b=map(int,sys.argv[1:4]); N=b+2*j; s=2*j-m; col=lambda r:N+1-r
pos=lambda x:min(x,col(x))
def dep(u,v): lo,hi=min(u,v),max(u,v); return lo+col(hi)
nb=0; bad=[]; ne=0; minslack=None
k0=(N-2*s)//3
for A,S in blocks(m,j,b):
    nb+=1
    d=[None,None]+[dep(A[i-2],A[i-1]) for i in range(2,b+1)]   # d[i]=delta_i, x_i=A[i-1]
    for i in range(2,b+1):
        if d[i]>i+s: bad.append(('a',i))
    if N>4*j-m+1 and not A[1]<A[0]: bad.append(('b',))
    for i in range(2,min(2*k0,b-1)+1):
        if not (A[i-2]-A[i-1])*(A[i]-A[i-1])>0: bad.append(('c',i))
    T=2
    while T<b and (A[T-2]-A[T-1])*(A[T]-A[T-1])>0: T+=1
    pre=A[:T]; peaks=[col(x) for x in pre[0::2]]; vals=pre[1::2]
    for k,c in enumerate(peaks,1):
        if not k<=c<=k+s: bad.append(('d',k))
    for k,r in enumerate(vals,1):
        if not k<=r<=k+s: bad.append(('d',k))
    Aset=set(pre); holes=[pos(x) for x in range(1,N+1) if x not in A]; nonwall=[pos(x) for x in range(1,N+1) if x not in Aset]
    X=max(peaks[0],vals[0],m+1)
    if A[1]<A[0]:
        while 2*X+s<=N/2-m and d[T]>=2*X+s+1:
            ne+=1; Y=2*X+s+m
            sl=sum(1 for p in holes if p<=Y)-sum(1 for p in nonwall if p<=X)-m
            minslack=sl if minslack is None else min(minslack,sl)
            if sl<0: bad.append(('e',X,sl))
            X+=1
print(f'm={m} j={j} b={b} N={N}: {nb} blocks, {ne} lemma checks, min slack {minslack}, violations {bad[:4]} ({len(bad)})')
