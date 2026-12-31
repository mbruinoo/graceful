# Can a leaf reserve finish the numbering of EVERY_TREE.md?  A finish keeps every core length once, so among the edges of
# one length at most one may stay outside the reserve.  Counts, for random trees: edges that must leave (repeats), and
# lengths carried by two or more INNER edges (no reserve of leaves can repair those).
import random
from collections import Counter
from every import tree, number, error
import math
for n in (60,120,250,500,1000,10000,100000):
    R=[]
    for s in range(20 if n<=1000 else 3):
        rng=random.Random(1000*n+s); par=tree(n,'uniform',rng); h=math.ceil(math.sqrt(n)/3); out=number(par,h); x=out[0] if isinstance(out,tuple) else out
        assert sorted(x)==list(range(n))
        kids=Counter(p for p in par if p is not None and p>=0)
        root=next(v for v in range(n) if par[v] is None or par[v]<0)
        E=[(abs(x[v]-x[par[v]]),kids[v]==0 or (par[v]==root and kids[root]==1)) for v in range(n) if v!=root]
        al=Counter(l for l,_ in E); inn=Counter(l for l,f in E if not f)
        R.append(((n-1-len(al))/n, sum(c-1 for c in inn.values())/n, sum(f for _,f in E)/n))
    a=[sum(r[i] for r in R)/len(R) for i in range(3)]; print(f"n={n:6d} trees={len(R):2d}  edges that must leave {a[0]:.3f} n   of these inner, beyond any leaf reserve {a[1]:.3f} n (least {min(r[1] for r in R):.3f})   leaves {a[2]:.3f} n",flush=True)
