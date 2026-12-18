# Tournament of one-sentence rules for "which leaf can be added last while 0 stays on a deep vertex v".
# Deep = internal, no leaf neighbour.  Buildable = L, D, P, T moves.  A leaf u "works" for (T, v) if some buildable
# placement of T has 0 (or the top label) on v and deleting u leaves a buildable placement.
# Leaves are described by features: (distance to v, degree of its neighbour, size of its branch at v).
import sys,itertools
sys.argv=[sys.argv[0],sys.argv[1] if len(sys.argv)>1 else '9']
exec(open('../gog/levels.py').read().split('level={')[0])
from collections import Counter,defaultdict,deque
def ahu(adj,r,p=-1): return '('+''.join(sorted(ahu(adj,c,r) for c in adj[r] if c!=p))+')'
def feats(adj,v,m):
    dist={v:0}; br={}; dq=deque([v])
    for c in adj[v]: br[c]=c
    while dq:
        x=dq.popleft()
        for y in adj[x]:
            if y not in dist: dist[y]=dist[x]+1; br.setdefault(y,br.get(x,y)); dq.append(y)
    size=Counter(br[x] for x in dist if x!=v)
    return {u:(dist[u],len(adj[adj[u][0]]),size[br[u]]) for u in range(m+1) if len(adj[u])==1}
B={(0,)}; RULES={}
def rule(name):
    def d(f): RULES[name]=f; return f
    return d
# each rule: given the set of all leaf features F, return the subset it claims contains a working leaf
@rule('R1 some farthest leaf works')
def _(F): mx=max(f[0] for f in F); return {f for f in F if f[0]==mx}
@rule('R2 some nearest leaf works')
def _(F): mn=min(f[0] for f in F); return {f for f in F if f[0]==mn}
@rule('R3 some leaf on a highest-degree neighbour works')
def _(F): mx=max(f[1] for f in F); return {f for f in F if f[1]==mx}
@rule('R4 some leaf on a lowest-degree neighbour works')
def _(F): mn=min(f[1] for f in F); return {f for f in F if f[1]==mn}
@rule('R5 some leaf in a largest branch works')
def _(F): mx=max(f[2] for f in F); return {f for f in F if f[2]==mx}
@rule('R6 some leaf in a smallest branch works')
def _(F): mn=min(f[2] for f in F); return {f for f in F if f[2]==mn}
ALLW={}   # "every leaf type works" is checked separately
tot=Counter(); fail=defaultdict(Counter); first={}; toplab=Counter()
for m in range(2,M+1):
    work=defaultdict(set); allf={}; exm={}
    for pos in all_graceful(m):
        adj=[[] for _ in range(m+1)]
        for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
        lv=[v for v in range(m+1) if len(adj[v])==1]
        one=[(a,remove(pos,{a})) for a in lv]
        ok=any(q and q in B for a,q in one)
        if not ok and m>2: ok=any((q:=remove(pos,set(S))) and q in B for S in itertools.combinations(lv,2))
        if not ok and m>2: ok=any(len(adj[adj[w][0]])==2 and (q:=remove(pos,{w,adj[w][0]})) and q in B for w in lv)
        if not ok and m>3: ok=any((q:=remove(pos,set(S))) and q in B for S in itertools.combinations(lv,3))
        if not ok: continue
        B.add(pos); key=None
        for v in (0,m):
            if len(adj[v])==1 or any(len(adj[c])==1 for c in adj[v]): continue
            if key is None: key=min(ahu(adj,x) for x in range(m+1))
            o=(key,ahu(adj,v)); F=feats(adj,v,m); allf[o]=set(F.values()); exm.setdefault(o,(pos,v))
            for a,q in one:
                if q and q in B:
                    work[o].add(F[a]); nb=adj[a][0]; toplab['neighbour of removed leaf holds the other extreme label' if nb==(m-v) else 'other']+=1
    for o,F in allf.items():
        W=work[o]; tot[m+1]+=1
        if not W: fail['(no single leaf works at all)'][m+1]+=1; continue
        for name,f in RULES.items():
            if not (f(F)&W): fail[name][m+1]+=1; first.setdefault(name,(m+1,exm[o],sorted(F),sorted(W)))
        if W!=F: fail['R7 every leaf type works'][m+1]+=1; first.setdefault('R7 every leaf type works',(m+1,exm[o],sorted(F),sorted(W)))
    print('n=%d deep (tree,vertex) pairs: %d'%(m+1,tot[m+1]),flush=True)
print('deep pairs by n:',dict(tot))
for name in sorted(fail): print('%-55s fails by n: %s'%(name,dict(sorted(fail[name].items()))))
for name in RULES:
    if name not in fail: print('%-55s SURVIVES to n=%d'%(name,M+1))
for name,(n,(pos,v),F,W) in first.items(): print('first failure of',name,': n=%d brackets'%n,[(p,p+i+1) for i,p in enumerate(pos)],'v has label',v,'| leaf types (dist, nbr degree, branch size):',F,'| working:',W)
print('where the removed leaf hangs:',dict(toplab))
