# Theorem A: all small trees (random), all k-gracious labellings found by sampling, all admissible multisets p
import random, itertools
from collections import Counter
def ok(k,edges,col,x):
    n=len(x); m=n-1
    nc=Counter(x); lc=Counter((x[a]-x[b])%k if col[a] else (x[b]-x[a])%k for a,b in edges)
    return all(nc[r]==len(range(r,n,k)) and lc[r]==len([l for l in range(1,m+1) if l%k==r]) for r in range(k))
def extends(k,edges,col,x,ps):
    for ys in itertools.permutations(range(k)):   # leaf numbers: each remainder once if Theorem A's way
        lens=[(ys[i]-x[p])%k if not col[p] else (x[p]-ys[i])%k for i,p in enumerate(ps)]
        if len(set(lens))==k: return ys
    return None
rng=random.Random(1); res=Counter()
for it in range(4000):
    k=rng.choice((2,3,4,5,6)); n=rng.randrange(2,9)
    edges=[(rng.randrange(v),v) for v in range(1,n)]
    col=[0]*n
    for a,b in edges: col[b]=col[a]^1
    for _ in range(300):
        x=[rng.randrange(k) for _ in range(n)]
        if ok(k,edges,col,x): break
    else: continue
    colour=rng.randrange(2); V=[v for v in range(n) if col[v]==colour]
    ps=[rng.choice(V) for _ in range(k)]
    good=sum(x[p] for p in ps)%k==0
    ys=extends(k,edges,col,x,ps)
    if good:
        assert ys is not None,(k,edges,x,ps)
        e2=edges+[(p,n+i) for i,p in enumerate(ps)]
        assert ok(k,e2,col+[1-colour]*k,x+list(ys)); res['good ok']+=1
    else:
        assert ys is None; res['bad sum: none']+=1
    # control: mixed colours, same sum condition
    ps=[rng.randrange(n) for _ in range(k)]
    if len({col[p] for p in ps})==2 and sum(x[p] for p in ps)%k==0:
        res['mixed fail' if extends(k,edges,col,x,ps) is None else 'mixed ok']+=1
print(res)
