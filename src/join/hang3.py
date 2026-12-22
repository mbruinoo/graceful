# hang3.py [SEED COUNT] : checks the hanging lemma and the last-leg rule on whole lines: H a random throat line with v on 0 (brooms.py), q any node at depth t, then a bare leg of m > t nodes
# laid as a graceful line of the path with its first node on slot t (found by search, m <= 14).  Wants: graceful, v on 0.
import sys,random; from brooms import Line; from functools import lru_cache
@lru_cache(None)
def path(m,t):                     # graceful line of a path on m nodes, first node on slot t: list of slots
    def go(p,us,ul):
        if len(p)==m: return p
        for s in range(m):
            d=abs(s-p[-1])
            if s not in us and d not in ul:
                r=go(p+[s],us|{s},ul|{d})
                if r: return r
    return go([t],frozenset([t]),frozenset([0]))
R=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1); bad=no=done=0; C=int(sys.argv[2]) if len(sys.argv)>2 else 2000
while done<C:
    T=Line(R.randint(0,4))
    for _ in range(R.randint(1,8)): q=R.randrange(len(T.par)); T.broom(q,T.depth(q)+R.randint(0,3))
    q=R.randrange(len(T.par)); t=T.depth(q)
    if t>11: continue
    m=R.randint(t+1,min(14,t+6)); p=path(m,t); done+=1
    if not p: no+=1; continue
    a=len(T.L); left=q in T.L; s=T.slots(); pos={u:(x if x<a else x+m) for u,x in s.items()}; n=len(T.par)
    E=[(pos[u],pos[T.par[u]]) for u in range(1,n)]; b=[(a+m-1-x if left else a+x) for x in p]      # first node has t slots of the block behind it
    E+=[(pos[q],b[0])]+list(zip(b,b[1:])); N=n+m-1
    bad+=not(pos[0]==0 and sorted(abs(x-y) for x,y in E)==list(range(1,N+1)) and len({x for e in E for x in e})==N+1)
print('lines',done,'no path line',no,'wrong',bad)
