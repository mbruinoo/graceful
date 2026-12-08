import subprocess, itertools, sys, time
from collections import Counter
def peel(edges):
    # remove removable leaves (definition) until one edge; DFS w/ memo for exhaustiveness
    from functools import lru_cache
    @lru_cache(None)
    def go(es):
        if len(es)==1: return True
        deg=Counter()
        for a,b in es: deg[a]+=1;deg[b]+=1
        for a,b in es:
            for leaf,nb in ((a,b),(b,a)):
                if deg[leaf]!=1: continue
                L=abs(a-b)
                over={abs(x-y) for x,y in es if min(x,y)<leaf<max(x,y)}
                longer={abs(x-y) for x,y in es if abs(x-y)>L}
                if over==longer:
                    rest=[(x-(x>leaf),y-(y>leaf)) for x,y in es if (x,y)!=(a,b)]
                    if go(tuple(sorted(rest))): return True
        return False
    return go(tuple(sorted(edges)))
def check(beta,S,out):
    if not out.startswith("YES"): return out.split()[0]
    es=[tuple(map(int,t.split('-'))) for t in out.split("edges:")[1].split()]
    n=len(es)+1
    if sorted(abs(a-b) for a,b in es)!=list(range(1,n)): return "BADGRACEFUL"
    adj={}
    for a,b in es: adj.setdefault(a,[]).append(b);adj.setdefault(b,[]).append(a)
    c=0; nb=adj[c]; leaves=[u for u in nb if len(adj[u])==1]
    arms=sorted(len(adj[u])-1 for u in nb if len(adj[u])>1)
    if len(leaves)!=beta or arms!=sorted(S): return "BADTREE"
    for u in nb:
        for w in adj[u]:
            if w!=c and len(adj[w])!=1: return "BADTREE"
    return "YES" if peel(es) else "BADPEEL"
maxk=int(sys.argv[1]); maxs=int(sys.argv[2]); beta=int(sys.argv[3]); lim=sys.argv[4]
res=Counter(); bad=[]; t0=time.time()
for k in range(1,maxk+1):
  for S in itertools.combinations_with_replacement(range(1,maxs+1),k):
    out=subprocess.run(["./chk",str(beta),lim]+[str(x) for x in S],capture_output=True,text=True).stdout.strip()
    r=check(beta,S,out); res[r]+=1
    if r!="YES": bad.append((S,r,out[:60])); print(S,r,out[:60],flush=True)
  print("k",k,dict(res),round(time.time()-t0),flush=True)
