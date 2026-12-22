# Theorem 2 with one arm each: one leaf too few on x1, any K2 in a range (and mirrored): does any ring exist?  Exact.
from ex import run;from math import gcd;from collections import Counter
import sys;M,X=int(sys.argv[1]),int(sys.argv[2]);q=[];at=[]
for a in range(1,M+1):
    for b in range(1,M+1):
        g=gcd(a,b);A,B=b//g-1,a//g-1;at.append(('R',[(A,(a,)),(B,(b,))]))
        q+=[('R',[(k,(a,)),(B+x,(b,))]) for k in range(A) for x in range(X+1)]
        q+=[('R',[(A+x,(a,)),(k,(b,))]) for k in range(B) for x in range(X+1)]
        q+=[('R',[(k,(a,)),(l,(b,))]) for k in range(A) for l in range(B)]
print('at the bound',Counter(run(at)));o=run(q);print('below',Counter(o),[x for x,y in zip(q,o) if y!='0'][:12])
