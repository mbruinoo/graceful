# For each tree T and deep vertex orbit v (internal, no leaf neighbour) that carries 0 in an LDPT-buildable
# placement: WHICH last moves are available (over all such placements), never removing v itself.
# 1 = one leaf, 2 = two leaves, P = pendant pair, 3 = three leaves.  Split by deg v = 2 ("bridge") vs >= 3.
import sys,itertools
sys.argv=[sys.argv[0],sys.argv[1] if len(sys.argv)>1 else '9']
exec(open('../gog/levels.py').read().split('level={')[0])
from collections import Counter,defaultdict
def ahu(adj,r,p=-1): return '('+''.join(sorted(ahu(adj,c,r) for c in adj[r] if c!=p))+')'
B={(0,)}
for m in range(2,M+1):
    av=defaultdict(set); deg={}; haspp={}; ex={}
    new=[]
    for pos in all_graceful(m):
        adj=[[] for _ in range(m+1)]
        for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
        lv=[v for v in range(m+1) if len(adj[v])==1]
        sets={'1':[{a} for a in lv]}
        if m>2:
            sets['2']=[set(S) for S in itertools.combinations(lv,2)]
            sets['P']=[{w,adj[w][0]} for w in lv if len(adj[adj[w][0]])==2]
        if m>3: sets['3']=[set(S) for S in itertools.combinations(lv,3)]
        ok={k:[S for S in L if (q:=remove(pos,S)) and q in B] for k,L in sets.items()}
        if not any(ok.values()): continue
        new.append(pos)
        key=None
        for v in (0,m):
            if len(adj[v])==1 or any(len(adj[c])==1 for c in adj[v]): continue
            if key is None: key=min(ahu(adj,x) for x in range(m+1))
            o=(key,ahu(adj,v)); deg[o]=len(adj[v]); av[o]|=set()
            haspp[o]=any(len(adj[adj[w][0]])==2 and adj[w][0]!=v for w in lv)
            for k,L in ok.items():
                if any(v not in S for S in L): av[o].add(k); ex.setdefault((o,k),(pos,v))
    B.update(new)
    for name,sel in (('bridge(deg2)',lambda o:deg[o]==2),('deg>=3',lambda o:deg[o]>=3)):
        os=[o for o in av if sel(o)]
        if not os: continue
        c=Counter(k for o in os for k in av[o])
        npp=sum(haspp[o] for o in os)
        only=Counter(''.join(sorted(av[o])) for o in os)
        print('n=%d %-12s pairs=%d  last-move available: 1:%d 2:%d P:%d (of %d with a pendant pair away from v) 3:%d | no 1 but 2:%d, no 1 but P:%d, none of 1,2,P:%d'%(
            m+1,name,len(os),c['1'],c['2'],c['P'],npp,c['3'],
            sum('1' not in av[o] and '2' in av[o] for o in os),sum('1' not in av[o] and 'P' in av[o] for o in os),
            sum(not (av[o]&{'1','2','P'}) for o in os)),flush=True)
        for o in os:
            if '2' not in av[o] or (haspp[o] and 'P' not in av[o]):
                print('     ',('no D' if '2' not in av[o] else '')+(' no P' if haspp[o] and 'P' not in av[o] else ''),'tree',o[0],'v',o[1],'avail',sorted(av[o]))
