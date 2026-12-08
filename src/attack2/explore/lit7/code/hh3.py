import random,sys
from hh2 import hh_gen
from hh import graceful
def removable(es,m):
    deg={}
    for a,b in es: deg[a]=deg.get(a,0)+1; deg[b]=deg.get(b,0)+1
    out=[]
    for g,dg in deg.items():
        if dg!=1: continue
        ne=[(a,b) for a,b in es if a!=g and b!=g]
        f=lambda x: x-1 if x>g else x
        ne=[(f(a),f(b)) for a,b in ne]
        if graceful(ne,m-1): out.append(ne)
    return out
def greedy(q,e,rng):
    es=e; m=q
    while m>1:
        opts=removable(es,m)
        if not opts: return m
        es=rng.choice(opts); m-=1
    return 0
if __name__=="__main__":
    rng=random.Random(1)
    cnt=[0,0]
    for trial in range(60):
        k=rng.choice([1,3,5,7,9,2,4,6]); beta=rng.randrange(0,8)
        if (beta+k)%2==0: beta+=1
        svec=[rng.randrange(0,6)*2+1 for _ in range(k-1)]+[rng.randrange(1,10)]
        r=hh_gen(beta,svec)
        if r is None: continue
        q,e=r
        if q>110: continue
        res=[greedy(q,e,random.Random(t)) for t in range(3)]
        ok=0 in res; cnt[ok]+=1
        print(beta,svec,q,res,flush=True)
    print(cnt)
    