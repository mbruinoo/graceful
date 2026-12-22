#!/usr/bin/env python3
"""census.py : who is built, and what is missing at the first place where no rule applied.
  census.py all NMAX CAP R [strict]          every tree on 5..NMAX nodes, every node of degree 3 or more as v
  census.py rnd N COUNT CAP R [strict] [kinds]   COUNT random trees of each kind on N nodes
Failures go to out/fail_*.jsonl."""
import sys,json,random,time
from collections import Counter,defaultdict
from concurrent.futures import ProcessPoolExecutor
from e2e import *
from models import gen,KINDS
def classify(s,res):
    T=s.T
    if res=='leaf':
        o=set(s.line);r=[]
        for p,k in sorted(s.pl.items()):
            f=not any(w in o for w in T.lv[p]);r.append(('A first leaf' if f else 'A more leaves',len(T.adj[p]),k))
        return r[0][0],dict(waiting=[list(x) for x in r])
    best=None
    for q,l in s.pb.items():
        i,t=s.where(q);m=min(T.far[b] for b in l);ex=t-m
        bare=all(T.halfcomb(b) and not any(T.halfcomb(b)) for b in l)
        c=('v' if q==T.v else 'q')+' too deep' if ex>=0 else 'B legs, no filling' if bare else 'branch, no piece'
        x=(ex,dict(q='v' if q==T.v else 'q',t=t,sizes=sorted(T.size[b] for b in l),far=m,bare=bare,waiting=len(s.pb)),c)
        if best is None or ex<best[0]: best=x
    return best[2],best[1]
def job(a):
    kind,nm,adj,v,R,cap,strict,seed,tl=a
    if adj is None: adj=parse(nm);v=0
    t=time.time();r,k,s=solve(adj,v,R,cap,strict,seed,tl);d=dict(kind=kind,n=len(adj),r=r,passes=k,use=dict(s.use),sec=round(time.time()-t,2),degv=len(adj[v]))
    if r!='ok': d['name']=name(adj,v);d['cls'],d['info']=classify(s,r);d['placed']=s.placed;d['noleg']=not any(s.T.halfcomb(b) and not any(s.T.halfcomb(b)) for b in s.T.br[v]) and not s.T.lv[v]
    return d
def alltrees(nmax):
    import networkx as nx
    for n in range(5,nmax+1):
        seen=set()
        for G in nx.nonisomorphic_trees(n):
            A=[list(G[i]) for i in range(n)]
            for v in range(n):
                if len(A[v])>2:
                    c=name(A,v)
                    if c not in seen: seen.add(c);yield c
def report(D):
    g=defaultdict(list)
    for d in D: g[d['kind'],d['n']].append(d)
    print('%-12s %4s %6s %8s %8s  %s'%('kind','n','trees','1 pass%','built%','missing'))
    for (k,n),l in sorted(g.items(),key=lambda x:(x[0][1],x[0][0])):
        ok=[d for d in l if d['r']=='ok'];C=Counter(d['cls'] for d in l if d['r']!='ok')
        print('%-12s %4d %6d %8.1f %8.1f  %s   (%.1fs)'%(k,n,len(l),100*sum(d['passes']==1 for d in ok)/len(l),100*len(ok)/len(l),dict(C.most_common()),sum(d['sec'] for d in l)/len(l)))
if __name__=='__main__':
    a=sys.argv;St.usetail='notail' not in a;St.grant=next((x[6:] for x in a if x.startswith('grant=')),'');St.usepairs='nopair' not in a;strict='strict' in a
    if a[1]=='all':
        cap,R=int(a[3]),int(a[4]);J=[('all',c,None,0,R,cap,strict,1,None) for c in alltrees(int(a[2]))];tag='all%s_%d%s%s'%(a[2],cap,'s'*strict,'_nt'*(not St.usetail)+('_g'+St.grant if St.grant else ''))
    else:
        n,cnt,cap,R=map(int,a[2:6]);ks=[x for x in a[6:] if x in KINDS] or KINDS;J=[];tag='rnd%d_%d%s%s'%(n,cap,'s'*strict,'_nt'*(not St.usetail)+('_g'+St.grant if St.grant else ''))
        for k in ks:
            r=random.Random(k+str(n))
            for i in range(cnt): A,v=gen(k,n,r);J.append((k,None,A,v,R,cap,strict,i,float(next((x[3:] for x in a if x.startswith('tl=')),20))))
        random.Random(1).shuffle(J)
    with ProcessPoolExecutor(4) as ex: D=list(ex.map(job,J,chunksize=1 if a[1]!='all' else 16))
    report(D);U=Counter()
    for d in D:
        if d['r']=='ok': U.update(d['use'].keys())
    print('rules used (number of built trees that used them):',dict(U.most_common()))
    json.dump(D,open('out/%s.json'%tag,'w'))
