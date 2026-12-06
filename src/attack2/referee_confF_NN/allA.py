import itertools
from collections import Counter
for n in range(1,10):
    res=Counter(); ident=0
    for tau in itertools.permutations(range(1,n+1)):
        v=sorted(2*n+1-tau[x-1]-x for x in range(1,n+1))   # all v>=1
        # which F(p,q), p+q=n, has |v| multiset = odds<=2q-1 and evens<=2p ?
        for p in range(0,n+1):
            q=n-p
            if v==sorted(list(range(1,2*q,2))+list(range(2,2*p+1,2))): res[p]+=1
    print(n,dict(res))
