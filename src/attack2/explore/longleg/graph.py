# Hole -> slot -> filler graph. Positions: top holes 'cX' (column), bottom 'rX'. For each leg print P,Q positions,
# its two fillers and which hole created the slot each filler fills.
import sys
from shape import blocks
m,j,b=map(int,sys.argv[1:4]); cap=int(sys.argv[4]) if len(sys.argv)>4 else 3
N=b+2*j; col=lambda r:N+1-r
def pos(x): return 'c%d'%col(x) if x>(N+1)/2 else ('r%d'%x if x<(N+1)/2 else 'mid%d'%x)
def dep(u,v): lo,hi=min(u,v),max(u,v); return lo+col(hi)
for t,(A,S) in enumerate(blocks(m,j,b)):
    if t>=cap: break
    dA=[dep(A[i],A[i+1]) for i in range(len(A)-1)]
    # creator of each skip: for depth d in gaps of dA find hole between
    creator={}
    for i in range(len(dA)-1):
        for d in range(dA[i]+1,dA[i+1]):
            shared=A[i+1]; # vertex between edges i and i+1
            other=d-(shared if shared<(N+1)/2 else col(shared))
            # hole is at position 'other' on opposite side
            h = (col(other) and (N+1-other)) if shared<(N+1)/2 else other
            creator[d]=pos(h)
    lead=list(range(2,dA[0])); trail=list(range(dA[-1]+1,N-m+1))
    for d in lead: creator[d]='LEAD'
    for d in trail: creator[d]='TRAIL'
    print('A',' '.join(pos(x) for x in A[:8]),'...',' '.join(pos(x) for x in A[-6:]), ' last step',abs(A[-1]-A[-2]))
    for p,q in sorted(S,key=lambda s:-s[0]):
        f1=col(p)-m; f2=dep(p,q)
        print(f'  leg P={pos(p):6s} Q={pos(q):6s} first d={f1:3d}<-{creator.get(f1,"-"):6s} second d={f2:3d}<-{creator.get(f2,"-")}')
    print('  A first d=',col(A[0])-m,'<-',creator.get(col(A[0])-m,'-'))
