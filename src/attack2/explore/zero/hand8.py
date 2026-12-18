# Hand-size cases: every graceful labelling with 0 on v, and what can be removed last (0 stays).
# L = one leaf, D = two leaves, P = pendant pair, T = three leaves.  "Lb" = the rest is buildable by leaves only; "b" = buildable by L,D,P,T.
import sys,itertools,functools
sys.argv=[sys.argv[0],'9']
exec(open('../gog/levels.py').read().split('level={')[0])
def adjof(pos):
    m=len(pos); adj=[[] for _ in range(m+1)]
    for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
    return adj
def sets(pos):
    adj=adjof(pos); m=len(pos); lv=[v for v in range(m+1) if len(adj[v])==1]
    out=[('L',{a}) for a in lv]
    if m>2: out+=[('D',set(S)) for S in itertools.combinations(lv,2)]+[('P',{w,adj[w][0]}) for w in lv if len(adj[adj[w][0]])==2]
    if m>3: out+=[('T',set(S)) for S in itertools.combinations(lv,3)]
    return out
@functools.lru_cache(None)
def bL(pos): return len(pos)==1 or any(k=='L' and (q:=remove(pos,S)) and bL(q) for k,S in sets(pos))
@functools.lru_cache(None)
def bA(pos): return len(pos)==1 or any((q:=remove(pos,S)) and bA(q) for k,S in sets(pos))
TREES={'S(3,2,2) centre':[(0,1),(1,2),(2,3),(0,4),(4,5),(0,6),(6,7)],
 'cherry + two 2-legs':[(0,1),(1,2),(1,3),(0,4),(4,5),(0,6),(6,7)],
 'n=9: 3-leg, cherry, 2-leg':[(0,1),(1,2),(2,3),(0,4),(4,5),(4,6),(0,7),(7,8)],
 'n=9: S(2,2,2,2) centre':[(0,1),(1,2),(0,3),(3,4),(0,5),(5,6),(0,7),(7,8)]}
for name,E in TREES.items():
    n=len(E)+1; seen=set(); rows=[]
    for perm in itertools.permutations(range(1,n)):
        f=(0,)+perm
        if sorted(abs(f[a]-f[b]) for a,b in E)!=list(range(1,n)): continue
        pos=[None]*(n-1)
        for a,b in E: pos[abs(f[a]-f[b])-1]=min(f[a],f[b])
        pos=tuple(pos)
        if pos in seen: continue
        seen.add(pos)
        opts=[]
        for k,S in sets(pos):
            if 0 in S: continue
            q=remove(pos,S)
            if q: opts.append(k+str(sorted(S))+('Lb' if bL(q) else ('b' if bA(q) else 'x')))
        rows.append((pos,opts))
    print('==',name,': labellings with 0 on v:',len(rows),'| with a leaf last:',sum(any(o[0]=='L' and o[-1]!='x' for o in op) for p,op in rows),
          '| leaf last and leaves-only build:',sum(any(o[0]=='L' and o.endswith('Lb') for o in op) for p,op in rows),'| nothing removable:',sum(not [o for o in op if o[-1]!='x'] for p,op in rows))
    for pos,op in rows:
        if any(o[0]=='L' and o[-1]!='x' for o in op):
            print('   brackets',[(p,p+i+1) for i,p in enumerate(pos)],' '.join(op))
