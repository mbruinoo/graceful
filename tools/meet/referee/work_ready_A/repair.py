"""The repaired half of Lemma 2: lines of ((A)[()]()) with v on 0, ready at p, with a leaf z of h that comes off alone: exactly the shape h=1, l=2, h's leaves 3..N-2, s=N-1, p=N, A even; and L'-z is never ready at p."""
from sec4 import *
A1=int(sys.argv[1]); shapes=0
for A in range(1,A1+1):
    N=A+4
    for pos,E,own in alllines(A):
        if not any(g[0] for g in gaps(pos,E,'p')): continue
        for z in [('L',q) for q in own if own[q]=='h' and clean(pos,E,{('L',q)})]:
            assert A%2==0 and pos['h']==1 and pos['p']==N and own[2]=='p' and own[N-1]=='v'
            q,F=remove(pos,E,{z}); assert not any(g[0] for g in gaps(q,F,'p')); shapes+=1
print('A = 1 to',A1,': every ready line with a clean leaf of h has the one shape; steps',shapes,', none ready after')
