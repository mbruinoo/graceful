# "A whole branch last": T, vertex v with >= 2 neighbours.  Is there a graceful labelling with 0 on v such that deleting
# one entire branch at v (a component of T - v) and closing the gaps leaves a graceful labelling (0 still on v)?
#  any  : remainder graceful          build : remainder LDPT-buildable          contig : the branch occupies consecutive labels
import sys,itertools
sys.argv=[sys.argv[0],sys.argv[1] if len(sys.argv)>1 else '9']
exec(open('../gog/levels.py').read().split('level={')[0])
from collections import defaultdict,Counter
def ahu(adj,r,p=-1): return '('+''.join(sorted(ahu(adj,c,r) for c in adj[r] if c!=p))+')'
def comp(adj,w,v):
    S={w}; st=[w]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y!=v and y not in S: S.add(y); st.append(y)
    return S
B={(0,)}
for m in range(2,M+1):
    kind={}; got=defaultdict(set); new=[]; allpairs=set()
    for pos in all_graceful(m):
        adj=[[] for _ in range(m+1)]
        for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
        lv=[v for v in range(m+1) if len(adj[v])==1]
        inB=any((q:=remove(pos,{a})) and q in B for a in lv)
        if not inB and m>2:
            sets=[set(S) for S in itertools.combinations(lv,2)]+[{w,adj[w][0]} for w in lv if len(adj[adj[w][0]])==2]
            if m>3: sets+=[set(S) for S in itertools.combinations(lv,3)]
            inB=any((q:=remove(pos,S)) and q in B for S in sets)
        if inB: new.append(pos)
        if len(adj[0])<2: continue
        o=(min(ahu(adj,x) for x in range(m+1)),ahu(adj,0)); allpairs.add(o)
        kind[o]=('deep' if all(len(adj[c])>1 for c in adj[0]) else 'leafnbr')+(' deg2' if len(adj[0])==2 else ' deg>=3')
        for w in adj[0]:
            S=comp(adj,w,0)
            if len(S)==m: continue
            q=remove(pos,S)
            if not q: continue
            got[o].add('any')
            if q in B or len(q)==1: got[o].add('build')
            if max(S)-min(S)+1==len(S): got[o].add('contig'); 
            if max(S)-min(S)+1==len(S) and (q in B or len(q)==1): got[o].add('contig+build')
            if len(S)>1: got[o].add('nonleaf-branch')
    B.update(new)
    for kd in ('deep deg2','deep deg>=3','leafnbr deg2','leafnbr deg>=3'):
        os=[o for o in allpairs if kind[o]==kd]
        if not os: continue
        c=Counter(f for o in os for f in got[o])
        print('n=%d %-15s pairs=%d | any:%d build:%d contig:%d contig+build:%d nonleaf-branch:%d'%(m+1,kd,len(os),c['any'],c['build'],c['contig'],c['contig+build'],c['nonleaf-branch']),flush=True)
        for o in os:
            if 'build' not in got[o] and (kd.startswith('deep') ): print('      no branch-last (build):',o[1],sorted(got[o]))
