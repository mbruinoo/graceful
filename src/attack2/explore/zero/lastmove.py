# For each tree T and vertex orbit v that carries 0 in an LDPT-buildable placement: the smallest last move
# (1 = one leaf, 2 = two leaves, 2P = pendant pair, 3 = three leaves) over all such placements.
# Split by the kind of v: leaf / has a leaf neighbour / internal with no leaf neighbour ("deep").
import sys,itertools
sys.argv=[sys.argv[0],sys.argv[1] if len(sys.argv)>1 else '9']
exec(open('../gog/levels.py').read().split('level={')[0])
from collections import Counter,defaultdict
def ahu(adj,r,p=-1): return '('+''.join(sorted(ahu(adj,c,r) for c in adj[r] if c!=p))+')'
ORD={'1':0,'2':1,'2P':2,'3':3}
B={(0,)}
for m in range(2,M+1):
    best={}; kind={}; ex={}
    for pos in all_graceful(m):
        adj=[[] for _ in range(m+1)]
        for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
        lv=[v for v in range(m+1) if len(adj[v])==1]
        mv=None
        if any((q:=remove(pos,{a})) and q in B for a in lv): mv='1'
        elif m>2 and any((q:=remove(pos,set(S))) and q in B for S in itertools.combinations(lv,2)): mv='2'
        elif m>2 and any(len(adj[adj[w][0]])==2 and adj[w][0] not in (0,m) and (q:=remove(pos,{w,adj[w][0]})) and q in B for w in lv): mv='2P'
        elif m>2 and any(len(adj[adj[w][0]])==2 and (q:=remove(pos,{w,adj[w][0]})) and q in B for w in lv): mv='2P*'
        elif m>3 and any((q:=remove(pos,set(S))) and q in B for S in itertools.combinations(lv,3)): mv='3'
        if mv is None: continue
        B.add(pos)
        key=None
        for v in (0,m):
            if key is None: key=min(ahu(adj,x) for x in range(m+1))
            o=(key,ahu(adj,v))
            kd='leaf' if len(adj[v])==1 else ('leafnbr' if any(len(adj[c])==1 for c in adj[v]) else 'deep')
            kind[o]=kd
            # for a leaf v the last move must not remove v itself to count as "v keeps 0": note separately
            mm=mv if mv!='2P*' else '2P'
            if o not in best or ORD[mm]<ORD[best[o]]: best[o]=mm; ex[o]=(pos,v)
    c=Counter((kind[o],best[o]) for o in best)
    print('n=%d'%(m+1),{k:dict(sorted((b,c[(k,b)]) for (kk,b) in c if kk==k)) for k in ('leaf','leafnbr','deep')},flush=True)
    for o in best:
        if kind[o]=='deep' and best[o]!='1':
            pos,v=ex[o]; print('   deep, needs',best[o],': brackets',[(p,p+i+1) for i,p in enumerate(pos)],'0-vertex label',v)
