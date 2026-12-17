import sys, itertools, json, time, os
LIVE=os.environ.get('LIVE'); _last=[0.0]
from collections import defaultdict, Counter
M=int(sys.argv[1])
def is_tree(pos):
    m=len(pos); par=list(range(m+1))
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for i,p in enumerate(pos):
        a,b=f(p),f(p+i+1)
        if a==b: return False
        par[a]=b
    return True
def all_graceful(m):
    out=[]
    for pos in itertools.product(*[range(m+1-k) for k in range(1,m+1)]):
        if is_tree(pos): out.append(pos)
    return out
def remove(pos,S):
    """delete leaf labels S, compress; return placement tuple or None"""
    m=len(pos); k=len(S); mm=m-k
    if mm<1: return None
    Ss=sorted(S)
    def c(x): 
        r=x
        for s in Ss:
            if s<x: r-=1
        return r
    new=[None]*mm
    for i,p in enumerate(pos):
        a,b=p,p+i+1
        if a in S or b in S: continue
        d=c(b)-c(a)
        if new[d-1] is not None: return None
        new[d-1]=c(a)
    if any(x is None for x in new): return None
    return tuple(new)
level={ (0,):0 }
INF=99
stats={}
for m in range(2,M+1):
    G=all_graceful(m)
    for pos in G:
        deg=Counter()
        for i,p in enumerate(pos): deg[p]+=1; deg[p+i+1]+=1
        leaves=[v for v in range(m+1) if deg[v]==1]
        best=INF
        for k in range(1,len(leaves)+1):
            if k>=best: break
            for S in itertools.combinations(leaves,k):
                q=remove(pos,set(S))
                if q is None: continue
                best=min(best,max(k,level[q]))
                if best<=k: break
        level[pos]=best
        if LIVE and time.time()-_last[0]>0.5:
            _last[0]=time.time(); _n=len([1 for q in level if len(q)==m])
            print(json.dumps({'msg':'%d edges: build level %s'%(m,'none' if best==INF else best),'done':_n,'total':len(G),'edges':[[p,p+i+1,1 if best==INF else 0] for i,p in enumerate(pos)]}),flush=True)
    stats[m]=Counter(level[p] for p in G)
    print(m,len(G),sorted(stats[m].items()),flush=True)
import pickle
pickle.dump(level,open('levels_%d.pkl'%M,'wb'))
