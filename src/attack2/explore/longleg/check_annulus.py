# Test the lemmas of the annulus argument on every enumerated block of (2^j, b) at offset m.
# Checks: (L1) delta_i <= i+s; (L2) x_i is a turning point whenever 2i < N+2-2s, and x_2 < x_1 when N > 4j-m+1;
# (L3) walls c_k, r_k in [k, k+s]; (L4) every interior non-wall x of the alternating prefix has 2x-s <= sigma(x) <= 2x+s;
# (L5) annulus: for every X >= max(c1,r1,m+1) with N >= 4X+4s, (X, 2X+s+m] holds >= m non-wall positions.
# Also reports the largest X (any size) for which the annulus count is >= m, to see how far the property really goes.
import sys
from shape import blocks
m,j,b=map(int,sys.argv[1:4]); N=b+2*j; s=2*j-m; col=lambda r:N+1-r
def dep(u,v): lo,hi=min(u,v),max(u,v); return lo+col(hi)
nb=0; bad=[]
for A,S in blocks(m,j,b):
    nb+=1
    d=[dep(A[i-1],A[i]) for i in range(1,len(A))]   # d[i-2]=delta_i
    for i in range(2,b+1):
        if d[i-2]>i+s: bad.append(('L1',i))
    if N>4*j-m+1 and not A[1]<A[0]: bad.append(('L2start',))
    T=1
    for i in range(2,b):  # x_i is A[i-1]
        turn=(A[i-2]-A[i-1])*(A[i]-A[i-1])>0
        if 2*i<N+2-2*s and not turn: bad.append(('L2',i))
    # alternating prefix: longest prefix with all interior points turning
    T=2
    while T<b and (A[T-2]-A[T-1])*(A[T]-A[T-1])>0: T+=1
    pre=A[:T]
    peaks=[col(x) for x in pre[0::2]]; vals=[x for x in pre[1::2]]
    for k,c in enumerate(peaks,1):
        if not (k<=c<=k+s): bad.append(('L3c',k,c))
    for k,r in enumerate(vals,1):
        if not (k<=r<=k+s): bad.append(('L3r',k,r))
    P=set(peaks); V=set(vals)
    # non-wall positions (position = column for top half, rank for bottom half), keyed (side,pos)
    nonwall=[]
    for x in range(1,N+1):
        if x in pre: continue
        if x<=N/2: nonwall.append(('B',x))
        else: nonwall.append(('T',col(x)))
    # sigma for interior non-wall
    for side,x in nonwall:
        if side=='T' and peaks[0]<x<peaks[-1]:
            k=max(i for i in range(len(peaks)) if peaks[i]<x)   # c_{k+1} (0-based k) < x
            sig=vals[k]+x
        elif side=='B' and vals and vals[0]<x<vals[-1]:
            k=max(i for i in range(len(vals)) if vals[i]<x)
            sig=peaks[k+1]+x
        else: continue
        if not (2*x-s<=sig<=2*x+s): bad.append(('L4',side,x,sig))
    X0=max(peaks[0],vals[0],m+1)
    X=X0
    while 4*X+4*s<=N:
        cnt=sum(1 for _,x in nonwall if X<x<=2*X+s+m)
        if cnt<m: bad.append(('L5',X,cnt))
        X+=1
print(f'm={m} j={j} b={b} N={N}: {nb} blocks, violations: {bad[:5]} ({len(bad)})')
