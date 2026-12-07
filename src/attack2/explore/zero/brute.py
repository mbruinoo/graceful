# Third, naive check (n <= 9): every permutation of labels 0..n-1 on every tree (networkx generator);
# collect the vertex orbits (rooted canonical forms) that receive 0 in some graceful labelling.
import sys, itertools, networkx as nx
def code(T,v,p=None):
    return '('+''.join(sorted(code(T,w,v) for w in T[v] if w!=p))+')'
for n in range(2,int(sys.argv[1])+1):
    fail=0; orbits=0; bad=0
    for T in nx.nonisomorphic_trees(n):
        E=list(T.edges()); m=n-1
        reps={}
        for v in T: reps.setdefault(code(T,v),v)
        hit=set()
        for perm in itertools.permutations(range(n)):
            if len({abs(perm[a]-perm[b]) for a,b in E})==m: hit.add(code(T,perm.index(0)))
        f=[c for c in reps if c not in hit]; orbits+=len(reps); fail+=len(f); bad+=bool(f)
    print(f"n={n}: orbits {orbits}, cannot carry 0: {fail}, trees with such a vertex: {bad}")
