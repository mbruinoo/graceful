# Step 2 probe.  Deep (T,v), 0 on v, last leaf of length k <= 3 with LDPT-buildable remainder.
# The k-1 brackets that miss the leaf's gap have lengths 1..k-1.  Where do they sit?
#  at0 : every missing bracket touches label 0     far : none touches 0
#  left / right : all missing brackets lie left / right of the new point
import sys,itertools
sys.argv=[sys.argv[0],sys.argv[1] if len(sys.argv)>1 else '9']
exec(open('../gog/levels.py').read().split('level={')[0])
from collections import defaultdict,Counter
def ahu(adj,r,p=-1): return '('+''.join(sorted(ahu(adj,c,r) for c in adj[r] if c!=p))+')'
B={(0,)}
for m in range(2,M+1):
    deg={}; got=defaultdict(set); new=[]
    for pos in all_graceful(m):
        adj=[[] for _ in range(m+1)]
        for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
        lv=[v for v in range(m+1) if len(adj[v])==1]
        one={a:remove(pos,{a}) for a in lv}
        inB=any(q and q in B for q in one.values())
        if not inB and m>2:
            sets=[set(S) for S in itertools.combinations(lv,2)]+[{w,adj[w][0]} for w in lv if len(adj[adj[w][0]])==2]
            if m>3: sets+=[set(S) for S in itertools.combinations(lv,3)]
            inB=any((q:=remove(pos,S)) and q in B for S in sets)
        if inB: new.append(pos)
        if len(adj[0])<3 or any(len(adj[c])==1 for c in adj[0]): continue
        o=None
        for a in lv:
            q=one[a]
            if not q or q not in B: continue
            k=abs(a-adj[a][0])
            if k>3: continue
            if o is None: o=(min(ahu(adj,x) for x in range(m+1)),ahu(adj,0)); deg[o]=1
            miss=[(pos[i],pos[i]+i+1) for i in range(k-1)]
            f={'k<=3'}
            if all(x==0 for x,y in miss): f.add('at0')
            if all(y<a for x,y in miss): f.add('left')
            if all(x>a for x,y in miss): f.add('right')
            if all(x==0 for x,y in miss) and adj[a][0]<a: f.add('at0+parent-left')
            if all(x==0 for x,y in miss) and adj[a][0]>a: f.add('at0+parent-right')
            if (0,m) in zip(pos,[p+i+1 for i,p in enumerate(pos)]) and all(x==0 for x,y in miss) and pos[0]==0: f.add('at0+(0,1)')
            got[o]|=f
        if o is None and len(adj[0])>=3:
            o=(min(ahu(adj,x) for x in range(m+1)),ahu(adj,0)); deg.setdefault(o,1)
    B.update(new)
    if deg:
        c=Counter(f for o in deg for f in got[o])
        print('n=%d deep deg>=3 pairs=%d |'%(m+1,len(deg)),dict(sorted(c.items())),flush=True)
        for o in deg:
            if 'at0' not in got[o]: print('     not at0:',o[1],sorted(got[o]))
