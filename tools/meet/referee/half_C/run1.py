"""All trees to N nodes, Theorem 2's construction, several (X,h); plus a star."""
import sys,networkx as nx,numpy as np
from half_c import build
lo,N,part,of=map(int,sys.argv[1:5])   # sizes lo..N, shard part of `of`
def par_of(T):
    n=len(T);o=[0];p={0:-1}
    for v in o:
        for u in T[v]:
            if u!=p[v]: p[u]=v;o.append(u)
    ix={v:i for i,v in enumerate(o)};return [ix[p[v]] if p[v]>=0 else -1 for v in o]
for n in range(lo,N+1):
    worst=dict(err=0,law=0,neg=0,sumz=0,deg=0,runs=0,trees=0)
    for no,T in enumerate(nx.nonisomorphic_trees(n)):
        if no%of!=part: continue
        par=par_of(T);worst['trees']+=1
        for X,h in ((n,2),(n,3),(max(2,n//2),2),(max(3,n//3),3)):
            i=build(par,X,h,mode='solo');worst['runs']+=1
            worst['err']=max(worst['err'],i['err']);worst['law']=max(worst['law'],i.get('lawgap',0))
            worst['neg']=min(worst['neg'],i['minpq']);worst['sumz']=max(worst['sumz'],abs(i['sumz_minus_n']));worst['deg']+=i.get('degenerate',0)
    print(n,{k:(float('%.2g'%v) if hasattr(v,'dtype') else v) for k,v in worst.items()},flush=True)
