# Step 3 probes (17 Dec).  (A) D(4,3): labellings with 0 at the middle vertex and what blocks them.
# (B) Does the leaf-peel lemma survive the restriction to buildable placements?
# (C) Does adding a three-leaf move T (or any-k-leaf) remove the extra exception family?
import sys,itertools,os
sys.argv=[sys.argv[0],sys.argv[1] if len(sys.argv)>1 else '9']
exec(open('../gog/levels.py').read().split('level={')[0])
from collections import Counter
def ahu(adj,r,p=-1): return '('+''.join(sorted(ahu(adj,c,r) for c in adj[r] if c!=p))+')'
def run(moves):
    B={(0,)}; exc={}; peel=Counter(); info={}
    for m in range(2,M+1):
        T={}
        for pos in all_graceful(m):
            adj=[[] for _ in range(m+1)]
            for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
            lv=[v for v in range(m+1) if len(adj[v])==1]
            ok=any((q:=remove(pos,{a})) and q in B for a in lv)
            if not ok and m>2:
                ok=any((q:=remove(pos,set(S))) and q in B for S in itertools.combinations(lv,2))
            if not ok and 'P' in moves and m>2:
                ok=any(len(adj[adj[w][0]])==2 and (q:=remove(pos,{w,adj[w][0]})) and q in B for w in lv)
            if not ok and 'T' in moves and m>3:
                ok=any((q:=remove(pos,set(S))) and q in B for S in itertools.combinations(lv,3))
            if ok:
                B.add(pos)
                # (B) leaf peel: if label 0 is a leaf, is the peeled placement buildable?
                if len(adj[0])==1 and m>2:
                    q=remove(pos,{0}); peel['leaf0']+=1; peel['peeled_buildable']+=(q in B)
            roots=[ahu(adj,v) for v in range(m+1)]; key=min(roots)
            e=T.setdefault(key,[set(roots),set(),set(),pos])
            e[1]|={roots[0],roots[m]}
            if ok: e[2]|={roots[0],roots[m]}
        exc[m+1]=(sum(e[1]!=e[0] for e in T.values()),sum(e[2]!=e[0] for e in T.values()))
        info[m]=T
    return B,exc,peel,info
for mv in ('LD','LDP','LDPT'):
    B,exc,peel,info=run(mv)
    print(mv,'exception trees (all graceful, buildable) by n:',{n:v for n,v in exc.items() if n>=6})
    print('   leaf-peel: buildable placements with 0 on a leaf: %d; peeled placement also buildable: %d'%(peel['leaf0'],peel['peeled_buildable']))
    if mv=='LDP': keepB=B
# (A) D(4,3): centre w joined to star centres x (4 leaves) and y (3 leaves); m=9
print('D(4,3): graceful placements with 0 or 9 on the middle vertex:')
n=0
for pos in all_graceful(9):
    adj=[[] for _ in range(10)]
    for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
    for w in (0,9):
        if len(adj[w])==2 and sorted(len(adj[c]) for c in adj[w])==[4,5] and sorted(map(len,adj))==[1]*7+[2,4,5]:
            lv=[v for v in range(10) if len(adj[v])==1]
            red=[k for k in (1,2,3,4,5,6,7) if any(remove(pos,set(S)) for S in itertools.combinations(lv,k))]
            redB=[(k,S) for k in (1,2,3,4) for S in itertools.combinations(lv,k) if (q:=remove(pos,set(S))) and q in keepB]
            n+=1; print('  0 at' if w==0 else '  9 at','middle; brackets',[(p,p+i+1) for i,p in enumerate(pos)],'| leaf sets removable keeping graceful, by size:',red,'| leading to an LDP-buildable one:',redB[:3])
print('count',n)
