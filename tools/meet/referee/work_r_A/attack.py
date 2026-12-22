# attack.py SKEL H SIZES : skeletons on at most SKEL nodes, v of degree 3 and no leaf on v in the final tree; y on p (p not a leaf of T', p without a spare leaf after Lemma 1:
# p has no leaf besides y, or a single leaf and nothing else below); H hubs on nodes other than v, p with the numbers of leaves in SIZES (all orders).  SIZES like 8,9;20,3
import sys,itertools
from lib import *
K,H=int(sys.argv[1]),int(sys.argv[2]); Z=[tuple(map(int,z.split(','))) for z in sys.argv[3].split(';')]
from functools import lru_cache
@lru_cache(None)
def rt(m):
    if m==1: return ('()',)
    out=set()
    def r(rest,mx,cur):
        if rest==0: out.add('('+''.join(sorted(cur))+')'); return
        for s in range(min(rest,mx[0]),0,-1):
            for i,t in enumerate(rt(s)):
                if (s,i)<=mx: r(rest-s,(s,i),cur+[t])
    r(m-1,(m-1,10**9),[]); return tuple(sorted(out))
seen=set()
for n in range(4,K+1):
    for t in rt(n):
        par,_=flat(t)
        if par.count(0)!=3: continue
        kid=[[] for _ in par]
        for i in range(1,n): kid[par[i]].append(i)
        for p in range(1,n):
            lf=[c for c in kid[p] if not kid[c]]
            for W in itertools.combinations([u for u in range(1,n) if u!=p],H):
                L=[u for u in range(1,n) if not kid[u] and u not in W]    # leaves of T' (p itself must not be one)
                if p in L or not kid[p]: continue
                if any(par[u]==0 for u in L): continue
                own=[u for u in L if par[u]==p]
                if own and (len(own)>1 or len(kid[p])>1): continue
                for z in Z:
                    for zz in set(itertools.permutations(z)):
                        d=dict(zip(W,zz))
                        def g(u): return '('+''.join(sorted([g(c) for c in kid[u]]+['()']*d.get(u,0)+(['[]'] if u==p else [])))+')'
                        seen.add(g(0))
for s in sorted(seen,key=lambda s:(len(s),s)): print(s)
