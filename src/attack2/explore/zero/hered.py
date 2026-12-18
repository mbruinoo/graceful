# Hereditary test: for a tree T, vertex v and leaf u (u != v):  if v carries 0 in T-u (buildable placement),
# is there a buildable placement of T with 0 on v from which u can be deleted (i.e. u added last by one leaf)?
# Counts pairs (T, v, u) up to isomorphism-ish (keyed by rooted codes), split by kind of v.
import sys,itertools
sys.argv=[sys.argv[0],sys.argv[1] if len(sys.argv)>1 else '9']
exec(open('../gog/levels.py').read().split('level={')[0])
from collections import Counter,defaultdict
def code(adj,r,p=-1,mark=-1): return '('+('*' if r==mark else '')+''.join(sorted(code(adj,c,r,mark) for c in adj[r] if c!=p))+')'
B={(0,)}; carry={1:set()}   # carry[m] = set of rooted codes (tree rooted at v) such that v carries 0, buildable
carry[1].add('(())')
res=Counter(); firstbad=None
for m in range(2,M+1):
    carry[m]=set(); works=set(); triples={}
    for pos in all_graceful(m):
        adj=[[] for _ in range(m+1)]
        for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
        lv=[v for v in range(m+1) if len(adj[v])==1]
        one=[(a,remove(pos,{a})) for a in lv]
        ok=any(q and q in B for a,q in one)
        if not ok and m>2: ok=any((q:=remove(pos,set(S))) and q in B for S in itertools.combinations(lv,2))
        if not ok and m>2: ok=any(len(adj[adj[w][0]])==2 and (q:=remove(pos,{w,adj[w][0]})) and q in B for w in lv)
        if not ok and m>3: ok=any((q:=remove(pos,set(S))) and q in B for S in itertools.combinations(lv,3))
        # record all (T rooted at v, marked leaf u) triples, from every graceful placement (tree shapes only)
        for v in (0,m):
            for u in lv:
                if u==v: continue
                t=code(adj,v,-1,u)
                if t not in triples:
                    # code of T-u rooted at v
                    a2=[[c for c in adj[x] if c!=u] for x in range(m+1)]
                    triples[t]=(code(a2,v),'leafnbr' if any(len(adj[c])==1 for c in adj[v]) else ('leaf' if len(adj[v])==1 else 'deep'),pos,v,u)
        if not ok: continue
        B.add(pos)
        for v in (0,m):
            carry[m].add(code(adj,v))
            for a,q in one:
                if a!=v and q and q in B: works.add(code(adj,v,-1,a))
    for t,(small,kind,pos,v,u) in triples.items():
        if small in carry[m-1]:
            res[(m+1,kind,'ok' if t in works else 'BAD')]+=1
            if t not in works and kind=='deep':
                if firstbad is None: firstbad=(m+1,[(p,p+i+1) for i,p in enumerate(pos)],v,u)
                print('   BAD deep: tree rooted at v, leaf u starred:',t,flush=True)
        else: res[(m+1,kind,'smaller pair cannot carry 0')]+=1
    print('n=%d'%(m+1),{k[1:]:c for k,c in sorted(res.items()) if k[0]==m+1},flush=True)
print('first deep failure:',firstbad)
