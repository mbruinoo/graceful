import sys, subprocess, itertools, networkx as nx
from orders import *
BIN="./chain"
cache={}
def pars(adj,o):
    pos={v:i for i,v in enumerate(o)}; p=[]
    for i,v in enumerate(o):
        if i==0: continue
        p.append(min(pos[u] for u in adj[v] if pos[u]<i))   # parent = earliest earlier neighbour (unique in a tree)
    return tuple(p)
def solve_batch(keys,mode,cap):
    inp="".join("%d %s\n"%(len(k)+1," ".join(map(str,k))) for k in keys)
    out=subprocess.run([BIN,str(mode),str(cap)],input=inp,capture_output=True,text=True).stdout.split()
    return [int(x) for x in out]
def evaluate(adjs,rules,cap=3000000):
    # collect unique keys
    need=set()
    for adj in adjs:
        for r in rules:
            for o in R(adj,r):
                assert valid(adj,o),(r,o); need.add(pars(adj,o))
    need=[k for k in need if k not in cache]
    r1=solve_batch(need,1,cap)
    rest=[k for k,x in zip(need,r1) if x!=1]
    r2=dict(zip(rest,solve_batch(rest,2,cap))) if rest else {}
    for k,x in zip(need,r1):
        cache[k]=1 if x==1 else (("D" if r2[k]==1 else ("fail" if r2[k]==0 else "cap")) if x==0 or True else None)
        if x==2 and r2[k]==0: cache[k]="fail"   # L-only capped but L+D exhausted impossible; keep honest
    return cache
def tally(adjs,rules,names=None):
    res={}
    for r in rules:
        some_fail=[];every_fail=[];needD=0;cap=0;multi=any(len(R(a,r))>1 for a in adjs)
        for i,adj in enumerate(adjs):
            st=[cache[pars(adj,o)] for o in R(adj,r)]
            ok=[s in (1,"D") for s in st]
            if not any(ok): some_fail.append(i)
            if not all(ok): every_fail.append(i)
            if any(s=="cap" for s in st): cap+=1
            if any(ok) and not any(s==1 for s in st): needD+=1
        res[r]=(len(some_fail),some_fail[0] if some_fail else None,len(every_fail),every_fail[0] if every_fail else None,needD,cap,multi)
    return res
def trees(n): 
    return [[sorted(T[v]) for v in range(n)] for T in nx.nonisomorphic_trees(n)]
def fam(a,b,L):
    E=[(0,1),(1,2)]; n=3
    for _ in range(a): E.append((0,n)); n+=1
    for _ in range(b): E.append((2,n)); n+=1
    prev=1
    for _ in range(L): E.append((prev,n)); prev=n; n+=1
    adj=[[] for _ in range(n)]
    for u,v in E: adj[u].append(v); adj[v].append(u)
    return [sorted(x) for x in adj]
if __name__=="__main__":
    what=sys.argv[1]
    if what=="trees":
        N=int(sys.argv[2]); allres={}
        for n in range(3,N+1):
            ts=trees(n); evaluate(ts,RULES); t=tally(ts,RULES)
            for r in RULES: allres.setdefault(r,[]).append((n,t[r]))
            print("n=%d trees=%d done"%(n,len(ts)),flush=True)
        for r in RULES:
            tot=[sum(x[1][i] for _,x in [(0,y) for y in allres[r]]) for i in (0,2,4,5)]
            first_some=next((n for n,x in allres[r] if x[0]),None); first_every=next((n for n,x in allres[r] if x[2]),None)
            print("%-22s some-fail=%d (first n=%s)  every-fail=%d (first n=%s)  needD(some)=%d  capped=%d"%(r,tot[0],first_some,tot[1],first_every,tot[2],tot[3]))
    elif what=="fam":
        A,B,L=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); adjs=[];tags=[]
        for a in range(1,A+1):
            for b in range(a,B+1):
                for l in range(0,L+1): adjs.append(fam(a,b,l)); tags.append((a,b,l))
        evaluate(adjs,RULES,cap=int(sys.argv[5]) if len(sys.argv)>5 else 2000000); t=tally(adjs,RULES)
        for r in RULES:
            x=t[r]; print("%-22s fam %d trees: some-fail=%d first=%s  every-fail=%d first=%s  needD=%d capped=%d"%(r,len(adjs),x[0],tags[x[1]] if x[1] is not None else None,x[2],tags[x[3]] if x[3] is not None else None,x[4],x[5]))
